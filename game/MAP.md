# The map: art direction

What the player asked for (23 December, word for word):
> The map needs to be a lot better by the way it needs more detail more gradient better shading and lighting more 3d looking all of those things need to be heavily done houses need to be fleshed out with interiors that you can go in and villages need to have all different character and color based on the region there in

This has the same rank as the creatures. The world is a painted, magical place: rounder, richer and deeper than real life, never a photo, never a flat toy. No New Zealand theming. Nothing copied from another game.

## 1. What "more 3D" means here

A picture reads as deep when all of these are true. Check every picture against the list.

1. **Three values.** Foreground, middle and distance are clearly different in brightness and in warmth. Squint: the shapes must still be readable.
2. **Warm light, cool shadow.** Sunlit sides lean to the sun's colour, shaded sides to the sky's colour, and the ground throws its own colour back up (a red desert lights a white wall from below). No grey shadows, no black ones.
3. **Contact.** Everything that stands on the ground darkens the ground where it touches: walls, trunks, stones, posts, feet. Eaves, door niches, the space between beams and under benches are darker. This works in **every** quality level; on low it may be baked into the vertices, but it may never be missing.
4. **Long shadows with a soft edge**, near and far. The near shadow is sharp enough to show a fence rail, the far one still lies under trees and houses 300 m away.
5. **Gradients on every large surface.** No wall, roof, field, rock face, sky or water in one flat colour. Walls darken and get mossy or dusty towards the foot and bleach at the top; roofs change from ridge to eave; fields shift hue over 20 to 60 m; hills get cooler and lighter with distance; the sky has at least three colours.
6. **Relief you can see from the side.** Ground is not a sheet: banks beside roads, wheel ruts, terraces, exposed rock ribs, boulders sunk into the turf, stream cuts, fallen earth under cliffs. Cliffs have real ledges, overhangs and cracks.
7. **Air.** Haze in the valleys, sun shafts through trees and gates, drifting motes, smoke from chimneys, distant weather.
8. **Three sizes of detail**: a big silhouette, middle shapes that explain it, small things you discover at arm's length. Calm areas between them; detail everywhere is noise.

## 1b. Woods and plants, placed with a purpose (24 December, 02:56)

> "Make sure there's a lot of more trees and like forest and variety there, because there needs more trees and plants that are just scattered throughout the game, because it doesn't seem like there's a lot or like a bunch well placed. It needs to be purposeful, please."

- WHERE and WHY woods stand: `js/world/flora/woods.js` (session map). Every wood has a name, a reason, an edge and a clearing with something to find. Avenues along roads, orchards at villages, river woods, lone trees that lead the eye to the next place.
- The trees, bushes, flowers, rocks and the open land between: main machine (builder "variety"). At least 4 trees, 3 bushes, 3 grasses of its own per land, in three sizes, in groups with a sense.

## 2. Villages: each one could be nowhere else

A village is made of what its land gives, lit by what its class can do, and lives by one idea. If the sign were removed, a player must know from one picture which village it is. **No two villages share a wall colour, a roof form, a street lamp, a paving or a night colour.** The colours below lead; a third of the area may be neutral, one strong accent per view.

| Village (class, land) | Idea | Colours: walls / roof / accent / ground | Silhouette | Night light |
|---|---|---|---|---|
| **Barleymow** (light, Goldgrass) | the village that wakes the sun | cream to honey / fresh gold thatch / poppy red doors, sky blue shutters / pale gold flagstones with a sun laid in | round loaf houses, gold discs on masts, the great rose window | sunlight kept in jars, warm gold |
| **Kilnfoot** (fire, Cinderhorn) | the mountain's kitchen | glazed brick from deep red to orange / black basalt slate with glowing cracks / turquoise glaze on tiles and pots / black stone with lava gutters | bottle kilns, chimneys, stepped terraces | lava orange from below |
| **Seven Masts** (water, Coral Shallows) | seven stranded ships that became a town | bleached white and sea green planks / sails in coral pink, butter yellow, aqua / hulls with painted eyes / shell sand and boardwalk over turquoise water | hulls, masts, rope bridges, sails | glowing jellyfish lamps, aqua |
| **Warmwater** (ice, Frostmantle) | one hot spring in a very cold place | midnight blue logs with carved ends / deep snow over red shingle / raspberry red and pine green weaving / ice paving with lights frozen in | steep halls, dragonless carved gables, steam columns | pink and green northern light, amber windows in blue snow |
| **Saltwell** (earth, Sunscar) | the town that grew downwards | terracotta to rose adobe in painted bands / flat roofs with indigo and white awnings / cobalt tiles, white salt edges / swept red sand, stepped well | cubes, wind towers, an upside-down pyramid of stairs | thousands of small oil lamps in niches |
| **Underleaf** (leaf, Elderwood) | nothing was sawn if it could be asked | living bark, moss, new wood / leaf roofs from spring green to copper / foxglove purple and fungus orange / roots, moss, stepping rounds | houses inside giant trunks, spiral bridges, hanging gardens | glowing mushrooms and seeds, green gold |
| **Upper Tether** (magic, Skyshards) | everything here once stood on the ground | lilac plaster and white marble veined with light / domes of deep violet with gold stars / gold chains and floating stairs / pale slabs with gaps that show the sky below | leaning towers held by chains, houses drifting a little, orreries | violet rune light, slow stars |
| **Hangnest** (sky, Stormbreak) | built to go with the wind | woven straw and white felt / feather roofs in blue to white / signal red ribbons and kites / rope nets, plank, sheer grey cliff | hanging nests, wind wheels, long pennants over the abyss | lanterns that swing, cold blue with red |
| **Cogspire** (electric, river plain) | more lightning than anybody can use | burgundy brick, cream stone / patina green copper / violet glass and brass / wet dark cobbles with brass rails | tall narrow gables, a clock spire, coils with standing sparks, trams | electric violet and white arcs, amber shop signs |
| **Sweetwick** (fairy, Bloomvale) | houses thrown like teapots and folded like flowers | cream to blush / petal roofs in rose, lilac, lemon / mint doors, glazed spots / pastel cobbles between flowerbeds | teapots, tulips, umbrellas, ribbons over the lanes | fireflies in blossoms, rose |
| **Lastlight** (dark, Duskmoor) | they keep the dark company | plum and slate / crooked black slate with silver ridges / silver thread, one ruby window per house / black canal, wet stone | tall crooked houses leaning together, crescent bridges | moon silver on the water, violet lamps, ruby windows |
| **Stiltham** (poison, Mirefen) | a poison is a medicine somebody measured badly | weathered olive and mustard planks / mushroom caps in violet with lime gills / bubbling glass in lime and magenta / warm green water with lily pads | houses on legs, giant bottles, drying racks, crooked jetties | glowing flasks, lime and violet |

