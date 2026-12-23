# grok-skills-cn

一套面向中文工作流与跨境日常场景的开源 AI Agent Skills 集合（共 17 个可复用技能），遵循标准的 `SKILL.md`（YAML frontmatter + Markdown 指令正文）格式，适用于 **Claude Agent Skills**、**Cursor** 及其他支持技能加载的 AI 编程/效率助手。

---

## 技能目录（按分类）

### 1. 购物与跨境比价（Shopping）
- [`cn-ecommerce-buying`](skills/cn-ecommerce-buying/SKILL.md)：淘宝、天猫、京东、拼多多新品比价指南——核对真实 SKU 规格价、区分公开索引价与实付价、排查 88VIP/PLUS 倒挂、识别刷单与假旗舰店、3C 验机及四平台价保申诉。
- [`sea-ecommerce-my`](skills/sea-ecommerce-my/SKILL.md)：马来西亚 Shopee MY 与 Lazada MY 叠券与防假指南——3 槽位/4 层叠券互斥矩阵、Code 券覆盖风险、LazMall/Shopee Mall 赔付核验、ShopBack 返现对照及防风控红线。
- [`china-my-consolidation`](skills/china-my-consolidation/SKILL.md)：中国至马来西亚集运与税费估算指南——官方集运（菜鸟）与私人代运决策、普货/敏感货分箱红线、体积重（抛重）估算、RM500 以下 10% LVG 销售税及电器电压适配（截至 2026-11，使用前需复核）。
- [`price-history-verification`](skills/price-history-verification/SKILL.md)：全网历史价格核验与查询路由——淘宝/京东（慢慢买 + 购物党 + 什么值得买）、Shopee/Lazada MY（BigGo MY）查询路由，排查「先涨后降」及拼多多自动化盲区诚实标注。
- [`xianyu-shopping`](skills/xianyu-shopping/SKILL.md)：闲鱼（goofish.com）二手挑货方法——近 7 天行情锚定、卖家信用与贩子识别、翻新/高仿排查、议价话术、验货宝局限与站内防骗红线。

### 2. AI 视频与生图（AI Video / Images）
- [`video-prompt-writing`](skills/video-prompt-writing/SKILL.md)：AI 视频提示词写作规范——覆盖 Google Veo、可灵 Kling 4.0、即梦 Seedance 2.5、Runway Gen-4/4.5、海螺 MiniMax 等文生/图生视频单镜头公式与多镜头时间轴写法。
- [`ai-short-film-storyboarding`](skills/ai-short-film-storyboarding/SKILL.md)：15–60 秒 AI 短片与微短剧剧情及分镜编排——四节拍结构、分镜表字段、一次生成 vs 分条剪辑、角色一致性控制与模型选型。
- [`ai-video-generation-workflow`](skills/ai-video-generation-workflow/SKILL.md)：AI 视频端到端工作流——工具选型与价格核对、首帧再图生视频、人物场景一致性、动作迁移、多镜头拼接、配乐与剪映后期、翻车修复与提质、发布规格及版权肖像注意事项。
- [`drone-cinematography`](skills/drone-cinematography/SKILL.md)：无人机电影运镜指南——Mode 2 打杆组合、Cine/EXP/云台流畅设置、智能飞行模式、D-Log M 与 180° 快门，以及把运镜写进 AI 短片提示词与分镜、在 Blender 里复现航拍镜头（含马来西亚 CAAM 与中国法规要点）。
- [`gpt-image-prompt-writing`](skills/gpt-image-prompt-writing/SKILL.md)：OpenAI 生图提示词（ChatGPT Images / gpt-image API）指南——写实与风格化结构公式、画面精确文字、多轮局部编辑、人物一致约束与 API 参数要点。

