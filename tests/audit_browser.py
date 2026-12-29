"""Local audit UI regression tests. Run with Python + Playwright on Chromium or WebKit."""
import os
from pathlib import Path
import unittest

from playwright.sync_api import sync_playwright

URL = (Path(__file__).resolve().parents[1] / "audit.html").as_uri()


class AuditBrowser(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pw = sync_playwright().start()
        engine = os.environ.get("AUDIT_BROWSER", "chromium")
        cls.browser = getattr(cls.pw, engine).launch(
            **({"channel": "chrome"} if engine == "chromium" else {})
        )

    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.pw.stop()

    def setUp(self):
        self.p = self.browser.new_page(locale="zh-CN")
        self.p.set_default_timeout(4000)
        self.errors = []
        self.p.on("pageerror", lambda error: self.errors.append(str(error)))
        self.p.on("request", lambda r: self.errors.append(r.url) if r.url.startswith("http") else None)
        self.p.goto(URL)

    def tearDown(self):
        self.p.close()
        self.assertEqual(self.errors, [])

    def test_pagination_print_and_keyboard(self):
        p = self.p
        rows = p.locator("#records tr")
        self.assertEqual(rows.count(), 25)
        p.click("#later")
        self.assertEqual(p.input_value("#page"), "2")
        p.click("#earlier")
        p.select_option("#page", "41")
        self.assertEqual(rows.count(), 13)
        self.assertTrue(p.is_disabled("#next"))
        p.click("#prev")
        p.click("#next")
        self.assertEqual(p.input_value("#page"), "41")
        p.keyboard.press("/")
        self.assertTrue(p.locator("#query").evaluate("e=>e===document.activeElement"))
        p.fill("#query", "１２３０６ .LPX")
        self.assertIn("12306.lpx", rows.first.inner_text())
        p.keyboard.press("Escape")
        self.assertEqual(p.input_value("#page"), "1")
        p.select_option("#size", "50")
        self.assertEqual(rows.count(), 50)
        p.click('#verified [value="0"]')
        p.evaluate("window.dispatchEvent(new Event('beforeprint'))")
        self.assertEqual(rows.count(), 254)
        p.evaluate("window.dispatchEvent(new Event('afterprint'))")
        self.assertEqual(rows.count(), 50)
        p.click("#reset")
        p.select_option("#size", "all")
        self.assertEqual(rows.count(), 1013)
        self.assertEqual(p.locator('#records a[rel="noopener noreferrer"]').count(), 1013)

    def test_filters_and_unknown(self):
        p = self.p
        for feature, expected in [("mitm",569), ("remote",91), ("rewrite",531)]:
            p.select_option("#feature", feature)
            self.assertIn("共 %d 项" % expected, p.inner_text("#count"))
        p.select_option("#feature", "none")
        p.click('#verified [value="0"]')
        self.assertTrue(p.is_visible("#empty"))
        self.assertIn("未知", p.inner_text("#empty"))
        p.click("#clear")
        p.select_option("#kind","规则集")
        self.assertEqual(p.locator("#records tr").count(), 11)
        p.select_option("#source","Repcz")
        self.assertEqual(p.locator("#records tr").count(), 1)
        p.fill("#query", "<nonsense>")
        self.assertTrue(p.is_visible("#empty"))
        p.click("#clear")
        p.fill("#query", "哔哩哔哩")
        self.assertGreater(p.locator("#records tr").count(), 0)

    def test_responsive_layout(self):
        p = self.p
        p.select_option("#size", "all")
        for width in (320, 375, 390, 768, 851, 1024, 1440):
            p.set_viewport_size({"width":width, "height":900})
            self.assertLessEqual(p.evaluate("document.documentElement.scrollWidth"), width)
            self.assertEqual(p.evaluate("document.querySelector('.details').scrollWidth <= document.querySelector('.details').clientWidth"), True)

    def test_source_navigation_across_sizes(self):
        p = self.p
        p.set_viewport_size({"width": 1440, "height": 900})
        side = p.locator("#sources")
        self.assertTrue(side.is_visible())
        p.select_option("#kind", "规则集")
        self.assertEqual(side.locator('[value=""] span').inner_text(), "11")
        side.locator('[value="Repcz"]').click()
        self.assertEqual(p.input_value("#source"), "Repcz")
        self.assertEqual(p.locator("#records tr").count(), 1)
        p.set_viewport_size({"width": 375, "height": 812})
        self.assertFalse(side.is_visible())
        self.assertEqual(p.input_value("#source"), "Repcz")
        p.select_option("#source", "")
        p.set_viewport_size({"width": 1440, "height": 900})
        self.assertEqual(side.locator('[aria-pressed=true]').get_attribute("value"), "")
        self.assertEqual(p.locator("#records tr").count(), 11)
        p.click("#reset")
        self.assertEqual(side.locator('[value=""] span').inner_text(), "1,013")

    def test_without_scripts(self):
        p = self.browser.new_page(java_script_enabled=False)
        try:
            p.goto(URL)
            self.assertEqual(p.locator("#records tr").count(), 1013)
            self.assertFalse(p.is_visible("#filters"))
        finally:
            p.close()


if __name__ == "__main__":
    unittest.main()
