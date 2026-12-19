# H3 Ref2VA Example｜羊二蛋·修罗破劫

> Demonstration compiled from the user's supplied brief. Reference image order: image 1 is the actual opening composition/keyframe; image 2 is character identity reference only. The user explicitly requested no BGM, no dialogue and no narration, so music is N/A. Confirm the actual ComfyUI reference-port order before execution.

## Reference manifest

| User reference | H3 label | Meaning | Retain | Exclude |
|---|---|---|---|---|
| Reference image 1 / #193 | `<Picture 1>` | Opening composition and battlefield staging in Shot 1 | low-angle framing, ground-bracing pose, battlefield layout, blue lightning blade and color contrast | any armor that would replace the user's original costume |
| Reference image 2 / #194 | `<Subject 1>` | Yang Erdan's character identity and base costume | brown curved horns, short black hair, cream fleece, drooping ears, facial proportions, brick-red outfit, ivory crossed collar, dark green sash, dark trousers and tail | reference image's background, lighting, pose and unrelated accessories |

## Final H3 prompt

```text
subject_definitions
<Subject 1>: Yang Erdan, a small anthropomorphic sheep warrior with brown curved horns, short black hair, soft light-cream fleece, drooping sheep ears, thick eyebrows, the original facial structure and body proportions, a brick-red traditional outfit with an ivory crossed collar, a dark-green waist sash, dark loose trousers and the original sheep tail. Retain these identity and costume anchors throughout the clip. Small battle damage, dust and limited protective pieces may be added without replacing the original garment design.
<Picture 1>: The actual opening-frame composition and battlefield staging: an extreme low-angle wide view, one hand braced against broken black rock in the foreground, the other arm raised with a blue lightning-charged curved blade, fractured volcanic ground, dark-red lava fissures, suspended chains, skull-like battlefield ornaments, rolling black clouds and cold white sky light. This label controls the opening frame and environment, not the character's identity.

summary
[reference generation + keyframe completion] Create a 15-second, 16:9 dark Eastern mythic fantasy action shot with one continuous camera take, preserving the opening composition and Yang Erdan's identity while developing a chained charge, slash, heavy lightning strike and final warrior stance.

retention_analysis
<Picture 1> (appears in [Shot 1]): fully_preserved - Preserve the extreme low-angle opening composition, hand-braced starting pose, battlefield layout, blue lightning blade and cold-blue versus dark-red color contrast; do not let its armor details replace the character's original clothing.
<Subject 1> (appears throughout [Shot 1]): fully_preserved - Preserve the sheep character's horns, ears, fleece, face, proportions, base costume colors, sash, trousers and tail. Allow only restrained dust, tears and localized armor additions; do not transfer the source background or its pose.

detailed_description
High-end cinematic 3D animation in an Eastern dark-mythic battlefield, with physically grounded body mechanics, fractured volcanic rock, cold blue-white lightning, deep black clouds and restrained dark-red molten glow. Maintain a single continuous extreme-low-angle tracking take with one coherent camera path and stable character identity.
[Shot 1] At 00:00, <Picture 1> is the exact opening composition. <Subject 1> crouches low, one hand gripping a broken rock in the foreground and the other holding a large curved blade wrapped in blue lightning above and behind the body. The bracing fingers tighten; small cracks and loose grit spread from the palm. The character lifts the head with a hard focused stare, shifts weight from the planted hand into both legs, then drives upward from the ground. From 00:02 to 00:06, the character leans forward and accelerates into a charge, the legs alternating naturally while the shoulders, waist and weapon arm coordinate one forceful horizontal slash. The blade travels across the body in one clear arc; blue electrical light follows the blade path and cuts through the dark mist. Loose stones and sparks scatter along the slash direction. The camera tracks backward from the character's front at ground level, maintaining strong foreground parallax from passing debris, chains and distant rock formations. From 00:06 to 00:08, the character lowers the center of gravity, plants the lead foot, uses the residual waist-and-shoulder rotation to recover the blade into an overhead striking path, then makes one compact forward leap. The camera continues its retreating path and begins a smooth lateral avoidance move without reversing direction. At 00:08, the blade hits the broken ground in one decisive downward strike. Blue-white electrical arcs burst outward across the rock surface; the ground fractures along the force direction, dark-red lava fissures extend into the distance, and rock fragments lift and scatter with visible impact momentum. The lightning briefly illuminates <Subject 1>'s horns, face, fleece and original brick-red costume. From 00:10 to 00:13, the character lands with both feet, bends the knees to absorb impact, leans forward briefly, then rises as residual electricity crawls over nearby stones. The chains continue trembling while debris falls and the dark cloud layer rolls overhead. The camera gradually returns toward a frontal low-angle position. From 00:13 to 00:15, <Subject 1> stands firmly in the shattered battlefield, holding the curved blade diagonally at one side. The character raises the chin and fixes a stern gaze ahead. Cold white sky light outlines the horns, ears and shoulders as the last small blue arcs fade. The camera makes one restrained low-angle push-in and settles into a stable medium close-up for the final half-second. No cut, hidden cut, transition, teleportation, extra leap or spinning aerial rotation occurs.

overall_soundscape
Low battlefield wind and distant chain rattling continue throughout. The bracing hand grinds against rock, boots strike and scrape the ground, cloth and ears flutter in the charge, the blade produces a sharp air-shear, fractured stone crashes outward on impact, debris falls and small electrical crackles decay into the wind. No dialogue, no narration and no human vocalization.

non_diegetic_music
N/A
```

## Notes

- A single `[Shot 1]` is used because the user explicitly requires one continuous camera take. Time phrases describe internal action phases, not cuts.
- The shot time budget is a director's plan, not guaranteed frame-accurate control. The actual H3 runtime and input workflow must be checked.
- This is a format demonstration, not evidence that the local H3 workflow has been executed or that the video will reproduce every requested event perfectly.
