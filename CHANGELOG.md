# Changelog

## 2.28.5 — 2026-12-22

### 案例首位化与去重

- **《全金属狂潮》置于案例首位**：README 先展示该案例，只保留「当时的一句话指令 + 成片时长（9:47）+ 制作耗时」，删除规格表与「为什么单列」等生成细节。
- **拼接图撤出同案**：第三张拼接图去掉全金属狂潮，改为「街头反转 + 待补类型卡」两列，其他类型表相应改为 10 部。

## 2.28.4 — 2026-12-22

### 全金属狂潮专页与致谢口径修正

- **新增专页**：《全金属狂潮》短篇《迷途的老犬》单独成节——目前唯一「一句话出一部十分钟动画片」的案例；列交付实测（587.458s / 97 镜 97 过 / 167 句台词 / 中日双语 167 条字幕 / −16.1 LUFS / 17 张设定 + 97 张首帧 / 14.53h 无人值守含 4 次硬重启）与长片成本结构。
- **致谢口径修正**：Tony Wang 进入致谢的唯一原因是提出隔离触发词「OT」；删除其余建议罗列与「被采纳重点建议」整节。

## 2.28.3 — 2026-12-22

### 案例补全与致谢收敛

- **案例补全为 11 部**：新增《叶公好龙》卡通版（52.8s）、《全金属狂潮》短篇《迷途的老犬》（587s）、迪士尼《骤停火力》改用已生成的成片帧（28.7s，替换原白模截图）。
- **拼接图重制**：8 部扩为 11 部，改为三张拼接图（前两张 2×2、第三张 1×3），每格下方统一标注「一句话指令」与「类型 · 成片时长」，README 不再放大图。
- **致谢收敛**：只保留被采纳的重点建议（造型先锁定、首镜先提交后期并行、验收放关键位置、核验通过立即交付、指定工作流并盘点能力），不再逐条罗列；另设整体「感谢社区」；上游依赖仅作来源标注。

## 2.28.2 — 2026-12-22

### README 案例与致谢收敛

- **案例改为拼接图**：8 部案例合并为两张 2×2 大尺寸拼接图（`docs/cases/case-sheet-1.jpg`、`case-sheet-2.jpg`，2424×1558，带标题与规格条），README 不再放大图。
- **致谢收敛**：致谢名单只保留提出重要改进建议者（本次 Tony Wang），其余改为整体「感谢社区」；上游依赖单列为来源标注。

## 2.28.1 — 2026-12-22

### README 定位重写、案例补齐与致谢（文档版本）

- **首句定位**：明确本 SKILL 的目标是「一句话生成不同类型的视频」——口播、动漫、短剧、MV、广告、打戏、剑戟、科幻；一句话 → 可拍、可生成、可验收的完整流水线。
- **案例墙进 README**：按类型列出 8 部已生成案例（真人 MV ×2、人物替换、动漫/3D 卡通、都市短剧、古装武侠、日式剑戟、科幻恐怖），每部附最初的一句话要求与交付规格；标注口播/数字人、广告/TVC、实验影像为「支持但尚无公开案例」。
- **Tony Wang 建议专节**：收录首位外部实测者的 10 条评价与建议，逐条标注处理结果（采纳 / 部分采纳），并对应到 R1–R6。
- **致谢名单**：只收录提出重要改进建议者——本次为 Tony Wang；另设「感谢社区」整体致谢；上游依赖单列为来源标注，不计入致谢。

## 2.28.0 — 2026-12-22

### 社区实测硬化（六条来自 lcz.me/topic/4022 的真实失败）

来源：社区帖 35 楼 / 13 位发布者 / 6 位实测者（双 7900XTX、单 5080 16G+tela、3090+ComfyUI、AMD R9700、单卡 7900XTX+TELA）。六条均为可复现失败，非主观建议。

- **§0.0.5 社区实测硬化规则（P0）新增**：
  - R1 脸锚硬规则：首帧脸小、片中切特写 → 必须挂身份参考并做特写盲比（证据：只给首帧 2/2 换脸，加角色参考 2/2 一致）。
  - R2 角色状态延续：造型变更通过 QC 后截帧升格为该状态参考图并升 `state_version`，禁止回退初始设定（证据：换装回退、双镜造型不连续）。
  - R3 物体位移锚点：分镜合同新增 `object_motion`（起点/终点/接触面/可离地），两次无效即拆内镜（证据：伞该在长椅却落地弹开）。
  - R4 换人部件清单：头脸/手/服饰/道具/坐骑/影子逐项 mask + QC，缺项不通过（证据：人手未变猫爪、官帽未戴）。
  - R5 交付动作门：文件完成 ≠ 已交付，未交给用户只能记 `produced`（证据：两次核验通过未交付、等追问）。
  - R6 本地能力清单与工作流指定：首跑必须指定工作流，禁止自建顶替（证据：隔离环境不知道有 ACE 导致无音乐；未指定则手搓工作流）。
- **§0.0.4 首装依赖问卷 6 问 → 7 问**：新增第 7 问「本地能力清单（TTS/BGM/出图/超分/剪辑后端/已调好的工作流 ID）」，工作流 ID 缺失阻断生成。
- **S0/S3/S4/S5/S7 清单同步**：S0 加能力盘点与工作流指定；S3 加脸锚判定与 `object_motion`；S4 加指定工作流与状态版本绑定；S5 加部件级验收与特写盲比；S7 加交付动作门。
- **§6.3 P0 错误目录新增 6 条**：P0-S 特写换脸、P0-T 换装回退、P0-U 物体位移漂移、P0-V 换人局部穿模、P0-W 交付遗漏、P0-X 自建工作流，各带防呆动作。
- **§8 交付前预检新增 6 项**：R1–R6 对应检查项全部进入硬性预检。

## 2.27.0 — 2026-12-19

### 成片包装三件套与资产版本控制（全流程补缺）
- **`references/subtitle-workflow.md`（新增）**：成片字幕工作流——锁稿剧本为唯一真源、EDL 时间轴对齐、SRT/ASS 硬性规范（行宽/停留/安全区）、双语字幕专有名词一致性表、烧录/软字幕平台选型、字幕 QC 清单；模板 `assets/subtitle-template.srt`。
- **`references/color-grading.md`（新增）**：成片调色——以 color-card-atlas 主色卡 + Look Bible hero frame 为基准，ffmpeg 参数化调色对照表（色温/对比/曲线/色调/LUT）、单 Clip 容差（±0.3EV/±150K/±5%）超差回 QC 不硬调、相邻 Clip 交界验收；结构性缺陷不得用调色掩盖。
- **`references/platform-delivery.md`（新增）**：平台适配与合规——画幅重构图三方式、B站/抖音/快手/小红书/YouTube 规格速查、AIGC 显式/隐式标识义务（《人工智能生成合成内容标识办法》）、封面规范、UI 安全区、交付文件命名；未标注者不得标 `delivered`。
- **`SKILL.md`**：版本 2.27.0；新增 §4.10 成片包装与平台交付（P0，三件套缺一不进 D1）；§7 参考索引与 §8 交付门同步新增字幕/调色/平台适配/资产版本四条硬性检查。
- **`assets/stage-ledger-template.json`**：新增 `asset_versions` 资产版本登记（schema：asset_id/kind/version/path/sha256/supersedes/updated_at）与 `asset_naming_rule` 命名规范；可复用资产未登记不得交付。
- **`README.md`**：版本与结构树同步（2.25.0 → 2.27.0）。
- **跨主机可移植性**：`SKILL.md` 新增 §0.0.4 环境自检（P0，S0 必做）——探测网关/车道拓扑/工作流 ID/校验器/预演工具链/剪辑后端/台账可写六项，失败分级阻断或降级并留痕，禁止按作者主机假设静默执行；S0 清单同步加入自检首动作；`stage-ledger-template.json` 新增 `host_profile`（schema + 规则）。
- **首装依赖问卷**：`SKILL.md` §0.0.4 新增 6 问——新主机首跑先问 USER 再开工：①网关拓扑 ②工作流库+声音模型权重 ③python3 ④ffmpeg/ffprobe ⑤灰模预演 ⑥剪辑后端；答案写入 `host_profile`，未获答复按探测失败处理。
- **品牌命名**：定名「一条过 · OneTake」（片场术语 over in one take，对应首过率与无人值守交付）；标题与描述加入品牌名，目录名与仓库名保持不变。

