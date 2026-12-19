# H3 Action Scene Direction｜打戏与大动作专业模块

This module is an H3-specific action director extension. It is a production method, not a promise that a model will render every move exactly.

## 1. Two-axis task routing: what are we shooting × what are we delivering?

Ask or infer both dimensions before drafting:

### What are we shooting?
- **Combat:** sword, spear, fist fight, archery, duel, group battle, one-versus-many, weapon disarm, energy clash.
- **Action sport:** skiing, skateboarding, surfing, parkour, motocross, aerial tricks or other biomechanical movement.
- **VFX spectacle:** large-scale magic, lightning, army, portal, collapse, dragon or environmental destruction.
- **Action continuation:** a fight or chase that continues across several clips.

### What are we delivering?
- **Single segment:** one 4–15 second clip according to the selected H3 runtime; the exact runtime may have a narrower cap.
- **Multi-segment sequence:** several clips with continuity states and shot handoffs.
- **Fast-cut montage:** a longer action source assembled into short rhythmic cuts in post, if the model/workflow is more reliable at generating complete action than many micro-cuts.
- **Reference recreation:** reproduce timing, camera or action principles from a supplied reference, not automatically copy all source details.
- **Promo/advertisement:** generate the base action, then add music, voiceover, titles, upscale and platform mix in post when needed.

If “make it faster” is ambiguous, ask whether the user means faster body action or faster editing. If “make it longer” is ambiguous, ask whether they need a longer continuous shot or a sequence of connected clips.

## 2. Action beat sheet (production IR, not model-facing prompt)

Before writing any action prompt, create a beat record:

| Field | Required content |
|---|---|
| Beat ID / duration | exact section and time budget |
| Dramatic function | what changes: advantage, distance, weapon, injury, location, emotional state |
| Attacker / defender | who initiates and who responds |
| Starting geography | screen-left/right, near/far, facing, distance, height/ground level |
| Weapon/body part | weapon type, number, hand, grip, orientation |
| Initiation | stance, weight shift, foot plant, shoulder/hip engagement |
| Action path | direction, arc/line, speed, target area |
| Defensive response | evade, parry, bind, block, counter or fail to react |
| Contact result | actual contact / near miss / deflection; where and how |
| Visible consequence | weapon movement, body reaction, displaced debris, damage state |
| Ending state | positions, facing, weapon possession, balance, injuries, environment state |
| Camera behavior | one dominant camera behavior and the axis it preserves |
| Continuity handoff | exact state required by next beat/segment |

An action is incomplete if it names only an attack but omits the response or visible result. A complete exchange is: **initiation → attack path → defense/contact → visible reaction → new positions**.

## 3. H3-specific action load control

The following are control heuristics derived from one public community H3 fight workflow and should be treated as defaults, not universal hard limits:

- Keep one clearly readable pair as the focus of each combat beat. For group battles, rotate the featured pair rather than asking every fighter to act simultaneously.
- Prefer one signature move or a small number of complete attack/response cycles over a long list of disconnected moves.
- If a combo has several visually distinct stages, distribute the stages over adjacent shots/segments where the selected runtime allows it.
- Make results visible: state where the weapon goes, how the body reacts, where the character ends, and what changes in the environment.
- State weapon count, hand, grip and ownership explicitly. Keep them consistent in character definitions and action descriptions. For sword combat, include an explicit weapon-continuity lock in the model-facing prompt: at most one drawn katana per fighter, unchanged length/curvature/width/guard/grip/scabbard, no duplicate/floating/afterimage-solidified/branching/splitting/merging blades or sudden transformation, and every visible blade continuously owned by a plausible hand grip. Review actual frames for these defects; a lock reduces risk but does not guarantee correctness. **Weapon-lock backdoor:** when the story explicitly requires a signature move or VFX set-piece, multiple weapons may appear as a clearly non-physical effect layer on either or both sides. Declare it in both the beat sheet and the prompt (`vfx_weapon_manifestation: true`), keep the fighter's physical weapon count and identity unchanged, render the extra weapons as energy/ethereal/afterimage-styled or otherwise non-solid, and never use this exception to excuse an accidental duplicate or floating solid prop. Review the physical weapon and the declared VFX layer separately.
- Avoid excessive afterimages, flicker, teleport-like movement and vague “super-fast” phrasing when a continuous physical action is required.
- **Frame-skipping, step-printing and speed-ramping are targeted tools, not defaults.** Use them only for a deliberate extreme-acceleration beat, a stylized burst, or when the rendered fight speed is genuinely too slow for the intended rhythm. Default to physically readable speed captured in-camera. Do not apply frame-drop or speed-ramp to every action shot; state the technique and its target duration in the prompt or edit note. Extracting frames for QC/inspection is a separate, always-allowed check and is not this technique.
- For falls/knockdowns, describe a readable sequence: loss of balance → weapon release if applicable → stagger → fall path → ground contact → debris/body settling.

