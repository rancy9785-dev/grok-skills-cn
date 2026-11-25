---
name: apple-creator-studio-guide
description: >-
  用户问 Apple 创作坊（Apple Creator Studio）任一 App 怎么用（Final Cut Pro、Logic
  Pro、Pixelmator
  Pro、Motion、Compressor、MainStage、Keynote、Pages、Numbers、无边记），问剪辑、调色、修图、配乐、做演示文稿的工作流，问订阅价格，或要远程或用脚本操控这些
  App 时使用。
---
# Apple 创作坊使用指南（精简版）

## 先核实，再回答
- 价格、版本、AI 功能变化很快。回答前打开官方页面确认，并附上链接：
  - 总览和 FAQ：https://www.apple.com/apple-creator-studio/ ；中国大陆：https://www.apple.com.cn/apple-creator-studio/
  - 包含的 App、版本和系统要求：https://support.apple.com/125029
  - 学生订阅：https://support.apple.com/126312
  - 各 App 手册：`https://support.apple.com/zh-cn/guide/<final-cut-pro|final-cut-pro-ipad|logicpro|logicpro-ipad|pixelmator-pro|pixelmator-pro-ipad|motion|compressor|mainstage|keynote|pages|numbers|freeform>/welcome/<mac|ipados>`
- 已知事实（2026-11 核实）：
  - 包含 FCP、Logic、Pixelmator Pro（Mac 和 iPad）；Motion、Compressor、MainStage（仅 Mac）；Keynote、Pages、Numbers、无边记的高级内容和 AI 功能。
  - 价格：马来西亚 RM29.90/月、RM299/年，学生 RM9.90/月、RM99/年；中国大陆 RMB38/月、RMB380/年，学生 RMB18/月、RMB180/年；美国 $12.99/月、$129/年，学生 $2.99/月、$29.99/年。
  - 新用户免费 1 个月，买新 Mac 或 iPad 免费 3 个月。家人共享最多 6 人（学生订阅不能共享）。
  - 退订后 FCP、Logic、Pixelmator 的工程要重新订阅才能打开。
- 很多 AI 功能只支持**美式英语**，并要求 macOS / iPadOS 27，例如 FCP 的转录搜索和视觉搜索、Logic 和 iWork 的 AI 助理。回答时要说明这一点。
- 订阅跟着订阅时的 App Store 地区账户走，换区后会提示重新订阅（社区经验）。

## 回答方式
- 用中文，先给步骤，再给快捷键，最后列 2–3 个推荐视频（标题、链接、时长）。社区经验要单独标注，没核实的写“未核实”。
- 用 yt-dlp 读 YouTube 字幕：`yt-dlp --skip-download --write-auto-subs --sub-langs en-orig --sub-format vtt -o "%(id)s.%(ext)s" <URL>`。连续请求会被限流（429），每次间隔 20–30 秒。

## 各 App 核心要点
- **Final Cut Pro**
  - 结构：资源库 > 事件 > 项目。用磁性时间线：主要故事情节加连接片段。
  - 快捷键：A 选择、B 刀片、Cmd+B 在播放头处切开、I/O 设入出点、E 追加、Q 连接、J/K/L 播放控制、Cmd+R 变速、Cmd+7 示波器、Cmd+Shift+V 粘贴属性、Cmd+E 导出。
  - Log 素材调色：在信息 > 通用里设 Camera LUT（如 S-Log3）→ 先调曝光和白平衡 → 用色轮和颜色遮罩保护肤色 → 用调整片段批量套用。
  - AI 功能：节拍检测（卡点）、转录 / 视觉搜索（仅英语）、iPad 蒙太奇生成器、MotionVFX 素材、送到 Pixelmator 编辑。
