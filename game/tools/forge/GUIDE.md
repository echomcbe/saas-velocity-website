# Making a ring creature

**Read MAGIC.md first: magic comes before realism, and it wins wherever this file disagrees.**

The bar: someone sees one still image and says "whoa". Mythical, awe-inspiring, believable animal. Stylised realism, like premium creature concept art. Never a toy, a mascot, a muppet, a plastic horse or a plain red dragon.

## What the best creature art does (checked against about 60 popular pieces)
1. **Gesture first.** One sweeping S-curve from nose to tail tip. Stalking, coiling, rearing, landing, turning. Never four straight parallel legs with a level back and a llama neck.
2. **Black silhouette test.** Filled solid black, it is recognisable and exciting. One giant signature piece, everything else supports it.
3. **Dark body, one glowing core.** Around 80% deep, rich darks. Light concentrates at one place (chest, throat, eyes, spine) and fades out along the limbs. Two or three hues at most, one accent.
4. **Believable anatomy under an impossible body.** Scapula, deltoid, triceps, ribs, waist tuck, hamstring, Achilles tendon, knuckles. An impossible animal is believed when its muscles are real.
5. **Detail hierarchy.** Dense detail on head, neck, spine and paws. Calm areas on flank and thigh so the eye can rest.
6. **Rhythm.** Spines, scales, feathers and plates repeat along a curve and change size: big, medium, small. Never evenly spaced or equal.
7. **Taper everything.** Horns, tails, streamers and claws end in fine points, with S-bends.
8. **The face is a designed object.** Hard planes, brow ridge, cheekbone, bridge, layered plates, deep-set narrow glowing eyes in black sockets, real teeth seated in a jaw. Not an egg with an eye hole.
9. **Material contrast.** Matte hide against polished horn against glowing energy. Thin gold or light inlay follows the muscles.

## What the user has said
- Loved: strong silhouettes, regal scale, armoured faces with narrow glowing eyes, the eclipse, the ring antlers, the standing stones, blossom antlers, wing eyes.
- Hated: round cartoon eyes, soft lips, muppet mouths, faces that look alike, plain or basic designs, smooth plastic bodies, anything too realistic to be fun.
- Every creature has its own personality, and it must show in the pose and the face.
- Water must be a water creature, not a flying one.

## Rules
- Original designs only. Learn principles from the reference sheets; never rebuild a particular artist's creature, a Pokemon, a Pal or a Magic card. If it starts to resemble one, change it.
- Everything is made with this code. No paid tools, no generators, no uploads, no downloaded models.
- Edit only `creatures/<yours>.py`. Shared files (`kit.py`, `forge.py`, `beastlib.py`, `stage.py`, `run.sh`) belong to everyone: put any new helper in your own file. No git commands.
- Budget: under 130k triangles and 8 MB. Rest pose stays symmetrical and standing so the game can animate it; drama comes from the pose text.

## Tools
`./run.sh NAME WORKDIR "hero face side back" 'POSE' AZIMUTH SIZE SAMPLES` builds and renders. Jobs queue (three at a time for everyone), so ask for only the views you need: usually `hero face`. `SKIP=1 ./run.sh ...` re-renders without rebuilding, which is right for pose and camera changes. Quick look: size 560, samples 8. Final: size 1100, samples 32, `TEX=2048`.

Units are metres, y up, facing +z, feet at y=0. Build the right side (x > 0); it is mirrored.
- `beast(...)` muscled quadruped; `regal(...)` older smooth one, do not use for a new body; `floaty(...)` legless; `K.biped(...)` knuckle-walker. All return or set neck and tail points, `K.fr` and `K.bk` joints.
- `K.b.ell(bone, centre, radii, blend, rot(x,y,z))`, `K.b.cap(bone, a, b, ra, rb, blend)`, `K.b.cut(bone, centre, radii, blend, rot)` add or carve flesh. Small blend (.012-.03) = crisp muscle, big (.08+) = soft.
- `mask(at, H, style, ..., crests, fangs, eye2, sculpt)` the armoured face. `sculpt=lambda q, p: ...` adds ridges with `p((x,y,z),(x,y,z), ra, rb, blend)` and carves with `q.cut('head', K.h(x,y,z), np.array([..])*K.H, .004*K.H, R)`. Head units: x out, y up, z forward, eye near (.135,.018,.205), muzzle tip z = .20 + .30*ml. Outlines in `OUTL` are yours to add to (`OUTL['mine'] = lambda m: [...]`, points in (forward, up)). `res=.0045` gives crisper masks.
- `fin(points, widths, bone, mat, flat, up)` blades, feathers, horns; `up` is the thin direction. `lick` flames, `leaf`, `cuff`, `horn`, `orb`, `K.sheet(curves, bones, ...)` membranes, `K.gem`, `K.crest`, `K.ruff`, `K.tuft`, `K.on(origin, dir)` finds the skin, `K.top` finds the back.
- **Vertical sweeps need `up=(0,0,1)`**, otherwise the frame flips and the piece breaks into beads.
- Seat every tooth, spike and plate on real skin with `K.on` / `K.top`, sunk in a little. Nothing may float unless it is meant to.
- Paint: `skin_paint(P, N)` returns colour, relief (metres), roughness, glow. `hard_paint(k, P, s, N, ed)` k = material (7 armour, 3 energy, 4 fur, 6 stone, 8 fin or second skin, 9 petal, 2 tooth), s runs 0 root to 1 tip. `sheet_paint(r, u, t, n, P)`. Useful: `scales`, `fur`, `cracks`, `noise3`, `band`, `line(points, width)` glowing inlay on the skin, `curl` spirals, `mix`, `smooth`.
- The paint functions still contain branches for other creatures. Delete what you do not use.
- Glow above about 0.8 on a light colour turns pastel and milky. For rich fire or neon use a dark saturated base and glow of .2 to .45, and let only the very core go near white.

