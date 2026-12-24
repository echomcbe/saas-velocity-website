# Session map: what is open (24 Dec, 01:30 UTC)

Saving usage (order of the person): one tester on Sonnet for all checks and pictures; at most three builders at a time (Halo, Stair, Lanternport); reports only when something is finished or needs a decision.

## Finished and in main
Underleaf (elderwood), Stiltham (mirefen), Saltwell (sunscar), Hangnest (stormbreak), Tumbledown (empire), The Patience (deep), The Breaking Wave (still_wave). Far forms: these, and Kilnfoot (cinderhorn).

## In work
- **Halo** (halo*.js, registry line arena_halo): Aeonyx is the LIVING RING. Asleep: circle, outside radius 22.5, inside 16.5. The 168 rings of halo_bed.js lie at 27.6 to 32.4 m, unchanged. Ring-shaped mould in the floor (16.5 to 23 m, .7 deep), middle 15 m level and free, ember light out of the mould at night; twelve patches of ground with the class signs at 38 to 46 m, order RAINBOW, spots { kind: 'sign', n, cls }, gates behind them at the same angles; broken arcs of shed horn, hanging stones. The great ring in the sky is a horn he once shed; nobody says so. At the end: bake_built --only=arena_halo,halo.
- **Stair to the Stars**: pushed, main looks at it. Open: top against the real black sky; cinder cracks look drawn (too straight); a rest spot between n 3 (558 m) and the top; one more real walk after the last changes; far form not needed (own far form in stair_far.js).
- **Lanternport** (lanternport*.js, registry dig [[192, 64, 26, 9, 2]]): no door that leads nowhere (516 of 877 leaves counted, balconies included), ten to fifteen more rooms, then five pictures, far form, commit.
- **Breaking Wave**: finished, pushed. Later perhaps: foam bubbles very close up, threads beside the boat less angular.

## Next
- Land forms, who builds what (agreed with main). Main, open country: spike fields, lava blisters, ice needles, frozen waterfalls, dunes, salt pans, basalt columns, split crags, root arches, giant stumps, terraces, hedgerows, reed islands, mire sinkholes, coral towers, rock pools, flower hills, hollow ways, standing slate, fog hollows. Map, now 26 Dec 16:00 UTC, at arenas, landmarks, caves and floating islands: petrified wood, sinkhole with a lake inside, giant arch, mushroom caves, crystal caves, hanging gardens, tilted slabs, geysers, and one of its own for every island.
- Left over from the test (small): Lanternport at low, two rooms slightly over the limit (widow 319 calls, The Late Supper 1.36 M); lock gate being walked again; the wide story camera at halo_gate, angle 2, stands against the horn.
- **Wish of the person (24 Dec):** "Just the more variety in the map, the better, with the villages, the map, the trees, the terrain, the grass, the rocks, like spikes and snow and rain and all these different things". So every arena, landmark, cave and floating island gets a land form of its own: stone spikes, ice needles, columns, arches, sinkholes, terraces, petrified wood ...
- Far forms: every village that is finished has one; the wave and Lanternport come later. After any change to a village: `node tools/map/bake_far.mjs <id>`. Weak: pale bars on roofs in Cogspire, faint green triangles on the snow in Warmwater, soft edges on the streams of Seven Masts, plain lids on the round roofs of Kilnfoot. What moves in a far form goes into places/far/more.js.
- Doors that lead nowhere: Saltwell 0 (15 became alcoves, sunscar_parts.js alcove()), Tumbledown 0, Lanternport 0.
- **Candlemine**: a Sonnet helper builds it in `towns/hollowdeep*.js`; the new town stands, the budget comes next.
- **Wish of the person (24 Dec):** many more trees and forests, with variety, placed on purpose; and carry on with the other work now.
- **Woods** (`js/world/flora/woods.js`; map and plan baked by `node tools/map/bake_woods.mjs`, again after every change to land, roads or places): open are the hook lines in place.js (main), new tree kinds (`'new|old'` in the table `L`), a test of fighting and camera inside a forest, darkness inside Mumblewood.
- Tumbledown second round: something giant across the long street, less even paving. Patience second round: higher grass, sea lavender, visible wind; lamp in rooms; wave counter's hut.
- Then arenas, landmarks, caves, floating islands.

## Good to know
- A place is committed together with its registry line only (partial staging); never commit built.bin.
- Surfaces without lamps get zeros for aLamp (view.js), else they glow white.
- Pictures: tools/map/go.sh OUT PLACE QUALITY views; near and far compared: see the tester.