Do not apply a fixed 5-shot/10-second structure to every H3 task. Use a workflow profile only when its exact rendering configuration is selected.

## 4. Weapon and body mechanics

For each strike, identify:
- contact geometry (blade edge, flat, guard, shaft, fist, elbow, foot, shield);
- attack line and target region;
- which limb/hand drives the move;
- whether the defender blocks, parries, evades or is struck;
- visible weapon/body consequence;
- whether the weapon remains in the same hand and whether its orientation changes.

Prefer specific physical verbs: bind, deflect, catch, trap, thrust, sweep, hook, strike, recoil, stumble, release, skid, fracture. Avoid using an energy blast as a substitute for a weapon technique unless the story explicitly requires it.

## 5. Screen geography and action continuity

Keep a combat geography ledger:
- fighter A and B screen sides;
- who faces left/right and their distance;
- camera side of the action axis;
- weapon positions and dominant hands;
- floor damage, props, obstacles, smoke and light sources;
- current advantage and physical condition.

Do not let fighters swap screen sides without an explicit movement or motivated camera crossing. When camera crosses the 180-degree axis, show the move or establish a new geography in a clear wide shot.

## 6. VFX and physical consequence budget

For model stability, prioritize one dominant large VFX event per shot. Supporting effects should be causally attached to it, not separate unrelated spectacles. Examples:
- blade electricity follows the blade path;
- impact arcs originate at the collision point;
- shockwave travels outward from the impact surface;
- debris follows the direction of force;
- light from the effect illuminates nearby surfaces and subjects.

If multiple powers/effects are required, sequence them temporally and define which effect is dominant. Avoid asking the model to count many identical particles, lightning bolts or rings unless a specific workflow has demonstrated that capability.

For two opposing energy sources, assign distinct stable colors and directions, but do not assume color alone will guarantee source separation.

## 7. Shot-block library: retrieve, reuse, and learn

Maintain a local library of reusable **original** action blocks. Do not start every action prompt from blank prose. Search for a block with matching action geometry and narrative function, then adapt only what the new scene requires.

Each block should store:
- `block_id`, genre, action type, pair count, camera type, duration profile;
- start state, action sequence, contact/result, end state;
- H3 prompt excerpt in English;
- compatible weapon/body mechanics;
- failure modes and exclusions;
- evidence class, render reference, model/workflow/seed/settings;
- license/provenance and author/date.

Evidence classes:
- **A / Render-verified:** actual clip has been reviewed and approved by a human; attach clip/frame evidence and configuration.
- **B / Plausible draft:** structurally sound but no approved render evidence.
- **C / Concept:** idea, move or prose fragment not yet tested.

Never promote a B/C block to A because it merely sounds cinematic. When a generated clip reveals a new failure, add the symptom, likely cause, correction and whether the correction was render-verified to a pitfall log.

For a prompt adaptation, reuse stable wording when the action geometry is the same, and change only character/weapon/arena variables. If the geometry differs, create a new block instead of forcing a bad fit.

**Examples are demonstrations, not templates.** The blocks in `assets/h3-templates/action-block-library.md` and any fast-paced fight prompt are worked examples of structure (beat → action path → contact → visible result → end state). Do not copy them verbatim or merely swap names and weapons. First build a beat sheet for the actual scene, then write the prompt from that beat sheet; only when the action geometry, weapon mechanics and camera logic truly match may stable wording be reused.