## Pose text
JSON of bone to [pitch, yaw, roll] in radians, parents first. Positive pitch tips the nose down and swings a leg back; negative swings it forward. Bones: root hips spine chest neck head jaw tail0-4, fa/fb/fc + L or R (fore), ba/bb/bc (hind), wa/wb/wc (wings), halo. Keep feet near the ground. Positive `jaw` pitch opens the mouth.

## Each round
Render, open the images, and compare them with the reference sheets as a hostile art director would. Write down the three worst things. Fix those, biggest shape first, detail last. Stop when you would put it on the box.


## Patterns in the most loved designs (study of 30 popular Pokemon, 24 popular Pals, about 100 popular artworks)
Principles only. Never copy a creature, a marking layout or a specific artwork.

1. **One exaggerated feature carries the design.** A single horn, tail fan, blade, scarf or crest, far bigger than nature allows. Everything else is quieter so it can win. Name yours in one phrase; if you need two, cut one.
2. **It reads as a solid black shape.** Look for gaps of empty space between limbs, neck, tail and wings. If the outline is a blob, open the pose or thin the waist.
3. **Two main colours and one accent.** The accent covers under about 10% of the body and repeats in 3 places (eyes, one body mark, tail or claws) so the eye travels.
4. **Big, bold, few markings.** Rings, bands, a chest panel, a face stripe or wing eyes, each large enough to read from across a field. No scattered small noise.
5. **The face is framed.** A hood, mane, ruff, crest or collar sits behind it, in a contrasting value.
6. **Eye size sets the mood.** Small, angled and shadowed for awe. Large only for a cute stage 1.
7. **Hard against soft.** Plate beside fur, crystal beside smoke, bone beside silk. One contrast per creature.
8. **Calm areas matter.** Detail sits at head, neck and signature piece. Flanks and thighs stay simple.
9. **Attitude is visible.** The pose and brow alone should tell you its personality.
10. **Same line, same clue.** One mark or shape from stage 1 must still be there, bigger, in stage 3.


## Living skin, not robots (user feedback, applies to everyone)
The user said the bodies look "a little too metallic, like robots". kit.py now makes organic surfaces matte, porous and uneven by itself (`K.alive`, default 1; use .5 for wet creatures, never 0), and stage.py has softer light. Rebuild to get it. Your part:
- Flesh between the armour. At least half of the body should be hide, fur, feather, scale or bark, with plates growing out of it, not bolted on.
- No straight rods, no evenly repeated identical parts, no perfectly parallel edges. Vary size, angle and spacing. Bend everything a little.
- Joints are soft: skin folds at neck, elbow, armpit, knee and wing root, and visible muscle and tendon.
- Faces are alive: eyelids, lips, gums, nostrils, wrinkles round the eyes. The mask should look grown, like horn or bone.
- Colour drifts: warmer where blood is near the skin, darker in folds, paler on worn edges. Never one flat colour.
- Shine only on eyes, wet mouths, claws and real crystal.


## Readable first (user feedback, applies to everyone)
"Detailed, but not over-detailed, where you can barely make out the face or what it actually is."
- **Thumbnail test, every round:** shrink hero.png to 110 pixels and look at it. You must be able to say what animal it is, where the head is, and see both eyes or the face plane. If not, remove detail, do not add any.
- The head is the clearest thing in the picture: nothing crosses in front of it, it is lighter or darker than what is behind it, and it takes up at least a sixth of the creature's height.
- Three levels only: one big shape, a few medium shapes, fine texture that you notice up close. No fourth layer.
- At least 40% of the body is calm: plain fur, hide or feather with soft shading.
- Glow in at most three places. Loose bits, sparks and floating pieces: fewer than ten.

