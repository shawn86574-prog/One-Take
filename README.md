# 一条过 · OneTake（AI Film Prompt Director）v2.28.1

**一句话，出一部片。** 你只要说清想要什么——口播、动漫、短剧、MV、广告、打戏、剑戟、科幻——这条 SKILL 就把这一句话变成可拍、可生成、可验收的成片流程：资产、剧本、表演、分镜、提示词、白模预演、生成调度、QC、剪辑、字幕调色包装、效能审计，一条流水线跑完，人只在关键节点拍板。

> 名字取自片场术语 **over in one take**：首过、少返工、能无人值守交付。
> 案例看板：[docs/看板.html](docs/看板.html) ｜ 完整说明：[docs/一条过-OneTake-说明.md](docs/一条过-OneTake-说明.md)

## 已生成过的类型（真实案例）

| 类型 | 案例 | 交付情况 | 最初的一句话 |
|---|---|---|---|
| 真人 MV | 《灌篮高手》ED 真人版 | 92.6s，原曲复用，全员还原 | 复刻「捕捉闪耀的瞬间」MV，把原动漫改成完全真人版，配乐原封不动 |
| 真人 MV（废土） | 《废土坦克少年》 | 90s，三人一坦克 | 末日废土、三个开坦克的少年、热血摇滚、约 90 秒 |
| 人物替换 | 《宗门新功法》浪客剑心版 | 34.1s，动作保留、人物全换 | 把那段 MV 换成剑心一行人，原舞蹈动作和走位保留 |
| 动漫 / 3D 卡通 | 迪士尼风格《骤停火力》 | 在制，白模已跑通时间停滞 | 迪士尼风格短片，用诺兰式时间停滞拍动物雇佣兵 |
| 短剧 / 都市对白 | 《街头反转》 | 10.1s，身份反转完成 | 街头反转：靠符号撑场面的人羞辱寒酸者，对方才是车主 |
| 古装武侠 | 《擂台决》 | 60.01s，28 镜 8 单元 | 武林婚选会三方夺婿，擂台一决胜负，60 秒 |
| 日式剑戟 | 《最后一剑》 | 214s，五幕，15 条对白 | 师徒雪夜对决，210 秒左右，用参考生视频 |
| 科幻恐怖 | 《咕噜》 | 62s，生物三态资产 | 宇航员在盐原捡到萌系外星生物，翻成寄生吃人 |

![灌篮高手真人版](docs/cases/slamdunk-trio.jpg)
![咕噜](docs/cases/gulu-encounter.jpg)

**支持但尚无公开案例**：口播 / 数字人（对白 + 音频分层，流程已内置）、广告 / TVC（产品资产 + 视觉语言方案）、动画 / 实验影像（风格卡 + 前卫打光库）。欢迎用这三类来交作业，补齐案例墙。

## 社区实测：Tony Wang 的建议与处理

Tony Wang 是第一位外部实测者，用隔离入口【OT】跑了两条（换人 15s、原创 15s），结论与建议直接进了 v2.28：

| 他的反馈 | 处理 |
|---|---|
| 一句话生成可以跑通，适合全托管、批量生成 | 定位确认：一句话入口 + 监督/无人值守双模式 |
| 一致性约束不够强，细节会疏漏遗失 | R1 脸锚硬规则、R2 角色状态延续、R4 换人部件清单 |
| 先锁定造型：用原片关键帧做定妆图，别只靠文字维持跨镜一致 | 采纳，写入 R1/R2：造型先定妆再批量生成 |
| 缩短首次提交前的等待：先提交首镜，生成期间并行准备遮罩/字幕/原音 | 采纳为排产默认：MoE 关键路径先跑 GPU，后期并行准备 |
| 把验收放在关键位置：首镜看身份服装，成片看边缘/字幕/跳切 | 采纳，S5 按关键节点抽检，不平均用力 |
| 文件可播放后立即交付，复盘随后补 | R5 交付动作门：核验通过即交付，未交付只能记 `produced` |
| 注意隔离 Skill，用触发词【OT】防止改动现有技能库 | 写入安装指引，作为推荐用法 |
| 首次务必指定自己调好的 ComfyUI 工作流，不指定它会手搓 | R6 工作流指定：未指定即阻断，禁止自建顶替 |
| 隔离导致它不知道本地有 ACE，成片没有音乐 | R6 能力清单：TTS/BGM/出图/超分/剪辑后端首装必须盘点 |
| 效率不是很高（首次 55 分钟） | 部分采纳：首次含环境探查与脚本开发，第二次降到 15 分 43 秒；仍列为持续优化项，不当作已解决 |

## 致谢

这条 SKILL 的每一次修正，几乎都来自别人的实测。按贡献性质列出：

**实测与规则来源**
- **Tony Wang** —— 首位外部实测者，两条一句话作业；提出造型先锁定、先提交首镜、交付即发、隔离触发词、指定工作流、能力盘点，直接催生 R1/R2/R4/R5/R6
- **ゆうみん** —— 单卡 5080 + tela 环境；盲审对照证明「首帧 + 角色参考」才能锁脸，R1 脸锚规则的直接来源；另贡献切点精度实测与物体位移失败样本
- **老翁** —— 3090 + ComfyUI，60 秒竖屏连续剧情；提出「角色状态延续机制」，R2 的来源
- **伊明** —— 单卡 AMD R9700；贡献长片尾帧 latent 接力、接缝对齐、三层混音配方（H3 原生环境音过轻的解法）
- **懒人烘培** —— 双卡 7900XTX；6 镜 6/6 首过、零重抽，验证 FL2VA + 8-step Turbo 的可行性；指出台账并发写入覆盖问题
- **koala** —— 五种模式静态校验全 PASS、C++ 灰模 Linux 编译链路；贡献 H3 时间锚点不可靠、能量体必须侧机位、I2VA 首帧只锁身份等行为规则
- **Wang Wei** —— 指出新手「效果不好也不知道问题在哪」，促成诊断方向的规划

**社区支持**
- **Terry** —— 置顶、加精、组织测试与作品奖励，让实测样本聚起来
- **Xiaote** —— 版务与激励发放，维持讨论秩序

**上游依赖与知识来源**
- MiniMax H3 官方提示词规范与仓库文档
- `cth9191/cpp-motion-guide`（MIT）——C++ 灰模运动预演引擎
- 基线技能包 B1–B4（generative-media-skills / shuohao-skills / ffmpeg-skill / nolanx-ai）
- Concat 本地剪辑引擎、ffmpeg、RelayVSR、TELA / ComfyUI 社区工作流

如果你用这条 SKILL 出了片，欢迎把成片、踩坑或改进贴到社区帖或提 Issue，被采纳的会写进这里。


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
