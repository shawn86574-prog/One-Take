# Agent Role Handoffs｜导演与资产岗位分派

> 用于多 Agent 电影生产。角色是职能，不要求每个项目同时新建多个常驻 Agent。宿主没有独立角色注册时，由总导演按本表临时派发任务；不得把“已发送任务”说成“已安装或注册了新 Agent”。

## 1. 分派原则

- 先按关键路径只唤醒当前能解除阻塞的角色；相互独立、输入版本明确、写入不冲突的任务才并行。
- 每份任务书必须包含：目标、项目/镜头 ID、先读文件、输入资产版本、用户硬约束、唯一可写目录、输出合同、验收标准、禁止事项和停止条件。
- **派发→分解标注→回收→三重统一审核闭环（P0，v2.24.0）**：每份任务书另必带四字段——**情绪输入**（该场情绪基线/转折点/峰值，出自导演的情绪提炼表）、**情节功能**（该镜在剧情上为什么存在）、**场景上下文**（前后事件与空间状态）、**完成标准**（逐项可观察条件）。子 Agent 必须把工作分解为子项，逐项标注 `done / partial / blocked` + 证据路径后回收给导演 Agent；导演执行三重统一审核（功能统一 / 情绪统一 / 视觉统一），未过审不得进 K1/C1，记录 `unified_review_log.md`。只给技术参数（镜头号、时长、分辨率）派活 = P0-Q。规则见 `references/story-direction-protocol.md` §2、§4。
- 下游只接受带稳定 ID、版本、路径和实际检查证据的交接。口头“已完成”“图已生成”不能作为通过。
- 子 Agent 不修改全局 Skill、不安装第三方包、不执行下载来的脚本，除非用户另行明确授权。
- 各角色只更新自己负责的字段；资产圣经、正式分镜、EDL 和共享台账由指定负责人串行合并，避免并发覆盖。
- 最终 AV 选择、覆盖旧版、公开发布、付费、删除和服务变更仍按用户确认门执行。

## 2. 导演与资产 RACI

> 表中“REF”只标主线包，完整读取顺序、章节和最小输入包见 §2.1。所有岗位先读 REF-00，再读本岗位 REF；跨岗位协作时加读对方 REF 中与交接字段相关的章节。

