# MiniMax H3 Mode Routing

**Purpose:** route an H3 request to the correct prompt grammar before writing prose. This is a model-specific adapter, not a universal video-prompt format.

## Decision tree

1. No visual/audio reference asset; build from text → `T2VA`.
2. One image is the actual opening video frame → `I2VA`.
3. Two images are actual opening and ending frames → `FL2VA`.
4. One image is the actual ending frame only → `L2VA`.
5. Images/videos/audio are semantic references (identity, costume, object, style, action, voice, ambience) rather than only frame anchors → `Ref2VA`.
6. If the request combines a frame anchor with identity/style/audio references, use `Ref2VA` when the selected workflow supports full reference inputs; represent only actual frame anchors as `<Picture N>` and reusable assets as `<Subject N>`, `<Video N>`, or `<Audio N>`.

Do not decide from the user's casual wording alone. Ask one concise question if the distinction changes workflow: “这些图片是视频的首帧/尾帧，还是只用于人物/服装/场景参考？”

## Mode matrix

| Mode | Input semantics | Prompt grammar | Main generation logic |
|---|---|---|---|
| T2VA | text only | Base three fields | establish scene and full audiovisual timeline |
| I2VA | one true first-frame image | alignment first line + Base fields | opening frame → action onset → continuous development → result |
| FL2VA | true first + last frames | alignment first line + Base fields | opening → observable intermediate motion → convergence → final frame |
| L2VA | one true last-frame image | alignment first line + Base fields | plausible earlier state → action path → convergence on final frame |
| Ref2VA | multi-modal semantic/full references | six Ref2VA sections | define assets → classify task and retention → timeline using reference labels |

## Time budget

Official H3 repository currently lists video duration as 4–15 seconds and frame rate as 24 FPS. Do not apply this limit to other models. Verify the selected runtime/node/API, since a wrapper may impose a narrower range. If a requested duration is outside the selected H3 runtime's range, propose segmented generation and continuity handoff rather than silently changing the duration.

For 15-second output, the actual clip's final aligned time is 15.00 seconds only if the runtime produces the complete requested duration. For L2VA alignment, use the effective duration exactly as required by the guide (two decimal places), not an assumed duration.

## H3 output routing

- Base modes: read `base-mode-format.md` and use `assets/h3-templates/`.
- Ref2VA: read `ref2va-format.md` and `reference-manifest.md`.
- Dialogue/music/SFX: read `audio-and-dialogue.md`.
- Local deployment and source-video limitations: read `local-runtime-and-author-video.md`.

## Keep two levels separate

1. **Production IR / director pack:** Chinese planning notes, complete character bible, asset manifest, beat sheet, shot list, cue sheet, exclusions, assumptions and QC targets.
2. **H3 model prompt:** only the model-facing fields/labels in the exact H3 structure. No Chinese explanation, Markdown table, code fence, or editorial note inside the prompt body.

The local production IR is an Agent-side planning representation. It is not the hosted MiniMax H3-Context-IR and must not be described as the official internal IR.
