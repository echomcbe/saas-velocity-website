# How to make one creature

**Read MAGIC.md first. The person found the creatures too close to real animals; magic comes first now, and MAGIC.md wins wherever this guide disagrees.**

You are the artist of ONE creature for a cinematic creature game. The person this is for wants it to look like a work of art: polished, purposeful, unique. They loved the fire dragon (`creatures/fire.py`, picture `/tmp/claude-0/s/398885315569/scratchpad/work/fire_new/hero.png`): strong pose, huge clear silhouette, a face full of character, layered detail that all belongs to one idea. That is the bar. They hated: robots and metal, dog-like sameness, round doll eyes, toy faces, basic smooth bodies, messy detail that hides the face.

Your creature is one line in `game/data/roster.txt` (class|n|lives|animal|look|its ring|colours|why it belongs to its class). You build **stage 3**, the full-grown end-game form.

## 1. Think like an artist first (write this as the docstring of your file)
1. **One idea.** One sentence: the animal + how it really lives + its element + its personality. Every single part must serve that sentence. If you can't say why a part is there, it goes.
2. **Magic first, animal second.** It is a magical being that chose an animal's shape. People must recognise the animal FAMILY (from the face, one famous feature and the way it moves), but nobody may mistake it for the real animal: new proportions, new outline, unreal colours, and a body that partly IS its element or its story. See the three tests in MAGIC.md.
3. **Its ring.** Every creature carries its own ring in its body (see the roster line). It must look grown, not stuck on.
4. **One shape motif** (curve, blade, circle, petal ...) repeated in big, medium and small.
5. **Flow.** Plates, locks, feathers and markings follow lines that run from the face along the body to the tail. Ordered rows that grow and shrink gradually. Nothing scattered at random.
6. **Focus.** Strongest contrast at the eyes, then the ring, then everything else. About 60 % of the body stays calm so the detail counts.
7. **Colour 60 / 30 / 10.** One main colour, one second colour, one small bright accent (the only thing that glows). Dark next to light around the face. Skin, fur, horn and feather must look like living material. Never chrome.
8. **Pose = personality.** Head turned, weight shifted, tail or neck in an S-curve, never standing stiff like a toy. A bit fierce or proud, still loveable.
9. Familiar in spirit to what people love in Pokemon and Palworld, but never a copy of an existing one.

10. **Alive, like meeting it in the game.** The picture shows the living being the way a player would find it: a pose it could really hold (watching, walking, gliding, hovering, resting), balanced, joints bent cleanly, neutral daylight, plain background. Natural means a natural POSE, not a natural animal.

## 2. Build
Copy the header of an example, save as `creatures/<class>_<nn>.py` (`ice_07.py`, `fire_L1.py`). Read `plans.py` fully (it is the toolbox, ~300 lines) plus the example closest to your body plan:
`electric_01` upright ape, `sky_01` bird with feather wings, `poison_01` snake, `water_02` swimmer, `electric_03` insect, `fire.py` (dragon: `blade`, `plate`, `rows`, horns, flames, membranes), `leaf.py` stag, `light.py` lion, `dark.py` wolf (older style, four legs with fur).
Axes: metres, y up, the animal faces +z, you build the right side (x > 0) and it is mirrored. Head parts use `h(x, y, z)`: head units from the middle of the skull. Order: body plan, head, `K.look(...)`, `h = K.h; K.freeze()`, then added parts, `K.coat(...)`, `K.pose`, `K.save()`. `K.hit(origin, direction)` gives the skin point and normal: root every part with it, slightly under the skin. If a tool is missing, write a small function in your own file (numpy is fine). **Never edit plans.py, hero.py, kit.py, forge.py, stage.py or anyone else's creature**; report library bugs instead.
Useful: `K.around(line, ts, angles, ...)` ordered rows on neck / back / tail, `K.blade` sculpted spikes and fins, `K.leaf` feathers / leaves / petals / bolts, `K.lock` and `K.tuft` fur clumps and plates, `K.teeth` teeth in the lip line, `K.ringof` rings, `K.crystal`, `K.skinwing`, `K.wing`, `K.bugwing`, `K.finsheet`, `K.m_*` painted marks (`m_line` for elegant lines, `m_ring`, `m_swirl`, `m_stripes`, `m_spots`, `m_region`, `m_head`), `K.sheetfn[pal] = f(P, u, t, c, e)` to paint pictures on membranes.
Pose: bone -> [pitch, yaw, roll] in radians. Positive pitch = nose down, positive yaw = turns to +x (towards the camera side). `K.lift` = metres above the ground for swimmers and fliers.

