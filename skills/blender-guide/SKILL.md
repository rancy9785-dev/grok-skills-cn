---
name: blender-guide
description: 用户问 Blender 怎么用、建模、材质、灯光、渲染、动画、快捷键、脚本无头渲染，或想用 Blender 做摄影镜头与 AI 短片时使用。
---
# Blender 使用指南

面向 AI 助手的 Blender 问答与工作流参考。以官方手册为准，不编造快捷键、参数或版本特性。本技能中的命令行与 bpy 示例摘自官方文档，**未经实机验证**，引用时需标明来源并提醒以当前版本手册为准。

## 适用场景

在以下情况使用本技能：

- 用户问 Blender 怎么用：界面、导航、快捷键、对象/编辑模式。
- 建模、修改器、材质节点（尤其是 Principled BSDF）、灯光、相机、渲染。
- 关键帧动画、导入导出、视频输出、命令行无头渲染或 bpy 脚本要点。
- 用 Blender 做摄影镜头、实拍合成，或配合 AI 短片（三维相机、通道、Gaussian Splat 等）。

不替代官方手册。涉及具体版本行为、渲染参数、色彩管理或脚本 API 时，先查当前文档再回答。

## 回答前先查官方文档并确认版本

1. 先问清或查看用户的 Blender 大版本（4.x 与 5.x 差异大，5.0 / 5.2 LTS / 5.3 也不同）。未说明时，按最新稳定版手册回答，并写明所依据的版本。
2. 优先打开对应手册，不要凭记忆写冷门快捷键、隐藏参数或「某版本已删除/改名」的结论。
3. 回答时附上官方链接。手册当前 latest 对应 5.3 时，入口为：
   - 用户手册：https://docs.blender.org/manual/en/latest/
   - Python API：https://docs.blender.org/api/current/index.html
   - 命令行参数：https://docs.blender.org/manual/en/latest/advanced/command_line/arguments.html
   - 发行说明：https://www.blender.org/download/releases/
4. 价格、第三方插件、硬件支持与显卡驱动要求变化快，必须以官网或发行说明为准。
5. 需要执行渲染、安装插件、改用户文件或花费机时前，先征得用户同意。本技能只提供说明，不默认在环境里运行 Blender。

## 界面与导航

窗口由多个 Area（区域）组成，每个区域放一个编辑器。一组区域布局构成 Workspace（工作区），标签在顶栏。

默认 **Layout** 通常是：左上 3D Viewport、右上 Outliner、右下 Properties、左下 Timeline。此外还有 Modeling、Sculpting、UV Editing、Texture Paint、Shading、Animation、Rendering、Compositing、Geometry Nodes、Scripting；也可添加 2D Animation、Motion Tracking、Video Editing 等。

- `Ctrl-PageUp` / `Ctrl-PageDown`：上一个 / 下一个工作区。
- 区域角落光标变为十字后，按住 LMB 可拆分、合并或替换区域。
- `Ctrl-Spacebar`：最大化当前区域；`Ctrl-Alt-Spacebar`：Focus Mode（连顶栏和次级面板一起隐藏）。
- 工作区保存在 blend 文件中。打开文件时，**Load UI** 决定是否使用文件自带布局。
- **许多快捷键取决于鼠标所在的编辑器**。例如在 Outliner 里按合并快捷键不会生效，需把光标移到 3D Viewport。

视图导航（默认键位）：

