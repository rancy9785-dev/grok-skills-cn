---
name: drone-cinematography
description: 用户问无人机运镜、航拍打杆、智能飞行模式，或要把航拍镜头写进 AI 短片提示词与分镜、在 Blender 里复现无人机运镜时使用。
---
# 无人机电影运镜（机型通用）

调研截至 2026-11-29。优先级：官方法规与 DJI / Blender 手册 > 厂商拍摄说明 > 教程与社区经验（经验项须标明）。不绑定具体机型；某项功能、分辨率、色档是否存在，以当前机型说明书为准。涉及法规或机型规格时，先核对该地官方页面和说明书，不要凭记忆写限高、距离或参数。

写 AI 提示词时配合技能 video-prompt-writing；写短片分镜时配合 ai-short-film-storyboarding；在 Blender 里落镜头时配合 blender-guide。

回答时：先确认在哪飞、要的是实拍打杆、智能模式、AI 提示词还是 Blender 镜头。法规只引用官方并附链接；打杆与流畅设置须标明是手册还是社区经验。不要编造某机型的限速、能否 4K120 或是否有 D-Log M。一次把一种主运镜讲清楚，并给出更稳妥的智能模式替代和主要风险。

## 1. 摇杆约定（Mode 2）

多数地区出厂为美国手 Mode 2。若用户改成 Mode 1，油门与俯仰对调，下表不能直接套用。先确认手型。

| 摇杆 | 轴向 | 画面效果 |
| --- | --- | --- |
| 左杆上下 | 油门 Throttle | 升降 |
| 左杆左右 | 偏航 Yaw | 机头左转 / 右转（镜头左右扫） |
| 右杆上下 | 俯仰 Pitch | 前进 / 后退 |
| 右杆左右 | 横滚 Roll | 左移 / 右移（侧飞） |
| 左侧拨轮（常见布局） | 云台俯仰 | 镜头抬头 / 低头 |

打杆原则（教程与手册共识，非单一官方口令）：

- 缓入缓出，不要把杆一下子推满或突然松回中位。
- 一个镜头先练一种主运动，稳定后再叠加第二轴；不要一上来就四杆齐推。
- Cine 模式松杆后减速更慢，要提前收杆，给刹车留距离。
- 看画面构图，不要只盯飞机；用前景和地平线检查是否抖动、是否歪。

## 2. 核心运镜与打杆

下表默认 Mode 2、云台先对好主体。顺时针 / 逆时针以俯视飞机绕主体的方向为准。

