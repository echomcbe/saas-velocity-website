# Ring game: design notes

Working notes from the person making the game. Newest decisions win.

## Creatures
- **Twelve classes:** fire, water, ice, earth, leaf, magic, sky, electric, fairy, poison, dark, light.
- **Each class has 12 creatures and 2 legendaries.** Every one of the 12 has 3 permanent stages.
- Full count: 12 x 14 = 168 creatures. 12 x 12 x 3 = 432 stage models plus 24 legendaries = 456 models. Plus the final boss.
- Every creature has its own story, personality, exact home, active time, two attacks of its own and a finisher, plus a different pair of its class's six shared attacks. All of it lives in `data/creatures_*.txt`; `tools/bible.py` builds `data/creatures.json` and fails on repeats.
- Stages 4 and 5 are short battle transformations of the stage 3 model. The finisher opens there.
- **Bonus creatures** never appear in the wild: only made at the Ring Forge.
- No eggs. Creatures are made of rings.
- Detailed but readable: you can always see the face and tell what it is. Living skin, never metal or robots.
- Fairy is graceful and radiant. Light glows white and gold. Dark is moonlit and loyal, never demonic. Sky has real feathers. Poison is glamorous, never gross.

### Final boss: Aeonyx, the First Ring
The ring that commands every other ring, stronger than all 24 legendaries. How he looks, his story and the two other mythical beings (time and space): `MYTHICALS.md`. Lives in the Halo, a giant stone ring at the centre of the map. Opens after beating a legendary from each class. Three phases. Winning gives you the First Ring. Never for sale. Details in `data/world.json`.

### Land, water and air
Every class is split evenly: 4 live on land, 4 in the water, 4 in the air. Each of the 12 has its own body type, so no two in a class share an outline.

| Home | Body type | Outline |
|---|---|---|
| Land | Prowler | big cat, wolf or hound, low and lean |
| Land | Runner | hooved or antlered, tall, long legs |
| Land | Brute | huge shoulders, pillars, knuckles or a shell |
| Land | Crawler | six or more legs, plates |
| Water | Serpent | long, coiling, legless |
| Water | Glider | ray or whale, wide fins |
| Water | Deep one | tentacles, claws or a lantern |
| Water | Ambusher | crocodile, salamander or frog build, at home on the shore |
| Air | Dragon | four legs and wings |
| Air | Great bird | two legs, beak, layered feathers |
| Air | Silk wing | moth, dragonfly or beetle |
| Air | Spirit | no legs, veils, parts that hover |

"Water" fits the class: fire creatures swim in lava, ice ones under frozen seas, earth ones in flooded caves, dark ones in black lakes, light ones in glowing lagoons.

Legendaries break the list: a body nobody else in the game has. Across classes, the same type must still differ in head, signature piece, proportions and pose. Check every new one as a black silhouette against all the others.

First creature for each class (in progress):

| Class | Creature | Home |
|---|---|---|
| Fire | furnace dragon | air |
| Water | looping sea serpent | water |
| Ice | bear-mammoth with a frozen ring | land |
| Earth | knuckle-walking ruin | land |
| Leaf | stag-lynx that breaks into leaves | land |
| Electric | six-legged storm salamander-dragon | land |
| Fairy | upright moth queen | air |
| Sky | storm raptor | air |
| Magic | the eclipse (legendary) | air |
| Dark | sleek night prowler with a mane of night sky | land |
| Light | manta whale made of sunrise | water, and leaps into the sky |
| Poison | regal venom salamander | water |

### Style deck
Body type gives the outline; style gives the look. Deal each of the 12 creatures in a class a different style and a different marking, so even two crawlers from different classes feel unrelated.

| Style | Look | | Marking | Look |
|---|---|---|---|---|
| Knight | fitted armour over an animal | | Rings | bold glowing hoops |
| Hollow | bone, gaps, light inside | | Bands | wide stripes across limbs or tail |
| Robed | silk, veils, cloak-like fins | | Chest panel | one big contrasting plate |
| Crystal | see-through blades and shards | | Wing eyes | huge false eyes |
| Smoke | ragged edges that fade out | | Inlay | thin metal lines along the form |
| Ruin | carved stone, moss, runes | | Face stripe | one stroke through the eyes |
| Storm | jagged, split, sparking | | Cracks | light between dark plates |
| Plume | layered feathers or petals | | Dipped | feet, ears and tail tip in the accent |
| Growth | coral, bark, fungus, antler | | Star field | speckled light inside a dark body |
| Glass | lit panes with dark leading | | Mask | face a different colour from the body |
| Beast | muscle and thick fur, few extras | | Saddle | dark back, pale belly, hard edge |
| Trickster | simple rounded body, big attitude | | Plain | no marking, shape does the work |

## Stages
- Stages 1 to 3: permanent evolution by levelling. The body changes, it does not just grow.
- Stages 4 and 5: two extra transformations that last a short time in battle, then drop back to stage 3. A second ring of the line unlocks 4, a third unlocks 5.
- More attacks open up at each stage.

## Rings
- Wild bosses are rings gone wild. Beat one and it becomes a ring you own.
- Carry up to 3. Throw a ring and the creature follows you; wear it and you become the creature.
- **Ring Forge:** find every piece of a broken ring across the map, bring them to the forge, and forge a bonus creature.

## Exploring
- Backpacks are hidden around the map. Each one found raises how much you can carry.
- Survival and care: feeding, sleep, looking after creatures, tasks that give levels.
- NPCs point you to the next boss. Cities are themed on an element or creature.

## Shop (optional purchases)
- Level-up boosts, extra backpack space, skins, rings, the second map as DLC.
- Everything that affects play can also be earned by playing.
- Buyers always see exactly what they get. No paid random boxes.

## World
- An original place, not New Zealand. 8 x 8 km, about 32 square km of land, 17 regions, plus the open sea, a cave map below and floating islands above.
- The old test map in `js/layout.js` is 2.56 km across, so the final one is about ten times the area. Build it region by region, starting with Goldgrass Plains, and stream regions in and out.
- Regions, positions and looks are in `data/world.json`; `tools/worldmap.py` paints the map. Every region is home to 9 to 12 creatures from different classes, and the Halo is kept for the final boss.
- `guide/` is the readable world guide page.