| 操作 | 快捷键 |
| --- | --- |
| 环绕旋转 Orbit | 中键拖动；小键盘 2/4/6/8 |
| 平移 Pan | `Shift-中键` |
| 缩放 Zoom | 滚轮或 `Ctrl-中键`；小键盘 `+` / `-` |
| 框选缩放 | `Shift-B` 后用 LMB 框选 |
| Dolly（缩放碰到兴趣点后再前进） | `Shift-Ctrl-中键` 上下拖 |
| 看到全部 / 对准所选 | `Home` / 小键盘 `.` |
| 飞行或行走导航 | `Shift-`` `（重音符） |
| 导航饼菜单 | `` ` `` |

`Alt-中键` 点击可将该点设为新的环绕中心。在 Camera View 里滚动视口（Roll）只改变画幅显示，**不会**改变相机物体旋转，也不影响渲染。

来源：https://docs.blender.org/manual/en/latest/interface/window_system/workspaces.html 、https://docs.blender.org/manual/en/latest/editors/3dview/navigate/navigation.html

## 快捷键速查（默认键位）

通用：`Ctrl-N` / `Ctrl-O` / `Ctrl-S` 新建、打开、保存；`Ctrl-Z` / `Shift-Ctrl-Z` 撤销、重做；`F3` 菜单搜索；`F2` 重命名；`F9` 调整上一次操作；`F11` / `F12` 显示渲染窗 / 渲染当前帧；`A` 全选，`Alt-A` 或连按 `A` 取消选择；`H` / `Shift-H` / `Alt-H` 隐藏所选、隐藏未选、取消隐藏；`T` / `N` 工具栏 / 侧栏；`X` 删除（有确认），`Delete` 直接删除。

变换：`G` / `R` / `S` 移动、旋转、缩放；拖动时 `Ctrl` 粗吸附，`Shift` 精细调整。`Shift-A` 添加物体。

模式与动画：`Tab` 切换编辑模式；`Ctrl-Tab` 为姿态模式（骨骼）或模式饼菜单；编辑模式下 `1` / `2` / `3` 为点、线、面（`Shift` 可叠加）；`I` 插入关键帧，`Alt-I` 删除当前帧关键帧，`Shift-Alt-I` 清除全部关键帧。

悬停在按钮上按 `Ctrl-C` 可复制对应 Python 操作符。macOS 上多数 `Ctrl` 可用 `Cmd` 代替，但有与系统冲突的例外。完整列表以手册为准：https://docs.blender.org/manual/en/latest/interface/keymap/blender_default.html

## 建模与修改器

**对象模式**移动、旋转、缩放、复制整个物体；**编辑模式**改点、边、面等几何。`Tab` 在支持的物体上切换。对象模式移动会改变物体原点，编辑模式移动顶点不会。若手册里的按钮找不到，先检查当前模式。`Alt-Q` 可在不退出当前模式时切换到另一物体。

修改器是非破坏操作：改变显示和渲染结果，但不直接改可编辑的基础几何。堆栈**自上而下**计算，顺序会显著影响结果（例如先 Mirror 再细分，与反过来不同）。四大类：Edit（多改数据而非几何）、Generate（改变拓扑，如细分、镜像、阵列、布尔）、Deform（只变形不改拓扑）、Simulate（物理/粒子在堆栈中的取数位置）。也可用 Geometry Nodes 自建修改器。

新修改器默认加在堆栈底部（最后执行）。Realtime / Render 分别控制视口与渲染可见性。**Apply** 会把结果写成真实几何并删除该修改器；对堆栈中并非第一个的修改器执行 Apply 时，会**忽略堆栈顺序**，结果可能不符合预期。共享网格数据的物体需先 Single User。

来源：https://docs.blender.org/manual/en/latest/editors/3dview/modes.html 、https://docs.blender.org/manual/en/latest/modeling/modifiers/introduction.html

## 材质（Principled BSDF）

材质可在 Material Properties 或 Shader Editor 中编辑，二者是同一套节点。主力表面着色器是 **Principled BSDF**（基于 OpenPBR Surface），与常见 PBR 流程兼容，贴图可直接接到对应输入。

常用输入：Base Color、Roughness（0 镜面，1 粗糙）、Metallic（0 电介质，1 金属）、IOR（默认 1.5 近似玻璃）、Alpha、Transmission Weight（玻璃/液体）、Subsurface（皮肤、蜡）、Coat（清漆）、Sheen（绒毛/灰尘）、Emission、Thin Wall（纸、树叶、薄玻璃）。5.3 起 Principled 支持色散（Dispersion，Cycles）。

为尽量保持能量守恒，颜色宜在 0–1，用 Mix Shader 混合；颜色超过 1 或滥用 Add Shader 可能让材质在不同光照下表现失控。EEVEE 与 Cycles 共用节点，但效果和限制不同。

来源：https://docs.blender.org/manual/en/latest/render/shader_nodes/shader/principled.html

## 灯光与相机

灯光四种：Point（点光，类似灯泡）、Spot（锥形光束）、Area（面光，阴影较软）、Sun（平行光，位置不影响结果，只看旋转）。开启 Normalize 时，前三者功率单位是辐射瓦特（不是家用灯泡电功率），Sun 是瓦特/平方米。另有 Color、Temperature（开尔文）、Exposure（乘以 2^exposure）。灯尺寸越大，阴影和高光越软。引擎不会像人眼自动适应，通常还要调 Film Exposure。手册有数量级参考（如晴空约 1000 W/m²），不要当成必须照抄的预设。

相机决定画面，渲染中不可见。Perspective 用焦距或视场角；Orthographic 用 Scale；另有全景与 Cycles 自定义相机。Shift 移轴可改消失点而不让水平线倾斜。景深用 Focus Object 或 Focus Distance，F-Stop 越小虚化越强。还可设传感器尺寸（便于匹配实拍）、安全框、背景参考图、三分法/黄金分割等构图线。相机靠近物体同时反向改焦距，可做 Dolly Zoom。

来源：https://docs.blender.org/manual/en/latest/render/lights/light_object.html 、https://docs.blender.org/manual/en/latest/render/cameras.html

## EEVEE 与 Cycles 如何选

| 引擎 | 原理 | 典型用途 |
| --- | --- | --- |
| EEVEE | 实时光栅化，近似光照 | 预览、动画、风格化、交互查看 |
| Cycles | 物理路径追踪 | 写实终渲、准确反射与间接光、VFX |
| Workbench | 简化显示 | 建模、布局、看清几何 |

在 Render Properties 中切换。EEVEE 适合看节奏和材质，但不是路径追踪，准确性不如 Cycles，且有功能限制。部分节点只在特定引擎可用。尽量早定最终引擎，以免中途外观不一致。`F12` 渲当前帧（静帧默认不自动保存）；`Ctrl-F12` 按帧范围渲动画（默认写入 Output 路径）。

来源：https://docs.blender.org/manual/en/latest/render/render_engines.html

## 动画与输出（先序列，后编码）

关键帧是某一帧上某属性的取值；两帧之间由 F 曲线插值。可在 Graph Editor 调曲线，在 Dope Sheet 看时间。当前帧若是活动物体的关键帧，视口左上角名称会变黄。基本流程：在第 1 帧按 `I` 记录变换，跳到目标帧变换后再按 `I`，用空格播放（空格行为可在偏好设置更改）。时间轴录音按钮为 Auto Keyframe。

导入导出：File ‣ Import / Export。常见格式包括 Alembic、USD、OBJ、PLY、STL、FBX、BVH、SVG / 蜡笔相关格式；glTF 2.0 以插件提供，适合网格、PBR、相机、灯光与关键帧。5.0 起 FBX 默认使用更快的 C++ 导入器。5.3 起还可导入 3D Gaussian Splat（PLY、SPZ、glTF）。

输出路径中 `//` 表示相对当前 blend 文件目录；`#` 的个数决定帧号补零。媒体类型可选单帧图像、多层 OpenEXR、或直接编码视频。

