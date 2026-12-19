# Character Sheet & Personality｜四宫格人物资产与性格底色

> 本文件回答两个问题：**四宫格到底怎么出、哪一格无脸、无脸格能干什么**；以及**角色的性格底色如何变成可见的体形、姿态、服装、配饰和常态神态**，而不是写成“悲伤/霸气”这类无法执行的词。
>
> 四宫格是人物资产的**多视角目录和身体编辑接口**，不是唯一身份源。身份锚仍以干净正面选角照/身份图为准。

## 1. 什么时候用四宫格

适用：

- 角色会重复出现，必须锁定同一张脸、同一体型、同一套服装结构；
- 需要正面、侧面、背面和全身比例，单张正面图不够；
- 有“脸参考 + 无头服装参考”两个来源，需要部件分供、防止串脸；
- 动物、异兽、生物角色需要毛色/花纹/体型/尾部结构的多视角锚定。

不适用或不能替代：

- 不能替代镜头关键帧：四宫格不负责某镜头的构图、动作瞬间和起止状态；
- 不能替代服装状态图：战损、雨夜、血迹、换装必须另建状态版本；
- 不能替代表演参考：四宫格是中性身份/比例资产，不是情绪戏截图；
- 不能把四宫格 P3 的无脸格当成“角色没有脸”或“身份已经确认”。

## 2. 四格布局与各自职责

标准为 2×2、四等分、细缝隔、角上小标签。四格必须是同一角色、同一套服装、同一曝光、同一站距。

| 格位 | 标签 | 内容 | 负责什么 | 明确禁止 |
|---|---|---|---|---|
| 左上 | `FACE FRONT` | 头肩近景，正对镜头，双眼看向镜头 | 正面脸型、五官比例、发型/头饰、常态神态 | 戏剧化表情、看画外、滤镜美颜、换脸 |
| 右上 | `FACE SIDE` | 同头肩比例，严格 90° 侧脸或轻微四分之三侧（二选一写死） | 侧面轮廓、鼻梁/下颌、发型侧面、头饰侧向结构 | 与左上面部结构不一致、侧面换人 |
| 左下 | `BODY FRONT (NO FACE)` | 正面全身，**顶边切在下巴下方、头出画** | 身体比例、服装正面结构、鞋袜、身体编辑接口 | 画出眼睛/鼻子/嘴、戴眼镜等面部配饰、拿它反推脸 |
| 右下 | `BACK` | 同一站位的背面全身 | 背面发型、头饰、服装背缝、背部可见的标志装备 | 换站位、换装、背面身份与正面不符 |

**下排全身纪律（硬项）：** P3、P4 必须从头到鞋完整入画，脚底留出少量边距；半身、裁脚、裁鞋均判失败，不进入资产验收。上排是头肩近景，下排是完整全身，不能四格都做成半身。

**标签与框：** 用细缝隔和角上小标签；禁止粗边框、嵌套框、标题横幅、大段说明文字。框越重，模型越容易生成“框套框”的病灶。

## 3. 无脸格（P3）的三种做法与边界

### 3.1 切边无脸（生产首选，最稳）

P3 的画面顶边水平切在下巴下方，头部完全出画：

- 画面内只有颈、肩、躯干、腿和鞋，一直到地面；
- 不出现眼睛、鼻子、嘴，也不出现眼镜、口罩、面纱等面部配饰；
- 服装正面结构、腰线、裙长、裤型、鞋型必须完整可读；
- 这一格用来量身体比例、看服装结构、做后期换脸/换表情/接戏的编辑接口。

这是默认做法。它比“画一张空白脸”更稳定，因为模型不会在无脸区自行补五官。

### 3.2 低细节无脸（转绘/后期编辑可选）

保留头部位置和轮廓，但五官刻意不刻画，明确写“face intentionally featureless and low-detail, reserved for later editing”。

- 只适用于明确要后期重绘/换脸/贴图的流程；
- 这一格**不能用于身份验收**，也不能用来判断角色长相；
- 必须同时保留 P1/P2 的清晰脸，否则整张四宫格没有身份锚；
- 不要把它写成“无脸角色”，避免模型把 P1/P2 也做成无脸。

### 3.3 遮挡无脸（剧情限定）

口罩、面具、头盔、头发遮脸等，只在角色设定本身如此时使用；它是剧情造型，不是通用生产模板。使用时必须另建“遮挡状态”版本，并说明遮挡物是否可脱。

### 3.4 无脸格禁止事项

