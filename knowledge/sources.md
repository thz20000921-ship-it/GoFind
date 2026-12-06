# 来源登记与核查边界

核查日期：**2026-11-09**。这是本项目开发时的核查快照，不是永久有效的平台规则。涉及新决策的功能、权限、价格和政策应在使用时重新核实。

V2 在 **2026-11-16** 用渲染浏览器重核 S01、S07，并新增技术来源 S27，范围见对应条目；其余既有条目仍保留原核查日期和缺口，没有因版本升级自动变成已核实新事实。动态调查与停止条件属于 GoFind 的方法设计，是否被 Agent 正确运用另按 [行为验收](../tests/behavior-scenarios.md) 检查。

同日内容运营升级新增 S28、S29：读取 YouTube 官方受众资料与原作者公开论文的相关部分，分别核对持续观看、分享与品牌结果的边界。它们不是 GoFind 的成交实测，也不补齐其他平台的历史资料缺口。

“正文已核查”表示通过公开网络工具打开并读取了与所列说法相关的正文，未必覆盖全站或完整研究；“摘要线索”不能作为已读原文。下列摘意为简短独立归纳，未打包第三方全文、付费素材或私人 Skill。方法卡中的操作设计与决策阈值是 GoFind 的应用方法，不冒充原作者验证过的效果。

## 市场用户与经营方法

<a id="s01"></a>
### S01 · SBA：市场研究与竞争分析

