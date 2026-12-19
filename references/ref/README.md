# REF 文件索引｜每个子 Agent 的独立必读包

> 用途：任务书不再只写“读某某文件”，而是直接指定 `ref_bundle: REF-xx`。每个 REF 文件是该岗位的最小必读包、输入合同、输出合同和 P0 门。

## 使用规则

1. 所有岗位先读 `REF-00-common.md`，再读自己的 REF。
2. 任务书必须写 `ref_bundle: REF-xx` 与 `baseline_bundle`（见 `../production-skill-baselines.md` §2）。
3. REF 文件是读取顺序与验收门，不替代原文；原文冲突时以 `SKILL.md` 和用户最新裁决为准。
4. 未读 REF 就开工，视为越权；产出只能是 `draft`，不得标 `verified`。

## 索引

| REF | 岗位 | 文件 |
|---|---|---|
| REF-00 | 通用底座（全员） | `REF-00-common.md` |
| REF-01 | 创作导演 | `REF-01-creative-director.md` |
| REF-02 | 编剧/节拍 | `REF-02-writer-beats.md` |
| REF-03 | 表演 | `REF-03-performance.md` |
| REF-04 | 摄影/灯光 | `REF-04-cinematography-lighting.md` |
| REF-05 | 分镜/动作 | `REF-05-storyboard-action.md` |
| REF-06 | 资产导演 | `REF-06-asset-director.md` |
| REF-07 | 人物/服装资产 | `REF-07-character-costume.md` |
| REF-08 | 场景资产 | `REF-08-scene-asset.md` |
| REF-09 | 道具资产 | `REF-09-prop-asset.md` |
| REF-10 | 连续性/场记 | `REF-10-continuity.md` |
| REF-11 | 关键帧/提示词 | `REF-11-keyframe-prompt.md` |
| REF-12 | 剪辑 | `REF-12-editing.md` |
| REF-13 | 独立 QC | `REF-13-independent-qc.md` |
| REF-14 | 声音/音乐 | `REF-14-sound-music.md` |
| REF-15 | 生产管理/效能 | `REF-15-production-efficiency.md` |
| REF-16 | 视觉语言设计（镜头/光源/构图） | `REF-16-visual-language-designer.md` |
| REF-17 | 前卫镜头语言与特色打光打底库（C01–C18 / L01–L18 / 12 组配方） | `REF-17-avant-garde-camera-lighting.md` |
| REF-18 | 动作采集 / 人物替换（RV2V / Recast / 换人） | `REF-18-action-character-replacement.md` |

## 关联参考（非岗位 REF 包）

| 文件 | 用途 | 挂载岗位 |
|---|---|---|
| `../screenwriting-corpus.md` | 剧本结构检索、借结构不抄台词、许可/哈希 | REF-02 |
| `../script-doctor.md` | 剧本五类体检，只出报告、不改 `text_rev` | REF-02、REF-13 |
| `../color-card-atlas.md` | 10 类美学色卡 → Look Bible / show LUT | REF-04、REF-16 |
| `../qc-and-iteration.md` §7 | 打斗专项自检 | REF-05、REF-13 |
| `../minimax-h3/character-replacement-rv2v.md` | 人物替换本机工作流、模型与参数 | REF-18 |
| `../minimax-h3/h3-ref-guide-en.txt` | H3 官方 Full-Reference 提示词规范全文 | REF-18、REF-11 |
| `../../assets/stage-ledger-template.json` | 阶段锁稿台账 | REF-01、REF-15 |
| `../../assets/corpus-index-template.csv` | 剧本库索引模板 | REF-02 |
| `../../assets/edl-template.md` §5 | 剪辑交接包（XML/EDL/媒体清单/色彩空间） | REF-12 |
