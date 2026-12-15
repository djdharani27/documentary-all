import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from timeline import edit, matching_length
from lock_timeline import conform

WORDS = {"duration": 4, "words": [
    {"word": "First", "start": .01, "end": 1},
    {"word": "next", "start": 2.2, "end": 2.5},
    {"word": "last", "start": 3, "end": 3.8},
]}
PLAN = [
    {"shot_id": "A", "medium": "2d", "anchor_word": 0, "anchor_text": "First"},
    {"shot_id": "B", "medium": "broll", "cut_word": 1, "offset_s": -.4,
     "anchor_word": 1, "anchor_text": "next",
     "transition_in": {"type": "dissolve", "duration_s": .3}},
]


class TimelineTests(unittest.TestCase):
    def test_fade_spends_no_narration_frames(self):
        for fps in (24, 25, 30, 60):
            shots = conform(PLAN, WORDS, 4, fps)
            cut = edit(shots, fps)
            self.assertEqual(4 * fps, sum(s["frames"] for s in cut))
            self.assertEqual(cut[0]["tail_frames"], cut[1]["transition_frames"])
            self.assertAlmostEqual(2.2, cut[1]["reveal_s"] + cut[1]["start_s"])
            self.assertEqual(shots[1]["spoken_text"], "next last")

    def test_unvoiced_beats_require_intent(self):
        shot = {"shot_id": "C", "medium": "still"}
        with self.assertRaisesRegex(ValueError, "timing_note"):
            conform([shot], WORDS, 4)
        conform([dict(shot, timing_note="Carry the room sound over an empty bench")], WORDS, 4)

    def test_anchor_changed_or_outside(self):
        for change in ({"anchor_text": "wrong"}, {"anchor_word": 9},
                       {"offset_s": .2}, {"offset_s": -.15}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                conform([PLAN[0], dict(PLAN[1], **change)], WORDS, 4)

    def test_bad_or_ambiguous_cuts(self):
        shots = conform(PLAN, WORDS, 4)
        for change in ({"shot_id": "a"}, {"shot_id": "../x"}, {"medium": "filler"},
                       {"end_s": 1.5}, {"duration_s": 8}, {"start_s": 1.6},
                       {"start_s": 1.95}, {"transition_in": {"type": "maybe"}},
                       {"transition_in": {"type": "wipe", "duration_s": 4}},
                       {"transition_in": {"type": "cut", "duration_s": .4}}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                edit([shots[0], dict(shots[1], **change)])
        with self.assertRaises(ValueError):
            edit(shots, 25)
        with self.assertRaises(ValueError):
            conform([PLAN[0], dict(PLAN[1], cut_s=2)], WORDS, 4)
        with self.assertRaises(ValueError):
            conform(PLAN, WORDS, 3)

    def test_long_edits_quantize_boundaries_once(self):
        shots = [{"shot_id": f"S{i}", "medium": "still", "start_s": i * 1.017,
                  "end_s": (i + 1) * 1.017} for i in range(800)]
        cut = edit(shots)
        self.assertEqual(sum(s["frames"] for s in cut), round(800 * 1.017 * 30))
        matching_length(cut, 800 * 1.017, "voice")
        with self.assertRaises(ValueError):
            matching_length(cut, 800 * 1.017 - .05, "voice")