| 运镜 | 英文 | 打杆组合 | 用途与要点 |
| --- | --- | --- | --- |
| 推进 | push-in / dolly in | 右杆向前，速度要匀；可极慢上抬或下压云台微调构图 | 靠近主体、强调细节。主体勿出画。 |
| 拉远 | pull-back / dolly out | 右杆向后 | 交代环境，或从特写过渡到全景。常作揭示。 |
| 上升 / 下降 | crane up / crane down | 左杆上 / 下；云台可略随高度下压或抬头，避免只剩天空或地面 | 展示高度、层次。上升收尾常见于结束镜头。 |
| 侧飞 | lateral / side strafe | 右杆左右平移；镜头可正前方（强调视差）或略偏航跟上主体 | 跟拍行人、车辆；前景经过时视差更明显。 |
| 环绕 | orbit / circle | 俗称「刷锅」：顺时针为左杆向右 + 右杆向左（两杆向内）；逆时针相反（两杆向外）。可加少量俯仰靠近或跟上移动主体 | 主体居中，半径稳定。新手可用兴趣点（POI）或 QuickShots Circle。 |
| 俯冲 | dive | 右杆向前 + 左杆下降，云台随路径略低头；先规划退出高度 | 冲击感强，障碍和限高风险高，留足拉起距离。 |
| 揭示 reveal | reveal | 常见三种：①障碍物后升起或前飞越过遮挡；②先云台低头再边飞边抬头露出地平线；③低机位拉远，主体或景观进入画面 | 开场或反转常用。先藏后露，一次只揭示一件事。 |
| 跟随 | follow / tracking | 手动：俯仰跟上主体速度，用偏航、横滚微调居中；或用 ActiveTrack 类跟随 | 保持距离和高度相对稳定，预判转向，勿贴太近。 |
| 甩尾 / 鱼钩 | hook / yaw reveal | 甩尾：沿路径飞过主体后平稳偏航，把主体纳入画面。鱼钩：先远离再弧线拐回，路径如钩 | 适合过弯、过桥、从街巷带出人物。偏航要收得住，避免甩出地平线。 |
| 螺旋上升 | helix / spiral ascent | 环绕打杆同时缓推油门；云台可略低头看主体 | 建筑、雕塑、孤树。上空和四周都要留空。对应 QuickShots Helix。 |
| Dronie | dronie | 右杆向后 + 左杆上升，云台逐渐下压，主体保持在画面中下部 | 从人物或地标拉出大环境。对应 QuickShots Dronie。 |
| 顶视平移 | nadir / top-down truck | 云台垂直向下（约 -90°），只用俯仰或横滚平移 | 图案、队列、道路几何。注意对地视觉与限高。 |
| 低空掠过 | low-altitude skim | 保持低高度匀速前飞，云台平视或微俯，让地面纹理从画框下滑过 | 草地、水面、公路。障碍感知不是保险，目视前方。 |
| 穿越（含 FPV） | fly-through / FPV through | 云台航拍机：低速对准空隙直线穿过，避障开启，随时可停。穿越机 / 特技模式是另一套（手动不自稳，通常无云台），只借其「快速穿缝」的画面语言，不在此展开特技打杆 | 法律和安全风险高，禁飞区、人群、窄缝不要硬飞。 |

组合运镜（社区经验）：最多同时叠两到三个运动（例如后拉 + 上升 + 云台微俯 = Dronie）。先单独练熟每一轴。

社区常见练习顺序：悬停与地平线、云台慢速俯仰 → 单轴前飞 / 后拉 / 升降 / 侧飞 → 先用 POI 再手打环绕 → Dronie、揭示、螺旋 → 跟随与甩尾 → 最后才练低空掠过和穿越。每学一种，先在空旷处用 Cine 模式走几条完整的「起幅—运动—收幅」。

## 3. 速度与流畅

- **Cine 模式**：多家 DJI 说明书的表述一致：以 Normal 为基础、限制飞行速度，使拍摄更稳。电影运镜优先用 Cine，不要用 Sport（Sport 往往更灵敏，且不少机型会关闭障碍感知，刹车距离明显变长）。
- **EXP（指数曲线）**：改变摇杆行程与指令的关系。把中位附近调得更钝，小幅修构图时不容易过冲，满杆仍可达到该模式的速度上限。不是越钝越好：过钝会导致修正滞后、跟不上风和移动主体。具体可调项因机型而异，常见还有最大角速度、偏航平滑、刹车手感。
- **云台速度与平滑**：慢速摇移、推进、Dronie 宜把云台俯仰速度和平滑调低；跟拍快主体时可略提高。云台骤停会让本来平滑的航迹看起来「顿」一下，要和飞机加减速一起收。
- **习惯**：开始和结束都留 1–2 秒几乎静止的画面，方便剪辑。顶风时不要为了「看起来慢」把杆量收到失去抗风能力。

上述数值因机型而异，不要套用某篇教程里的绝对数字当官方标准。先在空旷处试飞一条镜头，再微调。

## 4. 智能飞行模式

名称和子项因机型、App 版本而异；启用前读屏幕安全提示，并在空旷、GNSS 良好、光线合适处使用。说明书普遍提醒：主体被长时间遮挡、与背景颜色接近、在空中、移动过快、过暗或过亮、靠近建筑或卫星信号弱时不要用。误动机杆或按暂停，飞行器通常会退出并悬停。还须遵守当地隐私规定。