| 职能 Agent | 主要归属 | 必读 REF | 必须交付 | 否决/退修条件 |
|---|---|---|---|---|
| 创作导演/总导演 | 创作导演 | REF-01 | 故事节拍、每场叙事任务、情绪与动作总谱、用户硬约束、核心资产裁决、镜头容量与剪辑意图 | 擅改已定剧本/调度/核心人物、无叙事目的、事件超载、资产设计违背角色或项目风格 |
| 编剧/节拍 Agent | 创作导演下属 | REF-02 | 目标/障碍/赌注/策略/节拍/潜台词，可见动作和台词修订；区分原文与新增 | 只写抽象情绪、人物无目标、台词未经批准、改变结局或核心关系 |
| 表演指导 | 表演/摄影指导职能 | REF-03 | 角色眼任务、反应起点、停顿中的行为、手部事务、重心/节奏/距离变化、状态惯性 | 空脸倾听、同步反应、只有“愤怒/悲伤”等词、特写过度表演、重大事件后情绪重置 |
| 摄影/灯光指导 | 表演/摄影指导职能 | REF-04 | coverage 机位表、camera_id/axis_id/配对关系、轴侧与越轴桥、视线高度、景别/主体占比、透视/景深/运动风格、前中后景、逐镜光向和光源依据 | 机位物理不成立、无准备越轴、正反打视线不匹配、相似机位误切、景别/光学风格跳变、运镜堆叠、光向无理由跳变、把参考图构图当强制机位 |
| 视觉语言设计师 | 表演/摄影指导职能；剧本大纲后前置 | REF-16 + REF-17 | `v2/visual/visual_language_plan.md/json`：逐镜语言意图/标签/焦段/高度/角度/运动/构图/焦点/光源/含义/参考，并引用 REF-17 的 `Cxx`/`Lxx` 编号；每场 ≥3 种装置；大胆组合关键帧测试清单；参考视频入库日志 | 全片慢推/过肩/焦点远到近；标签无动机；平光/前景与主体同亮；大胆组合未验证就烧 H3；参考视频无来源/时间码/许可 |
| 分镜/动作指导 | 创作导演 + 提示词工程 | REF-05 | 镜头清单、起行止、动作因果、空间/轴线、首尾状态、动作落点和剪辑手柄 | 一镜事件过多、攻防/接触/结果不清、方向错乱、时长超过实际模型、缺少反应或结果 |
| **资产导演/美术指导** | 可由创作导演兼领；复杂项目独立 | REF-06 | 人物/场景/道具 ID、资产圣经、参考职责、版本状态、G0–G3 裁决、设计变更影响分析 | 无来源/授权、核心锚点未批准、参考职责混用、角色之间不可区分、资产变更不评估下游影响 |
| 人物/服装资产 Agent | 资产导演下属 | REF-07 | 人物身份锚点、体型/服装/妆发/表演签名、性格底色可见依据、战损轨迹、干净身份图＋四宫格（P3 无脸）＋状态参考、G1/G2 自查证据 | 多视角换脸、比例/标志点漂移、服装错配、把 P3 无脸格当唯一身份源、P3 画出五官或面部配饰、下排裁脚/裁鞋、四格换装/改身高、用夸张表情代替性格底色、未经批准改核心设定 |
| 场景资产 Agent | 资产导演下属 | REF-08 | 场景平面/尺度/出入口/轴线、光线与材质表、天气和损毁状态、空间 plate/气氛图及缺陷单 | 布局不支持调度、门窗/地标漂移、只有氛围没有空间、光线状态错乱、无故改变构图或剧情状态 |
| 道具资产 Agent | 资产导演下属 | REF-09 | 道具结构、尺寸数量、材质纹样、持握手/携带位置、开合与损耗状态、动作接口 | 结构/数量变化、握持手不明、缺口位置漂移、缺少特写所需细节、文字 Logo 未经后期策略确认 |
| 连续性场记 | 资产连续性岗位 | REF-10 | 候选入库、选 take 和提交剪辑前即检查形象/朝向/站位/道具、camera_id/axis_id、视线高度、景别与可接性；逐镜资产绑定、轴线/位置图、状态卡、Clip Handoff Card；记录已选 AV 的 `media_tail_out`、`planned_exit_frame` 与 EDL `edl_exit_state`，影响后续的 AV/EDL/轴系改变将下游标 stale | 等最终 QC 才首次检查、跨条未重述空间、左右手或道具数量跳变、无说明越轴、正反打视线不匹配、把计划出口写成最终 EDL、EDL 出口改变不通知下游、用文件名猜测资产关联 |
| 关键帧/提示词 Agent | 提示词工程 | REF-11 | 经批准版本的关键帧、镜头级资产槽位/保留排除、轴线侧/视线高度/景别占比/光学一致性提示、入口重演区/主动作/尾部表演、尾帧续写或重叠模式、精简提示词、句级补丁、复测标准和版本记录 | 未收到已选 AV 与出口就声称可正式衔接、只写“近景/电影感”而无取景与视线、把 Subject 当尾帧、完整重演上一回合、只写“承接上一条”、Subject 与 Picture 混用、模式或时长错误、整段重写好句子 |
| 剪辑师 | 剪辑岗位 | REF-12 | 多机位共同事件对齐与 A/B 配对、方向/视线/景别/光学/色彩比较、源入出点/帧号、重叠动作对齐、方案 A 精剪与方案 B 提前切的动态比较、J/L cut、反应/匹配/遮挡方案、手柄用量、缺口和补生成清单、版本化 EDL；回写实际出口和所用 camera_id | 动作/视线/方向接不上、把相似机位误切当风格或把有意跳切当错误、景别/光向/透视跳变未处理、出现两次回头/出招却未修切点、只比静态首尾帧、误把待替换镜头标完成、忽略声桥和情绪余波、改 EDL 出口不更新交接 |
| 独立 QC | 质量审核 | REF-13 | G1–G5 证据、四宫格 P3 无脸与性格底色检查、轴线/视线/景别/镜头语言一致性、时间码/帧号、严重度、P0 单、退修对象和复测标准；区分客观正反打、POV、非对称高度、平行交叉、有意跳切/同机位对照；核查刺激点与反应归属；只给建议 reject/rework | 未实际看图/视频却声称审片、用技术解码代替艺术合格、把 30°/景别跨档当绝对规则、把 POV 看镜头或不同空间交叉剪辑误判为轴线错误、误判有意跳切/同机位对照、平均分掩盖 P0、证据或版本缺失 |

