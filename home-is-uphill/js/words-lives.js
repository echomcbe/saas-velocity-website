// What everybody on the mountain is trying to get done, what you tell them to do, and how that turns out.
// ask: the button. now: what they want. say: your two answers. then: what they say to each of them.
// next: a day or a stretch of trail later, for each answer. end: after you have been to the top, for each answer.
// aim, did, over: the short lines in the People page of the bag. tale: one more story. hill: what they know about the hill that walks.
import TAM from './words-tam.js';
export default {
  tam: TAM.life,
  marta: {
    ask: 'Ask about the boat in the shed', aim: 'Has a finished boat that never leaves the shed.',
    now: ['She\u2019s been finished four years. I tell people it\u2019s the varnish.', 'One coat every spring. There\u2019s more varnish than boat by now.', 'She\u2019s meant for going out past the point. That\u2019s where he went. So I paint.'],
    say: ['Put her in the water', 'One more coat can\u2019t hurt'],
    then: [['You\u2019ve a nerve, for something I found on a hatch.', 'I\u2019ll look at the tides. Only look.'], ['That\u2019s what I always say. It\u2019s nice to hear somebody else be wrong too.']],
    next: [['I put her in at first light. Only alongside the jetty. She floated, and I swore.', 'Nobody saw. Pip saw.'], ['I did the coat. Then I sat down next to her with the brush, and it got dark.', 'She\u2019s too good for a shed. I\u2019d never looked at her from sitting down.']],
    end: [['I took her past the point. It\u2019s water. I\u2019d made it into something else.', 'She pulls a bit to the left, like you. She\u2019ll do for going north.'], ['I ran out of varnish. So there was nothing for it. In she went.', 'Past the point, and home in time for the potatoes. She\u2019ll do for going north.']],
    did: ['You told Marta to launch it.', 'You told Marta to give it one more coat.'], over: 'She took it past the point.',
    tale: { ask: 'Ask about the worst boat she built', lines: ['That\u2019d be my first. I was fourteen. I built it in the kitchen.', 'It was a good boat. It was also wider than the door.', 'My father looked at the boat, and he looked at the door, and he went and got the saw.', 'I thought he was going to cut up the boat. He cut the door. We had a very wide door for years.'] }
  },
  pip: {
    ask: 'Ask about the secret bird', aim: 'Is building a bird that can be seen from the mail boat.',
    now: ['You can\u2019t tell ANYBODY. It\u2019s going on the big rock, so Mum sees it from the mail boat.', 'It\u2019s got two wings and a stick. It hasn\u2019t got a face yet. Faces are hard.', 'Should it be the biggest bird there is? Or should it flap?'],
    say: ['The biggest one there is', 'It should flap'],
    then: [['Yes. YES. So big she thinks it\u2019s weather.'], ['With string! I\u2019ll need so much string. Don\u2019t tell Eskil.']],
    next: [['It\u2019s bigger than the tent now. Dad fell in it.', 'He says it\u2019s very good, and could it please not be in the doorway.'], ['It flaps! One side does. So it goes round.', 'I\u2019ve decided it\u2019s looking for something.']],
    end: [['The mail boat hooted! It never hoots! It hooted at my BIRD!', 'Mum says she thought it was a cow with plans.'], ['Mum saw it going round and round. She says the captain took his hat off.', 'She\u2019s home this Friday AND the one after. I counted.']],
    did: ['You said it should be the biggest one there is.', 'You said it should flap.'], over: 'Mum saw it from the boat.',
    tale: { ask: 'Ask what else Pip has counted', lines: ['Two hundred and six steps to Marta\u2019s. Two hundred and nine if you\u2019re cross.', 'Dad snores eleven to the minute. Nineteen after soup.', 'I tried to count the sea once. I got to four, and then it did one that was two.', 'You\u2019ve said \u201cum\u201d three times. It\u2019s all right. I don\u2019t tell people their numbers. I just told you.'] }
  },
  ona: {
    ask: 'Ask when Ona last had a day off', aim: 'Has kept the door open for years, and never gone out of it.',
    now: ['A what?', 'I\u2019ve had that door open for twenty-six years. You know what I\u2019ve not done? Gone out of it.', 'I can hear the sea when the wind\u2019s north. I\u2019d like to go and have a word with it.', 'But if I go, who\u2019s here when somebody isn\u2019t?'],
    say: ['Leave a note on the door', 'Let Runa mind the kettle'],
    then: [['A note. \u201cTea\u2019s there. You\u2019ve got hands.\u201d', 'I could write that. I could write that quite quickly.'], ['Runa? She\u2019d sit down and never get up again.', '\u2026That might do both of us good.']],
    next: [['I wrote it. I got as far as the stream, and came back to put \u201cplease\u201d.'], ['Runa did a whole afternoon. Eleven cups out, ten back.', 'I got to the stream and remembered I\u2019d gone in my slippers.']],
    end: [['I went. I stood in the sea in my stockings and told it what I thought.', 'When I got back all the cups were washed, and somebody had mended the shelf. I still don\u2019t know who.'], ['I went! Runa ran the place with her foot up on a chair.', 'It\u2019s colder than it sounds, the sea. Nobody tells you. I\u2019m going again on Thursday.']],
    did: ['You told Ona to leave a note and go.', 'You told Ona to let Runa mind the kettle.'], over: 'She stood in the sea in her stockings.',
    tale: { ask: 'Ask about the oddest guest', lines: ['A man came in with a door on his back. Just a door. He sat down as if it was usual.', 'He\u2019d sold the house, he said, but his children were measured up the side of it, in pencil.', 'I gave him soup. He leaned it on the wall, and I could see them all, going up. Somebody called Bo stopped very low down.', 'I didn\u2019t ask. He said, \u201cBo got a better house.\u201d And he laughed, thank goodness. So did I. I\u2019d nearly gone.'] }
  },
  ilse: {
    ask: 'Ask what the last picture will be', aim: 'Is choosing what her last picture should be.',
    now: ['I\u2019ve eleven tubes left and one good brush. So I\u2019ve been thinking about what to finish on.', 'Not sadly. It\u2019s more like choosing a pudding.', 'A face, or the sea? Don\u2019t be polite.'],
    say: ['A face', 'The sea'],
    then: [['Then you\u2019ll have to help. You\u2019ve a good one under that hat, I\u2019m told.', 'Not today. Today I\u2019ve got a fern.'], ['All that moving about. Well. It never minded being looked at.']],
    next: [['I did Bram. He talked the whole time, so I painted him listening. It\u2019s mostly ear.', 'I had to hold his chin to find the edge of it. Neither of us has mentioned it since.'], ['I walked down to where you can hear it, and painted that. It\u2019s grey, with a lot of elbow in it.']],
    end: [['It wasn\u2019t the last one. I did Runa after that, and then Ona, shouting.', 'I still put the date on the back. I\u2019ve stopped reading them.'], ['It wasn\u2019t the last one. It came out so badly I had to do it again.', 'I think that\u2019s the trick. Always do one badly.']],
    did: ['You told Ilse to paint a face.', 'You told Ilse to paint the sea.'], over: 'It wasn\u2019t the last one after all.',
    tale: { ask: 'Ask about the smallest picture', lines: ['It\u2019s in my pocket. It\u2019s of a button.', 'It came off my mother\u2019s coat in a railway station. I was six. I hung on to the coat, and the button came off in my hand.', 'We found each other again by the clock. I didn\u2019t tell her about the button for thirty years.', 'She said, \u201cI know. I never sewed another one on. I liked the gap.\u201d'] },
    hill: { ask: 'Ask about the hill that left', lines: ['I was doing a hill, with three little birches on it. I looked down to mix a green.', 'I looked up, and I had a view. A very nice one. I hadn\u2019t had it before.', 'I finished it anyway. It\u2019s called \u201cHill, leaving\u201d. Nobody has bought it.'] }
  },
  bram: {
    ask: 'Ask if the map is finished', aim: 'Has one white corner left on his map of the island.',
    now: ['All but one corner. Twenty years, and one thumb\u2019s width of white paper.', 'There\u2019s a hill in the forest that I\u2019ve measured three times. It has been in three places. I don\u2019t care to discuss it.', 'I won\u2019t draw what I can\u2019t measure. But nobody wants a map with a hole in.'],
    say: ['Leave the white bit white', 'Put a question mark'],
    then: [['An honest gap. My teacher would have thrown a ruler at me.', 'I never liked him.'], ['A question mark. On a map. That\u2019s how it starts, and then people are drawing sea monsters.']],
    next: [['I\u2019ve put a very neat line round the nothing. It\u2019s the best measured nothing on the coast.', 'I keep looking at it. I think it might be my favourite part.'], ['I did the question mark. A small one. Then I gave it feet.', 'I was tired.']],
    end: [['It\u2019s up on the wall at the harbour. Everybody points at the white bit and says, \u201cWhat\u2019s in there?\u201d', 'Not one word about my contour lines. I\u2019ve never been so pleased.'], ['It\u2019s up on the wall at the harbour. Children stand in front of the question mark and do the noise they think it makes.', 'They\u2019re all wrong. I didn\u2019t say that.']],
    did: ['You told Bram to leave it white.', 'You told Bram to put a question mark.'], over: 'It hangs on the harbour wall.',
    tale: { ask: 'Ask about the worst map he has seen', lines: ['It was painted on a plate. A wedding present. The whole coast, with little boats.', 'Whoever painted it had run out of plate. So the last three islands went round the back.', 'There was a skipper who swore by it. Kept it on a string by the wheel. He used to turn it over at Gull Island.', 'He never hit a thing in forty years. I\u2019ve never got over it.'] }
  },
  jonas: {
    ask: 'Ask about the book by the stove', aim: 'Can\u2019t close the book on one climber who never came back down.',
    now: ['Name going up, name coming down. Two thousand and some have done both.', 'One only did the first half. Nine years ago. I lent that lad my good gloves.', 'I can\u2019t rule the line under him, and I can\u2019t leave it. It\u2019s one line. It\u2019s nine years.'],
    say: ['Rule the line', 'Leave his line open'],
    then: [['Hm. With a ruler, I suppose. He was a tidy lad.'], ['It costs nothing, an open line. I\u2019ll sharpen the pencil, then.']],
    next: [['I ruled it. In ink. Then I made soup for two without thinking.', 'A stranger came in and ate the other bowl. So that worked out.'], ['I\u2019ve left it. And I\u2019ve put the pencil where he\u2019d see it.', 'He was the sort who\u2019d need it pointed out.']],
    end: [['A letter came. From him. He went down the far side nine years ago, and never thought to say.', 'I\u2019ve had to scratch out a line I did in ink. It\u2019s made a terrible mess of the page. I look at it every day.'], ['A letter came. From him. He went down the far side nine years ago, the great lump, and never thought to say.', 'He\u2019s sent the gloves back. One of the gloves.']],
    did: ['You told Jonas to rule the line.', 'You told Jonas to leave it open.'], over: 'A letter came. The lad had gone down the other side.',
    tale: { ask: 'Ask about the longest night', lines: ['Five of us in here, and snow up to the chimney. We\u2019d one candle and one book.', 'The book was about bees. We read it aloud, turn and turn about. Three days.', 'On the last page, a big sailor who hadn\u2019t said a word all week put his hand up.', 'He said, \u201cCould we have the queen again?\u201d So we did. Then they dug us out, and I was almost sorry.'] }
  },
  eskil: {
    ask: 'Ask what is under the blanket', aim: 'Has carved a fishing rod and told nobody.',
    now: ['I\u2019ll tell you, if you keep your voice down. I\u2019ve carved a rod.', 'My brother goes out on Thursdays. He says, \u201cComing?\u201d Every Thursday, for thirty years. He doesn\u2019t even look round any more.', 'I\u2019ve got as far as holding it indoors.'],
    say: ['Practise in the dark', 'Say yes on Thursday'],
    then: [['Off the jetty, at night. With nobody there but the seal.', 'She\u2019s seen worse. She\u2019s seen my knots.'], ['Just \u201cyes\u201d? As if it was an ordinary word?', 'I may have to lie down first.']],
    next: [['I caught something last night. It was the jetty.', 'But I threw it myself, and nobody with a shawl on was hurt.'], ['I said yes. He walked into a post.']],
    end: [['I went out with him. I caught one, about so long. He told the whole harbour it was a big one.', 'It wasn\u2019t. It\u2019s the kindest lie he\u2019s ever told.'], ['We were out all day, the two of us, and caught nothing. He couldn\u2019t stop grinning.', 'I mended the net on the way home. I can\u2019t help it.']],
    did: ['You told Eskil to practise at night.', 'You told Eskil to say yes on Thursday.'], over: 'He went out with his brother.',
    tale: { ask: 'Ask about the seal', lines: ['She\u2019s got a nick in one flipper. I know, because I cut her out of a net when she was the size of a loaf.', 'She bit me. Here, look. I told her she was welcome.', 'Now she takes a piece out of every net I mend. Always the same corner. Always a neat square.', 'I\u2019ve started making that corner nicer.'] }
  },
  runa: {
    ask: 'Ask who gets the post after Runa', aim: 'Needs somebody to take over the post before her knee gives out.',
    now: ['There\u2019s the trouble. The knee\u2019s got two winters left in it, and the post has got forever.', 'I\u2019d like to hand the bag over before I drop it.', 'But nobody\u2019s daft enough. I\u2019ve looked.'],
    say: ['What about Frida and the goat?', 'Let people come and fetch it'],
    then: [['That goat eats paper.', '\u2026Mind you, so did the man before me.'], ['Make them walk? For their own letters? They\u2019d hang me.', 'I like it.']],
    next: [['Frida did the bend by the stream all on her own. The goat ate a bill.', 'Nobody has complained.'], ['I\u2019ve put a box at the bend. They come down for their letters, and then they stand about and talk to each other.', 'It\u2019s dreadful. Somebody brought a cake.']],
    end: [['Frida\u2019s got the left bag now. I\u2019ve kept the sandwiches.', 'I walked behind her the whole way, to see if she\u2019d drop anything. The knee never said a word.'], ['The box was full this morning. I thought, well, that\u2019s my day gone.', 'They were all to me. Eleven of them. I had to sit down, and for once it wasn\u2019t the knee.']],
    did: ['You told Runa to ask Frida.', 'You told Runa to let people fetch it.'], over: 'The post still comes.',
    tale: { ask: 'Ask about the oddest parcel', lines: ['It hummed. Square box, brown paper, for Ona. It hummed all the way up the hill.', 'I held it out in front of me for four kilometres. I sang to it, in case that helped.', 'Ona opened it on the step. It was a clock with a loose spring. From a man she\u2019d said no to.', 'He\u2019d written, \u201cTo hear what you\u2019re missing.\u201d She\u2019s got it in the pantry. It still hums. She says it\u2019s the pipes. There are no pipes.'] },
    hill: { ask: 'Ask about the hump by the path', lines: ['There\u2019s a green hump in the low forest, just right for putting a bag down on. Some mornings it\u2019s there. Some mornings it isn\u2019t.', 'I left a letter on it once by mistake.', 'Next day the letter was on the path in front of me. Dry, and with a stone on top so it wouldn\u2019t blow away.'] }
  },
  tobba: {
    ask: 'Ask how the young ewe is getting on', aim: 'Is trying to make a leader out of a very silly sheep.',
    now: ['I\u2019m making a leader out of a nitwit. She follows her own tail.', 'They\u2019ve got to be in the top field before the snow, and she\u2019s got to take them. I won\u2019t always be here to do it.', 'Do I go in front and show her? Or behind, and shout?'],
    say: ['In front', 'Behind, and don\u2019t shout'],
    then: [['Show her. My mother did that with me. I followed her into a bog.'], ['Not shout? That\u2019s the only part I enjoy.']],
    next: [['I went in front. She followed me beautifully. They all did.', 'So now I\u2019m the sheep.'], ['I went behind, and held my tongue. She got to the gate and looked round at me.', 'I looked at the sky. She thought about it. She went through.']],
    end: [['Half way up I sat down, on purpose. She stood there and stared at me.', 'Then she went round, and they all went after her. One of them trod on my hat.'], ['Top field, first snow, every one of them. She stopped at the top and looked back.', 'I waved. I don\u2019t wave at sheep.']],
    did: ['You told Tobba to go in front.', 'You told Tobba to go behind and not shout.'], over: 'The ewe took them up to the top field.',
    tale: { ask: 'Ask about Minister', lines: ['He got his name in a storm. We were all in the church, because it\u2019s the only roof that holds.', 'It was the minister\u2019s turn to say something. The poor man had lost his voice.', 'So he opened his mouth, and that ram, right at the back, said it for him. Long, and very serious.', 'We all said amen. It just came out.'] },
    hill: { ask: 'Ask about the rock', lines: ['It was in the field one morning. Moss on it, bit of fern. A good place to sit.', 'I had my lunch on it four days running. It was warm. I thought, well, it faces south.', 'On the fifth day it was at the other end of the field, and the grass was pressed flat all the way there.', 'I still count it. It seems polite.'] }
  },
  signe: {
    ask: 'Ask who the coat is for', aim: 'Is sewing a wedding coat for a girl she can\u2019t stand.',
    now: ['My son\u2019s getting married. To a girl who holds a needle like a fork.', 'She wants it plain, with red buttons. Red! On buckskin!', 'So do I make what she asked for, or what she ought to have?'],
    say: ['What she asked for', 'What she ought to have'],
    then: [['Red buttons. All right. But I\u2019ll be breathing through my nose the whole time.'], ['That\u2019s what I\u2019d do. That\u2019s what was done to me.', 'Hm.']],
    next: [['I\u2019ve put the red buttons on. They look cheerful.', 'I\u2019m furious.'], ['I\u2019d got as far as the sleeve when I heard somebody tutting. It was his grandmother\u2019s tut. It was coming out of me.', 'I\u2019ve put the red buttons on.']],
    end: [['She danced in it all night. Then she came and asked me how you do that stitch at the collar.', 'I\u2019ve given her the needle. THE needle. I don\u2019t know what came over me.'], ['She cried on it. It\u2019s ruined the front. She wants me to show her how to mend it.', 'I said bring your own needle. Then I gave her mine.']],
    did: ['You said to make what the girl asked for.', 'You said to make what the girl ought to have.'], over: 'It has red buttons. Signe gave her the needle.',
    tale: { ask: 'Ask about the red mushrooms', lines: ['My cousin ate one, for a bet. He was perfectly well.', 'He only thought he was a teapot. For two days. Very polite about it. He kept asking if we\u2019d all had enough.', 'What bothers me is this. My aunt said it was the nicest he\u2019d ever been.', 'So leave them. But I do think of him when I pour.'] }
  },
  halvard: {
    ask: 'Ask what the numbers say', aim: 'Thinks the deepest snow in years is on its way.',
    now: ['I\u2019ve been through all of my father\u2019s books, and I\u2019ve found something. Every ninth winter is a monster.', 'This is a ninth.', 'If I say so and it doesn\u2019t come, I\u2019m the man who shouted snow. If it comes and I haven\u2019t said so, I\u2019m worse.'],
    say: ['Tell everyone tonight', 'Check it once more first'],
    then: [['Tonight. Yes. Before I count anything else.', 'Should I take the pole? I\u2019ll take the pole.'], ['Yes. Good. Once more.', 'You\u2019ve no idea how nice it is to be told that.']],
    next: [['I told them. Jonas has got his wood in. Ona is baking as if it was a race.', 'Nobody laughed. I\u2019d got something ready in case they did. I\u2019ll have to save it.'], ['I\u2019d skipped a stripe in one of the early years. It isn\u2019t every ninth. It\u2019s every tenth.', 'I counted again. This is the tenth.']],
    end: [['It came. Four stripes in one night, and everybody indoors with bread.', 'In the morning somebody had walked THANK YOU in the snow outside my tent. Letters taller than me. I measured them.'], ['It came. Four stripes in one night. I got round everybody with an hour to spare.', 'Kaja says next time, start with the snow and leave the stripes till the end.']],
    did: ['You told Halvard to tell everyone.', 'You told Halvard to check once more.'], over: 'The snow came, and everybody was ready.',
    tale: { ask: 'Ask about the biscuits', lines: ['They\u2019re numbered. Not by me. By the baker. She puts a little number on the bottom.', 'I wrote to ask her what it was for. She wrote back, \u201cSo that somebody will ask.\u201d', 'That was in March. We\u2019ve got up to four pages.', 'I had a forty-four this morning. It\u2019s a very good number, forty-four. I may have told her so.'] },
    hill: { ask: 'Ask about the patch with no snow', lines: ['Four stripes of snow everywhere, and in the middle of it one big round patch with none. Moss. Bit of steam coming off.', 'I stood in it to do my sums. It was lovely and warm. And then the ground breathed out.', 'I wrote down \u201cgust\u201d.'] }
  },
  lin: {
    ask: 'Ask about the wall they came for', aim: 'Wants to climb the west side, but Oskar\u2019s knee won\u2019t.',
    now: ['The west side. Nobody\u2019s done it. We\u2019ve tried three autumns running, and it goes. I know it goes.', 'The weather\u2019s good until Sunday, and his knee isn\u2019t.', 'He says I should go. He\u2019s started saying it nicely, and that\u2019s worse.'],
    say: ['Go, and wave to him', 'Wait for the knee'],
    then: [['Wave. That\u2019s all he\u2019d want.', 'He\u2019d want to shout about my feet as well.'], ['I knew that. I only wanted to hear how it sounded.', 'It sounds terrible.']],
    next: [['I went. It goes! I stood one reach below the top, with my hand up.', 'Then I came down again. I\u2019ve left that one for two.'], ['He drew the whole wall in his porridge this morning. We argued about a ledge until it went cold.', 'It was the best morning all week.']],
    end: [['We did the last reach together. He touched it first. I let him.', 'He says he let me let him.'], ['Spring, then. He\u2019s already given it a name. He\u2019s calling it The Knee.', 'I\u2019ve never been so angry with a person I like.']],
    did: ['You told Lin to go up and wave.', 'You told Lin to wait for Oskar.'], over: 'It takes two to climb that one.',
    tale: { ask: 'Ask how Lin met Oskar', lines: ['He fell on me.', 'I was half way up a wall and he came past, going the other way. I grabbed what there was. It was a trouser leg.', 'We hung there about an hour. He told me the whole plot of a play.', 'When they got us down I found out he\u2019d made it up. All of it. I\u2019d been really worried about the duke.'] }
  },
  odd: {
    ask: 'Ask about the hat with the label on', aim: 'Is carrying a hat to the woman who paid for it nineteen years ago.',
    now: ['Not for sale, that one. It\u2019s paid for. A woman ordered it in the shop and never came to fetch it.', 'It\u2019s in the book, in my wife\u2019s writing. \u201cGrey felt, one, to be collected.\u201d Nineteen years ago.', 'I\u2019ve a lot of islands left, and it\u2019s gone out of fashion twice.'],
    say: ['Keep looking for her', 'Give it to somebody cold'],
    then: [['That\u2019s what the book says. I\u2019m only the legs.'], ['She\u2019d have said that too. And then she\u2019d have gone and checked the book.']],
    next: [['A woman by the stream looked at that hat for a long time. It wasn\u2019t hers.', 'But she knew the shop. She remembered the bell on the door. We had a nice sit down.'], ['I gave it to a lad with wet ears. He asked what he owed me. I said, \u201cIt\u2019s paid for.\u201d', 'He thought I was being kind. I was only being correct.']],
    end: [['Found her! Eighty-one years old. She\u2019d forgotten all about it.', 'She put it on, said, \u201cAbout time,\u201d and shut the door in my face. I laughed all the way down the hill.'], ['That lad\u2019s grandmother sent me a message. She used to have a hat just like that on order.', 'Nineteen years ago. I\u2019ve crossed it off in the book. I did it very slowly.']],
    did: ['You told Odd to keep looking for her.', 'You told Odd to give it to somebody cold.'], over: 'The hat got where it was going.',
    tale: { ask: 'Ask what never sells', lines: ['Left gloves. I bought a crate of gloves, very cheap. They were all left ones.', 'I\u2019ve sold six in ten years. Five to men who\u2019d lost the other one.', 'The sixth to a girl who bought it for a puppet. She came back a year later and put on a show, just for me. It was about a pedlar.', 'He was very well played. A bit thin in the thumb.'] }
  },
  ivar: {
    ask: 'Ask why the tune stops', aim: 'Is looking for the ending of the cheese seller\u2019s tune.',
    now: ['Because I haven\u2019t got the end of it. The cheese man had to run for his boat.', 'I\u2019ve made up nine. They all sound like somebody falling off a chair.', 'You\u2019ve gone quiet again. You know how it ends, don\u2019t you?'],
    say: ['Hum the ending', 'Say it\u2019s Dad\u2019s, and not yet'],
    then: [['Oh. It goes back to the beginning. Of course it does.', 'May I keep that? I\u2019ll play it right. I\u2019ll play it a little bit wrong.'], ['Then I won\u2019t ask. It\u2019ll keep.', 'Tunes are patient. It\u2019s fiddlers who aren\u2019t.']],
    next: [['I played it right through last night, and Runa put her sandwich down.', 'She\u2019d heard it before. Nine days back, down on the jetty. A little girl was humming it to a goat.'], ['I leave a gap at the end now. People lean into it. Last night Runa hummed it shut.', 'I asked her where she got it. A little girl on the jetty, nine days back. She was singing it to a goat.']],
    end: [['They had me play it three times at the wedding. I said it was by a man who sells cheese.', 'They said he must be very good. I said, no, he\u2019s terrible. That\u2019s what\u2019s good about it.'], ['If you ever want to tell me how it ends, I\u2019m on this road until I drop.', 'No hurry. Well. Some.']],
    did: ['You hummed Ivar the end of Dad\u2019s song.', 'You kept the end of Dad\u2019s song.'], over: 'He played it at the wedding.',
    tale: { ask: 'Ask about the worst wedding', lines: ['It rained in. The cake floated. The bride\u2019s father had a speech, and he\u2019d brought it on slates.', 'He got to the eleventh slate, and the floor went. Not far. About a foot. We were all just suddenly shorter.', 'Nobody said a word. Then the bride said, \u201cPlay something, for pity\u2019s sake.\u201d', 'I\u2019ve never played better. We danced in that hole until morning. They\u2019ve still got it. They put a table in it.'] }
  },
  frida: {
    ask: 'Ask what Turnip is practising', aim: 'Is getting Turnip ready for the spring fair.',
    now: ['There\u2019s a fair in spring. There\u2019s a prize for Best Behaved Goat.', 'Don\u2019t laugh. She\u2019s got a chance. If nobody stands near her.', 'Or I could put her in for Loudest. What do you think?'],
    say: ['Best Behaved', 'Loudest'],
    then: [['All right. Lesson one is Not Eating The Judge.'], ['She\u2019d win. She\u2019d win from HERE. TURNIP, SAY SOMETHING.', 'She\u2019s shy now.']],
    next: [['She sat still for a whole biscuit! Then she ate the paper it was in, and the string.', 'I think the string counts as tidying up.'], ['We practised at the gorge. She shouted, and it came back, and she thinks it\u2019s another goat.', 'She\u2019s been in love since Tuesday.']],
    end: [['They had a little fair early, because of your lanterns. She came third! There were three goats.', 'She let the judge keep his hat. He said it was the best moment of his career.'], ['First prize for Loudest! They gave her a ribbon.', 'You can\u2019t see it. She\u2019s eaten it. But you can hear that she\u2019s proud.']],
    did: ['You said Turnip should go in for Best Behaved.', 'You said Turnip should go in for Loudest.'], over: 'Turnip won a prize. More or less.',
    tale: { ask: 'Ask what Turnip has eaten', lines: ['One map. Two hats. The bottom of a curtain while somebody was behind it.', 'A love letter. It wasn\u2019t mine. Runa said the man would only have to write a better one.', 'He did! They\u2019re getting married! So really Turnip did that.', 'And a candle, but it came out again, and it still worked.'] },
    hill: { ask: 'Ask if anything scares Turnip', lines: ['Nothing! She head-butted a cart once, and the cart said sorry.', 'Well. One thing. We were in the low woods and it was all foggy, and there was a hill. And the hill had eyes.', 'Turnip didn\u2019t run. She SAT DOWN. She\u2019s never sat down for anybody.', 'It looked at us for ages. Then it went back to being a hill.'] }
  },
  gro: {
    ask: 'Ask what Gro is tracking', aim: 'Is after whoever has been in the store hut.',
    now: ['Somebody\u2019s been in my store hut. Dried meat, and two blankets. And they shut the door after them. Who shuts the door?', 'Light on their feet. Left boot\u2019s split at the toe.', 'I could sit up one night and wait. Or I could not.'],
    say: ['Sit up and wait', 'Leave a bowl out'],
    then: [['Lamp out, mouth shut. I\u2019m good at both.'], ['Feed a thief?', 'Well. I\u2019ve fed Bram.']],
    next: [['I sat up. In he came, all scarf and elbows. I said, \u201cBoo.\u201d', 'I think he\u2019s still running. He left me one boot.'], ['The bowl was empty this morning. And washed.', 'And somebody\u2019s sharpened my axe. I don\u2019t know what to do about that.']],
    end: [['I took the boot back to him. I\u2019d mended the toe. He looked at it as if it was a cake.', 'He chops my wood now. He talks to it.'], ['He knocks now. I liked it better when he didn\u2019t, he\u2019s got a story for every log.', 'But I\u2019ve stopped locking up, and I haven\u2019t lost so much as an onion.']],
    did: ['You told Gro to sit up and wait.', 'You told Gro to leave a bowl out.'], over: 'The thief chops Gro\u2019s wood now.',
    tale: { ask: 'Ask how to walk quietly', lines: ['My aunt taught me. She tied a bell to my ankle and sent me round the hens.', 'If it rang, no egg. I had no eggs for a year.', 'Then one morning I had nine, and I walked up behind my aunt and said, \u201cGood morning,\u201d and she went straight into the pond.', 'She came up laughing. She said, \u201cNow take the bell off. You\u2019re frightening.\u201d'] },
    hill: { ask: 'Ask what Gro won\u2019t hunt', lines: ['There\u2019s something in the low woods that walks like a house being moved. I\u2019ve seen where it drinks. It\u2019s a long way between the feet.', 'The birds sit on it. When it gets up, they stay on. So it\u2019s nobody\u2019s enemy.', 'If the mist is down and it\u2019s gone very quiet, look at the hills, and count them.', 'I took my hat off to it. I couldn\u2019t tell you why.'] }
  },
  kaja: {
    ask: 'Ask about Gran\u2019s time', aim: 'Is two seconds slower than her gran.',
    now: ['Thirty-one seconds, top of the lift to the lake. On wooden skis. With the post.', 'I\u2019m on thirty-three. I\u2019ve shaved off everything you can shave, and that includes the skis.', 'There\u2019s a line down the left that nobody\u2019s mad enough for. Or I could ski hers, properly.'],
    say: ['Take the left', 'Ski hers, properly'],
    then: [['See, that\u2019s why I like strangers. Nobody here will say it.'], ['She always braked before the last gate. Everybody says so.', 'I\u2019d like to know what for.']],
    next: [['I took the left. I was very fast, and then I was very upside down.', 'Thirty-one and a half. As far as the tree.'], ['I braked where she braked. You know what\u2019s there? It\u2019s the only place you can see the church clock.', 'She wasn\u2019t slowing down. She was looking at her time.']],
    end: [['Thirty! And there was nobody there to tell. So I told the lake.', 'Now somebody has to beat mine. That\u2019s how it works. Well?'], ['Thirty-one. Dead on. I could have gone faster.', 'I waved instead.']],
    did: ['You told Kaja to take the left.', 'You told Kaja to ski Gran\u2019s line.'], over: 'She got down in Gran\u2019s time.',
    tale: { ask: 'Ask about the dog who wouldn\u2019t', lines: ['Skipper. Big yellow thing. Gran bought him to pull the post sledge.', 'He sat down on it. He looked at her. She waited an hour, and then she pulled him to the next village.', 'Everybody came out to see the dog who had a servant. They bought twice as many stamps.', 'She pulled him about for eleven winters. She said he was the best worker she ever had.'] }
  }
};