### 3. 创意软件工作流（Creative Apps）
- [`apple-creator-studio-guide`](skills/apple-creator-studio-guide/SKILL.md)：Apple 创作坊（Apple Creator Studio）全套 App 指南——涵盖 Final Cut Pro、Logic Pro、Pixelmator Pro、Motion、Compressor、MainStage、Keynote、Pages、Numbers 与无边记的操作、AI 功能及 AppleScript/命令行自动化参考。
- [`blender-guide`](skills/blender-guide/SKILL.md)：Blender 使用指南——界面与导航、快捷键、建模与修改器、Principled BSDF 材质、灯光与相机、EEVEE/Cycles 选择、动画输出、命令行无头渲染与 bpy 要点，以及摄影镜头和 AI 短片用法（含 5.3 Gaussian Splat）。
- [`skill-228bdd9f`](skills/skill-228bdd9f/SKILL.md)：学习视频剪辑与剪映实操——剪辑思维与节奏、Mac 版剪映专业版六步出片流程、快捷键与导出参数、字幕/配乐/音效/调色规范、新手四阶段练习，以及用剪映 MCP 生成和修改草稿后再人工精修。

- [`claude-codex-quota-check`](skills/claude-codex-quota-check/SKILL.md)：Claude（Pro/Max）与 Codex（ChatGPT Plus/Pro）订阅额度实时查询——通过官方 CLI 读取 5 小时与每周用量百分比及重置时间，不接触任何登录凭据，附 quota_check.py 脚本。

- [`skill-41063d86`](skills/skill-41063d86/SKILL.md)：三模型圆桌互撕与决策压测——让 Grok、GPT、Claude 对同一问题盲答亮牌、点名拆台并强制收敛，默认三轮、多数决落锤，顶部交付决策结果卡；支持 Mac 本地三官方 CLI、API Key、本地圆桌引擎与单模型模拟兜底，消耗额度前须经用户确认。

### 4. 审美与设计评审（Aesthetics）
- [`aesthetics-guide`](skills/aesthetics-guide/SKILL.md)：通用审美与设计评审规范——先过意图、层级、对比、克制、秩序与廉价信号自查，再按 PPT/平面、社媒封面、摄影调色、穿搭、室内、产品与文案领域执行。

### 5. 情感沟通（Dating Communication）
- [`dating-communication-guide`](skills/dating-communication-guide/SKILL.md)：约会与情感沟通参考指南——基于尊重与双向投入原则，提供聊天开场、回复节奏、情绪安抚、初次见面、焦虑疏导及边界感处理建议。

---

## 使用方法（Claude Agent Skills / Cursor）

本仓库每个技能目录均包含独立的 `SKILL.md`，顶部带有 `name` 与 `description` YAML 元数据，可直接按需选用：

1. **Claude Agent Skills / Claude Code**：
   - 克隆本仓库后，将所需技能目录（例如 `skills/cn-ecommerce-buying`）复制到项目的 `.claude/skills/` 或用户目录 `~/.claude/skills/` 下：
     ```bash
     cp -r skills/cn-ecommerce-buying ~/.claude/skills/
     ```
2. **Cursor**：
   - 将需要的 `skills/<slug>/SKILL.md` 放入工作区技能/规则目录，或在对话中直接引用对应 `SKILL.md` 文件；请保留顶部的 YAML frontmatter 以便助手按 `description` 自动匹配触发条件。
3. **协同使用建议**：
   - 买中国新品用 `cn-ecommerce-buying` + `price-history-verification`；买闲鱼二手用 `xianyu-shopping`；需要寄往马来西亚时衔接 `china-my-consolidation`，并与 `sea-ecommerce-my` 算出的本地实付价对比。
   - 做 AI 短片时先用 `ai-short-film-storyboarding` 定剧情与分镜表，再用 `video-prompt-writing` 拆写单条提示词；需要航拍运镜或把镜头写进提示词/分镜时查 `drone-cinematography`；需要三维镜头、相机运动或把渲染通道交给 AI 时衔接 `blender-guide`。

---

## 参考来源（Sources）

