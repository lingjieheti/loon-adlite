"""Check the published plugins' declared network permissions without loading Loon or using the network."""

import re
import unittest
from unittest.mock import Mock

import test_suite as shared


INLINE_HOSTS = frozenset({"mp.weixin.qq.com"})
REVIEWED_HOSTS = INLINE_HOSTS | frozenset("""
    bdsp-x.jd.com im-x.jd.com t-dsp.pinduoduo.com
    api3-core-c.amemv.com api3-normal-c.amemv.com api.amemv.com
    api.weibo.cn api.coolapk.com mop.meituan.com wmapi.meituan.com
    rms.meituan.com
    api.pinduoduo.com
    amap-aos-info-nogw.amap.com edith.xiaohongshu.com
    rec.xiaohongshu.com api.zhihu.com cards.iqiyi.com t7z.cupid.iqiyi.com
    cdn-xyk-app.bankofbeijing.com.cn
    api-ios.zhipin.com
    homefront.qunar.com
""".split())
TV_PLUGIN = "AppleTV-AdLite.lpx"
TV_LOCAL_BYPASS = "10.0.0.0/8,172.16.0.0/12,192.168.0.0/16,169.254.0.0/16"
TV_GENERAL = [
    f"bypass-tun = {TV_LOCAL_BYPASS},224.0.0.251/32,localhost,*.local",
    f"skip-proxy = {TV_LOCAL_BYPASS},localhost,*.local",
]
TV_DIRECT = [
    "IP-CIDR6,fc00::/7,DIRECT,no-resolve",
    "IP-CIDR6,fe80::/10,DIRECT,no-resolve",
    "IP-CIDR6,ff02::fb/128,DIRECT,no-resolve",
    "DOMAIN-SUFFIX,push.apple.com,DIRECT",
    "DOMAIN-SUFFIX,ess.apple.com,DIRECT",
    "DOMAIN-SUFFIX,apple-cloudkit.com,DIRECT",
    "DOMAIN-SUFFIX,icloud.com,DIRECT",
    "DOMAIN-SUFFIX,icloud.com.cn,DIRECT",
    "DOMAIN-SUFFIX,icloud.apple.com,DIRECT",
    "DOMAIN-SUFFIX,icloud-content.com,DIRECT",
    "DOMAIN-SUFFIX,apzones.com,DIRECT",
]
TV_AD_HOSTS = frozenset("""
    hbopenbid.pubmatic.com grid-bidder.criteo.com tlx.3lift.com
    mi.gdt.qq.com pgdt.gtimg.cn adsmind.apdcdn.tc.qq.com adsmind.gdtimg.com
    adx-open-service.youku.com yk-ssp.ad.youku.com ef-dongfeng.tanx.com
""".split())
MOBILE_DIRECT_PROFILES = {"iPad-AdLite.lpx", "iPad-AdSuite.lpx"}
MOBILE_UNTOUCHED = frozenset(shared.TAOBAO_MESSAGE_HOSTS) | {
    "baichuan-sdk.alicdn.com", "baichuan-sdk.taobao.com", "hybrid.miniapp.taobao.com",
    "wcp.taobao.com", "login.m.taobao.com", "online-msgacs.m.taobao.com",
    "opehs.tanx.com", "ef-dongfeng.tanx.com", "ifs.tanx.com",
}
PROFILES = {
    "iPad-AdSuite.lpx": {"rule", "rewrite", "mitm"},
    "iPad-InlineAds.lpx": {"rewrite", "mitm"},
    "iPad-AdLite.lpx": {"rule"},
    TV_PLUGIN: {"general", "rule"},
}
METADATA = {"name", "desc", "author", "date", "loon_version", "homepage"}
JQ_STRING = re.compile(r'"(?:\\.|[^"\\])*"')
JQ_IO = re.compile(r"(?<![\w.$])(?:import|include|module|env|input|inputs|debug|stderr)\b"
                   r"|\$(?:ENV|httpClient|task|httpAPI)\b")


def protected_mobile_host(host):
    return host in MOBILE_UNTOUCHED or shared.matches_domain_suffix(host, shared.DJI_SUFFIXES)


