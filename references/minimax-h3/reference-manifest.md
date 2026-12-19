# H3 Reference Manifest｜素材语义绑定表

Use this before writing any Ref2VA prompt. It prevents reference leakage and mistaken label assignment.

## Manifest template

| Input order / workflow port | Asset file | Label | Media | Semantic role | Target shot/time | Retention mode | Transfer exactly | Do not transfer |
|---|---|---|---|---|---|---|---|---|
| 1 | reference_01.png | `<Picture 1>` | image | opening keyframe | Shot 1 / 0.00s | fully_preserved | camera composition, position, environment | source image artifacts not requested |
| 2 | reference_02.png | `<Subject 1>` | image | character identity | Shot 1…N | fully_preserved | face, shape, costume | background and unrelated pose |

This is an example schema only. Actual file/port mapping must come from the user's description or inspected workflow.

## Reference graph

For complex projects, create explicit edges:

`source label → source role → target binding → retention mode → transfer attributes → exclusions → target shots`

Example:

`<Subject 1> → character identity → Yang Erdan in Shot 1 → fully_preserved → horns, fleece, ears, face, proportions, base clothing → exclude source background and source pose → Shot 1`

`<Picture 1> → opening frame → Shot 1 at 0.00s → fully_preserved → low-angle composition, hand braced on rock, battlefield layout → do not redefine character identity → Shot 1`

## Asset count and runtime cautions

The official H3 repository currently documents Ref2VA reference support up to 9 images, 3 video clips, and 3 audio clips; audio inputs must be accompanied by image or video input, and mixed references have a combined file limit. This is a model specification, not a guarantee that every local ComfyUI node, API wrapper or workflow exposes all slots. Always inspect the specific runtime before promising capacity.

If a workflow JSON is supplied:
1. Parse node inputs and links, including actual media input ports.
2. Record each connected input in the manifest.
3. Preserve exact workflow ordering and map it to semantic labels.
4. Distinguish file widget defaults from connected upstream inputs.
5. Report unresolved/disconnected slots rather than inventing values.

If no workflow is supplied, do not claim port-level certainty. Use the user's verbal reference mapping as the source of truth and mark port order provisional.

## Asset contamination audit

For each reference ask:
- Which visible traits must transfer?
- Which visible traits must not transfer?
- Is this a frame anchor, identity reference, style reference, motion reference, or audio reference?
- Does it contain multiple subjects? Which one is relevant?
- Does it accidentally reveal a different costume, environment, face, weapon or lighting state?
- Does it conflict with another asset? Which source has authority for each attribute?

When image A controls frame/environment and image B controls identity, state that division in both definitions and retention analysis. Do not write vague instructions such as “combine reference image 1 and 2”.
