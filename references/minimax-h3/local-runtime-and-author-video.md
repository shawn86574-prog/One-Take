# H3 Local Runtime & Source-video Notes

## 1. Official H3 capability notes (verified 2026-12-01)

The official MiniMax-H3 repository documents:
- multimodal text, image, video and audio context understanding;
- native stereo audio video generation;
- 4–15 second outputs, 24 FPS, 32 kHz stereo;
- multiple aspect ratios, including 16:9 and 9:16;
- H3-Base-FL2VA for zero/one/two image inputs (text-only, first-frame, last-frame, or first+last-frame routes);
- H3-Base-Ref2VA for multi-modal references; the repository documents up to 9 images, 3 video clips (each 2–15 seconds, total video-reference duration no more than 15 seconds), and 3 audio clips (each 2–15 seconds, total audio-reference duration no more than 15 seconds). Audio references must accompany image or video input and cannot be the only input; total mixed reference files are limited to 12;
- 2K regeneration through a separate H3-Regenerate-2K stage, with the base generation path documented at 768p default short side.

The FL2VA variant accepts zero, one or two images: zero for text-to-video, one for first-frame or last-frame generation, and two for first-and-last-frame generation. These are repository/model-level specifications. A specific UI, API, local build, ComfyUI node or reduced workflow may expose fewer options or different constraints. Re-check the actual runtime version at generation time.

Official README: https://github.com/MiniMax-AI/MiniMax-H3
Official H3 prompt Skill: https://github.com/MiniMax-AI/MiniMax-H3/tree/main/skills/h3-prompt-writing
Base prompt guide: https://github.com/MiniMax-AI/MiniMax-H3/blob/main/.agents/skills/h3-prompt-writing/references/base-en.txt
Ref2VA guide: https://github.com/MiniMax-AI/MiniMax-H3/blob/main/.agents/skills/h3-prompt-writing/references/ref-en.txt

## 2. Context-IR and local pipeline distinction

The official README describes H3-Context-IR as a hosted preprocessing/orchestration layer that interprets relationships among text, images, videos and audio before serializing a structured representation for H3-Base. It also states that H3-Context-IR is not included in the open-source release.

Consequences for a fully local environment:
- Do not assume the local H3 checkpoint or ComfyUI graph automatically includes the hosted Context-IR stage.
- The Agent Skill should create its own explicit planning/compilation layer: story intent, input manifest, label graph, retention/exclusion, timeline, speaker map, audio cue plan and final mode-specific prompt.
- Call this layer “local prompt IR” or “production manifest”, never “official H3-Context-IR”.
- If the user's workflow includes a separate preprocessing node/service, inspect that workflow before describing what it contributes.

## 3. Skill portability vs generation workflow portability

The official H3 repository distinguishes a portable `h3-prompt-writing` skill (Markdown plus references, no external API calls) from eight style-specific generation skills designed around MiniMax Hub canvas operations. Do not assume the Hub-specific tools/nodes/actions work in Codex, ORCA, Doubao or a local ComfyUI setup.

For any host Agent, separate:
- **Prompt knowledge layer:** portable Markdown rules and templates;
- **Agent runtime layer:** how the host discovers, loads and invokes skills;
- **Generation adapter:** actual API/ComfyUI/custom-node connection and argument schema;
- **Asset layer:** local paths, reference ordering, workflow JSON and audio/image/video inputs.

A prompt Skill by itself does not install models, configure GPU memory, load ComfyUI nodes or submit generation jobs.

## 4. User-supplied source video: BV1Y61KzuEWL

The supplied Bilibili page was identifiable as:
- Title: “H3终章！天阶遵循度仿生流+本命skill完结篇【附工作流+整合包X知识库】”
- Uploader: 吃猪侠233
- Published: 2026-11-28
- Duration: 12:05
- Visible chapter names include “SKILL奥义详解codex篇”, “豆包篇”, and “H3终章+女神”.
- The page description says the open knowledge base includes workflow, package, prompts and reference images, linked from the pinned comment; it also says the knowledge base is still being updated.

Access limitation: the page exposed metadata/description/chapter labels, but no readable transcript/subtitles; the comments/pinned comment did not load in the available browser read. Therefore this note does **not** claim to have transcribed the creator's full presentation or obtained the creator's original Skill/archive. The phrase “天阶遵循度仿生流” is treated as a creator-specific named method whose exact procedure remains unverified. Do not invent its steps, parameters, formulas or guaranteed performance.

Source page: https://www.bilibili.com/video/BV1Y61KzuEWL/

When the user provides the pinned-comment link, source archive, transcript or screenshots, inspect it and add a separately attributed `creator-method` extension. Keep creator-specific heuristics distinct from official MiniMax syntax and clearly version/date the changes.