def audit(path):
    sections = shared.read_sections(path)
    if set(sections) != PROFILES[path.name]:
        raise ValueError(f"{path.name}: unexpected plugin sections {list(sections)}")
    systems = []
    for raw in path.read_text(encoding="utf-8-sig").splitlines():
        line = raw.strip()
        if line.startswith("#!"):
            key, separator, value = line[2:].partition("=")
            key = key.strip()
            if path.name == TV_PLUGIN and separator and key == "system":
                systems.append(value.strip())
            elif not separator or key not in METADATA:
                raise ValueError(f"{path.name}: unreviewed plugin directive {key}")
    rules = sections.get("rule", [])
    if path.name == TV_PLUGIN:
        if systems != ["tvOS"] or sections["general"] != TV_GENERAL:
            raise ValueError(f"{path.name}: unexpected platform or LAN bypass scope")
        if rules[:len(TV_DIRECT)] != TV_DIRECT:
            raise ValueError(f"{path.name}: unexpected Home-related direct routes")
        rules = rules[len(TV_DIRECT):]
    elif path.name in MOBILE_DIRECT_PROFILES:
        if rules[:len(shared.DJI_DIRECT)] != shared.DJI_DIRECT:
            raise ValueError(f"{path.name}: unexpected mobile direct routes")
        rules = rules[len(shared.DJI_DIRECT):]
    hosts = []
    for rule in rules:
        host = shared.rejected_host(rule)
        if host is None:
            raise ValueError(f"{path.name}: expected a local reject for one exact domain: {rule}")
        if path.name in MOBILE_DIRECT_PROFILES and protected_mobile_host(host):
            raise ValueError(f"{path.name}: reject targets a protected mobile host: {host}")
        hosts.append(host)
    if path.name == TV_PLUGIN and (set(hosts) != TV_AD_HOSTS or len(hosts) != len(TV_AD_HOSTS)):
        raise ValueError(f"{path.name}: unexpected Apple TV ad host set")
    if "mitm" in sections:
        declaration, = sections["mitm"]
        key, _, value = declaration.partition("=")
        hosts = [host.strip() for host in value.split(",")]
        allowed = INLINE_HOSTS if path.name == "iPad-InlineAds.lpx" else REVIEWED_HOSTS
        if key.strip() != "hostname" or len(hosts) != len(set(hosts)) or not set(hosts) <= allowed:
            raise ValueError(f"{path.name}: unexpected TLS decryption declaration: {declaration}")
        if path.name in MOBILE_DIRECT_PROFILES and any(protected_mobile_host(host) for host in hosts):
            raise ValueError(f"{path.name}: TLS decryption targets a protected mobile host")
    rewrite_lines = sections.get("rewrite", [])
    if shared.WECHAT_IMPRESSION_MOCK in rewrite_lines:
        if (path.name not in {"iPad-InlineAds.lpx", "iPad-AdSuite.lpx"}
                or rewrite_lines.count(shared.WECHAT_IMPRESSION_MOCK) != 1):
            raise ValueError(f"{path.name}: unexpected inline WeChat acknowledgement")
    for line in rewrite_lines:
        rule = shared.Rewrite.parse(line)
        if rule.jq:
            # A quoted asset URL is data. jq string interpolation can itself contain executable filters.
            code = JQ_STRING.sub(lambda m: m[0] if r"\(" in m[0] else '""', rule.jq)
            if JQ_IO.search(code):
                raise ValueError(f"{path.name}: external input, logging or client reference in jq")


