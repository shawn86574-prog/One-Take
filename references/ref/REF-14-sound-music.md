# REF-14｜声音 / 音乐

> `ref_bundle: REF-14`　`baseline_bundle: B1 sound-design-foley + dialogue-editing-adr + music-supervision-scoring + audio-mixing-mastering + B8 earshot`

## 1. 必读顺序

1. `REF-00-common.md`。
2. `references/script-performance-annotation.md` §3、§5–§6（从情绪推语气/呼吸/停顿）。
3. `references/audio-direction.md` §3–§10（声音圣经、对白硬标准、证据包、停止条件）。
4. `references/music-and-silence.md` §1–§7（先读剧本、东方留白、Spotting/Silence Map、Cue Sheet）。
5. `references/minimax-h3/audio-and-dialogue.md` §3（口型与表演线索）。
6. `references/audio-direction.md` §7（H3 原生 vs 分轨后期）。
7. `references/h3-audio-stem-workflow.md`（H3 原声保留、逐条分离、换 BGM、A/V parity）。
8. `references/voice-reference-alignment.md`（两个以上参考声音的归一化、测量、主参考/权重、试音 A/B、EDL 对齐）。
9. `references/consistency-system.md` §2.4、§4、§6（Voice Bible、F0/共振峰容差、声音校准）。
10. `references/production-skill-baselines.md` §2（B1/B8 打底）。

## 2. 最小输入包

- `script/annotated_script.csv` 中每句的语气、呼吸、停顿、情绪曲线；语音必须引用 `line_id`。
- 锁定文本与 `text_rev`、角色 Voice Bible 与参考音哈希、画面/EDL、动作接触表、空间/场景色温与材质、音乐/音效许可、H3 原声。

## 3. 输出合同

- 每角色 Voice Bible：音高、音色、语速、咬字、口音、气声、笑/哭/喘息、惯用停顿；
- 逐句 TTS take、说话人、情绪方向、ASR 转写；
- 每句 `lip_offset_ms` 表 + 起音/中段/尾音三帧证据；
- 每场景一套空间 preset：混响时间、早期反射、距离、EQ、噪声底；
- Music Spotting Sheet、Silence Map、Cue Sheet（含进入/退出方式、前后静默时长、乐器、动态）；
- 对白/音乐/音效分轨与母版；LUFS/true peak/LRA；
- 同一角色跨镜头换 voice_id；F0 中位差 >1 半音、共振峰偏移 >5% 未处置；用“再抽一次”代替 Voice Bible；
- H3 原声 vs 加工版 A/B 结论；真人听审记录；
- `h3_original/<shot>.wav`、`vocals.wav`、`no_vocals.wav`、分离报告（模型、参数、artefact 听审）；
- `voice_bible` 与每镜 `consistency-contract.voices`：voice_id、F0 中位/范围、共振峰、语速、参考音哈希；
- 多参考对齐报告：`ref_id/来源/许可/sha256`、F0/共振峰/语速测量、主参考或权重、逐参考试音偏差、A/B 听审。

## 4. P0 / 验收门

- 没有读剧本/节拍表就选曲；全片音乐 wall-to-wall，没有静默段；
- 口型超 40ms 未处理；无口型证据；
- 同场景两条对白空间不一致（混响/频谱对不上）；
- 角色音色与设定冲突或跨句漂移；
- 用加工版替换更好的 H3 原声却无 A/B 证据；
- 多个参考声音直接平均，没有测量；逐句换 voice_id；参考无来源/许可/哈希；
- 缺 ASR、缺响度报告、无人听审却标“艺术通过”。

## 5. 停止条件

出现上述任一，声音状态记 `blocked`，不得进入最终混音和交付。

## 6. 禁止

- 逐句各自生成、各自套不同混响；
- 只交一条混好的成品，不交分轨；
- 用“史诗感/燃”代替具体音色与空间参数。
