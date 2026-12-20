# Apple TV 轻量去广告

[复制订阅 URL](https://raw.githubusercontent.com/lingjieheti/loon-adlite/main/AppleTV-AdLite.lpx)

```text
https://raw.githubusercontent.com/lingjieheti/loon-adlite/main/AppleTV-AdLite.lpx
```

在 iPhone 的 Loon 中打开通过同一 Apple 账户同步的电视专用配置，把下面一行加到 `[Plugin]` 段。如果该段不存在，先添加 `[Plugin]` 标题。然后在 Apple TV 的 Loon 选择同步后的配置，使用规则模式。 [Loon 插件说明](https://nsloon.app/docs/Plugin/) · [Loon 配置同步版本说明](https://apps.apple.com/us/app/loon/id1373567447?platform=tv)

```ini
https://raw.githubusercontent.com/lingjieheti/loon-adlite/main/AppleTV-AdLite.lpx, enabled=true
```

如果电视版提供插件 URL 输入框，也可以在现有配置里直接添加。电视弹出键盘时，可用同一网络中的 iPhone 输入 URL。 [Apple TV 键盘输入](https://support.apple.com/zh-cn/guide/tv/atvb827791d6/tvos)

插件为家庭配件常用的 IPv4 私网及 Bonjour 地址补充绕过，并为 IPv6 链路本地地址、唯一本地地址和 Bonjour 组播提供直连规则。远程控制仍依赖苹果云端通信，插件为 Apple Push、IDS 和 iCloud 服务设定直连。已有本地规则的优先级高于插件规则。 [Apple 家庭中枢](https://support.apple.com/zh-cn/102557) · [HomeKit 通信安全性](https://support.apple.com/zh-cn/guide/security/sec3a881ccb1/web) · [Apple 网络要求](https://support.apple.com/en-us/101555) · [IDS 主机资料](https://mroi.github.io/apple-internals/) · [Loon 匹配优先级](https://nsloon.app/docs/Rule/)

广告拦截仅针对 10 个已审查的独立广告主机，沿用轻量版的域名证据。无需安装证书。共享播放域名、Apple TV+ 和 YouTube 的视频流沿用当前配置的分流。与视频合流的广告可能仍会显示。 [广告主机依据](COVERAGE.md#网页广告) · [套件来源记录](SOURCES.md)

离线测试覆盖插件权限、直连范围和流媒体域名。导入后可检查「家庭 → 家庭设置 → 家庭中枢与桥接」中的状态，并试用局域网配件、AirPlay、离家远程控制和一次普通视频播放。
