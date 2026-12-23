// The words of the opening, from the story. Each line: who says it, what they say.
export const LINES = {
  black: [["dad", "Oh, my love she had a goat, and the goat she had my coat..."], ["aren", "That's not how it goes."]],
  lamp: [["dad", "Lamp. Up. I can't see what I'm doing."], ["aren", "You couldn't see it at lunch either."], ["dad", "Higher. There's my beautiful child."]],
  banter: [["dad", "Six goats sold, nineteen cheeses. I'm a man of business."], ["aren", "You gave one away for a song."], ["dad", "It was my song. They paid me to stop."], ["aren", "Where's Mina's boat?"], ["dad", "Under the cheese. It'll be the only one that smells."]],
  light: [["dad", "Look. Wait for the top of the wave. There."], ["dad", "That's your mother."], ["aren", "How far is that?"], ["dad", "Supper, if we're polite to the wind."]],
  hat: [["dad", "I need both hands. Mind my hat."], ["dad", "Don't wear it. You've got a big head."]],
  turn: [["aren", "If we're late, Mum'll come looking."], ["dad", "She won't. Lost goat, lost husband: light the lamp and stay put."], ["aren", "You've never stayed put in your life."], ["dad", "It's a very good rule for other people."]],
  wave1: [["dad", "Nose into it!"], ["dad", "Lovely. You get that from me."]],
  wave2: [["dad", "Again! Bigger!"]],
  wave3: [["aren", "You've tied that wrong."], ["dad", "I've tied it how I always"]],
  under: [],
  shore: [["aren", "Somebody said, \"Oh. It's not a log.\""], ["aren", "I asked where Dad was. She rowed for a long time without answering."]],
  title: [["none", "Home Is Uphill"], ["aren", "Two weeks in Marta's boat shed. Then I stood up."]]
};
export const PROMPTS = {
  lamp: { touch: "Hold to lift the lamp", keys: "Hold E to lift the lamp", pad: "Hold A to lift the lamp" },
  banter: { touch: "Drag to move the lamp", keys: "Mouse or A and D to move the lamp", pad: "Stick to move the lamp" },
  light: { touch: "Drag to look north", keys: "Mouse or A and D to look north", pad: "Stick to look north" },
  hat: { touch: "Tap the hat", keys: "Press E to take the hat", pad: "Press A to take the hat" },
  wave1: { touch: "Drag to turn into the wave", keys: "A and D to turn into the wave", pad: "Stick to turn into the wave" },
  wave2: { touch: "Drag hard to turn into it", keys: "Hold A or D to turn into it", pad: "Hold the stick to turn into it" },
  wave3: { touch: "Press and hold to hang on", keys: "Hold Space to hang on", pad: "Hold A to hang on" },
  under: { touch: "Hold to reach", keys: "Hold E to reach", pad: "Hold A to reach" },
  shore: { touch: "Swipe up to lift your head", keys: "Press W to lift your head", pad: "Stick up to lift your head" }
};
// Only on a slow line, while the pictures are still on their way.
export const WAIT = 'Looking for the matches';