**Fast-fight prompt contract (P0).** A fight shot is not production-ready unless all three are present:

1. **Exchange chain, not a pose.** Write the continuous `attack → parry → counter → recover → re-attack` chain and state that every defensive movement becomes the preparation for the next attack: `no reset, no posed guard, no circling pause, no separation between exchanges`.
2. **Motion enhancers, only if locally verified.** When the project's workflow ledger has a render-verified combat/rapid-motion LoRA (e.g. `H3_Combat_V2` 0.75–0.85 with `FrameRush` 0.6–0.7), the shot must load it and record the strengths. Never assume an unverified community LoRA works.
3. **Action geometry.** Attack line (height/direction), one visible contact point, physical reaction, and end posture must each be written. "Fast and fierce" alone is not direction.

Combo-library workflows (see §10) extend this contract: the prompt must additionally carry the named-combo tag with its ordered stages, a camera-grammar summary, a time-segmented rhythm lock, and the hit-mark effect declaration.

Always include the negative clause `no slow motion, no freeze, no time-stretch, no static stance held for the camera`. Acceptance is measured, not felt: grayscale frame-difference median at 256×144. ≥5.0 = real motion; <3.0 = standing still or slow-motion, reject the take and do not hide it with fast cuts. Render evidence for this rule: one shot moved from 2.12 to 6.09 after adding the chain plus enhancers, while "fast but readable" wording alone kept it near 2.1.

## 8. Multi-segment fight continuity

For connected segments, create a handoff card at every boundary:
- final frame / next initial frame reference;
- character positions, screen sides and facing;
- posture, momentum direction, weapon and grip;
- injuries, costume damage and dust/wetness;
- environment damage and prop state;
- camera side, focal framing and motion direction;
- final sound tail and next-segment ambience/score state.

If action is continuous and the selected workflow supports a first-frame guide, the next segment may use the previous segment's last frame as its opening anchor. If time/place changes, use a deliberate edit rather than forcing a false visual continuation. If the next segment's opening frame is already fixed, compose the prior segment's final beat to approach its framing and subject geography.

Some community fight workflows omit pinning a final frame because they found it overly constraining for motion; this is workflow-specific, not an H3-wide prohibition. For standard FL2VA, use first/last-frame anchors when the task requires them. Choose based on the actual model variant and graph.

When stitching, check duplicate boundary frames, position jumps, weapon continuity, background damage, audio tail and music phase. Use trim/crossfade only when the edit requires it; do not prescribe a fixed overlap length without inspecting the rendered seam.

## 9. Workflow profile: public h3-fight configuration (not a universal default)

The public `huangserva/h3-fight` project documents a community-tested H3 action workflow with a roughly 10-second/243-frame segment profile, a five-shot layout, a fixed set of model/LoRA/sampling components, and a particular high-memory NVIDIA test configuration. Those are properties of that repository's tested setup, not official H3 requirements.

Before using any part of that profile:
- verify model files, node versions, loader names and exact graph;
- verify that all LoRAs/custom nodes are compatible with the installed H3 checkpoint and hardware backend;
- keep generation settings fixed while comparing prompt changes;
- do not assume its NVIDIA 4090 48GB environment or LoRA stack works on AMD ROCm / RX 7900 XTX;
- do not copy the repository's prompt library or demo GIF assets into this Skill. The repository identifies its code/docs as MIT and its prompt library/demo GIFs as CC BY-NC 4.0. This Skill only adopts general workflow ideas and creates original starter blocks.

Repository: https://github.com/huangserva/h3-fight

## 10. Combo library, hit-mark layer, and rhythm lock (community fight-skill learnings, 2026-12)

Source: a public community fight-skill demo (screen-recorded tutorial, published 2026-11, "V8.5" update). Treat as community experience — evidence class C until render-verified locally; adopt the mechanisms, not the cosmetic VFX.

### 10.1 Named combo library (组合技库)

