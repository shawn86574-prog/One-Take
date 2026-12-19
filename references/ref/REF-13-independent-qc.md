# REF-13｜独立 QC

> `ref_bundle: REF-13`　`baseline_bundle: B1 generated-media-qa + media-qc-delivery`

## 1. 必读顺序

1. `REF-00-common.md`。
2. `references/qc-and-iteration.md`（逐镜、音频、技术检查）。
3. `references/audio-direction.md` §9（声音证据包）。
4. `references/editing-grammar.md` §5、§7（EDL 字段、全硬切/无淡入淡出的 P0）。
5. `references/music-and-silence.md` §6、§7（配乐留白与证据）。
4. `references/clip-continuity-and-generation.md` §6（交接卡复核）。
5. `references/production-skill-baselines.md` §2（B1 打底）。

## 2. 最小输入包

- 实际文件、时间码、任务记录、批准文本、哈希、许可、EDL、参数、生成者自审；不得只看结论。

## 3. 输出合同

- 逐句/逐镜/逐 cue 评分；P0 缺陷单；
- 技术 QC：解码、分辨率/帧率、响度/真峰、ASR、口型偏移、空间一致性；
- 独立 review：pass/fail/blocked；
- 明确哪些内容未实际查看/听审。

## 4. P0 / 验收门

- 任一 AC 未达；证据缺失；旧音频混入；来源不明；
- P0 未处置；selected AV 失效；交付不可播放；
- 独立审核人与生成者未分离；
- 音频流短于视频流，或 `|audio_duration - video_duration| > 1 帧`；
- 末尾出现非剧本要求的数字静音（0.5s 内 mean < -70dB）；
- 最终交付缺效能审计报告。

## 5. 禁止

- 修改生成者产物、EDL 或台账来“让检查通过”；
- 用抽帧缩略图代替完整目视；
- 把“技术通过”写成“艺术终审通过”。