## 2b. Never goofy
The person said some designs look goofy and "not fully there". These are the causes; check each one in every round:
- **Tube limbs.** Real legs and arms swell and narrow: shoulder, forearm, thigh and calf muscles, then thin wrists and ankles with visible bone. Look at the outline of each leg: it should be a rhythm of curves, never a sausage.
- **A person in a costume.** Animals keep animal posture: chest forward, neck angled, elbows back, knees and heels where that animal has them.
- **Wrong head size or an empty face.** The face needs planes: brow, eye socket, cheekbone, muzzle bridge, nose, lip line, chin. Eyes sit in the sockets under a brow, not on the surface like stickers. Smirks, wide flat lips, buck teeth and crossed eyes are goofy.
- **Props instead of anatomy.** Discs, hoops and sticks that look clipped on. Let it grow: thicker root, a collar of fur, scale or bark round the root, the same material and colours as the body near it.
- **Every part the same size.** Vary boldly: one huge feature, a few medium, many small.
- **Unfinished zones.** Belly, inner legs, neck underside, rump, feet: each needs its texture, its transition and at least one designed line.
- **Toy colours.** Flat, even colour everywhere. Use rich gradients along the body, depth in the shadows, thin parts lit from behind, light gathered where the magic is.
- **Balance.** The weight must hang over the feet. If it would fall over, change the pose.
Final test: put your hero picture next to the dragon's. If yours looks like it comes from a cheaper game, you are not done.

## 3. Look, fix, look again
`./draft.sh ID "hero face" 30` builds and renders in about a minute (the machine is shared, waiting is normal; run it with a 10 minute timeout). Picture: `/tmp/claude-0/s/398885315569/scratchpad/work/ID_new/now.png`. Open it with Read EVERY time. `SKIP=1` before it only renders again. Views: `hero face side back`. Thin triangle lines on the skin appear only in drafts. Other files you need go in `/tmp/claude-0/s/398885315569/scratchpad/work/ID_new/`.
Rounds: (1) silhouette, proportions, pose. (2) the face, until it is great. (3) detail and colour. (4) polish using `side back` and `hero face`. Plan on 5 to 7 rounds; be your own harshest critic, compare with the dragon picture. When something looks wrong, find the cause and fix it, don't cover it.

**Polish list. Every line must be true before you finish:**
- Both eyes whole, clean-edged and seated in the face; no lock, plate or brow cuts through them; pupils visible and aimed; expression fits the personality; the face looks good from the front AND three quarters.
- Mouth closes or opens cleanly; teeth small, rooted in the lip line, none floating, no denture look.
- Mouth only drawn, not cut (`K.mouth(...)` and then `b.p.pop()`): write `K.mz = (9., 9.)` right after it. plans.py line 322 paints a dark inside and a lip from `K.my` and `K.mz` even when the cut is gone, and that shows as a dark smear beside the drawn line.
- Every part is attached: no gaps, nothing floating by accident, nothing stabbing through a neighbour, no lumps or melted joints where parts meet, no flat cut ends.
- Rows are even; tips are clean points; markings have smooth edges, no blotches, no stripes that jump.
- Legs, hands and feet have real anatomy and stand on the ground; claws and hooves sit on the toes.
- Side and back are designed too, not empty.
- No bare plain areas that look unfinished, no noise that looks dirty. Colours rich, not grey, not neon all over.
- Someone seeing it for one second says "what IS that? I want it", and then knows its animal family and its class.

Then `./final.sh ID AZIMUTH` (full quality, 2 to 5 minutes, 10 minute timeout), Read both pictures in `work/final/`, and fix anything that shows up only there. Under 130,000 triangles.

## 4. Report (under 120 words)
Creature name (invented, 2 to 3 syllables, not an existing Pokemon or Pal), the one idea, how the ring is built in, what is still weak (honestly), any library bug with the line. Never run git. Never use picture generators or the internet for models.