| 模式 | 做什么 | 注意 |
| --- | --- | --- |
| MasterShots（大师镜头） | 框选主体后，按距离自动飞一组经典航拍镜头并生成短片，结束后常返回起点 | 路径相对固定，要很大净空；不适合快速移动的主体（官方注意项）。 |
| QuickShots | 预设短镜头，常见子模式：Dronie、Rocket（垂直上升并常带俯拍）、Circle、Helix、Boomerang（椭圆去回）、Asteroid（后上方拉出并常带全景） | 官方手册要求 Boomerang 周围至少约 30 m 半径、上方约 10 m；Asteroid 后方至少约 40 m、上方约 50 m。以当前说明书为准。 |
| ActiveTrack / 跟随类 | 锁定主体并保持距离、高度跟随；部分机型有环绕、平行、可手画路径等 | 预留转向空间；人、车突然转向或钻入遮挡时准备接管。 |
| Spotlight / FocusTrack 等 | 云台（有的含变焦）锁定主体，飞机仍由飞手手动走位 | 适合「自己设计航迹、但主体始终在框里」的跟拍与环绕，比全自动跟随更可控。名称因机型而异。 |
| 兴趣点 POI | 绕选定点或主体做圆周 | 环绕的稳妥替代，仍要看障碍。 |
| Waypoints（航点） | 按预设 GPS 航点飞行，可重复同一条路径；有的可让机头一直朝向兴趣点 | 适合延时、固定场次、多次takes。先低速空载走一遍。 |
| Hyperlapse（延时） | 常见 Free、Circle、Course Lock、航点等 | 电池、存储和光照变化要预留；先确认当地是否允许在该空域长时间盘旋。 |

## 5. 拍摄设置（概念，不绑机型）

- **色彩**：近年不少 DJI 机型提供 10-bit D-Log M（或同级 Log）和 HLG。D-Log M 是给后期调色的低反差宽动态曲线，直出偏灰，需调色；10-bit 有利于天空等渐变少出现色带。若只做直出、不调色，用普通 / HLG 更省事。是否支持以说明书为准。
- **180° 快门**：电影惯例是快门开角约 180°，即快门时间约等于 1/(2×帧率)。DJI 官方滤镜说明举例：24 fps、180° 时曝光约为 1/48 秒；实务上 24 fps 常用 1/50，25 fps 用 1/50，30 fps 用 1/60，60 fps 用 1/120。快门过快，运动会显得发脆、像快进；过慢则拖影过重。
- **ND 镜**：晴天要压住快门、又想保持低 ISO，需要 ND。DJI 官方把 ND 比作镜头「墨镜」，并建议用原厂镜，以免破坏云台重心。ND 数字是进光量的分数（ND8 为 1/8，约 3 档；ND16 为 1/16，约 4 档）。按现场光线选，不要背固定「某档万能」。
- **曝光**：能手动就手动：锁定快门与 ISO，避免飞行中自动曝光忽亮忽暗。ISO 尽量低。光圈不可调的机型，主要靠 ND 和 ISO 搭配快门。
- **分辨率与帧率**：叙事成片常用 4K 24/25/30。需要慢动作再拍高帧率（如 4K 60，或机型支持的 100/120），再在时间线上降速；最高帧率和是否同时支持 Log / HDR，因机型而异。
- **其他**：白平衡锁定，避免左右场景色温乱跳；存储卡速度要够；Log 素材曝光不要太欠，否则阴影脏。

## 6. 构图与叙事

- **开场 / 建立镜头**：先让观众知道在哪。常用高机位拉远、升起越过前景、或慢环绕带出环境和主体关系。
- **揭示**：开头 2–3 秒或情节转折处很有效：先遮挡或先看地面，再露出人物、建筑或风景。一次只揭示一个信息。
- **发展**：跟随、侧飞、推进用来跟动作；环绕、顶视用来展示关系和图案。
- **收尾**：拉远、升起、螺旋离开，或环绕后停在一个稳定构图上。结束时尽量收住，不要在最快处硬切。
- **构图**：前景（枝叶、门洞、栏杆）能增加深度和揭示；地平线放平；主体不要长期贴边或正中死角，按叙事需要用三分或引导线。
- **一条镜头一种主运镜**：和短片分镜习惯一致。为切而切、或一条里又推又绕又甩，观众看不清重点。

