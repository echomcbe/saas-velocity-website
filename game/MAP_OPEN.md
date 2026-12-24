# Session map: what is open (24 Dec, 01:30 UTC)

Saving usage (order of the person): one tester on Sonnet for all checks and pictures; at most three builders at a time (Halo, Stair, Lanternport); reports only when something is finished or needs a decision.

## Finished and in main
Underleaf (elderwood), Stiltham (mirefen), Saltwell (sunscar), Hangnest (stormbreak), Tumbledown (empire), The Patience (deep), The Breaking Wave (still_wave). Far forms: these, and Kilnfoot (cinderhorn).

## In work
- **Halo** (halo*.js, registry line arena_halo): Aeonyx is the LIVING RING. Asleep: circle, outside radius 22.5, inside 16.5. The 168 rings of halo_bed.js lie at 27.6 to 32.4 m, unchanged. Ring-shaped mould in the floor (16.5 to 23 m, .7 deep), middle 15 m level and free, ember light out of the mould at night; twelve patches of ground with the class signs at 38 to 46 m, order RAINBOW, spots { kind: 'sign', n, cls }, gates behind them at the same angles; broken arcs of shed horn, hanging stones. The great ring in the sky is a horn he once shed; nobody says so. At the end: bake_built --only=arena_halo,halo.
- **Stair to the Stars** (stair*.js, registry star_stair): second review awaited. Top darker and with a broken edge that can be seen, big slabs hanging over their gaps; calm stones like dark pebbles; teeth in three families; one poppy at the start, one of 9 m; softer openings; first four stones bent to the left. Sky hook world.sky.deep, centre (3730, -3160). Rest spots kind 'rest' n 0..4. The tree on the second stone: plant builder (flora/site.js isle()).
- **Lanternport** (lanternport*.js, registry dig [[192, 64, 26, 9, 2]]): no door that leads nowhere (516 of 877 leaves counted, balconies included), ten to fifteen more rooms, then five pictures, far form, commit.
- **Breaking Wave**, last round: foam, amber breath at night, finer lines behind, ripples and things stopped in falling, kelp blades, softer ring in the sea bed. New pictures review/new/wave_*.jpg afterwards.

## Next
- Far forms of Upper Tether (skyshards), Warmwater (frostmantle), Cogspire (cogspire), Lastlight (duskmoor): baked with the newest bake_far.mjs, not committed; look at them at 150 and 600 m, day and night, then commit bin + index.js + bake_far.mjs. Later: the wave, Lanternport, the stair. What moves in a far form goes into places/far/more.js.
- Doors that lead nowhere: Saltwell 15, Tumbledown 2 (tools/map/doors.mjs).
- **Candlemine** (hollowdeep_next/_wax/_homes/_big.js, uncommitted, nobody imports them): 20 to 30 rooms, streets, mine, then copy over hollowdeep.js; registry r 92, reach 420. Later.
- Tumbledown second round: something giant across the long street, less even paving. Patience second round: higher grass, sea lavender, visible wind; lamp in rooms; wave counter's hut.
- Then arenas, landmarks, caves, floating islands.

## Good to know
- A place is committed together with its registry line only (partial staging); never commit built.bin.
- Surfaces without lamps get zeros for aLamp (view.js), else they glow white.
- Pictures: tools/map/go.sh OUT PLACE QUALITY views; near and far compared: see the tester.
