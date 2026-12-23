# Ringbound: the story

Everything the game says lives in `data/quests.json`, `data/npcs.json`, `data/villages.json`, `data/items.json`, `js/story/prologue.json` and `js/story/finale.json`. This page is the plan behind it. Spoilers from the first line.

## The idea in one breath
A ring is mostly a hole. The hole is not a mistake: it is the part that lets a hand in. Long ago people wrote their names in there, and there was no room left for the hand. They had a war about it. You were in the war. You were four months old, and you had the strap of a bag in your mouth.

## What is true (and who knows it)
1. **One ring said hello, and nobody answered.** So it cut twelve pieces out of itself and made somebody who could. Then it gave its middle as well, and the middle became people. That is why a ring fits a finger. This is Aeonyx, the First Ring, the Creator. The opening tells you openly that it cut itself, and that "nobody remembers why". The *why* is what the whole game looks for.
2. **Creatures are rings, and rings want company.** Leave one alone for long enough and it opens by itself, gets up and goes looking. That is all a wild creature is.
3. **The Ringmasters asked.** The first of them sat down by a fire, a ring came and sat down as well, and that was the whole trick: sit down, knock, wait. With the creatures they built the roads, the cities, the arenas and the twelve gates. Once a year a master gave every guardian a proper match, the door swung, and life went round.
4. **Then they counted.** They cut their names on the inside of the rings. They carved on their walls that the First Master *took* the twelve pieces, and that the rings were therefore theirs by right. They found an older picture that said something else, and bricked it up.
5. **The Great War** of the twelve Houses, over one question: who owns the First Ring. It ended eighteen years ago in one night, at the foot of the Halo. In the morning there was nobody left to have won. The rings fell all over the world, opened, found nobody, and went wild. What the masters had known went with them: torn pages, half a song, and walls that lie.
6. **Why they are getting worse.** A ring with a dead owner's name in it goes cold and waits (the *quiet rings*). A ring without a name knocks. Nobody answers, so every year it knocks harder: first the ditch, then the fence, this year the door. It looks exactly like anger. It says hello.
7. **The gates** have been shut since the war, because only a master could give the match. With the doors shut, life leaks back to the sleeper in the Halo. Light a gate, and it is quieter for miles. But a door works both ways, and with twelve of them open the sleeper wakes too, and wants its pieces home.
8. **Nobody took anything.** The proof is there from the first hour: Oda teaches that a cut pushes a lip out on the far side from the blade, and the Halo's lips are on the outside. The opening shows it as well, and says nothing.

## You
You are the last child of the people who could wear a ring. You did not choose it. You inherited it, like a nose. What you make of it is yours.

Your mother was **Ruth**, House of the Sun. Your father was **Ivo**, House of the Night. They were supposed to be fighting each other. On the last night they walked out between the two lines, took off all their rings, put them in the grass and sat down, with the bag between them. For about as long as it takes to drink a cup of tea, every creature on that field lay down. Then somebody shouted "mine".

Oda came in the morning to collect her work, and heard something that was furious about breakfast. She kept you for forty days. Then she put you on Gil's night cart, to a town by the sea that had never seen a ring, and told everybody, "All dead." If they had known, you would have had a ring on every finger before you could walk, and somebody else's name in all of them.

The masters said that it was in the blood. They would: it was their blood. The truth is smaller and better. You slept your first hundred nights in a bag full of rings, and you learned to sleep while they knocked. "That is what those two left you. Not a crown. A habit." Anybody can have a friend in a ring. For eighteen years you are the only one who can *be* one. After Tamsin does it, you are only the first.

The bag is the same bag. Somebody has chewed the strap ("Mice."). Emmet carried it for seventeen years and always wondered about the tooth marks.

## The people it is about
**Oda Kettleby**, smith, 68. Half deaf from hammers, so she answers the question she thinks you asked. Quick hands, slow apologies. The sign on her windmill says RING FORGE, and under that, smaller, MENDING ONLY. She cut the names. Nine hundred of them, good money, and she never once asked the ring. She knew by the second winter why they went cold, and she told Emmet, every year, "Bad metal. Here is the next one." She files the names out at night. She has four hundred to go. She is the only living person who saw the field lie down, and she has never told a soul, because she did not know what it meant.

