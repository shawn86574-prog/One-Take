# 一条过 · OneTake（AI Film Prompt Director）v2.28.0

> 案例看板：[docs/看板.html](docs/看板.html) ｜ 说明：[docs/一条过-OneTake-说明.md](docs/一条过-OneTake-说明.md)

通用 AI 电影导演 Skill + MiniMax H3 专属提示词编译器。支持创意访谈、小说/大纲转剧本、剧本结构检索与体检（钩子/六层人物/张力/反俗套）、阶段锁稿台账、剧本/表演/调度、多机位轴线/景别/镜头语言匹配、八种转场与六种运镜提示词、本地 C++ 灰模运动预演、人物/场景/道具资产圣经与来源分级、分镜、跨 Clip 尾态推理/重叠生成/剪辑接戏、参考素材语义映射、连续性、BGM/对白/音效规划、模型提示词适配、成片 QC、多 Agent 岗位交接与成片包装（字幕/调色/平台适配与 AIGC 标注）；针对 H3 加入 T2VA、I2VA、FL2VA、L2VA、Ref2VA 五类专属结构、标签和静态校验。

## Install

将整个 `ai-film-prompt-director` 文件夹复制到 Agent 支持的 Skills 目录，保持文件夹名与 frontmatter 中 `name` 一致。不同宿主（Codex、ORCA、自定义 Agent、其他工具）的发现和加载方式以各自文档为准。

## Structure

```text
ai-film-prompt-director/
├── SKILL.md
├── SOURCES.md
├── CHANGELOG.md
├── references/
│   ├── model-adaptation.md
│   ├── performance-mise-en-scene.md
│   ├── multicamera-language.md
│   ├── transition-and-camera-prompts.md # 八种转场 + 六种运镜提示词模板与组合矩阵
│   ├── cpp-motion-previs.md         # 本地 C++ 灰模运动预演：480 宽/12fps、P1 阶段、命令与交付
│   ├── clip-continuity-and-generation.md
│   ├── asset-direction.md
│   ├── character-sheet-and-personality.md
│   ├── production-skill-baselines.md
│   ├── screenwriting-corpus.md      # 剧本/方法书结构检索（只借结构）
│   ├── novel-to-script.md           # 小说/大纲转剧本：▲行语法、VO/OS、改编四刀
│   ├── script-doctor.md             # 基础五类 + 钩子/六层人物/张力/反俗套，只出报告
│   ├── color-card-atlas.md          # 10 类美学色卡 → Look Bible/show LUT
│   ├── color-grading.md             # 成片调色：跨 Clip 统一色调、ffmpeg 参数化调色/LUT
│   ├── subtitle-workflow.md         # 成片字幕：SRT/ASS 规范、双语、烧录/软字幕选型
│   ├── platform-delivery.md         # 平台适配：画幅重构图、平台规格、AIGC 标注合规、封面
│   ├── baselines/
│   │   ├── generative-media-skills/   # B1, MIT, 16 个 SKILL.md
│   │   ├── shuohao-skills/            # B2, Apache-2.0, 7 个 SKILL.md + references
│   │   ├── ffmpeg-skill/              # B3, MIT, SKILL.md
│   │   └── nolanx-ai/                 # B4, MIT, 20 个 SKILL.md
│   ├── agent-role-handoffs.md
│   ├── continuity-and-shot-planning.md
│   ├── audio-direction.md
│   ├── music-and-silence.md          # 配乐与留白
│   ├── qc-and-iteration.md
│   ├── efficiency-auditor.md
│   ├── workflow-benchmark-registry.md
│   ├── ref/                         # REF-00～REF-17 岗位必读包（REF-17 为前卫镜头/打光打底库）
│   ├── project-baselines/           # 项目能效基线与迭代记录
│   └── minimax-h3/
│       ├── mode-routing.md
│       ├── base-mode-format.md
│       ├── ref2va-format.md
│       ├── reference-manifest.md
│       ├── audio-and-dialogue.md
│       ├── local-runtime-and-author-video.md
│       ├── agent-host-integration.md
│       └── action-scene-direction.md
├── assets/
│   ├── action-beat-sheet-template.md
│   ├── clip-handoff-template.md
│   ├── corpus-index-template.csv    # 剧本库索引
│   ├── stage-ledger-template.json   # 阶段锁稿台账（含 asset_versions 资产版本登记）
│   ├── subtitle-template.srt        # 字幕模板
│   ├── efficiency-audit-template.md
│   ├── [general production templates]
│   └── h3-templates/
│       ├── t2va.txt
│       ├── i2va.txt
│       ├── fl2va.txt
│       ├── l2va.txt
│       ├── ref2va.txt
│       ├── ref2va-yangerdan-example.md
│       └── action-block-library.md
├── scripts/
│   └── validate_h3_prompt.py
└── evals/
    ├── test-cases.md
    ├── h3-test-cases.md
    └── fixtures/
        ├── t2va.txt
        ├── i2va.txt
        ├── fl2va.txt
        ├── l2va.txt
        └── yangerdan-ref2va-15s.txt
```

