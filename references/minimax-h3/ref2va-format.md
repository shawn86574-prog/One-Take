# H3 Ref2VA｜Full-reference prompt format

Ref2VA is not simply “an I2V prompt with more reference pictures”. It requires the prompt to state what each source asset means, what should be retained, and where it applies in the generated timeline.

## A. Exact six-section order

```text
subject_definitions
[definitions]

summary
[task type and high-level result]

retention_analysis
[one retention statement per referenced source label]

detailed_description
[style setup before Shot 1]
[Shot 1] ...
[Shot 2] At 00:03.500, ...

overall_soundscape
[ambience/action/non-verbal human sound]

non_diegetic_music
[score or N/A]
```

Keep each heading on its own line, with its content below. Do not substitute the Base fields.

## B. Label semantics

| Label | Use it for | Do not use it for |
|---|---|---|
| `<Subject N>` | reusable visible entity/attribute: character, prop, costume, scene, action reference, style | a timestamped video frame when it is being used as a keyframe anchor |
| `<Picture N>` | actual frame, storyboard/keyframe or shot-composition anchor | every image file by default |
| `<Video N>` | whole video source for edit/continuation/structure/motion reference | a still or merely a similar style image |
| `<Audio N>` | audio source used for copying or referencing timbre/rhythm/ambience | an assumed track merely because a video contains sound |

Use namespaces independently: `<Subject 1>` and `<Picture 1>` are distinct labels. Number labels by the actual reference order/manifest or by the stable source mapping required by the workflow; do not renumber halfway through the prompt.

## C. subject_definitions

Define only supplied reference assets that are needed by the generation task. State what the label identifies and which properties it controls. For each image-based Subject, specify what should not transfer if relevant (for example: transfer the character's face and costume, but not the source image's background, pose or camera framing).

A reference image used only to define character identity is a Subject. If the same image is also a real frame anchor, it can have a separate Picture role only when the workflow treats it as an actual frame; explain the separate roles to avoid semantic blending.

## D. summary

Use the task type(s) recognized by the official guide, such as `keyframe completion`, `reference generation`, `video editing`, `video continuation`, `audio reuse`, or `audio reference`. Combine multiple task types with `+` when necessary. Do not call something video editing if the source merely supplies motion timing or a still image.

Prefix the summary with the applicable task type(s) in square brackets, for example `[reference generation]`, `[video continuation + audio reference]`, or `[video editing + audio reuse]`. The recognized types are `keyframe completion`, `reference generation`, `video editing`, `video continuation`, `audio reuse`, and `audio reference`. Combine only applicable types with `+`. If directly editing a source video, state that the target video is an edited version of the corresponding `<Video N>`. Do not label an ordinary motion/camera/style reference as `video editing`. Add a concise statement of the requested output and clip duration after the task-type prefix; do not turn summary into a plot synopsis.

## E. retention_analysis

Every referenced Subject/Picture/Video/Audio used in generation must have one explicit retention row. Use exactly the relevant category:

- Visual: `fully_preserved`, `partially_preserved`, `attribute_transfer`, `weak_reference`.
- Audio: `fully_copy`, `partially_copy`, `reference`, `weak_reference`.

Suggested form:

```text
<Subject 1> (appears in [Shot 1], [Shot 3]): fully_preserved - Preserve the character's face, body proportions, hair and costume design; do not inherit the source background.
<Picture 1> (appears in [Shot 1]): fully_preserved - Preserve the opening composition and spatial arrangement as the first-frame anchor.
<Audio 1>: reference - Use only the vocal timbre and delivery characteristics; do not copy the source speech content.
```

Do not create retention entries for entirely new elements invented for the target clip. Do not use one broad line to cover labels with different roles.

## F. detailed_description

Start with one or two English sentences establishing global style, medium, texture, lighting and color rules. Then describe the timeline in playback order.

Each shot should include, as applicable:
- frame/composition/scale and spatial layout;
- every referenced Subject/Video/Picture/Audio label when it first appears and when relevant later;
- action and reaction with explicit direction and causality;
- camera movement and its target;
- environment response and physical consequences;
- dialogue, singing, diegetic sound and timed events;
- eyeline: a concrete target plus screen direction for every visible face; never bare `forward/across/direct`; no lens contact unless direct address is intentional;
- relation to the next shot or final frame.

A label should appear when the referenced thing becomes relevant, not as a detached list of magic tokens. Do not repeat all labels in every sentence.

The reference guide gives 350–500 English words as a general target for many Ref2VA prompts, not a hard limit for every job. For short clips or dialogue-dense clips, prioritize executable detail and fit the duration; do not pad to hit a word count.

## F.1 Eyeline contract (P0)

`<Subject>` reference sheets are identity anchors, not performance anchors: their front-facing eyes must not be inherited. Every shot with a visible face states `gaze_target` and `screen_direction`; the opening `<Picture 1>` must already carry the intended eyeline. If the reference sheet looks into the lens, explicitly override it in `detailed_description` and in the keyframe. Direct address is allowed only when requested.

## G. one-shot rule

If user asks for one continuous shot, detailed_description contains only `[Shot 1]`. Internal time periods may be named in prose, but are not new shot labels. The camera path must be one physically continuous trajectory. No hidden cut, transition, or contradictory reversal.

## H. reference source vs target creation

- A source defines an attribute; it does not force unrelated pixels to transfer.
- An opening picture anchors composition/time; it does not automatically define identity if another reference is explicitly assigned to identity.
- A motion video can define motion while the generated character is replaced; represent the motion source and the target character separately.
- An audio source can transfer timbre without copying its words; state this explicitly.
- If the workflow cannot independently separate these semantics, say so and propose a staged generation or a workflow/port change.
