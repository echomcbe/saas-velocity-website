# Ringbound: how the game is built

A cinematic 3D open-world creature game in the browser (three.js 0.180, ES modules, no bundler, no network calls). Every creature is a ring. You beat wild creatures and bosses, win their rings, throw a ring to call the creature or wear it to BECOME the creature. **What matters most, in this order: the creatures, the battles, the transformation, the rings, the map.** The person wants it polished like a finished commercial game: beautiful, clear, juicy, never goofy, never empty.

Read before you start: this file, `DESIGN.md` (rules of the world), `data/roster.txt` (168 creatures), `data/world.json` (17 regions, final boss). No New Zealand theming (delete leftovers you own). Everything original: no names, designs or music from existing games.

## Team rules
- You own only the files in your brief. Never edit other people's files; if you need something from them, use the `game.*` functions below, check they exist (`game.x?.y?.()`), and list what you need in your report. Small fixes in `js/main.js`, `js/core/*`: ask in your report.
- No git commands. No downloads of models, pictures or sounds, no paid tools: everything is made by code. Keep tools and scratch files in `/tmp/claude-0/s/398885315569/scratchpad/work/<your area>/`.
- Every system must work alone against the stand-ins in `js/core/stubs.js`: `?flat=1&only=fx,combat` loads the real `fx` and `combat` and stand-ins for the rest.
- **Test by looking.** `tools/play.sh "?flat=1&only=...&new=1&skip=1&q=low" /tmp/.../shot.png "JS"` opens the game in a software-rendered browser, runs your JS (`run(seconds)`, `press('attack')`, `hold('forward',2)`, `shot('name')`, `game...`), saves pictures and prints every error. Open the pictures with Read and judge them like a demanding art director. The machine is small and shared: waiting is normal, keep runs under a minute or two, at most one at a time.
- Zero errors in the console, no leaks (dispose what you create), no per-frame garbage (reuse vectors), frame budget on a mid laptop: 60 fps at `medium`. Read `game.quality` for detail limits.
- Respect `game.settings.v.reducedMotion` and `shake`. All text in clear simple English.
- Colours, light and shapes match the creature art: rich, natural daylight, painterly, soft; see `/tmp/claude-0/s/398885315569/scratchpad/work/final/`.

## Units and axes
Metres, y up. A body with `yaw = 0` looks along +z; forward is `(sin yaw, 0, cos yaw)`. Map x grows east, z grows south. The world is 8192 m square, centre (0, 0). Convert `world.json` percent positions in `js/world/layout.js` only.

## The `game` object (also `window.game`)
`THREE, renderer, scene, camera, quality, bus, input, save, settings, query, time, dt, timeScale (slow motion), paused, post, data, ready`. Systems run in this order each frame: world, fx, audio, people, creatures, player, rings, combat, story, ui. Each is a class exported from its module: `constructor(game)`, `async init()`, `update(dt)`. `ui` and `audio` also run while paused.

**data** (loaded in main.js): `world`, `places` (cities, arenas, shrines, backpacks, pieces, fast travel), `classes[cls]` {name, color, color2, strong[], weak[]}, `creatures[]`, `byId[id]`, `quests`, `npcs`, `items`, `motion[id]`, `models[id]`.
Creature record: `{id:'fire_01', cls, n, legendary, name, animal, title, lives:'land|air|water', regions:[..], time:'day|night|any', temper:'calm|curious|proud|fierce|shy', why, story, personality, look, ring:{look, motif}, colors:[hex..], food, stats:{hp,atk,def,spd}, moves:[{id,name,kind,power,cost,cool,range,text,stage}], finisher:{...same, stage:4}, stages:[{name},{name},{name}], size}`. `kind` is one of: `bite, slash, slam, charge, bolt, volley, beam, wave, rain, burst, trap, pool, shield, heal, buff, dash, grab, summon`.
Model record: `{file, far, tris, head:[x,y,z], H, lift, pose, stage}`. Files `assets/creatures/<id>.glb` (stage 3), `<id>_s1.glb`, `<id>_s2.glb`; many arrive later, so fall back to an existing model of the class or a tinted placeholder, never crash.

**Actor**: player and creatures share it: `{pos:Vector3 (feet), vel, yaw, radius, height, hp, maxHp, energy, maxEnergy, level, team:'player'|'wild', alive, status:{}, cls, bonePos(name, outVec), play(animName, opts) -> seconds}`.

