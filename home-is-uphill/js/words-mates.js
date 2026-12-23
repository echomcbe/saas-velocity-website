// The three people who keep turning up at your fires. What they say depends on what you said the last time.
// near: what you think as you come closer. hail: what they call out when you sit down. say: what you can answer.
// d: how much more, or less, they like you. need: what it costs. give: what you get. f: something they remember.
// cool: the same evening with somebody who is cross with you.
export default {
  ivar: [
    { near: 'Somebody is playing to a fire. The fire seems to like it.', hail: 'Sit, sit. It pays badly, but it listens.',
      lines: ['I need a new song for the wedding. The old one has eleven verses, and all of them are about a cow.', 'You\u2019ve still got seaweed on you. That\u2019s a first verse, that is. Can I have it?'],
      say: [
        { t: 'Put me in it, then.', d: 1, a: ['Ha! What rhymes with barnacle?', 'No. Nothing does. I\u2019ll call you a cork.'] },
        { t: 'Only if I come out well.', d: 0, a: ['Songs aren\u2019t for coming out well. They\u2019re for coming out at all.', 'Go on, get warm. I\u2019ll be kind about the hat.'] },
        { t: 'Leave me out of it.', d: -1, a: ['Too late. It\u2019s in. I don\u2019t get a say either. That\u2019s how it works.'] }] },
    { near: 'I know that tune. It has got words now. Some of the words are me.', hail: 'There\u2019s my cork! Come and hear yourself.',
      lines: ['Second verse. Don\u2019t help.', '\u201cOh, the sea took one from the harbour town, and the sea it sent one back. It kept the boots and it kept the bread, and it put some weed in the pack.\u201d', 'Well?'],
      cool: { hail: 'Ah. My critic. Mind the fiddle.', lines: ['Second verse. You won\u2019t like it.', '\u201cOh, the sea took one from the harbour town, and the sea it sent one back. Too sour for the crabs, said the old grey sea, and too heavy for the sack.\u201d', 'Well?'] },
      say: [
        { t: 'Sing it again.', d: 1, a: ['Again! Nobody\u2019s ever asked for that. Not even my mother.'] },
        { t: 'It wasn\u2019t like that.', d: 0, a: ['If it was like that, it\u2019d be a letter.', 'What was it like, then? No. Keep that. Some of it\u2019s only yours.'] },
        { t: 'I\u2019ve heard goats do better.', d: -1, a: ['I\u2019ve played for goats. They stayed to the end.'] }] },
    { near: 'Bram is humming. Bram doesn\u2019t hum. Then I see who is sitting next to him.', hail: 'Sit down. I need you for something.',
      lines: ['They had it at the tea house before I got there. I never taught it to them. It walked over by itself.', 'It wants an ending, and I can\u2019t find one. You\u2019re the one who\u2019s going there. How does it end?'],
      cool: { hail: 'Oh, it\u2019s you. Good. I\u2019m stuck.', lines: ['They sing it the whole way up the valley now. The sour bit gets a laugh.', 'It wants an ending. I could make one up. You\u2019d like that less.'] },
      say: [
        { t: 'With a lamp in the window.', d: 1, e: 'lamp', a: ['A lamp.', 'Yes. That\u2019s it. Now I\u2019ve got something in my eye, and it\u2019s your fault.'] },
        { t: 'With a goat on the roof.', d: 1, e: 'goat', a: ['On the roof! Of course it\u2019s on the roof. Where else would it be?'] },
        { t: 'Don\u2019t end it yet.', d: 0, e: 'open', a: ['No. Quite right. Nobody should sing the last verse before it\u2019s been walked.'] },
        { t: 'I was rude to you. I\u2019m sorry.', d: 3, e: 'lamp', cool: 1, a: ['Well, now I have to change the second verse.', 'Never say sorry to a fiddler. It ruins a perfectly good rhyme.'] }] },
    { near: 'The whole song, from the start to the end, up here where only Lin and the wind can hear it.', hail: 'Last stop. Listen to this.',
      lines: ['I won\u2019t come further. Strings don\u2019t like the cold, and nor do I. But it\u2019s finished.', '$end', 'It helps to walk in time. Three steps and a breath. I\u2019ll show you.'],
      cool: { hail: 'I\u2019ve got something of yours.', lines: ['I sold it. Ten coins, to a man with a boat. It\u2019s about a grump who walks up a mountain.', 'They love it. They cry at the end, if you can believe that.', 'Half of it\u2019s yours. You\u2019re the grump in it.'] },
      say: [
        { t: 'Three steps and a breath.', d: 1, f: 'tune', warm: 1, a: ['That\u2019s it. You\u2019ll hear it when you need it.', 'It\u2019s very hard to get rid of.'] },
        { t: 'Come home with me. There\u2019s cheese.', d: 1, f: 'tune', warm: 1, a: ['I\u2019ve heard about the cheese. I\u2019ve heard it sung.', 'After the wedding, then. Keep me a chair by the wall. Now. Three steps and a breath.'] },
        { t: 'Keep it. Buy strings.', d: 3, f: 'tune', cool: 1, a: ['Strings.', 'Nobody buys a fiddler strings. Come here. Three steps and a breath. It makes a hill shorter.'] },
        { t: 'I\u2019ll take my half.', d: 0, give: { coin: 5 }, cool: 1, a: ['Fair\u2019s fair. Mind the wind. It can\u2019t hold a note.'] }] }
  ],
  // How the song ends. You chose it.
  end: {
    lamp: '\u201cSo up went the cork to the top of the world, with the wind in both its ears. And there was a lamp in the window still, and somebody on the stairs.\u201d',
    goat: '\u201cSo up went the cork to the top of the world, with the wind in both its ears. And there on the roof was a goat, and it said: And what are you doing here?\u201d',
    open: '\u201cSo up went the cork to the top of the world, with the wind in both its ears. And the last of the verse isn\u2019t mine to sing. It starts when you get near.\u201d' },
  gro: [
    { near: 'Somebody at that fire is cleaning a rifle and not looking at me, very loudly.', hail: 'Sit down before you frighten something else.',
      lines: ['I\u2019d followed one hare since breakfast. We were getting on. Then you came round the bend.'],
      say: [
        { t: 'Sorry. Show me how to walk.', d: 1, f: 'quiet', a: ['Heel last. Breathe out when you step. When the wind stops, you stop.', 'There. Now you\u2019re only a small cupboard.'] },
        { t: 'How did the hare take it?', d: 0, a: ['The hare\u2019s delighted. The hare\u2019s writing to its cousins about it.'] },
        { t: 'It\u2019s a big mountain. Hunt somewhere else.', d: -2, f: 'dare', a: ['I was somewhere else. Then you were there too.', 'All right. Let\u2019s see which of us is eating meat by the last hut.'] }] },
    { near: 'An empty pot, a small fire, and a hunter with a face to match the pot.', hail: 'I only heard you twice today. Don\u2019t let it go to your head.',
      lines: ['I\u2019m down to one cartridge, and there\u2019s a family below the tea house who\u2019ve had soup since Sunday.', 'It isn\u2019t even good soup.'],
      cool: { hail: 'Two hares and a grouse. And you?', lines: ['That\u2019s what I thought.', 'They\u2019re not for me, as it happens. There\u2019s a family below the tea house who\u2019ve had soup since Sunday. I\u2019m one short.'] },
      say: [
        { t: 'Take some of my cartridges.', d: 2, need: { shot: 2 }, a: ['I won\u2019t forget this. I\u2019ll be annoyed about it for a while, but I won\u2019t forget it.'] },
        { t: 'Take this meat to them.', d: 2, need: { meat: 1 }, a: ['You carried that a long way.', 'I\u2019ll tell them it fell out of a tree. They\u2019ve got their pride.'] },
        { t: 'I\u2019ve only got enough for me.', d: 0, a: ['That\u2019s honest. You can\u2019t put it in soup, but it\u2019s honest.'] },
        { t: 'You should have aimed better.', d: -1, a: ['Say that again when you\u2019ve got four faces looking at your pot.'] }] },
    { near: 'A kettle, a fire, and Gro, who has been listening to me for the last ten minutes.', hail: 'You breathe like a bellows. Sit.',
      shot: 'That was me on the ridge, with the wolves. Don\u2019t make a speech about it.',
      lines: ['Did you pass a stag on the way up? Big fellow. Notch in the left ear.'],
      cool: { hail: 'Oh, it\u2019s the thunder. Sit down, thunder.', lines: ['You\u2019ve been shooting. I heard. They heard in the harbour.', 'Tell me one thing. Have you seen a stag with a notch in his left ear?'] },
      say: [
        { t: 'I haven\u2019t seen anybody.', d: 1, a: ['Good. That\u2019s exactly who you haven\u2019t seen.'] },
        { t: 'I saw him. We nodded.', d: 1, a: ['Hm. He doesn\u2019t nod to everyone.', 'Nine years I\u2019ve waited for a nod. You got one on your way past.'] },
        { t: 'No. But he\u2019d feed me for a month.', d: -2, a: ['Then drink up, and find another fire tomorrow.', 'I mean that kindly. No, I don\u2019t.'] }] },
    { near: 'One set of boot prints goes into the hollow ahead of me. It goes to the best seat.', hail: 'This is as high as I go. There\u2019s nothing to hunt up here but weather.',
      lines: ['I\u2019ve put something by for you. It isn\u2019t a present. I just made one too many.'], gift: { hide: 2, shot: 4 },
      cool: { hail: 'I was going to sit here and not talk to you.', dare: 'I said we\u2019d see who was eating meat by the last hut.', lines: ['I\u2019ve had turnips for three days.'], gift: null },
      say: [
        { t: 'Thank you, Gro.', d: 1, warm: 1, a: ['Don\u2019t. You\u2019ll make it a present.', 'Heel last. Breathe out. And when somebody opens that door up there, don\u2019t stand about like a stag.'] },
        { t: 'What do I owe you?', d: 0, warm: 1, a: ['Come down again some day. Loudly, so I know it\u2019s you.'] },
        { t: 'Have some of mine.', d: 5, need: { meat: 1 }, give: { hide: 1 }, cool: 1, a: ['You\u2019re a terrible enemy. You\u2019ve no gift for it at all.', 'Here. A hide. It was going to be for somebody I liked.', 'It still is, then.'] },
        { t: 'So have I.', d: 4, cool: 1, a: ['Ha! Then nobody won.', 'I\u2019m told that\u2019s the best way for it to end.'] },
        { t: 'Then I win.', d: -1, cool: 1, a: ['You do. Enjoy it. It\u2019s very quiet up here, winning.'] }] }
  ],
  kaja: [
    { near: 'Somebody is waxing skis in a birch wood. There is no snow in the birch wood.', hail: 'Don\u2019t look at me like that. You have to be ready before you get there.',
      lines: ['You walk, I walk. It\u2019s a bit dull, isn\u2019t it?', 'Let\u2019s say whoever\u2019s first at the wind wall gets supper from the other one. It\u2019s past High Camp, up where the snow starts.', 'You can sleep one night on the way. I don\u2019t like beating people who are tired.'],
      say: [
        { t: 'You\u2019re on.', d: 1, f: 'bet', a: ['I knew it. You\u2019ve got the face of somebody who runs for doors.'] },
        { t: 'I\u2019ve got nothing to bet with.', d: 0, f: 'bet', a: ['You\u2019ve got berries in your pocket and pride up to your ears. Either will do.'] },
        { t: 'I\u2019m not racing anybody.', d: -1, a: ['Everybody\u2019s racing somebody. Some people do it slowly and call it a walk.'] }] },
    { near: 'Two skis, stuck upright in the snow like a pair of ears. Somebody is under them, laughing.', hail: 'There you are!',
      win: ['No. No! I came straight here! I only just sat down!', 'Fine. Supper\u2019s on me. Take it before I eat it.'], lose: ['I\u2019ve been here so long I\u2019ve given the stones names.', 'Supper, please. I\u2019ll have whatever smells best.'], none: 'Nothing? Not even a berry? Then you owe me one. I collect.',
      lines: ['I wasn\u2019t racing you. I just noticed that I won.'],
      say: [
        { t: 'Again. To the hut that blew away.', free: 'Then race me now. To the hut that blew away.', d: 1, f: 'bet2', a: ['The one past the last hut, with the door lying in the snow? You\u2019re on!', 'You can\u2019t miss it. The wind didn\u2019t.'] },
        { t: 'You cheated. You\u2019ve got skis.', d: 0, a: ['That isn\u2019t cheating. That\u2019s shopping.'] },
        { t: 'You\u2019re a show-off.', d: -2, a: ['Yes. It\u2019s the only thing I\u2019m modest about.'] }] },
    { near: 'A door lies flat in the snow. Somebody has knocked on it, and is waiting for an answer.', hail: 'I knocked. Nobody was in.',
      win: ['Your tracks were here before mine! I walked round them twice, to be sure.'], lose: ['I\u2019ve been here so long I\u2019ve knocked three times. You lose. I\u2019ll have supper when we\u2019re down.'],
      lines: ['I\u2019ve done this whole mountain against the clock. You\u2019re the first person I\u2019ve done it against.', 'Here. Gran\u2019s ski wax. Pine tar, beeswax, and something she wouldn\u2019t tell me. Put it on before you come down.'], give: 'wax',
      cool: { hail: 'Oh. It\u2019s the walker.', lines: ['I was going to say good luck. Then I remembered you don\u2019t race.', 'Lean forward, anyway. It works for most things.'], give: null },
      say: [
        { t: 'How did I do?', d: 1, warm: 1, a: ['My best is thirty-three seconds. Beat it, and I\u2019ll never speak to you again.', 'Do it. I mean it. Do it.'] },
        { t: 'I\u2019ll race you down.', d: 1, warm: 1, a: ['From the top? With the lamps lit?', 'Oh, you\u2019re on.'] },
        { t: 'Teach me, then.', d: 3, f: 'wax', cool: 1, a: ['Really?', 'Right! Stand there. Here\u2019s Gran\u2019s wax. Now fall over on purpose. That\u2019s lesson one.'] },
        { t: 'I\u2019ll walk.', d: 0, cool: 1, a: ['Of course you will.'] }] }
  ],
  // Other people have heard the song.
  hum: {
    ona: ['Somebody came through here singing about a cork. You\u2019ve the look of a cork about you.', 'You\u2019re the sour one from the song. Come in. I\u2019ve a cure for that. It\u2019s called cake.'],
    ilse: ['I\u2019ve had a song in my head since Tuesday. Something about boots and bread. Is it you?', 'Too sour for the crabs. That\u2019s you, isn\u2019t it? I thought you\u2019d be taller.'],
    bram: ['Hm. You\u2019re the one in the song. You\u2019re shorter.', 'So you\u2019re the grump. I\u2019d heard you were bigger.'],
    jonas: ['We sing now, up here. It\u2019s that fiddler\u2019s fault. And yours, I gather.', 'There\u2019s a song going about, and you\u2019re in it. I told them you\u2019re not like that. Don\u2019t make a liar of me.'],
    lin: ['Oskar hums it in his sleep. The bit with the seaweed. Every night.', 'Oskar laughs in his sleep now. It\u2019s the bit about the crabs.'] },
  // What it is worth to have them for you, or against you.
  wolves: 'One shot, high on the ridge. The wolves stop as if somebody had called them by name.',
  spite: ['A shot, far off. Everything with ears is gone. That will be Gro, saying good morning.', 'Somebody up the hill bangs two pans together. My hare looks at me, and leaves.'],
  lilt: 'Three steps and a breath. The hill gets shorter.',
  // The morning after a night at the same fire.
  gone: {
    ivar: ['Ivar has gone. The tune is still going round in my head, so I suppose he left me that.', 'Ivar has gone. He has left the fire tidy and one verse worse.'],
    gro: ['Gro has gone. There is a cup of something hot on the stone, and nobody to thank for it.', 'Gro has gone, without a sound. I think that was meant for me.'],
    kaja: ['Kaja has gone. There is a drawing in the ashes of me, asleep, with my mouth open.', 'Kaja has gone. It says FIRST in the ashes, with an arrow.'] },
  now: { friend: 'is a friend now.', rival: 'is against you now.', mended: 'has forgiven you.' },
  tag: { friend: 'A friend', rival: 'Against you', sore: 'A bit cross with you', known: 'Getting to know you' },
  things: { tune: 'Your legs rest faster while you walk', wax: 'Gran\u2019s wax: your skis run faster', quiet: 'You walk more quietly' }
};
