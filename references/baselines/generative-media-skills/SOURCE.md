# Source｜generative-media-skills（B1）

- **上游**：https://github.com/calesthio/generative-media-skills
- **许可证**：MIT（见本目录 `LICENSE`，Copyright (c) 2026 generative-media-skills contributors）
- **审计日期**：2026-12-06
- **审计 commit**：`8c85352d5d75d4dcbe58480bd138e37b9742bab1`
- **状态**：`VENDORED`（仅选定 `SKILL.md`，原样复制，未改动正文）

## 已本地化文件

选定 16 个生产 craft 包的 `SKILL.md`：

- `character-design-continuity`
- `performance-direction`
- `cinematic-shot-direction`
- `lighting-direction`
- `storyboard-previsualization`
- `production-design-direction`
- `precise-video-description`
- `asset-continuity-management`
- `generated-media-qa`
- `media-qc-delivery`
- `reference-media-analysis`
- `editing-montage`
- `sound-design-foley`
- `dialogue-editing-adr`
- `music-supervision-scoring`
- `audio-mixing-mastering`

## 未本地化

- 上游其余 137 个 skill 未复制，只按需回链查阅。
- 各包 `EVAL.md`、`scripts/`、`assets/` 未复制。
- 未执行上游任何脚本，未安装为可调用 Skill。

## 校验方法

在本目录执行 `git -C <clone> show <commit>:skills/production/<category>/<name>/SKILL.md` 可与本地文件逐字比对。每个文件已用 `diff` 与上游 clone 校验一致。
