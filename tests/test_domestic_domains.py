"""Verify that domestic app ad hosts stay separate from adjacent content and account services."""
import unittest
from urllib.parse import urlsplit

from test_suite import ROOT, Rewrite, matches_domain_suffix, read_sections, rejected_hosts


# Reviewed ad hosts paired with ordinary services from the same app or publisher.
APP_HOSTS = (
    (("ad.bwton.com",), ("api.bwton.com", "www.bwton.com", "ossclient.bwton.com")),
    (("adsfile.bssdlbig.kugou.com", "adsfilebssdlbig.ali.kugou.com"),
     ("webfs.yun.kugou.com", "bssdlbig.kugou.com", "ali.kugou.com")),
    (("mobilead.kuwo.cn",), ("www.kuwo.cn", "antiserver.kuwo.cn")),
    (("ads-img-bak.xhscdn.com", "ads-vp5.xhscdn.com"),
     ("sns-webpic-qc.xhscdn.com", "sns-webpic-bak.xhscdn.com", "sns-video-bd.xhscdn.com")),
    (("cdn-ad.wtzw.com",), ("cdn.qimao.com", "www.qimao.com")),
    (("ad-sdk-config.youdao.com",), ("dict.youdao.com", "openapi.youdao.com")),
    (("ads3-normal.zijieapi.com", "ads3-normal-hl.zijieapi.com",
      "ads5-normal.zijieapi.com", "ads5-normal-hl.zijieapi.com"),
     ("fanqienovel.com", "api5-normal-lf.fqnovel.com", "p3-tt.byteimg.com")),
    (("adstats.tencentmusic.com", "tmeadcomm.y.qq.com"),
     ("common6.y.qq.com", "y.qq.com", "u.y.qq.com", "isure.stream.qqmusic.qq.com")),
    (("adbox.sina.com.cn",), ("news.sina.com.cn", "api.weibo.com")),
    (("hbopenbid.pubmatic.com",), ("www.pubmatic.com", "help.pubmatic.com")),
    (("video-dsp.pddpic.com",), ("img.pddpic.com", "video.pddpic.com", "mobile.yangkeduo.com")),
    (("ad.api.moji.com", "adlaunch.moji.com"), ("wwwapi.moji.com", "api.moji.com")),
    (("adx.hupu.com",), ("nba.hupu.com", "m.hupu.com")),
    (("advertise.baicizhan.com", "advertise.baicizhan.org"),
     ("passport.baicizhan.com", "reading.baicizhan.com")),
    (("adpai.thepaper.cn",), ("image.thepaper.cn", "audios.thepaper.cn")),
    (("cdn-new-ad.wtzw.com",), ("cdn.qimao.com", "zuozhe.qimao.com")),
    (("api-ad-product.huxiu.com",), ("www.huxiu.com",)),
    (("adse.ximalaya.com", "adse.wsa.ximalaya.com"), ("api.ximalaya.com", "audio.xmcdn.com")),
    (("ads.service.kugou.com", "adserviceretry.kugou.com"), ("gateway.kugou.com", "webfs.yun.kugou.com")),
    (("ad.qingting.fm", "ad-cdn.qingting.fm"), ("api.open.qingting.fm", "gw-main-prd.qingting.fm")),
    (("api.newad.ifeng.com",), ("news.ifeng.com", "i.ifeng.com")),
    (("impservice.dictapp.youdao.com", "dsp-impr2.youdao.com"), ("dict.youdao.com", "openapi.youdao.com")),
    (("bj.imp.voiceads.cn",), ("imeclient.openspeech.cn", "www.xfyun.cn")),
)