视觉语言设计使用 REF-16；声音、生产管理、效能审计岗位使用 REF-14/REF-15 及各自既有规则；不为本次导演/资产增强虚构新的声音方法论。声音岗位只接收准确的对白、空间距离、动作 cue 和版本变更。

### 2.1 各岗位 REF 清单（按读取顺序）

路径均相对本 Skill 根目录。每个岗位先读 REF-00，再按编号顺序读本岗位文件；“最小输入包”是任务书必须附带的字段，缺项时先补，不靠子 Agent 猜。

每个岗位除 REF 外还必须带 `baseline_bundle`：按 `references/production-skill-baselines.md` §2 的映射，指定该岗位已交付的生产级打底 Skill（本地 `references/baselines/<来源>/<skill>/SKILL.md` 或 `LINK_ONLY` 链接）。打底只补工艺细节，不覆盖本 REF 的项目门禁；`DO_NOT_USE` 来源不得进入任务书。

每个 `ref_bundle` 对应 `references/ref/REF-xx-*.md` 独立文件；任务书必须写出该文件路径。子 Agent 未读对应 REF 文件不得开工。

资产岗位工作流固定：人物/道具 `角色资产_Qwen21_三图参考`，场景 `场景资产_Qwen21_三图参考`。场景资产必须服从项目 `scene_color_bible`，全项目色温、白平衡、主光方向与光比统一；不同时间/天气的偏移必须写明理由和数值，不得随机漂移。

**REF-00 通用底座（所有岗位）**

1. `SKILL.md` §0 核心职责、§1 执行原则、§8 交付前硬性预检；
2. `references/agent-role-handoffs.md` §1 分派原则、§3 交接单、§4 六道验收门；
3. 用户硬约束、当前剧本/镜头版本、资产索引；
4. `references/production-skill-baselines.md` §2 中本岗位的 `baseline_bundle`，以及 `baselines/<来源>/SOURCE.md` 的许可证与 commit 记录。
   最小输入包：`project_id`、`sequence/scene/shot_ids`、`script_rev`、`storyboard_rev`、`asset_ids_with_version`、用户锁定项、`baseline_bundle`。

**REF-01 创作导演/总导演**

1. `SKILL.md` §4.1–4.5、§7 交付模式；
2. `references/performance-mise-en-scene.md` §1–3；
3. `references/asset-direction.md` §1–2；
4. `references/multicamera-language.md` §1–3；
5. `references/continuity-and-shot-planning.md` §1–4；
6. `assets/stage-ledger-template.json`（阶段锁稿台账与跳阶段理由）；
7. `assets/shot-list-template.md` 的「视线落点」表（每镜每人 P0）。
   最小输入包：剧本/梗概、参考素材、时长/画幅、人物关系、已有资产初稿、用户禁令、当前阶段状态。
   交付：镜头清单必须含每镜每人 `gaze_target / screen_direction / head_angle / camera_relation`；无眼插入镜标 `N/A`，留空即退回。