- **Logic Pro**
  - 轨道分音频轨和软件乐器 / MIDI 轨。快捷键：R 录音、C 循环、Q 量化、Y/I/X/E/B 打开各面板、Cmd+T 切开。
  - 先检查 Smart Tempo 设置。
  - AI 和实用功能：Session Players、Chord ID、Stem Splitter（含鼓分离）、Mastering Assistant、统一 Browser 自然语言搜索。
- **Pixelmator Pro**
  - 调色顺序：白平衡 → 明度 → HSL / 选择性颜色 → 风格，每步都可以先点 ML 自动。
  - 快捷键：Cmd+J 复制图层、Cmd+D 取消选区（最常见的坑）、[ ] 调画笔大小、按住 Option 点添加蒙版得到黑色蒙版。
  - AI 功能：Generate Fill、超分辨率、去背景、Warp 变形和样机、模板。
- **Motion**
  - 为 FCP 做标题、转场、效果模板。
  - 核心：关键帧、行为（Overshoot / Drift In / Spin）、发布参数、拖放区、Magnetic Mask。
  - 帧率要和 FCP 时间线一致。
- **Compressor**
  - 结构：批处理 > 作业 > 预置 + 位置。在 FCP 的共享里添加 Compressor 预置作为目的位置。
  - 支持监视文件夹和 Droplet。
  - 发平台用 H.264 或 HEVC；FCP 和 Compressor 必须同为创作坊版或同为买断版。
- **MainStage**
  - 结构：Concert > Set > Patch。三种模式：Layout（硬件映射）、Edit、Perform。
  - 先映射 Panic 和 Patch 切换键。用 Cmd+F 找音色。
- **Keynote**
  - 神奇移动：Cmd+D 复制幻灯片后改动物件，转场选神奇移动。
  - AI 功能（测试版）：大纲生成幻灯片、生成演讲者备注、整理版面、生成图片、内容中心。
  - PPTX 会丢失效果，最终版用 PDF。
- **Pages**：分文字处理和页面布局两种模式。用段落样式和字符样式统一更新排版。
- **Numbers**：一张工作表可以放多个表格。公式以 = 开头，合计放页脚行。订阅后有 Magic Fill。
- **无边记**：白板、连接线、场景、拷贝和粘贴样式。适合做分镜和情绪板。

## 自动化 / 远程操控
- 先确认实际 App 名称（创作坊版 App 名带 “Creator Studio” 后缀，例如 “Final Cut Pro Creator Studio.app”，已在实机核实）：`ls /Applications | grep -i "creator studio"`，再用 `osascript -e 'id of app "<名>"'` 查 Bundle ID，最后用 `sdef "<App 路径>"` 查看脚本字典。
- 第一次自动化某个 App 时，Mac 会弹出“自动化”授权窗口，需要用户本人点“允许”。界面脚本还需要“辅助功能”权限。先在副本上测试。
- 各 App 能做什么：
  - **Compressor**：官方命令行 `<App>/Contents/MacOS/Compressor -batchname N -jobpath 源文件 -settingpath 预置 -locationpath 输出`，另有 `-help`、`-relabelcolorspace` 等。
  - **Pixelmator Pro**：完整 AppleScript / JXA（open、export … as JPEG、close saving no 等）；29 个快捷指令动作，可用 `shortcuts run` 运行。
  - **Keynote、Pages、Numbers**：完整 AppleScript / JXA；macOS 27 以后支持 MCP（具体连接方式等 Apple 公布文档）；Keynote 有 .keyx（JSON）格式。
  - **Final Cut Pro**：脚本字典只能读取；可以用 `tell app … to open POSIX file "x.fcpxml"` 导入 FCPXML（加 import-options 指定 .fcpbundle 可以避免弹窗）；不能用脚本导出。
  - **Logic Pro、Motion、MainStage、无边记**：基本没有脚本接口（未核实）。可以先生成 MIDI 或模板文件，再用 `open -a` 打开；Logic 有 Scripter（JavaScript MIDI 插件）。
- 涉及订阅、付款、登录 Apple 账户的操作，必须先得到用户明确同意。
