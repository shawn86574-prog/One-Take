# REF-10｜连续性 / 场记

> `ref_bundle: REF-10`　`baseline_bundle: B4 continuity-editing-axis-match + long-form-continuity-bible`

## 1. 必读顺序

1. `REF-00-common.md`。
2. `references/clip-continuity-and-generation.md` §2–§6（实际出口、三态、交接卡）。
3. `references/spatial-inheritance-proof.md` §1–§7（坐标、五项证明、冲突处理）。
4. `references/performance-mise-en-scene.md` §4、§6（空间与跨 Clip）。
5. `references/multicamera-language.md`（轴线、正反打）。
6. `references/consistency-system.md` §2.2.1、§4、§7（长片服装状态/战损、跨 Clip 容差与 G5）。
7. `references/production-skill-baselines.md` §2（B4 打底）。

## 2. 最小输入包

- 已选 AV 与实际 EDL 出口、资产 `ID@version`、动作节拍、首尾状态、轴线/站位、道具状态。

## 3. 输出合同

- 逐镜 `shot_id→asset_id@version→AV_ID/槽位→保留/排除→首尾状态`；
- Clip Handoff Card，区分 `media_tail_out / planned_exit_frame / edl_exit_state`；
- G5 跨 Clip 统一性测量：相邻镜头服装/肤色 ΔE00、直方图相关、黑位/WB、F0/共振峰；
- 服装状态连续性：`state / damage_map / transition_from` 与上一镜、剧情时间、战斗结果对账；战损只增不减，换装/清洗有切点；
- 缺陷单：时间码、截图、根因、修复建议；
- AV 或 EDL 出口改变后，下游卡标 `stale`。

## 4. P0 / 验收门

- 没有 ΔE00/直方图/声音测量就宣称“统一”；服装结构或画质断裂未处置；
- 服装状态倒退/自愈、无故换新衣，或战损位置跨镜漂移；
- 越轴无桥；视线/站位/道具状态跳变；
- 多人/多刀/服装互换/伤疤漂移；
- 用计划尾态冒充实际出口；
- 下游未标 stale 就继续生成。

## 5. 禁止

- 等最终 QC 才第一次检查连续性；
- 只看结论不看实际帧；
- 用快切掩盖连续性缺陷。
