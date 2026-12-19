# Agent Host Integration｜Codex / ORCA / Doubao / other runtimes

This document distinguishes the **Skill package** from the **video-generation workflow**.

## 1. Three separate compatibility questions

1. **Skill discovery:** can the Agent host load a folder containing `SKILL.md` and referenced Markdown files?
2. **Prompt compilation:** can the host follow the H3 prompt grammar and read the local references/templates?
3. **Generation execution:** can the host actually submit an H3 job through its API, ComfyUI graph or local generation service?

Passing one layer does not imply passing the others. A portable prompt-writing Skill does not itself call MiniMax, start ComfyUI, route media inputs or run a GPU model.

## 2. Codex / Agent Skills-compatible hosts

The official MiniMax H3 repository describes its `h3-prompt-writing` package as portable Markdown + local references, with no external API or proprietary runtime dependency. For a host implementing Agent Skills, install this directory under that host's discovered Skills path, preserve the folder name `ai-film-prompt-director`, and verify that the host indexes `SKILL.md` plus its relative references. Do not assume a single universal installation path across products.

Generation execution remains a separate adapter: the host must have an actual H3 API connection or local ComfyUI workflow and the required assets/ports.

## 3. ORCA / custom local Agent

Treat ORCA's Skill loader, tool registry and model routing as host-specific configuration. Verify:
- the directory is indexed and the main Skill is callable;
- relative references are readable from the Agent runtime;
- the Agent can inspect uploaded workflow JSON and local asset metadata;
- the generation tool exposes the correct H3 mode and media ports;
- the Agent receives the generation result or failure so it can perform QC/iteration.

If ORCA only supports a system prompt or workflow node rather than native Skill directories, adapt the core routing rules to that mechanism but keep the references/templates as external local knowledge files. Do not claim automatic skill discovery until tested in that installation.

## 4. Doubao and other closed Agent products

The user-supplied creator video visibly includes a chapter named “豆包篇”, but the accessible page did not expose its spoken installation steps or the pinned knowledge-base package. Therefore this release does not claim a specific Doubao Skill installation procedure or native folder compatibility.

Before giving host-specific steps, verify the current product's official documentation for custom Agents, reusable instructions, file knowledge bases, tool calling and file attachment. If native Skill loading is not documented, use a manual portable prompt/knowledge package and describe it as such—not as an installed Skill.

## 5. Recommended portable fallback

If host support is uncertain:
1. Keep `SKILL.md` as the top-level operating contract.
2. Put `references/minimax-h3/` and `assets/h3-templates/` in a persistent project knowledge folder accessible to the Agent.
3. In the Agent's instruction field, tell it to load `SKILL.md` first and follow relative H3 references when H3 is selected.
4. Test one T2VA and one Ref2VA request, then inspect whether the correct mode/section grammar is produced.
5. Keep actual generation in a separately validated API/ComfyUI adapter.

## 6. Verification record

Maintain a small host matrix:

| Host | Skill discovered | References loaded | H3 prompt compiled | Generation submitted | Result returned |
|---|---|---|---|---|---|
| Codex | pending local test | pending | pending | pending | pending |
| ORCA | pending local test | pending | pending | pending | pending |
| Doubao | pending official capability check | pending | pending | pending | pending |

Do not fill a cell as PASS based on documentation alone; test the installed instance.