## 7. 转到 AI 视频提示词与分镜

一条提示词只写一种主运镜，写清起点、方向、停在什么画面。英文模型（Veo 等）把镜头写在最前；可灵可用中文运镜词，仍建议补上明确方向；Seedance 用连续整数秒时间轴。完整提示词公式见 video-prompt-writing；分镜表字段见 ai-short-film-storyboarding。

| 运镜 | 提示词可复用的英文短语（按主体改写） | 分镜里常见位置 |
| --- | --- | --- |
| 推进 | aerial drone shot, slow push-in toward [subject], ending in a medium shot | 强调、靠近情绪点 |
| 拉远 | aerial drone shot, slow pull-back from [subject], gradually revealing the surrounding landscape | 建立环境、收尾 |
| 上升 / 下降 | aerial crane-up / crane-down, drone rising vertically above [subject] | 开场建立、收尾离开 |
| 侧飞 | lateral aerial tracking shot, camera strafing left/right, strong foreground parallax | 跟走、跟车 |
| 环绕 | aerial orbit, slow 360-degree orbit around [subject], subject centered | 展示主体与空间关系 |
| 俯冲 | aerial dive toward [subject], then pulling up with horizon level | 冲击、转入动作；慎用 |
| 揭示 | reveal shot: drone rises over [foreground obstacle] to reveal [landscape / character]; or gimbal tilts up from the ground to the horizon while moving forward | 钩子、反转 |
| 跟随 | aerial follow shot, tracking [subject] from behind at a constant distance and height | 行进、追逐 |
| 甩尾 / 鱼钩 | hook shot: drone flies past [subject] then yaws smoothly to reveal them; fish-hook path arcing back toward the subject | 过巷、过弯后亮相 |
| 螺旋上升 | aerial spiral ascent / helix around [subject], climbing while orbiting | 地标、高潮前 |
| Dronie | dronie shot: drone flies backward and upward from [subject], gimbal tilting down, subject stays in the lower frame | 人物开场拉出环境 |
| 顶视平移 | top-down aerial, nadir view, camera looking straight down, slow truck over [pattern] | 图案、地理位置 |
| 低空掠过 | low-altitude drone skim just above [terrain / water], forward motion, slight downward tilt | 地表质感、旅行片开场 |
| 穿越 / FPV | FPV-style drone shot flying through [gap / corridor], aggressive forward motion, wide-angle | 极强主观刺激；一条只做穿越 |

写分镜时：

- 「运镜」栏只填一种主运动，并注明大概高度、朝向、是否揭示。
- 开场建立、揭示、收尾优先用航拍；对白近景不必强行上无人机。
- 需要和地面镜头接戏时，写清轴线和左右关系，避免下一镜人物站位反了。
- 图生视频只写运动，不复述画面里已有的外貌和光线，例如：`The camera slowly pulls back and rises as the subject stands still. Foreground leaves slide out of frame.`
- 生成前先征得用户同意（会消耗积分或额度的步骤不要自行提交）。

## 8. 在 Blender 里复现

以官方约束和相机手册为准（当前 latest 手册对应 5.x 时见来源）。不要在未获用户同意时，到用户电脑上打开或渲染 Blender。

**基本搭建**

