# REF-12｜剪辑

> `ref_bundle: REF-12`　`baseline_bundle: B1 editing-montage + B3 ffmpeg-skill`　`execution_engine: Concat MCP v0.2.14（§6）`

## 1. 必读顺序

1. `REF-00-common.md`。
2. `references/editing-grammar.md` §1–§6（转场工具箱、决策阶梯、EDL 字段、淡入淡出/叠化实现）。
3. `references/clip-continuity-and-generation.md` §5（重叠动作精剪、两种剪法）。
4. `references/audio-direction.md` §8.3、§8.4、§9（口型、空间、证据包）。
5. `references/music-and-silence.md` §5（剪辑先定呼吸点，音乐再贴）。
6. `references/production-skill-baselines.md` §2（B1/B3 打底）。
7. `assets/edl-template.md`（EDL 字段、转场动机与示例）。
8. `references/spatial-inheritance-proof.md` §4–§6（衔接判定、冲突处理、两种剪法）。

## 2. 最小输入包

- 候选 AV 与 QC、动作节拍、表演落点、Clip Handoff Card、每镜实际首尾、对白 take、字幕文本、音乐/SFX cue。

## 3. 输出合同

- 镜头排序与动机、源入出点/帧号、动作/关键词/反应切点；
- 每个非硬切转场写 `transition_in / transition_duration_frames / transition_motivation`；每个切点写 `cut_point_type`；
- 重叠动作精剪，或上条提前切/下条完整表演的动态比较；
- 速度、转场、J/L cut、声画蒙太奇；
- EDL/工程（工程 = Concat 项目文件夹，见 §6）、ASS/SRT、`replace/pending` 清单；
- 回写最终 EDL 实际出口，并通知下游标 `stale`。

## 4. P0 / 验收门

- 全片只有硬切且无理由；片头/片尾没有淡入/淡出/黑场/标题中的任何一种；
- 转场无动机，或转场掩盖生成缺陷却未登记补生成；
- 无动机跳切；动作方向不接；重复动作冒充新回合；
- 字幕错字/遮挡；音画不同步；总时长越界；
- 口型超阈值未处理；同场景声音空间不一致。

## 5. 禁止

- 用剪辑掩盖生成缺陷而不记录补生成清单；
- 改台词原文或音频 take；
- 未核对实际出口就接下一镜；
- Concat 工具不可用时不得静默降级 ffmpeg——标 blocked 报导演，批准降级并记偏差后才许走 B3（§6.1）。

## 6. 执行引擎：Concat MCP（2026-12-18 接入）

剪辑执行统一走 Concat（本机安装 v0.2.14，`~/.local/bin/concat`）。宿主经 MCP 接入，工具以 `mcp_concat_*` deferred tools 出现——ToolSearch 按精确名查得、DeferExecuteTool 调用，共 50 个。B1/B3 底库仍是剪辑工艺与判断标准的来源；落地由 Concat 承担，不覆盖任何门禁。

### 6.1 开工自检（必做）
- ToolSearch 精确查 `mcp_concat_concat_version` 并执行一次：返回 concat ≥ 0.2.14 → 引擎就绪。
- 查不到 = 宿主未加载该 MCP → 标 blocked 报导演，不得静默降级 ffmpeg；降级 B3 ffmpeg-skill 须导演明示批准，偏差记入交接包。

### 6.2 标准流程
1. `project_create`（项目=文件夹，location 须已存在目录；`video` 参数定成片规格，如 1440×800 + rateNum 24/rateDen 1）或 `project_open` 续旧项目；
2. `media_import` 入候选 AV（绝对路径；同路径重导入是 no-op 且不回 createdId——重跑按 `timeline_read` 媒体仓 path 查 id）；
3. `timeline_read` 取真实 track/clip/media id——一律从响应取，不许猜；
4. 粗排 `clips_add_sequence`，精剪 `clip_trim`/`clips_split`/`clips_move`/`clip_speed`/`clip_transform`/`keyframe_set`；
5. 批量操作（全片刷效果、批量字幕等）必须走 `edit_apply` 的 `{"op":"batch",...}`：多命令=一个原子 undo 步；
6. 导出 `export_start` → `export_wait`（单 job 制，忙时拒；`export_cancel` 取消）；
7. `project_save` 写盘后才 `project_close`——未保存的编辑只在内存，项目文件夹零字节落盘。

### 6.3 数值与语义纪律
- 时间=timeline 秒；关键帧 `at`=clip 内 0~1 分数；transform 偏移=画面分数（非像素）。
- 数值越界钳位不拒绝；NaN/inf 拒绝；未知 id 多静默 no-op（且不记 undo 步）——id 必核对。
- `refused`=窗口同款文案，项目原样不动；改命令重发，别绕。
- `videoEffects`/`filters`/`masks` 等 patch 字段是整链替换；加效果先读现链再 append。
- `clip_speed` 保持素材量、拉长 timeline 时长（变速≠裁剪）；曲线走 edit_apply `setClipSpeedCurve`。
- headless 写权限默认限 home 目录；项目与导出产物路径须在允许根下（扩根须导演配 `CONCAT_MCP_ROOTS`）；window/headless 以 `concat.lock` 互斥，禁双开同一项目。

### 6.4 剪辑语言 → Concat 操作映射
| 本技能概念 | Concat 操作 |
|---|---|
| 粗排/顺序铺排 | `clips_add_sequence` |
| 切点、修 trim | `clip_trim`（edge+delta 秒）/ `clips_split`（播放头时刻）；合并走 edit_apply `mergeClips` |
| 变速、慢动作 | `clip_speed` / edit_apply `setClipSpeedCurve` |
| 转场（`transition_in`） | edit_apply `addTransitionClip` 或 `clip_update` patch `transitionIn` |
| 淡入淡出、黑场 | `clip_update` patch `fadeIn`/`fadeOut`（秒） |
| 标题、片头片尾卡 | `title_add` + `title_style_words` |
| 字幕 | `captions_add`（start/duration/text + 外观） |
| J/L cut、音视频分家 | edit_apply `detachAudio`/`reattachAudio`；电平 `clip_update` patch `volume`，人声隔离 `setClipVoice` |
| 效果、调色 | `effects_list` 查目录 → `effect_layer_add`（整片层）或 `clip_update` patch `videoEffects` |
| 关键帧运镜 | `keyframe_set`/`keyframe_clear`/`effect_key_set` + `clip_transform` |
| QC 抽帧 | `preview_frame`（按时刻抽帧，PNG 落盘或回内存） |
| EDL 实出口径核验 | `timeline_read`/`clips_bounds` 量起止时刻 |

### 6.5 与 EDL 交接包衔接
- 交接包必记：Concat 项目文件夹路径、`timeline_read` 快照（clip 顺序/起止时刻/变速/转场）、导出参数与成片路径。
- `assets/edl-template.md` 四字段不因 Concat 作废：`transition_motivation`/`cut_point_type` 等动机与切点判断仍写 EDL，Concat 侧实现按 §6.4 映射执行。
