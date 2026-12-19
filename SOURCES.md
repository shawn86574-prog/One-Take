# Research Sources｜研究来源

访问/核验日期：2026-12-01。此文档区分官方规范、平台/模型文档、社区案例与用户指定视频；不得将不同证据级别混为一谈。

## A. Agent Skill architecture

1. **Agent Skills Specification** — Skill frontmatter、目录、渐进式加载与引用文件组织。  
   https://agentskills.io/specification
2. **MiniMax H3 official repository — H3 prompt writing Skill** — 官方 H3 五种模式、提示词结构及参考标签规则。  
   https://github.com/MiniMax-AI/MiniMax-H3/tree/main/skills/h3-prompt-writing
3. **MiniMax H3 official base guide** — T2VA/I2VA/FL2VA/L2VA 的首行、三字段、关键帧、时间轴、镜头、说话人、对白与音频字段。  
   https://github.com/MiniMax-AI/MiniMax-H3/blob/main/.agents/skills/h3-prompt-writing/references/base-en.txt
4. **MiniMax H3 official Ref2VA guide** — 六段结构、Subject/Picture/Video/Audio 标签、Retention Analysis 和 Ref2VA 示例。  
   https://github.com/MiniMax-AI/MiniMax-H3/blob/main/.agents/skills/h3-prompt-writing/references/ref-en.txt
5. **MiniMax H3 official README** — 能力、输入模式、时长/帧率/音频/分辨率和 Context-IR 开源边界。  
   https://github.com/MiniMax-AI/MiniMax-H3

## B. General video model prompting

6. **Runway Gen-4 Video Prompting Guide** — 简单起步、具体动作、逐步迭代。  
   https://help.runwayml.com/hc/en-us/articles/39789879462419-Gen-4-Video-Prompting-Guide
7. **Runway Image-to-Video Prompting Guide** — 图生视频提示集中描述运动。  
   https://help.runwayml.com/hc/en-us/articles/48324313115155-Image-to-Video-Prompting-Guide
8. **Google DeepMind Veo Prompt Guide** — 镜头、风格、光线、主体、动作与音频设计。  
   https://deepmind.google/models/veo/prompt-guide/
9. **Agentic Video Skills / Cinematic Director** — 通用电影前期、分镜、关键帧、工具适配、QC 流程参考。  
   https://github.com/cajias/agentic-video-skills/tree/master/plugins/cinematic-director
10. **Skill Movie / AI Video Prompt Director** — 意图识别、素材溯源、连续性和迭代机制参考。  
    https://github.com/snowfrost/skill-movie/tree/main/ai-video-prompt-director

11. **huangserva/h3-fight** — H3 打戏提示词工作流参考：镜头块库、招式/踩坑表、5 镜头/约 10 秒的特定工作流配置、多段交接、提交前检查和 ComfyUI 可选出片。仅作为社区经验，不能上升为所有 H3 版本的硬规则。仓库说明代码/文档为 MIT，提示词库和演示 GIF 为 CC BY-NC 4.0；本 Skill 未复制该提示词库或媒体资产，仅提炼一般工作流原则并编写原创结构模板。  
    https://github.com/huangserva/h3-fight

## C. User-supplied creator video

12. **吃猪侠233：H3终章！天阶遵循度仿生流+本命skill完结篇【附工作流+整合包X知识库】** — 2026-11-28, 12:05. Page metadata, visible chapter titles and description were inspected. The pinned comment/knowledge-base package and subtitles were not accessible at review time. The creator-specific procedure called “天阶遵循度仿生流” is therefore not reconstructed or represented as fact in this release.  
    https://www.bilibili.com/video/BV1Y61KzuEWL/

## D. User-supplied KSR production materials (2026-12-06)

