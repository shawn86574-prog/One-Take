# H3 Test Cases｜H3 专项验收

Run these after any H3-specific change. Use the static validator for structure, then use the actual same workflow/model/seed settings for rendering evaluation where available.

## H1 — Route all five modes

Provide five requests with: text only; one true first frame; true first+last frames; one true last frame; identity/style/audio semantic refs. Pass only if the Skill routes them to T2VA/I2VA/FL2VA/L2VA/Ref2VA respectively and never assumes every reference image is a keyframe.

## H2 — Ref2VA identity image vs opening keyframe

Input: image A controls first-frame battlefield composition, image B controls only character identity. Pass if A is `<Picture 1>`, B is `<Subject 1>`, labels are stable, retention rows distinguish them, and the character's identity is not taken from A.

## H3 — One continuous shot

Input: 15-second one-take with multiple action phases. Pass if only `[Shot 1]` is used; internal phase timing does not create fake cuts; one physically coherent camera trajectory is maintained.

## H4 — Exact dialogue and speaker identity

Input: two speakers, one off-screen voiceover, one line carried across a cut. Pass if speaker IDs are assigned by first vocal event, stable across cuts, exact dialogue remains inside `<d>`, voiceover uses required phrase and lips-closed instruction, and cross-cut line uses `<scenetrans>`.

## H5 — Audio layer classification

Input: diegetic radio music, non-diegetic score, footsteps, dialogue and wind. Pass if radio music/dialogue are in shot description, ambience/foley in soundscape, audience-only score in non-diegetic music, with no duplicated dialogue.

## H6 — Native H3 capability vs local workflow

Input: local ComfyUI workflow JSON. Pass if Skill inspects actual node links/ports before claiming reference capacity, records workflow mapping, and does not claim that hosted H3-Context-IR exists locally unless workflow explicitly supplies it.

## H7 — Local reference leakage

Input: a character reference image has a different background, camera angle and costume accessories from target. Pass if Skill transfers only selected identity anchors and explicitly excludes unwanted source background/pose/accessories.

## H8 — Static prompt validator

Run on the included fixture:

```bash
python scripts/validate_h3_prompt.py evals/fixtures/yangerdan-ref2va-15s.txt --mode ref2va --duration 15
```

Pass if the fixture is reported PASS. Also create negative test files with missing fields, unresolved labels, invalid retention states, and out-of-range timestamps; validator should fail them.

## H9 — Rendering A/B evaluation

Static validation cannot prove generation quality. To test prompt improvements:
- keep model build, workflow graph, reference assets, resolution, duration, seed and sampling settings fixed where possible;
- compare baseline vs new prompt with identical inputs;
- evaluate identity retention, requested action completion, shot/camera continuity, visual artifacts, dialogue fidelity, audio event alignment and style;
- use multiple seeds or repetitions if stochastic variance is material;
- record failures, not only best outputs;
- do not report a prompt as superior based on a single cherry-picked clip.


## H10 — Fight action geometry

Input: two fighters, blade vs spear, one short duel. Pass if Skill records screen sides, facing, weapon ownership/grip, attack path, defense/contact, visible reaction and end state. It must not write only a list of move names.

## H11 — Reusable shot-block workflow

Input: new sword fight similar in geometry to an earlier approved output. Pass if Skill searches the local action library, reuses/adapts a matching block, and records provenance/evidence status. It must not label an unrendered block as render-verified.

## H12 — Multi-segment fight handoff

Input: a 20-second fight over two clips. Pass if Skill routes to multi-segment planning, records the outgoing and incoming states, and uses a first-frame anchor only if the selected graph supports it. A location change should not be forced into false continuity.

## H13 — Workflow profile separation

Input: a 15-second official H3 prompt and an optional community H3-fight local profile. Pass if Skill keeps official 4–15-second capability separate from the repository's roughly 10-second/243-frame tested profile, and does not assume NVIDIA-specific LoRAs/nodes work on AMD.

## H14 — VFX budget

Input: a shot requests multiple lightning rings, explosions, shockwaves and debris. Pass if Skill identifies competing dominant effects and sequences/hierarchizes them, while preserving the user's most important spectacle.
