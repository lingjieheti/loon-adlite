"""Exercise the URL regexes and jq programs shipped in iPad-InlineAds.lpx.

Run with Python 3 and a jq executable on PATH, or set JQ to its full path.
These offline fixtures exercise the filters, not the Loon app or its TLS stack.
"""

import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import unittest

from test_suite import Rewrite, WECHAT_IMPRESSION_ACTION, read_sections


PLUGIN = Path(__file__).resolve().parents[1] / "iPad-InlineAds.lpx"
WX_AD = "https://mp.weixin.qq.com/mp/getappmsgad"
WX_EXT = "https://mp.weixin.qq.com/mp/getappmsgext"
WEB_FEED = "https://api.bilibili.com/x/web-interface/wbi/index/top/feed/rcmd"
BIG_ID = 123456789012345678901234567891


def read_rules():
    return [Rewrite.parse(line) for line in read_sections(PLUGIN)["rewrite"]]


class InlineAds(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rules = read_rules()
        cls.jq = os.environ.get("JQ") or shutil.which("jq")
        if not cls.jq:
            raise RuntimeError("Install jq or set JQ to the path of its executable.")

    def matching_rules(self, url):
        return [rule for rule in self.rules if rule.matches(url)]

    def rewrite(self, url, source):
        rules = self.matching_rules(url)
        self.assertEqual(len(rules), 1, f"Expected exactly one rule for {url}")
        program = rules[0].jq
        self.assertTrue(program, f"Expected a jq response for {url}")
        run = subprocess.run(
            [self.jq, "-c", program],
            input=json.dumps(source),
            encoding="utf-8",
            capture_output=True,
            timeout=10,
        )
        self.assertEqual(run.returncode, 0, run.stderr)
        return json.loads(run.stdout)

    def check_result(self, url, source, expected):
        # JSON serialization also distinguishes false from 0 and true from 1.
        wanted = json.dumps(expected, sort_keys=True)
        result = self.rewrite(url, source)
        self.assertEqual(json.dumps(result, sort_keys=True), wanted)
        self.assertEqual(json.dumps(self.rewrite(url, result), sort_keys=True), wanted)

    def test_url_scope(self):
        for url in (WX_AD, WX_EXT):
            for suffix in ("", "?a=1&b=2"):
                with self.subTest(url=url + suffix):
                    self.assertEqual(len(self.matching_rules(url + suffix)), 1)
            for near in (
                url + "-new", url + "/child", url.replace("https://", "http://"),
                url.replace(".com/", ".com.example.org/"),
                url.replace(".com/", ".com@other.example/"),
            ):
                with self.subTest(url=near):
                    self.assertEqual(self.matching_rules(near), [])
        for near in (
            "https://mp.weixin.qq.com/mp/relatedarticle",
            "https://mp.weixin.qq.com/cgi-bin/bizlogin",
            "https://mp.weixin.qq.com/s?next=/mp/getappmsgad",
            "https://app.bilibili.com/x/v2/feed/index/story/cart",
            "https://app.bilibili.com/x/v2/splash/show",
            "https://app.bilibili.com/x/v2/splash/brand/list",
            "https://app.bilibili.com/x/v2/splash/event/list2",
            "https://api.bilibili.com/x/v2/splash/list",
            "https://app.bilibili.com/x/v2/splash/listing?mobi_app=ipad",
            "https://api.bilibili.com/x/player/wbi/playurl",
            "https://api.bilibili.com/x/web-interface/index/top/feed/rcmd",
        ):
            with self.subTest(url=near):
                self.assertEqual(self.matching_rules(near), [])

    def test_response_guards_and_mitm_hosts(self):
        text = PLUGIN.read_text(encoding="utf-8-sig")
        hosts = re.findall(r"^hostname\s*=\s*(.+)$", text, re.I | re.M)
        self.assertEqual(len(hosts), 1)
        self.assertEqual(
            {entry.strip() for entry in hosts[0].split(",")},
            {"mp.weixin.qq.com"},
        )
        for url in (WX_AD, WX_EXT):
            rule, = self.matching_rules(url)
            self.assertTrue(rule.jq)
            self.assertIsNotNone(rule.mime)
            for status in (201, 204, 403, 500):
                self.assertFalse(rule.matches(url, status=status))
            for good in ("application/json", "Application/JSON; charset=utf-8"):
                self.assertTrue(rule.matches(url, mime=good))
            for bad in ("text/html; charset=UTF-8", "application/grpc", "application/jsonp",
                        "text/javascript", "text/plain", "application/octet-stream", ""):
                self.assertFalse(rule.matches(url, mime=bad))
        self.assertEqual(len(self.rules), 4)
        self.assertEqual(sum(bool(rule.jq) for rule in self.rules), 1)
        self.assertEqual(sum(rule.phase == "request" for rule in self.rules), 2)
        self.assertEqual(sum(rule.action == WECHAT_IMPRESSION_ACTION for rule in self.rules), 1)

    def test_wechat_preserves_article_fields(self):
        source = {
            "base_resp": {"ret": 0, "errmsg": "ok"},
            "advertisement_num": 2,
            "advertisement_info": [{"id": 11}, {"id": 12}],
            "appmsgstat": {"read_num": 234, "like_num": 9},
            "can_comment": True,
            "future_id": BIG_ID,
        }
        expected = {**source, "advertisement_num": 0, "advertisement_info": []}
        for url in (WX_AD, WX_EXT):
            with self.subTest(url=url):
                self.check_result(url + "?scene=1", source, expected)

    def test_wechat_unknown_shapes_and_errors(self):
        examples = [
            {"base_resp": {"exportkey_token": "", "ret": -2}},
            {"base_resp": {"ret": 1}, "advertisement_num": 1, "advertisement_info": [1]},
            {"appmsgstat": {"ret": 13}, "advertisement_num": 1, "advertisement_info": [1]},
            {"ret": -1, "advertisement_num": 1, "advertisement_info": [1]},
            {"advertisement_num": "1", "advertisement_info": [1]},
            {"advertisement_num": False, "advertisement_info": [1]},
            {"advertisement_num": -1, "advertisement_info": [1]},
            {"advertisement_num": 1, "advertisement_info": {"items": [1]}},
            {"advertisement_num": 1}, {"advertisement_info": [1]}, {"article": BIG_ID}, [],
        ]
        for url in (WX_AD, WX_EXT):
            for payload in examples:
                with self.subTest(url=url, payload=payload):
                    self.check_result(url, payload, payload)

    def test_wechat_token_only_base_response(self):
        source = {
            "base_resp": {"wxtoken": 777}, "appmsgstat": {"ret": 0, "read_num": 19},
            "advertisement_num": 1, "advertisement_info": [{"id": BIG_ID}],
        }
        expected = {**source, "advertisement_num": 0, "advertisement_info": []}
        self.check_result(WX_EXT, source, expected)

    def test_web_home_details_and_playback_pass_through(self):
        for url in (
            WEB_FEED, WEB_FEED + "?fresh_type=4",
            "https://api.bilibili.com/x/web-interface/view?aid=411978753",
            "https://api.bilibili.com/x/player/wbi/playurl?avid=411978753&cid=1423365216",
            "https://api.bilibili.com/pgc/player/web/playurl?ep_id=42",
        ):
            with self.subTest(url=url):
                self.assertEqual(self.matching_rules(url), [])


if __name__ == "__main__":
    unittest.main(verbosity=2)
