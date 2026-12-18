# 更新日志

## 1.7.0 (2026-12-19)

Features:
  - 适配国服舞萌DX2027合并版本与“回”牌映射 -> [#68](https://github.com/TrueRou/maimai.py/pull/68)
Bugfixes:
  - 修复国服2027与日服CiRCLE的B15版本下界 -> [#69](https://github.com/TrueRou/maimai.py/issues/69)
  - 修复水鱼 chart_stats 曲线空槽位导致拟合数据错位 -> [#70](https://github.com/TrueRou/maimai.py/issues/70)
  - circle（舞萌2027）后的ap额外加分 -> [#71](https://github.com/TrueRou/maimai.py/issues/71)

## 1.6.1 (2026-11-01)

Bugfixes:
  - 修复 ArcadeProvider 请求 Aime 服务器时存在问题 -> [#67](https://github.com/TrueRou/maimai.py/issues/67)

## 1.6.0 (2026-09-28)

Features:
  - DivingFishProvider 全面转向水鱼账号 OAuth：Provider 配置 `client_id`/`client_secret`，通过 `PlayerIdentifier(ref=...)` / `PlayerIdentifier(sub=...)` 或 credentials 中的 subject 字符串指定玩家 -> [#63](https://github.com/TrueRou/maimai.py/pull/63)
  - OAuth access token 通过 MaimaiClient 全局缓存复用（支持 Redis 后端跨进程共享）
  - MaimaiRoutes / CLI 支持 `divingfish_client_id` / `divingfish_client_secret` 配置（环境变量 `DIVINGFISH_CLIENT_ID` / `DIVINGFISH_CLIENT_SECRET`）
  - OAuth 模式下 `maimai.bests()` 自动拉取全量成绩后本地裁剪 B50
  - 新增异常 `PlayerNotAuthorizedError`（未授权/缺少 scope，消息中包含缺失的 scope）与 `RateLimitError`（每日配额/换票限流）

Bugfixes:
  - 修复 DivingFishProvider 曲线数据（chart_stats）反序列化：全连分布错取自达成率分布 `dist` 的旧槽位，现改用水鱼独立的 `fc_dist` 字段（[非FC, FC, FCP, AP, APP]），并兼容旧版响应格式
  - `DivingFishProvider.get_curves` 改为调用实例方法 `_deser_curve`，子类覆写曲线反序列化可以生效

**Breaking Changes**:
  - 移除 DivingFishProvider 的 `developer_token` 参数及对应开发者 API 端点支持，迁移指南见 [迁移文档](./migration.md)
  - `PlayerIdentifier` 新增 `ref`、`sub` 字段，用于 DivingFish OAuth
  - `MaimaiRoutes` / CLI 移除 `divingfish_token` 参数与 `--divingfish-token` 选项，环境变量 `DIVINGFISH_DEVELOPER_TOKEN` 不再生效

## 1.5.2 (2026-06-26)

Bugfixes:
  - LXNSProvider 数据源在上传信息时不支持传入包含删除曲的成绩 -> [#60](https://github.com/TrueRou/maimai.py/pull/60)
  - LXNSProvider 类的 _check_response_player 方法在某些情况下抛出错误类型的异常 -> [#59](https://github.com/TrueRou/maimai.py/pull/59)
  - 修复 “彩” 姓名框国服版本归属不正确的问题
  - 修复 DivingFishProvider 不支持 "maimai でらっくす PRiSM PLUS" 版本号的问题

Features:
  - 支持 机台数据源 1.55 Mai-Encoding

## 1.5.1 (2026-06-11)

Features:
  - 修改当前版本号为 MAIMAI DX CIRCLE

## 1.4.4 (2026-06-09)

Bugfixes:
  - 修复“设置对手“时抛出意料之外异常的问题 -> [#57](https://github.com/TrueRou/maimai.py/pull/57)

## 1.4.3 (2026-05-26)

Bugfixes:
  - 支持 lxml 6.x (兼容 Python 3.14) -> [#56](https://github.com/TrueRou/maimai.py/pull/56)

## 1.4.2 (2026-02-28)

Features:
  - Version枚举类考虑增加对日服/国际服版本的支持 -> [#53](https://github.com/TrueRou/maimai.py/issues/53)
  - 水鱼查分器支持通过 login cookie 查询所有成绩 -> [#54](https://github.com/TrueRou/maimai.py/pull/54)
  - 实现 ArcadeProvider 接口的替代方案，可以获取玩家简略成绩
Bugfixes:
  - 修复 WechatProvider 的 CookieJar 被错误地共享导致的认证问题
  - 使用 LXNS 歌曲数据源是无法获取匹配类似 100998 的特殊宴谱 -> [#44](https://github.com/TrueRou/maimai.py/issues/44)

## 1.4.0 (2026-02-10)

Bugfixes:
  - 修复 WechatProvider 不能正确获取 Cookies 的问题
  - 正式确认 ArcadeProvider 接口不可用

## 1.3.9 (2026-02-04)

Features:
  - RESTful Client 现支持过滤分数 -> [#43](https://github.com/TrueRou/maimai.py/issues/43)
  - ScoreExtend 现支持 dx_star, version 属性 -> [#46](https://github.com/TrueRou/maimai.py/issues/46) [#50](https://github.com/TrueRou/maimai.py/pull/50)
  - 水鱼查分器支持通过 Import-Token 查询所有成绩 -> [#47](https://github.com/TrueRou/maimai.py/pull/47)

Known Issues:
  - ArcadeProvider接口暂时不可用 -> [#49](https://github.com/TrueRou/maimai.py/issues/49)

## 1.3.8 (2025-11-24)

Bugfixes:
  - RESTFUL get_players 缺少 WechatPlayer 类型
  - PlayerItemType 泛型 TypeVar 使用错误 -> [#45](https://github.com/TrueRou/maimai.py/pull/45)

## 1.3.7 (2025-10-08)

Features:
  - WechatProvider 现支持 获取游玩记录 -> [#41](https://github.com/TrueRou/maimai.py/issues/41)
  - 更新四个区域中文翻译
  - RESTful Client 现支持 WechatProvider 和链式更新

Bugfixes:
  - 修复部分 slots 与 dataclass 接口不匹配的问题
  - 修复宴会场谱面更改后，测试用例没有跟进的问题

## 1.3.6 (2025-08-22)

Features:
  - WechatProvider 现支持 获取好友 和 设置对手 的功能
  - WechatProvider 现支持 IPlayerProvider 接口 -> [#36](https://github.com/TrueRou/maimai.py/pull/36)
  - LXNSProvider 现支持 使用OAuth认证 来访问接口

Bugfixes:
  - 修复 LXNSProvider 在获取单个成绩、最佳成绩时无法使用个人API密钥
  - 修复宴会场谱面无法正确获取、更新的问题
  - 修复包含多个宴会场谱面的曲目不容易区分和识别的问题
  - 修复 maimai.players() 类型提示不清晰的问题 -> [#37](https://github.com/TrueRou/maimai.py/issues/37)

**Breaking Changes**:
  - 为了正确支持宴会场谱面，Score.id 可能超出100000。如果您直接使用 Score.id 匹配 Song.id，可能会导致错误。
  - 如果您使用 MaimaiSongs.by_id() 或者 MaimaiScores.get_mapping()，则完全不受影响。

## 1.3.5 (2025-08-05)

Features:
  - 添加 `maimai.updates_chain()` 方法来支持链式更新
  - 支持 `maimai.minfo()` 方法使用歌曲ID作为关键词搜索

## 1.3.4 (2025-08-01)

Bugfixes:
  - 修复机台接口始终返回 200 空响应的问题
  - 修复 RestfulClient 使用 `with_curves` 参数出现的缓存次序问题

## 1.3.3 (2025-07-19)

Features:
  - MaimaiRoutes 支持指定 `with_curves` 参数
  - 允许 `maimai.minfo()` 方法可空提供 `PlayerIdentifier` 参数
  - 当请求超时发生时进行重试 -> [#23](https://github.com/TrueRou/maimai.py/issues/23)
  - 在 `Song` 中添加 `level_dx_score` 属性

## 1.3.2 (2025-07-10)

Features:
  - 完全重构文档 -> [#33](https://github.com/TrueRou/maimai.py/issues/33)

Bugfixes:
  - 修复使用 Redis 缓存时，初始化空成绩列表时抛出异常的问题
  - 修复别名异常覆盖的问题 -> [#34](https://github.com/TrueRou/maimai.py/issues/34)

## 1.3.1 (2025-06-29)

Features:
  - 引入 MaimaiClientMultithreading 来保证单例 -> [#29](https://github.com/TrueRou/maimai.py/pull/29)
  - 在静态数据类型中添加更多功能方法 -> [#28](https://github.com/TrueRou/maimai.py/issues/28)

Bugfixes:
  - 修复误以为国服存在 `maimai でらっくす PLUS` 的 20000 版本号问题
  - 使用 Arcade 数据源获取分数时有时会抛出 ValueError 异常 -> [#25](https://github.com/TrueRou/maimai.py/issues/25)
  - `maimai.bests()` 可能返回超过50个成绩 -> [#32](https://github.com/TrueRou/maimai.py/issues/32)
  - dataclasses 没有正确使用 __slots__ -> [02f6189](https://github.com/TrueRou/maimai.py/commit/02f61892144ff6ac7eea3181452c9aefd4514bc3)

**Breaking Changes**:
  - MaimaiScores 的 `by_song()`, `filter()` 直接返回列表，不再是迭代器
  - `maimai.minfo()` 现在返回一个结构化的 PlayerSong 对象，不再是元组
  - `maimai_scores.get_distinct()` 被删除，因为它的功能已经被 `maimai_scores.configure()` 替代

## 1.3.0 (2025-06-19)

Features:
  - **开始支持 Python 3.9**
  - 暴露全新的 MaimaiRoutes 作为 API 拓展 -> [982a2ff](https://github.com/TrueRou/maimai.py/commit/982a2ff32edadc2e71be8ff8505a8152467cfd49)
  - 修复被机台封锁后返回 200 的问题 -> [3bc7830](https://github.com/TrueRou/maimai.py/commit/3bc7830fa5ca047cd2567badc747825ae2bba28e)
  - 添加 maimai.bests() 方法来获取 B50 成绩
  - 添加 maimai.minfo() 方法来获取 歌曲 + 歌曲成绩
  - 机台数据源获取分数时会携带 `play_count` 游玩次数数据

Bugfixes:
  - 基于状态码识别的特殊处理异常无法正常抛出 -> [#22](https://github.com/TrueRou/maimai.py/issues/22)

**Breaking Changes**:
  - MaimaiItems 的 `filter()` 直接返回列表，不再是迭代器
  - MaimaiSongs 的 `by_artist()`, `by_genre()`, `by_bpm()`, `by_versions()`, `by_keywords()`, `filter()` 直接返回列表，不再是迭代器
  - PlateObject 的结构更改为 `song: Song, levels: set[LevelIndex], scores: list[Score]` 而不再是单独的 PlateSong 和 PlateScore