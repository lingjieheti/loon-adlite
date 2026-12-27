"""Check the narrowly scoped Baidu ad rules and preserve ordinary map and Tieba services."""
import unittest
from urllib.parse import urlsplit

import test_suite as shared


class ContentAppAds(unittest.TestCase):
    def test_baidu_mobile_ad_logs_are_rejected_without_decryption(self):
        reports = ("https://mobads-logs.baidu.com/dz.zb", "https://mobads-logs.baidu.com/brwhis.log")
        for name in ("iPad-AdLite.lpx", "iPad-AdSuite.lpx"):
            sections = shared.read_sections(shared.ROOT / name)
            decrypted = {host.strip() for line in sections.get("mitm", ())
                         for host in line.partition("=")[2].split(",")}
            for url in reports:
                with self.subTest(plugin=name, url=url):
                    host = urlsplit(url).hostname
                    self.assertIn(f"DOMAIN,{host},REJECT", sections["rule"])
                    self.assertNotIn(host, decrypted)

    def test_baidu_ad_endpoints_leave_location_navigation_and_forums_available(self):
        for name in ("iPad-AdLite.lpx", "iPad-AdSuite.lpx"):
            rules = shared.read_sections(shared.ROOT / name)["rule"]
            blocked = shared.rejected_hosts(rules)
            self.assertTrue({"afd.baidu.com", "afdconf.baidu.com"} <= blocked)
            self.assertTrue(blocked.isdisjoint({
                "baidu.com", "map.baidu.com", "newclient.map.baidu.com", "api.map.baidu.com",
                "lc.map.baidu.com", "httpdns.baidubce.com", "tiebac.baidu.com", "tieba.baidu.com",
                "passport.baidu.com", "afd.baidu.com.example.org", "www.baidu.com", "pan.baidu.com",
                "mobads-logs.baidu.com.example.org", "sub.mobads-logs.baidu.com",
            }))
            self.assertNotIn("180.76.76.200", blocked)