- A combo is a **named, ordered sequence of attack stages**, each stage carrying its own camera framing, contact target and visible dissipation. Worked community example: `贴地滑铲扫胫 → 墨浪破阵踢飞 → 落花粒子消散收尾` (ground-slide sweep kick → ink-wave break kick → petal-dissipation finisher).
- **The combo name is the trigger.** The name must be written explicitly into the model-facing prompt as a per-shot tag (e.g. `[Shot 2] 00:04-00:09.5 [青钢铁扇环扫]`). In the community workflow the name gates the ordered chain: without it the model degrades to generic flailing; with it the stages render in order.
- Store every named combo in the §7 block library with its stages, cameras, contacts, dissipation and failure modes. Reuse a combo name across shots only when the action geometry matches; otherwise create a new combo block.
- Combos span adjacent shots: distribute the stages over shots (as §3 already requires) and have each shot's prompt declare which stages of the named combo it carries plus the handoff state required by the next (§8).

### 10.2 Attack-effect layer (hit-mark trail)

- Declare **one global visual signature per fighter** in the prompt's global section: a motion trail attached to the weapon path at every strike. Community examples: long crimson-peach petal particle trails with no motion blur and no afterimage solidification; seven-color rainbow with candy bursts on hits; dark-red electric arcs with an afterimage layer stack; sparks plus ink-wash trails.
- The signature is **project-swappable** (the community skill documents its "attack effects" section as editable) but must be declared once globally and applied consistently — never varied mid-combo.
- Causal attachment per §6: the trail follows the blade/limb path, dissipates along the trajectory, and is never a separate spectacle. For realistic or period settings render the signature as restrained physical equivalents (silk-light sheen, dust, debris) instead of fantasy particles unless the story asks for them; when fantasy particles are wanted, declare them as a non-physical effect layer under the §3 weapon-lock backdoor.
- The trail is hit-marking: it makes every contact visible and countable, which improves audience readability and QC (frame-difference median, §7).

### 10.3 Camera-grammar summary + rhythm lock

Add two compact blocks to every fight prompt:

- **Camera-grammar summary**: fps/shutter/lens plus a blur policy — motion blur confined to blade edges and frame periphery, faces kept sharp; heavy impacts get local impact blur, never a full-frame camera-shake substitute; local time dilation (≤2×) reserved for face/reaction beats only.
- **Rhythm lock**: a time-segmented speed contract, e.g. `0–15s 全程高速连击，重击用跟势动态模糊，无任何慢镜` (full-length high-speed continuous strikes; heavy strikes use follow-motion blur; no slow motion). Designed stillness or sudden-stop beats are exceptions and must be explicitly declared as intended, so QC does not read them as motion failures.

These blocks turn §7's "fast but readable" wish into measurable direction: speed per time segment, blur policy, and dilation budget.

### 10.4 Negative-prompt defect list

Append a standard defect list to every fight prompt (community list, adapted): no character deformation, no limb distortion, no extra limbs, no body fusion, no duplicate face, no floating/duplicate/split blades, no costume glitch, no text/watermark/UI on screen — in addition to §7's `no slow motion, no freeze, no time-stretch, no static stance held for the camera`.

### 10.5 Community reference pack: motion lexicon, camera library, aura cards, hard constraints

Source: Feishu doc《AI 打斗教程和资料》(wiki OmkvwyANoid7TNknwVXcbSojnQh, rev 495, read 2026-12-18): 4 prompt templates (街霸式/大招/连续快打/打斗高可用模版) + 7 reference images (15-cam guide, 42-move dictionary, 20 aerial-move diagrams, 30 aura cards, 20 style words, 2 real-person prompt examples). Evidence class C — adopt as vocabulary and constraint sources, not as render guarantees.

