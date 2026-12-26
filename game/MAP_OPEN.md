# Session map: what is open (24 Dec, 01:30 UTC)

Saving usage (order of the person): one tester on Sonnet for all checks and pictures; at most three builders at a time (Halo, Stair, Lanternport); reports only when something is finished or needs a decision.

## Finished and in main
Underleaf (elderwood), Stiltham (mirefen), Saltwell (sunscar), Hangnest (stormbreak), Tumbledown (empire), The Patience (deep), The Breaking Wave (still_wave). Far forms: these, and Kilnfoot (cinderhorn).

## Plan: places of the three new mythical beings (26 Dec, positions measured, nothing built yet)
World metres, x / height / z. Greybox first, then one Sonnet builder each.
- **Solvesper, the bridge**: middle -1060 / 250 / -20, in the forest between the light land and the dark land (they lie 4 km apart, so the bridge joins no two lands, it stands on the line between them). Two rock legs at z -170 (ground 62) and z +130 (ground 78), span 300 m, deck about 250 high, 34 m wide in the middle for the fight. It runs north to south: whoever stands on it has morning on the east side, stars on the west side. Way up: inside the south leg and round it, start at -1060 / 78 / 160. Sightline by calculation: free from Barleymow (2.5 km) and Lastlight (1.9 km), touches tree tops from the dark arena; needs a far form that is drawn at 3 km. Nearest place 130 m, nearest road 60 m from a leg.
- **Revenyr, the pass**: middle 480 / 295 / -2818, land of ice, a real pass: mountain 83 m higher to the south and 118 m higher to the north at 130 m distance, open to the east, falling away 51 m. Flat ground for the fight: radius 40 with 2.7 m difference. 141 m from the road, 248 m from High Pass. Ring of standing stones at radius 44 to 60, rows of stones to the east and west as the way in; footprints come from the road at High Pass.
- **Vastaryn**: star_stair stays. Middle of the top stone 3707 / 650 / -3226, radius about 43 (bites in the rim down to 35), hollow 2.3 m. For a whale of 60 m: body middle about 40 m above the stone (height 690), free circle of 45 m around it; the broken pieces hang up to 17 m above the rim and stay below it. To be checked with a box of that size in the greybox.
- For the gathering helper: leave free walls for ore at the bridge legs and in the rock south of the pass.

## Queue (26 Dec; at most two builders at a time)
1. **Greybox of the bridge** (Solvesper), next free builder. Position accepted by main. Passes when: from Barleymow and Lastlight the arch reads as one clear shape against the sky at medium; one can walk from -1060/78/160 up to the deck; the fight area is free, 34 m wide.
2. **Candlemine, second round** (passed by main, small, then finished): (a) glow at night a third lower, ground between the candles falls into blue, night never brighter than day; (b) furnace pillars and rugs in feltdoors and keeper warm yellow with readable drips, no pure white; (c) big candle walls at arm's length: runs of wax, drip edges, finger marks, soot above windows, niches with little candles; (d) veins on the cave roof fewer, longer, of uneven thickness like roots or rivers, half as bright, slow; (e) wax without brown grain, lighter and warmer near the flame, darker at the foot. Same camera spots as review/sheets/candlemine_*.jpg, old and new side by side. The veins may belong to a file of main: ask first.
3. Tumbledown second round, after The Patience has passed.
4. Greybox of the pass (Revenyr), box test for the whale on the top stone.

## In work
- **Halo** (halo*.js, registry line arena_halo): Aeonyx is the LIVING RING. Asleep: circle, outside radius 22.5, inside 16.5. The 168 rings of halo_bed.js lie at 27.6 to 32.4 m, unchanged. Ring-shaped mould in the floor (16.5 to 23 m, .7 deep), middle 15 m level and free, ember light out of the mould at night; twelve patches of ground with the class signs at 38 to 46 m, order RAINBOW, spots { kind: 'sign', n, cls }, gates behind them at the same angles; broken arcs of shed horn, hanging stones. The great ring in the sky is a horn he once shed; nobody says so. At the end: bake_built --only=arena_halo,halo.
- **Stair to the Stars**: pushed, main looks at it. Open: top against the real black sky; cinder cracks look drawn (too straight); a rest spot between n 3 (558 m) and the top; one more real walk after the last changes; far form not needed (own far form in stair_far.js).
- **Lanternport** (lanternport*.js, registry dig [[192, 64, 26, 9, 2]]): no door that leads nowhere (516 of 877 leaves counted, balconies included), ten to fifteen more rooms, then five pictures, far form, commit.
- **Breaking Wave**: finished, pushed. Later perhaps: foam bubbles very close up, threads beside the boat less angular.

## Next
- Land forms, who builds what (agreed with main). Main, open country: spike fields, lava blisters, ice needles, frozen waterfalls, dunes, salt pans, basalt columns, split crags, root arches, giant stumps, terraces, hedgerows, reed islands, mire sinkholes, coral towers, rock pools, flower hills, hollow ways, standing slate, fog hollows. Map, from now on, at arenas, landmarks, caves and floating islands: petrified wood, sinkhole with a lake inside, giant arch, mushroom caves, crystal caves, hanging gardens, tilted slabs, geysers, and one of its own for every island.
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