- `world`: `heightAt(x,z)`, `groundAt(x,y,z)` (terrain, platforms, bridges, floating islands: highest floor not above y+1.2), `normalAt(x,z,out)`, `waterAt(x,z)` (surface height or -Infinity), `regionAt(x,z)`, `biomeAt(x,z)`, `collide(pos, radius)` pushes pos out of solids, `addCollider({x,y,z,r,h})` returns a remove function, `addPlatform({x,z,w,d,y,yaw})`, `rayGround(origin, dir, max)`, `hour` 0..24, `weather`, `setWeather(name)`, `teleport(pos)` (loads around it first), `sun`.
- `fx`: `burst(pos,{cls,size,power})`, `projectile({from,dir,speed,cls,size,look,onUpdate,onHit})`, `beam(from,to,{cls,width,time})`, `shockwave(pos,{cls,radius})`, `trail(object3D,{cls,width,time})` returns stop, `aura(actor,{cls,strength})` returns stop, `decal(pos,{cls,radius,time})`, `telegraph(shape:'circle'|'cone'|'line',{pos,yaw,radius,length,angle,time})` returns cancel, `number(pos,text,{kind})`, `shake(amount,time)`, `flash(color,amount,time)`, `slowmo(scale,time)`, `light(pos,color,power,time)`, `cast(kind, cls, {actor,target,dir})` a full good-looking default for every ability kind and class.
- `creatures`: `spawn(id,{stage,level,pos,wild,boss,team}) -> Promise<Creature>`, `list`, `nearest(pos,r,filter)`. Creature = Actor + `{id,data,stage,wild,boss,state,root,moveTo(pos,speed),stop(),lookAt(pos),setStage(n),dispose()}`.
- Animation names every creature and rider answers to: `idle, walk, run, jump, fall, land, swim, fly, glide, bite, slash, slam, charge, cast, roar, tail, guard, hit, stagger, dodge, faint, sleep, wake, eat, happy, sad, evolve, wear, special`.
- `player`: Actor + `camYaw, camPitch, aim (camera direction), mode:'human'|'creature', body (creature being worn or null), lockTarget, cutscene(fn)`, `controlled` (false while in cutscenes).
- `rings`: `owned[]` of `{uid,id,level,xp,stage,copies,bond,hunger,rest,mood,skin}`, `equipped[3]` uids, `active` index, `add(id,opts)`, `throwRing(slot)`, `recall()`, `wear(slot)`, `unwear()`, `transform(stage 4|5)`, `companion` (Creature out in the world), `model(id, {stage}) -> Object3D` the unique ring model, `icon(id) -> dataURL`, `pieces`, `recipes`, `forge(recipeId)`, `feed(uid,itemId)`, `rest(uid)`, `gainXp(uid,n)`, `capacity`.
- `combat`: `cast(actor, move, {dir,target})`, `damage(target,{amount,cls,from,kind,knock}) -> dealt`, `heal(actor,n)`, `basic(actor)`, `startBoss(creature,{arena})`, `boss` {creature, phases, phase} or null, `effect(cls,targetCls)` 0.5/1/1.6, `inFight`.
- `ui`: `toast(text,{icon,kind})`, `dialogue([{who,text,face}],{choices}) -> Promise<index>`, `open(name)`, `close()`, `current`, `prompt(text,key)`, `cinematic(on)`, `title()`, `confirm(text) -> Promise<bool>`.
- `story`: `flags`, `quests`, `start(id)`, `advance(id,step)`, `track(id)`, `done(id)`, `objective` {text,pos}.
- `audio`: `play(name,{pos,gain,rate})`, `music(mood)`, `loop(name,{pos,gain}) -> stop`. Unknown names must be silent, never errors.
- `people`: `spawn(npcId,pos) -> npc`, `nearest(pos,r)`, `humanoid({look}) -> {root, play, update}` the shared animated human used by the player and all townsfolk.

**Events** on `game.bus`: `boss:start {creature}`, `boss:hp {hp,max}`, `boss:phase {index,name}`, `boss:end {won,creature}`, `hit {target,from,amount,cls,crit}`, `heal`, `faint {actor,by}`, `cast {actor,move}`, `ring:add {id,uid,first}`, `ring:throw`, `ring:recall`, `ring:wear {id,uid}`, `ring:unwear`, `ring:transform {stage}`, `ring:transform:end`, `evolve {uid,id,stage}`, `level {uid,level}`, `forge:done {id}`, `piece {id,n,of}`, `item {id,n}`, `backpack`, `region {region}`, `quest:start|step|done {id}`, `dialogue:open|close`, `menu:open|close {name}`, `player:down`, `player:respawn`, `time {hour}`, `weather {name}`, `lore {text}`.