**Towns.** Lanternport: harbour of three canals, walls in apricot, teal, crimson and indigo stacked up the hill, four hundred lanterns. Tumbledown: small colourful tents and houses built inside the giants' sandstone capital, scale is the idea. Candlemine: houses of wax in a dark cave, soft light coming through the walls. Patience: a red and white lightship on a rock, gardens on deck.

Every village also gets: a landmark you see from 500 m; a street where people work with the class's power (Kilnfoot bakes bread on lava, Cogspire's washing dries on a live wire, Hangnest posts letters by kite); one quiet corner; one secret; its own sound, smell put into words by its people, and weather habit; children playing something that exists only here; ring creatures of the class living along.

## 3. Interiors: every house is open

- **Seamless.** You walk through the door, no loading, no black cut. Doors swing open by themselves when you come close and fall shut behind you. The outside is visible through the windows, daylight falls in as a patch on the floor, lamps glow at night.
- **Every house** in the 12 villages and 4 towns can be entered, big halls included. A locked door needs a reason that is a story or a quest.
- **Room to move.** Doors at least 1.3 m wide and 2.2 m high; rooms at least 4.5 × 4.5 m free of furniture in the middle; if a house is too small, make it a little larger inside than outside and cheat well. The camera comes closer and never shows a wall from behind.
- **Different people, different rooms.** An owner's trade and habit decide the room: baker, ring smith, net mender, retired ringmaster, a family with too many children, a person who collects doors. At least 10 rooms per village that could not be swapped, plus shop, inn with beds, smithy, keeper's hall.
- **Depth inside**: beams, shelves with things on them, rugs, a second level or gallery where the house is tall, a niche, a cellar hatch now and then. Dark corners, warm light, dust in the sun.
- **Something to do**: beds to sleep in, a stove to cook on, chests, notes and books, a cat-sized creature on the chair, a neighbour who comments on you walking in. Small finds (a washer, a berry, a page, a trinket) in about one house in three.
- **People live there.** They go in at night and in rain, sit at the table, sleep in the bed.
- **Costs**: interiors are drawn only when the door is near (about 25 m) or you are inside; about 12 000 triangles per room at most, two or three draw calls, one lamp light.

## 4. Who builds what

| Part | Files |
|---|---|
| Light, shadow, sky, air, colour | `js/world/sky.js gfx.js post.js weather.js`, `js/quality.js` (light rows), `LOOK[*].air` in `regions.js` |
| Land and ground | `js/world/terrain.js layout.js shape.js ground.js`, the rest of `regions.js` |
| Interiors | `js/world/places/kit/rooms.js` (new) and what it needs in `kit/`, `solids.js`, `view.js`, indoor camera |
| Villages of light, water, earth, leaf, fairy, poison + Lanternport, Patience | `js/world/places/towns/{goldgrass,coral,sunscar,elderwood,bloomvale,mirefen,lanternport,deep}.js` |
| Villages of fire, ice, magic, sky, electric, dark + Tumbledown, Candlemine | `js/world/places/towns/{cinderhorn,frostmantle,skyshards,stormbreak,cogspire,duskmoor,empire,hollowdeep}.js` |
| Plants, trees, rocks | `js/world/flora/**` |

A shared file outside your row: tell its owner in one message what you need, or add a new function without changing old ones. Never rewrite someone else's function.

## 5. Working on this machine

- Pictures: `MAP=1 LIMIT=700 BOOT=300 tools/play.sh "?new=1&skip=1&q=medium" out.png "JS" 1600 900` in the background. MAP=1 may use a third browser place kept for the map. One picture run per person at a time; put several views into one run (loading costs more than drawing).
- `/tmp/claude-0/s/398885315569/scratchpad/work/map/go.sh NAME "goldgrass coral" 9.5 medium` draws a street view and a view from above of each named village into `work/map/NAME.png`; `views.js` there shows how the camera is placed.
- Judge at `q=medium` **and** `q=low`, at 9, 13, 19 and 23 o'clock. Low must look good, not just run: many players have a weak computer.
- Budget: medium stays under 2.5 million triangles and 450 draw calls in a village, low at most 1.3 million and 260 in the street, 1.4 million and 290 at night (the empty land alone costs 0.5 million; calls matter more than triangles). 60 frames on a normal laptop.
- `node --check` every file you changed. Do not commit; the lead commits.
