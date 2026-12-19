# EDL 模板｜带转场与切点证据

> 用法：每个成片/粗剪一条。非 `cut` 转场必须写动机；全片只有硬切要写理由。规则见 `references/editing-grammar.md`。

## 1. 必填字段

```text
shot_id:
src_in / src_out:
rec_in / rec_out:
duration_frames:
transition_in: cut | fade_in | fade_out | dissolve | fade_black | fade_white | match | j_cut | l_cut | smash | whip | title
transition_duration_frames:
transition_motivation:
audio_lead_frames / audio_lag_frames:
cut_point_type: action | eyeline | dialogue | sound | graphic | reaction | insert
replace_pending:
notes:
```

## 2. 整片结构检查

```text
冷开场（钩子/静默）：
建立：
升级：
呼吸（静默/放慢）：
高潮：
标题/收尾：
是否全片只有硬切；若是，理由：
片头是否有淡入/黑场：
片尾是否有淡出/黑场/标题：
```

## 3. 示例（《街头反转》三镜重剪）

| shot | rec_in–out | transition_in | 帧数 | 动机 | cut_point_type |
|---|---|---|---|---|---|
| SH01 | 0.000–3.417 | fade_in（黑场入） | 12 | 开场从黑进入，先给人物关系 | dialogue |
| SH02 | 3.417–6.042 | l_cut（林少笑声尾延续 6 帧） | 6 | 声音先过门，画面再切到车门 | action |
| SH02b | 6.042–6.583 | reaction | 0 | 陈总抬眼，接住林少的挑衅 | eyeline |
| SH03 | 6.583–10.125 | match（陈总上车动作匹配） | 0 | 动作连续，压缩上车过程 | action |
| 片尾 | 10.125 | fade_out（黑场） | 18 | 情绪落地，进标题 | — |

```text
全片只有硬切？否。
片头：fade_in 12 帧。
片尾：fade_out 18 帧 + 标题。
呼吸段：SH02 车门开启前留 0.5 秒环境声，无音乐。
```

## 4. 剪辑自检

- 每个非 `cut` 转场有 `transition_motivation`；
- 每个切点有 `cut_point_type`；
- 片头/片尾有淡入/淡出/黑场/标题中的至少一种；
- 全硬切有明确理由；
- 转场没有掩盖未登记的生成缺陷；
- 至少一个呼吸/静默段，见 `references/music-and-silence.md`。

## 5. 剪辑交接包（移交达芬奇/后期）

除本表外，必须交付以下文件；缺任一项，剪辑不得开工：

- `edit-handoff/sequence.xml`（FCP7 XML 或 FCPXML）与 `.edl`（CMX3600，含 reel、源时间码、记录时间码）；
- `edit-handoff/media-manifest.csv`：clip 名、源路径、`shot_id`、`take_id`、时长、帧率、分辨率、色彩空间、音频通道、`sha256`；
- `edit-handoff/project-settings.md`：时间线帧率、分辨率、像素宽高比、色彩管理（DaVinci YRGB / ACES / Rec.709）、HDR 标记、音频采样率；
- `edit-handoff/luts/`：show LUT 与转换 LUT，标 `.cube` 名称、版本与适用素材；
- `edit-handoff/audio/`：对白/BGM/SFX/环境分轨，48kHz/24bit，标响度与起始时间码；
- `edit-handoff/README.md`：导入步骤、离线媒体重链、已知偏移、`replace_pending` 清单。

导入检查：XML 进达芬奇后核对 clip 数、总时长、帧率、音频同步、LUT 是否生效；离线媒体按 manifest 重链；`replace_pending` 必须在时间线显式标记。禁止只交一条成片 MP4 就让剪辑自行对齐。
