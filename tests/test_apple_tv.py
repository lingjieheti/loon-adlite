"""Check Home routing and independent ad hosts in the tvOS plugin."""

from fnmatch import fnmatchcase
from ipaddress import ip_address, ip_network
import unittest

from test_privacy import TV_PLUGIN
from test_readme import RAW
from test_suite import ROOT, read_sections


class AppleTV(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        sections = read_sections(ROOT / TV_PLUGIN)
        cls.rules = [line.split(",") for line in sections["rule"]]
        cls.bypass = {}
        for line in sections["general"]:
            name, _, value = line.partition("=")
            cls.bypass[name.strip()] = value.strip().split(",")

    def matches_bypass(self, setting, host):
        patterns = self.bypass[setting]
        try:
            address = ip_address(host)
        except ValueError:
            return any(fnmatchcase(host, pattern) for pattern in patterns if "/" not in pattern)
        return any(address in ip_network(pattern) for pattern in patterns if "/" in pattern)

    def action(self, host):
        for kind, value, action, *_ in self.rules:
            if kind == "DOMAIN" and host == value:
                return action
            if kind == "DOMAIN-SUFFIX" and (host == value or host.endswith("." + value)):
                return action
            if kind == "IP-CIDR6" and ":" in host and ip_address(host) in ip_network(value):
                return action
        return None

    def test_local_accessory_and_bonjour_addresses(self):
        local = ("hub.local", "camera.local", "localhost", "10.1.2.3", "172.16.1.8",
                 "192.168.1.44", "169.254.8.9")
        for host in local:
            with self.subTest(host=host):
                self.assertTrue(self.matches_bypass("bypass-tun", host))
                self.assertTrue(self.matches_bypass("skip-proxy", host))
        self.assertTrue(self.matches_bypass("bypass-tun", "224.0.0.251"))
        for host in ("100.64.0.9", "172.32.1.1", "1.1.1.1", "224.0.0.252", "device.local.example"):
            with self.subTest(host=host):
                self.assertFalse(self.matches_bypass("bypass-tun", host))
                self.assertFalse(self.matches_bypass("skip-proxy", host))

    def test_home_cloud_services_and_local_ipv6_direct(self):
        for host in ("fd42:1234::12", "fe80::1", "ff02::fb", "courier.push.apple.com",
                     "identity.ess.apple.com", "gateway.apple-cloudkit.com", "setup.icloud.com",
                     "setup.icloud.com.cn", "home.icloud.apple.com", "camera.icloud-content.com",
                     "gateway.apzones.com"):
            with self.subTest(host=host):
                self.assertEqual(self.action(host), "DIRECT")

    def test_ads_use_exact_hosts_and_playback_keeps_existing_policy(self):
        lite = read_sections(ROOT / "iPad-AdLite.lpx")["rule"]
        ad_hosts = [value for _, value, action, *_ in self.rules if action == "REJECT"]
        # Mobile subscriptions leave Tanx untouched. Keep the tvOS list unchanged.
        tv_only = {h for h in ad_hosts if f"DOMAIN,{h},REJECT" not in lite}
        self.assertEqual(tv_only, {"ef-dongfeng.tanx.com"})
        for host in ad_hosts:
            with self.subTest(host=host):
                self.assertEqual(self.action(host), "REJECT")
                self.assertIsNone(self.action(f"cdn.{host}"))
        for host in ("play.itunes.apple.com", "uts-api.itunes.apple.com", "www.apple.com",
                     "www.youtube.com", "pubads.g.doubleclick.net", "dai.google.com",
                     "rr1---sn-a5mekn7s.googlevideo.com", "api.bilibili.com", "app.bilibili.com",
                     "grpc.biliapi.net", "vv.video.qq.com", "v.youku.com", "cache.video.iqiyi.com",
                     "api-global.netflix.com", "streamingdisney.net", "1.1.1.1",
                     "2606:4700:4700::1111", "fakeicloud.com", "push.apple.com.example"):
            with self.subTest(host=host):
                self.assertIsNone(self.action(host))

    def test_television_guide_lists_the_published_plugin_url(self):
        guide = (ROOT / "APPLE-TV.md").read_text(encoding="utf-8")
        url = RAW + TV_PLUGIN
        self.assertIn(f"\n{url}\n", guide)
        self.assertIn(f"\n{url}, enabled=true\n", guide)