13. **Ksr桑（mid 1848018），《新人入坑必看！获奖AI电影是怎么“抽”出来的？》**, BV1xi1rzoEWt. The 975-second public video was downloaded again, transcribed locally and checked against sampled frames. Cross-Clip continuity, camera-side reasoning, tail business, repeated head action and two editing methods were reviewed around 08:00–08:35 and 11:00–11:59. Creator claims about 32-hour production, long Clips, useful-take rates and pixel area remain unverified self-reports, not production benchmarks.
14. **百度网盘分享《KSR秘密小道具》** supplied by the user. Reviewed `ksr-director-plus.zip` (`SKILL.md`, `ksr_principles.md`, `acting_craft.md`, `ksr_transcription.md`), `ksrgpt.zip` and selected character/scene prompt texts. Distilled only general directing, performance, asset and continuity methods; did not copy the complete proprietary rule corpus or claim a license for redistribution.
15. **《AI电影镜头提示词万能手册.md》（105,002 bytes, 1,646 lines）** from the same share. A full section audit was completed on 2026-12-06 for shot size, angle, optics, composition, advanced camera techniques, editorial points and staging. Used general narrative-information shot-size selection, POV, height/power coverage, parallel cross-cutting and reaction ownership; did not import its large dictionary, specific film recipes, fixed millimetre claims, platform parameters, quality-word formulas or long negative-prompt lists as universal rules. It does not contain a complete 180-degree axis/multi-camera matching system.

16. **`ksrgpt.zip`（压缩包内 `references/fourgrid-full-template.md`）and `【批量下载】4宫格无脑转绘提示词等.zip`（压缩包内 `4宫格无脸转绘提示词.txt`）** — reviewed on 2026-12-06 for the 2×2 character-sheet layout, P3 `BODY FRONT (NO FACE)` cut below the chin, dual-reference face/garment separation, full-body-to-shoes discipline, neutral studio setup and the heuristic that personality is carried by clothing/accessories rather than theatrical facial expression. The Skill's `references/character-sheet-and-personality.md` is an original summary and template; the 500-word production prompt was not copied verbatim. `#808080`, 5000K, A-pose and the no-face variants are treated as workflow options, not universal standards, and were not render-verified.

No LICENSE file or redistribution authorization was found for the third-party KSR archives. The added files are original summaries and production templates, not verbatim republications. Five older archives (`ksrsdv7.zip`, `ksrmj.rar`, `KSRsd.zip`, `KSR导演顾问.zip`, `KSR角色四宫格提示词书写.zip`) were not acquired or audited in this release.

## D.1 User-supplied script and asset skills (2026-12-10)

- **夸克网盘分享「小墨个人分镜skill」「剧本创作skill合集」「往期提示词和skill」** supplied by the user. Reviewed `小墨个人分镜SKILL6.0精简升级版.md`, `小墨个人资产提取SKILL.md`, `短剧系列剧本创作skill.md`, `微电影剧本创作skill.md`, `小说转AI影视剧本skill.md`, `史诗感动作分镜SKILL.md`, `生图skill.md` and related prompt texts. Distilled only general, parameterised methods: asset source grading and pure visual description, person/prop/scene separation, front panoramic slightly-high-angle scene description, five-level hooks, long-line suspense, six-layer character, seven tensions, anti-cliché tests, and `▲` action-line screenplay grammar. No full text, proprietary prompt library, paid-channel content or author-specific fixed parameters (e.g. fixed 15-second clips, fixed episode counts) were copied. No LICENSE or redistribution authorization was found; added text is an original summary and template set, not a verbatim republication.

## D.2 User-supplied transition and camera tutorials (2026-12-16)

- **VibePaper, 《画面衔接生硬？AI分镜转场skill来了》**, Bilibili `BV131sh6gEDs`, https://www.bilibili.com/video/BV131sh6gEDs/ — used as method reference for occlusion wipe, whip pan, orbit, match shape, match action, mask wipe, zoom/push-in and flash-frame transitions.
- **VibePaper, 《想拍出电影感？试试这个电影运镜skill》**, Bilibili `BV14NCdzbEnx`, https://www.bilibili.com/video/BV14NCdzbEnx/ — used as method reference for spiral descent, Steadicam tracking, FPV fly-through, time freeze, dolly zoom and 360° roll.
- Only the underlying techniques, parameter ranges and prompt structure were extracted and rewritten into original templates in `references/transition-and-camera-prompts.md`. No video frames, audio, full script or verbatim prompt text are redistributed. The videos do not state a redistribution licence; treat them as cited method sources, not bundled assets.

## D.3 Local C++ motion previs tool (2026-12-16)