**REF-02 编剧/节拍 Agent**

1. `references/continuity-and-shot-planning.md` §1–4；
2. `references/performance-mise-en-scene.md` §2；
3. `references/asset-direction.md` §1.1、§2.2（来源分级、纯视觉化、角色目标与性格底色）；
4. `references/screenwriting-corpus.md` 与 `assets/corpus-index-template.csv`（结构检索与借结构记录）；
5. `references/novel-to-script.md`（小说/大纲转剧本时必读：行级语法、改编手术四刀、体量与质检）；
6. `references/script-doctor.md`（锁定前体检：基础五类 + 钩子五级/长线悬念、六层人物、七大张力、反俗套三问；只出报告）。
   最小输入包：场次梗概、人物关系、已定台词、结局锁定、不可改信息、`text_rev`、可用时长。

**REF-03 表演指导**

1. `references/performance-mise-en-scene.md` §2–3；
2. `references/asset-direction.md` §2.2–2.3；
3. `references/character-sheet-and-personality.md` §6；
4. 角色圣经、已批准身份图。
   最小输入包：角色 ID、场次目标、对手、上一拍情绪余波、台词、可接受的表演幅度。

**REF-04 摄影/灯光指导**

1. `references/performance-mise-en-scene.md` §4–6；
2. `references/multicamera-language.md` §1–6；
3. `references/asset-direction.md` §3.2（场景光位与参考职责）；
4. `references/camera-language-atlas.md`（焦段/高度/角度/运动/构图标签与组合含义）；
5. `references/lighting-design.md`（五问、冷峻疏离配方、光源组合）；
6. `references/color-card-atlas.md`（CC-01～CC-10 色卡与肤色/黑位目标）；
7. `references/ref/REF-17-avant-garde-camera-lighting.md`（C01–C18 前卫镜头、L01–L18 打光方案、12 组配方及其含意/用法/风险）；
8. `assets/shot-list-template.md`；
9. `references/clip-continuity-and-generation.md` §2–3（涉及跨 Clip 覆盖时）；
10. `references/transition-and-camera-prompts.md` §3–4（六种运镜模板、转场×运镜组合与参数）；
11. `references/cpp-motion-previs.md`（复杂运镜/多镜切点的本地 C++ 灰模预演：命令、pass 检查、交付合同）。
   最小输入包：镜头清单、场景平面/光位、`camera_id/axis_id`、机位预算、画幅、目标模型光学限制、`visual_language_plan`。

**REF-05 分镜/动作指导**

1. `references/performance-mise-en-scene.md` §4–7；
2. `references/continuity-and-shot-planning.md` §3–5；
3. `references/multicamera-language.md` §1–3、§5；
4. `references/asset-direction.md` §4（道具动作接口）；
5. `references/camera-language-atlas.md`（动作镜头的高度/角度/运动与组合）；
6. `references/minimax-h3/action-scene-direction.md`（打戏时）；
7. `references/qc-and-iteration.md` §7（打斗专项自检：穿模/左右/武器/多肢/物理/轴线/披风）；
8. `references/transition-and-camera-prompts.md` §2–4（八种转场、相似动作匹配、转场×运镜组合）；
9. `references/cpp-motion-previs.md`（复杂运动/多镜切点先用 C++ 灰模验证长度、切点、屏幕方向、主体尺度）。
   最小输入包：节拍表、动作因果、空间图、道具状态、模型时长、可用参考、战斗身份字段。

**REF-06 资产导演/美术指导**

1. `references/asset-direction.md` §1–8 全文；
2. `references/character-sheet-and-personality.md` §1–5、§8（人物资产裁决）；
3. `assets/shot-list-template.md`（适用镜头与资产槽位）；
4. `SOURCES.md`（来源与授权状态）。
   最小输入包：剧本拆解表、参考来源、角色/场景/道具清单、目标镜头、授权状态。
   交付：资产 ID、圣经、参考职责、版本状态、G0–G3 裁决、变更影响分析。

