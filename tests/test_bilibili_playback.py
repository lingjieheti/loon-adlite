"""Offline checks of Bilibili playback traffic against the three shipped plugins."""

import unittest
from urllib.parse import urlsplit

from test_suite import ROOT, Rewrite, read_sections


SUBSCRIPTIONS = ("iPad-AdLite.lpx", "iPad-InlineAds.lpx", "iPad-AdSuite.lpx")
# Public sample IDs. Signed playback query strings and media URLs are not needed for these checks.
VIDEOS = (("BV17x411w7KC", 279786), ("BV1GJ411x7h7", 137649199), ("BV1xx411c7mD", 62131))
PLAYBACK_URLS = (
    "https://api.bilibili.com/pgc/player/web/v2/playurl?ep_id=267851&cid=125463156",
    "https://api.bilibili.com/pugv/player/web/playurl?ep_id=1",
    "https://api.live.bilibili.com/xlive/web-room/v2/index/getRoomPlayInfo?room_id=6",
    "https://api.bilibili.tv/intl/gateway/web/playurl",
    # App story recommendations return BVID, video URI and player_args (aid/cid).
    "https://app.bilibili.com/x/v2/feed/index/relate/story?aid=170001",
    "https://app.bilibili.com/x/v2/feed/index/story?aid=455017605",
    # Client HTTPDNS request, without its signature: https://github.com/AdguardTeam/AdguardFilters/issues/224314
    "http://httpdns.bilivideo.com/resolve?host=api.biliapi.net&query=4%2C6",
    # Observed CDN hostnames paired with synthetic paths; real media URLs expire.
    "https://cn-hbyc-ct-01-05.bilivideo.com/video/example.m4s",
    "https://cn-hbyc-ct-01-01.bilivideo.com/audio/example.m4s",
    "https://upos-sz-estghw.bilivideo.com/video/example.mp4",
    "https://upos-sz-mirrorcos.bilivideo.com/audio/example.m4s",
    # Host and port from a public client capture, paired with unsigned example paths:
    # https://github.com/V1Eerie/bilibili-accelerator-loon/blob/7ecfda43d545c2fa9cf4006af145d6d9ef243343/test/fixtures/urls.json
    "https://xy111x6x14x3xy.mcdn.bilivideo.cn:8082/v1/resource/upgcxcode/example.m4s",
    "https://dvh0031e.edge.mountaintoys.cn:4483/upgcxcode/example.m4s",
    "https://example-node.edge.mountaintoys.cn/video/example.mp4",
    "https://d1--cn-gotcha104.bilivideo.com/live/example.m3u8",
)

# The protocol collection identifies both the native and failover hosts and links the RPC definitions.
# https://github.com/sessionhu/bilibili-API-collect/blob/f5263d04570c9dcd1d1554a0c67651c532fe1b6a/grpc_api/readme.md
# https://github.com/pskdje/bilibili-API-collect/blob/271b123a083698bf576101c21f534b3418768a43/grpc_api/bilibili/app/viewunite/v1/viewunite.proto#L10-L19
GRPC_HOSTS = ("grpc.biliapi.net", "app.bilibili.com")
GRPC_METHODS = (
    "bilibili.app.playerunite.v1.Player/PlayViewUnite",
    "bilibili.app.playurl.v1.PlayURL/PlayView",
    "bilibili.pgc.gateway.player.v2.PlayURL/PlayView",
    "bilibili.cheese.gateway.player.v1.PlayURL/PlayView",
    "bilibili.app.viewunite.v1.View/View",
)


class BilibiliPlayback(unittest.TestCase):
    def setUp(self):
        self.plugins = {}
        for name in SUBSCRIPTIONS:
            sections = read_sections(ROOT / name)
            blocked = {rule.split(",")[1] for rule in sections.get("rule", [])}
            decrypted = {host.strip() for line in sections.get("mitm", [])
                         for host in line.partition("=")[2].split(",")}
            rewrites = [Rewrite.parse(line) for line in sections.get("rewrite", [])]
            self.plugins[name] = blocked, decrypted, rewrites

    def assert_bypasses_plugins(self, url, **options):
        host = urlsplit(url).hostname
        for name, (blocked, decrypted, rewrites) in self.plugins.items():
            with self.subTest(plugin=name, url=url):
                self.assertNotIn(host, blocked)
                self.assertNotIn(host, decrypted)
                self.assertFalse(any(rule.matches(url, **options) for rule in rewrites))

    def test_playback_hosts_and_media_bypass_the_plugin(self):
        urls = list(PLAYBACK_URLS)
        for bvid, cid in VIDEOS:
            urls.extend((
                f"https://api.bilibili.com/x/web-interface/view?bvid={bvid}",
                f"https://api.bilibili.com/x/player/playurl?bvid={bvid}&cid={cid}",
                f"https://api.bilibili.com/x/player/wbi/playurl?bvid={bvid}&cid={cid}",
            ))
        for url in urls:
            self.assert_bypasses_plugins(url)

    def test_native_and_failover_grpc_bypass_the_plugin(self):
        for host in GRPC_HOSTS:
            for rpc in GRPC_METHODS:
                self.assert_bypasses_plugins(f"https://{host}/{rpc}", method="POST", mime="application/grpc")

    def test_retired_app_rewrites_leave_original_responses_intact(self):
        for name, (_, _, rewrites) in self.plugins.items():
            for path in ("/x/v2/feed/index", "/x/v2/feed/index/story", "/x/v2/splash/list"):
                for suffix in ("", "?mobi_app=ipad&platform=ios"):
                    url = "https://app.bilibili.com" + path + suffix
                    with self.subTest(plugin=name, url=url):
                        self.assertFalse(any(rule.matches(url) for rule in rewrites))