- **`cth9191/cpp-motion-guide`**, commit `59217c675c8528a8ebcd5c2c71b4d9f5f5cad00d`, MIT License, Copyright (c) 2026 Chase AI. Local C++ software renderer for silent greybox motion previews; upstream defaults to 1080p24, locally patched to 480×270 / 12fps for reference-only P1 previs. Mac Metal and Windows D3D11 launchers upstream, Linux launcher `linux_guide.py` added locally on top of the same `guide.py` export path.
- Used as an optional previs tool, not bundled or vendored into this skill. `references/cpp-motion-previs.md` documents invocation, pass review and delivery contracts only. The tool is not a final renderer and does not provide character animation, materials, cloth/fluid or audio.

## E. Production-grade baseline skills (2026-12-06)

Audited for licences and vendored only where redistribution is permitted. Full per-role mapping is in `references/production-skill-baselines.md`; commit pins and file lists are in each `references/baselines/*/SOURCE.md`.

17. **calesthio/generative-media-skills** — MIT. 153 skills; 16 selected production craft `SKILL.md` vendored at commit `8c85352d5d75d4dcbe58480bd138e37b9742bab1`.  
    https://github.com/calesthio/generative-media-skills
18. **eternityspring/shuohao-skills** — Apache-2.0. 7 Chinese short-drama skills; `SKILL.md`, `README.md` and `references/*.md` vendored at commit `8af10e0ea1a550e4575666884f4deef780bf38ff` (scripts and binary assets not copied).  
    https://github.com/eternityspring/shuohao-skills
19. **kajisho5/ffmpeg-skill** — MIT. 41 FFmpeg tools; `SKILL.md` vendored at commit `7d7c17b031631308c8a0aaefbd5b3e3211b62930` (scripts not copied or executed).  
    https://github.com/kajisho5/ffmpeg-skill
20. **nolanx-ai/nolanx.ai** — MIT. 20 film skills (axis/continuity, blocking, shot size/angle, action camera logic, asset identity lock, modular prompt bible); all 20 `SKILL.md` vendored at commit `595d86364377f654e24ddf2c9e875496d85e8246`.  
    https://github.com/nolanx-ai/nolanx.ai
21. **machina-exm/film-studio-skills** — no LICENSE found; `LINK_ONLY`, concepts only, no text copied.  
    https://github.com/machina-exm/film-studio-skills
22. **OpenMontageInc/OpenMontage** — AGPL-3.0; `LINK_ONLY`, no code or text copied.  
    https://github.com/OpenMontageInc/OpenMontage
23. **remotion-dev/skills** — no LICENSE found; `LINK_ONLY`.  
    https://github.com/remotion-dev/skills
24. **cuelight/agent-skills** — GitHub source 404 at audit time; `DO_NOT_USE`.
25. **Gonzih/skills-screenwriting** — repository has no LICENSE while npm metadata says MIT; conflicting, `DO_NOT_USE`.
26. **Leonxlnx/earshot**, **ranbot-ai/awesome-skills/film-crew**, **AlterLab-FC-Skills** — secondary or unverified; not vendored.

No third-party script was executed, no baseline was installed as a callable Skill, and no baseline overrides the project's own gates.

## F. 来源构成与原创比例审计（2026-12-08）

### F.1 统计口径

- **全量口径**：本目录全部 `*.md`（含 `SKILL.md`、`references/` 全部子目录、`assets/`、`evals/`、README/CHANGELOG）。
- **借鉴正文**：`references/baselines/` 下从上游原样复制、保留 LICENSE/NOTICE 与 commit pin 的文件。
- **原创正文**：本 Skill 自行撰写的中文规则、REF、模板、评测与项目档案；**「原创」指文字表达与本地规则设计为自行撰写，不代表其中的工艺概念均为首创**。
- 只登记链接、未复制正文的 `LINK_ONLY` / `SECONDARY` / `DO_NOT_USE` 来源（B5–B12）不计入比例。

### F.2 全量比例（可复现）

| 类别 | 文件数 | 行数 | 字节 | 行数占比 | 字节占比 |
|---|---:|---:|---:|---:|---:|
| 原创正文 | 56 | 5,215 | 370,792 | **30.4%** | **32.0%** |
| 借鉴正文（vendored） | 88 | 11,933 | 786,944 | **69.6%** | **68.0%** |
| 合计 | 144 | 17,148 | 1,157,736 | 100% | 100% |

