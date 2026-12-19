# REF-11｜关键帧 / 提示词

> `ref_bundle: REF-11`　`baseline_bundle: B1 precise-video-description + B4 modular-film-prompt-bible + reference-driven-video-prompting`

## 1. 必读顺序

1. `REF-00-common.md`。
2. `references/minimax-h3/mode-routing.md`（T2VA/I2VA/FL2VA/L2VA/Ref2VA）。
3. `references/minimax-h3/base-mode-format.md`、`ref2va-format.md`（三字段/六段）。
4. `references/minimax-h3/reference-manifest.md`（参考槽位与容量）。
5. `references/minimax-h3/audio-and-dialogue.md`（对白与口型线索）。
6. `references/shot-dramaturgy.md` §1–§5（镜头任务书、调度、信息增量）。
7. `references/production-skill-baselines.md` §2（B1/B4 打底）。
8. `references/spatial-inheritance-proof.md`（下一条 Clip 的入口坐标、轴线、道具与时间证明）。
9. `references/composition-language.md`（构图意图与提示词映射）。
10. `v2/visual/visual_language_plan.md`（REF-16 的镜头标签、光源方案、大胆组合关键帧清单）。

## 2. 最小输入包

- 批准镜头/动作节拍、表演与眼任务、空间/轴线、Clip Handoff Card、`asset_id@version` 与参考职责、H3 模式、锁定台词与 `text_rev`。

## 3. 输出合同

- 校验通过的 H3 提示词（三字段或六段）、标签与资产映射、保留/排除属性；
- 镜头语言标签已落进提示词与关键帧：焦段/高度/角度/运动/构图/焦点/光源；大胆组合先在关键帧验证；
- 入口重演区/主动作/尾部表演/计划结束状态；
- 参考清单：图片/视频/音频槽位、职责、哈希；
- 物品锁、武器锁；需要时 `vfx_weapon_manifestation`；
- 单镜验收点与句级补丁；
- i2v 关键帧已过静图微动预检（头发/衣摆/披风与背景分离、景深层次、遮挡、手部/武器完整、可动背景、运动空间），镜头卡标 `i2v_ready: true|false` 与失败项；
- 视线合同：`gaze_target / screen_direction / head_angle` 齐全，默认不看镜头；direct address 需镜头卡授权；出图后复核瞳孔落点。

## 4. P0 / 验收门

- 镜头无戏剧任务/信息增量，或可被静帧替代；
- 模式混用、未绑定 Subject、引用不存在图片；
- 动作过载、时间戳越界、台词未批准；
- 把白底三视图当首帧；把禁项堆成正向描述；
- 把武打示例当模板；武器后门未声明。

## 5. 禁止

- 未收到已选 AV 与实际出口就声称可正式衔接；
- 绕过生产管理自行提交；
- 用提示词掩盖资产门未过。