**官方明确建议不要一开始就直接渲成视频文件。** 中途出错可能导致整段无法播放。应先渲 PNG，或可保留 HDR 的 OpenEXR 序列，再在 Video Sequencer 里做成 Image Strip、加音频与剪辑，最后再编码。这样可从中断帧恢复（关闭 Overwrite）、快速试编码，并做合成。有损压缩只适合最终交付。Video Sequencer 不支持多层 EXR，需改用合成器的图像输入。总渲染时间较长时，更应走帧序列流程。

来源：https://docs.blender.org/manual/en/latest/animation/keyframes/introduction.html 、https://docs.blender.org/manual/en/latest/render/output/animation.html 、https://docs.blender.org/manual/en/latest/files/import_export/index.html

## 命令行无头渲染与 bpy 要点（未实测）

以下摘自官方文档，**本技能未经实机验证**。引用时请附手册链接，并提醒参数按给定顺序执行。

常用参数：`-b` / `--background` 无界面运行；`-a` 渲染起止帧；`-f <帧>` 渲染指定帧（可用相对帧、逗号列表、`..` 范围）；`-s` / `-e` / `-j` 起始、结束、步进；`-o` 输出路径；`-E` 引擎（`-E help` 可列出）；`-t` 线程数（0 为系统处理器数）；`-F` 格式（与 `-f` 大小写不同）；`-x` 是否加扩展名；`-S` 指定场景。

