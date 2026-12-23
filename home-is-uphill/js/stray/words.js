// The words of The Stray, the free first island. One string is one tap on the screen.
// Corwin does not speak. { slate } is what is chalked on the slate, { act } is a stage direction.
// Corwin’s { who, text } lines in the story are slate too, except the one marked spoken.
// Story steps play in order: { think: [] } is Aren’s own head, { who, text } is somebody talking.
export default {
  intro: [
    "Pebbles. One of them is in my ear.",
    "The sea is still at it. It’s quieter about it now.",
    "I’ve got the hat in my hand. I don’t remember getting it there.",
    "Something is chewing. Close.",
    "That’s one of our cheeses."
  ],

  people: {
    hesper: {
      name: "Hesper Quill",
      job: "keeps the west half, and the birds",
      first: [
        "Cormorant. Big one. That makes four hundred and six.",
        "No. Cormorants don’t wear hats. Four hundred and five.",
        "You’re dripping. Sit. Not there, that’s where the soup goes.",
        "I’m Hesper. This is my half. The goat’s not anybody’s, so don’t look at me.",
        "Name? Aren. Aren what? Never mind, I’ve no room for surnames. I’ve got birds.",
        "Give me that hat. I’ll put it by the stove. You can have it back when it stops."
      ],
      again: [
        "You again. Good. Hold this ladle and don’t improve anything.",
        "I was just saying to Number Twelve. He didn’t care either.",
        "Don’t mind the socks. They’re clean. Some of them are clean.",
        "Your lips are blue. Were they that colour when you came? Don’t answer, eat.",
        "I’ve put you in the ledger. Temporary. Rent to be agreed.",
        "Four scarves. You’re wondering. One’s for the neck, the rest are for later.",
        "Sit out of the draught. No, that’s the draught. There."
      ],
      heard: [
        "Pell says you’ve been buying things. Pell says you paid. Nobody pays Pell.",
        "The birds say you’ve been across. A tern told me. Rudely."
      ],
      ask: [
        { q: "Ask about the lighthouse", a: [
          "Dark. Nine years. October.",
          "A boat hit the Teeth with four hundred turnips on it. Nobody hurt. Turnips everywhere.",
          "It was his watch.",
          "I’ve got the lens. He’s got the oil and the wick. He can sit and look at them."
        ] },
        { q: "Ask about her brother", a: [
          "What brother.",
          "Big. Two plaits. Tucks them in his belt like a fool. Is he still doing that?",
          "Not that I’ve looked.",
          "He said one thing to me, after. I said one first. Mine was better."
        ] },
        { q: "Ask about the Neck and the tide", a: [
          "Sea goes over it twice a day. Goes back twice a day. Very unreliable.",
          "No, it’s very reliable. I don’t like it, that’s all.",
          "I haven’t been closer than eighty steps. You can count them, I did.",
          "Watch the goat. She crosses when she likes and she’s never once been wet."
        ] },
        { q: "Ask about the birds", a: [
          "Tenants. Puffins in the ground floor, gannets on the stacks, terns wherever they please.",
          "Terns don’t pay. Terns come at your head. Wear the hat.",
          "Every one’s in the ledger. Name, address, what they owe.",
          "The gannets owe the most. They also smell the most. I don’t connect it."
        ] },
        { q: "Ask about the Teeth", a: [
          "North. Where the water goes white when it has no reason to.",
          "Six you can see at low water. Ask me which ones you can’t.",
          "All six.",
          "Boats go the long way round now. Three days longer. I hear about it."
        ] },
        { q: "Tell her about the storm", a: [
          "I heard it. It had my washing.",
          "A boat? How many on it?",
          "...",
          "Eat the soup. There’s more. I’ll make more."
        ] },
        { q: "Ask about the vest", a: [
          "It’s cork. It floats. I don’t, without it.",
          "Nine years I’ve had it on. I sleep in it. It’s like sleeping on a bottle.",
          "No, I never go near the water. That’s how well it works."
        ] },
        { q: "Ask about the goat", a: [
          "She came in the spring. Or she was here and I noticed in the spring.",
          "She eats my scarf ends. I’ve offered her the socks. She won’t have them.",
          "I put her down as a tenant once. She ate the page."
        ] },
        { q: "Ask what’s in the soup", a: [
          "Water, onion, limpets, and the thing I always put in.",
          "Nettle. It’s nettle. It was going to be a secret but you’ve a face that would ask twice.",
          "He puts cream in his. He hasn’t got a cow. Think about that."
        ] },
        { q: "Say you have to get home", a: [
          "Home. Which?",
          "The third. That’s a long way to go in one boot and a wet hat.",
          "You’ve got boots. Both. Good. Better than I said.",
          "No boat calls here. Not since the turnips. Get warm first."
        ] },
        { q: "Ask to sleep here", a: [
          "Box bed. You shut the doors and you’re a jar of jam.",
          "Or the fire outside, if you like stars and being stood on by a goat."
        ] },
        { q: "Ask about the bow", a: [
          "Hares. Nine years behind with the rent, all of them.",
          "Take it. If one pays, don’t shoot that one.",
          "Bring it back with the string on. The last one didn’t. The last one was me."
        ] }
      ],
      goal: {
        ask: [
          "There’s a gull. Dorothy. Flat sixty. White feather over one eye.",
          "Not a penny in nine years. She used to bring a mussel shell. Mondays.",
          "I’m not worried. It’s the principle. Keep your eyes open, that’s all."
        ],
        during: [
          "Any sign? No. Course not. Why would I care. White feather, left eye.",
          "She used to tap on the window while I ate. Horrible habit.",
          "I’ve kept her ledge. Three others have asked for it. I told them it’s taken."
        ],
        done: [
          "Sitting on his wall. On his side.",
          "Is she fat?",
          "Fat. He’s been feeding her. He would.",
          "Well. Somebody had to.",
          "Don’t tell him I said that. Don’t tell him I said anything. Eat."
        ]
      },
      bye: [
        "Off you go. Mind the terns.",
        "Don’t fall off anything on my side. The paperwork.",
        "Come back hungry.",
        "Watch the edge. No, the other edge."
      ]
    },

    corwin: {
      name: "Corwin Quill",
      job: "keeps the east half, very quietly",
      first: [
        { slate: "GOOD MORNING.", act: "He looks at the sky." },
        { slate: "AFTERNOON. SORRY.", act: "He rubs it out with his beard." },
        { slate: "YOU ARE WET THROUGH.", act: "He gets up. It takes a while." },
        { slate: "SOUP?", act: "He points at the pot." },
        { slate: "CORWIN.", act: "He points at himself, then offers a very large hand." },
        { slate: "THE GOAT IS KNOWN TO ME.", act: "The goat looks elsewhere." }
      ],
      again: [
        { slate: "HELLO AGAIN. VERY NICE.", act: "He moves a coil of rope off the good stool." },
        { slate: "THERE IS BREAD.", act: "He cuts a slice as thick as the slate." },
        { slate: "DID SHE FEED YOU?", act: "He waits. He rubs it out before you can answer." },
        { slate: "MIND THE BARREL.", act: "It is already rolling." },
        { slate: "I WAS THINKING.", act: "He looks at it, and adds nothing." },
        { slate: "YOUR SOCKS. BY THE FIRE.", act: "He holds out his hand for them." },
        { slate: "NO NEED TO TALK.", act: "He sits. You both sit. It’s all right." }
      ],
      heard: [
        { slate: "PELL SAYS YOU ARE HONEST.", act: "He underlines it. From Pell, that’s something." },
        { slate: "YOU HAVE BEEN WEST.", act: "He sniffs your sleeve. Nettle soup." }
      ],
      ask: [
        { q: "Ask about the lighthouse", a: [
          { slate: "IT WAS HER WATCH.", act: "He holds it up." },
          { slate: "I THINK.", act: "He adds it very small, underneath." },
          { slate: "OIL AND WICK: MINE. LENS: HERS.", act: "He draws a line down the middle of the slate." },
          { slate: "ONE WITHOUT THE OTHER IS A SMELL.", act: "He shrugs." }
        ] },
        { q: "Ask about his sister", a: [
          { slate: "SHE IS WELL?", act: "He holds the slate very still." },
          { slate: "IS SHE STILL SMALL?", act: "He holds his hand level with his third button." },
          { slate: "SHE SAID SOMETHING.", act: "He does not write what." },
          { slate: "I SAID SOMETHING BACK. IT WAS MY LAST.", act: "He puts the chalk down for a bit." }
        ] },
        { q: "Ask about the Neck and the tide", a: [
          { slate: "TWICE A DAY. VERY PUNCTUAL.", act: "He taps a tide table older than you." },
          { slate: "WHEN THE GOAT SITS, SIT.", act: "He nods at the goat." },
          { slate: "I DO NOT GO ON IT.", act: "He looks at it for some time." }
        ] },
        { q: "Ask about the birds", a: [
          { slate: "THEY ARE HERS.", act: "He is feeding one as he writes." },
          { slate: "THIS ONE IS VISITING.", act: "A gull, white feather over one eye. It has visited so long there is a dent in the wall." },
          { slate: "THE TERNS ARE RUDE. I DO NOT LIKE TO SAY IT.", act: "He checks the sky first." }
        ] },
        { q: "Ask about the Teeth", a: [
          { slate: "BAD ROCKS.", act: "He chalks six dots." },
          { slate: "THE FIFTH HAD THE TURNIPS.", act: "He circles it." },
          { slate: "I STILL FIND THEM.", act: "He opens a drawer. One very old turnip." }
        ] },
        { q: "Tell him about the storm", a: [
          { slate: "YOUR BOAT?", act: "You nod." },
          { slate: "WHO ELSE?", act: "You don’t answer." },
          { slate: "I AM SORRY.", act: "He does not rub this one out. He turns it to the wall." },
          { slate: "MORE SOUP.", act: "He fills the bowl to the very top." }
        ] },
        { q: "Ask about the horn", a: [
          { slate: "FOG.", act: "He pats it." },
          { slate: "FOR WHEN A VOICE IS NOT ENOUGH.", act: "He reads it back to himself and frowns." },
          { slate: "IT IS VERY LOUD. NOT NOW.", act: "The goat has already left." }
        ] },
        { q: "Ask about the goat", a: [
          { slate: "SHE IS NOT MINE.", act: "There is a bed for her by the stove." },
          { slate: "SHE ATE AN APOLOGY.", act: "He shows a slate with a corner bitten off." },
          { slate: "NOT A GOOD ONE.", act: "He forgives her." }
        ] },
        { q: "Ask what’s cooking", a: [
          { slate: "FISH STEW WITH A LID ON.", act: "He lifts the lid. It’s a very good smell." },
          { slate: "CREAM.", act: "He does not explain where from." },
          { slate: "SHE BOILS NETTLES.", act: "He shakes his head. Then he looks west, a while." }
        ] },
        { q: "Say you have to get home", a: [
          { slate: "WHERE?", act: "You point north." },
          { slate: "THAT IS FAR.", act: "He counts the blue mountains on his fingers." },
          { slate: "NO BOATS CALL. NOT SINCE.", act: "He points at the dark tower and leaves it there." },
          { slate: "EAT FIRST.", act: "He underlines FIRST." }
        ] },
        { q: "Ask about the slates", a: [
          { slate: "PRACTICE.", act: "Forty slates. He straightens one." },
          { slate: "THE FIRST PART IS EASY.", act: "He points to the word HESPER, again and again." }
        ] }
      ],
      goal: {
        ask: [
          { slate: "WOULD YOU READ ONE?", act: "He takes a slate down and breathes on it." },
          { slate: "WHERE DOES IT GO WRONG?", act: "Most of it has gone into his beard." },
          { slate: "NONE OF THEM END.", act: "He waits, politely, for you to have an idea." }
        ],
        during: [
          { slate: "I ADDED A PART ABOUT THE WEATHER.", act: "He sees your face. He rubs it out." },
          { slate: "THIS ONE IS FOUR SIDES.", act: "A slate has two sides." },
          { slate: "SHORTER?", act: "He considers it. It is clearly a new thought." }
        ],
        done: [
          { slate: "HESPER. THERE IS SOUP.", act: "He writes it slowly. He reads it twice." },
          { slate: "IS THAT ENOUGH?", act: "You think about it. You nod." },
          { slate: "IT IS FINISHED.", act: "His hand goes to his beard, and stops." },
          { slate: "THANK YOU.", act: "He puts the other slate inside his coat, where it’s dry." }
        ]
      },
      bye: [
        { slate: "GOODBYE. TAKE CARE.", act: "He raises one hand and leaves it up." },
        { slate: "MIND THE EDGE.", act: "He points at three edges." },
        { slate: "TAKE THIS.", act: "Bread, wrapped in a clean cloth." },
        { slate: "COME BACK ANY TIME. OR NOW.", act: "He is already reaching for a bowl." }
      ]
    },

    pell: {
      name: "Pell",
      job: "curator of the Museum of Things That Were Not Mine",
      first: [
        "Welcome. Admission is one of anything. Goats get in free because I can’t stop them.",
        "I’m Pell. This is the museum. It’s also my bed, so don’t touch the big exhibit.",
        "You came out of the sea. I can tell. You’ve got the look of things I find.",
        "Don’t worry. I don’t keep people. No shelf.",
        "I’m not on her side or his. I’m on the hump."
      ],
      again: [
        "Back again. That makes you a regular. There’s no prize.",
        "I’ve had the hat of my dreams since this morning. It’s on me. This is it.",
        "Looking or buying? Looking costs less.",
        "I’ve moved the spoons. You won’t notice. I wanted somebody to know.",
        "One long boot, one short. I’m waiting for the sea to finish its thought.",
        "Careful, that shelf is load-bearing. It’s bearing that other shelf.",
        "You look warmer. I liked you blue as well, don’t feel you had to."
      ],
      heard: [
        "I hear you’ve been shot up a rock by the sea. Did you keep anything you found up there? Just asking.",
        "Somebody’s been asking after you. Small, loud. Didn’t ask. Mentioned you nine times."
      ],
      ask: [
        { q: "Ask about the lighthouse", a: [
          "Off since before me. I came seven years ago on a door.",
          "I asked her why. She talked till dark. I asked him why. He wrote one word and rubbed it out.",
          "I’ve got a lamp of my own. It was not mine. It doesn’t work either."
        ] },
        { q: "Ask about the Quills", a: [
          "They both ask how the other one is. In their way.",
          "She asks if he’s dead yet. He asks if she’s eating.",
          "I say I charge for that. They both pay. It’s my best line."
        ] },
        { q: "Ask about the Neck and the tide", a: [
          "I live on the only bit that stays dry. Mostly. Twice it didn’t.",
          "Stones showing, go. Weed floating, hurry. Me waving, you’re already late.",
          "The goat knows. I’ve tried following her. She knows that too."
        ] },
        { q: "Ask about the birds", a: [
          "Not exhibits. Tried once. A gannet disagreed.",
          "The puffins stare because nobody’s told them not to.",
          "Feathers I’ll take. Feathers are what birds weren’t using."
        ] },
        { q: "Ask about the Teeth", a: [
          "Best shop on the island. Horrible, though. Every good thing I’ve got came off somebody’s bad night.",
          "Don’t go out to them. There’s no landing. I’ve looked from every side of my bath."
        ] },
        { q: "Ask what the storm brought in", a: [
          "A tin of peppermints. A cheese. One oar.",
          "Had a few of the mints. Sorry. There’s most left.",
          "There was a smoke on the Teeth, two mornings. I thought it was spray.",
          "There’s no landing there. Third morning, nothing.",
          "Have the tin. I don’t charge for that. That isn’t a thing. That’s somebody’s."
        ] },
        { q: "Ask about the prices", a: [
          "I charge for things. That isn’t a thing. That’s somebody’s.",
          "If it’s yours, you have it back. If you’re lying, I can tell, you go pink.",
          "Everything else is one of anything. A shell. A story, if it’s short."
        ] },
        { q: "Ask about the coat", a: [
          "Admiral’s. He’s not been in for it.",
          "Hat’s a lady’s, for gardens. Boots are two different people’s. I’m a whole crowd, really.",
          "Warmest thing is the hat. Don’t tell the coat."
        ] },
        { q: "Ask about the goat", a: [
          "She’s in the catalogue. Item one. She walked in before I had a catalogue.",
          "Label says Not Mine. She agrees with it."
        ] },
        { q: "Ask what there is to eat", a: [
          "Ship’s biscuit from three different ships. The middle one’s best.",
          "There’s also a tin with no label. I’m saving it for a day I feel lucky. Seven years."
        ] },
        { q: "Say you have to get home", a: [
          "North? I looked at north once. There’s a lot of it.",
          "I’ve had no home come in on the tide. So this one’s mine. Ish. It’s a boat upside down.",
          "If I find anything of yours after you’ve gone, I’ll keep it dry."
        ] }
      ],
      goal: {
        ask: [
          "One thing here bothers me. A wooden spoon. M.Q. burnt on the handle.",
          "It’s been stirred with for years. Somebody minds.",
          "I’ve got an idea who Q is. I’ve got two ideas. Would you ask them?"
        ],
        during: [
          "Any news on the spoon? I’ve had it in its own box. It’s a sardine box but it’s its own.",
          "Show it to both. Separately. Obviously separately.",
          "I’d ask myself, but they’d answer."
        ],
        done: [
          "Their mam’s. And she says he threw it, and he says she did.",
          "Did they both throw it? There’s only one spoon. That’s a hard thing to do.",
          "Well, I’m not choosing. It stays here. New label.",
          "“Theirs.”",
          "They’d have to come on the Neck to see it. I hadn’t thought of that. I had."
        ]
      },
      bye: [
        "Thank you for visiting. Please leave the way you came, or any way.",
        "Watch your feet on the weed.",
        "If you drop anything, I’ll be delighted.",
        "Bye. Come back with something sad and soggy."
      ]
    }
  },

  ballast: {
    meet: [
      "That’s a good cheese. That was a good cheese.",
      "Morning. No, carry on. You’ve started now.",
      "You’re not one of mine. You haven’t got the manners, and mine haven’t got any.",
      "One horn shorter than the other. Did you lose that or order it?",
      "Don’t look at me like I’m the one who’s washed up.",
      "All right. You can come."
    ],
    ahead: [
      "You’re going that way, are you. Then so am I, apparently.",
      "I can see you. You don’t have to keep looking round.",
      "Yes, that’s a rock. Lead on.",
      "Duchess does this. Walks ahead and pretends it was her idea.",
      "She’s got four feet and no satchel. It’s not a fair race."
    ],
    waiting: [
      "I’m coming. Some of us only have the two.",
      "Don’t sigh. Goats shouldn’t sigh.",
      "You’re allowed to go on without me. You won’t, but you’re allowed.",
      "Sat down. Looking at me. As if I’m the slow one. I am the slow one."
    ],
    eats: [
      "That was my sleeve.",
      "Not the map. There isn’t a map. Not the idea of a map.",
      "You can’t eat thrift. You’re eating thrift.",
      "Rope is not food. Ask anybody who’s hanging off it.",
      "Pudding ate a boat licence once. You’re not even close.",
      "Spit that out. Fine. Don’t."
    ],
    scratch: [
      "There? Behind the horn? There.",
      "Your coat’s full of salt. So’s mine.",
      "I’m only doing it because my hands are cold.",
      "You’re leaning. If I stop, you fall over.",
      "Good goat. Don’t let it get about."
    ],
    tide: [
      "Sitting. All right. We’re sitting.",
      "You’re the tide table, are you.",
      "Up she gets. That means the stones.",
      "You could’ve mentioned the water sooner.",
      "Dry feet. Smug about it."
    ],
    scared: [
      "It’s only the sea blowing its nose.",
      "It’s all right. It’s loud, it’s not coming.",
      "Come on, stand behind me. I know. It’s usually the other way.",
      "I didn’t like it either.",
      "Terns. Heads down, both of us."
    ],
    night: [
      "Budge up. You’re a very bony rug.",
      "You smell of wet. I’m not complaining. I’m saying.",
      "Mine at home sleep in a heap. You’d hate them. You’d be in charge in a week.",
      "He used to count them at night and get a different number every time.",
      "Stay there. Just stay there a bit."
    ],
    goodbye: [
      "You’re not coming.",
      "No. You live here. That was always the thing.",
      "I’ve got thirty-one at home. There’s room for thirty-two.",
      "All right. Stand in the door. Somebody should.",
      "Don’t eat the wick.",
      "Thank you for the feet."
    ]
  },

  story: {
    cove: [
      { think: [
        "I shouted “Dad” until it stopped being a word.",
        "Rocks, weed, me. A goat. Not him.",
        "My satchel. A hatch cover. It’s ours. Red paint he said was brown.",
        "I can’t feel my fingers. That comes first. Everything else can get in line.",
        "Driftwood. There’s a dry place under the arch."
      ] }
    ],
    fire: [
      { think: [
        "Come on. Come on.",
        "There. Small, but it’s ours.",
        "Hands first. Then the rest of me can queue.",
        "The goat’s lying on my feet. I didn’t ask. I’m not moving them.",
        "One night he lit a fire with a page of the tide table. We needed that page.",
        "If he’s ashore, he’ll go where there’s smoke. He can smell soup through a hill.",
        "Up, then. That’s where I’d look for him."
      ] }
    ],
    organ: [
      { think: [
        "Black stone in pipes, like somebody stacked them and stopped.",
        "Dry. Wide holds. One hand, then the other.",
        "She’s already up. She didn’t use any of these.",
        "Don’t look down. All right, one look."
      ] }
    ],
    top: [
      { think: [
        "Oh.",
        "Green all the way. Birds, thousands of birds, all talking.",
        "A lighthouse on the far rock. No smoke near it. No light in it.",
        "North. Three mountains, one behind the other.",
        "The last one’s ours. It looks about as big as my thumb.",
        "Down there, a chimney. Smoking. If he got ashore, he’s sitting beside it."
      ] }
    ],
    west: [
      { who: "hesper", text: "Stand still. I’ve got you in the telescope." },
      { who: "hesper", text: "Cormorant. Very big. In a hat." },
      { who: "aren", text: "I’m not a cormorant." },
      { who: "hesper", text: "You’d say that. All right, what are you? Cold. Come in." },
      { who: "aren", text: "Is there anyone else? From a boat?" },
      { who: "hesper", text: "There’s me, there’s him, there’s Pell. There’s you. I count, you know." },
      { who: "aren", text: "My dad was in it. Blue boat. He’d be singing." },
      { who: "hesper", text: "Nobody singing. I’d have heard. I’d have complained." },
      { think: [
        "She counts everything. She’d have said.",
        "I eat the soup. It takes a while to go down."
      ] },
      { who: "aren", text: "Then I need a boat. I have to look for him. I have to get home." },
      { who: "hesper", text: "There’s no boats. Nine years. No light, so they go the long way round us." }
    ],
    lens: [
      { who: "aren", text: "What’s that in the corner? It’s bending your socks." },
      { who: "hesper", text: "That’s the lens. Best sock drawer I ever had." },
      { who: "aren", text: "From the lighthouse?" },
      { who: "hesper", text: "My half of it. He’s got the other half, which is oil, which is no use to anyone." },
      { who: "aren", text: "So there’s no light." },
      { who: "hesper", text: "There’s no light. There’s very dry socks." },
      { who: "aren", text: "If there was one, would a boat come?" },
      { who: "hesper", text: "One would come to see what was wrong with it." },
      { who: "aren", text: "And if he’s out there, he could steer by it." },
      { think: [ "She stops stirring." ] },
      { who: "hesper", text: "You’d need oil. You’d need a wick. You’d need to go and ask him. I’m not asking him." },
      { think: [ "Two halves of a lamp. Then a light. Then a boat. Then Dad, then home. All right." ] }
    ],
    neckWait: [
      { think: [
        "The path goes into the sea and comes out the other side. In a while, I hope.",
        "The goat’s sat down.",
        "All right.",
        "A stone. Another stone. The sea’s taking its time about it."
      ] }
    ],
    neckCross: [
      { think: [
        "Round stones, all wet, all pretending to be still.",
        "Don’t stop. She isn’t stopping.",
        "A boat, upside down, with a chimney through it. Washing on the keel."
      ] }
    ],
    neckLate: [
      { who: "pell", text: "You’re going to want to run!" },
      { think: [
        "Water on both sides. Now it’s one side. It’s all one side.",
        "Run. Boots, run."
      ] },
      { who: "pell", text: "Lovely. Knees high. I’ve seen worse." }
    ],
    museum: [
      { who: "pell", text: "Welcome to the Museum of Things That Were Not Mine." },
      { who: "aren", text: "What are they now?" },
      { who: "pell", text: "Still not mine. Very patient about it." },
      { who: "pell", text: "Everything’s labelled. I did the labels. Don’t correct the spelling, it’s part of it." },
      { think: [
        "A tin of peppermints, dented. New on the shelf. No rust.",
        "I know the dent. He sat on it."
      ] }
    ],
    blow: [
      { think: [
        "The path stops. The rest of it is down there.",
        "A flat rock with a hole in it. The hole is breathing.",
        "Whoosh. Higher than a house. Then nothing. Then it breathes in.",
        "No. Goat. No.",
        "She looks at me. She goes up.",
        "She’s on the ledge, chewing. Oh, for goodness’ sake."
      ] }
    ],
    blowUp: [
      { think: [
        "Stand on it. Wait. Don’t think about which bits of me are over the hole.",
        "Aaaa",
        "I’m up. The sea has put me on a shelf.",
        "Water in my ears, water in my boots. I want to do it again."
      ] }
    ],
    east: [
      { think: [
        "Barrels, coils, a very tidy woodpile. A wall of slates.",
        "Every slate says HESPER at the top. Then it goes to smudge."
      ] },
      { who: "corwin", text: "GOOD EVENING. OR NOT QUITE." },
      { think: [
        "He’s the biggest person I’ve ever seen sat on the smallest stool.",
        "He puts a bowl in my hands before I’ve said a thing. It’s better than hers. Don’t tell her."
      ] }
    ],
    slate: [
      { who: "aren", text: "I need the other half of a light." },
      { think: [
        "He’s already getting up.",
        "A wick in waxed paper. A can of oil. He wipes the can first."
      ] },
      { who: "corwin", text: "YOURS." },
      { who: "aren", text: "Just like that? Nine years?" },
      { who: "corwin", text: "NOBODY ASKED." },
      { who: "aren", text: "And the lens?" },
      { who: "corwin", text: "SHE WON’T." }
    ],
    chairOut: [
      { think: [
        "A rope from his cliff to her side, and a chair hanging off it.",
        "It’s for taking people off wrecks. So it’s for me."
      ] },
      { who: "corwin", text: "IT IS VERY SAFE." },
      { who: "corwin", text: "IT WAS." },
      { think: [
        "Seals underneath. All looking up. Not one of them offering anything.",
        "Both halves from up here. You can’t tell where one stops."
      ] }
    ],
    tellHer: [
      { who: "aren", text: "He gave me the oil and the wick." },
      { who: "hesper", text: "Gave." },
      { who: "aren", text: "I asked." },
      { who: "hesper", text: "You asked. Hm. And what did he say?" }
    ],
    chairBack: [
      { think: [
        "She’s on her knees, taking socks out of the lens. One at a time."
      ] },
      { who: "hesper", text: "Tell him nothing." },
      { who: "hesper", text: "Tell him it’s heavy." },
      { think: [
        "A lens in my lap, big as a beer barrel. If I sneeze we both go in.",
        "It smells of feet. A hundred boats have missed this smell.",
        "She’s standing on the cliff in her vest. Further out than she needs to be."
      ] }
    ],
    cellarIn: [
      { think: [
        "The door at the foot of the Head is under half a cliff.",
        "Sea cave, then. Low water. In and out before it changes its mind.",
        "It goes dark, and then it goes blue."
      ] }
    ],
    cellarSwim: [
      { think: [
        "Cold. Cold, cold.",
        "The water lights up where I move it. My own hands, green and blue.",
        "Mina would make me do that again.",
        "Steps. Old ones, going up out of the water. Somebody built these to be used."
      ] }
    ],
    pipe: [
      { think: [
        "The lamp room’s air comes up this pipe. That’s what it’s for.",
        "I hold a flame to it. Nothing moves.",
        "My arm goes in to the shoulder. Grass. Feathers. String.",
        "A puffin’s nest. Old, flat, grey.",
        "One egg in it. Cold as a stone. I put it somewhere it won’t roll.",
        "Under the egg, paper. Writing on it."
      ] }
    ],
    page: [
      { think: [
        "A page from a watch book. October. Nine years back.",
        "Signed. Then signed again, different writing.",
        "Flame low, says one. Flame low, says the other.",
        "They were both up. The whole night. One floor apart.",
        "Each sat waiting for the other one to see to it.",
        "The flame had no air. It was a puffin.",
        "I want to laugh. I nearly do."
      ] }
    ],
    understand: [
      { think: [
        "Then I get to the other night.",
        "No stars. He kept looking up for them.",
        "There’s a light on this rock. There’s meant to be.",
        "He’d have seen it. He’d have known where the Teeth were.",
        "Instead there was a nest, and two people not asking.",
        "I sit on the step with the page. I don’t do anything for a bit."
      ] }
    ],
    storm: [
      { think: [
        "Thunder, through the rock.",
        "Up the stairs to a slit of window. It’s black out there and it’s only afternoon.",
        "I’ve seen this sky. From underneath.",
        "Clean the pipe. All of it. Every last bit of bird."
      ] }
    ],
    boatSeen: [
      { think: [
        "A light on the water. Small. Going up and down.",
        "It’s going straight for the Teeth.",
        "It could be him. It could be anybody. Somebody’s holding it.",
        "The tower stairs are gone above the second turn.",
        "Outside, then."
      ] }
    ],
    head1: [
      { think: [
        "Lens on my back. Strap across twice. Pull it till it hurts.",
        "The rock’s running with water. Hold on with all of each hand.",
        "Don’t look for the little light. Look for the next hold."
      ] }
    ],
    head2: [
      { think: [
        "The lens catches the wind like a barn door.",
        "Wait for the gust to finish. Now.",
        "Hang on, he said.",
        "I’m hanging on."
      ] }
    ],
    head3: [
      { think: [
        "My arms have stopped asking and started telling.",
        "Light still there. Closer to the white water. Too close.",
        "Rail. Iron. Got it.",
        "Over."
      ] }
    ],
    lampTop: [
      { think: [
        "Two people in the doorway, soaked, not looking at each other.",
        "One’s got a ledger up her jumper. One’s got a horn."
      ] },
      { who: "aren", text: "How did you get up here?" },
      { who: "hesper", text: "Goat path. Both sides of it." },
      { who: "aren", text: "There’s a goat path." },
      { who: "hesper", text: "You didn’t ask." },
      { who: "aren", text: "It was a puffin. In the air pipe. You were both awake." },
      { think: [
        "I give them the page. They read it without touching each other.",
        "Hesper opens her mouth."
      ] },
      { who: "aren", text: "No. Me." },
      { who: "aren", text: "My dad steers by the stars. There weren’t any. There should’ve been this." },
      { who: "aren", text: "Nine years. Because neither of you would ask did you want a hand." },
      { think: [ "Nobody says anything. Corwin doesn’t even write it." ] },
      { who: "aren", text: "There’s somebody out there. Hold the door." }
    ],
    lit: [
      { think: [
        "Lens in. It drops into its ring like it’s been waiting.",
        "Oil. Wick. His hands are too big for the job and he does it perfectly.",
        "One match.",
        "It breathes.",
        "White. The whole room, and then the whole sea."
      ] },
      { who: "hesper", text: "Well, turn it, then. It’s not a candle." }
    ],
    beam: {
      rocks: [
        { who: "hesper", text: "First one’s the Step. Flat. Hold it there till they see." },
        { who: "hesper", text: "The Loaf. Left of where you are. There. They’ve seen it." },
        { who: "hesper", text: "Two Sisters. Light the gap. No, the other gap." },
        { who: "hesper", text: "The Chimney. Only the top shows. Get it before they do." },
        { who: "hesper", text: "That’s the Turnip. You’ll know it. It’s had practice." },
        { who: "hesper", text: "Last one. No name. It’s never had anything to eat." }
      ],
      slow: [
        "Faster! They’re nearly on it!",
        "Ahead of them. Not on them. Ahead.",
        "They can’t dodge what they haven’t seen.",
        "My tenants move quicker than that."
      ],
      wrong: [
        "Other way!",
        "Back. Back. Too far.",
        "That’s a seal. Leave the seal.",
        "Left. Your left. My left. Both."
      ],
      good: [
        "There. Hold it.",
        "They’ve turned. Good. Next.",
        "Like that.",
        "That’s it, Hat."
      ]
    },
    shout: [
      { think: [
        "They’ve turned the wrong way. Right for the last one.",
        "Hesper’s screaming at the glass. They can’t see screaming.",
        "Corwin puts the horn to his mouth.",
        "He takes it away again."
      ] },
      { who: "corwin", text: "HESPER! HOLD IT LEFT!", spoken: true },
      { think: [
        "She doesn’t look at him. She puts her hands over mine and holds it left.",
        "The little light swings. Past the white water. Past it.",
        "Then it’s in the lee, and it’s only rain.",
        "“You’ve gone grey,” Hesper tells him. She still isn’t looking."
      ] }
    ],
    dawn: [
      { think: [
        "Grey. Flat sea. The lamp still going because nobody’s told it.",
        "I’m on the floor. Somebody’s put four scarves on me.",
        "I’m very hot. I’m very cold.",
        "Boots on the path. A boat pulled up below."
      ] }
    ],
    marta: [
      { who: "marta", text: "Oh. It’s not a log." },
      { who: "marta", text: "Nine years dark, then it’s going round. I came to see who’d fallen down the stairs." },
      { who: "hesper", text: "Nobody fell down the stairs. There aren’t any." },
      { who: "marta", text: "I’m Marta. You’re burning up. Can you stand?" },
      { who: "aren", text: "Did you find anyone else?" },
      { think: [ "She looks at the sea before she answers." ] },
      { who: "marta", text: "Just you. But this came in on my beach, the morning after." },
      { think: [
        "A cork float. An A burned into it, a bit crooked.",
        "He does them after supper, with a hot nail. He sings while he does them."
      ] },
      { who: "aren", text: "That’s Dad’s." },
      { who: "marta", text: "Then his boat went by Kettle Island, or some of it did. That’s where I live." },
      { who: "hesper", text: "Your hat. It’s dry. Don’t thank me, it was in the way." },
      { who: "corwin", text: "THROAT." },
      { who: "hesper", text: "Well, don’t shout, then." },
      { who: "corwin", text: "SOUP?" },
      { who: "hesper", text: "...Go on." }
    ],
    after: [
      { think: [
        "The goat stands in the lighthouse door. I wait. She waits.",
        "She isn’t coming."
      ] },
      { who: "marta", text: "Where’s home?" },
      { who: "aren", text: "North. On top of the third mountain." },
      { who: "marta", text: "I can’t take you there. It’s all teeth, north of me. You can’t see them from a boat." },
      { who: "aren", text: "Where can you see them from?" },
      { who: "marta", text: "The top of mine." },
      { think: [
        "The beam goes round once more, over the sea, and stops a moment on three mountains.",
        "Kettle Island. Ask about the float. Climb up, draw the rocks, go home."
      ] },
      { who: "marta", text: "After you’ve slept." }
    ],
    endcard: [
      { who: "none", text: "The Stray is lit." },
      { who: "none", text: "Kettle Island: the first mountain" },
      { who: "none", text: "Not now" }
    ]
  },

  messages: [
    {
      id: "notAsking", from: "hesper", to: "corwin", when: "first visit east",
      said: [ "If you run into him, I’m not asking how he is.", "And if he’s thin, I don’t want to know how thin." ],
      choices: [
        { how: "straight", q: "Say she’s not asking how you are",
          pass: [ "She says she isn’t asking how you are." ],
          answer: [ { slate: "I AM NOT TELLING HER.", act: "He sits up straighter." }, { slate: "TELL HER VERY WELL.", act: "He thinks. He breathes in, to look larger." } ] },
        { how: "kind", q: "Say she was asking after you",
          pass: [ "She was asking after you." ],
          answer: [ { slate: "WAS SHE.", act: "He reads it over. He does not rub it out." }, { slate: "DID SHE SAY IT NICELY?", act: "He sees your face. He is not fooled, and he is pleased." } ] },
        { how: "not", q: "Say nothing about it",
          pass: [ "Nice stool." ],
          answer: [ { slate: "THANK YOU.", act: "He waits for more. There isn’t any. He looks west anyway." } ] }
      ]
    },
    {
      id: "vest", from: "corwin", to: "hesper", when: "written in the yard, passed on after the rope chair",
      wrote: [ { slate: "IS SHE STILL IN THE VEST?", act: "He holds it up, then hides it, then holds it up." } ],
      choices: [
        { how: "straight", q: "Say he asked about the vest",
          pass: [ "He asked if you’re still in the vest." ],
          answer: [ "What’s it to him.", "He made me put it on. The week after. Left it on my step.", "Tell him no. I’m in it, but tell him no." ] },
        { how: "kind", q: "Say he worries about you near the water",
          pass: [ "He worries about you and the water." ],
          answer: [ "He never said that. He doesn’t say anything.", "Did he write it? Let me see your face.", "Hm. Well. I don’t go near it." ] },
        { how: "not", q: "Keep it to yourself",
          pass: [ "The stew was good." ],
          answer: [ "Stew. He made you stew.", "Did it have cream in? Don’t tell me. It did." ] }
      ]
    },
    {
      id: "wont", from: "corwin", to: "hesper", when: "at the end of story.tellHer, before story.chairBack",
      wrote: [ { slate: "SHE WON’T.", act: "He lays the chalk down, very neatly." } ],
      choices: [
        { how: "straight", q: "Say he wrote “She won’t”",
          pass: [ "He wrote “She won’t.”" ],
          answer: [ "Won’t I.", "Nine years he’s been deciding what I won’t.", "Move that sock." ] },
        { how: "kind", q: "Say he doesn’t like to ask",
          pass: [ "I don’t think he likes to ask." ],
          answer: [ "He asked for the salt once by looking at it for a whole dinner.", "What did he write, though. Exactly.", "Won’t I. Move that sock." ] },
        { how: "not", q: "Just ask for the lens",
          pass: [ "I’ve got the oil. I need the lens." ],
          answer: [ "You’ve got his oil. He gave it you. Did he say I wouldn’t?", "He did. It’s all over your face.", "Move that sock." ] }
      ]
    },
    {
      id: "heavy", from: "hesper", to: "corwin", when: "back with the lens",
      said: [ "Tell him nothing.", "Tell him it’s heavy." ],
      choices: [
        { how: "straight", q: "Say “She says it’s heavy”",
          pass: [ "She says it’s heavy." ],
          answer: [ { slate: "IT IS. SHE CARRIED IT DOWN ALONE.", act: "He looks at his arms for a long time." } ] },
        { how: "kind", q: "Say she could use a hand",
          pass: [ "I think she could’ve used a hand with it." ],
          answer: [ { slate: "THEN.", act: "He starts again." }, { slate: "THEN ALSO.", act: "He gives up and pulls on his big coat." } ] },
        { how: "not", q: "Say she told you to say nothing",
          pass: [ "She told me to tell you nothing." ],
          answer: [ { slate: "THAT IS LIKE HER.", act: "He nearly smiles." }, { slate: "WHAT IS THE NOTHING?", act: "He looks at the lens. He sees a sock stuck to it." } ] }
      ]
    }
  ],

  museum: [
    { name: "One oar", label: "Oar. Lonely. If you have the other, please do not row it here." },
    { name: "Peppermint tin", label: "Mints, dented. Some eaten by staff." },
    { name: "A cheese", label: "Cheese. Has been to sea. Came back stronger." },
    { name: "Glass float", label: "Somebody’s net is doing without this." },
    { name: "Top of a wedding cake", label: "Two little people on icing. Still standing. No cake." },
    { name: "Message in a bottle", label: "Says: “Hello?” I wrote back. I didn’t know where to send it." },
    { name: "Forty-one left gloves", label: "Left gloves. The one right glove is on loan to my right hand." },
    { name: "A doorknob", label: "From a door. Not the door I came on. I checked." },
    { name: "Birdcage", label: "Empty when found, door shut. I think about this." },
    { name: "A school report", label: "“Could try harder.” Whoever you are, you floated." },
    { name: "One roller skate", label: "Skate. Used on the Neck once. Do not use on the Neck." },
    { name: "Accordion", label: "Still has one note in it. Admission extra." },
    { name: "Jar of buttons", label: "Buttons. Somebody sorted these by colour and then lost the lot. Sorry." },
    { name: "Rocking horse head", label: "Horse. The rest of it is still out there, rocking." },
    { name: "A birthday card", label: "“Six today.” Never opened. I haven’t either. It’s not mine." },
    { name: "Turnip", label: "Turnip, nine years. Do not ask. Ask and I’ll tell you it’s a turnip." },
    { name: "Wooden spoon", label: "M.Q. Somebody’s good spoon." }
  ],

  ledger: [
    { name: "Flat 1, the Puffins Pring", rent: "One sand eel, Fridays", note: "Always bring twelve. Show-offs." },
    { name: "Flat 4, Mr. and Mrs. Burrow", rent: "Keeping the grass down", note: "Fighting again. Heard it through the floor." },
    { name: "Number 7, a shag", rent: "Manners", note: "None received." },
    { name: "Number 12, Cormorant, gentleman", rent: "One flatfish", note: "Listens. Does not care." },
    { name: "The North Stack, Gannets, all", rent: "Forty fish and an apology", note: "Smell." },
    { name: "Ledge 19, Kittiwakes", rent: "Quiet after nine", note: "Never once." },
    { name: "Ledge 20, Razorbill", rent: "One feather, black", note: "Paid. Suspicious." },
    { name: "Ground floor, Terns", rent: "Stop it", note: "Had my scarf. Had my spectacles. Had the other spectacles." },
    { name: "Back wall, Storm petrel", rent: "Nothing", note: "Very small. Let it off." },
    { name: "Flat 23, Oystercatcher", rent: "One shell, clean", note: "Shouts." },
    { name: "Flat 30, Fulmar", rent: "Not being sick on me", note: "Two years behind." },
    { name: "The roof, a Raven", rent: "Return of one spoon", note: "Says it hasn’t got it. Says it badly." },
    { name: "Seals, south rocks", rent: "No singing", note: "Not birds. Still noted." },
    { name: "Hares, field, all", rent: "Nine years owing", note: "Lent out the bow." },
    { name: "Flat 41, Puffin", rent: "One sand eel", note: "Not seen since October." },
    { name: "Flat 60, Dorothy, herring gull", rent: "One mussel shell, Mondays", note: "Nine years owing. Keep the ledge." },
    { name: "The goat", rent: "", note: "Page eaten." }
  ],

  slates: [
    "HESPER. I HAVE BEEN THINKING.",
    "HESPER. IT MAY HAVE BEEN PARTLY",
    "HESPER. FIRST, I HOPE YOU ARE KEEPING",
    "HESPER. ABOUT THE THING I SAID.",
    "HESPER. I DID NOT MEAN THE PART ABOUT YOUR",
    "HESPER. I DID MEAN SOME OF IT BUT",
    "DEAR HESPER.",
    "DEAREST IS TOO MUCH. HESPER.",
    "HESPER. THE WEATHER HAS BEEN",
    "HESPER. MY KNEE IS BAD. THIS IS NOT WHY I",
    "HESPER. YOU MAY KEEP THE LENS IF",
    "HESPER. KEEP THE LENS.",
    "HESPER. NOBODY NEEDS THAT MANY TURNIPS ANYWAY",
    "HESPER. I HAVE MADE TOO MUCH STEW AGAIN AND",
    "HESPER. YOUR BIRD IS HERE. SHE IS SAFE. SHE",
    "HESPER. I AM SORRY THAT YOU FEEL",
    "NOT THAT ONE.",
    "HESPER. I AM SORRY THAT I",
    "HESPER. IT IS YOUR BIRTHDAY AND",
    "HESPER. IT WAS YOUR BIRTHDAY AND",
    "HESPER. HAPPY NEW YEAR. ABOUT THE",
    "HESPER. I SAW YOU HANGING OUT WASHING. YOU LOOKED",
    "HESPER. IS THAT A COUGH?",
    "HESPER. TAKE SOMETHING FOR THAT COUGH.",
    "HESPER. MAM WOULD HAVE",
    "HESPER. DO NOT THINK I AM SAYING THIS BECAUSE OF MAM.",
    "HESPER. WE ARE NEITHER OF US",
    "HESPER. I AM OLD AND",
    "HESPER. YOU ARE OLDER AND",
    "BETTER NOT. HESPER.",
    "HESPER. IF I WERE TO COME ACROSS",
    "HESPER. IF YOU WERE TO COME ACROSS",
    "HESPER. THE TIDE IS OUT UNTIL FOUR.",
    "HESPER. THE TIDE IS OUT UNTIL FOUR, IN CASE.",
    "HESPER. I HAVE SWEPT.",
    "HESPER. WHOSE EVER FAULT",
    "HESPER. IT DOES NOT MATTER WHOSE",
    "HESPER. IT MATTERS A BIT.",
    "HESPER. I MISS THE NOISE.",
    "HESPER."
  ],

  watchbook: {
    night: {
      title: "Watch book. 12 October.",
      lines: [
        "Wind south-west, light. Lit at ten past six.",
        "My watch. H. Quill.",
        "My watch. C. Quill.",
        "10 o’clock. Flame low. He’ll see to it. H.",
        "10 o’clock. Flame low. She will have it in hand. C.",
        "11. Still low. I am not going up there to do it for him. H.",
        "11. Still low. I would not like to interfere. C.",
        "1. Very low. Surely. H.",
        "1. Surely. C."
      ]
    },
    pages: [
      { title: "Watch book. Inside the cover.", lines: [
        "THE TEETH, for whoever’s new. Step, Loaf, Sisters, Chimney, and two with no names.",
        "Light the rock before the boat gets there. Not the boat.",
        "The boat knows where it is. It’s the rock it doesn’t know about. Mam Quill." ] },
      { title: "Watch book. A June.", lines: [
        "Calm. Lit at ten. Hardly worth it.",
        "H. did the glass. C. did the wick. I did nothing at all and it was lovely.",
        "Three bowls on the stairs. Nobody owns up." ] },
      { title: "Watch book. A January.", lines: [
        "Gale. Boat went past the Turnip with a yard to spare.",
        "C. blew the horn till he fell over. H. shouted directions at them from indoors.",
        "All safe. Both children claim it. M.Q." ] },
      { title: "Watch book. Another hand.", lines: [
        "Mam’s chest is bad. We’re doing her watches. Half each.",
        "He takes the first half because I fall asleep. I don’t. H." ] },
      { title: "Watch book. The next page.", lines: [
        "Mam’s chair is by the lamp. Neither of us has moved it.",
        "Flame good. Pipe wants looking at in spring. C." ] },
      { title: "Watch book. 11 October.", lines: [
        "Fine evening. H. brought up toasted cheese. We stayed till it was cold.",
        "She told the one about the bishop’s goose. Wrong, again.",
        "Lit at quarter past six. Nothing to report." ] }
    ]
  },

  thoughts: {
    cove: [
      "Weed that pops. I pop one. It doesn’t help, but I pop another.",
      "If he’s here, he’s complaining. Listen for that.",
      "The tide line’s full of wood. Some of it I helped paint.",
      "Cheese rind. Chewed by a goat. Mina does it neater.",
      "Keep the arch at your back and the wind can’t find you."
    ],
    cliffs: [
      "A puffin is looking at me as if I owe it something. Here, I might.",
      "Gannets fold up and go in like dropped knives.",
      "White all down the stacks. That isn’t paint.",
      "Thrift. Pink, small, not bothered by any of this.",
      "Holes all over. Watch the ankles, people live there."
    ],
    west: [
      "Smoke, nettles, a line of socks. Somebody’s managing.",
      "Every post has a number painted on it. So does one rock.",
      "She’s still talking. I’m thirty steps away.",
      "A hare sits up, sees the bow, and leaves.",
      "Box bed. I shut the doors and it’s very dark and there’s no sea in it."
    ],
    neck: [
      "Round stones. Every one has a plan for my ankle.",
      "Sea on the left, sea on the right. They’re keen to meet.",
      "Weed’s lifting. That means now.",
      "Neither of them will walk this. It’s about five minutes.",
      "Crabs crossing too. Sideways. They’re not in a hurry and they should be."
    ],
    east: [
      "He stacks his wood by size. All of it.",
      "Chalk dust on the path, all the way to the edge that looks west.",
      "Somebody’s mended this wall with great care and one hand of thumbs.",
      "Ballast knows where his bread is.",
      "A bench facing her chimney. Worn in the middle."
    ],
    chair: [
      "Don’t look at the rope. Don’t look for a knot in the rope.",
      "A seal yawns at me.",
      "Corwin tied this. He takes care over things. Good.",
      "Halfway. Nothing on either side but air and opinions from gannets.",
      "My boots look very far from anything."
    ],
    cellar: [
      "Drips. One of them down my neck, every time.",
      "The sea comes in behind me and breathes. I’ve got a bit of time.",
      "Old lamp glasses in straw. Somebody packed them to last.",
      "Two mugs on a ledge. One each.",
      "Blue light off the water on the roof. I’d pay Pell to see that."
    ],
    head: [
      "A lot of weather between me and those mountains.",
      "Iron pegs, rusted. Trust the rock.",
      "He’d say I was doing it wrong. He couldn’t do it at all.",
      "A tern. Not now.",
      "Highest thing for miles, and it’s got a hat on."
    ],
    rain: [
      "Rain down the back of the collar. There it goes.",
      "Small rain. The kind that takes its time and gets everywhere.",
      "Hat’s soaked again. Smells of him when it’s wet.",
      "Water off my nose, one drop, then the next one gets ready."
    ],
    wind: [
      "The wind wants the hat. It can’t have the hat.",
      "Lean on it and it stops, and I look a fool.",
      "Gulls hanging still, going nowhere, very pleased.",
      "Can’t hear myself. No great loss."
    ],
    fog: [
      "The goat’s gone white. No, she’s gone. No, there.",
      "I can hear the sea on three sides. I’d like to know which three.",
      "Somewhere a bird is complaining about the fog as well.",
      "Stay on the grass. Grass is good. Grass isn’t air."
    ],
    night: [
      "Every star out. Now they turn up.",
      "Puffins muttering under the ground.",
      "Two lit windows, one each end, both awake.",
      "Mum’ll have our lamp lit. She’ll be saying we’re only late."
    ],
    dawn: [
      "The sea’s pink for about a minute. Then it remembers itself.",
      "Three of them again. Still three.",
      "Every bird on the island wakes up at once and starts on about something.",
      "Time to milk. Nothing here wants milking. The goat says don’t."
    ]
  },

  finds: [
    { name: "A cork float", line: "An A burnt into it. He burned one on everything, in case somebody else’s cork got ideas." },
    { name: "The knot", line: "A length of our rope, the knot still in it. Tied how he always." },
    { name: "A mitten", line: "Thumb on wrong. He wore it anyway and said it was the hand." },
    { name: "Six goats, sold", line: "The receipt, gone to pulp. He’d added it up twice and drawn a face." },
    { name: "A peppermint", line: "Just the one, in its paper. It had a whole pocket to be in." },
    { name: "A coat button", line: "The third one down. He did it up wrong every day, so it got the wear." },
    { name: "A blue plank", line: "He said green. We had a whole week about it." },
    { name: "A tin mug", line: "Dented where he banged it for emphasis." },
    { name: "A page of a song", line: "All the words are crossed out and worse ones put in." },
    { name: "The bailing tin", line: "Coffee tin with a hole in it. He said he’d mend it when we weren’t using it." },
    { name: "A small wooden mast", line: "Only the mast. It’s off something somebody small is owed." },
    { name: "A cheese cloth", line: "Tied at the corners, with a note: NOT FOR SALE, FOR BESS." }
  ],

  teach: {
    walk: { touch: "Drag on the left side to walk.", keys: "Walk with W A S D. Hold Shift to run.", pad: "Left stick to walk." },
    look: { touch: "Drag on the right side to look.", keys: "Drag the mouse to look around.", pad: "Right stick to look." },
    pickup: { touch: "Tap it to pick it up.", keys: "Press E to pick it up.", pad: "Press A to pick it up." },
    fire: { touch: "Press and hold to strike a light.", keys: "Hold E to strike a light.", pad: "Hold A to strike a light." },
    warmth: { touch: "The bar is how warm you are. Sit by the fire to fill it.", keys: "The bar is how warm you are. Sit by the fire to fill it.", pad: "The bar is how warm you are. Sit by the fire to fill it." },
    climbing: { touch: "Drag one hand to a hold and let go. Then the other.", keys: "W A S D moves the left hand, arrow keys the right. Let go to grab.", pad: "Left stick moves the left hand, right stick the right. Let go to grab." },
    tide: { touch: "Cross while the stones show. If the sea comes back, keep going.", keys: "Cross while the stones show. If the sea comes back, keep going.", pad: "Cross while the stones show. If the sea comes back, keep going." },
    blowhole: { touch: "Stand on the hole and wait for the sea.", keys: "Stand on the hole and wait for the sea.", pad: "Stand on the hole and wait for the sea." },
    ropechair: { touch: "Press and hold to pull yourself along.", keys: "Hold W to pull yourself along.", pad: "Push the left stick to pull yourself along." },
    swimming: { touch: "Push the stick to swim. Hold Dive to go under and Up to come back.", keys: "W A S D to swim. Look down to dive, up to surface.", pad: "Left stick to swim. Hold B to dive, hold A to come up." },
    bow: { touch: "Press and hold to draw. Let go to shoot.", keys: "Hold Space to draw, then let go to shoot.", pad: "Hold A to draw, then let go to shoot." },
    light: { touch: "Drag to turn the light. Get to the next rock before the boat does.", keys: "A and D turn the light. Get to the next rock before the boat does.", pad: "Stick turns the light. Get to the next rock before the boat does." }
  },

  after: {
    hesper: [
      "He comes across at low water. For the lamp. He stays for the soup. For the lamp.",
      "I tore that page out, next morning. Threw it off the gallery. Never asked where it went.",
      "Forty-seven puffins on the south bank. Count them again, he says I’m wrong.",
      "That tower wants mending. You’ve got hands. I’ve got a list.",
      "I took the vest off. Had a look at myself. Put it back.",
      "He made toasted cheese. Burnt it. I had two."
    ],
    corwin: [
      { slate: "SHE IS STILL TALKING.", act: "He looks happier than you’ve seen anyone look." },
      { slate: "THE FISH ARE OFF THE EAST ROCKS.", act: "He hands you a line." },
      { slate: "THE CHAIR IS OILED.", act: "He waves you towards it." },
      { slate: "I HAVE USED THE SLATES FOR THE ROOF.", act: "Not all of them. One is by the stove." },
      { slate: "I CAN TALK. I LIKE THE CHALK.", act: "He taps it. His voice was never much use for spelling." },
      { slate: "HER WATCH TONIGHT. I WILL GO AND CHECK.", act: "He takes two mugs." }
    ],
    pell: [
      "Light every night. Terrible for business. Nobody’s wrecking anything.",
      "He crosses at low water. She crosses at low water. Same low water. Funny, that.",
      "Race you over the Neck. I’ll start from the middle.",
      "If you climb the north stack, anything up there is mine. Not mine. You know."
    ],
    aren: [
      "Every night now. Round it goes.",
      "Somebody north of here might see that.",
      "The goat’s on the gallery. Of course she is."
    ]
  }
};
