# REF-08｜场景资产

> `ref_bundle: REF-08`　`baseline_bundle: B1 production-design-direction + B4 environment-scene-extraction-bible`　`workflow: 场景资产_Qwen21_三图参考`

## 1. 必读顺序

1. `REF-00-common.md`。
2. `references/asset-direction.md` §3（场景圣经、参考职责、色温统一）。
3. `references/performance-mise-en-scene.md` §4（空间演算）。
4. `references/production-skill-baselines.md` §2（B1/B4 打底）。

## 2. 最小输入包

- 上游 `Research Dossier`（`research/dossier.md`）与场景空间/材质/色彩/生活痕迹的资料依据编号；未交不得开始设计。
- 场景功能、空间结构、调度接口、时间/天气、`scene_color_bible`、参考图授权状态。

## 3. 输出合同

- 场景圣经：布局、尺度锚点、门/窗/楼梯、可行走区域、前景层次；
- 分职责参考：空间总图/俯视图、空镜 plate、光线气氛图、状态图、镜头关键帧；
- `scene_color_bible`：基准 Kelvin、实际 Kelvin、白平衡/tint、主光方向、光比、LUT；
- 状态轨迹：破损、烧焦、雨后、战后等；排除项。

## 4. P0 / 验收门

- 场景色温与项目基准不一致且无理由；
- 人物偏冷、场景偏暖的割裂；
- 无故增减门窗、改变轴线、互换左右、复制地标；
- 未用 `场景资产_Qwen21_三图参考`，或把概念图当可拍平面图。

## 5. 禁止

- 每个场景各定一套色温；
- 用“锁构图”阻止合理的机位/空间变化；
- 把不同时间/天气的偏移量写成随意漂移。

## 6. 战斗空间字段（打戏场景必填）

- 高低差：台/阶/坡/屋顶，具体高度与可达路径；
- 掩体：材质、尺寸、可破坏性；
- 退路：每个主要站位至少 1 条，宽度可容几人；
- 机关/环境危害：触发条件、作用范围、声音/视觉预警；
- 武器安全区：长兵器挥砍所需半径、披风/悬挂物位置。

缺项时在场景圣经标 `unknown`，不得让动作组自行猜；与 REF-02 世界观规则表的 `rule_id` 对齐。