1. 用贝塞尔或 NURBS 曲线画出航迹（环绕用圆或螺旋；鱼钩用带弧度的曲线；顶视平移用直线或大半径弧）。
2. 相机放在路径起点。需要精确贴合路径时，先把相机的世界位置和旋转归零（`Alt-G`、`Alt-R`），再加约束。快捷添加：先选相机再加选曲线，`Ctrl-P` → Path Constraint。
3. 相机上先加 **Follow Path**（沿曲线走位），再在约束栈下方加 **Track To**（始终朝向目标）。约束从上到下计算，先定位再瞄准。
4. Follow Path：可点 **Animate Path**，让曲线的 Evaluation Time 跟随场景帧；或勾选 **Fixed Position**，给 Offset Factor（0=起点，1=终点）打关键帧，便于单独调速度。需要机头沿切线时再开 Follow Curve，并设好 Forward / Up 轴（两轴不能相同）。
5. Track To：目标为空物体或主体。Blender 相机沿局部 **-Z** 朝前，Track Axis 常用 `-Z`，Up 常用 `Y`。正上方俯拍接近万向节死锁时，改用 Damped Track（手册建议）。
6. 焦距：消费级航拍广角常见约 **24 mm 全画幅等效**（以具体机型规格为准）。在相机 Lens 里设焦距；若要对准真实相机，用 Camera 面板的 Sensor Fit / 传感器尺寸（手册说明可用传感器尺寸匹配实物机身与镜头，默认感知宽度常按 36 mm 全画幅思路理解）。不要用正交相机去模拟普通航拍透视；正交也没有相机运动模糊。
7. 加减速：在 Graph Editor 里把 Offset Factor 或位置关键帧设为 Bezier，手柄做成缓入缓出，避免线性匀速的「机械感」。开始和结束可做一段接近平台的曲线，模拟开录前的悬停。
8. 运动模糊：渲染属性里启用 Motion Blur。手册定义 Shutter 为快门开合时间（以帧为单位），1.0 表示模糊贯穿整帧。180° 快门约为半帧，即 **Shutter ≈ 0.5**。这是由手册定义做的换算，手册正文未直接写「180°」。

| 运镜 | Blender 做法（要点） |
| --- | --- |
| 推进 / 拉远 | 指向主体的直线路径，Track To 主体；Offset Factor 缓入缓出。 |
| 上升 / 下降 | 竖直或略前倾的路径；上升时目标可略低于相机，避免只剩天空。 |
| 侧飞 | 与主体平行的直线；Track To 可弱化或关闭，以保留侧面构图。 |
| 环绕 | 圆形曲线，中心放空物体，相机 Follow Path + Track To 中心。 |
| 揭示 | 路径从遮挡后爬升或前移；可给云台（相机旋转）单独打抬头关键帧，或让 Track To 延迟对准主体。 |
| 跟随 | 主体带动空物体，相机用子级或约束保持相对位移；或把路径绑到主体上。 |
| 甩尾 / 鱼钩 | 鱼钩形曲线；甩尾段以关键帧或约束 Influence 动画来偏航，不要在高速处瞬间转 180°。 |
| 螺旋上升 | 螺旋曲线，或圆路径同时给相机 Z 位置打上升关键帧。 |
| Dronie | 后上斜线路径，Track To 主体（高度上升后自然形成俯角）。 |
| 顶视平移 | 水平路径，相机旋转锁定为垂直向下，通常不用 Track To。 |
| 低空掠过 | 贴地的长直路径，略俯；注意裁剪起始距离（Clip Start）以免近景被裁切。 |
| 穿越 / FPV | 穿过门洞或峡谷的曲线，视野更广（比 24 mm 更广角）、速度曲线更冲；仍做两端减速，除非刻意模拟失控。 |

## 9. 安全与法规

飞行前以落地国现行官方文本为准，下面是查阅当时的摘要，不是许可，也不能替代申请。

### 马来西亚（须核对 CAAM）

来源：CAAM UAS 页面、SI 11/2022、SI 01/2025、CAR 2016 第 140–144 条的官方说明。

