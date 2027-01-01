# 常用 App 去广告的覆盖范围

iPhone 和 iPad 共用[懒人版订阅](README.md#安装)。懒人版和轻量版按完整主机名拦截 97 个固定广告主机和 5 个上游同步主机，合计 102 个。两版都保留 15 条大疆域名后缀直连规则。域名规则无需证书。懒人版另有 28 条原生复写，并列出 22 个需要在本机进行 HTTPS 解密的完整主机名。广告主机数会随审核后的上游更新而变化。同一款 App 可能从多个渠道投放广告，规则数量不能换算为拦截率。[当前订阅内容](iPad-AdSuite.lpx) · [大疆直连来源](SOURCES.md#大疆服务直连)

按 App 查看正常业务入口、保留的规则和实机验证边界，请参阅[连接兼容性复核](COMPATIBILITY.md)。

## 基础去广告

轻量版和懒人版都内置了精选规则，使用其中一份即可。对照秋风 Only.Ads 1.7.9，12 月 12 日的更新在原有 45 个重合主机的基础上补入 15 个，当时两份清单重合 60 个。12 月 13 日因网页视频兼容性撤下 `ads.pubmatic.com` 后，该批保留 14 个。12 月 20 日加入八维通广告 SDK 的请求主机后，重合数回到 60 个。[12 月 12 日的更新](https://github.com/lingjieheti/loon-adlite/pull/41)

| 场景 | 12 月 12 日补入且目前仍拦截的完整主机名 |
| --- | --- |
| 小红书开屏素材 | `ads-img-bak.xhscdn.com`、`ads-vp5.xhscdn.com` |
| 酷我与酷狗 | `mobilead.kuwo.cn`、`adsfile.bssdlbig.kugou.com`、`adsfilebssdlbig.ali.kugou.com` |
| 腾讯音乐 | `adstats.tencentmusic.com`、`tmeadcomm.y.qq.com` |
| 番茄小说 | `ads3-normal.zijieapi.com`、`ads3-normal-hl.zijieapi.com`、`ads5-normal.zijieapi.com`、`ads5-normal-hl.zijieapi.com` |
| 七猫、有道和新浪 | `cdn-ad.wtzw.com`、`ad-sdk-config.youdao.com`、`adbox.sina.com.cn` |

12 月 27 日加入百度移动广告日志主机 `mobads-logs.baidu.com` 和腾讯优量汇竞胜通知主机 `win.gdt.qq.com`。两者都在秋风旧版和 1.8.0 中。当前两版各有 62 条完整主机名与 Only.Ads 1.8.0 重合，已计入上方的 102 条。广告画面仍可能出现。[请求样本与来源](SOURCES.md#百度和腾讯广告上报)

秋风 Only.Ads 1.8.0 共 684 条，含 654 个精确域名、13 条 IP 规则、13 条域名后缀和 4 条关键词。筛选时仅考虑完整主机名。`wcp.taobao.com`、`hybrid.miniapp.taobao.com`、`baichuan-sdk.taobao.com`、`baichuan-sdk.alicdn.com` 及 Tanx 相关主机未纳入拦截或解密。京东商品图、拼多多回调和微信素材也没有整域拦截。原有拼多多图片回调仍按路径和请求类型判断。

若同时开启外部清单，它仍可能拒绝这些请求。请先停用独立的「基础去广告」，保留一份插件，再重连 Loon 和重开淘宝。部分广告会保留，依赖广告解锁的内容也可能受影响。[主机来源](SOURCES.md#基础去广告的筛选依据) · [淘宝消息排查](#淘宝消息排查)

## 网页广告

- **Google 视频直播和点播**。部分播放器需要从 `pubads.g.doubleclick.net` 取得 HLS 或 DASH 播放清单。轻量版和懒人版均允许访问这个共用主机，也允许它承载的广告请求。随节目合流的广告仍可能播放。[Google 播放清单地址](https://support.google.com/admanager/answer/7299051?hl=en) · [公开测试流](https://developers.google.com/ad-manager/dynamic-ad-insertion/streams) · [EasyList 的直播放行规则](https://github.com/easylist/easylist/blob/27076a68237ad6a4eebb00b190439473c926ea03/easylist/easylist_allowlist.txt#L530)

- **网页竞价广告**。轻量版和懒人版继续拦截 PubMatic 的 `hbopenbid.pubmatic.com` 以及 Criteo 和 TripleLift 的指定竞价主机。`tlx.3lift.com` 用于 Prebid 的浏览器竞价，AdAway 也收录了这个完整主机名。同一广告位可能向其他广告商询价。[PubMatic](https://github.com/prebid/Prebid.js/blob/9902b20d730d4b4afb13d09256e059a73f929e70/modules/pubmaticBidAdapter.js#L25) · [Criteo](https://github.com/prebid/Prebid.js/blob/9902b20d730d4b4afb13d09256e059a73f929e70/modules/criteoBidAdapter.js#L27) · [TripleLift](https://github.com/prebid/Prebid.js/blob/9902b20d730d4b4afb13d09256e059a73f929e70/modules/tripleliftBidAdapter.js#L10) · [AdAway](https://github.com/AdAway/adaway.github.io/blob/f39ba0a523564447dfa94e40327c1a14c02304dc/hosts.txt#L81)
- **网页视频与 PubMatic**。Zee Business 的视频页从 `ads.pubmatic.com` 加载竞价脚本，播放器在收到竞价回调后才开始加载正片。Fox Sports Australia 有启用过滤后视频无法播放的反馈，AdGuard 在 iOS 上为该站放行了 PWT 和其他播放器请求。两份移动订阅现将整个主机交给原有网络配置处理，因此该主机上的广告投放和追踪请求也可能发出。当前尚未在 iPhone 或 iPad 上验证这些网站的播放结果。[Zee Business 视频页](https://www.zeebiz.com/videos) · [播放器代码](https://www.zeebiz.com/_next/static/chunks/2497.ddf60a4615e85578.js) · [Fox Sports 原始反馈](https://github.com/AdguardTeam/AdguardFilters/issues/247017) · [AdGuard iOS 规则](https://github.com/AdguardTeam/AdguardFilters/blob/25349b96bf8f9b9cb47d65dcc628d8d63be74fc1/BaseFilter/sections/allowlist.txt#L204-L209)
- **百度联盟展示广告**。AMP 的百度广告组件从 `dup.baidustatic.com` 加载广告脚本，EasyList China 也将其列为广告主机，因此插件精确拦截该主机。另一个广告主机 `cpro.baidustatic.com` 有四个网站的指定脚本放行例外，因此留给能识别来源网页和路径的浏览器过滤器处理。[AMP 百度广告组件](https://github.com/ampproject/amphtml/blob/29d4f68e5a1017ed5d63e3086b219b4b25a41332/ads/vendors/baidu.js#L16-L35) · [EasyList China 主机规则](https://github.com/easylist/easylistchina/blob/7efab892b13dc99ed81f1995887a9c0f79510362/easylistchina.txt#L7928) · [网站例外](https://github.com/easylist/easylistchina/blob/7efab892b13dc99ed81f1995887a9c0f79510362/easylistchina.txt#L15828-L15829)
- **Pornhub 网页**。Loon 另拦 `a.adtng.com` 和 `ads.trafficjunky.net`。页面内嵌广告、同源投放及拼入正片的片段仍可能出现。这两条全局规则也会影响其他网站。EasyList 允许 `hanime.tv` 的部分嵌入框架访问 `adtng.com/get/`；若框架实际使用 `a.adtng.com`，Loon 的域名拦截仍会生效。尚未验证该站的实际播放影响。[域名清单](https://github.com/v2ray/domain-list-community/blob/564849233e2fa3a33e71a4b02dd51bcc7a9bc1a8/data/category-ads#L74-L81) · [TrafficJunky 广告位](https://www.trafficjunky.com/advertiser/ad-formats) · [EasyList 框架例外](https://github.com/easylist/easylist/blob/68a1b6472a6954f713eb62f3919ca7b8301f5ab4/easylist/easylist_allowlist.txt#L489)
- **Safari 页面清理**。可选助手通过站点专用 CSS 隐藏部分侧栏、移动播放页广告容器及明确标记的投放元素。它可以清掉部分广告占位，无法识别已经拼进视频的广告。该功能需用支持用户脚本的扩展单独安装。[网页助手](web/pornhub.user.js)

离线测试核对上述广告主机的精确匹配，并检查主域、共享 CDN、相似主机和正常视频路径。当前缺少这些广告位在 iPad 上的实机命中记录，也未测量启用前后的吞吐量。[域名回归测试](tests/test_suite.py)

**开源规则如何搭配**。2026-11-21 比对的 HaGeZi Multi LIGHT 快照含 91,706 个不同域名。项目更新前的 43 个广告主机中，21 个与该清单完全相同，另有 11 个落在它列出的父域之下。这个数字反映清单重叠程度。Loon 订阅只保留选定的完整主机；需要处理普通网页里的横幅和空位时，可以在 Safari 里选用 AdGuard 的基础和中文过滤器，让浏览器应用页面规则和网站例外。[对比用的插件版本](https://github.com/lingjieheti/loon-adlite/blob/ae273c03c32c98f7dafe938aed4e05fdcfd9045a/iPad-AdLite.lpx) · [HaGeZi 固定快照](https://github.com/hagezi/dns-blocklists/blob/6033fe872ee360ff34da5a9e826558030938fc7e/wildcard/light-onlydomains.txt) · [Safari 可选设置](web/README.md#普通网页仍有横幅或广告空位)

## 微信与 QQ 广告监测

**微信公众文章。** 懒人版复用 `mp.weixin.qq.com` 的本机 HTTPS 解密。规则依据第三方仓库留存的旧版微信文章页面脚本，只在指定路径和参数匹配时，在设备上直接应答。

| 匹配的请求 | 处理方式 |
| --- | --- |
| `/mp/ad_report` 的 `action=see_report` | 对带广告标识的已知像素 GET 在本机返回小图片，涵盖滚动至广告特定位置及广告可见 500、1000、2000 毫秒的上报。[可见位置与时长](https://github.com/pomestyle/Weixin_Pilgrim/blob/e58122cef49c3668782623c82ba9fc1e405d491a/src/main/resources/static/fhdf/index42f400.js#L1617-L1627) |
| `/mp/advertisement_report` 的 `action=extra_report` | 对已识别的附加上报在本机返回空 JSON 对象。这条路径用于记录点击时间或递交累积的曝光时长。[点击计时](https://github.com/stellarkey/912_project/blob/688e74dabb40b4ffd1ca47a9d8a72495c77b6ddb/1%20%E6%8B%9B%E7%94%9F%E4%BF%A1%E6%81%AF/%21%E6%8B%9B%E7%94%9F%E6%A6%82%E5%86%B5/%E3%80%90%E9%95%9C%E5%83%8F%E3%80%91%E7%8E%8B%E9%81%93%E5%9C%A8%E7%BA%BF/%E7%8E%8B%E9%81%93%E5%9C%A8%E7%BA%BF_files/report42f400.js#L227-L242) · [曝光计时](https://github.com/stellarkey/912_project/blob/688e74dabb40b4ffd1ca47a9d8a72495c77b6ddb/1%20%E6%8B%9B%E7%94%9F%E4%BF%A1%E6%81%AF/%21%E6%8B%9B%E7%94%9F%E6%A6%82%E5%86%B5/%E3%80%90%E9%95%9C%E5%83%8F%E3%80%91%E7%8E%8B%E9%81%93%E5%9C%A8%E7%BA%BF/%E7%8E%8B%E9%81%93%E5%9C%A8%E7%BA%BF_files/report42f400.js#L291-L307) |
| `/mp/advertisement_report` 的 `report_type=1` | 对带有广告与跟踪标识的主曝光请求，在本机返回 `{"ret":0}`。公开页面把这个值视为上报成功，可避免它将同一次曝光重新入队。[曝光回调](https://github.com/pomestyle/Weixin_Pilgrim/blob/e58122cef49c3668782623c82ba9fc1e405d491a/src/main/resources/static/fhdf/index42f400.js#L1484-L1526) |

主点击上报（`report_type=2`）、广告落地页、投诉和「阅读原文」（`report_type=3`）继续按原流程处理。已有文章广告列表过滤继续处理已知广告字段。同份页面脚本还会通过原生桥接接口 `JSAPI.invoke("adDataReport")` 另行报告曝光。该调用未给出原生客户端的网络目的地，其覆盖情况和当前版本的实际命中均待验证。[原生桥接调用](https://github.com/pomestyle/Weixin_Pilgrim/blob/e58122cef49c3668782623c82ba9fc1e405d491a/src/main/resources/static/fhdf/index42f400.js#L1485-L1495) · [广告点击流程](https://github.com/pomestyle/Weixin_Pilgrim/blob/e58122cef49c3668782623c82ba9fc1e405d491a/src/main/resources/static/fhdf/index42f400.js#L1638-L1689) · [阅读原文流程](https://github.com/zhangdaiscott/jeewx/blob/dc6755e3d3793e4eb15ad99307a850881f0ea2ea/jeewx/src/main/webapp/plug-in/weixin/core/wx-article/appmsg1ef0d1.js#L25-L42)

**QQ 空间及腾讯广告 SDK。** 轻量版和懒人版按完整域名拦截 `rpt.gdt.qq.com` 的广告曝光报告和 `sdkreport.e.qq.com` 的广告 SDK 上报。QQ 空间的公开抓包记录识别出了曝光路径 `/creative_view`，另一份移动端记录还列出 SDK 的 `/link_event`。其他 App 若请求相同主机，也会命中这两条规则。QQ 当前客户端的实际命中仍待验证。[QQ 空间抓包规则](https://github.com/Aioneas/Surge/blob/1e69025a373d31153a46f8e48facf898eb27ac14/Module/qqzone.adblock.aioneas.sgmodule#L9-L22) · [曝光与 SDK 上报路径](https://github.com/Aioneas/Surge/blob/1e69025a373d31153a46f8e48facf898eb27ac14/Module/qqzone.adblock.aioneas.sgmodule#L49-L54) · [另一份移动端记录](https://github.com/xudazhu1/QuantumultX-/blob/e01472c5954b1eeb7291a68a84ba310b1eb8e582/qmkg.conf#L5-L6)

同样按完整域名拦截 `t.gdt.qq.com`。腾讯发布的 iOS 转化 SDK 使用该主机的 `/conv/sdk/spa/conv`，应用通过这条路径从设备上报广告转化。广告主服务器之间的归因回传不经过设备上的 Loon，仍可发生。[腾讯 iOS SDK 接入说明](https://qzonestyle.gtimg.cn/open_proj/gdt_gw/cms/uploads/ios-sdk-v1.4.pdf) · [官方 SDK 下载](https://imgcache.qq.com/qzone/biz/gdt/dev/sdk/ios/release/GDT_iOS_Track_SDK.zip) · [腾讯转化回传说明](https://qzonestyle.gtimg.cn/open_proj/gdt_gw/cms/uploads/conversion-api2-1108-.pdf)

腾讯优量汇在广告竞价胜出后可向 `win.gdt.qq.com/win_notice.fcg` 回传结果。两版均拦截该主机。[竞胜接口说明](SOURCES.md#百度和腾讯广告上报)

上述四个上报主机的所有路径均受域名规则约束，包括使用 `?ADTAG=` 的请求。EasyList China 为 `qq.com` 网站列有这项通用放行。插件保留聊天、推送、登录和支付的共用主机，以及有具体路径放行记录的 `c.gdt.qq.com`、`v.gdt.qq.com`。广告主配置的第三方点击监测仍可能生效。[网页放行规则](https://github.com/easylist/easylistchina/blob/560a345168f36ca2bfbbf3280b0037451d6e3c80/easylistchina.txt#L15813-L15820) · [点击与统计路径的例外](https://github.com/xinggsf/Adblock-Plus-Rule/blob/65eb7d27b0716e6c92c9fddb8bc316aadc048e75/rule.txt#L264-L265) · [腾讯关于点击监测的说明](https://tencentads.com/Faqlist/Detail/397)

## 独立投放主机补漏

| 场景 | 拦截范围与证据 |
| --- | --- |
| 1RTB 广告 SDK | sdk.1rtb.net 和 zlsdk.1rtb.net。PICOOC 的公开 iOS 记录和山东校园规则都指向 /sdk/req_ad。匿名探测两者均返回 204。[PICOOC 开屏记录](https://ntnas.top/archives/52/) · [山东校园请求记录](https://github.com/fmz200/wool_scripts/blob/7bc19e8b57b4a67ecefade790574472de69074d0/Loon/plugin/split/partS/ShanDongXiaoYuan.lpx#L22-L25) |
| 猫眼电影小程序 | ad.maoyan.com 的独立弹窗及横幅广告。该主机的 /api/position/detail 匿名返回 HTTP 200 与广告位参数错误。电影海报和业务请求使用各自入口。[广告位接口](https://ad.maoyan.com/api/position/detail) · [早期请求记录](https://t.me/Aa28413761/851) |
| 小红书 | ads-img-al.xhscdn.com 的广告图片，补充此前已列入的图片和视频广告主机。[客户端报告](https://github.com/AdguardTeam/AdguardFilters/issues/207497) · [iOS 对照记录](https://www.v2ex.com/t/1151745) |

## 短视频和购物广告监测

| 场景 | 拦截范围 | 正常功能与证据边界 |
| --- | --- | --- |
| 穿山甲广告 SDK | 轻量版和懒人版均拦截 `log-api.pangolin-sdk-toutiao.com`、`log-api.pangolin-sdk-toutiao-b.com` 两个日志主机，无需证书。 | 使用穿山甲的 App 访问这两个主机时生效。抖音主 App 的推荐、直播和视频播放走各自接口，当前版本使用哪些原生广告监测接口仍待实机确认。[穿山甲日志主机清单](https://github.com/TG-Twilight/AWAvenue-Ads-Rule/blob/3b96f6337ee05400d5be302f7e9bdd5188839b82/Filters/AWAvenue-Ads-Rule-Loon.module#L549-L550) |
| 京东广告曝光像素 | 懒人版匹配 `im-x.jd.com/dsp/np` 上依次含 `log` 和 `v=404` 的 GET，在本机返回 1×1 GIF。 | 公开商品搜索样例中的 3 个曝光地址全部命中。与它们成对出现的 3 个 `ccc-x.jd.com/dsp/nc` 点击地址均放行。京东商品、领券和结算请求仍走原路径。[曝光及点击样例](https://github.com/justoneapi-official/justoneapi-python/blob/fe5fb527f8b1b791635957d24280290155601a4c/docs/api-examples/getApiJdSearchItemListV2.json#L2662-L2663) · [网页请求记录，第 125 页](https://internet.hactcm.edu.cn/fileservice/network/file/2024/2/26/133534299256773962.pdf#page=125) |
| 拼多多广告联盟 | 懒人版仅在 GET 访问 `t-dsp.pinduoduo.com/dspcb/i/mrk_union` 且浏览器随请求发送 `Sec-Fetch-Dest: image` 时，在本机返回 1×1 GIF。 | 路径来自快递 100 适配。页面跳转、普通 fetch 和未携带图片标记的原生请求均放行。拼多多主 App 是否通过网页图片调用这个回调仍待确认，商品视频、订单和支付有独立的放行用例。[快递 100 适配](https://github.com/fmz200/wool_scripts/blob/7bc19e8b57b4a67ecefade790574472de69074d0/Loon/plugin/split/partK/KuaiDi100.lpx#L154-L158) · [AdGuard 维护者跟帖](https://github.com/AdguardTeam/AdguardFilters/issues/225770#issuecomment-4045419446) |

京东和拼多多的两条购物回调规则均在发出请求前匹配，其他方法及相邻业务路径继续转发。使用懒人版并启用 HTTPS 解密后，这两个回调主机的其他流量也可能在设备上解密。本次已离线检查公开样例和合成请求。两台设备上当前版本的广告命中、播放体验、下单流程和网速尚未实测。

## 淘宝站内消息

收到淘宝无法发送消息的反馈后，轻量版和懒人版都撤下了以下六条精确直连规则，也不再向 Loon 追加 `bypass-tun`、`skip-proxy` 或 `real-ip`。这些连接交回你原有的配置处理。主配置和其他插件中的规则仍可能生效。[刷新与排查](#淘宝消息排查)

| 用途 | 完整主机名 | 已撤下的设置 |
| --- | --- | --- |
| 网络调度、消息候选主机、旺旺连接 | `amdc.m.taobao.com`、`msgacs.m.taobao.com`、`wss-cntaobao.dingtalk.com` | 真实 IP、绕过隧道与 HTTP 代理、精确直连。 |
| 共享 MTOP 网关及网页会话登录 | `acs.m.taobao.com`、`guide-acs.m.taobao.com`、`h5api.m.taobao.com` | 精确直连。 |

淘宝的[旺旺网页入口](https://market.m.taobao.com/app/im/chat/index.html)及[聊天脚本](https://g.alicdn.com/im/chat-core/0.0.59/js/index.js)包含登录令牌接口和生产 WebSocket 主机。公开的[网关误拦记录](https://github.com/badmojr/1Hosts/issues/2851)涉及物流。网页实现、DNS 别名和接口可达性都不能证明当前 iOS 客户端的实际收发路径。

两版还撤下了 `opehs.tanx.com` 和 `ef-dongfeng.tanx.com` 的精确域名拦截。懒人版不再为 `ifs.tanx.com` 启用 HTTPS 解密，也不再对 `/display_ifs` 的指定曝光请求返回 404。相关广告或监测请求可能恢复。现有证据无法确定哪条规则与消息故障有关。[旧版规则来源](SOURCES.md#淘宝与-tanx-已撤下的规则) · [插件合并说明](https://nsloon.app/docs/Plugin/) · [网络设置](https://nsloon.app/docs/General/)

淘宝 10.70.0 的消息收发仍待真机复测。[淘宝移动端调度研究](https://opendl.ifip-tc6.org/db/conf/networking/networking2023/1570888373.pdf) · [AMDC 拦截反馈](https://github.com/Loyalsoldier/clash-rules/issues/392) · [消息主机 DNS 记录](https://github.com/pymumu/smartdns/issues/2385) · [淘宝私信实现](https://github.com/cv-cat/catbus/blob/0e4418467abbb5e6318d3adea67141058bdb665a/docs/upstream-map.md#L72) · [Loon 规则顺序](https://nsloon.app/docs/Rule/)

## 抖音主 App

这两条规则针对中国版抖音主 App 的推荐流和候选开屏路径。曾用于签名播放的 aweme.snssdk.com 保留原始 HTTPS 连接。2026-11-21 查到的中国区 App Store 版本为 **41.2.0**。上游分析的是 iOS **30.3.0** 的安装包，测试使用合成响应；更早的字段实现只标注支持到 16.2.0。目前缺少 41.2.0 的 iPhone 或 iPad 广告响应和实机命中记录，实际使用的主机、路径和编码可能已经变化。抖音极速版及国际版 TikTok 另用各自客户端。[中国区 App Store](https://apps.apple.com/cn/app/id1142110895) · [30.3.0 静态证据](https://github.com/belcheckyoung/Belcheck-QX-AdBlock/blob/12a4f9a5d21dd7efbf35b6b4d0e7e28889d6d24c/Docs/DouyinAdClean.md#L25-L53) · [旧版适配说明](https://github.com/Choler/Surge/blob/3d9d3ed61676cd0e3f309156e47e60f509ae612a/Module/douyin.sgmodule#L1-L15)

- **主机范围**仅为 `api3-core-c.amemv.com`、`api3-normal-c.amemv.com`、`api.amemv.com`。这些是共享 API 主机。开启解密后，发往这些主机的其他 HTTPS 请求也可能在本机经过 TLS 解密；插件只在指定路径执行复写。
- **推荐信息流**仅匹配 `/aweme/v1/feed` 和 `/aweme/v2/feed`。HTTP 200 的 JSON 须包含数值 `status_code=0` 和顶层 `aweme_list` 数组。仅当同页还含可识别的非广告作品或直播时，才过滤广告。作品取 `aweme_id`，直播取 `room_id`、`live_room.id` 或 `live_room.id_str`，这些标识须为正整数字样。过滤时只移除直接条目中 `is_ads` 为布尔 `true` 或数值 `1` 的对象。纯广告页、广告以外只有占位项的页面，以及找不到可识别作品或直播的页面均原样保留，避免翻页后只剩空白。带货和本地生活标记本身不会触发删除。其余条目的顺序、分页游标和预取字段保留。没有上述广告标记时直接返回，无需重新构造数组。[历史广告标记](https://github.com/Choler/Surge/blob/3d9d3ed61676cd0e3f309156e47e60f509ae612a/Script/douyin.js#L27-L43)
- **定向请求与编码**。查询参数名为 `aweme_id` 或 `aweme_ids` 的定向请求跳过处理。参数名含百分号编码时也跳过，避免改动指定作品。只有参数值含编码时，普通推荐仍按上述条件过滤。分享及其他视频路径、带明确失败标记的响应、Protobuf 等二进制响应和结构未知的 JSON 均保留。[上游数据格式边界](https://github.com/belcheckyoung/Belcheck-QX-AdBlock/blob/12a4f9a5d21dd7efbf35b6b4d0e7e28889d6d24c/Docs/DouyinAdClean.md#L47-L65)
- **候选开屏接口**共有五个完整路径，分别为`/api/ad/v1/splash/stock`、`/api/ad/v16/splash/preload`、`/api/ad/splash/stock/realtime/v14`、`/api/ad/splash/stock/realtime/v15`、`/api/ad/splash/aweme/v15`。路径出自旧安装包；与前述三个主机的组合是基于静态配置的预防性匹配，缺少各组合的运行时捕获。拒绝请求后仍可能有本地倒计时、缓存画面或重试等待。[候选路径与证据](https://github.com/belcheckyoung/Belcheck-QX-AdBlock/blob/12a4f9a5d21dd7efbf35b6b4d0e7e28889d6d24c/Rewrite/DouyinAdClean.snippet#L9-L17)

## 美团

美团部分包含 4 条原生复写，涉及 3 个完整主机名。美团的独立广告主机继续由域名规则拦截。[域名依据](https://github.com/fmz200/wool_scripts/blob/7bc19e8b57b4a67ecefade790574472de69074d0/Loon/plugin/split/partM/Meituan.lpx#L12-L22)

| 场景 | 规则匹配与处理 | 验证边界 |
| --- | --- | --- |
| 美团主 App 开屏 | `mop.meituan.com/api/entryModule/startupPicture`。在匹配的 JSON 中，只清空 `resource` 或 `resourcesMap` 下名为 `startupPicArea` 的数组，兼容相应对象位于顶层或 `data` 中的结构。 | 上游注明适配 12.67.403。当前 iPad 客户端尚无实机命中记录。首页其他弹窗和分发路径可能继续显示。[上游版本](https://github.com/ZenmoFeiShi/Qx/blob/5df3cafc468419e7b58b0f4a1b75df0786ab1c67/MT.snippet#L1-L3) · [请求路径](https://github.com/ZenmoFeiShi/Qx/blob/5df3cafc468419e7b58b0f4a1b75df0786ab1c67/MT.snippet#L60-L63) · [结构](https://github.com/ZenmoFeiShi/Qx/blob/5df3cafc468419e7b58b0f4a1b75df0786ab1c67/MT.js#L97-L109) |
| 美团外卖 App 开屏 | `wmapi.meituan.com/api/v7/loadInfo` 的已识别 JSON 中，只清空 `data.startpicture.ad` 广告数组。另用一条规则处理同主机 `/api/v7/openscreen`、`/api/v7/startpicture` 两个专用路径。 | `loadInfo` 的其他启动配置和 `mk` 字段保留。外卖首页推荐、商户菜单、配送费和订单各有自己的业务接口。外卖 App 的客户端版本与主 App 分开计算。[开屏字段](https://github.com/blackmatrix7/ios_rule_script/blob/0b6897dc17e0c513d25449c935a9694818e32f0c/script/startup/startup.js#L76-L87) · [三个外卖路径](https://github.com/fmz200/wool_scripts/blob/7bc19e8b57b4a67ecefade790574472de69074d0/Loon/plugin/split/partM/Meituan-MeituanWaimai.lpx#L12-L16) |
| 美团餐饮微信小程序 | `rms.meituan.com/api/v1/rmsmina/c/queryWechatAdvertisement` 的成功响应中，若报错、参数错误、冲突或未找到标志为真，则保留原响应。其余符合条件的响应只移除 `data.adSiteList` 内 `adSiteId` 符合 `adunit-…` 格式的条目，后缀限非空的英文字母、数字、下划线或连字符。 | 核查时匿名访问返回 HTTP 200、`code=200`、`success=true`，其中一个广告位经规则处理后变为零个，其他字段一致。这项结果来自公开接口响应。餐饮小程序的结账、企业餐和优惠权益不能用这条结果推断。[公开接口](https://rms.meituan.com/api/v1/rmsmina/c/queryWechatAdvertisement) · [路径来源](https://github.com/fmz200/wool_scripts/blob/7bc19e8b57b4a67ecefade790574472de69074d0/Loon/plugin/split/partD/DianPing.lpx#L19-L27) |
| 共享图片主机 | p0.meituan.net、p1.meituan.net、img.meituan.net 保留原始 HTTPS 连接。 | 三个主机也提供正常酒店图或商品图。原来在这些主机上过滤的部分广告素材可能再次显示。[点评酒店图片文档](https://h5.dianping.com/app/bep-docs/sky-doc/hotelopenapi/hotel_open_api_interface.html) · [美团订单商品图文档](https://h5.dianping.com/app/bep-docs/sky-doc/ordercenter/orderdetail_api.html) |

上述三个美团复写主机承载的其他 HTTPS 请求也可能在本机经过 TLS 解密。网络耗时、缓存条件和 App 实现都会影响实际体验。菜单图片、结算页或优惠券出现异常时，可停用懒人版，在同一网络重复打开相同页面，比对两次结果。[Loon 解密范围](https://nsloon.app/docs/MitM/)

## 购物和生活

| App | 已实现的规则 | 适用条件与保留内容 |
| --- | --- | --- |
| 京东 | 京媒广告域名、竞价专用路径和网页展示像素。 | api.m.jd.com 同时提供原生购物和登录关联令牌。已撤下依赖该网关的旧版明文开屏与首页规则。[京东开发文档](https://opendoc.jd.com/shop/newisv/docs/documents/questionAndAnswer#问题15) · [竞价接口](https://github.com/Thelongdarkorg/loon-plugins/blob/2d0443ce1ecec36cf173634e77ba52224efbdc38/jd_splash_ad_block.plugin#L19-L25) |
| 淘宝 | 消息、调度和共享 MTOP 网关沿用原有分流。 | 懒人版已撤下手机网页版首页的轮播曝光规则及该主机的解密。淘宝开屏广告可能显示。[变更范围](#淘宝站内消息) · [消息排查](#淘宝消息排查) |
| 菜鸟 | 淘宝与菜鸟共用的 MTOP 网关保留原始 HTTPS 连接 | 原先针对该网关的菜鸟广告过滤已撤下。[菜鸟历史规则](https://fastly.jsdelivr.net/gh/UserC23/cainiao-ads-loon@36871d7ca03f3b8cd2fb69e9167e071c4d7e48df/CainiaoAds.plugin) · [网关回退记录](https://github.com/lingjieheti/loon-adlite/pull/27) |
| 拼多多 | 首页及刷新接口中标为 `ad_module` 的模块，以及已知混合搜索页的付费商品卡。 | 首页只按明确的模块名过滤。个人中心的取货通知与优惠横幅整块保留。订单、支付、优惠券、聊天和普通商品推荐有保留用例。两台开屏接口保留服务端原始响应，api.yangkeduo.com 也退出解密。本次验证用的是离线样本。[开屏配置](https://github.com/fmz200/wool_scripts/blob/7bc19e8b57b4a67ecefade790574472de69074d0/Loon/plugin/split/partP/Pinduoduo.lpx#L11-L14) · [首页字段](https://github.com/ishowshu/qx/blob/3ad7bec45ec25cd41edfbae70db3869106e01890/script/pdd.js#L30-L46) · [刷新路径](https://github.com/ZenmoFeiShi/Qx/blob/5df3cafc468419e7b58b0f4a1b75df0786ab1c67/Pinduoduo.snippet#L24) |
| 快递 100 等接入拼多多广告联盟的 App | 拦截 `video-dsp.pddpic.com` 的推广视频素材。公开路径记录来自快递 100，规则按完整域名生效。 | 运单接口、商品图片和普通视频域名不在本条规则中。[素材路径](https://github.com/fmz200/wool_scripts/blob/7bc19e8b57b4a67ecefade790574472de69074d0/Loon/plugin/split/partK/KuaiDi100.lpx#L154-L158) · [独立域名记录](https://github.com/vokins/ad/blob/5f177915e12fbaed055dd2ef79f56b97f689ac58/ad.lsr#L341) |
| 闲鱼 | 共用的 MTOP 业务网关保留原始 HTTPS 连接 | 闲鱼技术团队记录了用 MTOP 拉取消息的机制。同步和异步开屏广告可能再次显示。[闲鱼消息团队技术说明](https://juejin.cn/post/7005836853001748517) |
| 大众点评 | 按精确主机拦截 ad.api.dianping.com 的独立广告请求。 | 点评 App 网关与桌面网页保留原始 HTTPS 连接，App 开屏与网页城市横幅可能再次显示。[点评网络团队对广告域名的说明](https://tech.meituan.com/2017/03/17/shark-sdk.html) |
| 高德地图 | 保留阿里妈妈独立开屏广告路径。 | m5.amap.com 同时提供导航接口，此主机保留原始 HTTPS 连接。[导航测量](https://tns.thss.tsinghua.edu.cn/~yangzheng/papers/Zhao-CellTrans-UbiComp2019.pdf) · [开屏规则来源](https://github.com/fmz200/wool_scripts/blob/7bc19e8b57b4a67ecefade790574472de69074d0/Loon/plugin/split/partG/AutoNavi.lpx#L27-L36) |
| 八维通广告 SDK | 拦截发往 `ad.bwton.com` 的广告请求。 | `api.bwton.com`、官网和隐私政策页面沿用原分流。开屏效果取决于客户端配置，乘车码和支付仍待真机验证。[SDK 初始化示例](https://pub.dev/packages/bwt_ad_flutter/versions/0.2.1/example) |
| 铁路 12306 | 精确拦截专用广告主机。 | 查票、购票和候补入口使用原有连接。[广告规则来源](https://github.com/fmz200/wool_scripts/blob/7bc19e8b57b4a67ecefade790574472de69074d0/Loon/plugin/split/part1/12306.lpx#L14-L22) |

**拼多多搜索**　规则只处理已知 `api.pinduoduo.com/search` 的成功 JSON。混合结果中，卡片须同时具备商品名称、匹配的商品 ID、广告创意 ID、商家 ID 及数值大于零的广告竞价（`ocpcBid`）才会移除。同件商品的自然结果、优惠信息和翻页游标都会保留。若整页都是推广，规则保留原页，避免产生无法继续翻页的空列表。[公开搜索接口与字段](https://github.com/zheng515253/spiderDemo/blob/da58b9332336118e185517fc741d9f72fc1e9452/pddSpider/spiders/pdd_keyword_goods_v8.py#L92-L111) · [搜索路径记录](https://github.com/Reukix/ukix/blob/44daad38c7d9b24379cb969f2a1a89ca49ec3297/Script/Pinduoduo.sgmodule#L27)

将 99 张公开历史商品卡放入模拟分页响应，实际规则移除了 11 张推广卡，其余 88 张内容及顺序一致。核查时，搜索接口向匿名请求返回 HTTP 403，当前 iOS 版本是否仍走同一接口有待实测。[历史商品样本](https://github.com/onetwo1/pinduoduo/blob/021ed7772373ef382ef7f96f006cc92b4201035a/pin_duoduo/pin_duoduo/data/data.json#L5-L7) · [回归用例](tests/test_pdd_updates.py)

### 淘宝消息排查

1. 在 Loon 的订阅规则里停用独立的「基础去广告 / AWAvenue」。再到「配置 → 插件」刷新已用的轻量版或懒人版，只开启一份。重连 Loon 后彻底退出并打开淘宝。无需更换节点或重新导入配置。
2. 在同一网络下，分别测试商家会话的文字发送、前台接收和重新进入后的消息同步。锁屏通知请单独测试。
3. 若仍异常，保持 Loon 开启，仅临时停用本插件对比，再恢复原开关。排查时只需记录失败时间、主机名和命中策略。请勿分享聊天内容、令牌或完整请求地址。

[淘宝开放平台消息说明](https://developer.alibaba.com/docs/doc.htm?articleId=103423&docType=1&treeId=55) · [Apple 推送网络要求](https://support.apple.com/zh-cn/102266)

### 大众点评和山姆卡顿排查

大众点评技术团队将商户图和笔记头图列为影响移动网页首屏渲染的资源。新版收窄点评网关、网页和美团共用图床的解密范围，已用公开的酒店与商品图片核对三个图床。实机加载耗时需用同一网络、同一店铺页面对照。[点评首屏研究](https://tech.meituan.com/2026/03/13/Qwik-practice-in-dianping.html)

山姆已核对官网、会员协议、购物网关和网页资源主机的规则匹配。旧的第三方规则曾被报告影响山姆购物车和订单。若山姆仍卡，在同一网络下只切换本插件，分别打开同一商品页或购物车，并在 Loon 请求记录中查慢请求的主机、策略及实际命中的插件。分享日志时仅保留主机和规则名称即可。[山姆会员协议](https://m-sams.walmartmobile.cn/common/terms-of-agreement?agreementType=3) · [第三方规则历史反馈](https://github.com/blackmatrix7/ios_rule_script/issues/881) · [第三方规则现有匹配](https://github.com/blackmatrix7/ios_rule_script/blob/0b6897dc17e0c513d25449c935a9694818e32f0c/rewrite/Loon/AllInOne/AllInOne.plugin#L214)

## 国产 App 的独立广告主机

轻量版和懒人版都能按以下完整主机名拦截广告请求，无需证书和 HTTPS 解密。客户端从其他主机投放、从缓存读取的广告，以及已经录入节目里的口播，仍可能出现。

| App | 拦截位置与依据 |
| --- | --- |
| 墨迹天气 | `ad.api.moji.com`、`adlaunch.moji.com` 的广告与开屏请求。天气服务 `wwwapi.moji.com` 可继续访问。[墨迹天气规则](https://github.com/fmz200/wool_scripts/blob/7bc19e8b57b4a67ecefade790574472de69074d0/Loon/plugin/split/partM/MojiWeather.lpx#L17-L19) · [域名交叉核对](https://github.com/privacy-protection-tools/anti-AD/blob/c1d0a1ddb1a5d048f104e2a7eac991b43c3cca8f/anti-ad-domains.txt#L64480-L64481) |
| 百词斩 | `advertise.baicizhan.com` 和 `advertise.baicizhan.org` 的广告请求。阅读和登录使用各自的主机。[百词斩规则](https://github.com/fmz200/wool_scripts/blob/7bc19e8b57b4a67ecefade790574472de69074d0/Loon/plugin/split/partB/baicizhan.lpx#L13-L14) · [域名交叉核对](https://github.com/privacy-protection-tools/anti-AD/blob/c1d0a1ddb1a5d048f104e2a7eac991b43c3cca8f/anti-ad-domains.txt#L15197-L15198) |
| 网易有道词典 | `dsp-impr2.youdao.com` 的广告加载和 `impservice.dictapp.youdao.com` 的广告请求。两个主机按完整域名拦截，查词与口语服务的主机可继续访问。[广告接口](https://github.com/fmz200/wool_scripts/blob/7bc19e8b57b4a67ecefade790574472de69074d0/Loon/plugin/split/partW/NetEaseYoudaoDictionary.lpx#L35-L37) · [域名交叉核对](https://github.com/privacy-protection-tools/anti-AD/blob/c1d0a1ddb1a5d048f104e2a7eac991b43c3cca8f/anti-ad-domains.txt#L107618-L107624) |
| 讯飞输入法 | 拦截访问广告主机 `bj.imp.voiceads.cn` 的请求。匹配限于这个主机，输入内容和语音服务不参与规则判断。[讯飞输入法规则](https://github.com/fmz200/wool_scripts/blob/7bc19e8b57b4a67ecefade790574472de69074d0/Loon/plugin/split/partX/iFlytekInputMethod.lpx#L13-L16) · [域名交叉核对](https://github.com/privacy-protection-tools/anti-AD/blob/c1d0a1ddb1a5d048f104e2a7eac991b43c3cca8f/anti-ad-domains.txt#L100325) |
| 虎扑 | `adx.hupu.com` 的广告交易请求。赛事、社区和普通图片使用的其他主机可继续访问。[虎扑规则](https://github.com/fmz200/wool_scripts/blob/7bc19e8b57b4a67ecefade790574472de69074d0/Loon/plugin/split/partH/Hupu.lpx#L13-L14) · [域名交叉核对](https://github.com/privacy-protection-tools/anti-AD/blob/c1d0a1ddb1a5d048f104e2a7eac991b43c3cca8f/anti-ad-domains.txt#L48011) |
| 澎湃新闻 | `adpai.thepaper.cn` 的投放请求。普通新闻图片、视频与音频位于其他主机。[澎湃新闻规则](https://github.com/fmz200/wool_scripts/blob/7bc19e8b57b4a67ecefade790574472de69074d0/Loon/plugin/split/partP/ThePaperNews.lpx#L13-L15) · [EasyList China 广告分类](https://github.com/easylist/easylistchina/blob/560a345168f36ca2bfbbf3280b0037451d6e3c80/easylistchina.txt#L6792) |
| 虎嗅 | `api-ad-product.huxiu.com` 提供广告列表查询，路径包括 `/Api/Product/SDK/Advert/Query/queryAdvertListInfo`。[广告查询接口](https://github.com/fmz200/wool_scripts/blob/7bc19e8b57b4a67ecefade790574472de69074d0/Loon/plugin/split/partH/Huxiu.lpx#L12-L14) · [域名交叉核对](https://github.com/privacy-protection-tools/anti-AD/blob/c1d0a1ddb1a5d048f104e2a7eac991b43c3cca8f/anti-ad-domains.txt#L48070) |
| 凤凰新闻 | `api.newad.ifeng.com` 的广告请求。[凤凰新媒体规则](https://github.com/fmz200/wool_scripts/blob/7bc19e8b57b4a67ecefade790574472de69074d0/Loon/plugin/split/partF/PhoenixNewMedia.lpx#L27) · [域名交叉核对](https://github.com/privacy-protection-tools/anti-AD/blob/c1d0a1ddb1a5d048f104e2a7eac991b43c3cca8f/anti-ad-domains.txt#L49094) |
| 七猫免费小说 | `cdn-new-ad.wtzw.com` 的广告素材。章节正文和奖励领取接口各有自己的路径，奖励视频若使用该素材主机也可能无法加载。[七猫规则](https://github.com/fmz200/wool_scripts/blob/7bc19e8b57b4a67ecefade790574472de69074d0/Loon/plugin/split/partQ/QiMaoNovel.lpx#L13-L15) · [广告素材分类](https://github.com/vokins/ad/blob/5f177915e12fbaed055dd2ef79f56b97f689ac58/ad.lsr#L291-L294) |
| 喜马拉雅 | `adse.ximalaya.com`、`adse.wsa.ximalaya.com` 的广告请求。移动端公开记录将这两台主机与开屏和小组件联系起来。[广告域名分类](https://github.com/v2ray/domain-list-community/blob/564849233e2fa3a33e71a4b02dd51bcc7a9bc1a8/data/ximalaya#L4-L7) · [移动端报告](https://github.com/TG-Twilight/AWAvenue-Ads-Rule/issues/109) |
| 酷狗音乐 | `ads.service.kugou.com` 及备用广告主机 `adserviceretry.kugou.com`。[广告域名分类](https://github.com/v2ray/domain-list-community/blob/564849233e2fa3a33e71a4b02dd51bcc7a9bc1a8/data/kugou#L18-L21) · [酷狗规则](https://github.com/fmz200/wool_scripts/blob/7bc19e8b57b4a67ecefade790574472de69074d0/Loon/plugin/split/partK/KuGouMusic.lpx#L13-L15) |
| 蜻蜓 FM | `ad.qingting.fm` 的广告投放请求和 `ad-cdn.qingting.fm` 的广告素材。[蜻蜓 FM 规则](https://github.com/fmz200/wool_scripts/blob/7bc19e8b57b4a67ecefade790574472de69074d0/Loon/plugin/split/partQ/QingTingFM.lpx#L12-L15) · [精确域名清单](https://github.com/TG-Twilight/AWAvenue-Ads-Rule/blob/3b96f6337ee05400d5be302f7e9bdd5188839b82/Filters/AWAvenue-Ads-Rule-Loon.module#L31-L57) |

## 更多常用 App 的广告位

下表前六项在轻量版和懒人版中均可使用，无需安装证书。它们按完整域名生效，其他 App 若请求同一广告主机也会被拦截。

| App | 拦截位置 | 来源 |
| --- | --- | --- |
| 米家 | 小米广告 SDK 的配置主机 `sdkconfig.ad.xiaomi.com`。其他渠道提供的推广卡仍可能出现。 | [米家规则](https://github.com/fmz200/wool_scripts/blob/7bc19e8b57b4a67ecefade790574472de69074d0/Loon/plugin/split/partM/Mijia.lpx#L13-L18) · [广告域名表](https://github.com/TG-Twilight/AWAvenue-Ads-Rule/blob/3b96f6337ee05400d5be302f7e9bdd5188839b82/Filters/AWAvenue-Ads-Rule-Loon.module#L771) |
| 同花顺系 App | 拦截 `adm.10jqka.com.cn` 的广告请求。公开记录来自同花顺 iFinD，其他版本须实际访问同一主机才会命中。 | [iFinD 广告主机](https://github.com/fmz200/wool_scripts/blob/7bc19e8b57b4a67ecefade790574472de69074d0/Loon/plugin/split/partT/iFinD.lpx#L13-L19) |
| LINE | 广告素材主机 `ad.line-scdn.net`。 | [LINE 规则](https://github.com/fmz200/wool_scripts/blob/7bc19e8b57b4a67ecefade790574472de69074d0/Loon/plugin/split/partL/Line.lpx#L30-L34) · [AdGuard 移动广告清单](https://github.com/AdguardTeam/AdguardFilters/blob/1256f5db2a6fe797fc93960ab904e1930f7aeef5/MobileFilter/sections/adservers.txt#L348) |
| 百度地图 | 百度信息流的广告投放与配置主机 `afd.baidu.com`、`afdconf.baidu.com`。 | [地图广告规则](https://github.com/fmz200/wool_scripts/blob/7bc19e8b57b4a67ecefade790574472de69074d0/Loon/plugin/split/partB/BaiduMaps.lpx#L15-L19) · [百度域名分类](https://github.com/v2ray/domain-list-community/blob/564849233e2fa3a33e71a4b02dd51bcc7a9bc1a8/data/baidu#L91-L92) |
| 下厨房 | 百度联盟的脚本与广告位主机 `baidu-union-js.xiachufang.com`、`baidu-union-pos.xiachufang.com`。 | [下厨房广告主机](https://github.com/zirawell/R-Store/blob/a4f3b10d6038d77ae3e1ff68bd19a49071ebabd3/Rule/QuanX/Adblock/App/X/%E4%B8%8B%E5%8E%A8%E6%88%BF/snippet/xiachufang.snippet#L12-L17) |
| 美图秀秀 | 广告服务主机 `adui.tg.meitu.com`。 | [美图秀秀广告主机](https://github.com/fmz200/wool_scripts/blob/58f6cce6dbd5c5fe50c2998938f9c2ba631a7c18/Loon/plugin/split/partM/MeituXiuxiu.lpx#L16-L19) |

以下广告位由懒人版的原生复写处理。开启 HTTPS 解密后，同一主机的其他流量也可能在本机被解密。表中列出复写实际匹配的路径或字段。

| App | 拦截位置与范围 | 来源 |
| --- | --- | --- |
| 百度贴吧 | tiebac.baidu.com 保留原始 HTTPS 连接。 | iPhone 请求记录表明同一域名载有正常帖子，旧看图广告响应使用原有链路。[iPhone 请求记录](https://github.com/app2smile/rules/issues/247) |
| 得物 | app.dewu.com 保留原始 HTTPS 连接。 | 该主机用于商品、鉴别和分享入口，旧开屏广告可能显示。[得物 App 关联配置](https://app.dewu.com/.well-known/apple-app-site-association) |
| 猫眼 | 猫眼小程序的独立广告主机由精确域名规则处理。 | 猫眼 App 的 p0.pipi.cn 共用图床按原连接处理。已核验该图床会返回正常影片图片。[独立广告位](#独立投放主机补漏) |
| 转转 | app.zhuanzhuan.com 保留原始 HTTPS 连接。 | 此主机也承担正常二手交易和搜索入口，开屏广告可能显示。[转转官网](https://app.zhuanzhuan.com/) |
| BOSS 直聘 | `api-ios.zhipin.com/api/zpCommon/user/startupAd` 启动广告。 | [iOS 启动广告接口](https://github.com/zirawell/R-Store/blob/a4f3b10d6038d77ae3e1ff68bd19a49071ebabd3/Rule/QuanX/Adblock/App/B/Boss%E7%9B%B4%E8%81%98/snippet/boss.snippet#L13-L15) |
| 去哪儿 | `homefront.qunar.com/front/splash/ad` 独立开屏广告请求。 | [去哪儿开屏](https://github.com/fmz200/wool_scripts/blob/58f6cce6dbd5c5fe50c2998938f9c2ba631a7c18/Loon/plugin/split/partQ/Qunar.lpx#L14-L16) |
| 飞常准 | app.variflight.com 保留原始 HTTPS 连接。 | 该主机提供行程、航班和会员服务页面，广告目录使用原始响应。[飞常准出行](https://app.variflight.com/trip/) |
| 北京银行信用卡「掌上京彩」 | 静态主机 `cdn-xyk-app.bankofbeijing.com.cn` 的 `/cdn/resource/image/advertise/` 中，以 JPG、JPEG、PNG、GIF 或 WebP 为扩展名的图片。 | [广告图片目录](https://github.com/fmz200/wool_scripts/blob/ba0c19e22f5217f010d1e75f15ba74b95970f8ed/Loon/plugin/split/partZ/ZhangShangJingCai.lpx#L12-L14) |
| 广发信用卡「发现精彩」 | static.95508.com 的正规业务文件和图片沿用原连接。 | 弹窗广告素材可能再次显示。[广发公开文件](https://static.95508.com/cgbstatic/POCM/commercialPensionFile/20260710/202607101010403506981409129447.pdf) |

公开规则与离线样本可用于核对匹配范围。这些广告位在当前 iPhone、iPad 版本上的实际命中和启动耗时还待验证。广告素材如已缓存，首次重新打开 App 时仍可能显示。

## 内容和影音

**YouTube** 的 Safari 网页助手可单独安装，支持首页和搜索结果里的部分独立广告位，以及普通播放页上已经可点击的「跳过广告」按钮。插件中的 Google 广告域名规则不能保证过滤原生 YouTube App 的片头和中插。独立助手无需开启 HTTPS 解密。[范围与安装](youtube/README.md)

| App | 已实现的规则 | 适用条件与依据 |
| --- | --- | --- |
| 小红书、知乎 | 小红书首页去掉带非空 `ads_info` 对象的广告卡，另拦六个广告素材主机。知乎首页按 `type=feed_advert` 过滤 | 小红书保留仅有商品关联、直播标记的普通条目，知乎保留未知类型。作者自行植入的推广通常没有这类标记。[小红书](https://github.com/Thelongdarkorg/loon-plugins/blob/2d0443ce1ecec36cf173634e77ba52224efbdc38/xiaohongshu_splash_ad_block.plugin#L58-L65) · [知乎](https://github.com/app2smile/rules/blob/df6366a7024e0b3f0aa3510c5b791eea6f3cba89/js/zhihu.js#L33-L69) |
| 哔哩哔哩 | App 首页、竖屏推荐和开屏均使用 B 站返回的原始内容，推广卡、横幅和开屏广告可能出现。 | 这三个入口共用 App 的备用播放主机。内嵌版与懒人版已撤下相应复写和主机解密。[播放兼容性与实测](#哔哩哔哩播放排查) |
| 微信公众号 | 清空已识别的文章广告列表，并同步广告计数。 | 文章阅读数、评论等互动字段保留。[内嵌广告说明](README.md#内嵌广告) |
| 微博主 App | 关注流的 `statuses` 以及首页、推荐流的 `items` 中，只移除带数值 `is_ad=1` 或精确标签 `mblogtypename="广告"` 的微博。另有原有开屏和素材主机规则。 | 普通微博、文字里出现“广告”的正文和未标记推广继续显示。保留正常微博的顺序及分页字段。[广告标记](https://github.com/fmz200/wool_scripts/blob/7bc19e8b57b4a67ecefade790574472de69074d0/Scripts/weibo/weibo_main.js#L140-L155) · [关注流](https://github.com/fmz200/wool_scripts/blob/7bc19e8b57b4a67ecefade790574472de69074d0/Scripts/weibo/weibo_main.js#L438-L452) · [首页和推荐](https://github.com/fmz200/wool_scripts/blob/7bc19e8b57b4a67ecefade790574472de69074d0/Scripts/weibo/weibo_main.js#L96-L102) |
| 微博轻享版 | 在 `api.weibo.cn/2/ad/weibointl` 的成功 JSON 中，仅清空 `data` 广告数组。 | 只匹配这条路径，覆盖取决于当前版本是否使用它。[轻享版专用接口](https://github.com/gj0134/Loon-Plugins/blob/5c835d0db14a4808c19cd010641be1235b6b3d73/plugins/Weibo-Intl-AdBlock.plugin#L7-L16) |
| 酷安 | 在 `api.coolapk.com/v6/main/dataList`、`/v6/main/indexV8` 成功返回的 `data` 数组中，只移除 `entityTemplate="sponsorCard"` 的赞助卡。 | 普通动态、带商品的内容及带“红包”等字样的卡片可正常保留。页面仍可能展示未带该标记的推广。[赞助卡字段](https://github.com/fmz200/wool_scripts/blob/7bc19e8b57b4a67ecefade790574472de69074d0/Scripts/coolapk.js#L28-L44) |
| 网易云音乐、QQ 音乐 | 网易云开屏图片及视频广告素材，QQ 音乐广告投送及素材 | 播放与普通封面 CDN 不在域名拦截中。[网易云](https://github.com/zbsdsb/loon-adblock-plugins/blob/890f64953efc870d4ca6cc5ec19b048c88ec73bb/NeteaseCloudMusic_ads_v2.lpx#L8-L12) · [QQ 音乐](https://github.com/Thelongdarkorg/loon-plugins/blob/2d0443ce1ecec36cf173634e77ba52224efbdc38/qqmusic_splash_ad_block.plugin#L14-L20) |
| 腾讯视频、优酷 | 腾讯广点通广告素材主机、优酷广告交易主机。 | 这些域名覆盖部分外部广告请求。与正片合流的广告和口播仍可能播放。[腾讯视频](https://github.com/Thelongdarkorg/loon-plugins/blob/2d0443ce1ecec36cf173634e77ba52224efbdc38/tencentvideo_splash_ad_block.plugin#L13-L19) · [优酷](https://github.com/Thelongdarkorg/loon-plugins/blob/2d0443ce1ecec36cf173634e77ba52224efbdc38/youku_splash_ad_block.plugin#L18-L24) |
| 爱奇艺 | 首页与搜索结果中有明确广告标记的卡片；官网频道页已识别的焦点图和内容卡视频广告位。 | 已撤下 `ef-dongfeng.tanx.com` 的域名拦截。卡片和广告位使用本机响应过滤，需对 `cards.iqiyi.com` 和 `t7z.cupid.iqiyi.com` 开启 HTTPS 解密。当前证据限于已知接口和两个展示位，未验证能跳过播放器的片头、片中广告或视频内口播。[卡片字段](https://github.com/fmz200/wool_scripts/blob/7bc19e8b57b4a67ecefade790574472de69074d0/Scripts/cnftp.js#L146-L156) · [搜索字段](https://github.com/fmz200/wool_scripts/blob/7bc19e8b57b4a67ecefade790574472de69074d0/Scripts/cnftp.js#L223-L241) · [接口路径](https://github.com/fmz200/wool_scripts/blob/7bc19e8b57b4a67ecefade790574472de69074d0/Loon/plugin/split/partA/iQIYI.lpx) · [爱奇艺官网频道资源](https://www.iqiyi.com/static/js/channel_afbe97b7.56f893f6.js) |

懒人版还涵盖百度、字节穿山甲、快手、Google 和 WPS 等已知广告主机。域名规则、原生复写和完整解密主机名可查看[插件原文](iPad-AdSuite.lpx)。

### 哔哩哔哩播放排查

App 的 gRPC 服务有两个入口。客户端接口资料将 `grpc.biliapi.net` 列为主入口，将 `app.bilibili.com` 列为备用入口。两者都可承载视频详情和播放地址请求。Loon 按主机名解密 HTTPS，即使播放路径没有命中复写，旧版仍会解密备用主机上的连接。内嵌版与懒人版已撤下该主机及 App 首页、竖屏推荐、开屏的三条复写。网页使用的 `api.bilibili.com` 也在解密名单之外。[客户端主备入口](https://github.com/sessionhu/bilibili-API-collect/blob/f5263d04570c9dcd1d1554a0c67651c532fe1b6a/grpc_api/readme.md#L10-L16) · [两个主机上的详情和播放路径](https://github.com/kokoryh/Sparkle/blob/718611085ef9e12ff181db5d00368dfba11d196c/release/loon/plugin/bilibili.lpx#L64) · [Loon 解密范围](https://nsloon.app/docs/MitM/)

2026-11-29 匿名测试了 `BV17x411w7KC`、`BV1GJ411x7h7` 和 `BV1xx411c7mD`。三个网页播放请求均返回业务码 0。逐一读取每条视频的音频和画面，各取前 32 字节，六次请求均返回 HTTP 206 和 MP4 文件头，涉及 `bilivideo.com` 和 `edge.mountaintoys.cn` 下的节点。原生 App 的 gRPC 入口对本次无登录请求均未返回媒体地址，设备上的偶发起播问题仍待复测。

11 月 23 日测试番剧 `ep267851` 时，音频和视频主节点均在 TLS 握手时超时，同一响应给出的四个备用地址都返回了媒体数据。若某条视频仍打不开，可在同一网络下用 App 和 Safari 打开同一 BV 号，在 Loon「请求记录」中核对失败时间、主机和命中的规则来源，并查看其他插件或主配置是否也解密该主机。[此前的播放与备用节点验证](SECURITY-AUDIT.md#2026-11-23--哔哩哔哩播放兼容性)

## 已完成的验证

回归测试使用离线样例核对插件中的实际 URL 正则及 jq 过滤器。购物样例包含错误响应、未知结构、相似操作名、正常商品和优惠券。测试还核对原有规则、正常业务路径及主机名单。真实广告命中率、实际吞吐量和 HTTPS 解密耗时需要在启用后的 iPhone 或 iPad 上验证。在仓库根目录运行 `python -m unittest discover -s tests` 可运行整套离线回归测试。[抖音专项](tests/test_mobile.py) · [微博与酷安](tests/test_social.py) · [美团专项](tests/test_meituan.py) · [购物与常见 App 测试](tests/test_suite.py) · [原内嵌规则测试](tests/test_inline.py)

## 在 iPad 上核对单条规则

- **域名拦截**无需 HTTPS 解密。用 Safari 打开下方的 Google 广告脚本，再到 Loon「仪表 → 请求记录」搜索 `pagead2.googlesyndication.com`。打开刚才的记录，核对策略为 `REJECT`、规则来源为正在验证的插件。Safari 的加载错误本身无法说明由谁拦截。[打开 Google 广告脚本](https://pagead2.googlesyndication.com/tag/js/gpt.js?loon_check=1) · [Google 官方脚本地址说明](https://developers.google.com/publisher-tag/guides/general-best-practices) · [Loon 请求详情的来源字段](https://t.me/LoonNews/706)
- **美团响应复写**适用于已启用懒人版并已为该主机配置 HTTPS 解密的设备。用 Safari 打开下方的公开接口，在 Loon 请求记录中搜索 `queryWechatAdvertisement`，点开同一时间的请求，查看命中的响应复写及其来源「常用 App 去广告（懒人版）」。服务端也可能直接返回空的 `adSiteList`。如要核对条目变化，可仅切换本插件，在同一网络刷新接口，比对停用时出现的 `adunit-…` 广告位和启用后的结果，再恢复原状态。两次都为空则无法通过响应内容判定。[打开美团餐饮微信广告位接口](https://rms.meituan.com/api/v1/rmsmina/c/queryWechatAdvertisement)