## 2.26.1 — 2026-12-18

### 打斗模块吸收内部《AI 打斗教程和资料》增量（§10.5 新增）
- **`references/minimax-h3/action-scene-direction.md`**：新增 §10.5「社区参考包」——① 42 式动作词典（拳/肘/腿/膝/摔拿/防反六族，具名动作+命中部位替代泛化挥打，作 §10.1 组合链的逐阶段词表）；② 20 式腾空旋转招（720°凌空旋踢等，须 §6 后果预算+§5 方向箭头）；③ 15 种运镜库扩展 §10.3（含特写切镜三段局部、反打正反交替、甩镜闪切、定格定镜=声明性静止例外）；④ 30 张气场特效卡按缠绕部位声明（写实降级路径不变）；⑤ 20 条风格词库四分类（写实武侠取克制词）；⑥ 防崩硬约束句式（人物与参考图 100% 一致/骨骼眼距下颌几何/禁美化禁改龄 + 无字幕贴图旁白BGM）作为 §10.4 的正面约束；⑦ 角色格斗身份行入 subject_definitions；⑧ 秒级分镜时间码语法映射 H3 四段骨架。来源：内部 wiki 教程（2026-12-18 读，来源略），证据级 C。

## 2.26.0 — 2026-12-18

### 打斗模块吸收社区 fight-skill V8.5 机制（§10 新增）
- **`references/minimax-h3/action-scene-direction.md`**：新增 §10「组合技库 / 攻击特效层 / 节奏锁 / 负面词清单」——① 命名组合技（顺序阶段+逐镜标签触发，名字不写则退化为通用挥打；组合入库按 §7 块库管理）；② 攻击特效层（每角色一条全局命中拖影签名，项目可换、组合内不变、因果附着 §6、写实口径降级为丝光/尘屑、奇幻粒子走 §3 武器锁后门声明）；③ 运镜语法总纲+节奏锁（模糊限刃缘与画缘、面部清晰；重击局部模糊禁全 frame 震机替代；时扩 ≤2× 仅反应拍；分段速度合同，设计性静止须显式声明）；④ 标准负面词缺陷清单。§7 fast-fight 合同增组合技工作流扩展句（命名组合标签+运镜总纲+节奏锁+命中标记声明）。来源：B 站公开教程录屏（2026-11，V8.5），证据级 C，待本地渲染验证。

## 2.25.0 — 2026-12-18

### REF-12 剪辑子 Agent 接入 Concat MCP 执行引擎
- **`references/ref/REF-12-editing.md`**：新增 §6 执行引擎——Concat（本机 v0.2.14，`~/.local/bin/concat`；MCP 工具以 `mcp_concat_*` deferred tools 出现共 50 个，ToolSearch 精确名查得 → DeferExecuteTool 调用）：① 开工自检与降级纪律（`concat_version` 验活；不可用标 blocked 报导演，禁静默降级 ffmpeg）；② 标准流程（`project_create/open` → `media_import` → `timeline_read` 取 id → `clips_add_sequence` 粗排、`clip_trim`/`clip_speed`/`clip_transform`/`keyframe_set` 精剪 → `edit_apply` batch 原子批处理 → `export_start/wait` 单 job 导出 → `project_save/close`）；③ 数值与语义纪律（秒、关键帧 0~1 分数、偏移画面分数、钳位/refused 语义、patch 整链替换、headless 写根、`concat.lock` 互斥）；④ 剪辑语言 → Concat 操作映射表（转场/字幕/标题/音频分家/效果/关键帧/`preview_frame` 抽帧/实出口径核验）；⑤ EDL 交接包衔接（项目路径 + `timeline_read` 快照 + 导出参数入交接包）。头部增 `execution_engine`；§3 工程产物口径 = Concat 项目文件夹；§5 禁止项增「Concat 不可用静默降级」。B1/B3 底库仍为工艺与判断标准来源，不覆盖门禁。

## 2.24.0 — 2026-12-17

### 导演剧情介入、最高要求生成与白模必问（P0 修复）
落实用户 2026-12-17 审计指令的四条 P0 缺陷修复：

- **`references/story-direction-protocol.md`（新增）**：① 剧情合理性主动介入六查（动机链/因果链/人物一致性/道具归属/空间逻辑/时间逻辑）+ 介入格式（定位/说明/≥2 条建议含代价/处置）+ `story_intervention_log.md`；② 内容审核与情绪提炼表（逐场情绪基线/转折点/峰值/情绪功能 + 全片曲线），情绪提炼表是子 Agent 派发强制输入；③ 最高要求生成原则——每镜采用模型能力可达到的最高生成标准，镜头语言用足，有更好运镜/运动的镜头禁止用静止图片糊弄，静默降级 = P0；④ 子 Agent「派发（四字段任务书）→ 分解标注（done/partial/blocked + 证据路径）→ 回收 → 三重统一审核（功能/情绪/视觉）」闭环 + `unified_review_log.md`，审核未过不得进 K1/C1；⑤ 白模环节启动必问三选一（Agent C++ previs / 用户提供 / 不需要），不问不得进 B1；⑥ 监督式逐轮审计 6 默认节点，Agent 只交证据包+问题清单+待决策项。
- **`SKILL.md`**：版本 2.24.0；§0.3 增派发-标注-回收-统一审核闭环；§0.4 启动必办改「四件事」并新增第 0 步首问梯队（精度/横竖屏/分辨率/帧率 + 原型 vs 架空 + 角色三要素 + 审计节点清单 + 白模三选一）；P0-11 升级为物理+剧情双自检；§1 新增执行原则 13（最高要求、禁静默降级）/14（导演主动介入剧情）/15（三重统一审核）；§4.1 增剧情合理性介入与情绪提炼段；§6.3 新增 P0-O（偷懒生成写死）/P0-P（不主动介入剧情）/P0-Q（不分解标注回收、不做统一审核）/P0-R（白模环节不问）；§7 索引与 §8 检查表同步。
- **`references/ref/REF-decision-checklist.md`**：新增第 0 组首问梯队 S0-1～S0-8；使用方式改为「第 0 组 + A–F」。
- **`references/cpp-motion-previs.md`**：§2 增白模提供环节必问三选一（P0-R），RV2V 例外仍须记录「不适用」及理由。
- **`references/agent-role-handoffs.md`**：§1 派发原则增四字段任务书与三重统一审核闭环（只给技术参数派活 = P0-Q）；§5 模板增 done/partial/blocked 标注与四字段缺项索取规则。

