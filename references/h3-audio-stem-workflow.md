# H3 原声保留与人声/环境声分离

> 目标：保留 H3 生成的对白与环境声，去掉不满意的音效/BGM，换上用户指定的 BGM。
> 原则：H3 原声是主素材，不是废料；先按条分离，再上时间线，不要拿最终混音去分离。

## 1. 先判断 H3 原声属于哪种

| 情况 | H3 原声内容 | 处理 |
|---|---|---|
| A | 人声 + 环境声，无音乐 | 最理想：Demucs 分 `vocals` / `no_vocals`，保留人声，环境声按需保留，换新 BGM |
| B | 人声 + 环境声 + 已烘焙音乐 | 分离只能减弱音乐，不能完美去掉；优先重生成“无音乐”音轨，或接受残留 |
| C | 只有环境声，人声不可用 | 环境声保留，人声改 TTS；不要假装 H3 人声可用 |

先抽一条 H3 原声听审，确认是 A/B/C，再决定后续。不得默认按 A 处理。

## 2. 工作流位置

```text
H3 出片（带音轨）
→ 每条 take 抽出 h3_original.wav（不覆盖、不改名）
→ 逐条分离 vocals / no_vocals
→ 按 EDL 把 stems 放回时间线
→ 人声 + 环境声 + 新 BGM 混音
→ ASR/口型/响度/A-V parity/听审
```

关键：**逐条分离**，不要对最终混音分离。逐条分离能保住每条的口型对齐，避免转场处把前后两条的人声/环境声糊在一起。

## 3. 抽原声

```bash
ffmpeg -i video/raw/EXP01b_single16.mp4 -vn -ac 2 -ar 48000 \
  audio/h3_original/SH01.wav
```

每条 take 都保留：`h3_original/SH01.wav`、`SH02.wav`、`SH03.wav`。台账写 `asset_id / take / sha256 / duration`。

## 4. 分离

```bash
python3 -m pip install -U demucs
demucs --two-stems=vocals -n htdemucs_ft \
  -o audio/stems audio/h3_original/SH01.wav
```

输出：

```text
audio/stems/htdemucs_ft/SH01/vocals.wav      # 人声
audio/stems/htdemucs_ft/SH01/no_vocals.wav   # 环境声/音效/残留音乐
```

说明：
- Demucs 分的是“人声 vs 非人声”，不是“环境声 vs 音乐”。情况 A 可直接用；情况 B 的 `no_vocals` 里仍有音乐。
- 需要更强人声分离可用 UVR/audio-separator 的 vocals 模型；需要去音乐可用 MDX/UVR 的 music 模型，但都会有残留。
- 分离后必须听审：金属感、水下感、呼吸被削、齿音过重，任一明显即退回或换模型。

## 5. 放回时间线

按 EDL 的 `rec_in/rec_out` 放置每条 `vocals` 与 `no_vocals`；同一镜的 stems 必须同源、同长、同起点。

- 人声：以 `vocals` 为主；若 `vocals` 削掉了呼吸，可从 `no_vocals` 借极低电平补气口。
- 环境声：`no_vocals` 保留 0.2–0.4 增益；不要与后期合成的 city/passcar/door 叠加，否则双份环境声。
- 转场：环境声在切点做 6–12 帧 crossfade；人声不 crossfade，按 EDL 硬切。

## 6. 换 BGM

```bash
ffmpeg -i video.mp4 -i voice.wav -i ambience.wav -i bgm.wav -filter_complex "
[2:a]volume=0.32,afade=t=in:st=0:d=0.6,afade=t=out:st=9.0:d=1.125[bgm];
[bgm][0:a]sidechaincompress=threshold=0.03:ratio=4:attack=20:release=300[bgmd];
[0:a][1:a]amix=inputs=2:duration=longest:normalize=0[va];
[va][bgmd]amix=inputs=2:duration=longest:normalize=0,
apad=whole_dur=10.125,atrim=0:10.125,
loudnorm=I=-16:TP=-1.5:LRA=11[aout]
" -map 0:v -map "[aout]" -c:v copy -c:a aac -b:a 192k out.mp4
```

- `sidechaincompress` 的主输入是 BGM，侧链是人声；人声一响，BGM 自动让位。
- 新 BGM 的进入/退出按 `music-and-silence.md` 的 Spotting/Silence Map；不要 wall-to-wall。
- 混完必须跑 A/V parity：`|audio_duration - video_duration| <= 1 帧`。

## 7. 验收

- ASR 对账：五句台词齐全，说话人正确；
- 口型：`lip_offset_ms` ≤ 40ms，附三帧证据；
- 环境声：切点无断裂、无双重环境声、无分离金属感；
- BGM：人声不被压、结尾有留白、淡出完整；
- 技术：LUFS/true peak/LRA、完整解码、A/V parity；
- 听审：真人确认“H3 原声保留”与“新 BGM 更好”，不能只拿指标代替听感。

## 8. P0

- 已有 H3 原声却直接用 TTS 覆盖；
- 对最终混音做分离，而不是逐条分离；
- H3 环境声与后期合成 city/passcar/door 叠加；
- 分离后不做 ASR/听审就宣称“人声干净”；
- 情况 B 仍宣称“BGM 已完全去除”；
- 混音导出不查 A/V parity。
