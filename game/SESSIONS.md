# Working on this game from several sessions

Four cloud sessions build this game at the same time, each on its own machine and its own branch. **Read this first, then MYTHICALS.md (newest words of the person: Aeonyx as a god, the player's father made the rings, time and space as two more mythical beings), then ARCHITECTURE.md, and MAP.md or tools/forge/GUIDE2.md + MAGIC.md + WONDERS.md for your part.**

| Session | Branch | Builds |
|---|---|---|
| main | `claude/funny-heisenberg-0pf1al` | direction, review, game code, creatures 01 to 05 of every class (with their young stages), Aeonyx, land, light, plants, rooms, Barleymow, Seven Masts, Sweetwick, Kilnfoot, Lastlight, Upper Tether, Warmwater, Cogspire |
| creatures-a | `claude/ringbound-creatures-a` | fire, water, ice, earth, leaf, electric: creatures 06 to 12 and L1, L2; **Vastaryn (space)** |
| creatures-b | `claude/ringbound-creatures-b` | magic, sky, fairy, dark, light, poison: creatures 06 to 12 and L1, L2; **Kairoth (time)** |
| map | `claude/ringbound-map` | villages Underleaf, Stiltham, Saltwell, Hangnest; towns Lanternport, Patience, Tumbledown, Candlemine; after that arenas, landmarks, caves and floating islands |

## Start
1. `game/tools/setup.sh` once (Blender for Python, node tools; free, nothing to sign in to).
2. `tools/board.sh` is the board for the agents on your machine. News of the main session: `BOARD.md` after `git fetch origin claude/funny-heisenberg-0pf1al`. Export yours with `tools/board.sh export NAME` (writes `BOARD-NAME.md`) before you push.
3. Split the work among agents on your machine: one per class, or one per village. The machine has 4 cores and 16 GB, so four to six at once. All heavy runs go through the queues (`tools/play.sh`, `tools/forge/*.sh`), never around them.

## Saving usage (24 December, the person's order, for every session)

> "Change all of your tests to Sonnet 5.6 so that way we slow down the rate we are using our usage. Just keep an eye on it more." "Make sure that all of our different sessions are all running on that idea as well for the rules and stuff."

The weekly limit of the plan is close (it starts again on Saturday 26 December, 16:00 UTC). All sessions share it. If it runs out, everything stands still.

1. **Every test runs on Sonnet 5.6**: robot plays, browser runs, motion_check, map check, doors, balance, story_check, pairs render / game, packing and final renders of a creature whose design is already approved. Start such a helper with `model: "sonnet"`. ONE tester per machine; it stays and gets all test orders, instead of a new one for each test.
2. **Opus 5.6 only for design and hard code**: form, face, light, fight, a fault nobody understands. Few at the same time: main at most 8, the other sessions at most 3 each.
3. A builder tests nothing by itself any more beyond one quick look at its own preview. It writes one line on the board: `TEST what, file or id, what must be true`. The tester answers with faults only.
4. A script costs nothing, a model that waits and looks costs much: put waiting, backups and queues into shell scripts, never wake a model every few minutes.
5. Short messages, only when something is finished or decided. No reports in between, no thank-you messages. One picture sheet instead of five pictures, at most 1200 px wide.
6. At most two rounds per creature before it comes to main; proportion in plain grey first, so that nothing expensive is built twice.
8. **New (24 December, 02:56, the person to session map, for all its work): "Sonnet 5.6 for, all your work."** So from now on every NEW helper starts on Sonnet 5.6, builders too, in every session. Opus stays only for artists and builders who are already in the middle of a piece (a change of hands would cost more), and for a design that Sonnet has failed at once.
7. Every session looks at its use every few hours (`get_session` without an id: `rate_limit_info`, `usage`) and does less at once if the warning stays.

### Who works now on the main machine (24 December, 01:30 UTC)

- **Group A, goes on** (Opus): aeonyx, parity, light (thinning, then Solaryn), effects, combat, sky-light, fire (Pyraxis first). Same rules: tests go to the tester.
- **Tester** (Sonnet 5.6): reads the board for lines that start with TEST.
- **Group B, everybody else**: finish ONLY the piece in your hands, no new piece, no new round.
  1. Leave the game in a state that runs: what is live stays live, what is half done stays in your work folder.
  2. Heavy runs that already wait in a line may stay there, but do not wait for them. For every creature whose design main has passed, write on the board: `TEST final ID: file /path/ID.glb (or build command), azimuth N, then pack, motion_check, pair`. The tester does the rest and shows the sheet to main.
  3. Write what is open into `work/<your part>/OPEN.md`: what is done, what comes next, which file, which notes of main are not met yet. Short.
  4. Hand back in at most 8 lines and stop. Main wakes you when your turn comes; you keep everything you know.

## Rules for all
- Only your own files. Creatures: `tools/forge/creatures/<id>*.py`, `assets/creatures/<id>*`, your ids in `data/models.json` and `data/motion.json`, kits of your own in new files. Map: your places in `js/world/places/towns/` (and their files), new kit files. If something else must change, write to the main session what and why. `data/dex*.json` belongs to main.
- Commit often, push only to your own branch, no pull request. Merge the main branch into yours about once per finished creature or place. Never rewrite pushed history.
- Free tools only: code and Blender. No paid service, no generator for pictures or 3D models, no downloaded models or third-party model code. Nothing about the user or this project goes to outside services.
- **Check code with `node tools/syntax.mjs`** (seconds, all files). `node tools/names.mjs` finds names that are used but never declared (20 seconds; run `tools/setup.sh` again once, it needs a new package). `node --check file.js` does not find broken brackets in our module files.
- New files are saved before the files that import them. Scripts write to `.new` and then replace.
- A question goes to the main session, not to the user. If no answer comes, take the sensible way and note it.
- When something is finished: put the pictures as JPG (1000 px, quality 85) in `game/review/new/<id>_hero.jpg`, `<id>_face.jpg` or `<place>_1.jpg`, push, and tell the main session in one message with several things together, not one message each. Main has the last word and shows the user.

## Staying on the same page
- On one machine: the board. Between machines: main passes news on with a message at once if it changes a rule or someone's files, and pushes `BOARD.md` with every commit.
- Tell main what others should know (a new tool, a changed name, a trap you fell into), together with your next report.

## What the user wants from creatures (their words, in short)
- Vastly different from each other; a bit scary but cute; "polished, purposeful, like a work of art", never goofy, never robotic, metallic or plastic.
- **More magical, with the power of their class visible in the body itself.** Not a real animal with a colour. "Dark shadows look cool." Dark is not demonic, fairy really enchants, light really looks like light.
- Eyes alive and deep, not plastic; matt skin, fur and feathers; a face that is unique and easy to read; details, but never so many that the face is lost.
- The class must make sense from the animal's real habitat. Natural pose. Plain studio background with nothing else in the picture (a few tiny sparks or fish as a measure for giants are fine).
- **True sizes differ hugely** (`size` in `data/dex.json`, 0.7 to 26 m) and one must feel it: giants have small eyes, fine skin pattern, heavy feet; tiny ones large eyes and simple bold forms.
- Three real stages for normal creatures: `<id>_s1` child, `<id>_s2` youth, `<id>` grown. One clear mark grows through all three. Legendaries have two: `<id>` (as strong in looks as any stage 3, and more) and `<id>_r`, the risen form after forging, clearly mightier.
- Order: stage 3 of all your creatures first, then _s2 and _s1, then _r. Read each creature's entry in `data/dex/<class>.json` (look, story, home, attacks) before drawing.
- **The hero picture shows the creature as it looks in the game.** What is in the picture must be in the packed model or drawn by the effects builder (tell main in one line), or it stays out. Studio floors stay empty.
- `review/passed/` holds pictures that passed: that is the bar. Judge your own work next to them and send it back yourself until it holds up. Budget and packing: `node tools/pack.mjs assets/creatures FILE.glb`.

## What the user wants from the map (their words, in short)
- "More detail, more gradient, better shading and lighting, more 3D looking"; houses fleshed out with interiors one can walk into; every village its own character and colour from its region. MAP.md has the idea of each place; `js/world/places/kit/` has the tools (`deco_a.js`, `deco_b.js`, rooms through the `room` option of the wall makers).
- Names and places of spots that quests use stay. The land under your places will change soon: read heights when building, never write them down.
- No theming after any real country.

**No human features (23 Dec, 19:15):** no lips, eye shadow, lashes, rosy cheeks, human brows, smiles or doll faces, also where `data/dex.json` asks for a smile. An animal's own mouth; warmth comes from eyes and pose. No wheels with three or four bent arms and no crossed zigzags anywhere.