## 2.23.0 — 2026-12-16

### Previs 降规与换人流程排除
- P1 previs 规格从 1080p24 改为 **480 宽 / 12fps**（横 480×270、竖 270×480），只做运动参考；`references/cpp-motion-previs.md` §3.3.1 给出本地四处改动与 ffmpeg 降规回退。实测 `starter` 48 帧 480×270/12fps 渲染 0.304s，改造前 96 帧 1080p24 为 2.990s。
- **参考视频换人/动作替换（RV2V、Recast、动作迁移、舞蹈替换）不启用 P1**：源视频已提供运动与时间，直接走 REF-18 流程；跳过理由记 `source_video_provides_motion`。
- `SKILL.md` §4/§8：P1 规格改为 480 宽/12fps，补 RV2V 排除；§4.5 增加“转场与运镜先选型再填参”，强制读 `references/transition-and-camera-prompts.md`。
- `README.md`、`SOURCES.md`：版本与规格口径同步。

## 2.22.0 — 2026-12-16

### Local C++ motion previs (P1)
Integrated `cth9191/cpp-motion-guide` (MIT, commit `59217c6`) as an optional previs stage between storyboard and asset/keyframe work. The tool renders silent 1080p24 greybox MP4s locally on CPU; it previews camera movement, cuts, screen direction and scale only.

- `references/cpp-motion-previs.md` (new): what the tool is/is not, when to require/skip P1, shot-list fields, `film.cpp` mapping, Linux/Mac/Windows commands, five-pass review (`guide/wire/clean/depth/ids`), H3/Ref2VA reference wording, QC checklist, failure handling and delivery contract.
- `assets/stage-ledger-template.json`: added `P1 motion_previs` between `B1 storyboard_and_shot_list` and `A1 asset_bible_g1_g3`, with MP4/JSON/film.cpp artifacts; skipping requires `skip_reason`.
- `SKILL.md` §4/§7/§8: added the P1 stage rule, reference index and delivery checklist; greybox is explicitly motion-only, not a look/asset reference.
- `references/agent-role-handoffs.md`: REF-04 and REF-05 reading lists include the previs reference.
- `README.md`: version, description and structure tree updated.

## 2.21.0 — 2026-12-16

### Transition and camera-movement prompt library
Distilled the methods from two user-supplied Bilibili tutorials (VibePaper `BV131sh6gEDs` transition skill, `BV14NCdzbEnx` camera-movement skill) into original fill-in templates; no verbatim video text and no fixed 15-second rule.

- `references/transition-and-camera-prompts.md` (new): eight transition templates — occlusion wipe, whip pan, orbit, match shape, match action, mask wipe, zoom/push-in, flash frame — each with mechanism, six-part prompt skeleton, parameters and prohibitions; six camera-movement templates — spiral descent, Steadicam tracking, FPV fly-through, time freeze, dolly zoom, 360° roll — with start/process/end, prompt skeleton and risks; transition × movement combination matrix, H3/EDL wiring, QC checklist.
- `references/editing-grammar.md`: added occlusion/orbit/mask/zoom rows to the transition toolbox; pointed concrete prompt work to the new reference.
- `references/agent-role-handoffs.md`: REF-04 (camera/lighting) and REF-05 (storyboard/action) reading lists now include the new library.
- `SKILL.md` §7/§8: reference index and delivery checklist now require transition fields, shared anchors, peak cut point and no consecutive reuse.
- `README.md`: version, description and structure tree updated.

## 2.20.0 — 2026-12-10

### Asset provenance gate, script diagnosis, novel-to-screenplay
Borrowed only parameterised, checkable layers from user-supplied storyboard/script skills; no whole-skill copy, no fixed 15-second or fixed episode-count rules.

- `references/asset-direction.md`: added §1.1 **三类来源与纯视觉化闸门（P0）** — `source_type` (`原文/推导/设计建议`), sensory-word blacklist, "can a designer draw it?" self-check, standing-pose-only body description, and a 人·物·场 separation table; added §2.4 special-character rules (multi-costume, non-human, crowd, sparse-source); added §3.4 **正面全景微俯视大白话** scene extraction with fixed order and half-outdoor/night-state/epic-scene handling; G0–G3 gates now check provenance, zero sensory words, separation and scene description order.
- `references/script-doctor.md`: expanded from five checks to **基础五类 + 类型增强**. Added §2.6 hook strength L1–L5, hook curve, five long-line suspense types, fake-hook patterns; §2.7 six-layer character model; §2.8 seven tension sources, tension triangle, tension curve and traps; §2.9 ten clichés plus predict/cost/substitute tests; §2.10 per-genre activation rules. Report `category` enum and pass conditions updated.
- `references/novel-to-script.md` (new): novel/outline → AI screenplay module — input-type strategy, content-driven episode count, single-episode volume (vertical short drama default, project-specific for other formats), `集-场` scene headers, `▲` action-line grammar, `角色（情绪/方式）：台词`, VO/OS, special markers, surgical four cuts, novel-to-script conversion table, wiring to `script-doctor` / `asset-direction` / performance annotation, QC checklist and prohibitions.
- `SKILL.md` §2/§4.1/§7/§8 and `references/agent-role-handoffs.md` REF-02: wired the new module and expanded diagnosis into mode recognition, workflow, reference index, checklists and screenwriter handoff.
- `README.md`: structure tree and description updated.

## 2.19.0 — 2026-12-10

### First-frame gates, weapon truth, fight rhythm, delivery liveness
Evidence: failed 96-second project (`kenshin_v6`) where every take inherited a cold, static, lens-facing first frame, and where unverified submission order burned GPU time.