class DomesticDomainRules(unittest.TestCase):
    def test_pubmatic_video_scripts_pass_while_the_auction_is_blocked(self):
        scripts = (
            # Fox Sports: https://whogetsmydata.com/scan/142177
            "https://ads.pubmatic.com/AdServer/js/pwt/157184/1404/pwt.js",
            # Zee Business: https://www.zeebiz.com/_next/static/chunks/pages/_app-3048931f2ca93b71.js
            "https://ads.pubmatic.com/AdServer/js/pwt/158141/10819/pwt.js",
        )
        auction = "https://hbopenbid.pubmatic.com/translator?source=ow-client"
        for name in ("iPad-AdLite.lpx", "iPad-AdSuite.lpx"):
            sections = read_sections(ROOT / name)
            routes = [entry.split(",") for entry in sections["rule"]]
            exact = {host for kind, host, _ in routes if kind == "DOMAIN"}
            suffixes = {host for kind, host, _ in routes if kind == "DOMAIN-SUFFIX"}
            decrypted = {host.strip() for line in sections.get("mitm", [])
                         for host in line.partition("=")[2].split(",")}
            rewrites = [Rewrite.parse(line) for line in sections.get("rewrite", [])]
            with self.subTest(plugin=name, url=auction):
                self.assertIn(f"DOMAIN,{urlsplit(auction).hostname},REJECT", sections["rule"])
            for script in scripts:
                with self.subTest(plugin=name, url=script):
                    host = urlsplit(script).hostname
                    self.assertNotIn(host, exact)
                    self.assertFalse(matches_domain_suffix(host, suffixes))
                    self.assertNotIn(host, decrypted)
                    self.assertFalse(any(rule.matches(script, mime="application/javascript") for rule in rewrites))

    def test_both_subscriptions_block_only_the_named_ad_hosts(self):
        for name in ("iPad-AdLite.lpx", "iPad-AdSuite.lpx"):
            sections = read_sections(ROOT / name)
            domains = rejected_hosts(sections["rule"])
            intercepted = {h.strip() for line in sections.get("mitm", [])
                           for h in line.partition("=")[2].split(",")}
            for ads, keep in APP_HOSTS:
                with self.subTest(plugin=name, ads=ads):
                    self.assertTrue(set(ads) <= domains)
                    self.assertTrue(intercepted.isdisjoint((*ads, *keep)))
                    self.assertTrue(domains.isdisjoint(keep))
                    for host in ads:
                        parent = host.split(".", 1)[1]
                        self.assertNotIn(parent, domains)
                        self.assertNotIn("example." + host, domains)
            self.assertNotIn("p.kuaidi100.com", intercepted)
            self.assertEqual("t-dsp.pinduoduo.com" in intercepted, name == "iPad-AdSuite.lpx")
            self.assertTrue(domains.isdisjoint({"www.autohome.com.cn", "www.58.com",
                                                "da.mgtv.com", "t-dsp.pinduoduo.com"}))

    def test_basic_filters_leave_shared_gateways_and_images_unblocked(self):
        # Some shared APIs have narrowly scoped rewrites in the suite. Neither may be blocked outright.
        keep = {
            "edith.xiaohongshu.com", "rec.xiaohongshu.com",
            "mapi.m.jd.com", "img2.360buyimg.com", "ccc-x.jd.com", "t-dsp.pinduoduo.com",
            "wximg.wxs.qq.com", "wxa.wxs.qq.com", "p3-tt.byteimg.com", "cpro.baidustatic.com",
            "pos.baidu.com", "cbjs.baidu.com", "outlook.live.com", "aserver-heyi.m.taobao.com",
        }
        for name in ("iPad-AdLite.lpx", "iPad-AdSuite.lpx"):
            sections = read_sections(ROOT / name)
            intercepted = {h.strip() for line in sections.get("mitm", [])
                           for h in line.partition("=")[2].split(",")}
            allowed = {"edith.xiaohongshu.com", "rec.xiaohongshu.com", "t-dsp.pinduoduo.com"}
            with self.subTest(plugin=name):
                self.assertFalse(keep & rejected_hosts(sections["rule"]))
                self.assertEqual(keep & intercepted, allowed if name == "iPad-AdSuite.lpx" else set())
