from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
import sys
import json

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from build_storyboard import build, sketch
from timeline import read_json
from playwright.sync_api import sync_playwright


class BoardTests(TestCase):
    def test_missing_or_external_sketch(self):
        with TemporaryDirectory() as tmp:
            for path in ("../escape.jpg", "no.png", None):
                with self.assertRaises(ValueError):
                    sketch(Path(tmp), {"sketch_path": path})

    def test_generated_board_in_browser(self):
        src = ROOT / "examples/parcel"
        plan = read_json(src / "plan.json")
        with TemporaryDirectory() as tmp, sync_playwright() as pw:
            proj = Path(tmp)
            for s in plan:
                dest = proj / s["sketch_path"]
                dest.parent.mkdir(exist_ok=True)
                dest.write_bytes((src / s["sketch_path"]).read_bytes())
            out = build(proj, plan, "An editor's <project> </script><script>throw 'bad'</script>")
            self.assertTrue((proj / "storyboard-plan.html").exists())
            self.assertEqual(8, read_json(proj / "build/board-plan.json")["count"])
            browser = pw.chromium.launch()
            errors = []
            for width in (390, 1360):
                page = browser.new_page(viewport={"width": width, "height": 850})
                page.on("pageerror", lambda exc: errors.append(str(exc)))
                page.goto(out.as_uri() + "#A02")
                self.assertEqual(page.locator("#name").inner_text(), "One minute early")
                self.assertTrue(page.evaluate("[...document.images].every(im=>im.naturalWidth>0)"))
                self.assertLessEqual(page.evaluate("document.body.scrollWidth"), width)
                page.keyboard.press("ArrowRight")
                self.assertEqual(page.locator("#name").inner_text(), "Left behind")
                page.click("#all")
                self.assertEqual(page.locator("#cards .card").count(), 8)
                page.locator("#cards .tile").nth(4).click()
                self.assertEqual(page.locator("#name").inner_text(), "Doors close")
                page.click("#note")
                page.fill("#text", "Bring in the cue sooner")
                page.click("[value=save]")
                with page.expect_download() as d:
                    page.click("#save")
                self.assertIn("Bring in the cue sooner", d.value.path().read_text(encoding="utf-8"))
                page.click("#play")
                page.wait_for_function("Number(document.getElementById('scrub').value)>17.7")
                page.click("#play")
                self.assertIn("Play", page.locator("#play").get_attribute("aria-label"))
                page.close()
            browser.close()
            self.assertEqual(errors, [])