**Tamsin Pike**, 14, your rival, born after the war. Three years of study, four days in the queue, two small brothers at home. Calls you Doormat, because of where she found you. Learns on the first day that the thing she wants most is a thing you are born with, and does not believe it, and is right. Always has a reason why she cannot wear a ring today. Her opossum plays dead whenever there is work, so she called him Perish, because it was funny. In act 2 he lies down and it is not a trick. She goes with the only grown-up who does not tell her to cheer up. She reads the chisel marks right. She lights the Ring Forge again, and she puts nothing on the inside: "That is where the hand goes."

**Emmet Loam**, 45, who carried the bag after the war. He was a House's bag carrier, he was twenty-seven, and in the morning there were a great many bags and nobody to hand them to. Four hundred and twelve doors with a cold ring in his hand, and he can tell you every name. He is kind, he is funny, he is tired, he always washes up. He leads the Wholehearted.

**The Wholehearted.** People who lost somebody. They run soup kitchens, sit up with sick creatures and carry quiet rings to the Halo, "home". Their badge is a circle filled in. Their saying is *nobody left over*. The wrong idea: if everything was one thing again, nobody could ever be lonely, and nobody could ever have a war about "mine". They are right about the loneliness. What they have not seen is that nobody would be there to be not lonely. No one in the game laughs at them, and when they are wrong they stop.

**The twelve Keepers**, who have waited eighteen years for somebody to come and give their guardian a match, and have each found a different way of not noticing.

**Aeonyx, the First Ring.** Not evil. The oldest child in the world, waking up in the dark with a hole in its chest and a story somebody else told it. It is also the storyteller: every line without a name in front of it, from the first picture on. It says so only in the ending. The rings told it everything.

## The task
Something has come through the newest fence of Barleymow. People ask you to go out, find out what the creatures want, and win them over before it gets worse. Oda gives you the Book of Twelve, which was everything the masters knew: "It is two covers with a great deal of nothing in between. There is one page left, and it is a recipe."

**Unrest.** `story.unrest` goes from 0.12 on the first morning to 1 before the last battle, round every lit gate it is lower (`story.unrestAt`), and it is 0 after the ending.

## Three acts, 25 main quests
Free choice is real: the ten gates of act 2 can be done in any order. Guardians get stronger with every gate you have lit, not with where you go. Three story beats arrive when 3, 6 and 9 gates are lit (the Sun Gate counts), wherever you are.

### The opening (`prologue.json`, 14 pictures, two minutes, can be skipped)
One ring · the cut · the first creatures · a woman by a fire · she is a bear for an afternoon · roads and gates · the good years ("I like that part.") · somebody counted · two lines at dusk · one night · the rain of rings · a bag that shouts · three fences · the night cart. "You are asleep. You are about to be woken up."

### Act 1: The Bag (Goldgrass Plains)
| | Quest | What happens |
|---|---|---|
| m01 | You Can't Sleep There | Dawn. Tamsin wakes you: you are asleep on the front of the queue. Oda trips over you, asks how old you are, counts on her fingers twice, and gives you the job. |
| m02 | The Shelf of Nobody's | For the first time in eighteen years the shelf has knocked. One of three rings comes with you: eagle, rhino or gorilla. First throw. First wear. "Nobody ALIVE has done that." |
| m03 | A Handshake With a Run-Up | Loafers in the hen yard. First fight. "It said hello," says Dob, who is five. "It ate a FENCE," says Tamsin. Then Breakfast Hill, the whole world at once, and three fences round one village, each further back than the last. |
| m04 | One Delivery | A mended ring for old Bertil Hask. It goes cold in your bag on the way, and you still have to knock. This is where you meet Emmet, and like him. |
| m05 | Three Mouths to Feed | Win rings, feed them, fish, cook, sleep out, get stronger. Tamsin wants a match. Perish dies four times. |
| m06 | The Sun Gate | The meeting at the inn: everybody knows what the wild ones want, and everybody knows something else. The book with one page left in it. Winnie, 81, and the last master who came up her hill, who brought a bun and fought sitting down, "big as a barn, poor thing". First guardian, first gate. At the outermost fence something yawns and lies down in its own hole. |