### 开源项目与比价架构
- [DaizeDong/shopping-aggregator](https://github.com/DaizeDong/shopping-aggregator) — 消费比价 Skill 架构参考
- [WeiyuZheng-CN/dsh-ecom-price](https://github.com/WeiyuZheng-CN/dsh-ecom-price) — 淘宝/京东只读比价与 SKU 核价实测
- [Funmula-Corp/BigGo-MCP-Server](https://github.com/Funmula-Corp/BigGo-MCP-Server) — 支持马来西亚区（MY）的跨平台搜索与历史价 MCP
- [Subwoofer91/cn-ecommerce-mcp](https://github.com/Subwoofer91/cn-ecommerce-mcp) — 公开索引价与实付价分离检索参考
- [h382110229/price-hunter](https://github.com/h382110229/price-hunter) — 三大电商官方联盟查券 MCP 参考
- [Rexray117/MarketSpider-Agent-Skill](https://github.com/Rexray117/MarketSpider-Agent-Skill) — 无 GUI 比价数据导出参考
- [aimanzahar/CheckLaPrice](https://github.com/aimanzahar/CheckLaPrice) & [nerufuyo/neru-scrapper](https://github.com/nerufuyo/neru-scrapper) — 东南亚电商抓价参考
- [PPsteven/manmanbuy_js_crack](https://github.com/PPsteven/manmanbuy_js_crack) — 历史价非官方接口限制原理参考（已停更）

### 平台规则、消费攻略与官方文档
- 什么值得买价保与防坑实测：[`a3m0k7rk`](https://post.smzdm.com/p/a3m0k7rk/)、[`anv3erg2`](https://post.smzdm.com/p/anv3erg2/)、[`awwo8rgm`](https://post.smzdm.com/p/awwo8rgm/)、[`ae6q80nz`](https://post.smzdm.com/p/ae6q80nz/)、[`az8q9v35`](https://post.smzdm.com/talk/p/az8q9v35/)
- 社区讨论与消费决策：[V2EX 水军识别](https://www.v2ex.com/t/1084813)、[少数派《从现在起，成为网购高手》](https://sspai.com/post/92952)
- 马来西亚电商与集运：[RinggitWiser Shopee](https://ringgitwiser.com/vouchers/shopee/)、[RinggitWiser Lazada](https://ringgitwiser.com/vouchers/lazada/)、[Reddit r/malaysia 讨论](https://www.reddit.com/r/malaysia/comments/1j1m8vz/new_shopee_vouchers_overhaul_it_got_worse/)、[LazMall 防骗讨论](https://www.reddit.com/r/malaysia/comments/1hcdgv8/scammer_with_lazmall_status/)、[Lowyat Forum](https://forum.lowyat.net/topic/5395575/+0&)、[省钱志中马集运指南](https://shengqianzhi.com/taobao-pinduoduo-shipping-malaysia/)、[Wise 淘宝寄马来西亚说明](https://wise.com/zh-cn/blog/taobao-shipping-malaysia)、[BuyMall 计费参考](https://www.buymall.com.my/cn/site/helpcenter/ship-fee.html)
- Apple 官方支持与手册：[Apple Creator Studio 总览](https://www.apple.com/apple-creator-studio/)、[支持文档 125029](https://support.apple.com/125029)、[学生订阅 126312](https://support.apple.com/126312)
- Blender 官方手册与发行说明：[用户手册](https://docs.blender.org/manual/en/latest/)、[Python API](https://docs.blender.org/api/current/index.html)、[5.3 发行说明](https://www.blender.org/download/releases/5-3/)

---

## 免责声明（Disclaimer）

1. **信息仅供参考**：本仓库所有技能文件均整理自公开文档、开源项目与社区经验，仅用于 AI 辅助检索、结构化比价与创作工作流参考，不构成消费承诺、法律意见、税务申报依据、情感决策担保或任何官方立场。
2. **规则与费率时效性**：电商平台优惠机制、价保条款、返现政策、跨境运费、清关规则及税率（如马来西亚 10% LVG 税等）随时可能调整；仓库中标注的税费与运费信息**截至 2026-11，使用前需复核**官方或承运商最新页面。
3. **只读优先与人工确认**：严禁在未经用户明确确认的情况下通过自动化工具代为下单、付款、领券、修改账户信息、提交消耗付费积分的生成任务或发送对外消息；切勿违反平台条款进行多账号套利或高频恶意爬取。
4. **隐私与合规**：本仓库在发布前已清除个人身份、学校、地址及私人聊天信息；使用第三方平台或服务时请遵守当地法律法规与对应平台用户协议。
