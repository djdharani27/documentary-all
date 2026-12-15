import json
from pathlib import Path
from tempfile import TemporaryDirectory
import sys
import unittest
import wave

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from captions import differences, draft, generate, parse_vtt, validate_captions
from tts_align import stitch_wavs_with_pauses


class VoiceTests(unittest.TestCase):
    def setUp(self):
        self.words = [{"word": "By", "start": 0, "end": .5},
                      {"word": "too", "start": .5, "end": 1.4},
                      {"word": "o'clock.", "start": 2.4, "end": 3.3}]

    def test_drafts_preserve_reviewed_captions(self):
        with TemporaryDirectory() as tmp:
            p = Path(tmp)
            (p / "timings.json").write_text(json.dumps({"words": self.words, "duration": 4}))
            (p / "narration.vtt").write_text("reviewed")
            (p / "script.md").write_text("By two o'clock.")
            generate(p, p / "script.md")
            self.assertEqual((p / "narration.vtt").read_text(), "reviewed")
            self.assertEqual(json.loads((p / "check-words.json").read_text())[0]["at_s"], .5)
        subs = draft(self.words, 4)
        self.assertEqual(2, len(parse_vtt(subs)))
        self.assertEqual(validate_captions(subs, 4, self.words, 30), [])
        self.assertEqual(differences("By two o'clock.", self.words)[0]["recognized"], "too")

    def test_missing_ending_and_bad_times_fail(self):
        subs = draft(self.words, 4)
        with self.assertRaisesRegex(ValueError, "past"):
            validate_captions(subs, 3.2, self.words, 30)
        with self.assertRaisesRegex(ValueError, "omit"):
            validate_captions(subs.split("\n\n2")[0], 4, self.words, 30)
        for bad in ["", "WEBVTT", subs.replace("02.400", "01.000"), subs.replace("00:", "66:", 2).replace("66:66:", "00:66:")]:
            with self.assertRaises(ValueError):
                parse_vtt(bad)

    def test_variable_pauses_and_paths(self):
        with TemporaryDirectory() as tmp:
            p = Path(tmp) / "editor's sound"
            p.mkdir()
            src = p / "start.wav"
            with wave.open(str(src), "wb") as part:
                part.setparams((1, 2, 24000, 0, "NONE", ""))
                part.writeframes(b"\0" * 4800)
            dest = p / "joined.wav"
            stitch_wavs_with_pauses([src] * 3, [0, 350], p, dest)
            with wave.open(str(dest), "rb") as f:
                self.assertEqual(f.getnframes(), 3 * 2400 + 350 * 24)
            with self.assertRaises(ValueError):
                stitch_wavs_with_pauses([src] * 3, [200], p, dest)