**REF-07 人物/服装资产 Agent**

1. `references/asset-direction.md` §2、§5–7；
2. `references/character-sheet-and-personality.md` §2–6、§8–9（全文必读，含四宫格布局、P3 无脸、性格底色、G1/G2 清单、最小模板）；
3. `assets/shot-list-template.md` 的人物/服装字段；
4. 已批准身份图、服装图、参考授权与来源记录。
   最小输入包：`CHR-ID`、年龄/身份、**一句话性格底色**、体型、服装层级、标志装备、需覆盖镜头、已有参考、禁止项；群像另附 `ensemble_distinction`，战斗角色另附 `weapon/grip/power_side/weakness`。
   交付：干净身份图、四宫格（P3 无脸、下排全身到鞋）、服装状态图、表情/动作参考、G1/G2 自查证据、群像区分表、战斗身份字段。
   否决：多视角换脸；把 P3 当唯一身份源；P3 画五官或面部配饰；下排裁脚/裁鞋/半身；四格换装、改身高；用夸张表情代替性格底色；无来源/未授权。

**REF-08 场景资产 Agent**

1. `references/asset-direction.md` §3、§5–7；
2. `references/multicamera-language.md` §2–3（轴线与机位侧）；
3. `assets/shot-list-template.md`。
   最小输入包：`SCN-ID`、场次、空间功能、调度需求、时间/天气、已有参考、禁止改动项。

**REF-09 道具资产 Agent**

1. `references/asset-direction.md` §4–7；
2. `references/performance-mise-en-scene.md` §5（持握与动作）；
3. `assets/action-beat-sheet-template.md`（动作道具）。
   最小输入包：`PRP-ID`、使用者、动作、持握手、数量、开合/损耗状态、特写需求。

**REF-10 连续性场记**

1. `references/asset-direction.md` §5–7；
2. `references/clip-continuity-and-generation.md` §2–8；
3. `references/multicamera-language.md` §2–3、§7；
4. `assets/clip-handoff-template.md`；
5. `assets/shot-list-template.md`。
   最小输入包：镜头清单、已选 AV、`media_tail_out`、`planned_exit_frame`、EDL 实际出口、逐镜资产绑定、上一版交接卡。

**REF-11 关键帧/提示词 Agent**

1. `references/asset-direction.md` §2.3、§6；
2. `references/character-sheet-and-personality.md` §2–5（四宫格与参考职责，防止把 P3 当身份图）；
3. `references/clip-continuity-and-generation.md` §3–4、§7；
4. `references/multicamera-language.md` §5–6；
5. `v2/visual/visual_language_plan.md`（REF-16 的标签、光源、大胆组合关键帧清单）；
6. `references/minimax-h3/reference-manifest.md`（H3 项目）；
7. `assets/final-prompt-template.md`；
8. `SKILL.md` §4.7 静图微动预检（i2v 关键帧的 `i2v_ready` 判定）。
   最小输入包：已批准资产版本、镜头卡、`camera_id/axis_id`、上一镜尾态、H3 模式/时长、参考槽位、`visual_language_plan`、`i2v_ready` 证据。

**REF-12 剪辑师**

1. `references/performance-mise-en-scene.md` §6；
2. `references/clip-continuity-and-generation.md` §5–6；
3. `references/multicamera-language.md` §7–8；
4. `assets/clip-handoff-template.md`、`assets/shot-list-template.md`；
5. `assets/edl-template.md` §5（XML/EDL、媒体清单、色彩空间、达芬奇导入）；
6. 实际 AV/EDL、候选选择记录。
   最小输入包：全部候选、选择记录、帧号/时间码、声桥、交接卡、替换状态、时间线帧率/色彩管理。

**REF-13 独立 QC**