## H3 fight / action scene quick use

For combat, chase or action-sports scenes, let the Skill classify “what to shoot × what to deliver”, build an action beat sheet, retrieve or adapt a local shot block, and verify attack/defense/contact/result and handoff states. Starter blocks are original B-level drafts, not render-verified results.

## H3 quick use

1. Tell the Skill which H3 workflow/mode you are using, or provide input assets and let it route the mode.
2. If references are supplied, distinguish actual keyframes from identity/style/motion/audio references.
3. Provide the ComfyUI workflow JSON when node-level input order/ports matter. Without it, the manifest is marked provisional.
4. Generate the final prompt in the exact H3 mode-specific structure.
5. Validate the prompt statically:

```bash
python scripts/validate_h3_prompt.py evals/fixtures/t2va.txt --mode t2va --duration 4
python scripts/validate_h3_prompt.py evals/fixtures/i2va.txt --mode i2va --duration 4
python scripts/validate_h3_prompt.py evals/fixtures/fl2va.txt --mode fl2va --duration 5
python scripts/validate_h3_prompt.py evals/fixtures/l2va.txt --mode l2va --duration 5
python scripts/validate_h3_prompt.py evals/fixtures/yangerdan-ref2va-15s.txt --mode ref2va --duration 15
```

Validation checks formatting, field/section order, shot numbering/timestamps and Ref2VA label/retention consistency. It does not prove render quality.

## Example invocation

- “这是两张 H3 参考图：第一张是实际首帧，第二张只控制角色身份。按 Ref2VA 生成 15 秒一镜到底提示词。”
- “这是我的 ComfyUI workflow JSON。先解析参考输入端口，再生成 H3 Ref2VA prompt。”
- “这是一个带日语对白和原创 BGM 的 15 秒 H3 短片，先追问缺项，再输出提示词和声音设计。”

## Sources, attribution and originality

- 来源清单、许可证、commit pin 与「取什么/不取什么」见 [SOURCES.md](SOURCES.md) 和 `references/production-skill-baselines.md`。
- 已 vendored 4 个上游、44 个 skill 包：B1 generative-media-skills（MIT，16）、B2 shuohao-skills（Apache-2.0，7）、B3 ffmpeg-skill（MIT，1）、B4 nolanx-ai（MIT，20）；LICENSE/NOTICE 与来源声明保留在各自目录。
- **全量目录占比（2026-12-08 审计）**：vendored 正文 11,933 行 / 88 文件，占 **69.6%**；本 Skill 原创正文 5,215 行 / 56 文件，占 **30.4%**（按字节为 68.0% / 32.0%）。
- **执行层**：`SKILL.md`、自研 REF、模板与评测共 4,834 行，均为自行撰写；与 vendored 正文的 10-gram 重合率为 **0.102%**。概念层面约 45% 的通用影视工艺受上游启发，H3 本地编译、A2 网关、效能审计、P0/基线迭代等为本地新增。
- 「原创」指文字表达与本地规则为自行撰写，不等于通用工艺概念均为首创。只登记链接的 `LINK_ONLY`/`DO_NOT_USE` 来源不计入上述比例。

## Important boundaries

- H3 mode syntax is not a universal format for other video models.
- The prompt-writing rules are portable text knowledge; they do not install H3 weights, ComfyUI nodes, call APIs or create a generation job.
- Official H3 Context-IR is not included in the open-source release. The Skill's local production manifest is not the official Context-IR.
- The user-supplied Bilibili page was inspected, but its subtitle/pinned source package did not load. The creator's proprietary “仿生流” details are deliberately not guessed. Supply the pinned archive or transcript for a source-faithful follow-up extension.
