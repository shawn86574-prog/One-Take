# H3 Action Block Starter Library

These are original structural examples created for this Skill. They are **B / draft** until the user renders and approves them. They are not copied from third-party prompt libraries.

They are demonstrations of structure, **not copy-paste templates** — including any fast-paced fight prompt. Build a beat sheet for the actual scene first, then write the prompt from it; reuse stable wording only when the action geometry, weapon mechanics and camera logic genuinely match.

## Block A01 — Weapon bind and counter

- Type: one-on-one melee
- Evidence: B / draft
- Core sequence: attacker initiates a visible weapon line → defender catches/binds the weapon near the guard → brief locked contact → defender rotates the bind into a clear counter line → attacker recoils and exits the exchange in a new stance.
- Camera: medium-wide or medium two-shot; keep both weapons and both torsos visible; one lateral tracking move at most.
- Must specify: weapon count, hand/grip, bind point, who moves whose weapon, end positions.
- H3 prompt skeleton:

```text
[Shot 1] A medium two-shot keeps both fighters and their weapons fully visible. Fighter A drives a single diagonal cut toward Fighter B's upper guard. Fighter B steps just outside the blade line and catches the attacking weapon near its guard, holding a brief, clearly visible bind. B rotates the bind downward and redirects A's blade past the body, then takes one short counter-step that forces A to recoil into a guarded stance. Both fighters remain on their original screen sides as the camera tracks laterally with small amplitude.
```

## Block A02 — Single signature thrust

- Type: one-on-one weapon action
- Evidence: B / draft
- Core sequence: distance and facing established → front foot/hip drive → direct thrust on one line → target visibly evades or blocks → blade reaches a readable endpoint → both fighters settle.
- Avoid: simultaneous unrelated spins, multiple weapon swaps, unexplained teleporting.

## Block A03 — Disarm with visible result

- Type: disarm / control
- Evidence: B / draft
- Core sequence: defender catches or deflects the incoming weapon → close-range leverage is shown → attacker loses grip → weapon visibly leaves the hand and travels through space → weapon lands away from both fighters → attacker reacts to the empty hand.
- Must specify: which hand loses the weapon, trajectory, landing location, who controls the weapon after disarm.

## Block A04 — Heavy ground-impact finisher

- Type: signature heavy strike / VFX
- Evidence: B / draft
- Core sequence: stable approach → visible weight transfer and foot plant → one decisive strike → contact point → one dominant effect spreads from that point → environment reacts along the force direction → attacker absorbs follow-through and recovers.
- Must specify: one dominant VFX; all debris/lightning/dust should originate from the impact and share its direction.

## Block A05 — Knockdown and aftermath

- Type: combat resolution
- Evidence: B / draft
- Core sequence: final hit or failed defense → body loses balance → weapon drops if applicable → stagger → ground contact → dust/debris settles → victor holds a stable final position.
- Camera: preserve enough screen space to show the complete fall; avoid cutting away before the result is visible.

## Block A06 — Two-person paired action (group battle)

- Type: two-versus-two / featured pair
- Evidence: B / draft
- Core sequence: wide shot establishes all four positions → one pair becomes the active focus → the other pair stays in a legible hold/reaction state → one clean assist/intercept → return to a geography-establishing frame.
- Avoid: all four characters performing independent complex moves simultaneously.

## Block A07 — Signature move with VFX weapon manifestation (weapon-lock backdoor)

- Type: signature move / VFX set-piece
- Evidence: B / draft
- Use only when the story explicitly requires multiple weapons as an effect; declare `vfx_weapon_manifestation: true` in the beat sheet and prompt.
- Core sequence: stable stance → one decisive initiation → a clearly non-physical energy/ethereal weapon layer appears on the declared side(s) → the fighter's physical weapon remains the single real weapon in hand → the effect follows the attack path and resolves into one dominant impact → environment reacts along the force direction → all extra weapons dissipate.
- Must specify: physical weapon count/hand/grip; which side manifests VFX weapons; how many and their non-solid style; that they originate from the same attack event; end state after dissipation.
- Avoid: extra weapons rendered as solid duplicate props; using the effect to hide an accidental duplicate or floating physical blade; multiple unrelated weapon effects.

## Block admission protocol

After rendering, attach:
- model variant, workflow revision/hash, prompt text version;
- reference asset manifest and seed;
- output clip and contact sheet;
- manual score for action readability, continuity, contact physics, identity retention, camera, VFX and audio;
- observed failures and revision history.

Only then can evidence status be promoted from B to A.