- `SKILL.md` §4.6: added **动作镜三件套（P0）** — exchange chain (`attack → parry → counter → recover → re-attack`, no reset/posed guard/pause), locally verified combat LoRA (e.g. `H3_Combat_V2` 0.75–0.85 + `FrameRush` 0.6–0.7), and explicit action geometry; acceptance via grayscale frame-difference median ≥5.0, <3.0 = reject.
- `SKILL.md` §4.8: added **首帧即成片（P0）** — colour-temperature gate (`R-B ≥ +10`, warm ratio ≥20%, adjacent delta ≤12), structure gate (people/one-blade-each/feet-on-ground/height/costume), eyeline gate; failing frames are quarantined before submission.
- `SKILL.md` §4.8: added **兵器真值（P0）** — first frame and action text must agree; never write "blade not drawn" over a drawn first frame; no unattached blade between fighters; scabbards are not blades.
- `SKILL.md` §0.2.3: added **投递前三步验活（P0）** (lane port 200 incl. both TP2 ranks, gateway mode/up, free MiB) and **超时≠失败（P0）** (check `/history/{id}` and output counters before `--retry`; ledger must not treat `submitted` as success).
- `SKILL.md` §8: three new pre-delivery checklist items (first-frame gates, weapon truth, fight rhythm + frame-difference threshold).
- `references/minimax-h3/action-scene-direction.md`: new **Fast-fight prompt contract (P0)** with the chain block, enhancer policy and measured acceptance (2.12 → 6.09 evidence).
- `references/qc-and-iteration.md` §5: added quantified re-test table (motion / first-frame colour / gaze / spec) and an explicit ban on substituting `scene_score` for frame difference.
- `references/efficiency-auditor.md` §3.4: added the **GPU utilisation percentage** formula (`E_raw`, `E_valid`, `T_available`), waste taxonomy, and anti-inflation rules (2 GPUs count in both numerator denominator; no fabricated `nvidia-smi` curves; stills count as 0 valid GPU-seconds).

## 2.18.2 — 2026-12-10

### Director-owned gaze map for every shot
- `assets/shot-list-template.md`: added a mandatory 「视线落点」 table — one row per visible-eye character with `gaze_target / screen_direction / head_angle / camera_relation / direct_address`; no-eye inserts must be marked `N/A（无眼）`, blanks are incomplete.
- `assets/shot-brief-template.md` §2.1: added the same gaze block; the 8 questions now explicitly require the gaze landing point.
- `REF-01` and `REF-05`: gaze map is now a required deliverable; missing or vague gaze is a P0 gate. `agent-role-handoffs.md` REF-01 adds the shot-list gaze table to the minimum input and deliverable.
- `SKILL.md` §4 opening: director Agent must finish the gaze map before prompt compilation; otherwise the shot is not ready.
- Project `最后一剑`: added `v2/director/gaze_map_20261210.csv` covering all 53 shots / 63 character rows (29 no-eye inserts marked N/A), and added explicit gaze clauses to SEG03/04/05/06/07/08/12/18/20/20A/21 prompts.

## 2.18.1 — 2026-12-10

### Eyeline lock (P0) — no unmotivated direct-to-camera gaze
- Added a mandatory eyeline contract to `SKILL.md` §4.2, §4.7 and §8, `REF-11`, `performance-mise-en-scene.md`, H3 `base-mode-format.md` §G and `ref2va-format.md` §F.1: every visible-eye shot needs `gaze_target` + `screen_direction` + head/eye relation; bare `forward/across/direct/ahead` is banned; default is no lens contact; direct address needs `intentional`.
- Added `qc-and-iteration.md` §8: first/mid/last-frame pupil check; unauthorized direct gaze is P0; fix the keyframe before rewriting the prompt.
- Clarified that 3-view/subject reference sheets provide identity only, not eyeline; the opening frame or a dedicated performance reference defines gaze.
- Fixed ambiguous gaze wording in the project's H3 segment prompts (`最后一剑_210s/02_H3_Ref2VA_分段提示词.md`): replaced `look directly across`, `fixed forward`, `eyes direct`, `eyes flicker and hold` with explicit off-screen targets and screen directions, without repeating lens/camera tokens.

## 2.18.0 — 2026-12-10

### Script knowledge base, stage ledger, script doctor and genre/color routing
P0:
- Added `references/screenwriting-corpus.md` + `assets/corpus-index-template.csv`: local screenplay/method-book index with license (`PUBLIC_DOMAIN/USER_OWNED/LICENSED/INDEX_ONLY`), sha256, genre/structure tags, retrieval order, and a hard rule to borrow structure only (no line-level copying, no 8-word overlap).
- Added `assets/stage-ledger-template.json`: stages R0/G0/S1/S2/S3/V1/B1/A1/K1/C1/E1/Q1/D1 with `status/text_rev/approved_by/skip_reason/history`; previous stage must be `approved` before the next starts. Wired into `SKILL.md` §4 opening.
- Added `references/script-doctor.md`: five checks (motive chain, hook/information density, continuity contradictions, unfilmable/dead scenes, duration overrun), severity P0/P1/P2, report schema; report-only, cannot modify lines or bump `text_rev`.
- Added dialogue duration baseline in `SKILL.md` §4.2: Chinese narration 4.0–5.0 chars/s, dialogue 4.5–6.0 chars/s, Japanese 7–8 mora/s, breath 0.3–0.8s, reaction 0.5–1.0s; must be calibrated by project TTS; split sentence/shot if it does not fit.
- Added fight self-check to `references/qc-and-iteration.md` §7: clipping, reversed left/right, floating/switching weapons, extra limbs, broken physics, axis jump, cape/hair penetration; first four are P0.
- Added static-image micro-motion pre-check in `SKILL.md` §4.7 and `REF-11` output: hair/cape separation, depth layering, occlusion, hands/weapons, movable background, motion space; failed keyframes must be repainted and marked `not_ready`.
P1:
- Added `references/color-card-atlas.md`: 10 aesthetic cards (CC-01–CC-10) with Kelvin, contrast, black level, saturation, grain, skin target; wired to Look Bible/show LUT, with no auteur-name parameters.
- Added genre routing table in `SKILL.md` §4.5: short drama, animation, xianxia/period, cyberpunk, wasteland, commercial, MV, fight — each pointing to existing baselines/REF files and its key gate.
- Extended `REF-07` with `ensemble_distinction` (height/build/silhouette/palette/marker/gait/voice, ≥3 per person) and battle identity fields (`weapon/grip/stance/power_side/range/weakness/signature/damage_state`).
- Extended `REF-02` with world-rule table (source/cost/counter/visual evidence/battle-space constraint); `REF-08` adds battle-space fields (height difference, cover, retreat, traps, weapon safety zone).
- Extended `assets/edl-template.md` §5 with edit handoff package: XML/EDL, media manifest, fps/resolution/color management/HDR, LUTs, audio stems, Resolve import checks.
- Added optional 3D/white-model previz in `SKILL.md` §4.5 and `references/continuity-and-shot-planning.md` §4.1: top-down + isometric, coordinates, camera path, occlusion, weapon arcs; optional for ≥3-person fights.
- Wired `references/ref/README.md`, `references/agent-role-handoffs.md` §2.1, `SKILL.md` §7.0 and §8 preflight; version 2.18.0.

## 2.17.1 — 2026-12-10

