# REF-04｜摄影 / 灯光

> `ref_bundle: REF-04`　`baseline_bundle: B1 cinematic-shot-direction + lighting-direction + B4 shot-size-and-angle-language + lighting-continuity-design`

## 1. 必读顺序

1. `REF-00-common.md`。
2. `references/script-performance-annotation.md` §3–§4（从情绪推景别/角度/机位/运动）。
3. `references/composition-language.md` §1–§8（构图四问、工具、东方构图、焦段与信息）。
4. `references/multicamera-language.md`（轴线、正反打、景别匹配）。
5. `references/camera-language-atlas.md`（焦段/高度/角度/运动/构图标签、组合→含义、每场 ≥3 装置）。
6. `references/lighting-design.md`（五问、冷峻疏离配方、光源组合→情绪、连续性）。
7. `references/performance-mise-en-scene.md` §4（空间演算与跨 Clip 失忆）。
8. `references/asset-direction.md` §3.1、§3.3（光线系统、场景色温统一）。
9. `references/production-skill-baselines.md` §2（B1/B4 打底）。

## 2. 最小输入包

- `script/annotated_script.csv` 中每句的情绪、停顿、呼吸、反应；机位必须引用 `line_id`。
- 场景空间图/轴线、机位动机、时间/天气、`scene_color_bible`（基准 Kelvin/白平衡/光比）、资产版本。

## 3. 输出合同

- 每镜：景别、角度、机位侧、轴线、镜头运动、焦段/景深；
- 镜头语言标签：`LENS_* / HEIGHT_* / ANGLE_* / MOVE_* / COMP_* / FOCUS_*`，并写语言动机；每场 ≥3 种装置、同一组合 ≤40%；
- 光线：`lighting_id`、主光方向、光比、色温（Kelvin）、practical source、前景压暗档位、暗部保留；
- 多机位：`camera_id / axis_id / paired_camera_id`，正反打同轴与视线高度；
- 色温与 `scene_color_bible` 的偏差值及理由。

## 4. P0 / 验收门

- 无动机越轴；正反打不同轴；景别/透视/运动不匹配；
- 全片只有慢推/过肩/焦点远到近；镜头标签没有动机；大胆组合未在关键帧验证就进 H3；
- 光源平、无来源、前景与主体同亮；冷主题给满画面暖平光；
- 同项目场景色温随机漂移；人物偏冷/场景偏暖的割裂；
- 光源无理由跳向、复制地标、改变空间结构。

## 5. 禁止

- 用“电影感”代替具体光位与色温；
- 为单镜好看破坏全片色温与轴线；
- 把概念氛围图当作可拍平面图。
