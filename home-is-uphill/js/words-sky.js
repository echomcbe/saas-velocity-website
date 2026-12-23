// The words for fog, thunder, the earthquake and the whirlwind.
export default {
  fog: {
    thoughts: ["Fog. The mountain's gone, and most of my feet.", "The trees turn up one at a time, as if they've been waiting behind something.", 'Everything sounds close. A drip. A crow. My own nose.', 'Thirty-one goats would be a comfort about now. One would do.', 'I stop. Going the wrong way fast is still going the wrong way.', "The hat's gone grey with wet beads. I check it's still red underneath."],
    hint: 'Listen for the bells on the posts. Walk to the ring, stop, and listen for the next.',
    ring: ['There you are. Next.', 'Found you. Who else is out here?', 'Ding. That one had a cold.', 'Got it. My ears are doing all the walking.'],
    odd: "That bell's off on its own, and it's lower than the rest. Somebody hung it where nobody would look.",
    tin: 'Open the tin under the bell', open: ['A tin box, dry inside. Wicks, sea glass, and a slate that says: FOR WHOEVER LISTENED.', "I put the lid back on. Somebody else will be lost here one day, and I'll leave them a feather."],
    above: ["Oh. I've come out of the top of it.", "The whole island's gone under, and the mountains are standing about in it like they're having a bath."],
    lift: "It's lifting. There was a whole hillside there, the entire time."
  },
  storm: {
    near: ['The sky over the sea has gone the colour of a bruise.', "That cloud's got a top like an anvil and a bottom like the end of the day."],
    count: ["One goat, two goats, three goats, boom. It's three goats away.", 'One goat, bo... That was close.'],
    strike: 'It hit that tree. The one right there. The one I was going to stand under.',
    fell: ["The tree's down across the path, and it's still smoking.", 'Up and over, then. Sorry, tree.'],
    shelter: ['Dry in here. Ish.', "The rain can have the path. I'll have this rock."],
    wetHint: 'You are getting soaked and cold. Stand under a roof, by a fire or behind a big rock.'
  },
  quake: {
    before: ['The birds have stopped. All of them, at once.', "A deer goes past me downhill and doesn't even look.", "The pebbles on the path are walking. Nobody's touching them."],
    during: ['Down! Hold on!', "The ground's moving!"],
    crack: "The path's gone. There was path there, and now there's a hole with a draught in it.",
    how: { keys: 'Run at the crack and press Space to jump, or cross on the fallen tree.', touch: 'Run at the crack and tap Jump, or cross on the fallen tree.', pad: 'Run at the crack and press A to jump, or cross on the fallen tree.' },
    hold: { keys: 'Press S to drop down and hold on.', touch: 'Tap Slide to drop down and hold on.', pad: 'Press B to drop down and hold on.' },
    rock: 'Rocks! Out of the way!', hit: 'Ow. That was a rock. It meant it.',
    slip: 'My feet go, my hands stay. I climb out where I went in.', slipFar: 'Fingertips. Elbows. One knee. Then all of me, on the right side of it.', over: "I'm across. I don't look down until I am, and then I look for quite a while.",
    after: ['It stops. My legs carry on by themselves for a bit.', 'A long rumble somewhere up top, then dust, then one late stone.', "I've been on boats that moved less. Not many.", 'At home the cheese shelves would be on the floor, and Pudding with them.'],
    wall: "There's a wall down in the crack. Square stones, laid by somebody, a long time under the path.",
    small: ['A little shake. Just the mountain turning over.', 'The ground clears its throat, and thinks better of it.'],
    neighbours: { marta: "Every tool came off my wall. First time I've seen the little saw since spring.", pip: 'The ground did a wobble! I counted it. It was one. A long one.', ona: 'I lost two cups. The ugly one is fine, of course.', ilse: "I was halfway along a fence when it hit. It's a much better fence now.", bram: "Twenty years I've been drawing that ridge. It might have asked before moving.", jonas: 'Chimney wobbled. Stove stayed put. Sensible stove.' }
  },
  twister: {
    far: ['Out on the sea, the cloud has let down a long grey rope.', "It's turning. Where it touches the water, the water's going up.", "It's coming ashore. I didn't know they were allowed."],
    near: ['Run!', 'Rocks! Get behind the rocks!', 'Grab the root! Hold the hat!'],
    hold: { keys: 'Hold Space to hang on. Let go for a breath between the gusts.', touch: 'Press and hold to hang on. Let go for a breath between the gusts.', pad: 'Hold A to hang on. Let go for a breath between the gusts.' },
    blown: 'My fingers go, and I go with them. Not far. Far enough.',
    after: ["Quiet. Leaves coming down like they've got all day.", "There's a herring on the path. We're a long way from the water.", 'A whole line of firs, laid over neatly, all pointing the same way.', 'Me, hat, two arms, two legs. I count again to enjoy it.'],
    again: ["There's one of those ropes out at sea again. It can stay there."],
    neighbours: { marta: "It took my washing. If you find a large grey vest, you didn't.", pip: 'It rained fish! Dad woke up for nearly all of it.', ona: "There was a herring in my teapot. I didn't invite it.", ilse: "I tried to paint it. It wouldn't sit still. Rather like you.", bram: "It moved a sandbank. I'm sending the sea a bill for the ink.", jonas: 'Saw it from the hut. It was two miles off. I still shut the door.' }
  },
  ask: { quake: 'Did you feel the ground shake?', twister: 'Did you see the whirlwind?' },
  wall: {
    wet: { keys: 'Wet hands slip off small holds. Press X to shake them dry.', touch: 'Wet hands slip off small holds. Tap Dry hands to shake them off.', pad: 'Wet hands slip off small holds. Press the left stick to shake them dry.' },
    dry: 'Dry hands', dried: ['Shake, shake, wipe. That will do for a bit.', 'Dry enough to argue with a rock.'], late: "My fingers are sliding.", roof: 'This hold is out of the rain. My hands stay dry here.',
    gust: { keys: 'Wind. Keep both hands on and hold Space until it passes.', touch: 'Wind. Keep both hands on and hold Dry hands until it passes.' },
    left: 'Stones coming down on the left. Get to the right!', right: 'Stones coming down on the right. Get to the left!', middle: 'Stones! Pull in close!',
    safe: ['They go past with a noise like dropped plates.', 'One of them takes a bow off my hat and carries on.'], hit: 'A stone clips my arm.'
  }
};