- 原始发布者：[U.S. Small Business Administration](https://www.sba.gov/counseling/plan-your-business/)。原市场研究 URL 已重定向到该页，同页含相应正文。
- 类型/访问：公共机构经营指南；相关正文已核查。
- 支持：需求、位置、替代价格、竞争与直接消费者研究应结合考虑；包含间接竞争。
- V2 重核：2026-11-16 通过 ego 打开原市场研究 URL，重定向到本页 `#market-research`，展开市场研究与竞争分析正文，确认需求、可触达位置、替代价格、直接研究和间接竞争的相关内容。用于把“用户当前怎样解决”转为调查对象，不证明具体渠道有效。
- 边界：美国经营语境的指导方法，不是任何具体市场的需求数据或成功保证。用于用户、渠道、竞品和报价研究。

<a id="s02"></a>
### S02 · Strategyzer：Value Proposition Canvas

- 原作者体系：[官方方法介绍](https://www.strategyzer.com/library/the-value-proposition-canvas)。
- 类型/访问：方法提出机构的专业资料，有商业产品；相关正文已核查。
- 支持：围绕客户任务、困难和期待结果设计价值，并通过客户证据检验匹配。
- 边界：工具框架不是产品市场匹配的证明；不将画布填满视为验证，不继承其营销效果宣称。

<a id="s11"></a>
### S11 · Nielsen Norman Group：网站可信度的用户研究

- 原研究者：[Trustworthiness in Web Design: 4 Credibility Factors](https://www.nngroup.com/articles/trustworthy-design/)，Aurora Harley，2016-05-08。
- 类型/访问：研究机构的可用性研究与案例说明；相关正文已核查。
- 支持：其研究中信息组织、预先披露、准确且及时的内容等影响用户信任。
- 边界：不能把历史定性网站研究变成当前任一平台的转化提升比例，也不能由“看起来可信”推定真实效果。

<a id="s12"></a>
### S12 · Stripe：定价策略

- 原始发布者：[Strategy of pricing](https://stripe.com/resources/more/strategy-of-pricing)，页面标注更新于 2025-08-07。
- 类型/访问：支付服务商的专业说明，有商业利益；相关正文已核查。
- 支持：成本、客户价值、竞争条件与计费结构是不同定价视角，需观察真实结果并调整。
- 边界：不是独立的价格因果研究；不直接采纳其对各行业的概括或收益举例作为本业务事实。

## 内容传播与持续认知

<a id="s28"></a>
### S28 · YouTube：受众行为与内容策略

- 官方：[Understand new, casual, & regular viewers](https://support.google.com/youtube/answer/10246996?hl=en)、[New, casual, & regular viewers tips](https://support.google.com/youtube/answer/13615784?hl=en)。
- 核查：2026-11-16，通过 ego 读取相关正文及截图；页面显示未登录，地区未知。核对受众分段、相近主题/熟悉形式、系列建议及单题观众未必回访的说明；未对账号后台做测试。
- 支持：平台建议按不同观看行为观察内容，既可试新主题，也可为持续观众制作相关内容；单条问题答案有价值不等于观众必然持续看账号。
- 边界：这是 YouTube 官方建议及其指标定义，不是所有平台的因果研究、品牌认知测量或成交保证。GoFind 的“不同问题共同证明一个客户认知”是待业务检验的规划方法，不冒充本来源已验证的结论。

<a id="s29"></a>
### S29 · Akpinar 与 Berger：Valuable Virality

- 原作者：[研究目录](https://jonahberger.com/research/)，[Wharton 作者公开论文](https://faculty.wharton.upenn.edu/wp-content/uploads/2017/01/Valuable-Virality.pdf)。Journal of Marketing Research，2017，54(2)，318–330，DOI `10.1509/jmr.13.0350`。
- 核查：2026-11-16，打开作者目录并取得其链接的公开 PDF；读取摘要、广告观察/实验设计、品牌在叙事中的作用及局限部分，未逐项重算统计或独立复现。PDF 原件仅作本地研究资料，不打包进项目。
- 支持：该研究分别测量分享与品牌相关结果；其中情绪表达、信息表达和品牌是否与叙事实质相关影响不同结果。这提供一种研究方向：可传播与品牌价值不必机械二选一，但需分别取证。
- 边界：实验品牌结果使用品牌评价、购买意向等，不能写成已核实净成交；其特定广告样本也不是中文自然流量算法。不能推出所有内容都要情绪化、植入广告或采用固定结构。应用为“检查客户问题、证明与内容价值的关联，再用实际下游行为验证”。

## 搜索与测量

<a id="s03"></a>
### S03 · Google Trends 数据 FAQ

- 官方：[FAQ about Google Trends data](https://support.google.com/trends/answer/4365533?hl=en)。
- 类型/访问：工具官方指标说明；相关正文已核查。
- 支持：搜索请求样本、地区/时间归一化与 0–100 相对指数，不能读成绝对搜索量。
- 边界：不代表其他搜索平台、购买意愿或本产品市场规模。

<a id="s04"></a>
### S04 · Search Console 搜索表现

- 官方：[Performance report: Overview and basic setup](https://support.google.com/webmasters/answer/7576553?hl=en)。
- 类型/访问：工具官方说明；相关正文已核查。
- 支持：自有站点查询、点击、曝光、CTR 与维度；个性化/时间/设备影响手动复现搜索。
- 边界：自有资产表现不是市场总搜索量，查询表也不等于全量用户需求。

<a id="s05"></a>
### S05 · Google：AI features and your website

- 官方：[AI features and your website](https://developers.google.com/search/docs/appearance/ai-features)。
- 类型/访问：搜索官方文档；相关正文已核查。
- 支持：基础 SEO 继续适用；相关 AI 功能纳入 Search Console 总体 Web 搜索表现。
- 边界：不是所有 AI 引擎的算法；没有单独报表就不能编造 AIO 流量和成交。

<a id="s06"></a>
### S06 · Google：生成式搜索优化说明

- 官方：[Optimizing your website for generative AI features on Google Search](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)。
- 类型/访问：搜索官方文档；相关正文已核查。
- 支持：基础 SEO 与对用户有用、独特且有经验依据的内容；不应为操纵结果大规模生成查询变体内容。
- 边界：不能承诺收录、引用、推荐或成交；不把 Google 说明推广成全平台 GEO 规则。

<a id="s07"></a>
### S07 · GA4 漏斗探索

- 官方：[Funnel exploration](https://support.google.com/analytics/answer/9327974?hl=en)。
- 类型/访问：分析工具官方文档；相关正文已核查。
- 支持：开放/封闭漏斗、顺序和去重规则会改变结果的含义。
- V2 重核：2026-11-16 通过 ego 读取相关官方正文，确认进入步骤、顺序、首次计数及时间条件影响解释。用于要求后台诊断核对口径，不能把不关联的访客/订单汇总自动当用户级闭合漏斗。
- 边界：GA4 的计数不自动等于社交平台、订单系统或自定义漏斗口径。

<a id="s08"></a>
### S08 · GA4 归因

- 官方：[Get started with attribution](https://support.google.com/analytics/answer/10596866?hl=en)。
- 类型/访问：分析工具官方说明；相关正文已核查。
- 支持：归因按模型分配可观测路径中的功劳。
- 边界：归因分配不能单独证明“没有该渠道就不会成交”；GoFind 的因果判断还依据受控实验研究。

<a id="s09"></a>
### S09 · Microsoft ExP：实验数据质量

- 原实践团队：[Data Quality: Fundamental Building Blocks for Trustworthy A/B testing Analysis](https://www.microsoft.com/en-us/research/articles/data-quality-fundamental-building-blocks-for-trustworthy-a-b-testing-analysis/)，2021-11-09。
- 类型/访问：实验平台团队的技术实践；相关正文已核查。
- 支持：分组比例不符、缺失、重复、延迟和分组单元错误会损害实验解释。
- 边界：不是营销行业的统一样本数、转化率或停止阈值。

<a id="s10"></a>
### S10 · 受控实验原作者：Practical Guide

- 原作者站：[Practical Guide to Controlled Experiments on the Web](https://exp-platform.com/practical-guide/)，KDD 2007。
- 类型/访问：原作者公开论文介绍与摘要已核查；链接论文全文未作为已精读资料。
- 支持：随机受控实验用于估计行为影响；功效、样本、随机分配与限制需要考虑。
- 边界：没有由此实现统计引擎，不将观察性的两条内容比较称随机试验；未打包受版权限制的论文。

<a id="s26"></a>
### S26 · Microsoft ExP：真实分组故障案例

- 原实践团队：[Alerting in Microsoft’s Experimentation Platform](https://www.microsoft.com/en-us/research/articles/alerting-in-microsofts-experimentation-platform-exp/)，2021-03-03。
- 类型/访问：原团队的实务案例；相关正文已核查。
- 支持：旧的损坏设备 ID 与新 ID 的组间读取差异导致样本比例异常，团队修正后重启测试。
- 边界：用于提醒先查测量/分组，不证明本项目需要复制其告警系统或任何营销效果数值。

## 平台：已核查事实与尚未核查的入口

<a id="s13"></a>
### S13 · Google 本地排名说明

- 官方：[Tips to improve your local ranking](https://support.google.com/business/answer/7091?hl=en)。
- 类型/访问：Google Business Profile 官方说明；相关正文已核查。
- 支持：其本地结果考虑相关性、距离与知名度等，业务信息应准确。
- 边界：不能套用为美团/抖音本地排名机制，也不能保证某家店排名上升。

<a id="s14"></a>
### S14 · GitHub Acceptable Use Policies

- 官方：[GitHub Acceptable Use Policies](https://docs.github.com/en/site-policy/acceptable-use-policies/github-acceptable-use-policies)。
- 类型/访问：平台规则；相关正文已核查。
- 支持：垃圾推广、虚假互动、个人信息滥用及在他人账号下推广的具体限制。
- 边界：仍需遵守具体仓库/社区规范；公开可读不代表有权接触作者或使用其个人资料营销。

<a id="s15"></a>
### S15 · Reddit Spam

- 官方：[Spam](https://support.reddithelp.com/hc/en-us/articles/360043504051-Spam)，页内标注更新于 2026-10-30。
- 类型/访问：平台规则；相关正文已核查。
- 支持：不允许重复或未经请求的大规模互动，社区有附加规则。
- 边界：不能据此认定某条具体推广已获许可；未核实“统一自推比例”或跨社区通用配额。

<a id="s16"></a>
### S16 · 小红书官方学习与聚光入口

- 官方入口：[学习中心笔记课程](https://school.xiaohongshu.com/lesson/normal/af0fe7e97bb0433fac9da5d1df52b07f)、[聚光帮助页面](https://ad.xiaohongshu.com/next_help/docs/eae1a1c3fbf7b7390e7aa5657161638a)。
- 类型/访问：搜索摘要线索；尝试打开后前者不可访问、后者正文为空。
- 摘要提到关键词规划/报表等，但**未核实当前功能、会员、字段、自然流量规则或效果**。不能作为已读官方正文引用，任务中需用有授权的原生入口补核。

<a id="s17"></a>
### S17 · 抖音安全与信任中心

- 官方入口：[透明度页面](https://trust.douyin.com/transparency)。
- 类型/访问：搜索摘要线索；打开时无可读正文。
- 摘要只提供算法透明度相关内容的线索，未核实具体机制、权重、阈值或创作效果，不作为运营算法依据。

<a id="s18"></a>
### S18 · 抖音电商学习中心

- 官方入口：[罗盘商品卡诊断资料](https://school.jinritemai.com/doudian/web/articlev0/aHoajYgdSwKr)。
- 类型/访问：搜索摘要线索；原页重定向后无可读正文。
- 只将罗盘作为可调查工具候选；当前账号能否用、字段和含义未核实，不宣称完成后台或真实成交调查。

<a id="s19"></a>
### S19 · 美团服务零售业务履约规则

- 官方：[服务零售业务商户履约保障管理办法](https://rules-center.meituan.com/m/detail/guize/102?commonType=3)，页内发布日期 2026-09-11。
- 类型/访问：平台规则；相关正文已核查。
- 支持：其适用商户需遵守交易快照约定，商品/服务描述和实际履约、核销条件有关。
- 边界：类目、地区及后续行业细则影响适用；不是所有本地生活平台或所有美团类目的统一规则。

## 宿主入口

<a id="s20"></a>
### S20 · Codex 项目指令

- 官方：[Custom instructions with AGENTS.md](https://developers.openai.com/codex/guides/agents-md)；本轮重定向到 [ChatGPT Learn 对应文档](https://learn.chatgpt.com/docs/agent-configuration/agents-md)。
- 类型/访问：官方说明；相关正文已核查。
- 支持：Codex 按作用域发现项目指令，目录层级和大小限制影响加载。GoFind 使用根目录入口，不修改宿主私人设置。
- 2026-11-16 补核：[当前官方正文](https://learn.chatgpt.com/docs/agent-configuration/agents-md) 说明指令链在运行开始时构建，TUI通常为启动会话时；指导内容陈旧时重启。GoFind 在当前对话显式重读文件只证明当前Agent取得了该文本，不证明桌面其他会话或DSH/Claude已热更新；本轮未做这些宿主的全量加载对照。
- 边界：本项目没有测试所有宿主版本或用户配置，新增文件后在根目录开新会话更清楚。

<a id="s27"></a>
### S27 · ego 插件与 DSH 装载原始资料

- 原项目：[ego 插件 README 固定快照](https://upd.dev/citrolabs/ego-lite/src/commit/bacaece43900e8ca68eea3b6f1663835ea38df9e/plugins/ego/README.md)、[DeepSeek Harness 包与 profile 指南](https://github.com/deepseek-ai/deepseek-harness/blob/master/docs/user/develop/basic/publish.md)。
- 核查：2026-11-16，通过 ego 打开相关正文。ego 镜像站先遇安全验证，交给用户完成后在同一任务恢复读取，再打开 DeepSeek 官方仓库指南。
- 支持范围：ego 文档将 DSH 插件按 profile 加载，注册打包的 Skill；DSH 原文说明 profile 的 bundle 层、装载顺序及 `--dump-config` 核对入口。因此“包已安装”“本次 profile 已加载”“Skill 已读”“浏览器已执行”需分别取证。
- 边界：仅技术发现机制，不是营销知识依据。没有在本轮安装或启动 DSH，没有验证用户私人 profile，也没有宿主/模型对照结论。GoFind 不打包该插件、Skill 正文或 ego API；当前安装版本的操作以现场指南为准。
- 2026-11-16 多环境补核：实际运行安装版本的`skill`、环境与空间主题帮助、`import --help`及来源列表。可取得环境唯一ID，显式指定现有环境并核对返回归属；环境选择仅适用于新空间。帮助要求每个browser块只用一组`--profile`，来源列表不能代替ego环境列表。本轮只有1个已有环境，未验证跨环境独立性；原始帮助和账号证据仅保存在私有任务，不复制API。指标支持范围以逐账号只读实测为准。

## 工程与工具实现参考

以下只用于观察已有项目形态、可选工具和竞争环境，**不是核心运营知识的主要依据，也不是 GoFind 依赖**。README 中的集成数量、效果和合规宣称未独立实测。

<a id="s22"></a>
### S22 · coreyhaines31/marketingskills

- 原项目：[README](https://github.com/coreyhaines31/marketingskills)。通过 GitHub 工具读取了当前 README 与相关 issue 原文。
- 类型：独立开源实现，作者自述。
- 参考：按任务组织营销能力的项目形态；没有复制或改写其 Skill 正文作为 GoFind 核心方法。具体竞争观察见公开示例。

<a id="s23"></a>
### S23 · Plausible Analytics

- 原项目：[README](https://github.com/plausible/analytics)。通过 GitHub 工具读取了当前 README。
- 类型：开源分析产品，作者自述。
- 参考：已有分析工具能提供目标/转化、导出等能力，按需使用现有工具即可；未部署、接入或独立测试其功能/隐私宣称。

<a id="s24"></a>
### S24 · Dataslayer Marketing Skills

- 原项目：[README](https://github.com/Dataslayer-AI/Marketing-skills)。通过 GitHub 工具读取了当前 README。
- 类型：供应商相关开源实现，作者自述。
- 参考：真实数据连接与分析的已有供给，不据此复制分析引擎或假设用户拥有账号。未安装/实测连接。

<a id="s25"></a>
### S25 · GoMarble marketing-agent

- 原项目：[README](https://github.com/gomarble-ai/marketing-agent)。通过 GitHub 工具读取了当前 README。
- 类型：供应商相关实现，作者自述。
- 参考：广告账户能力与明确变更边界的已有供给。未登录、购买或执行任何广告动作，不将其范围/效果宣称写成实测事实。

<a id="s30"></a>
### S30 · op7418/Humanizer-zh（MIT）

- 原项目：[SKILL.md](https://github.com/op7418/Humanizer-zh/blob/main/SKILL.md)（上游参考 `blader/humanizer` 与 `hardikpandya/stop-slop`）。2026-12-06 直接读取公开仓库 `SKILL.md` 全文与 MIT 许可声明。
- 支持范围：提取其“事实与确定度守恒优先于润色”的编辑底线，以及铺垫代陈述、假对比（“不仅…更是…”）、拔高套话、动词虚化（“进行+动词”）等模板化病灶检查逻辑，结合真人出镜场景重写进本仓库口播精工方法。
- 边界：原项目面向书面文本润色，不能直接解决产品实际操作流程核对或镜头呼吸停顿，也不用于承诺绕过任何检测器。

<a id="s31"></a>
### S31 · linwanjiu/short-video-copy（MIT）

- 原项目：[short-video-copy](https://github.com/linwanjiu/short-video-copy)（含 `SKILL.md`、`presets/timing.md`、`presets/punctuation.md`、`presets/tones.md`、`scripts/timing.mjs`）。2026-12-06 直接读取公开仓库原件与 MIT 许可声明。
- 支持范围：参考其按平台语速与标点停顿核算口播秒数的物理计时思路、单分句字数上限及断句气口规范，在本仓库独立实现 `scripts/calc_timing.py` 并增加 AI 套话词与真实流程对表约束。
- 边界：未采用其“先盲出通用稿再追问四参数”的交互流程；本仓库坚持拍前先核准产品真实流程、买点与时长依据再动笔。

<a id="s32"></a>
### S32 · 三平台轻量内容加热官方规则与零二手假数字原则

- 官方核查范围（2026-12-06 检索核对）：
  1. **微信视频号加热（微信豆，`weixin.qq.com`）**：短视频通常按 500 豆倍数起投，手动结束加热返还未消耗余额；非挂车普通视频推广目标为「点赞评论数 / 关注数 / 播放数」（挂车视频为商品点击/成交）；定向支持兴趣领域、性别、年龄段、省市及粉丝/群聊；严禁加热侵权、绝对化用语及非挂车长时间单调吹捧单一商品等过度营销内容。
  2. **小红书薯条与抖音 DOU+（`xiaohongshu.com` / `douyin.com`）**：非商业组件普通内容加热目标同样聚焦阅读/播放、点赞评论收藏互动与粉丝关注，审核严于普通自然发布（严打站外微信号导流与硬广，未消耗余额按规则退回；可用加热准入状态辅助排查作品是否触发违规拦截）。
- 零二手假数字纪律：由于三大平台官方从未公开算法固定权重百分比或全行业统一完播/点击及格线，本仓库已剔除二手营销文章中的泛行业固定百分比表，统一采用**「创作者后台官方同类均值对比 + 同关键词真同行公开比值 + 本账号前序历史基线」**三把真标尺，并在实际加热前核对用户账号当下的真实界面选项。
