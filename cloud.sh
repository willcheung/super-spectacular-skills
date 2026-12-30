#!/usr/bin/env bash
# Shared Codex Cloud skills. Run as the environment user during setup.
set -euo pipefail
umask 077
base="$HOME/.local/share/will-cloud-skills/v2"
dest="$HOME/.agents/skills"
mkdir -p "$base" "$dest"
cd "$base"
tmp=$(mktemp -d "$base/stage.XXXXXXXX")
trap 'rm -rf "$tmp"' EXIT

# Never run third-party setup from a moving branch.
fetch() {
  local id=$1 url=$2 checksum=$3
  [[ ! -d $id ]] || return 0
  curl -fsSL --retry 3 "$url" -o "$tmp/source.tgz"
  echo "$checksum  $tmp/source.tgz" | sha256sum -c -
  mkdir "$tmp/src"
  tar -xzf "$tmp/source.tgz" --strip-components=1 -C "$tmp/src"
  mv "$tmp/src" "$id"
}

gh=https://codeload.github.com
gs=953a62a72412ba2ec430972226b7b3a999839df5
mk=47035bbd89c1b472dc54c011189d234d68e9c234
hf=hyperframes-0.9.10
fetch "$gs" "$gh/garrytan/gstack/tar.gz/$gs" 3722a1379d55fa10bde38973820cee2cd63e1a0a46b2453c11b86a8cd45474c9
fetch "$mk" "$gh/coreyhaines31/marketingskills/tar.gz/$mk" ec63c912674187e250407954a6301ae6c3441070aed5c54c9b6533b1d4efaf1f
fetch "$hf" "https://registry.npmjs.org/hyperframes/-/$hf.tgz" 9eb3f627b7bd3f01f8389c9503df176a1aec5164bec3755037710c6734725f48

# Refresh the published skills on every setup. Cache identical snapshots.
curl -fsSL --retry 3 "$gh/willcheung/super-spectacular-skills/tar.gz/refs/heads/main" -o "$tmp/own.tgz"
own="own-$(sha256sum "$tmp/own.tgz" | cut -d' ' -f1)"
if [[ ! -d $own ]]; then
  mkdir "$tmp/own"
  tar -xzf "$tmp/own.tgz" --strip-components=1 -C "$tmp/own"
  test -s "$tmp/own/skills/video-director/SKILL.md"
  mv "$tmp/own" "$own"
fi

runtime="$base/runtime-$gs"
generated="$runtime/.codex/skills"
if [[ ! -f $runtime/ready || ! -f $generated/gstack-qa/SKILL.md ]]; then
  mkdir -p "$runtime"
  if ! command -v bun >/dev/null; then
    npm install --prefix "$base/tools" --no-audit --no-fund bun@1.4.3
    export PATH="$base/tools/node_modules/.bin:$PATH"
  fi
  (cd "$gs" && env -i HOME="$runtime" PATH="$PATH" CI=1 \
    HTTPS_PROXY="${HTTPS_PROXY:-}" HTTP_PROXY="${HTTP_PROXY:-}" NO_PROXY="${NO_PROXY:-}" \
    GSTACK_SKIP_COREUTILS=1 GSTACK_SKIP_ASIDE=1 GSTACK_SETUP_SKIP_CSO_BUILD=1 \
    ./setup --host codex --prefix --no-browser --no-team)
  test -x "$generated/gstack/bin/gstack-skill-start"
  test -s "$generated/gstack-qa/SKILL.md"
  for doc in "$generated"/gstack-*/SKILL.md; do
    folder=${doc%/*}
    skill=${folder##*/}
    sed "s/^name: ${skill#gstack-}$/name: $skill/" "$doc" > "$doc.new"
    mv "$doc.new" "$doc"
    grep -qx "name: $skill" "$doc"
  done
  touch "$runtime/ready"
fi

python3 - "$dest" "$generated" "$base/$mk/skills" "$base/$hf/dist/skills" "$base/$own/skills" <<'PY'
import os, sys
from pathlib import Path
dest, *roots = map(Path, sys.argv[1:])
managed = Path.home()/".local/share/will-cloud-skills"
legacy = Path(os.getenv("CODEX_HOME") or Path.home()/".codex")/"skills"
def ours(p):
    return p.is_symlink() and managed in Path(os.readlink(p)).parents

sources = {}
for root in roots:
    docs = list(root.glob("*/SKILL.md"))
    if not docs:
        sys.exit(f"No skills in {root}")
    for doc in docs:
        # gstack generates instructions for its default Codex location.
        if root == roots[0]:
            text = doc.read_text()
            updated = text.replace('${CODEX_HOME:-~/.codex}/skills/gstack', '$HOME/.agents/skills/gstack')
            if text != updated:
                doc.write_text(updated)
        src = doc.parent
        link = dest/src.name
        if link in sources or not doc.stat().st_size:
            sys.exit(f"Duplicate or empty skill: {src.name}")
        if os.path.lexists(link) and not ours(link):
            sys.exit(f"Existing skill preserved. Resolve conflict at {link}")
        sources[link] = src
for name in ("gstack-qa", "copywriting", "hyperframes", "video-director"):
    if dest/name not in sources:
        sys.exit(f"Missing skill: {name}")
for link, src in sources.items():
    if not link.is_symlink() or os.readlink(link) != str(src):
        staging = link.with_name("." + link.name + ".new-" + str(os.getpid()))
        staging.symlink_to(src)
        staging.replace(link)
    if not (link/"SKILL.md").is_file():
        sys.exit(f"Broken link: {link}")
    old = legacy/link.name
    if ours(old) and not legacy.samefile(dest):
        old.unlink()
print(f"Verified {len(sources)} shared skills in {dest}")
PY