- 不得把 P3 当作唯一身份源，不得从 P3 推断或生成脸；
- 不得在 P3 添加眼镜、口罩、耳饰等会暗示面部结构的配饰；
- 不得让 P3/P4 出现脸，也不得让 P1/P2 变成无脸；
- 不得用 P3 的空白脸替代 P1/P2 的身份检查；
- 不得因为 P3 无脸就裁掉脚、裁掉鞋或只做半身。

### 3.5 身份锚的正确来源

优先级：**干净正面选角照/已批准身份图 > 四宫格 P1/P2 > 其他多视角图**。四宫格负责“多角度看同一人”，不负责“宣布这个人是谁”。若 P1/P2 的脸过小、被遮挡、四格之间不一致，必须补干净身份图，不能靠 P3 无脸格凑数。

## 4. 双参考分供（防串脸）

有部件参考时，必须把两个来源的职责写死：

- **参考图 1（脸/头）**：唯一的面部、头部、发型、头饰来源；四格中所有面部细节只跟它；
- **参考图 2（无头服装图）**：唯一的服装、鞋袜、包和身体比例来源；它本身没有脸，明确写“never take or invent a face from it”，禁止从服装图取脸或造脸。

单参考时也要写清楚：“identity, face and hair come only from this image”。参考冲突时以已批准身份图为准，并记录冲突项，不靠负面词硬压。

## 5. 棚拍、格式与资产美学边界

中性资产图的常见生产条件：

- 无缝中性灰背景（常用 `#808080`），四格同底同曝光；
- 柔和均匀的正面白光（常用 5000K），低对比，仅脚底自然接触影；
- 无冷暖染色、无方向性强光、无轮廓光、无暗角、无环境道具；
- 四格同一站距、同一服装、同一姿态基准。

这些是**资产识别流程选项**，不是所有项目的成片美学。若项目有明确美术风格，可以替换背景、光质和色温，但必须四格一致、可比较，并记录替换原因。中性资产图只交身份、比例、材质和服装结构；场景色调、光比、颗粒和氛围由场景参考图与视觉圣经决定。

## 6. 性格底色：从抽象气质到可见证据

### 6.1 定义

性格底色是角色的**稳定气质、价值取向和行为倾向**，例如怯懦、阴鸷、骄矜、玩世不恭、克制、鲁莽、麻木。它不是当前情绪（愤怒/悲伤/惊恐），也不是剧情状态（受伤/淋雨/哭过）。当前情绪和剧情状态属于镜头关键帧与表演参考，不写进四宫格的身份资产。

### 6.2 承载顺序

性格底色按以下顺序转成可见信息，越靠前越稳定：

1. **体形与体态**：身高比例、肩线、含胸/挺拔、重心前后、站姿松紧；
2. **服装轮廓与材质**：宽松/合身/硬挺/包裹、长短层次、磨损与整洁度；
3. **配饰与 DNA 物件**：一眼认出角色的标志装备、佩戴方式、旧痕；
4. **妆发**：发型秩序、碎发、妆容克制或夸张、头饰结构；
5. **常态神态**：不笑、似笑非笑、半睑、警觉、平静注视等**低强度常态**；
6. **步态与手部习惯**：步幅、重心移动、手插袋、把玩物件、习惯性缩手。

### 6.3 转译表（示例，不是固定配方）

| 性格底色 | 体形/体态 | 服装 | 配饰/装备 | 常态神态 | 表演签名/禁忌 |
|---|---|---|---|---|---|
| 怯懦 | 收肩含胸、重心后坐、步幅小 | 偏大、旧、包裹感强、低饱和 | 抓握随身物、旧包/护身符 | 眼神回避但会快速瞟、嘴唇抿紧 | 习惯性吞咽、缩手；禁昂首叉腰、大开大合 |
| 阴鸷 | 瘦削、静态、肩线平 | 深色硬质、闭合领口、少装饰 | 藏刃、戒指、旧伤遮具 | 半睑、少眨眼、平视 | 慢转头、少手势；禁大笑、亮色软萌配饰 |
| 骄矜 | 挺拔、下巴微抬、重心稳定 | 结构挺括、亮面/金属、合身 | 权杖、家徽、戒指 | 平视或轻微睥睨、目光不闪躲 | 整理袖口/手套；禁含胸、碎步、廉价褶皱 |
| 玩世不恭 | 松垮不对称站姿、单肩低 | 混搭、磨损、随性层次 | 小物件把玩、酒壶/硬币/打火机 | 似笑非笑、眼神游移 | 手插袋、转物；禁军姿、端正对称 |
| 克制 | 紧凑、手位固定、动作少 | 素色、高领/合身、干净 | 表、袖扣、极简装备 | 平静注视、呼吸浅 | 少量精准动作；禁大幅手势、夸张表情 |
| 鲁莽 | 前倾、肩宽、重心靠前 | 耐磨、外露装备、绑带 | 武器外挂、护具磨损 | 瞪视、眉压眼 | 抢先一步、撞开障碍；禁迟疑、过度整理 |