### Act 2: Twelve Doors (anywhere)
| | Quest | What happens |
|---|---|---|
| m07 | Eleven More | A letter in twelve handwritings: come, learn, win them over, hurry. The rule: any order, the dark one last. |
| m08 | The Walking Gate (Elderwood, leaf) | The gate grew into a tree and the tree walked off. Hob has followed it with a ladder for eleven years. |
| m09 | The Politest Fight in the World (Bloomvale, fairy) | The village turned the match into a flower show. The guardian is insulted. |
| m10 | Five Heads, One Doctor (Mirefen, poison) | Sabine makes medicine from the guardian's venom and never once said thank you. |
| m11 | Lights Out (Cogspire, electric) | The city runs on its guardian. To wake it, everyone must agree to one dark night. |
| m12 | Half a Gate Each (Sunscar, earth) | Twin Keepers, not on speaking terms. |
| m13 | The Boat That Won't Sink (Coral Shallows and The Deep, water) | Amara hates the serpent for taking her brother's boat. It has been holding it up. |
| m14 | Captain Beck Looks Down (Stormbreak, sky) | The Keeper of the sky has not left the ground for nineteen years. |
| m15 | Daily Bread (Cinderhorn, fire) | The baker's famous oven is, technically, a holy gate. |
| m16 | Rules for Grandpa's Gate (Frostmantle, ice) | The Keeper is nine and the notebook is full of jokes. |
| m17 | The Right Moment (The Skyshards, magic) | Professor Orne has been working out the perfect moment for forty years. |
| m18 | Which Side the Chisel Was On (The Old Empire) | At 3 gates. Tamsin reads the walls and does not believe them. "They had a whole war about who owned something that nobody ever OWNED." |
| m19 | The Soup Is Very Good (Lanternport) | At 6 gates. An evening with the Wholehearted. Perish. |
| m20 | The Oldest Picture (Hollowdeep) | At 9 gates. Behind the bricks: one circle, then twelve, then a hand. No master in it. |

### Act 3: The Middle
| | Quest | What happens |
|---|---|---|
| m21 | What Oda Knew | Eleven gates. Oda has three things to tell you: the names, the field, and the shelf. "It was not mice." |
| m22 | The Long Night (Duskmoor, dark) | Lull, who knew a man with a cradle that had one short leg. Tamsin by the black water. Night itself, standing up. |
| m23 | Everybody Up | The Halo turns and every ring in the world leans toward it. Everyone you helped comes to hold on. Emmet walks in first and finds out what "whole" means. Tamsin lets go, and wears Perish. She was not born to it. |
| m24 | The First Ring | Only legendary rings that trust you, awake, can crack the shell: Oda says it, Tamsin draws it. "One is a hope. Three is a plan." Three phases, one truth, one choice. |
| m25 | Four Hundred and Thirteen | The job, the other way round. One door that Emmet could not knock on. |

### The last choice
The blank ring Oda gave you on day one ("What's it for?" "It's for asking me what it's for") has nobody in it. In all three endings the First Ring fits it, so you always carry it.
- **"Come with me."** It wants to see what it made. It has questions about rain.
- **"Stay here. I will come back."** It stays in the Halo, awake, with the doors open, and puts a light in the window.
- **"What would you like?"** Nobody ever asked it that. Mornings here, afternoons with you. "Is that allowed?"

### The ending (`finale.json`, 12 pictures, under two minutes)
"I told you this story at the beginning. I left something out. It was about me." Then the answer goes out over the land: the wild one at the third fence sits down, twelve Keepers cry and each blames one of the others, nine great beasts sleep across the Barley road and Gil is late and does not mind, two sisters share a bench with a camel, Hob eats a whole lunch, Oda sits down on purpose. One picture depends on your choice. The last word is the first one: "Hello."