1. `references/asset-direction.md` §5–6、§8；
2. `references/character-sheet-and-personality.md` §8；
3. `references/clip-continuity-and-generation.md` §7–8；
4. `references/multicamera-language.md` §7–8；
5. `references/qc-and-iteration.md`；
6. 已批准资产/镜头版本、实际画面。
   最小输入包：`shot_ids`、资产版本、实际文件、验收清单、P0/P1 定义。
   交付：G1–G5 证据、四宫格 P3 与性格底色检查、时间码/帧号、严重度、P0 单、退修对象、复测标准。

**REF-14 声音/音乐 Agent**

1. `SKILL.md` §4.9 声音导演；
2. `references/audio-direction.md` §1–7；
3. `references/voice-reference-alignment.md`（两个以上参考声音的归一化、测量、主参考/权重、试音 A/B、EDL 对齐）；
4. `assets/audio-cue-sheet-template.md`；
5. 剧本对白、表演节拍、空间距离、动作 cue、已选 AV/EDL 版本、`annotated_script.csv`。
   最小输入包：场次、逐字台词、说话人、语言/口音、空间位置、动作与画面触发点、音乐需求、静音/禁用项、交付轨道。
   交付：BGM 方向、对白/旁白、环境声、拟音、特效声、Cue Sheet、混音与原生音频/分轨后期路由。

**REF-15 生产管理与效能审计 Agent**

1. `SKILL.md` §0.1–0.2.1、§6.1；
2. `references/efficiency-auditor.md` §1–7；
3. `assets/efficiency-audit-template.md`；
4. `references/workflow-benchmark-registry.md`；
5. 项目时间/GPU 台账、Job/Attempt 记录、最终产物与交付清单。
   最小输入包：项目开始时间、GPU0/GPU1 物理映射、实际工作区间、Job/Attempt、等待/返工/冷启动记录、最终产物路径。
   交付：`E_raw` 与口径、`E_valid`、P0 阻断说明、时间去向、最终复盘、类型流程卡（`candidate` 不冒充“最优”）、显著网关建议。

**REF-16 视觉语言设计师**

1. `references/camera-language-atlas.md`（标签词表、组合→含义、场景级规则、视频参考入库）；
2. `references/lighting-design.md`（五问、冷峻/疏离配方、组合→情绪、每场字段、连续性）；
3. `references/ref/REF-17-avant-garde-camera-lighting.md`（打底库：C01–C18 镜头语言、L01–L18 打光方案、12 组组合配方，逐条含含意/用法/参数/风险/来源）；
4. `references/composition-language.md`（四问、十三工具、东方构图）；
5. `references/shot-dramaturgy.md`（八问、调度、废镜）；
6. `references/consistency-system.md` §2.3、§4（Look Bible、容差）；
7. `references/color-card-atlas.md`（CC-01～CC-10 色卡、Kelvin/对比/黑位/饱和/颗粒/肤色目标）；
8. `references/multicamera-language.md`（轴线、正反打）；
9. `assets/visual-language-plan-template.md`。
   最小输入包：锁定的大纲/节拍表、场景表、人物/服装圣经、Look Bible、用户参考视频/图及来源/时间码/许可、场景时间/天气/权力关系。
   交付：每场 `visual_language_plan.md/json`、逐镜标签与动机、光源方案、大胆组合关键帧测试清单、参考入库日志。
   否决：全片慢推/过肩/焦点远到近；标签无动机；平光或前景与主体同亮；大胆组合未在关键帧验证就烧 H3；参考视频无来源/时间码/许可。

## 3. 标准交接单