- **Motion lexicon (动作词典)**: replace generic 挥打/攻击 with named moves + explicit contact target. Families: 拳 (直/摆/勾/刺/上勾/平勾/鞭/砸/劈), 肘 (肘击/顶肘/横肘/砸肘/后肘), 腿 (正蹬/侧踹/鞭腿/扫腿/低扫踢/高扫踢/弹腿/截腿), 膝 (膝撞/顶膝/飞膝/侧膝), 摔拿 (抱摔/过肩摔/背摔/抱腿摔/绊摔/锁喉/裸绞/十字固/三角锁/脚踝锁/地面压制/侧身压制), 防反 (格挡/拍挡/下潜躲闪/侧移闪避/后撤步闪避/接腿反击/连击快打/近身缠抱/突围挣脱/低空扫击). In prompts each strike = move name + limb + trajectory + contact point; this is the per-stage vocabulary that feeds §10.1 combo chains.
- **Aerial/spin moves (腾空旋转招, 20)**: 720°凌空旋踢、540°旋风后空翻踢、单腿360°倒挂横扫、腾空二段倒空翻踢击、后空翻倒挂膝撞、凌空交叉双飞踢、侧身腾空三周旋肘击、旱地拔葱腾空下劈、借力腾空反身倒挂膝撞、360°跃步转身后蹬、腾空一字马凌空蹬击、后翻腾空前蹬双踢、侧空翻落地顺势扫腿、720°转身连环摆踢、凌空腾跃夹颈过肩摔、单脚起跳腾空转体劈肘、倒空翻回身高位扫踢、连环腾空三连踢、侧身腾转倒挂锁腿、跃起空中转体十字踢. Use only when the story earns spectacle and §6's consequence budget allows; each needs attacker/victim direction arrows in the blocking notes (§5).
- **Camera grammar library (15 种运镜)**: enumerated vocabulary to extend §10.3 — ①跟拍跟镜 ②环绕360° ③急速推镜 ④急速拉镜 ⑤低角度仰拍(30–60°) ⑥高空俯拍 ⑦慢动作跟镜 (reaction beats only, per §10.3 dilation budget) ⑧摇镜横移 ⑨甩镜闪切 (light motion blur) ⑩特写切镜三段局部 (蓄力拳→起势肢体→眼神特写) ⑪升降运镜 ⑫穿墙/过物穿梭 ⑬反打镜头正反交替 (A/B视角 for exchange readability) ⑭旋转摇镜 ⑮定格定镜 (impact freeze — a declared stillness exception, never a QC failure).
- **Aura cards by wrap location (气场特效卡, 30)**: when the project opts into fantasy energy signatures under §10.2, pick from the 30-card palette and declare the **wrap location** (环绕周身/四肢/拳头脚趾/腰腹/肩头后背/刃缘), e.g. 赤红烈焰缠体、幽蓝寒冰、紫金帝王气、银灰空间撕裂光. Realistic downgrade path unchanged: silk-light sheen, dust, debris.
- **Style word bank (风格词库, 4×5)**: 高速节奏类 (高速动漫战斗风格/混乱的高速战斗/超高速连环格斗/高帧率流畅打斗/疾风式快打连招), 镜头动态类 (镜头剧烈抖动/动态模糊残影/凌厉张力/多视角快速切换/行云流水连贯动作), 画风调性类 (国漫硬核武打/日式热血/狂暴激战/硬碰硬力量对决/压迫感极强的对峙), 氛围特效类 (高能炸裂气场/炫酷能量环绕/电影级武打运镜/高燃爆发氛围). For realistic wuxia prefer restrained terms (硬碰硬力量对决/行云流水); anime-flavor words only when the style asks.
- **Hard-constraint sentence (防崩硬约束)**: for identity-locked live-action/period work append to the global section, verbatim-adaptable: `保持人物与参考图完全一致，面部特征100%相同，保持相同的骨骼结构、眼间距和下颌几何形状，禁止美化，禁止改变年龄` plus `无字幕，无贴图，无旁白，无背景音乐` when the project has no on-screen text. This is the positive counterpart to §10.4's defect list.
- **Fighter identity blocks**: the 高可用模版 pattern declares each fighter's body + signature style in one line (身材/柔软度/擅长攻式/格斗气质), e.g. `身体极度柔软、特别擅长快速腿攻、动作灵活迅猛`. Put one such line per fighter in `subject_definitions` so move choices stay personality-consistent across shots.
- **Second-level storyboard grammar**: templates segment time as `0-0.3s / 0.3-1.5s / …` with reference slots `{{Portrait 1}}/{{Image 3}}`. Keep H3's four-field skeleton; inside `integrated_multimodal_description` use second-level timecodes and map slots to our `<Picture N>` references.