- **没有看到官方的 250 g 豁免。** 不要把欧美或中国的 250 g 分类直接套到马来西亚。SI 11/2022 写明：在马来西亚空域飞行的所有 UAS 都需要 CAAM 签发的飞行授权。带摄像头、用于拍摄或采集数据的消费级无人机，通常按 **small unmanned surveillance aircraft（小型无人监视航空器）** 管理。
- **登记 ≠ 飞行授权。** CAAM 页面称：如主管部门要求，燃油除外质量超过 20 kg 的无人航空器须按指定方式登记并喷涂标志。这与是否必须申请 ATF 不是同一件事。
- **未经授权不得**：在 A、B、C 或 G 类空域飞行；在机场交通区（aerodrome traffic zone）内飞行；距地超过 400 英尺（约 122 m）。SI 11/2022 将机场交通区边界说明为距机场参考点 **5 海里（9.26 km）**，并给经验口令：距离机场至少约 10 km。G 类虽非管制区，第 140 条仍要求先获授权。
- **第 142 条**：操控小型无人航空器须能安全飞行，并保持直接、无需辅助的目视接触（VLOS），以避开航空器、人、车、船、建筑物。
- **第 143 条**（小型无人监视航空器，未经授权不得）：飞越或在「指定区域」150 m 以内（指定区域指用于居住、商业、工业或休闲的区域）；飞越超过 1,000 人的露天集会；在船、车、建筑物或人员 50 m 以内（起飞降落时对人的距离为 30 m）。
- **申请 ATF**：低风险、视距内、不喷洒、通常低于 400 ft AGL 的作业，向 `drone.atf@caam.gov.my` 提交（以 CAAM 当时公布的地址为准），**至少提前 14 个工作日**，材料不齐或过晚可能被拒。费用方面，官方页面列出小型无人监视航空器授权申请为 **RM250**（另有按航空器数量、地点等计算方式，以缴费通知为准）。涉及航拍、测绘等，申请清单还常包括土地业主许可、SIRIM、MCMC（频率须在核准范围，常见为 433–435 MHz、2400–2500 MHz、5725–5875 MHz）、以及 JUPEM 等。沙巴、砂拉越还有额外地方审批。许可在缴清费用后才签发。
- **隐私**：官方提醒，拍摄可识别个人可能受 2010 年《个人数据保护法》（Act 709）约束；在私有土地上起飞要获得许可。
- **处罚**：未经授权飞行可能触犯 CAR 2016 第 206(3) 条等（个人最高罚款与监禁额度以法条为准，SI 11/2022 援引个人不超过 RM50,000 或监禁不超过 3 年，或并处），严重危及安全还可能适用 1969 年民用航空法相关条款。

### 中国（简要）

依据《无人驾驶航空器飞行管理暂行条例》（国务院、中央军委令第 761 号，2024-01-01 施行）及民航局 2023-12-31 公告。

- **分类**：微型为空机重量小于 0.25 kg，且真高不超过 50 m、最大平飞不超过 40 km/h 等条件；轻型为空机不超过 4 kg 且最大起飞重量不超过 7 kg 等；再往上是小型、中型、大型。不满足微型全部条件的，不能按微型对待。
- **实名登记**：条例规定所有者应当依法实名登记；民航局公告要求通过民用无人驾驶航空器综合管理平台办理：https://uom.caac.gov.cn 。具体哪些类型必须登记、如何粘贴标志，以平台和现行办法为准。
- **空域**：真高 120 m 以上等范围属管制空域，未经批准不得飞。管制空域以外为微型、轻型、小型的适飞空域；在适飞空域内，这三类从事条例所列活动无需事先向空管提出飞行活动申请（中继飞行、投掷物品、飞越集会人群等情形除外）。微型须保持视距内飞行。
- **执照**：操控微型、轻型一般无需操控员执照，但须熟练操作并了解管理制度；无 / 限制民事行为能力人可飞的类型有限制。

### 通用安全与起飞前

智能模式不能代替目视和预判。不要在人群上空、无许可的夜间、或目视无法判断的窄缝做穿越。不要拍摄敏感设施。

起飞前核对：当地许可与空域 / 禁飞区、天气与风限制、电池与返航高度、指南针与 IMU、障碍感知已开、存储与 ND / 快门已按 180° 设好、起降净空、是否需要观察员。电量和返航设置以飞控提示和说明书为准。

## 10. 常见坑

