"""Behaviour of the tools, including that they catch faults on purpose-built bad files."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
S, FIX, GAL = ROOT / "scripts", ROOT / "tests" / "fixtures", ROOT / "examples" / "gallery"
sys.path.insert(0, str(S))
import brand_config  # noqa: E402
import font_kit  # noqa: E402
import outline_text  # noqa: E402
import render  # noqa: E402
import review_layout  # noqa: E402
import validate_svg  # noqa: E402
import vector_kit as vk  # noqa: E402
from PIL import Image  # noqa: E402
import numpy as np  # noqa: E402

MASTERS = sorted(p for p in GAL.glob("*/*.svg") if ".outlined" not in p.name)


def cli(*a):
    return subprocess.run([sys.executable, *map(str, a)], capture_output=True, text=True)


def arr(p):
    return np.asarray(Image.open(p).convert("RGB")).astype(int)


class Tmp(unittest.TestCase):
    def setUp(self):
        self._t = tempfile.TemporaryDirectory(prefix="nds test ")   # a space in the path, on purpose
        self.t = Path(self._t.name)

    def tearDown(self):
        self._t.cleanup()


class Validator(unittest.TestCase):
    def test_catches_every_planted_fault(self):
        err, warn, _ = validate_svg.check(FIX / "broken.svg")
        text = "\n".join(err)
        for want in ("no viewBox", "duplicate id 'dup'", "expected a multiple of 2", "does not start with a move",
                     "raster image", "external or embedded", "missing id 'missing'", "no glyphs", "letter-spacing"):
            self.assertIn(want, text)
        self.assertTrue(any("auto-named" in w for w in warn))

    def test_wrong_size(self):
        self.assertTrue(any("expected 10x10" in e for e in validate_svg.check(MASTERS[0], (10, 10))[0]))

    def test_packed_arc_flags(self):
        self.assertIsNone(validate_svg.path_problem("M0 0a5 5 0 0110 10")[0])
        self.assertIsNone(validate_svg.path_problem("M0,0A10.5,10.5 0 0 1 96,1190Z")[0])
        self.assertIsNotNone(validate_svg.path_problem("M0,0A5 5 0 0 1 10")[0])

    def test_gallery_is_clean_vector(self):
        self.assertEqual(len(MASTERS), 19)
        for m in MASTERS:
            with self.subTest(m.parent.name + "/" + m.name):
                self.assertEqual(validate_svg.check(m)[:2], ([], []))


class Layout(unittest.TestCase):
    def test_catches_every_planted_fault(self):
        with render.browser() as b:
            err = "\n".join(review_layout.review(b, FIX / "bad-layout.svg", 40)["errors"])
        for want in ("clipped by the canvas: clipped", "contrast", "over-a and over-b", "inside the 40px margin: edge"):
            self.assertIn(want, err)

    def test_gallery(self):
        import json
        with render.browser() as b:
            for d in sorted(GAL.glob("*/design.json")):
                spec = json.loads(d.read_text(encoding="utf-8"))
                reps = [review_layout.review(b, d.parent / f, spec["review_margin"]) for f in spec["files"]]
                with self.subTest(d.parent.name):
                    self.assertEqual([e for r in reps for e in r["errors"]], [])
                    if len(reps) > 1:
                        self.assertEqual(review_layout.carousel(reps), ([], []))

    def test_lettering_group_may_touch_but_still_needs_contrast(self):
        svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 300"><rect width="400" height="300" fill="#fff"/><g id="%s">'
               '<text id="a" x="40" y="200" font-family="Young Serif" font-size="150" fill="%s">A</text>'
               '<text id="b" x="80" y="200" font-family="Young Serif" font-size="150" fill="#111111">B</text></g></svg>')
        with tempfile.TemporaryDirectory() as t, render.browser() as b:
            p = Path(t) / "l.svg"
            for group, fill, bad in (("words", "#111111", "overlap"), ("lettering-x", "#111111", None), ("lettering-x", "#dddddd", "contrast")):
                p.write_text(svg % (group, fill))
                err = "\n".join(review_layout.review(b, p)["errors"])
                self.assertIn(bad, err) if bad else self.assertEqual(err, "")

    def test_flags_a_dark_design(self):
        svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300"><rect width="300" height="300" fill="%s"/></svg>'
        with tempfile.TemporaryDirectory() as t, render.browser() as b:
            p = Path(t) / "l.svg"
            for fill, bad in (("#14202E", True), ("#FFD02E", False), ("#4B32E0", False)):
                p.write_text(svg % fill)
                self.assertEqual(any("reads dark" in w for w in review_layout.review(b, p)["warnings"]), bad, fill)

    def test_carousel_catches_drift_and_repeats(self):
        bg = np.tile(np.linspace(0, 255, 100)[:, None, None], (1, 100, 3))
        t = lambda x: [{"box": [x, 0, 50, 10], "family": "A"}]
        err, warn = review_layout.carousel([{"size": [1, 1], "texts": t(72), "_bg": bg}, {"size": [1, 1], "texts": t(110), "_bg": bg}])
        self.assertTrue(err and warn)


class Export(Tmp):
    art = GAL / "06-startup-seed-round" / "art.svg"

    def test_png_and_webp_sizes(self):
        for name, scale, size in (("a.png", 1, (1200, 627)), ("b.png", 2, (2400, 1254)), ("c.webp", 1, (1200, 627))):
            r = cli(S / "render.py", self.art, "-o", self.t / name, "--scale", scale)
            self.assertEqual(r.returncode, 0, r.stderr)
            with Image.open(self.t / name) as im:
                self.assertEqual(im.size, size)

    def test_grain_changes_raster_not_master(self):
        before = self.art.read_bytes()
        cli(S / "render.py", self.art, "-o", self.t / "a.png")
        cli(S / "render.py", self.art, "-o", self.t / "g.png", "--grain", ".05")
        d = abs(arr(self.t / "a.png") - arr(self.t / "g.png"))
        self.assertTrue(.5 < d.mean() < 12)
        self.assertEqual(before, self.art.read_bytes())

    def test_colour_is_exact(self):
        cli(S / "render.py", GAL / "11-typographic-noise" / "art.svg", "-o", self.t / "a.png")
        self.assertEqual(tuple(arr(self.t / "a.png")[4, 4]), (0xE2, 0xFF, 0x3B))

    def test_print_pdf_boxes(self):
        from pypdf import PdfReader
        r = cli(S / "render.py", GAL / "04-healthcare-blood-pressure" / "art.svg", "-o", self.t / "p.pdf", "--page", "210x297", "--bleed", 3, "--marks")
        self.assertEqual(r.returncode, 0, r.stderr)
        doc = PdfReader(self.t / "p.pdf")
        self.assertEqual(len(doc.pages), 1)
        p, mm = doc.pages[0], 25.4 / 72
        self.assertAlmostEqual(float(p.trimbox.width) * mm, 210, delta=.05)
        self.assertAlmostEqual(float(p.trimbox.height) * mm, 297, delta=.05)
        self.assertAlmostEqual(float(p.bleedbox.width) * mm, 216, delta=.05)

    def test_carousel_pdf(self):
        from pypdf import PdfReader
        r = cli(S / "render.py", *sorted((GAL / "05-education-carousel").glob("slide-?.svg")), "-o", self.t / "c.pdf")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(len(PdfReader(self.t / "c.pdf").pages), 5)

    def test_refuses_to_distort(self):
        self.assertNotEqual(cli(S / "render.py", self.art, "-o", self.t / "x.pdf", "--page", "210x297").returncode, 0)

    def test_fallback_engine_matches(self):
        import shutil
        if not shutil.which("rsvg-convert"):
            self.skipTest("rsvg-convert not installed")
        for m in MASTERS:
            with self.subTest(m.parent.name + "/" + m.name):
                render.to_png(m, self.t / "a.png")
                render.to_png(m, self.t / "b.png", engine="rsvg")
                self.assertLess((abs(arr(self.t / "a.png") - arr(self.t / "b.png")).max(2) > 60).mean(), .01)


class Type(Tmp):
    def test_tamil_is_shaped(self):
        # In கே the vowel sign is typed second but drawn first.
        font, _, rows = font_kit.shape("கே", "Anek Tamil", 700, 100)
        names = [font.glyph_to_string(r[0]) for r in rows]
        self.assertEqual(len(rows), 2)
        self.assertNotEqual(rows[0][0], font.get_nominal_glyph(ord("க")), names)
        self.assertEqual(rows[1][0], font.get_nominal_glyph(ord("க")), names)

    def test_coverage(self):
        self.assertEqual(font_kit.missing_glyphs("Anek Tamil", "சேர்க்கை நடைபெறுகிறது Admissions"), [])
        self.assertTrue(font_kit.missing_glyphs("Young Serif", "கேள்வி"))

    def test_letters_keep_tamil_clusters(self):
        parts = font_kit.letters("படி", "Anek Tamil", 800, 100)
        self.assertEqual([p[0] for p in parts], ["ப", "டி"])
        self.assertAlmostEqual(sum(p[2] for p in parts), font_kit.measure("படி", "Anek Tamil", 800, 100), places=3)

    def test_fit(self):
        s = font_kit.fit("EVERY LAP", 900, "Big Shoulders", 900)
        self.assertAlmostEqual(font_kit.measure("EVERY LAP", "Big Shoulders", 900, s), 900, delta=2)

    def test_outlined_copies_match_live_text(self):
        for m in MASTERS:
            if "<text" not in m.read_text(encoding="utf-8"):
                continue
            with self.subTest(m.parent.name + "/" + m.name):
                outline_text.convert(m, self.t / "o.svg")
                self.assertNotIn("<text", (self.t / "o.svg").read_text(encoding="utf-8"))
                render.to_png(m, self.t / "a.png")
                render.to_png(self.t / "o.svg", self.t / "b.png")
                self.assertLess((abs(arr(self.t / "a.png") - arr(self.t / "b.png")).max(2) > 60).mean(), .005)


class Brand(Tmp):
    def test_example(self):
        c, err, _ = brand_config.load(ROOT / "assets" / "brand-config.example.json")
        self.assertEqual(err, [])
        self.assertEqual(len(c["_colours"]), 5)

    def test_bad_file(self):
        p = self.t / "b.json"
        p.write_text('{"colours": {"primary": [{"hex": "blue"}]}, "logo": {"file": "no.svg"}, "typography": {"display": {"family": "Nope Sans"}}}')
        _, err, notes = brand_config.load(p)
        self.assertEqual(len(err), 3)
        self.assertTrue(any("Nope Sans" in n for n in notes))

    def test_contrast_reference(self):
        self.assertAlmostEqual(brand_config.contrast("#000000", "#FFFFFF"), 21, places=2)
        self.assertAlmostEqual(brand_config.contrast("#777777", "#FFFFFF"), 4.48, places=2)


class Kit(unittest.TestCase):
    def test_all_shapes_are_valid_paths(self):
        shapes = [vk.limb([(0, 0), (50, 90), (10, 200)], [40, 30, 20]), vk.blob(0, 0, 50, 40), vk.leaf(0, 0, 50, 30),
                  vk.arc_ring(0, 0, 10, 50, 0, 270), vk.circle(5, 5, 5), vk.limb_bands([(0, 0), (90, 90)], 30, 4),
                  vk.head(0, 0)[0], *vk.shoe(0, 0, 0), *[vk.hand(0, 0, 0, 60, p) for p in vk._HANDS],
                  *[vk.hair(vk.head(0, 0)[1], h) for h in vk._HAIR]]
        for d in shapes:
            self.assertIsNone(validate_svg.path_problem(d)[0])

    def test_grain_sits_on_the_shadow_side(self):
        import re
        d = vk.circle(100, 100, 80)
        g = vk.grain(d, (60, 0), .8, 2)
        self.assertEqual(g, vk.grain(d, (60, 0), .8, 2))
        pts = np.array([[float(a), float(b)] for a, b in re.findall(r"M([\d.]+),([\d.]+)", g)])
        self.assertGreater(len(pts), 200)
        self.assertGreater(pts[:, 0].mean(), 115)                              # gathered on the right
        self.assertLess(np.hypot(*(pts - 100).T).max(), 84)                    # and inside the shape

    def test_halftone_grows_towards_the_shadow(self):
        import re
        g = vk.halftone(vk.rect(0, 0, 200, 200), (150, 0), 12)
        dots = np.array([[float(a), float(r)] for a, r in re.findall(r"M([\d.]+),[\d.]+A([\d.]+)", g)])
        self.assertGreater(dots[dots[:, 0] > 150][:, 1].mean(), dots[dots[:, 0] < 100][:, 1].mean())

    def test_no_shadow_where_the_page_cuts_a_shape(self):
        self.assertEqual(vk.grain(vk.Form(vk.rect(-50, -50, 300, 300), canvas=(200, 200)), (40, 40), .8), "")

    def test_zoom_out_keeps_the_anchor_and_the_page_edge(self):
        import re
        doc = vk.Doc(1000, 1000, "t")
        doc.zoom_out(.8, (500, 900))
        tx, ty, s = map(float, re.search(r"translate\(([\d.-]+) ([\d.-]+)\) scale\(([\d.]+)\)", doc.out[-1]).groups())
        self.assertEqual((500 * s + tx, 900 * s + ty), (500, 900))
        self.assertAlmostEqual(doc.page[2] * s + tx, 1000)
        doc.zoom_end()
        self.assertEqual(doc.page, (0, 0, 1000, 1000))

    def test_flags_tight_framing(self):
        svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300"><rect id="background" width="300" height="300" fill="#FFD02E"/><rect id="shop" x="%d" y="%d" width="%d" height="%d" fill="#FF5C9A"/></svg>'
        with tempfile.TemporaryDirectory() as t, render.browser() as b:
            p = Path(t) / "l.svg"
            for box, bad in (((5, 5, 290, 290), True), ((50, 50, 200, 200), False)):
                p.write_text(svg % box)
                self.assertEqual(any("tight framing" in w for w in review_layout.review(b, p)["warnings"]), bad)

    def test_shaded_is_valid_vector(self):
        doc = vk.Doc(200, 200, "t")
        doc.shaded(vk.limb([(40, 40), (150, 150)], 50), "#FF5B22", "arm", "#D42A12", (20, 20), "#FFA25C")
        with tempfile.TemporaryDirectory() as t:
            doc.save(Path(t) / "a.svg")
            self.assertEqual(validate_svg.check(Path(t) / "a.svg")[:2], ([], []))

    def test_blob_is_repeatable(self):
        self.assertEqual(vk.blob(0, 0, 9, 9, seed=3), vk.blob(0, 0, 9, 9, seed=3))


if __name__ == "__main__":
    unittest.main()
