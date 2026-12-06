import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import prepare


class EditModeTests(unittest.TestCase):
    def setUp(self):
        workspace = tempfile.TemporaryDirectory()
        self.addCleanup(workspace.cleanup)
        self.project = Path(workspace.name)
        self.packet = self.project / "packet"
        self.editor = prepare.SKILL.parent / "make-my-video-awesome"
        (self.project / "index.html").write_text(
            '<main data-composition-id="short" data-duration="3"></main>'
        )

    def test_animated_project_samples_small_frames_and_transcribes_timeline_audio(self):
        narration = self.project / "final narration.wav"
        narration.touch()
        real_sh = prepare.sh

        def run_command(command, **kwargs):
            if command[:3] == ["npx", "hyperframes", "snapshot"]:
                self.assertEqual(kwargs["cwd"], self.project)
                self.packet.mkdir(exist_ok=True)
                (self.packet / "frame-00-at-0s.png").write_bytes(b"small animation frame")
            elif command[:3] == ["npx", "hyperframes", "transcribe"]:
                self.assertEqual(command[3], str(narration))
                Path(command[5], "transcript.json").write_text(json.dumps({
                    "words": [{"text": "Hello", "start": 0.14, "end": 0.3}]
                }))
            else:
                return real_sh(command, **kwargs)
            return ""

        with patch.object(prepare, "sh", side_effect=run_command):
            duration = prepare.edit_mode(self.project, self.editor, self.packet, 1.5, narration)

        self.assertEqual(duration, 3)
        self.assertIn("Hello", (self.packet / "transcript.txt").read_text())
        self.assertFalse((self.project / "transcript.json").exists())

    def test_talking_head_project_still_rejects_stale_cut_transcript(self):
        transcript = self.project / "transcript.json"
        transcript.touch()
        os.utime(transcript, (10, 10))
        assets = self.project / "assets"
        assets.mkdir()
        (assets / "cut.mp4").touch()

        with self.assertRaisesRegex(SystemExit, "older than"):
            prepare.edit_mode(self.project, self.editor, self.packet, 1.5)

    def test_narration_with_no_words_cannot_produce_a_review_packet(self):
        narration = self.project / "empty.wav"
        with patch.object(prepare, "sh"), patch.object(prepare, "words_txt", return_value=""):
            with self.assertRaisesRegex(SystemExit, "no spoken words"):
                prepare.narration_words(narration, self.editor, self.project)


if __name__ == "__main__":
    unittest.main()