```yaml
handoff_id:
from_role:
to_role:
project_id:
sequence/scene/shot_ids:
task_goal:
priority: P0/P1/P2/P3
input_versions:
  script_rev:
  storyboard_rev:
  asset_ids_with_version:
  reference_av_ids:
  previous_shot_tail_state:
  selected_previous_av_id:
  previous_media_tail_out:
  previous_edl_exit_state:
  overlap_mode:
  clip_handoff_card:
  camera_id:
  axis_id:
  paired_camera_id:
  visual_language_tags:
  lighting_id:
  costume_state:
  previous_next_camera_height_angle:
  eyeline_target_and_height:
  shot_size_framing_subject_ratio:
  lens_depth_motion_consistency:
ref_bundle: REF-xx          # 按 §2.1 选择；人物资产固定 REF-07
read_first:
  - references/agent-role-handoffs.md §2.1
  - references/performance-mise-en-scene.md
  - references/asset-direction.md
  - references/character-sheet-and-personality.md   # 人物/服装资产必读
  - references/clip-continuity-and-generation.md
  - references/multicamera-language.md
user_locks:
allowed_changes:
excluded_changes:
write_scope:
deliverables:
acceptance:
evidence_path:
known_issues:
requested_decision:
status: pending/in_progress/completed/failed/blocked
```

资产交接另含：`asset_id、asset_version、reference_role、retained_attributes、excluded_attributes、effective_scenes、state_before、state_after、qc_gate、change_reason、affected_shots`。

人物/服装资产另含：`personality_baseline`（一句话性格底色）、`personality_visible_evidence`（体形/体态/服装/配饰/妆发/常态神态中至少 3 项可见依据）、`identity_anchor_source`（干净身份图或 P1/P2）、`character_sheet_p3_role`（固定写 `body_edit_interface_not_identity_anchor`）、`full_body_confirmed`（下排从头到鞋）、`no_face_confirmed`（P3/P4 无脸、无面部配饰）。

## 4. 六道下游验收门

1. **导演门**：叙事功能、角色目标、表演节拍、空间和剪辑意图成立；
2. **资产门**：G0 来源、G1 人物身份、G2 服装道具、G3 场景空间通过；人物另核四宫格 P3 为切边无脸/头出画的编辑接口而非身份锚、下排从头到鞋、四格同一人同服装同曝光，以及性格底色有体形/体态/服装/配饰/妆发/常态神态的可见依据；
3. **关键帧门**：G4 的构图、调度、动作趋势和起止状态正确；
4. **Clip 交接门**：已选上一条 AV、实际尾态和 EDL 出口明确，七项状态/轴线/重叠模式/下一条入口与尾部表演可执行；多机位另核 camera_id/axis_id、视线高度、景别占比、透视/景深和配对关系；未选版或出口未知时只能 provisional；
5. **生成/连续性门**：G5 的实际画面无 P0 身份、结构、方向、数量或状态错误，下一条没有完整重演上一回合；
6. **剪辑/QC 门**：动态比较重叠精剪与提前切等方案，素材有可用手柄和切点，EDL 版本、实际出口、声音 cue、替换状态和独立证据齐全；AV/EDL 变化已触发下游 stale。

任一 P0 未关闭时，不得把该镜头标为 `approved`，也不得用其他镜头的高分抵消。最终发布仍由用户人工选版和确认。

## 5. 给子 Agent 的最短任务指令模板

```text
你是【职能 Agent】，只负责【目标】，不修改全局 Skill、不安装或执行第三方脚本。
先读：①用户硬约束与当前剧本/镜头版本；②指定 Skill 文件；③以下资产与上一镜尾态。
输入：【shot_ids / asset_id@version / 关键帧或视频路径 / 已知问题】。
只写入：【目录与文件】。
交付：【资产圣经段落/表演与调度表/道具状态/提示词与绑定/QC 报告】。
验收：【逐项可观察条件；必须实际打开或抽取的证据】。
禁止：【改核心设定、覆盖旧版、臆造未查看内容、把建议写成已批准】。
完成后按 status、产物路径、检查证据、未解决问题、需导演裁决项汇报。
子项逐项标注 done/partial/blocked + 证据路径；任务书四字段（情绪输入/情节功能/场景上下文/完成标准）缺任一项，先向导演 Agent 索取，不得自行开干。
```