`-f` 或 `-a` 必须放在设置输出路径、格式、起止帧的参数之后。应先加载 blend 再设输出，否则文件里的输出设置会覆盖命令行里提前写的路径。

Cycles 设备选项写在 `--` 之后，例如官方形态：`blender -b file.blend -f 20 -- --cycles-device OPTIX`。可选 `CPU`、`CUDA`、`OPTIX`、`HIP`、`ONEAPI`、`METAL`；GPU 后加 `+CPU` 表示一起渲染。

脚本相关：`-P` / `--python <脚本>`；`--python-expr`；`--python-console`；`-y` / `-Y` 允许或禁止自动执行脚本（默认禁止）；`--python-exit-code`；`--addons`。无界面跑脚本的官方写法：`blender --background --python myscript.py` 或先打开 blend 再跑脚本。

bpy 要点：先在偏好设置打开 Developer Extras 与 Python Tooltips。`bpy.data` 访问数据块，`bpy.context` 是当前上下文，`bpy.ops` 对应界面操作符。插入关键帧可用 `obj.keyframe_insert(...)`。5.x 底层动画数据使用 Action Slot，不要照搬更旧的 F-Curve 写法。5.2 起 Geometry Nodes 修改器输入输出改为 RNA 属性，不再用旧的 `modifier["..."]` 键，旧脚本需要改写。5.2 起后台模式可用 `gpu.init()` 使用 GPU。

来源：https://docs.blender.org/manual/en/latest/advanced/command_line/render.html 、https://docs.blender.org/api/current/info_quickstart.html

## 摄影、视频与 AI 短片用法

把 Blender 相机当虚拟摄影机：焦距与视场、传感器、移轴、景深、安全框和构图线都可精确设定。用空物体或相机的位置/旋转打关键帧，在 Graph Editor 调曲线，可做推拉摇移与 Dolly Zoom。需要后期再调焦时，可渲 Z 通道，在合成器里用 Defocus 等节点处理。

Motion Tracking 工作区可对实拍做二维跟踪、相机/物体解算、平面跟踪和稳定，再把三维元素合成进底片。适合「先实拍或先用 AI 出底片，再补模型、灯光、字幕」。

成片建议：EEVEE 看节奏，Cycles 出写实帧；先出图像序列，再进序列编辑器或合成器统一调色。5.0 之后的 AgX / ACES / HDR 工作空间更接近影视调色，不要沿用 4.x 的色彩管理记忆。

与 AI 视频的配合（概念层）：在 Blender 里锁定场景比例和相机运动，渲染关键帧或深度/法线/Cryptomatte 等通道，作为图生视频、首尾帧或运动引导，减少纯 AI 视频里的透视漂移。5.3 起可导入 **3D Gaussian Splat**（从照片或视频重建的场景），在 EEVEE / Cycles / Workbench 中渲染并调度镜头；官方提醒多数 Splat 工具使用 sRGB，与 Blender 线性空间之间可能有偏差。合成时以三维相机或实拍跟踪为准，不要把 AI 生成结果当成几何真相。蜡笔可用于二维或三空间手绘元素混排。

来源：https://docs.blender.org/manual/en/latest/render/cameras.html 、https://docs.blender.org/manual/en/latest/movie_clip/tracking/introduction.html 、https://www.blender.org/download/releases/5-3/

## 5.x 相对 4.x 的重要变化

只记对学习和制作影响大的条目，细节以各版官方说明为准。

- **5.0**（2025-11-18）：色彩管理重做，原生宽色域与 HDR，工作空间支持 Linear Rec.2020 / ACEScg，ACES 1.3/2.0 视图，AgX HDR。Adaptive Subdivision 转正。Cycles 默认无偏体积渲染，金属支持薄膜虹彩。Sequencer 可跨场景。FBX 默认 C++ 导入器。取消 Intel Mac 支持，提高最低 GPU 要求，保存默认压缩，主题 API 重写（旧主题不自动迁移）。
- **5.1**（2026-03-17）：着色器 Raycast 节点；蜡笔填充工作流重做（文件会转换，部分程序化设置可能需手工调整）；依赖升级到 VFX Platform 2026，含 Python 3.13。
- **5.2 LTS**（2026-07-14，支持至 2028-07）：节点化布料/毛发动力学、音频驱动几何节点、远程资产库、Cycles 纹理缓存、Principled Thin Wall 等。需要两年修复支持时优先考虑 LTS。
- **5.3**（2026-11-10）：原生 Gaussian Splat；Principled 色散；DLSS 4.5 视口/渲染降噪（需较新的 NVIDIA 驱动）；EEVEE 材质光照节点与全景相机；序列编辑器 ripple 剪辑等。

