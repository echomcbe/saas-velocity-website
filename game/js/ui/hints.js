// The one line of help in a fight: at most eight words, one at a time. The long rule of it waits on the pause page (battle.rules).
// [words, sign, done] per fight and key. done: 'swap' | 'move' | 'hit' = the line goes as soon as you have done that. A missing key shows nothing new but is still kept for the pause page.
export const HINTS = {
  twelvane: {
    turn: ['Two parts shine. Swap to beat them!', 'swap', 'swap'], turn2: ['Swap to the glowing ring!', 'swap', 'swap'], whole: ['Swap to the glowing ring!', 'swap', 'swap'],
    choose: ['Strike a feather. You choose the order.', 'attack', 'hit'], one: ['All your rings are of one kind.', 'ring'], scales: ['Let every ring win some feathers.', 'swap'], trial: ['Read the sign. Then strike the feather.', 'info'],
    heavy: ['Swap! Another ring ends this one.', 'swap', 'swap'], nudge: ['Strike a feather in the ground.', 'attack', 'hit'], inout: ['Step where it just struck!', 'run', 'move'], word: ['Slip through the gaps!', 'run', 'move'],
    home: ['Won! Choose the next feather.', 'check', 'hit'], full: ['Your blows return. Move on the beat!', 'run', 'move'], empty: ['The circle is empty. Strike now!', 'attack', 'hit'], tip: ['Swap! Another ring strikes the last.', 'swap', 'swap'],
    s_fire: ['Leave the fire by its gap!', 'run', 'move'], s_water: ['Find the gap in the wave!', 'run', 'move'], s_ice: ['Stand between the arms.', 'run', 'move'], s_earth: ['Step in behind the blow!', 'run', 'move'], s_leaf: ['Step on the sprouts first!', 'run', 'move'], s_magic: ['The middle is safe!', 'run'],
    s_sky: ['Walk with the storm\'s eye!', 'run', 'move'], s_electric: ['Step aside at each leap!', 'run', 'move'], s_fairy: ['Walk with the gaps!', 'run', 'move'], s_poison: ['Lead the puffballs away!', 'run', 'move'], s_light: ['Two hands turn. Stay clear!', 'run', 'move'], s_dark: ['It goes dark. Stand by a lantern!', 'run', 'move'],
  },
  kairoth: {
    shadow: ['Watch its shadow: it moves first.', 'info'], young: ['Young side: many quick blows.', 'attack', 'hit'], old: ['Old side: slow. Strike after it.', 'attack'], hand: ['Get behind the sweeping hand!', 'run', 'move'], rain: ['Falling drops. Keep walking!', 'run', 'move'],
    eye: ['Eye open: save your strong blows!', 'guard'], back: ['Time turned back. Same blows again.', 'info'], ghost: ['Your own blows come back. Move!', 'run', 'move'], one: ['Only the shining ring can move.', 'swap', 'swap'], oneEnd: ['It all falls now!', 'run', 'move'], two: ['It kept your blows. Watch out!', 'info'], three: ['Its shadow is closer now. Quick!', 'info'],
    hurry: ['Be still when it is still.', 'guard'],
  },
  vastaryn: {
    look: ['It is measuring you.', 'info'], hit: ['Strike the light that comes out!', 'attack', 'hit'], far: ['Too far. Hit the light in the gates.', 'attack', 'hit'], rim: ['A gate glows. Step away!', 'run', 'move'], claw1: ['Step aside, then strike the claw!', 'attack', 'hit'],
    head: ['Get behind the turning light!', 'run', 'move'], many: ['Gates all round. Keep moving!', 'run', 'move'], doors: ['Step into a ground gate.', 'run', 'move'], flip: ['Hold on to a stone!', 'run'], fold: ['Leave the ring, or stay inside.', 'run', 'move'], point: ['Run from the dark point!', 'run', 'move'],
    lies: ['Its breast is open. Strike now!', 'attack', 'hit'], two: ['Now it turns the world over.', 'info'], three: ['Its blows run through all gates.', 'info'],
  },
  aeonyx: {
    turn: ['Two parts shine. Swap to beat them!', 'swap', 'swap'], turn2: ['Swap to the glowing ring!', 'swap', 'swap'], two: ['Swap to the glowing ring!', 'swap', 'swap'], whole: ['Swap to the glowing ring!', 'swap', 'swap'],
    inout: ['Step where it just struck!', 'run', 'move'], square: ['Stay in the square, then leave!', 'run', 'move'], word: ['Slip through the gaps!', 'run', 'move'], shell: ['Free its parts first.', 'attack', 'hit'], open: ['Shell open! Strike now!', 'attack', 'hit'], loose: ['Beat the loose parts.', 'attack', 'hit'],
    home: ['One is home. It helps you now.', 'check'], all: ['Now crack the shell!', 'attack', 'hit'], clock: ['Get behind the hand!', 'run', 'move'], hand: ['Run out of the ring!', 'run', 'move'], stars: ['Falling stars. Keep walking!', 'run', 'move'], unmake: ['Step off the empty line!', 'run', 'move'], undo: ['Run through your light, or swap.', 'run', 'move'],
    full: ['Your blows return. Move on the beat!', 'run', 'move'], empty: ['The circle is empty. Strike now!', 'attack', 'hit'],
    s_fire: ['Leave the fire by its gap!', 'run', 'move'], s_water: ['Find the gap in the wave!', 'run', 'move'], s_ice: ['Stand between the arms.', 'run', 'move'], s_earth: ['Step in behind the blow!', 'run', 'move'], s_leaf: ['Step on the sprouts first!', 'run', 'move'], s_magic: ['The middle is safe!', 'run'],
    s_sky: ['Walk with the storm\'s eye!', 'run', 'move'], s_electric: ['Step aside at each leap!', 'run', 'move'], s_fairy: ['Walk with the gaps!', 'run', 'move'], s_poison: ['Lead the puffballs away!', 'run', 'move'], s_light: ['Two hands turn. Stay clear!', 'run', 'move'], s_dark: ['It goes dark. Stand by a lantern!', 'run', 'move'],
  },
  call: { call: ['Hold to keep your ring!', 'ring'], stray: ['Touch your stray ring to win it.', 'ring'] },
  team: { rest: ['It needs a rest first.', 'rest'], deaf: ['It cannot hear. Call it back!', 'ring'], empty: ['No ring in this slot.', 'ring'] },
  giant: { a: ['Strike the shining leg!', 'attack', 'hit'], a2: ['Strike its shining sides!', 'attack', 'hit'], b: ['Jump beside it to climb on.', 'jump'], c: ['Break the weak places: it falls.', 'attack', 'hit'] },
};
// the words that jump out of a fight, the first time (see combat/words.js)
export const SHORT = {
  'Perfect dodge': 'Perfect dodge! Strike now!', 'Perfect guard': 'Perfect guard! Strike now!', Counter: 'Counter! A hard hit back.', Punish: 'It stands open. Hit now!', Interrupted: 'Heavy hits stop its attack.', Staggered: 'It staggers. Give it everything!', 'Guard broken': 'Guard broken. Hit it now!',
  'Weak place': 'Shining spots hurt it more.', 'Seen it': 'It knows that. Try something else.', Unseen: 'Hidden behind it, you hit harder.', 'Second wind': 'It stands up once more!', 'Perfect release': 'Perfect release: more power.', Fresh: 'Rested ring: it hits harder.',
  Burning: 'Burning: it keeps losing life.', Venom: 'Venom: losing life, more each dose.', Soaked: 'Soaked. Try electric or ice!', Chilled: 'Chilled. Keep going, it freezes.', Frozen: 'Frozen! One heavy hit breaks it.', Crushed: 'Crushed: easy to knock down.', Rooted: 'Rooted: it cannot walk.', Hexed: 'Hexed: every hit counts more.', Lifted: 'Lifted: it can do nothing.', Shocked: 'Shocked: it takes more damage.', Charmed: 'Charmed: its hits are weaker.', Shaded: 'Shaded: hitting it heals you.', Dazzled: 'Dazzled: slow and weak.',
};
