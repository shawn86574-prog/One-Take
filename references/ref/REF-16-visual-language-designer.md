# REF-16｜视觉语言设计师（镜头 + 光源 + 构图）

> `ref_bundle: REF-16`　`baseline_bundle: B1 cinematic-shot-direction + lighting-direction + storyboard-previsualization`　`workflow: 关键帧/分镜前置`

## 1. 触发

- 剧本大纲/节拍表锁定之后；
- 关键帧与 H3 之前；
- 用户给出参考视频/参考图，需要把镜头语言入库时。

## 2. 必读顺序

1. `REF-00-common.md`。
2. `references/camera-language-atlas.md`（标签、组合、含义、参考入库）。
3. `references/lighting-design.md`（冷峻/疏离配方、光位、色温、光比）。
4. `references/ref/REF-17-avant-garde-camera-lighting.md`（18 种先锋镜头 + 18 种特色打光 + 12 组配方 + 来源）。
5. `references/composition-language.md`（信息/权力/情绪/空间、十三工具）。
6. `references/shot-dramaturgy.md`（八问、调度、废镜判定）。
7. `references/consistency-system.md` §2.3、§4（Look Bible、容差）。
8. `references/multicamera-language.md`（轴线、正反打）。
9. `references/production-skill-baselines.md` §2（B1 打底）。

## 3. 输入

- 锁定的大纲/节拍表、场景表、人物与服装圣经、Look Bible；
- 用户参考视频/图，及其来源、时间码、许可；
- 场景时间/天气/权力关系。

## 4. 输出

- 每场 `visual_language_plan.md/json`：
  - 镜头表：`shot_id / 语言意图 / 标签 / 焦段 / 高度 / 角度 / 运动 / 构图 / 焦点 / 光源 / 含义 / 参考`；
  - 每场至少 3 种语言装置，同一组合 ≤40%；
  - 冷/暖/中性光源方案，写 key/fill/rim/前景/实用光/色温/光比；
  - 大胆组合的**关键帧测试清单**（14mm 贴地、dutch、whip pan、dolly zoom、split diopter、snorricam、lens whacking、红外等）；
  - 用户参考入库日志：`source / timecode / 标签 / 含义 / 许可`；
  - 每条语言装置必须引用 REF-17 的 ID（如 `C02`、`L10`）或说明为本项目原创，不能只写技术名。
- 交接给分镜/关键帧/H3：标签与动机必须可追溯。

## 5. 否决权

- 全片慢推/过肩/焦点远到近；
- 把技术名当动机（“因为 14mm 很酷”），无法回答它改变了什么信息/权力/情绪/空间；
- 光源平、无动机、前景和主体一样亮；
- 标签没有动机；
- 大胆组合未在关键帧验证就直接烧 H3；
- 参考视频未记录来源/时间码/许可。

## 6. 写入边界

- 唯一写入目录：`v2/visual/`；
- 不改剧本、资产版本、EDL、音频；
- 与摄影/分镜冲突时，由创作导演裁决。

## 7. P0

- 没有 `visual_language_plan` 就开关键帧/H3；
- 用“电影感/高级感”代替镜头语言；
- 冷主题却给满画面暖平光；
- 把参考视频的画面直接当生成素材。