### Qwen3-TTS capability study and substitution rules
- Read local `qwen-tts 0.1.1` METADATA and local `Qwen3-TTS-12Hz-0.6B-Base` config; cross-checked official benchmarks and local bakeoff artifacts.
- Recorded model tiers: 0.6B/1.7B Base (clone), 0.6B/1.7B CustomVoice (9 preset timbres; 1.7B has instruct), 1.7B VoiceDesign (text-to-voice).
- Documented upper bounds: 10 languages, 3-second clone reference, 12Hz tokenizer, 24kHz output, 97ms advertised streaming first packet, Apache-2.0.
- Benchmark facts: Seed-TTS WER 0.6B zh 1.145 / en 0.836; 1.7B zh 0.928 / en 0.934; Japanese 0.6B 6.404 vs 1.7B 3.823; long-form WER 1.7B CustomVoice zh 2.356 / en 2.812; SIM ~0.79–0.81.
- Local reality: only 0.6B downloaded; test used `x_vector_only=true` without `ref_text` (official quality penalty); no FlashAttention 2; measured RTF 6.5–7.2, so it must not be called fast.
- Updated SKILL §0.2.2.1 V10 row, voice matrix, and added substitution rules: can replace Chinese/English narration, preset-cast dubbing, voice design, streaming/co-run; cannot replace VoxCPM2 30-language/48kHz coverage, LongCat multi-speaker, singing, or Japanese until 1.7B passes A/B.

## 2.17.0 — 2026-12-10

### Local workflow scheduling inside SKILL (no separate MD)
- Replaced the standalone registry file with `SKILL.md` §0.2.2.1: status model (`已验证` / `条件验证` / `实验` / `已否决` / `不可提交`), 14-entry dispatch table, voice capability matrix, task-book selection block, current-theme mapping, and maintenance rules.
- Registered evidence-backed fit/non-fit for: `CZX_H3天阶遵循度仿生流（本地）`, `h3-tianjie-l4-fast`, `角色资产_Qwen21_三图参考`, `日式剑戟/02-场景首帧-H3外部素材i2v`, `金光咒` (H3 + LongCat-AudioDiT + AudioDrive + guard), `LongCat-Video`, `LongCat-AudioDiT`, `VoxCPM2`, `Fish Speech S2`, `Qwen3-TTS`, old `FishSpeech`, `ACE-Step`, `ffmpeg`, `H3+selflift`.
- Key limits: 金光咒 362-frame cap, single speaker, syllable-level lip sync, 1440×800 tested; LongCat-Video low-res i2v testing only; LongCat AudioDiT Chinese works but Japanese ASR fails; Fish Speech S2 90–130s per 3.4–3.9s, 24GB co-run OOM, research license; VoxCPM2 Chinese/Japanese only, English untested, long control hallucinates.
- Wired into §0.3, §7, §8 and project `AGENT.md` as P0. Director must match each task to workflow fit before dispatch; sub-agents cannot switch workflows; project lessons must be written back.

## 2.16.0 — 2026-12-10

