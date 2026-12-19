# H3 Audio & Dialogue｜原生音画提示规范

H3's video output includes native stereo audio, but prompts should still distinguish sound layers semantically. Native audio generation is not equivalent to separately downloadable stems or guaranteed studio-quality mixing.

## 1. Three audio locations

| Content | Where it belongs in H3 prompt |
|---|---|
| Dialogue, singing, speech performance | `detailed_description` / `integrated_multimodal_description` inside the relevant shot |
| Diegetic music heard by characters (radio, phone, instrument played in scene) | inside the relevant shot description |
| Ambience, physical action sounds, non-verbal human sounds | `overall_soundscape` |
| Non-diegetic score heard only by the audience | `non_diegetic_music` |
| Voice-timbre reference | label `<Audio N>` in Ref2VA; cite in the relevant speaker/shot definition |

## 2. Speaker ID system

Assign speaker IDs in order of first vocal event, not in order of visual appearance. Reuse the same ID across all shots. Silent characters do not get speaker IDs. If two established speakers speak together, compound IDs may be used, e.g. `(S1,S2)`.

Speaker profile outside dialogue tag:

`The middle-aged guard with a low, dry, slightly breathy Mandarin voice (S1) says in a restrained tone: <d>[Chinese] 站住。</d>`

The `<d>` tag contains only language tag and exact spoken/lyric content. Preserve original wording/punctuation. Do not put emotion notes, speaker names, camera instructions or narration inside the tag.

## 3. Performance and lip-sync cues

Outside `<d>`, specify only useful cues: target listener, intent, emotional progression, speaking rate, pauses, emphasis, breath, sighs, laughter, shouts or whispering. Match dialogue length to the actual shot duration. If the line cannot fit naturally, extend the shot, reduce dialogue or split the scene; never silently accelerate speech beyond intelligibility.

Voiceover must use the exact expression `says in an off-screen voiceover`; immediately say the corresponding on-screen character's lips remain closed. If the same line crosses a cut, use `<scenetrans>` at both connection points and state the continuity. Use `<cutoff>` only when speech is intentionally cut off at the end.

## 4. BGM / non-diegetic music

Describe:
- instrument/timbre and arrangement;
- tempo/speed feel and rhythmic pattern;
- structure over time: start, build, accent, drop, climax, tail/fade;
- where music must yield to dialogue or signature SFX.

Avoid “epic, emotional, cinematic” alone. Example: “Low bowed strings sustain a slow pulse, joined by muted frame drums; the rhythm accelerates into a dense orchestral hit at the ground impact, then drops to a single low drone and decays.”

If the user explicitly requests no music, set `non_diegetic_music: N/A` or the Ref2VA equivalent. Do not infer BGM merely because a video should feel cinematic.

## 5. Soundscape and Foley

`overall_soundscape` summarizes continuous/recurring atmosphere and physical/non-verbal sound: weather, room tone, footsteps, fabric, weapon handling, impacts, debris, breath, crowd, machinery. Do not duplicate complete dialogue or diegetic music. Keep it in one continuous paragraph of 1–4 concise English sentences when appropriate.

Place one-off sound events at the actual visual trigger in the shot description when exact synchronization matters (blade contacts stone, cup lands, glass breaks). The global soundscape can then summarize the corresponding sonic texture without repeating all event wording.

## 6. Mix hierarchy

Even when H3 generates a single stereo mix, plan a hierarchy:
1. intelligible dialogue and intentional vocal performance;
2. story-critical impact/foley;
3. ambience;
4. score.

State where BGM dips under dialogue, where a signature impact momentarily dominates, and whether the ending holds reverb or decays to ambience. Avoid asking every sound to peak at once.

## 7. External audio post

If the user needs isolated stems, exact loudness, perfect dialogue transcription, multiple language versions, frame-accurate lip sync or edit-ready audio files, treat those as post-production tasks unless the chosen endpoint explicitly supports them. Provide a separate cue sheet and external audio-generation/TTS prompts.

## 8. 只生成对白 / 指定混响 / 指定 BGM

H3 原生音频是一路立体声混音，不是分轨。提示词能做的是**语义约束**，不是混音台。

### 8.1 只生成对白，不要 BGM/SFX

- `non_diegetic_music: N/A`；
- `overall_soundscape` 只写环境底噪、衣料、呼吸，并明确 `no music, no score, no added sound effects, no whooshes, no impacts`；
- 镜头描述里不出现音乐/音效词；
- H3 没有独立的 SFX 开关，遵守度不保证，必须抽条验证。

```text
non_diegetic_music: N/A
overall_soundscape: Quiet street room tone, close-mic dialogue, faint distant traffic, clothing movement. No music, no score, no added sound effects, no whooshes, no impacts.
```

### 8.2 指定混响/空间

写空间材质、体积、距离、早期反射、尾巴长度；不要写插件参数。

```text
overall_soundscape: Small tiled alley, close-mic dialogue with a short slap echo around 0.5s, distant traffic, light wind. No music.
```

H3 不是卷积混响器，不能给 RT60/干湿比；精确混响放后期。

### 8.3 指定 BGM

只写 `non_diegetic_music`：乐器、编制、速度、结构、在何处让位对白。

```text
non_diegetic_music: Low bowed cello sustained pulse at a slow tempo, no percussion; enters at 0.5s, dips under dialogue, single low drone at the end and decays.
```

不能指定 LUFS/真峰/分轨；精确 BGM 放后期。

### 8.4 验证矩阵

- 3 条镜头 × 3 seeds × 两种写法（`N/A` vs 省略）；
- 指标：非对白段音乐能量、SFX 起始数、ASR 完整度、听审；
- 只有连续两轮稳定，才把“只对白”写法列为可用。

### 8.5 P0

- 把 `no music` 写进正向描述却不设 `non_diegetic_music: N/A`；
- 宣称 H3 保证无 SFX/无 BGM；
- 把画内音乐（收音机/手机/乐器）写进 `non_diegetic_music`；
- 要求 H3 直接给分轨或精确 LUFS。