## What each class should feel like at first glance
Fire: furnace and royalty. Water: deep, sleek, flowing. Ice: heavy silence. Earth: old and weathered. Leaf: quick and alive. Magic: theatre and stars. Sky: real feathers, wide wings, open air. Electric: twitchy living animal, never a machine. Fairy: graceful, soft pastel light, jewel eyes, quiet power. Poison: glamorous warning colours, never gross. Light: radiant white and gold, glowing from within. Dark: moonlit night, mystery and loyalty, never demonic, no skulls, blood red or gore.


## Familiar first, then one twist (user direction, overrides anything above that disagrees)
The user wants what makes the best monster games work: "similar, but slightly different", with "some familiarity to it". People must know what the animal is within one second.

**Design**
- Start from ONE real or legendary animal everybody knows: wolf, dragon, lynx, stag, lion, cobra, eagle, snow leopard, rhino, fox, sea dragon, sphinx cat. Keep its true proportions, stance and head shape.
- Add its element through one or two bold twists that change the outline (lightning-bolt ears and tail, a leaf mane, crystal horns, a flower hood). Never more than two.
- No extra eyes, extra legs, insect parts, exposed gums or body horror. If someone asks "what is that supposed to be?", it failed.
- These are END-GAME forms: tall, long-legged, deep chest, narrow waist, head held high, calm and dangerous. Not a toddler, a lizard doing a splits or a grinning toy.
- Never rebuild a specific Pokemon or Pal: no copied marking layout, no copied combination of features. Shared animal and shared element are fine, the rest is ours.

**Modelling, as the best stylised monster games do it**
- Big, clean, smooth forms with a crisp edge where two forms meet. The eye reads three or four masses: head, chest, hips, signature piece.
- Skin is nearly plain. Colour does the work: two large flat areas (back and belly) with a clean border, plus one accent. No mottling, pores, wrinkles or small scales visible at full-body distance. Use `K.alive = .25`.
- Fur and feathers are big chunky pointed locks in a few layers, large ones first, never hundreds of strands or thin spikes.
- Limbs taper cleanly into neat paws or claws. No knobbly joints, no lumps.
- Eyes: clear shape, two-tone iris, hard dark lash line, clearly visible at 110 pixels, looking at the player with intent. Mouth closed or slightly open, never a mouth full of gum.
- Matte everywhere. Shine only on eyes, crystal and the one glowing accent.
- Judge it in bright daylight (`stage.py` default). If it only looks good in the dark, it is not finished.
- Work from the concept picture you were given: match its outline and colour blocks first, then improve on it.

## The new base: `hero.py` (use this for every creature from now on; `creatures/dark.py` is the worked example)
Read `hero.py` and `creatures/dark.py` completely before writing. Rewrite your `creatures/<class>.py` from scratch on it; do not carry old code or the old design over.
- `K = Hero('name')`, `K.body(...)` legs, trunk, tail, bones. `K.canine/K.feline(...)` heads in head units. Other heads (deer, dragon, rhino, bird, snake) you sculpt yourself the same way with `K._c` (tapered limb), `K._e` (ball) in head units and `K.b.cut` for the mouth. `K.ear`, `K.decal` (drawn eye with a real lid). Then `K.freeze()`, then fur: `K.lock`, `K.mane`, `K.brush`. `K.claw`. Paint in `skin_paint` with `K.furmap(P)` (which lock, root to tip, crease). `K.done(out, tex, skin_paint, hard_paint)`.
- `K.b.slab(bone, a, b, ra, rb, normal, flat, k, 1, 1)` is one sharp-edged blade segment: good for fur, feathers, leaves, petals, flames and crystal-like shards, all part of one solid sculpture. Chain 5 to 8 of them along a curve.
- Wing membranes: `K.sheet`. Hard shiny things (horn, crystal, claw, hoof): `K.hard(points, radii, material, bone)` or `K.gem` / `K.blade`.
- Build and look: `DRAFT=1 ./show.sh <class> "hero face" 36` then open `now.png` in your work folder. Pose text goes in `pose.json` in that folder. `SKIP=1` when only pose or camera changed. Never raise a leg so far that chest fur stretches.
- Lessons from the wolf: too many short rows of locks look like a pine cone, so use few long rows (length at least five times the width) with low lift. Head must be big enough to read (H about .74 to .85 for a 1.1 m shoulder). Keep markings few, with clean edges, and only on the front of the face (limit them by z). Round pupils look noble, slits look snaky. Points for stars or gems must be put on the skin with `K.proj`.