- 把其他国家的 250 g「免注册 / 免许可」套到马来西亚。
- 用 Sport 拍「电影感」，结果避障关闭、画面发冲。
- 快门随自动曝光被提到 1/1000，运动发脆，却以为是「更清晰」。
- 环绕时只打偏航或只打横滚，半径越飞越大、主体滑出画面。
- 一条提示词或一个镜头里堆多种运镜，AI 或实拍都会乱。
- 在 Blender 里用正交相机加运动模糊（手册：正交相机没有相机运动模糊），或 Track Axis 与 Up 设成同一轴导致约束失效。

## 11. 来源

**法规与官方说明**

- CAAM UAS（公众页，含 CAR 2016 第 140–144 条说明、ATF 邮箱与 14 个工作日）：https://www.caam.gov.my/public/unmanned-aircraft-system-uas/
- CAAM UAS（专业页，分类、400 英尺、费用等）：https://www.caam.gov.my/resources/aviation-professional/unmanned-aircraft-system-uas/
- CAAM SI 11/2022（所有 UAS 须授权、机场 5 海里、指定区域 150 m、隐私与多部门审批）：https://www.caam.gov.my/wp-content/uploads/2022/08/SI-11_2022-Unmanned-Aircraft-System-UAS-Operations-Flown-Without-Approval-From-CAAM.pdf
- CAAM SI 01/2025（ATF 申请、14 个工作日）：https://www.caam.gov.my/wp-content/uploads/2025/02/SI-01_2025-ATF-Application-for-UAS-Operations-Including-Operations-Related-to-Training.pdf
- 《无人驾驶航空器飞行管理暂行条例》（中国政府网）：https://www.gov.cn/zhengce/zhengceku/202306/content_6888800.htm
- 中国民用航空局 2023-12-31 公告（UOM 平台）：https://www.caac.gov.cn/XXGK/XXGK/TZTG/202312/t20231231_222550.html
- UOM 平台：https://uom.caac.gov.cn

**DJI 与拍摄**

- DJI 说明书中的飞行模式、Cine、QuickShots / MasterShots / 智能模式注意项（各机型用户手册，例如发布于 dl.djicdn.com 的英文手册；引用时打开对应机型当前版本）
- DJI 商店：ND 镜原理与 180° 快门：https://store.dji.com/content/drone-nd-filters-work-and-use
- DJI 官方滤镜页对 180° 与 24 fps ≈ 1/48 秒的说明（以具体产品页为准，例如 Flip/Lito 系列 ND 介绍）：https://store.dji.com/product/dji-flip-nd-filter-set-16-256

**Blender 手册（5.x / latest）**

- 相机与焦距、传感器：https://docs.blender.org/manual/en/latest/render/cameras.html
- Follow Path：https://docs.blender.org/manual/en/latest/animation/constraints/relationship/follow_path.html
- Track To：https://docs.blender.org/manual/en/latest/animation/constraints/tracking/track_to.html
- 运动模糊：https://docs.blender.org/manual/en/latest/render/cycles/render_settings/motion_blur.html
- 关键帧：https://docs.blender.org/manual/en/latest/animation/keyframes/introduction.html

**教程与社区（经验，非法规）**

- 《An Introduction To Drone Cinematography》：https://www.youtube.com/watch?v=yRl3cr6kzcw
- 《Top 5 Drone Shots Beginners NEED to Know》：https://www.youtube.com/watch?v=cNSCmZLbEZs
- 《18种必须要懂的航拍运镜》：https://www.bilibili.com/video/BV1Hq4y1W7yT/
- 《新手必备的航拍运镜套路》（Mini 3 Pro 演示，手法可迁移）：https://www.bilibili.com/video/BV1FB4y1R7B8/
- 《大疆无人机，航拍运镜打杆，分解教学》：https://www.bilibili.com/video/BV1Y6eu6iEgD/
- 《运镜教程！4 个万能航拍教程》：https://www.bilibili.com/video/BV1cABXB1E9q/
- 果汁在路上《大师镜头运镜手动打杆》笔记（环绕「向内 / 向外」刷锅等）：https://www.bilibili.com/opus/850482247092928529
- VicVideoPic 电影运镜与增益/平滑讨论（社区建议值，非官方）：https://vicvideopic.com/top-drone-cinematic-moves-for-epic-footage/
