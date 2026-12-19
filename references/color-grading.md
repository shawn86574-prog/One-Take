# 成片调色流程（Color Grading）

把 `references/color-card-atlas.md` 选定的主色卡与 Look Bible 落地为**可执行的成片调色**：跨 Clip 统一色调、参数化调色、LUT 应用与验收。处于剪辑完成之后、最终交付之前，与字幕、平台适配同属成片包装三件套。

## 1. 前置输入（缺一即 blocked）

- 主色卡编号（CC-01～CC-10）及其 Kelvin/对比/黑位/饱和/颗粒/肤色目标；
- Look Bible 的 hero frame（每场至少 1 张，含 show LUT 定义）；
- 成片 EDL 与已选 AV 清单。

## 2. 流程

1. **测量**：对每个 Clip 抽首/中/尾帧，用 `ffmpeg signalstats`（YUV 均值/峰值）或与 hero frame 做视觉对比，记录色温、曝光、饱和偏差。
2. **定参**：以 hero frame 为基准写全片统一参数组；单 Clip 只允许在容差内微调——曝光 ±0.3EV、色温 ±150K、饱和 ±5%。超差说明该 Clip 生成偏差过大，回 QC 重生成或换 take，不得用重调色硬救。
3. **执行**：按 §3 参数表调色；多 Clip 批量用同一参数组 + 逐 Clip 偏移记录。
4. **LUT（可选）**：把统一参数固化为 3D LUT（.cube），全片套用，LUT 文件入 `asset_versions`。
5. **A/B 验收**：调色前后相邻 Clip 交界抽帧对比，色调连续、无跳变。

## 3. ffmpeg 参数化调色对照表

| 目标 | 滤镜/参数 | 常用范围 |
|---|---|---|
| 色温偏移 | `colortemperature=temperature=<K>` | 5500K 基准 ±800K |
| 对比/饱和/亮度 | `eq=contrast=<c>:saturation=<s>:brightness=<b>` | contrast 0.9–1.3，saturation 0.9–1.2 |
| 高光/阴影 | `curves` 关键点 | 黑位抬升 ≤5%，高光压缩 ≤10% |
| 色调倾向 | `colorbalance=rs/gs/bs:rm/gm/bm:rh/gh/bh` | 每通道 ±0.15 以内 |
| 肤色保护 | 先 `colorbalance` 后整体校色，肤色矢量检查 | 肤色偏差不超过色卡目标 |
| LUT 应用 | `lut3d=file=<path>.cube` | — |

示例（统一冷调夜景）：

```bash
ffmpeg -i in.mp4 -vf "colortemperature=temperature=6200,eq=contrast=1.1:saturation=0.95,curves=all='0/0.02 0.5/0.5 1/0.98'" -c:a copy out.mp4
```

## 4. 验收清单（同步进 §8 交付门）

- [ ] 全片以同一主色卡为基准，同场未换卡；跨场偏移有色卡依据与数值；
- [ ] 相邻 Clip 交界色调连续，无可见跳变（交界前后各抽 1 帧对比）；
- [ ] 无过曝/死黑 clipping（`signalstats` 峰值检查）；
- [ ] 肤色在目标范围内，无偏色（绿/品）；
- [ ] 黑位、颗粒感与 Look Bible 一致；
- [ ] 调色参数组或 LUT 已存档并登记 `asset_versions`；
- [ ] 调色不改变画面内容（不裁切主体、不修复穿模——穿模回 QC，不属于调色职责）。

## 5. 边界

- 调色只处理色彩/曝光/质感，不处理构图与内容缺陷；
- 生成素材的结构性缺陷（多指、穿模、身份漂移）不得用调色掩盖，一律回 QC/Q1；
- HDR 项目另记色彩空间与元数据，导入说明随 EDL 交接包（`assets/edl-template.md` §5）。