class PluginPrivacy(unittest.TestCase):
    def test_every_published_plugin_has_only_its_reviewed_permissions(self):
        self.assertEqual({p.relative_to(shared.ROOT).as_posix() for p in shared.ROOT.rglob("*.lpx")},
                         set(PROFILES))
        self.assertEqual(len(REVIEWED_HOSTS), 22)
        for name in PROFILES:
            with self.subTest(name=name):
                audit(shared.ROOT / name)

    def test_changes_that_expand_permissions_are_rejected(self):
        for name, before, after in (
            ("iPad-AdLite.lpx", "DOMAIN-SUFFIX,dji.com,DIRECT", "DOMAIN-SUFFIX,com,DIRECT"),
            ("iPad-AdSuite.lpx", "DOMAIN-SUFFIX,dji.com,DIRECT", "DOMAIN-SUFFIX,dji.com,PROXY"),
            ("iPad-AdSuite.lpx", "DOMAIN-SUFFIX,dji.com,DIRECT", "DOMAIN-SUFFIX,dji.com,DIRECT\nDOMAIN,account.dji.com,REJECT"),
            ("iPad-AdLite.lpx", "DOMAIN,googleads.g.doubleclick.net,REJECT", "DOMAIN,account.dji.com,REJECT"),
            ("iPad-AdLite.lpx", "[Rule]", "[General]\nbypass-tun = *.taobao.com\n[Rule]"),
            ("iPad-AdSuite.lpx", "[Rule]", "[General]\nskip-proxy = 0.0.0.0/0\n[Rule]"),
            ("iPad-AdLite.lpx", "[Rule]", "[General]\nreal-ip = acs.m.taobao.com\n[Rule]"),
            ("iPad-AdSuite.lpx", "[Rule]", "[General]\ndns-server = 1.1.1.1\n[Rule]"),
            ("iPad-AdLite.lpx", "DOMAIN,googleads.g.doubleclick.net,REJECT", "DOMAIN-SUFFIX,taobao.com,DIRECT"),
            ("iPad-AdSuite.lpx", "DOMAIN,googleads.g.doubleclick.net,REJECT", "DOMAIN-SUFFIX,m.taobao.com,DIRECT"),
            ("iPad-AdLite.lpx", "[Rule]", "[Rule]\nDOMAIN-SUFFIX,example.org,REJECT"),
            ("iPad-AdLite.lpx", "[Rule]", "[Rule]\nDOMAIN,*.example.org,REJECT"),
            ("iPad-AdLite.lpx", "[Rule]", "[Rule]\nDOMAIN,example.org,PROXY"),
            ("iPad-AdLite.lpx", "#!author", "#!system = tvOS\n#!author"),
            ("iPad-AdLite.lpx", "[Rule]", "[MitM]\nhostname = example.org\n[Rule]"),
            ("iPad-AdSuite.lpx", "[Rule]", "[Remote Rule]\nhttps://example.org/rules\n[Rule]"),
            ("iPad-AdSuite.lpx", "[Rule]", "[Script]\nhttp-request .* script-path=https://example.org/log.js\n[Rule]"),
            ("iPad-AdSuite.lpx", "#!author", "#!icon = https://example.org/pixel.png\n#!author"),
            ("iPad-AdSuite.lpx", "hostname = mp.weixin.qq.com", "hostname = *.weixin.qq.com"),
            ("iPad-AdSuite.lpx", "hostname = mp.weixin.qq.com,", "hostname = api.example.org,"),
            ("iPad-InlineAds.lpx", "hostname =", "hostname = api.m.jd.com,"),
            ("iPad-AdSuite.lpx", "then reject(404)", "then redirect(https://example.org/log)"),
            ("iPad-AdSuite.lpx", "then reject(404)", "then reject(404) | request.header.set(\"X\", \"y\")"),
            ("iPad-InlineAds.lpx", "then response.json.jq(", "then response.body.mock("),
            ("iPad-InlineAds.lpx", "def ok:", 'include "external"; def ok:'),
            ("iPad-InlineAds.lpx", "def ok:", "$httpClient.get | def ok:"),
            (TV_PLUGIN, "#!system = tvOS", "#!system = iOS,tvOS"),
            (TV_PLUGIN, "#!system = tvOS", "#!system = tvOS\n#!system = tvOS"),
            (TV_PLUGIN, "[General]", "[General]\ndns-server = 1.1.1.1"),
            (TV_PLUGIN, "10.0.0.0/8", "0.0.0.0/0"),
            (TV_PLUGIN, "fc00::/7", "::/0"),
            (TV_PLUGIN, "push.apple.com", "apple.com"),
            (TV_PLUGIN, "tlx.3lift.com", "play.itunes.apple.com"),
            (TV_PLUGIN, "[Rule]", "[Script]\n[Rule]"),
            (TV_PLUGIN, "[Rule]", "[MitM]\nhostname = *.icloud.com\n[Rule]"),
        ):
            with self.subTest(name=name, change=after):
                path = shared.ROOT / name
                original = path.read_text(encoding="utf-8-sig")
                self.assertIn(before, original)
                changed = Mock()
                changed.name = name
                changed.read_text.return_value = original.replace(before, after, 1)
                with self.assertRaises(ValueError):
                    audit(changed)

    def test_taobao_routing_and_tanx_interception_cannot_return(self):
        previous = ",".join(shared.TAOBAO_TRANSPORT_HOSTS)
        options = [f"{key} = {previous}" for key in ("bypass-tun", "skip-proxy", "real-ip")]
        for name in MOBILE_DIRECT_PROFILES:
            original = (shared.ROOT / name).read_text(encoding="utf-8-sig")
            fixture = Mock()
            fixture.name = name
            for option in ["", *options]:
                fixture.read_text.return_value = original.replace("[Rule]", f"[General]\n{option}\n[Rule]", 1)
                with self.subTest(plugin=name, option=option), self.assertRaises(ValueError):
                    audit(fixture)
            marker = shared.DJI_DIRECT[-1]
            self.assertIn(marker, original)
            for host in sorted(MOBILE_UNTOUCHED):
                for action in ("DIRECT", "REJECT"):
                    changed = f"{marker}\nDOMAIN,{host},{action}"
                    fixture.read_text.return_value = original.replace(marker, changed, 1)
                    with self.subTest(plugin=name, host=host, action=action), self.assertRaises(ValueError):
                        audit(fixture)
                if name == "iPad-AdSuite.lpx":
                    fixture.read_text.return_value = original.replace("hostname =", f"hostname = {host},", 1)
                    with self.subTest(plugin=name, mitm=host), self.assertRaises(ValueError):
                        audit(fixture)

    def test_dji_direct_routes_match_domain_boundaries(self):
        for name in MOBILE_DIRECT_PROFILES:
            with self.subTest(plugin=name):
                rules = shared.read_sections(shared.ROOT / name)["rule"]
                suffixes = [rule.split(",")[1] for rule in rules
                            if rule.startswith("DOMAIN-SUFFIX,") and rule.endswith(",DIRECT")]
                self.assertEqual(len(suffixes), 15)
                for host in ("dji.com", "account.dji.com", "fh.dji.com", "dl.djicdn.com",
                             "www.dji.com.cn", "www.skypixel.com", "www.djiops.com"):
                    self.assertTrue(shared.matches_domain_suffix(host, suffixes), host)
                for host in ("notdji.com", "dji.com.example.org", "api.openai.com",
                             "goofish.com", "alipay.com", "aliyuncs.com", "amazonaws.com"):
                    self.assertFalse(shared.matches_domain_suffix(host, suffixes), host)

    def test_inline_acknowledgement_is_confined_to_one_reviewed_get(self):
        line = shared.WECHAT_IMPRESSION_MOCK
        for before, after in (
            (r"mp\.weixin\.qq\.com", r".*\.qq\.com"),
            ("advertisement_report", "ad_complaint"),
            ("report_type=1", "report_type=[0-9]+"),
            ('${request.method} == "GET"', '${request.method} == "POST"'),
            (' && ${request.method} == "GET"', ""),
            ("response if", "request if"),
            ('{"ret":0}', '{"ret":1}'),
            ('{"ret":0}', '${request.header[\'Cookie\']}'),
            ('"json"', '"html"'),
            ("200)", "302)"),
            ("response.body.mock(", "response.body.mock_file("),
            ("200)", '200) | response.header.set("X-Loon", "1")'),
        ):
            with self.subTest(change=after):
                self.assertIn(before, line)
                with self.assertRaises(ValueError):
                    shared.Rewrite.parse(line.replace(before, after, 1))

        for name in ("iPad-AdSuite.lpx", "iPad-InlineAds.lpx", "iPad-AdLite.lpx"):
            fixture = Mock()
            fixture.name = name
            original = (shared.ROOT / name).read_text(encoding="utf-8-sig")
            if name == "iPad-AdLite.lpx":
                fixture.read_text.return_value = original + "\n[Rewrite]\n" + line
            else:
                self.assertIn(line, original)
                fixture.read_text.return_value = original.replace(line, line + "\n" + line, 1)
            with self.subTest(plugin=name), self.assertRaises(ValueError):
                audit(fixture)

    def test_informational_links_and_literal_asset_urls_are_allowed(self):
        path = shared.ROOT / "iPad-InlineAds.lpx"
        fixture = Mock()
        fixture.name = path.name
        fixture.read_text.return_value = '#!homepage = https://example.org/docs\n' + path.read_text(
            encoding="utf-8-sig"
        ).replace("def ok:", 'def asset: . == "https://cdn.example.org/input"; def ok:', 1)
        audit(fixture)


if __name__ == "__main__":
    unittest.main()
