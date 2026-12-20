# Loon 轻量去广告｜iPhone 和 iPad 懒人版

**简体中文** · [繁體中文](README.zh-Hant.md) · [English](README.en.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Русский](README.ru.md) · [Français](README.fr.md) · [Español](README.es.md) · [العربية](README.ar.md) ｜ [赞助我](SPONSOR.md)

这是我在 iPhone 和 iPad 上自用的去广告插件，分享给日常使用中国大陆 App 的朋友，包括在华留学生。订阅后，Loon 会在本机按完整域名拦截已知广告请求。按需开启 HTTPS 解密后，还能过滤美团的部分开屏广告和拼多多搜索结果中明确标记的推广卡片。

微信和 QQ 的广告监测也有专门规则。广告曝光与 SDK 上报主机可直接拦截；公众号文章内的已知监测请求可在开启原有 HTTPS 解密后由 Loon 在本机处理。[微信与 QQ 广告监测](COVERAGE.md#微信与-qq-广告监测)

## 安装

**[一键安装懒人版](https://www.nsloon.com/openloon/import?plugin=https%3A%2F%2Fraw.githubusercontent.com%2Flingjieheti%2Floon-adlite%2Fmain%2FiPad-AdSuite.lpx)** · [订阅地址](https://raw.githubusercontent.com/lingjieheti/loon-adlite/main/iPad-AdSuite.lpx)

在 iPhone 或 iPad 上用 Safari 打开安装链接，在 Loon 确认导入。也可以把订阅地址粘贴到 Loon 的「配置 → 插件 → ＋」。域名拦截无需证书，规则在设备上运行，不加载远程脚本，也不收集使用记录。

已订阅「常用 App 去广告」合并版的用户，刷新原订阅即可。用过本项目其他去广告插件的用户，请在启用懒人版后停用旧的去广告条目，避免规则重复。

**已经订阅「基础去广告」？** 轻量版和懒人版都内置了[精选基础规则](COVERAGE.md#基础去广告)。在 Loon 的订阅规则中停用单独的「基础去广告 / AWAvenue」后，刷新并开启原插件，两版只开一份。外部规则仍会自行生效，插件不会替你关闭它。精简后可能多看到一些广告。

懒人版和轻量版包含大疆服务直连。刷新已有的插件订阅即可取得规则，在 Loon 的规则模式下生效。 [域名范围与来源](SOURCES.md#大疆服务直连)

淘宝消息改用你原有的 Loon 分流。两版都撤下了淘宝直连、绕行设置和两条 Tanx 域名拦截，懒人版也不再解密或改写淘宝网页的广告曝光请求。若发不出消息，请刷新原订阅，重新连接 Loon，再彻底退出并打开淘宝。收发是否恢复仍待真机确认。[变更范围](COVERAGE.md#淘宝站内消息) · [消息排查](COVERAGE.md#淘宝消息排查)

[Apple TV 专用版](APPLE-TV.md)支持添加到电视的现有 Loon 配置，并为家庭中枢保留局域网与苹果服务的直连。

## 内嵌广告

需要过滤微信公众号文章中的部分广告时，请在 Loon 3.5.1（978）或更新版本中开启复写，为插件列出的主机启用 HTTPS 解密，并在设备上信任自己生成的 Loon 证书。同一主机的其他请求也可能被解密，握手和处理响应会增加开销。 [Loon 解密说明](https://nsloon.app/docs/MitM/)

本订阅保留哔哩哔哩 App 共用接口 `app.bilibili.com` 的原有 HTTPS 连接。开屏、首页和竖屏推荐中的广告可能显示。

抖音推荐流规则通过了样本测试，当前 App 版本的实机效果仍待验证。已经剪进视频的口播广告需要手动跳过。

## 可选的 Safari 功能

YouTube 网页助手可在官方「跳过广告」按钮出现时尝试点击。网页过滤指南另有隐藏 Pornhub 部分广告位的助手。 [安装 YouTube 网页助手](youtube/README.md) · [网页过滤与 Safari 设置](web/README.md)

## 更新

GitHub 每天核对上游广告域名，每次都做安全审计。已审核的域名清单有变动，且审计和全部测试通过后，才会自动发布到原订阅地址。京东、拼多多等 App 的内嵌广告规则来源也每天比对，需要调整的规则经专项安全审计后发布。 [自动更新记录](https://github.com/lingjieheti/loon-adlite/actions/workflows/sync-ad-hosts.yml)

订阅地址跟随 `main`。在 Loon 把外部资源设为每天检查，即可随客户端刷新获取新版。回退时可把订阅地址中的 `main` 替换为目标提交的完整编号。 [提交历史](https://github.com/lingjieheti/loon-adlite/commits/main/) · [上游变动报告](https://github.com/lingjieheti/loon-adlite/actions/workflows/review-upstreams.yml)

[按 App 查看覆盖与限制](COVERAGE.md) · [逐项查看上游来源与适配](SOURCES.md) · [规则来源核查报告](audit.html) · [离线回归测试](tests/) · [安全审计](SECURITY-AUDIT.md)
