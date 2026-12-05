"""Word anchors: write clip times as the words they land on, so a re-cut doesn't break them.

A time is either a number (seconds on the cut) or a string:
  "@tomorrow"                 start of the first "tomorrow"
  "@absolutely right|end"     end of the phrase
  "@new model+0.5"            start plus an offset (or -0.3)
  "@new model>@every single"  first match at or after another anchor
  "end"                       the clip's duration
Matching ignores case and punctuation.
"""
import re


def norm(s):
    return re.sub(r"[^a-z0-9']", "", s.lower().replace("’", "'"))


class Anchors:
    def __init__(self, words, duration):
        self.tok = [(norm(w["text"]), w["start"], w["end"]) for w in words]
        self.tok = [t for t in self.tok if t[0]]
        self.d = duration

    def find(self, phrase, after=0.0, end=False):
        want = [norm(p) for p in phrase.split() if norm(p)]
        for i in range(len(self.tok)):
            if self.tok[i][1] < after - 1e-6:
                continue
            if all(i + k < len(self.tok) and self.tok[i + k][0] == want[k] for k in range(len(want))):
                return self.tok[i + len(want) - 1][2] if end else self.tok[i][1]
        raise SystemExit(f"anchor not found: {phrase!r} (after {after:.2f}s)")

    def t(self, v):
        if isinstance(v, (int, float)):
            return round(float(v), 2)
        v = v.strip()
        if v == "end":
            return round(self.d, 2)
        m = re.fullmatch(r"@(.+?)(\|end)?([+-]\d*\.?\d+)?(?:>(.+))?", v)
        if not m:
            raise SystemExit(f"bad time {v!r}")
        after = self.t(m.group(4)) if m.group(4) else 0.0
        base = self.find(m.group(1), after, bool(m.group(2)))
        return round(max(0.0, min(self.d, base + float(m.group(3) or 0))), 2)