## 常见坑

- 快捷键不生效：先看鼠标在哪个编辑器、当前是什么模式。
- 修改器 Apply 顺序：对非栈顶第一个修改器应用，会忽略堆栈顺序。
- 直接渲成视频：不推荐；先序列后编码。
- 命令行参数顺序错误，或先设 `-o` 再打开 blend，导致输出路径被文件设置覆盖。`-F` 与 `-f` 搞混。
- 灯光功率按家用灯泡瓦数去套，或忘记 Film Exposure，画面会过亮或过暗。
- 4.x 的 Filmic / 色彩管理习惯直接拿到 5.x，结果对不上。
- 在 Camera View 里滚动画幅，误以为已经改变了渲染相机角度。
- 旧 bpy 脚本按 4.x 写 Action / Geometry Nodes 修改器属性，在 5.x 报错。
- 把未针对 5.x 录制的教程里的按钮位置当成当前界面（概念可用，路径要以手册为准）。

## 推荐教程

1. Blender Guru《甜甜圈》5.0 / 2026 完整版（英文）：https://www.youtube.com/watch?v=z-Xl9tGqH14 ；资源页：https://www.blenderguru.com/posts/blender-donut-v5-tutorial ；分集第 1 集：https://www.youtube.com/watch?v=-tbSCMbJA6o
2. KurTips《Blender 零基础入门教程》（中文，36 集）：https://www.bilibili.com/video/BV14u41147YH/ ；官网：https://kurtwei.com/blender-beginner-tutorial-free-course/ 。课程主体较早，并有 4.x 补丁，概念可用，5.x 特性以手册为准。
3. CGinst《Blender 5.0 零基础入门教程》（中文，5.x 全流程案例）：https://www.bilibili.com/video/BV1d5osBuE2J/

补充：官方 Blender Fundamentals 4.5 LTS（版本略旧于 5.x）：https://studio.blender.org/training/blender-fundamentals-45-lts/  
不要把来源混杂的「数百集全集」当作系统教程。

## 官方来源

- 手册首页：https://docs.blender.org/manual/en/latest/
- 工作区：https://docs.blender.org/manual/en/latest/interface/window_system/workspaces.html
- 默认快捷键：https://docs.blender.org/manual/en/latest/interface/keymap/blender_default.html
- 视图导航：https://docs.blender.org/manual/en/latest/editors/3dview/navigate/navigation.html
- 物体模式：https://docs.blender.org/manual/en/latest/editors/3dview/modes.html
- 修改器：https://docs.blender.org/manual/en/latest/modeling/modifiers/introduction.html
- Principled BSDF：https://docs.blender.org/manual/en/latest/render/shader_nodes/shader/principled.html
- 灯光：https://docs.blender.org/manual/en/latest/render/lights/light_object.html
- 相机：https://docs.blender.org/manual/en/latest/render/cameras.html
- 渲染引擎：https://docs.blender.org/manual/en/latest/render/render_engines.html
- 关键帧：https://docs.blender.org/manual/en/latest/animation/keyframes/introduction.html
- 导入导出：https://docs.blender.org/manual/en/latest/files/import_export/index.html
- 输出与动画渲染：https://docs.blender.org/manual/en/latest/render/output/properties/output.html 、https://docs.blender.org/manual/en/latest/render/output/animation.html
- 命令行：https://docs.blender.org/manual/en/latest/advanced/command_line/arguments.html 、https://docs.blender.org/manual/en/latest/advanced/command_line/render.html
- Python API：https://docs.blender.org/api/current/info_quickstart.html
- 运动跟踪：https://docs.blender.org/manual/en/latest/movie_clip/tracking/introduction.html
- 5.0 / 5.1 / 5.2 / 5.3 发行说明：https://www.blender.org/download/releases/5-0/ 、https://www.blender.org/download/releases/5-1/ 、https://www.blender.org/download/releases/5-2/ 、https://www.blender.org/download/releases/5-3/
