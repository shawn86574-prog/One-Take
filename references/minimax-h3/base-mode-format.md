# H3 Base Modes｜T2VA / I2VA / FL2VA / L2VA

This guide covers the three base prompt fields and their mode-specific opening instruction. Preserve field names and order exactly.

## A. Three-field structure

```text
integrated_multimodal_description: [Shot 1] ...

overall_soundscape: ...

non_diegetic_music: ...
```

- `integrated_multimodal_description`: visual style, scene, subjects, composition, action, reactions, camera, cuts, speaker/lyrics, diegetic audio and timed sound events.
- `overall_soundscape`: ambience, physical action sounds and non-verbal human sounds over the whole clip. Do not repeat dialogue, singing or diegetic music already in the main description.
- `non_diegetic_music`: background score audible to the audience but not to characters.

Field order is fixed. Field name and value begin on the same line. Put one blank line between fields.

## B. Mode-specific first line

### T2VA

No image-alignment instruction. Start directly with `integrated_multimodal_description:`.

### I2VA

The prompt's first line must be:

```text
For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.
```

Then one blank line, then the three fields. `<Picture 1>` is the actual opening frame. Begin the shot from the pictured pose/composition and describe what happens next; do not write a second inconsistent opening.

### FL2VA

First line format:

```text
How the reference pictures align with the target video — Picture 1 (from Shot 1) aligns with the 0.00-second mark of the target video; Picture 2 (from Shot N) aligns with the S.SS-second mark of the target video.
```

Use the actual final shot number and effective target duration. The prompt then has one blank line and the three base fields. Normally describe one continuous shot unless the user explicitly requests cuts. Ensure the final shot lands on Picture 2.

### L2VA

First line format:

```text
How the reference pictures align with the target video — <Picture 1> (from [Shot N]) aligns with the S.SS-second mark of the target video.
```

`N` is the actual final shot and `S.SS` is the effective target duration formatted to two decimal places. Then one blank line and the three base fields. Picture 1 is the final frame, not the opening frame.

## C. Shot notation

- First shot is `[Shot 1]` and has no timestamp.
- Later shots use `[Shot 2] At 00:03.500, ...` with strictly increasing cut times inside the clip duration.
- Timestamps represent shot/cut boundaries, not arbitrary paragraph decorations.
- A one-shot/one-take clip contains only `[Shot 1]`. Describe internal action phases inside the same shot; do not invent additional Shot labels to imitate a timecode storyboard.
- Add a cut only when viewpoint, time, space, information or story state changes. For subtle reframing, describe camera movement instead.

## D. Camera vocabulary

Use a natural English sentence. Common official terms include: Zoom In/Out, Push In/Pull Out, Pan Left/Right, Truck Left/Right, Tilt Up/Down, Pedestal Up/Down, Arc Shot, Tracking Shot, Static Shot, Shake Slightly/Strongly, POV, Roll Clockwise/Counterclockwise.

Amplitude may be described as `with small amplitude` or `with large amplitude`; speed as `at slow speed` or `at fast speed`. These are descriptive tools, not mandatory tags. Do not stack incompatible directions. State the target/subject the move serves.

## E. Sound field requirements

`overall_soundscape`: normally 1–4 concise English sentences in one paragraph. Cover room/landscape ambience, physical action sounds and non-verbal human sounds. Do not repeat dialogue, singing or diegetic music. Use `N/A` only when the user requests complete silence across the whole clip.

`non_diegetic_music`: normally 1–3 concise English sentences. Specify instrumentation/timbre, speed/tempo feel, rhythmic pattern and dynamic changes. Avoid abstract mood adjectives as the only description. Use `N/A` when no score is wanted.

## F. Dialogue notation

- Assign speaker IDs by order of first vocal event: `(S1)`, `(S2)` etc. Keep an ID stable across shots. A character that never speaks/sings gets no ID.
- Speaker identity/voice characteristics/action/delivery go outside `<d>`.
- Inside `<d>`, put only language tag plus exact spoken text: `<d>[Chinese] 你来了。</d>`.
- Preserve provided wording and punctuation exactly. If adaptation or translation is requested, show the translated version as user-approved dialogue; do not silently rewrite.
- Voiceover wording uses the exact phrase `says in an off-screen voiceover`; immediately state that the corresponding on-screen character's lips remain closed.
- When one line crosses a cut, mark the connected points with `<scenetrans>` and state that audio continues uninterrupted. If the final utterance is truncated by clip end, use `<cutoff>`.
- On-screen readable text appears in double quotation marks and preserves exact spelling/punctuation.

## G. Eyeline lock (P0)

Any shot with visible eyes must state a concrete gaze target and screen direction. Bare `forward`, `across`, `ahead`, `direct`, `stares` defaults to lens contact.

Required in the shot sentence:

- target: a person, object or off-screen point (`Hiko's sword hand`, `the snow beyond the door`);
- screen direction: `screen-left`, `screen-right`, `up`, `down`, or `past the lens toward X`;
- head/eye relation: `head turned a quarter screen-right, eyes only shift further`;
- camera relation when needed: `off-screen screen-left`, `over the shoulder`, `behind camera`.

Good: `His eyes stay fixed on Hiko's sword hand, off-screen screen-right; his head turns a quarter toward screen right.`

Bad: `His eyes remain fixed forward.` / `He looks directly across.` / `eyes direct.`

Direct address to the lens is allowed only when explicitly requested (host, monologue, POV reverse); otherwise it is a P0 defect. Prefer a positive target over repeating `lens/camera`: a negation alone is weak and can re-introduce the concept. Reference sheets provide identity, not eyeline; the opening frame or a dedicated performance reference defines the gaze.

## H. Example: one continuous shot, no speech, no score

```text
integrated_multimodal_description: [Shot 1] Cinematic 3D animation, an extreme low-angle wide shot begins with the character crouched over broken volcanic rock, one hand braced against the ground and the other holding a lightning-charged curved blade overhead. The character drives upward from the planted hand and legs, then accelerates forward into one horizontal slash. The camera tracks backward at low height, maintaining the character in the foreground as sparks and loose stones pass close to the lens. Without cutting, the character transfers the slash's rotational momentum into a compact overhead recovery, leaps forward, and brings the blade down in one decisive strike. On impact, blue-white electrical arcs spread across the ground and fractured rock bursts outward along the force direction. The camera continues along its original retreating path and makes a smooth lateral avoidance move, never reversing direction. The character lands with bent knees, absorbs the impact, rises into a stable stance and holds the blade at the side as the camera gently pushes toward a final medium close-up.

overall_soundscape: Low battlefield wind and distant chain rattling continue beneath the action. Gravel scrapes under the bracing hand and boots, followed by rushing cloth, blade air-shear, rock fracture, a heavy ground impact, scattering debris and residual electrical crackle.

non_diegetic_music: N/A
```

This example is a format illustration only. Preserve the user's actual sound, dialogue and shot requirements rather than copying its defaults.