> 数字已包含本审计节与 §11/README 引用说明本身；统计脚本为 `glob('**/*.md')` 后按是否位于 `references/baselines/` 分类。
> 口径更正：2026-12-07 曾给出「借鉴 77% / 原创 23%」，该次只统计了 `SKILL.md`、`references/*.md` 顶层与 `assets/`+`evals/`，漏计 `references/ref/`（19 篇）、`references/minimax-h3/`（8 篇）、`references/project-baselines/`、`SOURCES.md` 等原创文件。**对外引用以本次全量口径 69.6% / 30.4% 为准。**

### F.3 各上游占比（按行数）

| 来源 | Skill 包数 | 文件数 | 行数 | 占全库 |
|---|---:|---:|---:|---:|
| B1 generative-media-skills（MIT） | 16 | 17 | 6,032 | 35.2% |
| B2 shuohao-skills（Apache-2.0） | 7 | 48 | 4,626 | 27.0% |
| B4 nolanx-ai（MIT） | 20 | 21 | 1,079 | 6.3% |
| B3 ffmpeg-skill（MIT） | 1 | 2 | 196 | 1.1% |
| **借鉴合计** | **44** | **88** | **11,933** | **69.6%** |

### F.4 执行层比例（排除说明性文件）

排除 `README.md`、`CHANGELOG.md`、`SOURCES.md` 后，Agent 实际读取的执行文本（SKILL.md + 自研 REF + H3 参考 + 岗位 REF + 基线档案 + 模板/评测）共 **4,834 行**，全部为自行撰写；与 vendored 正文做 10-gram 比对，重合 **0.102%**（84 / 81,974 个片段），无逐句复制。

### F.5 概念来源估计（人工判断，非精确计量）

- `SKILL.md`（约 600 行）中，约 **55% 为本地原创机制**：H3 编译与帧数规则、A2 网关/TP2 队列约束、台账与 graph SHA-256、效能审计公式、P0 目录、基线迭代协议、启动协作模式与决策清单；约 **45% 的通用影视工艺框架**受 B1/B2/B4 启发，但均已重写并按本地生产条件改造。
- 自研岗位 REF 中，连续性、走位、表演、声音、资产、角色四宫格、QC 等主题能在上游找到对应；效能审计、工作流登记、子 Agent 交接、H3 适配、跨 Clip 衔接、项目基线为本地新增。
- 比例会随 `references/baselines/` 是否随包分发而变化；若发布时剔除 vendored 目录，仅保留 `SOURCE.md` 与链接，则执行层原创文字比例接近 100%，但将失去离线打底能力。

## Attribution policy

- Official H3 syntax rules are attributed to the MiniMax H3 repository and summarized in this Skill; no claim is made that the whole Skill is copied from or endorsed by MiniMax.
- The Bilibili video and KSR director-plus text are reviewed sources for the abstracted cross-Clip, axis, camera-side and shot-progression methods. The v2.5 multi-camera module adds general coverage, eyeline matching, framing ratios, optical consistency and multi-source alignment; it is not a claim that every rule appears verbatim in KSR. The creator's shot-size progression and minimum-change preferences remain optional project style, not universal grammar. Specific project assets, platform automation and phrasing are not copied or represented as independently validated model capabilities.
- Community repositories are references, not official guarantees.

## 吸收状态复核（2026-12-09）

| 来源 | 已写入 Skill | 未写入 / 未有效应用 |
|---|---|---|
| Ksr 视频（BV1xi1rzoEWt） | 跨 Clip 衔接、轴线侧推理、尾部戏、重复头部动作、两种剪法 → `clip-continuity-and-generation.md`、`multicamera-language.md`、`performance-mise-en-scene.md` | 最新《街头反转》《最后一剑》未填 Clip Handoff Card / 空间继承证明，规则未有效应用 |
| `ksr-director-plus` | 表演工艺、空间演算、反应链、剪辑接口 → `performance-mise-en-scene.md` | 未逐条实测；作者性参数未设为通用规则 |
| 《AI电影镜头提示词万能手册》 | 景别、角度、光学、构图、剪辑的一般术语 | 未整本引入；构图此前只有零散原则，缺独立模块（v2.12.0 补 `composition-language.md`） |
| `ksrgpt.zip` 四宫格 | P3 无脸、双参考、下装全身、性格底色 → `character-sheet-and-personality.md` | 未在真实模型逐条实测 |
| 5 个旧压缩包 | 无 | `ksrsdv7.zip`、`ksrmj.rar`、`KSRsd.zip`、`KSR导演顾问.zip`、`KSR角色四宫格提示词书写.zip` 未获取、未审计 |
