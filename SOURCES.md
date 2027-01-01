# 功能与上游来源

每个功能先查已有实现，再核对目标 App 或网页上的具体接口、字段和控件。下表区分了采用的规则、做过的本地适配，以及仅用于对照的资料。

GitHub Actions 每天北京时间 12:17 排期检查京东、腾讯和优酷的广告域名。同步程序核对上游 MIT 许可，只选择指定分类中带有 `@ads` 标记、且在本仓已审核名单中的完整主机名。每轮审计都从同一上游提交重新计算名单，对照两份订阅，并运行插件、隐私和浏览器测试。有变化且通过全部检查时才自动发布到 `main`。名单未变时保留原订阅，运行摘要会记录本次核对的上游版本。App 内嵌广告的 HTTPS 主机和响应复写由维护者另行审核。[自动更新记录](https://github.com/lingjieheti/loon-adlite/actions/workflows/sync-ad-hosts.yml) · [筛选条件](.github/scripts/sync_ad_hosts.py) · [京东](https://github.com/v2ray/domain-list-community/blob/564849233e2fa3a33e71a4b02dd51bcc7a9bc1a8/data/jd) · [腾讯](https://github.com/v2ray/domain-list-community/blob/564849233e2fa3a33e71a4b02dd51bcc7a9bc1a8/data/tencent) · [优酷](https://github.com/v2ray/domain-list-community/blob/564849233e2fa3a33e71a4b02dd51bcc7a9bc1a8/data/youku) · [上游 MIT 许可](https://github.com/v2ray/domain-list-community/blob/564849233e2fa3a33e71a4b02dd51bcc7a9bc1a8/LICENSE)

GitHub 每天北京时间 11:27 排期比对本页和覆盖说明（COVERAGE.md）引用的固定版本 GitHub 文件。报告列出已变化、已移除和未能核对的文件，供维护者逐项复核。官网、Gist 等其他来源随功能更新人工核对。维护时先对照许可、设备权限和相关测试，再将选中的改动合入发布分支。[查看历次比对](https://github.com/lingjieheti/loon-adlite/actions/workflows/review-upstreams.yml)

## 基础去广告的筛选依据

2026-12-12 参考 [TG-Twilight / 秋风 Only.Ads 1.7.9](https://github.com/TG-Twilight/AWAvenue-Ads-Rule/blob/b70d71b65b83e0c152641bb6bb4dcf5375e286b7/Filters/AWAvenue-Ads-Rule-Surge-RULE-SET-Only.Ads.list)（[GPLv3](https://github.com/TG-Twilight/AWAvenue-Ads-Rule/blob/b70d71b65b83e0c152641bb6bb4dcf5375e286b7/LICENSE)），逐项比对完整主机名，当时新增 15 条本地精确规则。12 月 13 日撤下其中的 `ads.pubmatic.com`，现有 14 条仍生效。见[当前主机列表](COVERAGE.md#基础去广告)。插件不下载上游表，也不随该表变更自动扩充。下列资料用于核对用途。

- 小红书的两处开屏素材见[秋风提交说明](https://github.com/TG-Twilight/AWAvenue-Ads-Rule/commit/a5af99ea6ed76facd752428cd684dad1f12e21bf)、[素材来源记录](https://github.com/TG-Twilight/AWAvenue-Ads-Rule/blob/b70d71b65b83e0c152641bb6bb4dcf5375e286b7/assets/README_Update.md#L779)、[小红书分组](https://github.com/vokins/ad/blob/5f177915e12fbaed055dd2ef79f56b97f689ac58/ad.lsr#L781-L787)和[用户的规则示例](https://www.v2ex.com/t/1151745)。
- [酷我与酷狗](https://github.com/vokins/ad/blob/5f177915e12fbaed055dd2ef79f56b97f689ac58/ad.lsr#L175-L192)、[酷狗广告文件](https://github.com/fmz200/wool_scripts/blob/7bc19e8b57b4a67ecefade790574472de69074d0/Loon/plugin/split/partK/KuGouMusic.lpx#L12-L30)、[七猫](https://github.com/vokins/ad/blob/5f177915e12fbaed055dd2ef79f56b97f689ac58/ad.lsr#L290-L294)、[有道广告配置](https://github.com/vokins/ad/blob/5f177915e12fbaed055dd2ef79f56b97f689ac58/ad.lsr#L1519-L1524)均按主机匹配。
- v2ray 域名分类标明了[番茄小说](https://github.com/v2ray/domain-list-community/blob/47ac896435226cfe5e62af9c01a70778cb637558/data/fqnovel-ads#L1-L4)、[腾讯音乐](https://github.com/v2ray/domain-list-community/blob/47ac896435226cfe5e62af9c01a70778cb637558/data/tencent-ads#L17-L53)、[新浪](https://github.com/v2ray/domain-list-community/blob/47ac896435226cfe5e62af9c01a70778cb637558/data/sina-ads#L3)和 [PubMatic](https://github.com/v2ray/domain-list-community/blob/47ac896435226cfe5e62af9c01a70778cb637558/data/pubmatic-ads#L1) 的广告主机。腾讯音乐的通用入口 `common6.y.qq.com` 不在拦截列表中。
- [anti-AD 对照表](https://github.com/privacy-protection-tools/anti-AD/blob/69fb104723c8e53ec7f03ad6836128880f012457/anti-ad-domains.txt)与秋风存在[上游重合](https://github.com/privacy-protection-tools/anti-AD/blob/69fb104723c8e53ec7f03ad6836128880f012457/README.md#L54-L65)，仅用作交叉查询。12 月 12 日核验的 15 个主机当时在两套公共 DNS 均有 A 记录，解析结果无法证明当前 iOS 客户端使用这些接口。拒绝和保留样例见[域名测试](tests/test_domestic_domains.py)、[权限测试](tests/test_privacy.py)和[淘宝回归测试](tests/test_taobao_ad_callbacks.py)。

八维通广告 SDK 的 Flutter 0.2.1 示例将 `ad.bwton.com` 设为广告请求主机。发布包内 `ios/Classes/BwtAdFlutterPlugin.m` 第 137 行把该参数传给原生 SDK。`example/lib/page/SplashAdLauncherPage.dart` 第 50 至 53 行在开屏加载失败后调用 `_pushHome()`。秋风的历史提交和 Only.Ads 第 44 行也收录了这个主机。两版仅按完整名称匹配。[SDK 示例](https://pub.dev/packages/bwt_ad_flutter/versions/0.2.1/example) · [源码包](https://pub.dev/api/archives/bwt_ad_flutter-0.2.1.tar.gz) · [MIT 许可](https://pub.dev/packages/bwt_ad_flutter/versions/0.2.1/license) · [秋风提交](https://github.com/TG-Twilight/AWAvenue-Ads-Rule/commit/65a4b00ded1552418f2ded86c39f6894dc681a22) · [Only.Ads 固定版](https://github.com/TG-Twilight/AWAvenue-Ads-Rule/blob/b70d71b65b83e0c152641bb6bb4dcf5375e286b7/Filters/AWAvenue-Ads-Rule-Surge-RULE-SET-Only.Ads.list#L44)

Fox Sports Australia 的原始反馈来自 Windows Chrome。AdGuard 的 iOS 规则为该站放行了 PubMatic 的 `/AdServer/js/pwt/*/pwt.js`，并另列播放器依赖。EasyList 对 WION、Zee Business 等站也按路径放行 PubMatic 脚本。两版移动插件据此撤下 `ads.pubmatic.com` 的整域拒绝，继续精确拦截 Prebid 使用的 `hbopenbid.pubmatic.com`。[原始反馈](https://github.com/AdguardTeam/AdguardFilters/issues/247017) · [AdGuard iOS 例外](https://github.com/AdguardTeam/AdguardFilters/blob/25349b96bf8f9b9cb47d65dcc628d8d63be74fc1/BaseFilter/sections/allowlist.txt#L204-L209) · [EasyList 网站例外](https://github.com/easylist/easylist/blob/7f25c99c09b4fd08d03a795725fcb5c1923586f1/easylist/easylist_allowlist.txt#L25-L26)

Zee Business 视频页从 `ads.pubmatic.com` 加载 PWT。其播放器函数 `ow_bids` 每 10 毫秒重试，直到 `PWT.requestBids` 可用，再由竞价回调执行 `invokeVideoPlayer(videoUrl)` 初始化 Kaltura 播放器。AdGuard 为 Zee 系列网站提供了能触发回调的兼容代码。[Zee Business 前端](https://www.zeebiz.com/_next/static/chunks/pages/_app-3048931f2ca93b71.js) · [PWT 脚本](https://ads.pubmatic.com/AdServer/js/pwt/158141/10819/pwt.js) · [播放器初始化](https://www.zeebiz.com/_next/static/chunks/2497.ddf60a4615e85578.js) · [AdGuard 的 Zee 视频修复](https://github.com/AdguardTeam/AdguardFilters/blob/25349b96bf8f9b9cb47d65dcc628d8d63be74fc1/BaseFilter/sections/allowlist.txt#L198-L201)

### 百度和腾讯广告上报

12 月 27 日复核秋风 Only.Ads 1.8.0。相对 1.7.9，新表增加 12 个完整主机名和 2 条后缀规则。两版此次补入的两个广告上报主机在此前版本中已有收录。公开 SDK 仅用于核对请求地址，抓包统计来自 MIT 许可的公开项目。[统计项目许可](https://github.com/xyj19/ydsjxy-adblock/blob/8fec0170e96fd16bf158eb8d1eabf91058221a73/LICENSE) · [秋风固定版](https://github.com/TG-Twilight/AWAvenue-Ads-Rule/blob/07ef157a9f7529089b83df5db055796a42c45d07/Filters/AWAvenue-Ads-Rule-Surge-RULE-SET-Only.Ads.list#L434) · [GPLv3 许可](https://github.com/TG-Twilight/AWAvenue-Ads-Rule/blob/07ef157a9f7529089b83df5db055796a42c45d07/LICENSE)

- 百度移动广告 SDK 10.071 的发布包与官方清单中的 SHA-256 一致。iOS 设备与模拟器版本均含 `mobads-logs.baidu.com/dz.zb` 和 `/brwhis.log`。公开 Android 抓包统计中，该主机出现 4 次。[百度发布清单](https://github.com/baidumobsdk/iosmobsdk/blob/af16b0b15318dc6ff26c6233723774ee71cbafea/Package.swift#L20-L24) · [广告分类](https://github.com/v2ray/domain-list-community/blob/564849233e2fa3a33e71a4b02dd51bcc7a9bc1a8/data/baidu#L122) · [请求统计](https://github.com/xyj19/ydsjxy-adblock/blob/8fec0170e96fd16bf158eb8d1eabf91058221a73/docs/evidence.json#L1915-L1920)
- 腾讯优量汇 iOS SDK 4.14.60 的 `libGDTMobSDK.a` 含 `win.gdt.qq.com/win_notice.fcg`，4.15.40 头文件说明了竞胜后、广告展示前的通知时机。公开 Android 抓包统计中，该主机出现 3 次。当前 iOS 客户端是否访问仍待实测。[腾讯发布库](https://github.com/GDTMobSDK/GDTMobSDK-iOS/tree/e09abd5b89cf9e0eb54f90f71f43f872a566743c/lib) · [竞胜通知](https://github.com/GDTMobSDK/GDTMobSDK-iOS/blob/756d833b2956fdf39d978616d18cea0479cc856e/GDTFramework/GDTMobSDK.xcframework/ios-arm64/GDTMobSDK.framework/Headers/GDTAdProtocol.h#L26-L34) · [请求统计](https://github.com/xyj19/ydsjxy-adblock/blob/8fec0170e96fd16bf158eb8d1eabf91058221a73/docs/evidence.json#L2683-L2688) · [秋风条目](https://github.com/TG-Twilight/AWAvenue-Ads-Rule/blob/07ef157a9f7529089b83df5db055796a42c45d07/Filters/AWAvenue-Ads-Rule-Surge-RULE-SET-Only.Ads.list#L651)

保留 `c.gdt.qq.com` 和 `v.gdt.qq.com` 的点击与统计路径例外。P 云的 `ad-api.4pyun.com` 还承载停车欠费订单，八维通的 `adimage.bwton.com` 托管隐私政策，这两处也交给原分流。相关样例纳入回归。[腾讯例外](COVERAGE.md#微信与-qq-广告监测) · [P 云请求](https://unpkg.com/ad-4pyun-sdk@1.5.5/src/adverting.js) · [P 云订单组件](https://unpkg.com/ad-4pyun-sdk@1.5.5/src/collect-modal-adv/index.wxml) · [八维通政策页](https://ossclient.bwton.com/pc/cms/3205/42/staticResource_17_1.7.0.html) · [共享主机测试](tests/test_shared_business_gateways.py)

## 大疆服务直连

轻量版和懒人版为 15 个已核对的大疆域名后缀设为直连。范围来自大疆官方域名清单、ROMO 公告、中国官网和 v2fly 的大疆域名表。v2fly 的 `data/dji` 参与每日来源比对，改动经审核和测试后随原插件发布。生效时按 Loon 的规则优先级处理，主配置里的本地规则优先于插件。 [大疆域名清单](https://security.dji.com/zh/guidelines) · [ROMO 公告](https://security.dji.com/zh/post/announcement-40) · [大疆中国官网入口](https://www.dji.com.cn/) · [v2fly 固定版本](https://github.com/v2fly/domain-list-community/blob/f3813aaebe12433cbbe0489cdc0fdec72e677aa7/data/dji) · [Loon 规则优先级](https://nsloon.app/docs/Rule/)

## Loon 去广告插件

轻量版和合并版共用精确域名清单。内嵌版现有四条公众号原生复写，其中一条清理文章广告列表，三条处理广告监测，合并版全部包含。三个插件随本仓库发布，在设备上执行 Loon 原生规则。下表的上游链接用于核对域名、接口和字段，安装插件无需同时订阅这些来源。[轻量版](iPad-AdLite.lpx) · [内嵌版](iPad-InlineAds.lpx) · [合并版](iPad-AdSuite.lpx)

| 功能与适用版本 | 采用的依据与本地适配 |
| --- | --- |
| 广告主机 · 轻量、合并 | 用广告组件核对投放用途，用社区域名表交叉核对。Prebid.js 的 TripleLift 适配器给出了竞价地址，v2ray 的数据列出了部分百度、腾讯和穿山甲主机。本站只拒绝选定的完整主机名。HaGeZi 用于比较清单重叠度。逐项证据和已知网站例外见覆盖说明。[AdGuard 移动广告原表](https://github.com/AdguardTeam/AdguardFilters/blob/1256f5db2a6fe797fc93960ab904e1930f7aeef5/MobileFilter/sections/adservers.txt) · [Prebid 适配器](https://github.com/prebid/Prebid.js/blob/9902b20d730d4b4afb13d09256e059a73f929e70/modules/tripleliftBidAdapter.js#L10) · [v2ray 字节广告主机](https://github.com/v2ray/domain-list-community/blob/564849233e2fa3a33e71a4b02dd51bcc7a9bc1a8/data/bytedance-ads) · [HaGeZi 对照与网站例外](COVERAGE.md#网页广告) |
| 微信公众号 · 内嵌、合并 | NobyDa 的公开实现记录了文章广告接口及计数、列表字段。本站的 jq 只处理识别成功的 JSON，清空广告列表并同步计数，保留文章身份、阅读数和评论等字段。[NobyDa 字段示例](https://github.com/NobyDa/Script/blob/730362a7c51e9a3b4bbc10858d81ccd086f6d7e8/QuantumultX/File/Wechat.js#L24-L28) · [内嵌规则测试](tests/test_inline.py) |
| 哔哩哔哩 · 播放兼容 | 公开网页播放样例使用 `api.bilibili.com`，公开 iOS 客户端记录使用原生播放接口 `grpc.biliapi.net`。客户端接口资料还将 `app.bilibili.com` 列为 gRPC 备用主机，Sparkle 的 Loon 插件在主、备两个主机上匹配视频详情与播放地址。懒人版和内嵌版因此撤下备用主机的三条广告复写及 HTTPS 解密。[备用播放排查](https://github.com/lingjieheti/loon-adlite/pull/32) · [9.7.0 播放接口记录](https://github.com/V1Eerie/bilibili-accelerator-loon/blob/7ecfda43d545c2fa9cf4006af145d6d9ef243343/README.md#L92-L98) · [gRPC 主备入口](https://github.com/sessionhu/bilibili-API-collect/blob/f5263d04570c9dcd1d1554a0c67651c532fe1b6a/grpc_api/readme.md#L10-L16) · [双主机播放路径](https://github.com/kokoryh/Sparkle/blob/718611085ef9e12ff181db5d00368dfba11d196c/release/loon/plugin/bilibili.lpx#L64) |
| 京东及其他购物出行 App · 合并 | 京东采用独立广告域名、竞价与已识别展示路径。拼多多按明确的搜索广告标记与首页模块名筛选。大众点评拦截专用广告域名。高德保留阿里妈妈开屏广告路径。共用业务入口的核验依据见逐项记录。[购物和生活](COVERAGE.md#购物和生活) · [逐 App 连接复核](COMPATIBILITY.md) |
| 美团、美团外卖、餐饮小程序 · 合并 | 按上游记录的启动字段缩小匹配范围。餐饮小程序还用公开响应核对过广告位标识。菜单、配送费和结算请求不在这些路径中。[主 App 启动字段](https://github.com/ZenmoFeiShi/Qx/blob/5df3cafc468419e7b58b0f4a1b75df0786ab1c67/MT.js#L97-L109) · [外卖启动字段](https://github.com/blackmatrix7/ios_rule_script/blob/0b6897dc17e0c513d25449c935a9694818e32f0c/script/startup/startup.js#L76-L87) · [现用规则的来源与验证](COVERAGE.md#美团) |
| 抖音 · 合并 | 从 Choler 的旧版实现核对推荐流广告标记，从 Belcheck 的旧版 iOS 静态分析核对候选开屏路径。本站仅处理同时包含可识别非广告作品或直播的成功 JSON。当前客户端的实际命中仍待验证。[Choler 字段示例](https://github.com/Choler/Surge/blob/3d9d3ed61676cd0e3f309156e47e60f509ae612a/Script/douyin.js#L27-L43) · [Belcheck 分析](https://github.com/belcheckyoung/Belcheck-QX-AdBlock/blob/12a4f9a5d21dd7efbf35b6b4d0e7e28889d6d24c/Docs/DouyinAdClean.md#L25-L65) · [抖音测试边界](COVERAGE.md#抖音主-app) |
| 小红书、知乎、微博、酷安等内容 App · 合并 | 逐个核对首页广告卡、微博广告标记及酷安赞助卡，只从指定数组移除匹配项。腾讯视频和优酷的规则针对特定广告主机。爱奇艺另按首页、搜索卡片的广告标记以及官方频道资源记录的展示位过滤。视频口播和与正片合流的广告仍可能播放。[知乎广告卡](https://github.com/app2smile/rules/blob/df6366a7024e0b3f0aa3510c5b791eea6f3cba89/js/zhihu.js#L33-L69) · [微博字段](https://github.com/fmz200/wool_scripts/blob/7bc19e8b57b4a67ecefade790574472de69074d0/Scripts/weibo/weibo_main.js#L140-L155) · [其他内容 App 的来源](COVERAGE.md#内容和影音) |

1RTB、猫眼小程序和小红书广告主机的依据包括公开请求记录和当时的 DNS 解析。[独立投放主机](COVERAGE.md#独立投放主机补漏)

旧版 B 站三条复写处理首页卡片和混排横幅、竖屏推广标记及开屏素材。公开竖屏规则和历史离线回归用于核对当时的过滤范围。对应广告目前可能显示。[首页卡片](https://github.com/Biliverse/ADBlock/blob/b0051916843f269d4b377aaf177f0d9e7b12e393/src/process/Response.mjs#L122-L179) · [竖屏规则](https://github.com/fmz200/wool_scripts/blob/7bc19e8b57b4a67ecefade790574472de69074d0/Loon/plugin/split/partB/bilibili.lpx#L53-L54) · [历史离线回归](https://github.com/lingjieheti/loon-adlite/blob/bd6db080112550fcee34c429a1b8a407673ce1e2/tests/test_inline.py#L118-L141) · [开屏样本](https://github.com/realysy/bili-apis/blob/3802052be89effc3bbd27574037942310a23672d/docs/APP_widget/splash.md#L321-L351)

米家、同花顺系、LINE、百度地图、下厨房和美图秀秀采用完整广告主机名。BOSS 直聘、去哪儿和掌上京彩匹配各自已知的广告路径，掌上京彩仅处理静态主机上的指定图片目录。每日来源比对任务追踪固定版本的上游文件。[逐项广告位置与证据](COVERAGE.md#更多常用-app-的广告位)

微信公众文章的监测规则依据存档页面脚本中的请求和回调独立编写，并核对了请求封装附加的 `devicetype`、`clientversion`、`x5` 和 `f` 参数。[公共参数](https://github.com/pomestyle/Weixin_Pilgrim/blob/e58122cef49c3668782623c82ba9fc1e405d491a/src/main/resources/static/fhdf/tmpl42f400.js#L342-L350) · [GET 请求组装](https://github.com/pomestyle/Weixin_Pilgrim/blob/e58122cef49c3668782623c82ba9fc1e405d491a/src/main/resources/static/fhdf/tmpl42f400.js#L396-L406)

QQ 空间的范围来自维护者的抓包记录，曝光及 SDK 上报主机另与 AWAvenue 的域名表核对。相关主机和微信规则都由 Loon 在本机处理。[逐项请求、返回值与放行范围](COVERAGE.md#微信与-qq-广告监测) · [曝光上报域名](https://github.com/TG-Twilight/AWAvenue-Ads-Rule/blob/3b96f6337ee05400d5be302f7e9bdd5188839b82/Filters/AWAvenue-Ads-Rule-Loon.module#L735) · [SDK 上报域名](https://github.com/TG-Twilight/AWAvenue-Ads-Rule/blob/3b96f6337ee05400d5be302f7e9bdd5188839b82/Filters/AWAvenue-Ads-Rule-Loon.module#L776)

腾讯 iOS 转化追踪 SDK 的下载文件在本次复核时的 SHA-256 为 `12d6d9499fd5e7af13e054beb677ab6f5ba60d181e53b4c2c7ce873db7f4f2e7`。核对归档内 `libGDTTrackSDK.a` 记录的转化地址即可验证设备端用途；订阅仅发布精确主机名。[接入说明](https://qzonestyle.gtimg.cn/open_proj/gdt_gw/cms/uploads/ios-sdk-v1.4.pdf) · [腾讯官方归档](https://imgcache.qq.com/qzone/biz/gdt/dev/sdk/ios/release/GDT_iOS_Track_SDK.zip)

**许可与使用方式**　所引快照中，Biliverse 和 Prebid.js 标注 Apache-2.0，v2ray 和 app2smile 标注 MIT，AdGuardFilters、NobyDa 和 fmz200 标注 GPL-3.0。Choler 的该版本未查到仓库级许可。表内也链接了公开的接口样例、个人使用项目和附有转载限制的资料。本文引用其观测位置，插件中没有引入这些项目的脚本文件。后续如复制代码或过滤表，应按该文件具体版本的授权和署名要求处理。[Biliverse 许可](https://github.com/Biliverse/ADBlock/blob/b0051916843f269d4b377aaf177f0d9e7b12e393/LICENSE) · [app2smile 许可](https://github.com/app2smile/rules/blob/df6366a7024e0b3f0aa3510c5b791eea6f3cba89/LICENSE.md) · [fmz200 许可](https://github.com/fmz200/wool_scripts/blob/7bc19e8b57b4a67ecefade790574472de69074d0/LICENSE) · [ZenmoFeiShi 使用说明](https://github.com/ZenmoFeiShi/Qx/blob/5df3cafc468419e7b58b0f4a1b75df0786ab1c67/README.md#L7) · [Belcheck 使用说明](https://github.com/belcheckyoung/Belcheck-QX-AdBlock/blob/12a4f9a5d21dd7efbf35b6b4d0e7e28889d6d24c/README.md#L7-L18)

常用国产 App 的广告主机逐项核对了 App 专用规则与域名分类。生活、资讯、教育和音频类规则都只选择完整主机名。易车的同一主机上有需要放行的城市和广告回调路径，故本次保留其网络请求。使用者可在覆盖表查到每个广告位或广告主机的固定出处。[国产 App 独立广告主机](COVERAGE.md#国产-app-的独立广告主机) · [易车路径例外](https://github.com/easylist/easylistchina/blob/560a345168f36ca2bfbbf3280b0037451d6e3c80/easylistchina.txt#L15438-L15439)

生活和资讯 App 的主机分类另与 anti-AD 的 MIT 许可快照及 vokins/ad 的 GPL-2.0 许可快照核对。两份上游整表均无需装入 Loon。[anti-AD 许可](https://github.com/privacy-protection-tools/anti-AD/blob/c1d0a1ddb1a5d048f104e2a7eac991b43c3cca8f/LICENSE) · [vokins/ad 许可](https://github.com/vokins/ad/blob/5f177915e12fbaed055dd2ef79f56b97f689ac58/LICENSE)

### 短视频和购物广告监测的来源

穿山甲采用 AWAvenue 列出的两个完整日志主机。该项目的用户也在趣智校园及其支付宝小程序的广告清单里记录了这两个主机。[穿山甲主机](https://github.com/TG-Twilight/AWAvenue-Ads-Rule/blob/3b96f6337ee05400d5be302f7e9bdd5188839b82/Filters/AWAvenue-Ads-Rule-Loon.module#L549-L550) · [用户提交的广告主机记录](https://github.com/TG-Twilight/AWAvenue-Ads-Rule/issues/193)

京东的公开搜索样例分别列出曝光和点击地址，网页请求记录显示 `np` 由图片加载发起。Loon 的 `reject_img(200)` 会在本机返回 1×1 GIF。[京东曝光与点击样例](https://github.com/justoneapi-official/justoneapi-python/blob/fe5fb527f8b1b791635957d24280290155601a4c/docs/api-examples/getApiJdSearchItemListV2.json#L4360-L4361) · [浏览器网络记录，第 125 页](https://internet.hactcm.edu.cn/fileservice/network/file/2024/2/26/133534299256773962.pdf#page=125) · [Loon 原生动作](https://nsloon.app/docs/Rewrite/rewrite_v2/)

拼多多联盟的端点取自快递 100 适配，AdGuard 维护者另记录了该广告主机。本项目只取这条回调路径，并要求浏览器发送图片请求标记，以保留同一地址上的导航和其他用途。GitHub 文件使用固定提交，每日参与来源比对。官网脚本、课堂抓包和讨论跟帖在改动相应规则时复核。[联盟回调路径](https://github.com/fmz200/wool_scripts/blob/7bc19e8b57b4a67ecefade790574472de69074d0/Loon/plugin/split/partK/KuaiDi100.lpx#L154-L158) · [维护者跟帖](https://github.com/AdguardTeam/AdguardFilters/issues/225770#issuecomment-4045419446) · [逐项覆盖](COVERAGE.md#短视频和购物广告监测)

### 淘宝与 Tanx 已撤下的规则

此前两版对淘宝消息、调度和共享网关指定直连，并为其中三个主机追加网络例外。收到发送失败的反馈后，已撤下这些设置，让用户原有的 Loon 配置决定分流。公开的旺旺网页代码和 DNS 记录无法确定当前 iOS 客户端的收发路径或故障原因。[主机与资料](COVERAGE.md#淘宝站内消息) · [消息排查](COVERAGE.md#淘宝消息排查)

旧版拦截的 `opehs.tanx.com` 出现在阿里妈妈官方 iOS SDK 发布包和终端的 `/japi` 请求记录中。轻量版和懒人版均已撤下该主机和 `ef-dongfeng.tanx.com` 的拦截。[官方 iOS SDK](https://github.com/Alimama-TanxSDK/TanxSDK/tree/9f26282f362c32c15f3652072db01b18bf39563e) · [激励场景](https://cocoapods.org/pods/TanxSDK) · [终端记录](https://cn.v2ex.com/t/970893#reply10)

淘宝手机网页首页脚本 3.3.45 含两条轮播广告样例。`apearAD` 在展示时读取 `args.ifs`，其 JSONP 帮助函数追加回调名。主动点按使用另一个字段 `targetUrl`。复核该文件时 SHA-256 为 `8339e20400dea06004b67ce15ddb0b243096f917404e56c6723b1f43e211620a`。懒人版已撤下 `ifs.tanx.com/display_ifs` 的曝光复写和该主机的 HTTPS 解密。[淘宝首页脚本](https://g.alicdn.com/dinamic/h5-tb-home/3.3.45/index.min.js)

## Safari 网页助手

| 功能 | 采用的依据与本地适配 |
| --- | --- |
| YouTube 网页 | 参考 EasyList 记录的广告卡片层级，按首页、搜索页分别匹配。跳过广告的部分根据 YouTube 播放器实际控件编写，只点击当前可用的官方按钮。[EasyList 固定版本](https://github.com/easylist/easylist/blob/25c34f4d85f863466cf6efb8232bb55a20c6c5fb/easylist/easylist_specific_hide.txt#L8865-L8884) · [YouTube 广告格式](https://support.google.com/youtube/answer/2467968?hl=zh-Hans) |
| Pornhub 网页 | 从 EasyList 选取侧栏广告标识和投放链接前缀，依据 AdGuardFilters 的移动广告位和 TrafficJunky 元素收窄选择器。浏览器应用一张本地样式表。[EasyList 侧栏](https://github.com/easylist/easylist/blob/f02e1e02a696e62ba2fadefb9fa9df0ad3f80cf0/easylist_adult/adult_specific_hide.txt#L883) · [EasyList 投放链接](https://github.com/easylist/easylist/blob/f02e1e02a696e62ba2fadefb9fa9df0ad3f80cf0/easylist_adult/adult_specific_hide.txt#L1265) · [AdGuardFilters 移动规则](https://github.com/AdguardTeam/AdguardFilters/blob/3e12a9344bec9b7591af533217e7a15cf9ade5b3/MobileFilter/sections/specific_web.txt#L6194-L6200) |

上述广告位规则来自 The EasyList authors 和 AdGuard。EasyList 对其自有规则提供 GPL-3.0-or-later 或 CC BY-SA 3.0-or-later 双重许可，本项目适配的 EasyList 规则片段采用 GPLv3 选项。所引 AdGuardFilters 版本使用 GPLv3，仓库附有许可原文。[EasyList 许可与署名](https://easylist.to/pages/licence.html) · [AdGuardFilters 许可](https://github.com/AdguardTeam/AdguardFilters/blob/3e12a9344bec9b7591af533217e7a15cf9ade5b3/LICENSE) · [随附的 GPLv3 文本](licenses/GPL-3.0.txt)

YouTube 和网页去广告助手均从本仓的对应文件更新。Userscripts 可在扩展菜单检查和安装新版，定期检查默认关闭。已安装且没有更新地址的旧脚本需要手动安装一次新版。需要整站元素过滤时，还可选用 AdGuard for iOS。[Userscripts 更新实现](https://github.com/quoid/userscripts/blob/8b743e37dd7dfc8a510aff4e5e2ab8b1cc9210df/xcode/Ext-Safari/Functions.swift#L916-L928) · [默认更新设置](https://github.com/quoid/userscripts/blob/8b743e37dd7dfc8a510aff4e5e2ab8b1cc9210df/src/ext/shared/settings.js#L168-L191) · [AdGuard for iOS 设置](web/README.md)