填表时只选与该角色真正相关的 3–5 项，不要把所有维度都写成形容词堆。

### 6.4 一句话气质锚

四宫格标题行先写一句气质锚，例如：

```text
CHARACTER SHEET — [NAME], [AGE], [one-line temperament].
```

正文再写一句职责声明：

```text
[His/Her] [personality] is carried only by body build, clothing, accessories, posture and a low-intensity standby expression — never by a theatrical facial expression.
```

这句话的作用是防止模型把“性格”演成“表情包”，同时保留服装、体态和配饰的表达空间。

### 6.5 “正常表情”不等于“零表情”

P1 应使用角色的**常态神态**，可以直接看向镜头：可以是冷静待机、轻微审视、淡淡的笑意或警觉，但不应是错愕、痛哭、暴怒、惊恐等戏剧瞬间。

- 不要为了防漂移把每个角色都做成同一张冷脸；
- 也不要用夸张表情来“说明性格”；
- 戏剧化瞬间、回头角度、复杂切光、虚化前景属于表演参考或镜头关键帧，不进入四宫格身份锚。

### 6.6 A-pose 与性格姿态的冲突

生产用四宫格通常采用 A-pose、双手自然下垂、无手势，目的是让比例、服装结构和鞋型可测量、可比较。性格底色通过体形、服装、配饰、妆发和常态神态承载，不靠手势。

如果项目确实需要“性格化站姿/表演姿态”，另出一张**表演参考图**，标明它只控制姿态与气质，不覆盖身份 A-pose 图和四宫格。不得把表演姿态图反向当作身份锚。

### 6.7 禁止写法

- 只写“悲伤/愤怒/霸气/阴险/可爱”等情绪或评价词；
- 用夸张面部表情代替性格设计；
- 四格之间表情、体态、服装不一致；
- 把剧情状态（受伤、哭过、淋雨、战损）写成性格底色；
- 为了“有性格”擅自增加未批准的配饰、纹样、武器或暴露度；
- 把性格底色写成台词或剧情任务，侵入编剧与表演岗位的职责。

## 7. 参考图职责分工

| 参考类型 | 负责什么 | 不得自动继承什么 |
|---|---|---|
| 干净身份图/选角照 | 脸、五官、发型、肤色、关键标志 | 戏剧表情、剧情状态、临时姿势 |
| 四宫格多视角图 | 正面/侧面/背面结构、全身比例、服装层次、P3 身体编辑接口 | 唯一面部身份、戏剧表情、镜头构图 |
| 服装/战损状态图 | 指定版本的服装、鞋袜、配饰和损伤 | 另一版本的脸、未发生的损伤 |
| 表情/动作参考图 | 特定表演、动作路径和姿态 | 全片身份锚、其他镜头机位 |
| 镜头关键帧 | 某镜头的构图、调度、动作瞬间和起止状态 | 全片身份、其他镜头机位、后续剧情状态 |

## 8. G1/G2 验收清单

**G1 人物身份：**

- [ ] P1/P2 是同一张脸，脸型、眼、鼻、唇、发型和头饰结构一致；
- [ ] P3/P4 没有脸，P3 顶边切在下巴下方、头出画；
- [ ] 下排两格从头到鞋完整入画，脚底有边距，无裁脚/裁鞋/半身；
- [ ] 四格身高、肩宽、体型比例一致，无换人、换年龄、换物种；
- [ ] 背面发型、头饰和背部标志装备与正面设定一致；
- [ ] 四格同曝光、同背景、同服装，无格间色温跳变；
- [ ] P3 未被当作身份锚，身份结论有 P1/P2 或干净身份图支撑。

**G2 服装/道具：**

- [ ] 服装层次、版型、长度、颜色、材质、纹样、五金和鞋袜在四格一致；
- [ ] P3 的服装正面结构、腰线、裙长/裤型、鞋型完整可读；
- [ ] 标志装备在正面和背面都有可见形态，没有只在正面出现；
- [ ] 没有未批准的配饰、武器、纹样、Logo 或暴露度变化；
- [ ] 服装状态与当前场次版本一致，未把未来战损提前穿在身上。

**性格底色检查：**