### Act 4: afterwards
No wild ring is hostile to you or to a village unless you provoke it. Ninety-five people have something new to say about it, twenty-three spend their days differently, village nights are safe for as long as you like, and what used to be a raid comes up to the light, looks at it, and goes to sleep. Quests: *The Outer Fence First* (four miles of fence become nineteen benches), *Gil Is Late* (sit and wait; that is the whole job), *Under "Other"* (Dot apologises to Dob in front of people), *First Lesson* (Tamsin's chart has one thing on it: a chair), and from act 3 on *A Small Space* (a stone with two names, and room for one more).

## Who thinks what (the quiet part)
Nobody announces the answer. It is said in the first hour by the one person nobody asks, and filed under "Other".

| Theory | Held by |
|---|---|
| They want a master, a firm hand | Leopold, because it says so on every wall |
| They are hungry, we fenced off the good grass | Corwin (the fence is the clue, not the grass) |
| It is an illness | Sabine, until she has looked at four hundred tongues: "It is a complaint." |
| It goes up in a straight line, so it is something that is not being dealt with | Philippa, who writes herself a note |
| They remember the war | Amara |
| They are frightened, so they get loud | Captain Beck |
| We went into their house and asked what they were doing in the garden | Aldith |
| Nobody told them the rules | Inge (something ate rule four) |
| No breakfast · thirst · bad manners · the stars | Gusto · Yusuf · Clementine · not the stars, says Zuleika, she checked |
| They miss somebody | Emmet |
| Three knocks, then a stop, then three knocks. Down a mine that is not anger | Silas, late |
| **It said hello** | **Dob, 5** |

*Why Are They Cross?* (`l_why`) sends you round the world with Dot's survey. The same thing is said again by a **skipping rhyme** whose last line everybody sings differently:
> One was alone, with nobody near. / It made twelve more, so that somebody'd hear. / Twelve went walking, one by one. / Knock, knock, knock ...

"now RUN, RUN, RUN!" (Barleymow) · "and you're MINE, says one." (the masters) · "all home, and done." (the soup kitchen) · nobody can remember (Teodor) · "come in. I have saved you one." (the oldest scrap of paper in the world). And it is shown by the guardians, who turn gentle once their gate is lit, and by the third-night rule: sit in one place, and they come to you.

## The Book of Twelve
Twenty-five torn pages, at least one in every land, twelve of them about one class each: how to live with them, written by people who had. In the margin somebody has added things in pencil. R. gets bitten and is delighted. I. draws a cradle with one short leg, from three sides. Nobody ever says who they were. By the time Oda tells you, you have liked them for thirty hours. (`quests.json` → `pages`, `story.pages`, event `page`.)

## Clues, in order (so the end is fair)
the lip on a cut (opening, m02) · the chewed strap (m01) · "How old are you?" (m01) · it said hello (m03) · the walls always face *in* (m03) · a master who fought sitting down (m06) · what lies down when a lamp goes on (m06) · Constance's 4,000 paintings of the Halo that never once match (side) · the First Master, always painted holding the chisel the wrong way round (m18) · Bettany cannot say *who* is waiting on the other side (m19) · the oldest picture (m20) · a cradle (page, m22) · why the shelf knocked (m21).

## The side stories
Two or more for each region, each about one person and one animal doing what that animal really does: opossums play dead, hermit crabs queue up to swap shells, aye-ayes knock on wood to hear what is hollow, wildebeest follow the rain, albatrosses stay up for years. Most of them turn, quietly, on the same thing: somebody waiting for somebody, and somebody who could just go and knock. The people you help turn up in m23.

111 quests: 25 main (ten of them gates), 14 about living in the world (bow, cooking, house, jobs, nights, the survey, after the ending), 38 side stories, 6 about looking after creatures, 4 for the forge (with 36 broken pieces that the people nearby have noticed), 12 hidden legendaries, 12 village champions. Every system is taught once, by somebody with a reason. Every champion, guardian and many of the side stories leave you a **trinket** with a story of its own (53 of them).

**Villages.** Each class has one home: a Keeper, a guardian, a champion with a team of three on the green, a ring smith (all twelve were Oda's apprentices, sent home on the same day, and all twelve think that it was their fault), a hello, and a word about the nights. Two nights you are a guest. On the third the lonely ones have noticed that somebody here has company. Oda: "Two nights a guest. A third, a lighthouse."

**People.** 98, each with a day (up, work, lunch, evening, bed), something they love to be given, two people they have an opinion about, and lines for the weather, the hour, your company, what you have done, the war, and the world afterwards. News comes first, and once.

## Places the story uses
Ids are those of `js/world/layout.js` (cities use the region id, arenas the class id, small places the spot id). `quests.json` → `anchors` turns names into points; `data/places.json` → `points` with the same names wins if it exists.

| Id | Name | Used for |
|---|---|---|
| spot `windmill` | Oda's Mill | start of the game: a door with a step, the shelf, a yard, hens, a grindstone. Sign: RING FORGE, small under it: MENDING ONLY |
| spot `forge` | the Ring Forge | the real one, shut until the first forge quest. Tamsin's after the ending |
| `goldgrass` Barleymow · `bloomvale` Sweetwick · `elderwood` Underleaf · `mirefen` Stiltham | | villages. Barleymow has three fences, one inside the other |
| `cogspire` Cogspire · `lanternport` Lanternport | | the two big cities |
| `sunscar` Saltwell · `stormbreak` Hangnest · `cinderhorn` Kilnfoot · `frostmantle` Warmwater | | towns |
| `empire` Tumbledown · `duskmoor` Lastlight · `hollowdeep` Candlemine · `skyshards` Upper Tether | | odd towns. Tumbledown was the masters' capital |
| `coral` Seven Masts · `deep` the lightship Patience | | on the water |
| `halo` Ringfoot | | the pilgrims' camp at the foot of the Halo, on the field where it ended |
| arenas | the Sun Gate, the Walking Gate, ... | one gate for each class, beside its arena |
| `smith_<region>`, `ring_<region>` | | the ring smith's workshop, and the green where the champion fights |

## How people talk
Short. Nobody explains the plot to somebody who already knows it. Jokes come from character. Sad things are said plainly. Nobody says that you are chosen, nobody makes a villain speech, nobody announces a theme. If a line could be said by anyone, it is cut. The war is never described: people say where they were standing.

## For the other builders
**Flags** (`game.story.flags`, ask with `story.is('...')`): `gate:<class>` · `legend:<creature id>` may appear now · `beaten:<creature id>` · `champion:<class>` · `boss:aeonyx` · `page:<id>` · `act` 1 to 4 (4 = after the ending) · `ending` `come|stay|ask`.
**Questions** (see `js/story/when.js`): `done:m05 gate:fire act:2 time:night weather:rain with:light_08 withcls:fire owns:dark_07 piece:r_dentelion.0 has:item region:coral hungry gates>=3 awake>=3 legends>=2 champions>=1 !anything`.
**Events we send**: `quest:start|step|progress|done {id}` · `gate:lit {cls,n}` · `halo:turn {n}` · `act {n}` · `ending {id}` · `story:flag {id,value}` · `item {id,n}` · `item:use {id}` · `trinket:get {id,n}` · `page {id,n,of,cls,creatures}` · `smith {npc,cls}` · `cine:start|end {id}`.
**Unrest**: `story.unrest` 0..1 for the world, `story.unrestAt(regionId | position)` for a place, `story.calmed` true after the ending.
**The book**: `story.pages.list` (every page with `found`, `where`, `tells`), `.byCls(cls)`, `.tells(creatureId)`, `.show(id)`.
**The two films**: the scene command `> play prologue|finale` calls `game.cinema.play(id, data, {ending, shots})` if that exists and waits for its promise; without it a quiet drawing with the words is shown. `?skip=1` leaves the opening out, `?story=1` brings it back.
**Reading quests**: `story.log()` the quest book, `story.objectives()` every active marker, `story.offers()` everyone with something to ask, `story.objective` the tracked one.
**The bag**: `story.count(id)`, `story.give(id,n)`, `story.take(id,n)`, `story.bag`.
**Checking**: `node tools/story_check.mjs 3` looks up every name in all story files and plays the whole story three times with random answers. It must say ALL GOOD.