### Avant-garde camera language and lighting baseline library
- Added `references/ref/REF-17-avant-garde-camera-lighting.md`: web-researched baseline library with 18 camera devices (`C01`–`C18`: dolly zoom, split diopter, dutch angle, snorricam, lens whacking, shutter drag, probe lens, periscope/360 roll, whip pan, crash zoom, one-point perspective, negative space, frame-in-frame, silhouette, infrared, split screen, long take, ground-level worm's-eye) and 18 lighting schemes (`L01`–`L18`: chiaroscuro, low-key hard key, high-key soft, Rembrandt, split, underlighting, top light, backlight, practical-only, sodium vapor, neon/gel contrast, moonlight blue, firelight, negative fill, motivated window, expressionist shadow, color contrast, hard sun/no fill).
- Each entry records meaning (含意), usage (用法), parameters, risks, and source; added 12 combination recipes, per-scene P0 rules, reference-video ingest CSV fields, misuse list, and a dated source list (2026-12-10).
- Wired into `camera-language-atlas.md`, `lighting-design.md`, `REF-16` (read order, output must cite `Cxx`/`Lxx`, veto for "technique name as motivation"), `REF-04` read order, `agent-role-handoffs.md` RACI, SKILL §0.3/§7/§8, project `AGENT.md`.
- Constraint: sources are mostly secondary teaching/gear sites; film-specific facts must be verified against frames from the original film, and no entry is presented as an official or measured conclusion.

## 2.15.0 — 2026-12-10

### Camera language, lighting design, long-form costume states, multi-reference voice alignment
- Added `references/camera-language-atlas.md`: lens/height/angle/movement/composition/focus tags, 15 combination→meaning pairs, per-scene rules (≥3 devices, same combo ≤40%, test bold combos on keyframes), video-reference ingest log.
- Added `references/lighting-design.md`: five questions, cold/alienated recipe (hard side-back key 5600–6500K, negative fill, 8:1+, cool rim, foreground 2–3 stops down, one warm practical), 7 lighting combinations→emotion, continuity and P0.
- Added `references/ref/REF-16-visual-language-designer.md`: new pre-keyframe sub-agent after the outline lock; outputs `v2/visual/visual_language_plan.md/json`; vetoes monotone shots, flat light, unmotivated tags, unvalidated bold combinations, unlogged reference videos.
- Added `assets/visual-language-plan-template.md`.
- `references/consistency-system.md` §2.2.1: long-form costume system — 2+ costumes across acts, or one costume with multiple states (`pristine/worn/torn/bloodied/wet/dusty`), damage accumulates only, state changes need story cut points, state matrix, G2 state continuity.
- `assets/consistency-bible-template.md` / `consistency-contract-template.json`: added state matrix, `state`, `damage_map`, `transition_from`.
- Added `references/voice-reference-alignment.md`: normalize → ASR word timestamps → measure F0/formants/rate/breath → primary or weighted reference → Voice Bible → per-reference audition A/B → EDL alignment → lip offset ≤40ms; uses 《街头反转》 evidence chain.
- Added `assets/voice-reference-alignment-template.json`.
- Wired REF-04/05/07/10/11/14, `agent-role-handoffs.md` (RACI + REF-16 + handoff fields), SKILL §0.3/§4.4/§4.5/§4.9/§7/§8, project `AGENT.md` P0.

## 2.14.0 — 2026-12-10

### Consistency system: identity, costume, look, voice
- Added `references/consistency-system.md`: four locks (L1 identity, L2 costume, L3 look, L4 voice), four bibles, per-shot contract, quantitative tolerances (ΔE00, histogram, black level, WB, grain, F0, formants, rate), generation/post rules, G0–G5 gates.
- Added `assets/consistency-bible-template.md` and `assets/consistency-contract-template.json`.
- REF-07 (character/costume), REF-10 (continuity), REF-14 (voice) wired; SKILL §8 gates; project `AGENT.md` P0.
- Targets the observed failures: costume style/color drift, adjacent-clip texture/color mismatch, and voice timbre consistent but pitch/intonation drifting.

## 2.13.3 — 2026-12-10

### H3 dialogue-only / reverb / BGM control
- `audio-and-dialogue.md` §8: semantic control only, not a mixer. Dialogue-only uses `non_diegetic_music: N/A` plus a minimal `overall_soundscape`; reverb is described by space/material/tail, not RT60; BGM is described by instrument/tempo/structure/ducking.
- Added a 3×3 validation matrix and P0: no claim that H3 guarantees no SFX/music; no stems or exact LUFS from H3; diegetic music stays in-shot.

## 2.13.2 — 2026-12-09

### H3 original audio stem workflow
- Added `references/h3-audio-stem-workflow.md`: preserve H3 audio per take, separate `vocals` / `no_vocals` with Demucs, place stems on the EDL, replace BGM with sidechain ducking, verify A/V parity.
- Cases A/B/C: voice+ambience (ideal), voice+ambience+baked music (separation cannot fully remove music; regenerate without music first), ambience-only (use TTS for voice).
- REF-14 wired; SKILL §8 gate: H3 original audio must be kept as a stem, with ASR/listening evidence after separation.
- Finding: 《街头反转》raw H3 takes do carry AAC audio (4.448s / 6.560s), but the delivered mix replaced them with TTS. From now on H3 audio is a primary stem, not discarded.

## 2.13.1 — 2026-12-09

### A/V parity gate
- Incident: 《街头反转》final audio stream was 8.700s against a 10.125s video; last 1.425s silent, music/SFX fade truncated.
- Root cause: final `amix=duration=first` made the mix equal to the dialogue length; after switching to `longest`, `sidechaincompress` was still truncated by the unpadded dialogue sidechain, so `apad` only added digital silence.
- Fix: `duration=longest` + `apad/atrim=10.125` + pad the sidechain; post-export `ffprobe` assertion `|video-audio| <= 1 frame`.
- Skill: `audio-direction.md` §8.7, REF-13 P0, SKILL §8 gate.
- Repaired file verified: 10.125s / 10.125s, −16.9 LUFS, −2.8 dBTP, tail −48.2dB (not digital silence).

## 2.13.0 — 2026-12-09

### Production plan first, then resource scheduling
- Added `references/production-planning.md`: WBS → dependency DAG → resource type → batch windows → critical path → switch/rollback. Rules R1–R8: asset batches on two single cards (`card0 + card2`), H3 on `TP2`, TTS/ASR on CPU while GPUs are busy, move audio to GPU when GPUs idle, batch by mode with drain/preflight, use idle gaps, reallocate on failure, never lower P0 gates.
- Added `assets/production-plan-template.md`: WBS/dependency table, batch windows, switch plan, actual-vs-plan, self-check.
- SKILL.md §0.2.3 now requires `production_plan.md/json` + `gpu_schedule.jsonl` before any run; §8 gate added.
- REF-15 updated: production plan and GPU schedule are mandatory outputs; P0 for no plan, mixed single/TP2 runs, queueing TTS on busy GPUs, and unused idle gaps.
- Project `AGENT.md` updated.
- Key correction: the issue is not “who owns scheduling”, but that a production plan must exist before scheduling rules can be executed.

## 2.12.0 — 2026-12-09

### Dedicated composition module and source-absorption audit
- Added `references/composition-language.md`: four composition questions, 13 tools, Eastern composition (留白/散点/虚实/借景), shot-size/angle/optics semantics, composition-to-edit interfaces, color-temperature discipline, P0 gates, and a worked 《街头反转》 SH02 example.
- Wired into REF-04/05/11, SKILL.md §4.6/§7/§8 and project `AGENT.md`.
- Added a source-absorption audit table to `SOURCES.md`: what from the KSR video, `ksr-director-plus`, the universal shot handbook, the 4-grid archive and five unacquired archives is actually in the Skill, and what was not applied.
- Clarified that the KSR/网盘 rules existed but were not effectively applied in the latest two projects.

## 2.11.0 — 2026-12-09

### Quantified spatial inheritance proof across clips
- Added `references/spatial-inheritance-proof.md`: coordinate system, five proofs (position/occlusion, eyeline/axis, action/prop, time, light/sound), forward and backward reasoning, conflict resolution, and P0 gates.
- Added `assets/spatial-inheritance-proof-template.md`: per-boundary form with coordinates, reachability check (distance ≤ speed × time), axis side, prop state, elapsed time, and a worked 《街头反转》 SH01→SH02 example.
- Added SKILL.md §4.8 bullet and §8 gate: no proof table → no next clip; “keep consistent” is not reasoning.
- Wired into REF-05/10/11/12 and project `AGENT.md`.

## 2.10.0 — 2026-12-09

### Script-level lock → performance annotation → camera/voice distribution
- Added `references/script-performance-annotation.md`: after the script is locked, infer per-line intent, subtext, emotion arc, tone, breath, pause, emphasis and reaction; then distribute the same `line_id` to REF-04 (camera) and REF-14 (voice).
- Added `assets/annotated-script-template.md`: annotated-script table plus a worked example (“陈总”) showing emotion → camera choice and emotion → voice/breath choice.
- Added SKILL.md §4.4.1 and §8 gate: no annotated script → no storyboard or voice generation.
- Wired into REF-02/03/04/14 and project `AGENT.md`.

## 2.9.0 — 2026-12-09

### Mandatory pre-production research (R0)
- Added `references/preproduction-research.md`: every new project starts with web research into historical materials, background and reference works before any character/scene/prop design; sources must be graded `FACT / DEBATE / MYTH / FICTION` and dated.
- Added `assets/research-dossier-template.md`: research questions, source table, material culture, reference works (what to borrow vs not), design derivation for character/personality/assets/values/worldview, open questions and R0 self-check.
- Added SKILL.md §0.2.0 and §8 gate: no Research Dossier → no design; R0 → G0 → G1/G2/G3.
- Wired into REF-01/02/06/07/08/09 and project `AGENT.md`.

## 2.8.1 — 2026-12-09

### Operational templates for shot briefs and EDL
- Added `assets/shot-brief-template.md`: 8-question shot brief, trailer-density checks, prompt mapping, and a before/after example from 《街头反转》 SH02.
- Added `assets/edl-template.md`: required transition/cut-point fields, film-level structure check, and a worked three-shot EDL with fade in, L-cut, reaction cut, match cut and fade out.
- Wired into REF-05/REF-12, SKILL.md §7/§8 and project `AGENT.md`.

## 2.8.0 — 2026-12-09

### Shot dramaturgy, editing grammar, and Eastern music/silence
- Added `references/shot-dramaturgy.md`: every clip must answer 8 questions (goal/obstacle/tactic/information gain/motif/blocking/camera motivation/end state); static or slight-push openings are treated as storyboard negligence; trailer density requires contrast or escalation per shot.
- Added `references/editing-grammar.md`: concrete transition toolbox (hard cut, fade in/out, dissolve, match cut, cut on action, reaction, insert, J/L cut, sound bridge, smash cut, montage), decision ladder, trailer rhythm, required EDL fields, ffmpeg fade/xfade examples; all-hard-cut edits and missing opening/closing fades are P0.
- Added `references/music-and-silence.md`: read the script first, Music Spotting Sheet, Silence Map, Cue Sheet; Eastern `留白`/Ma; no wall-to-wall music; music enters at emotional turns and lets dialogue/ambience breathe.
- Wired into REF-01/02/05/11/12/13/14 and SKILL.md §5/§7/§8.

## 2.7.1 — 2026-12-08

### Provenance audit and ED3 production baseline
- Added `SOURCES.md` §F: full-directory provenance audit — vendored 11,933 lines / 88 files (69.6%), original 5,215 lines / 56 files (30.4%); byte ratio 68.0% / 32.0%. Supersedes the partial 77% / 23% estimate from 2026-12-07.
- Added execution-layer measurement: 4,834 authored lines, 0.102% 10-gram overlap with vendored text; clarified that “original” means authored wording and local rules, not the first invention of general craft concepts.
- Added `SKILL.md` §11 and README “Sources, attribution and originality” section; README structure now lists `references/ref/` and `references/project-baselines/`.
- Added `references/ref/REF-MV-production.md` (MV pipeline incl. beat-synced cuts), `REF-decision-checklist.md` (29 human decision points), and `references/project-baselines/ED3-live-action-mv.md` with baseline metrics and iteration protocol.
- Added `SKILL.md` §0.4 collaboration-mode gate (default supervised), §6.2 cross-project baseline comparison, §6.3 P0 catalogue (A–K), and mandatory character lock (height/build/signature features/team marking) in §4.7.

## 2.7.0 — 2026-12-06

### Per-agent REF files, audio hard standard, scene Qwen21 + unified color temperature
- Added `references/ref/` with REF-00～REF-15: one standalone required-reading bundle per sub-agent (read order, minimum input package, output contract, P0 gates, baseline bundle).
- Task briefs must name the actual `ref_bundle` file path; an agent that has not read it may not start.
- Added `references/audio-direction.md` §8–§10: voice locking, TEXT LOCK/text_rev, `lip_offset_ms` evidence (target ≤40ms), one spatial preset per scene, H3-native A/B, evidence pack and stop conditions.
- Scene assets now use `场景资产_Qwen21_三图参考`; `scene_color_bible` enforces project-wide color temperature, white balance, key-light direction and ratio.
- Wired into SKILL.md §0.3/§7/§8, `agent-role-handoffs.md` §2.1 and project `AGENT.md`.

## 2.6.3 — 2026-12-06

### Fight-direction corrections
- Fast-paced fight prompts and action blocks are explicitly demonstrations, not templates: write a new beat sheet for the actual scene, then generate the prompt; reuse stable wording only when action geometry, weapon mechanics and camera logic match.
- Frame-skipping / step-printing / speed-ramping is now a targeted tool only: use for extreme acceleration, stylized bursts, or when the rendered fight speed is genuinely too slow. QC frame extraction is separate and always allowed.
- Added a weapon-lock backdoor: signature moves / VFX set-pieces may show multiple weapons as a declared non-physical effect layer on either side (`vfx_weapon_manifestation: true`), while the physical weapon count and identity stay unchanged; the exception cannot hide accidental duplicates or floating solid blades.
- Updated `references/minimax-h3/action-scene-direction.md`, SKILL.md §5/§8, and added starter block A07 in `assets/h3-templates/action-block-library.md`.

## 2.6.2 — 2026-12-06

### Default production workflow is now a P0 rule
- Added SKILL.md §0.2.2: unless the user explicitly names another workflow, all image/video generation defaults to `CZX_H3天阶遵循度仿生流（本地）`; character and prop assets use `角色资产_Qwen21_三图参考`.
- Task briefs and `workflow_ledger.jsonl` must record workflow name, version/source, UI and API graph SHA-256; switching to an unverified workflow without explicit instruction is a `P0-blocker`.
- Added the same rule to the §8 preflight, project `AGENT.md` P0 definitions and the `last-sword-production` project skill.
- Audio/dubbing/mixing keep their verified pipelines; the default does not claim CZX_H3 covers audio.

## 2.6.1 — 2026-12-06

### Efficiency audit report is now a hard delivery gate
- Added SKILL.md §7.0: every final delivery must include the efficiency audit report plus `efficiency_events.jsonl`, `efficiency_audit.json`, `final_delivery_ledger.json` and `selected_video_takes.json`; missing any item keeps the status at `incomplete`.
- Delivery ledger must write back `efficiency_audit_path`, `E_raw`, `E_valid`, `retry_gpu_seconds`, `accepted_gpu_seconds`.
- Added the same gate to the §8 delivery preflight, the project `AGENT.md`, and the audit template header.
- Reason: two delivered projects (最后一剑, 街头反转) shipped without the audit report registered in their delivery ledgers.

## 2.6.0 — 2026-12-06

### Production-grade baseline skill library for every sub-agent
- Added `references/production-skill-baselines.md`: B1–B12 candidate table with repository URL, licence, scale evidence, status (`VENDORED` / `LINK_ONLY` / `DO_NOT_USE` / `UNVERIFIED`) and a per-role mapping from REF-00–REF-15 to concrete upstream skills.
- Vendored 44 selected `SKILL.md` files under `references/baselines/`, each source keeping its `LICENSE`, `NOTICE` where applicable and a `SOURCE.md` with commit pin, audit date and file list:
  - B1 `generative-media-skills` (MIT, 16 files) — directing, performance, cinematography, storyboard, assets, continuity, editing, sound, QC.
  - B2 `shuohao-skills` (Apache-2.0, 7 skills plus `references/`) — Chinese short-drama outline/characters/refs/art/script/staging/storyboard, including H3 and Seedance prompt notes.
  - B3 `ffmpeg-skill` (MIT, `SKILL.md`) — 41-tool probe→edit→verify routing.
  - B4 `nolanx-ai/nolanx.ai` (MIT, 20 files) — axis/continuity, blocking, shot size/angle, action camera logic, asset identity lock, modular prompt bible, long-form continuity.
- Added `baseline_bundle` to sub-agent task briefs, REF-00 and the delivery preflight; third-party scripts were not executed or installed, and no baseline overrides project gates or user hard constraints.
- B5/B6/B7 remain link-only (no licence or AGPL); B10/B11 are marked do-not-use (unverifiable source or licence conflict).

## 2.5.2 — 2026-12-06

### Sub-agent REF index and character-sheet rules
- Added explicit per-role REF bundles in `references/agent-role-handoffs.md` §2.1: file paths, section numbers, read order and minimum input packet for 15 director/asset/sound/production roles. The RACI table now routes through REF-00 to REF-13 instead of loose file names.
- Added `references/character-sheet-and-personality.md`: 2×2 character-sheet layout, P3 `BODY FRONT (NO FACE)` cut below the chin with the head out of frame, the three no-face variants and their limits, dual-reference separation, full-body-to-shoes rule, neutral studio options, personality-baseline translation table, reference-role separation, G1/G2 checklist and an original production skeleton.
- Clarified that the no-face cell is a body/proportion editing interface, not an identity anchor; identity still comes from a clean front casting/reference image or P1/P2. Added personality-baseline delivery fields to the handoff template.
- Updated `asset-direction.md`, `SKILL.md` §0.3/§4.7/§8, README and handoff gates. No third-party 500-word prompt was copied verbatim; the template is an original adaptation.

## 2.5.1 — 2026-12-06

### Handbook cross-check and exception routing
- Completed a section-by-section audit of the 1,646-line AI电影镜头提示词万能手册. Its main value is a shot-size/angle/lens/composition reference; it does not provide a complete 180-degree axis or multi-camera matching system.
- Added a narrative-information shot-size selection table, look-room framing, POV sight-line Q&A, asymmetric power-height coverage, parallel cross-cutting time/causality tracking, and stimulus/cut-out/reaction ownership.
- Added Chinese prompt templates 5.9–5.11 and corresponding Clip Handoff fields. Updated director preflight so POV, parallel lines and deliberate exceptions are not misclassified as ordinary eyeline/axis errors.
- Did not import the large lens dictionary, film recipes, fixed millimetre claims or platform-specific quality formulas.

## 2.5.0 — 2026-12-06

### Multi-camera coverage and shot-language consistency
- Audited the previous rules: basic axis, screen direction, eyeline, lighting and tail states existed, but explicit multi-camera coverage, camera/axis IDs, paired reverse angles, eyeline height, framing ratios, lens/depth/motion consistency and multi-camera material alignment were incomplete.
- Added `references/multicamera-language.md` with coverage planning, relationship-axis updates, legal and deliberate axis crosses, six matching dimensions, Chinese director prompts and ready-to-adapt English H3 Shot sentences.
- Added explicit blocking for accidental similar-angle/similar-size cuts, while keeping the 30-degree heuristic and shot-size progression optional. Deliberate jump cuts, matched comparisons and stylized axis crosses remain valid when labeled.
- Extended the shot-list and Clip Handoff templates with camera_id, axis_id, paired camera, camera height/angle, eyeline height, shot size/framing/subject ratio, lens/depth/motion matching and intentional rule exceptions.
- Updated cinematography, continuity, prompt, editorial and independent QC handoffs. H3 compilation now routes multi-camera/reverse coverage through the new English patterns without treating camera_id as a model control token.

## 2.4.0 — 2026-12-06

### Cross-Clip reasoning, generation and cutting
- Rechecked the original BV1xi1rzoEWt video and located the previously underrepresented cross-Clip workflow: image/position/orientation/emotion continuity, camera-side and axis inference, tail business, slight repetition at the next Clip head, overlap trimming and the alternative early cut with the next Clip's full performance.
- Added `references/clip-continuity-and-generation.md` with continuity-type routing, seven-part junction reasoning, selected-AV source-tail versus EDL-exit state, tail-frame continuation versus re-enacted overlap modes, two primary editorial methods, sentence-level repair and stale downstream handoffs.
- Added `assets/clip-handoff-template.md`; expanded the shot-list handoff fields and director preflight.
- Updated continuity, prompt/keyframe and editor responsibilities and added a dedicated Clip handoff gate. Six downstream gates now replace the previous five.
- Kept the method model-agnostic: no fixed overlap seconds/frames, no universal 30-second Clip length, no assumption that every junction needs duplicated action or a copied last frame. H3 mode, duration, reference-port and continuation capabilities must be verified from the actual workflow.

## 2.3.0 — 2026-12-06

### Director performance and staging
- Added objective/obstacle/stakes/tactics/beats/subtext, eye tasks, listener reactions, business, status shifts and emotional continuity.
- Added top-down space blocking, axis/screen-direction checks, dual screen/character-left-right coordinates and full spatial restatement for independent Clips.
- Added editorial interfaces: entry/action/keyword/reaction cut points, head/tail handles, sound bridges, alternate cuts and missing-coverage reports.
- Explicitly separated optional authorial preferences (handheld default, fixed stagger, crowd counts, focus intersections, 30-second Clips and adjacent-shot variation quotas) from universal rules; actual model duration limits prevail.
- Added `references/performance-mise-en-scene.md`.

### Character, scene and prop asset direction
- Made character, scene and prop assets a mandatory director module, not optional illustration work.
- Added asset IDs, versions, provenance, immutable anchors, variable states, reference roles, shot bindings and G0–G5 gates.
- Distinguished identity images, multi-view/four-grid sheets, costume/state images, scene plans, lighting plates, prop structure sheets, keyframes and motion references.
- Limited the no-face third panel, neutral grey/5000K setup and locked-composition scene repaint to optional workflows.
- Added `references/asset-direction.md` and expanded the production brief and shot-list templates.

### Specialist agent routing
- Added role handoffs for director, writer/performance, cinematography/lighting, storyboard/action, asset director and character/costume, scene and prop specialists, continuity, prompt/keyframe, editor and independent QC.
- Added task-book fields, asset handoff schema, write boundaries and downstream acceptance gates in `references/agent-role-handoffs.md`.
- Does not claim to register persistent standalone agents; roles may be performed by temporary subagents or the main director.

### Source boundary
- Distilled user-supplied KSR director-plus materials and the 105 KB Chinese/English cinematography handbook, plus the reviewed character/scene prompt documents.
- Did not copy the complete third-party rule corpus, model-specific MJ/GPT parameters, sample films or negative-prompt lists. No downloaded scripts were executed.

## 2.2.0 — 2026-12-06

### Efficiency auditor
- Added an independent Efficiency Auditor role with project-start timing, GPU interval evidence, post-work scoring, final-delivery retrospective and per-genre workflow registry.
- Adopted the user's formula: `E_raw = (GPU0_work × 0.5 + GPU1_work × 0.5) / T`.
- Separated raw GPU-time ratio from quality ranking eligibility; open P0 blocks `E_valid` but does not alter arithmetic.
- Required explicit treatment of idle/loaded VRAM, queue wait, cold starts, gateway switching, estimated intervals and physical/logical GPU mapping.
- Required gateway optimization recommendations to appear prominently at the top of final delivery reports; auditor has recommendation-only authority.
- Added `references/efficiency-auditor.md`, `references/workflow-benchmark-registry.md` and `assets/efficiency-audit-template.md`.

## 2.1.0 — 2026-12-01

### MiniMax H3 specialization
- Added mandatory mode routing for T2VA, I2VA, FL2VA, L2VA and Ref2VA.
- Added exact Base three-field and Ref2VA six-section output structure.
- Added Subject/Picture/Video/Audio reference semantics and retention analysis.
- Added speaker ID, dialogue tag, voiceover, scene-transition and soundscape/music rules.
- Added one-take shot notation rule, camera language and timecode checks.
- Added official H3 constraints and explicit local Context-IR boundary notes.
- Added H3 Ref2VA templates and a worked Yang Erdan example based on the user's supplied prompt.
- Added a dependency-free static prompt validator and H3-specific eval cases.

### Action-scene specialization
- Added H3 combat/action-sport/VFX/multi-segment/fast-cut task router.
- Added action beat sheet, weapon/body mechanics, combat geography, VFX load control and segment handoff guide.
- Added an original starter shot-block library, explicitly marked B/unvalidated until rendered and reviewed.
- Added evidence-tier and render-provenance requirements for any future local shot-block database.
- Reviewed the community `huangserva/h3-fight` workflow and recorded its profile-specific 10-second/5-shot approach, fixed rendering stack and repository license boundaries without copying its non-commercial prompt corpus.

### Research provenance
- Reviewed MiniMax H3 official repository and official base/Ref2VA prompt guides.
- Inspected the user-supplied Bilibili page metadata, creator, date, chapter names and description.
- Did not claim access to the original creator's pinned archive or full spoken tutorial; creator-named “仿生流” process remains unverified and isolated as pending research.

## 2.0.0 — 2026-12-01
- Initial modular director system with general film-production, audio, continuity, model adaptation and QC references.