- [ ] 能用体形、体态、服装、配饰、妆发或常态神态指出该性格的可见依据；
- [ ] 没有用“悲伤/霸气”等情绪词代替设计；
- [ ] 没有用夸张戏剧表情充当性格；
- [ ] 四格常态神态一致，未被演成四种情绪；
- [ ] 性格设计没有破坏已批准的身份锚点、服装结构或项目美术。

结论只能是 `approved / rework / blocked / not_applicable`，并附实际打开图片后的检查证据。生成成功、文件存在、四宫格数量正确，都不等于通过。

## 9. 最小生产模板（原创骨架，按项目替换）

```text
CHARACTER SHEET — [NAME], [AGE], [one-line temperament]. 2x2 grid, four equal panels, thin gutters, same [person/creature] in every panel. Small corner labels: FACE FRONT / FACE SIDE / BODY FRONT / BACK.

REFERENCE ANCHORS: {{Image 1}} is the ONLY source of face, head and hair: [face structure, eye colour, hair/fringe/headpiece]. {{Image 2}} is a headless garment reference and is the ONLY source of clothing, shoes, stockings and body proportion; it contains no face — never take or invent a face from it.

Panel 1 (top-left) — FACE FRONT: head-and-shoulders, face to camera, eyes into the lens, [low-intensity standby expression], redrawn rather than copied.
Panel 2 (top-right) — FACE SIDE: same head-and-shoulders scale, [strict 90° profile / slight three-quarter], same face, same headpiece.
Panel 3 (bottom-left) — BODY FRONT (NO FACE): full body from head to shoes; the top edge cuts horizontally just below the chin, head out of frame; no eyes, nose, mouth or face; only neck, shoulders, torso, legs and shoes down to the floor; no glasses or face accessories.
Panel 4 (bottom-right) — BACK: full back view from the same standing spot, [hair/headpiece/back-visible signature items] seen from behind.

The [character]: [skin/fur/scale], [eyes/brows], [lips], [hair/headpiece]. Expression: [standby expression, mouth closed]. [Personality] is carried only by body build, clothing, accessories, posture and standby expression, never by a theatrical facial expression.

Wearing: [silhouette + layers + colours + materials + trim + footwear + signature prop], identical in every panel.
Posture: [upright / slightly guarded / grounded], [shoulder line], [weight distribution], A-pose, no gesture.

Studio: seamless mid-grey [#808080], soft even frontal light [5000K], low contrast, natural contact shadow under the feet only, no colour cast, no rim light, no vignette, same exposure in every panel.

AVOID — FACE: no smile/laugh/theatrical emotion, no beauty filter, no face change between panels, no face in Panel 3 or 4. BODY: no pose change, no height change, no clothing redesign, no added props. LIGHT: no colour tint, no strong directional shadow, no rim light. FORMAT: no environment, no second person, no text beyond corner labels, no watermark.

Photoreal, real skin/fur/scale texture, identical identity across all four panels.
```

模板中的 `#808080`、`5000K`、A-pose 都是可替换的流程参数，不是硬性美学标准。生产前先确认项目是否已有自己的棚拍规范。

## 10. 动物/生物角色适配

流程与人物相同，但把差异维度换成：

- **毛色/花纹分布**：左右必须写死，例如“left flank patch, right ear dark tip”，防止镜像错误；
- **体型与比例**：品种锚定 + 具体尺寸词；
- **标志特征**：耳形、瞳色、断尾、项圈、疤、角、尾型；
- **姿态气质**：警觉/慵懒/威慑/畏缩；
- **材质句**：毛皮、鳞片、羽枝的真实响应，不用塑料光泽；
- **P3 无脸**：同样切在下巴/下颌下方，头出画；不要把“动物脸”画进身体格；
- **背面**：尾巴、背斑、背带、鞍具等背面标志必须可见。

## 11. 来源与边界

- 本文件吸收并重写了 KSR 资料中的四宫格布局、P3 无脸、双参考分供、下排全身、中性棚拍、轻框和“性格交给可见层”等方法；未逐字复制其 500 词商业模板。
- KSR 压缩包未发现 LICENSE 或再分发授权；本文件为原创摘要与生产模板，不构成对其规则的版权主张。
- `#808080`、`5000K`、A-pose、无脸格做法属于特定工作流选项，不是所有项目、所有模型的强制标准；替换时必须保持四格一致并记录。
- “性格只靠服装和配饰、脸保持常态”是防止面部漂移的生产启发式，不是表演理论定论；真正表演仍由表演指导和镜头关键帧负责。
- 本文件中的模板未在真实模型上逐条实测；实际生成后必须按 G1/G2 清单逐项对账。
