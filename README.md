# 一条过 · OneTake（AI Film Prompt Director）v2.28.4

**一句话，出一部片。** 你只要说清想要什么——口播、动漫、短剧、MV、广告、打戏、剑戟、科幻——这条 SKILL 就把这一句话变成可拍、可生成、可验收的成片流程：资产、剧本、表演、分镜、提示词、白模预演、生成调度、QC、剪辑、字幕调色包装、效能审计，一条流水线跑完，人只在关键节点拍板。

> 名字取自片场术语 **over in one take**：首过、少返工、能无人值守交付。
> 案例看板：[docs/看板.html](docs/看板.html) ｜ 完整说明：[docs/一条过-OneTake-说明.md](docs/一条过-OneTake-说明.md)

## 已生成过的类型（11 部真实案例）

| 类型 | 案例 | 成片 | 最初的一句话 |
|---|---|---|---|
| 真人 MV | 《灌篮高手》ED 真人版 | 92.6s | 复刻「捕捉闪耀的瞬间」MV，把原动漫改成完全真人版，配乐原封不动 |
| 真人 MV | 《废土坦克少年》 | 90s | 末日废土、三个开坦克的少年、热血摇滚、约 90 秒 |
| 古装武侠 | 《擂台决》 | 60.0s | 武林婚选会三方夺婿，擂台一决胜负，60 秒 |
| 日式剑戟 | 《最后一剑》 | 214s | 师徒雪夜对决，五幕，210 秒左右，用参考生视频 |
| 都市短剧 | 《街头反转》 | 10.1s | 街头反转：靠符号撑场面的人羞辱寒酸者，对方才是车主 |
| 3D 卡通 | 迪士尼风格《骤停火力》 | 28.7s | 迪士尼风格短片，用诺兰式时间停滞拍动物雇佣兵 |
| 动画短片 | 《叶公好龙》卡通版 | 52.8s | 采集这部短片中的人物资产，做一个成语「叶公好龙」的卡通版 |
| 动画 | 《全金属狂潮》短篇《迷途的老犬》（详见下方专页） | 587s（9:47） | 制作全金属狂潮短篇《迷途的老犬》，10 分钟左右，人声用动画版 |
| 科幻恐怖 | 《咕噜》 | 62s | 宇航员在盐原捡到萌系外星生物，翻成寄生吃人 |
| 人物替换 | 《宗门新功法》浪客剑心版 | 34.1s | 换成剑心一行人，原舞蹈动作和走位保留 |
| 口播 / 数字人 · 广告 / TVC · 实验影像 | 流程已内置，待补案例 | — | 欢迎用这三类交作业 |

## 案例图（图下标注一句话指令与成片时长）

![案例拼接图 1](docs/cases/case-sheet-1.jpg)
![案例拼接图 2](docs/cases/case-sheet-2.jpg)
![案例拼接图 3](docs/cases/case-sheet-3.jpg)

## 单独一页：《全金属狂潮》短篇《迷途的老犬》

**目前唯一一例「一句话出一部十分钟动画片」。**

> 你当时的一句话：制作全金属狂潮，短篇集，迷途的老犬……根据这部短篇制作一篇 10 分钟左右的短篇动画。人声使用动画版的人声。

![全金属狂潮《迷途的老犬》](docs/cases/fmp-film.jpg)

| 交付项 | 实测 |
|---|---|
| 成片 | 587.458s（9 分 47.46 秒）＝ 片头 5.0s + 97 镜正片 568.458s + 片尾 14.0s |
| 规格 | 1920×1080 / 24fps CFR / H.264 / 14,099 帧 |
| 镜头与台词 | 97 镜全部生成成功（97/97）；167 句对白，171 段克隆与原创声线 |
| 字幕 | 中日双语硬字幕 167 条（日文上标 + 中文大字），另附外挂 SRT/ASS |
| 声音 | AAC 192k / 48kHz；两遍 loudnorm 后 −16.1 LUFS、TP −1.1 dBFS |
| 资产 | 17 张设定与场景 + 97 张首帧 + 180.2s 关键段灰模预演 |
| 合规 | 非商用同人二创，片头/片尾/右上角水印全程标注 AIGC |
| 制作 | 无人值守，14.53 小时完成全流程（含 4 次机器硬重启） |

**为什么单独拿出来说**

- 它把这条 SKILL 的交付尺度从 10–90 秒拉到了 10 分钟：97 个镜头、167 句台词、双语字幕、9 段原创配乐，不是一条长镜头凑出来的。
- 跨镜一致性靠资产与首帧体系撑住，不是靠运气的单次生成；97 镜一次全过，没有整批返工。
- 全流程无人值守，人只在开头发了一句话、关键节点拍了几次板；中途机器硬重启 4 次，靠台账恢复继续跑完。
- 它也暴露了长片真正的成本结构：约 54% 的时间在 H3 批处理，其余在配音返工与关键帧重拍——这些数字已回写进效能审计。

## 致谢

**Tony Wang** —— 提出隔离触发词「OT」。这条 SKILL 因此可以作为一个独立入口挂在已有技能库旁边，用一句话触发、不污染原有技能，也不会在生产时改动别人的工作流。

**感谢社区** —— 老特社区置顶加精、组织测试并发放奖励，坛友拿自己的主机环境实测交作业，让改进有据可依。

**上游依赖**：MiniMax H3 官方提示词规范 · `cth9191/cpp-motion-guide`（MIT）· 基线技能包 B1–B4 · Concat / ffmpeg / RelayVSR / TELA / ComfyUI。

如果你用这条 SKILL 出了片，欢迎把成片、踩坑或改进贴到社区帖或提 Issue，被采纳的重要建议会写进这里。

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