## Feel targets
- **Battle**: real-time action. Lock on, dodge with a short invulnerable moment, guard, basic combo of three, four abilities, finisher. Every hit: wind-up you can read, impact with hit-stop (40 to 90 ms), sound, number, knock-back, spark in the attacker's element. Enemies announce attacks with telegraphs. Fights are fair, 1 to 2 minutes for wild creatures, 3 to 6 for bosses.
- **Boss bars**: big named bar with title, class emblem, phase marks, delayed white damage trail, stagger meter; intro title card and a short camera move.
- **Transformation** (wearing a ring, and stage 4/5): the showpiece. The ring leaves the hand, grows, spins around you, its element floods the ground, your body turns to light and flows into the creature's shape, it lands with a shockwave and roars. Under 3 seconds, skippable after the first time, different in feel for each class.
- **Throwing**: the ring flies in an arc, opens on the ground as a glowing circle and the creature rises out of it. Recall: it dissolves into the ring and the ring flies back to your hand.
- **Exploring**: something worth walking to is always in sight; every region has its own light, plants, sounds and creatures.

## Added by the person on 23 December (all of it is wanted)
**Living in the world.** The Ringbearer gets hungry and tired and can eat, rest and sleep; ring creatures need feeding and care too. It gives rhythm and small rewards, it never nags and never kills by itself: well fed and rested means more stamina, health and faster healing; hungry or tired means less. Pick berries, fruit, mushrooms and herbs, fish with a rod, hunt ordinary animals with a bow (no guns anywhere), cook at a fire or in a kitchen. Ring creatures are never eaten: food comes from ordinary wildlife (fish, fowl, hares, hogs and so on, plain and natural looking, clearly not ring creatures).
**Building.** Build houses and a base anywhere sensible: foundations, walls, roofs, doors, stairs, fences, furniture, kitchen, fields, nests for your rings, towers. Ring creatures do jobs there that fit their animal and class. Wild ring creatures sometimes raid the base and you defend it together with your rings.
**Villages.** Every class has one home village in its own land (`classes[cls].home`, `.village`), built in that class's and biome's style. All 12 normal creatures of the class live around it. The village has a Keeper and holds one of the class's two legendaries as its guardian; the second legendary hides somewhere else and appears once the first is won. `data/villages.json`: `{cls, region, village, keeper, guardian, second}` (owner: story).
**Fighting must be intuitive, quick and interactive**, best of all as a transformed creature, with room for your own strategy: choose four of six moves, combine three rings, swap in a fight, chain elements between rings, read and punish.
**Three against three.** Team battles with three rings each, balanced by level, against rivals, village champions and other players. Multiplayer comes later, so keep every fight free of hidden single-player assumptions: a fighter is driven by a controller (`human`, `ai`, later `remote`), damage uses only the data of the two fighters, randomness comes from a seeded generator of the match.
**Weaknesses.** Class wheel (`strong`, `weak`: 1.6 and 0.6) plus one personal weakness and resistance per creature: `soft` (1.3) and `tough` (0.75).
**Boss difficulty rises slowly** over the whole game: `startBoss(creature, {tier})`, tier 1 to 14 (12 = last guardian, 13 = legendary seconds, 14 = Aeonyx), by gates lit, never by a sudden wall.

New systems (order: ... combat, wildlife, survival, building, arena, story, ui) and data:
- `wildlife` (js/wildlife/, data/wildlife.json): `spawn(kind,pos)`, `list`, `nearest(pos,r,filter)`; ordinary animals and fish are Actors with `kind`, `loot`, `alive`; `fishAt(pos)`.
- `survival` (js/survival/, data/food.json): `food`, `rest` 0..100, `tool` (`gauntlet|bow|rod|axe|pick|hammer`), `setTool(t)`, `eat(itemId)`, `cook(recipeId)`, `sleep(hours)`, `camp()`, `gather(node)`, `buffs`; the bag is `story.bag` with `give/take/count`.
- `building` (js/building/, data/buildparts.json): `enter()`, `leave()`, `active`, `place(part,pos,yaw)`, `remove`, `bases`, `assign(uid,job)`, `jobs`, `raid(level)`.
- `arena` (js/arena/): `startTeam({mine:[uids], foe:{name,rings:[{id,level,moves}]}, rules}) -> Promise<{won}>`, `exportTeam(uids) -> code`, `importTeam(code) -> team`, `match`.
- Rings carry `moves` (the four chosen of six) and `job`.
Input actions: `build` B, `tool` X, `camp` G, `swap1..3` 5 6 7.
Events: `food {value}`, `rest {value}`, `eat {id}`, `sleep {hours}`, `cook {id}`, `catch {kind,size,record}`, `hunt {kind}`, `gather {id,n}`, `tool {tool}`, `build:place|remove|done`, `base:raid {level}`, `base:safe`, `job {uid,job,made}`, `match:start|swap|end`, `reaction {name,target}`.
