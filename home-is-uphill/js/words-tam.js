// What Tam says. He is a bandit. He would be the first to tell you he is not one of the good ones.
export default {
 rob: {
  name: 'Somebody in a scarf', job: 'says this is a robbery',
  hear: ['A bell clanks behind a tree. Then somebody says \u201cshh\u201d to it.'],
  open: ['Stop! This is a robbery.', 'Please.', 'Coins in the sack, thank you. Don\u2019t read what it says on the sack. It used to be for cheese.'],
  give: n => 'Give him ' + (n === 1 ? 'one coin' : n + ' coins'), boot: 'Say something about his boot', no: 'No', none: 'Turn out your pockets',
  gave: ['You\u2019re just giving it to me?', 'Nobody\u2019s ever got to this part. I don\u2019t know what comes next.', 'I think I run away now. Thank you. Sorry. Thank you!'],
  toe: ['My boot? What\u2019s wrong with my boot?', 'Oh. That\u2019s my toe. It likes to see where we\u2019re going.', 'You can\u2019t be nice about my boot in the middle of a robbery. It throws me off.'],
  mend: 'Mend it for him, 1 leather',
  mended: ['You\u2019re mending it. While I\u2019m robbing you.', 'That\u2019s very good stitching.', 'Well, I can\u2019t rob you NOW, can I? Look at it. It\u2019s better than the other one.', 'Go on. Go away. Before I cry in the scarf.'],
  empty: ['Nothing? Not one?', 'Not even a button?', 'Here. Have one of mine. You can\u2019t walk about like that, somebody might rob you.'],
  not: ['No?', 'You can\u2019t say no. Can you say no?', 'Nobody told me people could say no.', 'Right. Then I\u2019m very sorry about this.'],
  snatch: n => 'He has your purse, with ' + (n === 1 ? 'one coin' : n + ' coins') + ' in it! Run after him!',
  trail: ['He is dropping coins as he goes.', 'His boot flaps when he runs. He can\u2019t keep that up.'],
  away: ['Gone, between the trees. I can still hear the bell.', 'Gone. For somebody with half a boot, that was quick.'],
  // a morning later, when you gave it freely
  sock: n => 'There is a sock beside the fire with ' + (n === 1 ? 'a coin' : n + ' coins') + ' in it, and a note: \u201cI counted it. It was too much. Sorry about the sock.\u201d'
 },
 caught: {
  job: 'was a bandit until just now', open: ['All right! All right. You\u2019re very fast for somebody who looks like that.', 'Here. It\u2019s all there. I never even got to count it.'],
  take: 'Take it back', feed: q => 'Take it back, and give him ' + q,
  took: ['That\u2019s fair.', 'I\u2019m going to kneel here until I can breathe. You go on.'], fed: ['Is that for me?', 'You\u2019re a terrible person to rob. I mean that kindly.', 'I\u2019m going to kneel here and eat this. You go on.']
 },
 cold: {
  job: 'bandit, still learning', near: ['Somebody sneezes, off to the left. A small bell sneezes with them.', 'Somebody is out there in the cold, telling a fire to be brave.'],
  open: {
   gave: ['Oh! It\u2019s you. Did you get the sock?'], mended: ['Oh, it\u2019s you! Look. Look at the boot. It\u2019s still holding!'], away: ['Oh no.', 'I\u2019ve still got it. I couldn\u2019t spend it. Every time I took it out, it looked at me.'],
   caught: ['Don\u2019t run. Please don\u2019t run. My legs haven\u2019t forgiven you.'], empty: ['Oh, it\u2019s you! Did somebody rob you after all?'], '': ['We haven\u2019t met. I was going to rob you lower down, but you had a bear on.']
  },
  tam: ['I\u2019m Tam. I\u2019m a bandit. You may have noticed I\u2019m not one of the good ones.'], dark: 'This is a fire. It isn\u2019t on. I went to steal some wood for it, and then I felt bad.', lit: 'Is it your fire? It\u2019s a very good fire. I was only looking at it.',
  light: 'Light the fire for him, 2 firewood', warm: ['You just carry it about with you? Fire?', 'I can feel my ears. I\u2019d forgotten I had two.'],
  why: 'Ask how he became a bandit',
  story: ['Mum sent me to market with the cow. Blossom. I was to sell her and bring home the winter money.', 'I sold her. I cried, but I sold her. And on the road back I was robbed, by somebody really good at it.', 'I couldn\u2019t go in and say that. So I thought I\u2019d rob it back. A little from everybody. Nobody would miss it.', 'That was last autumn. So far I\u2019ve made four coins. Two of those were from people who felt sorry for me.', 'I kept her bell. I put a sock in it when I\u2019m working.'],
  say: ['Go home. They want you, not the cow', 'Write to her first'],
  then: [['You don\u2019t know my mother.', '\u2026You keep looking up there. You\u2019ve got somebody with a lamp on, haven\u2019t you?', 'All right. When the mail boat comes. I\u2019ll need a speech.'], ['I can write. I can write \u201csorry\u201d, anyway. I\u2019ve had the practice.', 'Runa takes letters. I never robbed Runa. Runa\u2019s quicker than me.']],
  back: n => 'And this is yours. I\u2019ve put two on top. That\u2019s called interest. I looked it up. Here, ' + n + '.',
  scarf: ['Have the scarf. I don\u2019t need to hide behind it now, and it\u2019s the warmest thing I\u2019ve got.'], gift: 'Mum made it. It\u2019s got Blossom on it. All the way round.'
 },
 // once he has stopped
 tam: {
  name: 'Tam', job: 'bandit, retired',
  first: ['I\u2019m Tam. I used to be a bandit. You\u2019d have hated it.'],
  again: ['I knocked on a door yesterday. From the outside. They just open it!', 'I don\u2019t jump out at people any more. I cough first.', 'Hold still. No, it\u2019s nothing. You\u2019ve got a leaf. I\u2019m not after your purse, it\u2019s a leaf.', 'Did you know you can ASK for soup?'],
  ask: 'Ask how he became a bandit',
  story: ['Mum sent me to market with the cow. Blossom. I sold her, and on the road back somebody robbed me. Somebody really good at it.', 'I couldn\u2019t go in and say that. So I thought I\u2019d rob it back, a little from everybody.', 'In a whole winter I made four coins. Two of those were from people who felt sorry for me.'],
  after: 'I kept her bell. I\u2019ve taken the sock out of it now.',
  done: ['I heard the whole harbour shouting. I rang the bell! I took the sock out and everything.']
 },
 far: ['It\u2019s only me! I\u2019m not robbing anybody!', 'Good morning! Keep your money!', 'Mind the axe! I\u2019ve got the hang of it now!'],
 life: {
  ask: 'Ask about going home', aim: 'Lost the cow money and does not dare to go home.',
  now: ['I don\u2019t dare go home without the cow money.'], say: ['Go home. They want you, not the cow', 'Write to her first'],
  then: [['I\u2019m working on the speech. So far it goes, \u201cMum.\u201d'], ['The letter\u2019s gone. I ran after Runa to get it back, and she waved.']],
  next: [['I chop for Gro in the mornings and for the hut after that. People GIVE me money for it. You just ask!', 'I\u2019ve nearly got the price of half a cow. The front half.'], ['Mum wrote back. One line. \u201cCome home, you great turnip. The cow did.\u201d', 'Blossom! She didn\u2019t care for the man who bought her, so she walked home. She\u2019s been there since the autumn!']],
  end: [['I went home. I had the whole speech ready, and I got as far as \u201cMum\u201d, and then something breathed on my neck.', 'It was BLOSSOM. She\u2019d walked home by herself. I was a bandit all winter for a cow who was in the barn.', 'I only came back to pay Gro for the blankets.'], ['I\u2019ve been home. There were two dinners on the table. Mum\u2019s been putting mine out since the autumn.', 'I told her I\u2019d been a bandit. She laughed so much she had to hold on to the cow.', 'I only came back to pay Gro for the blankets.']],
  did: ['You told Tam to go home, cow or no cow.', 'You told Tam to write to his mother.'], over: 'Tam went home. The cow had got there first.',
  tale: { ask: 'Ask about his first robbery', lines: ['It was Odd. I jumped out and said, \u201cYour money or your life!\u201d', 'And Odd said the life was second-hand, but the money was nearly new, and had I ever thought about a hat?', 'I came away with this hat. I still owe Odd two coins.'] },
  hill: { ask: 'Ask about sleeping in the woods', lines: ['I slept against a hill once, in the low woods. Mossy. Warm. Best night I had as a bandit.', 'In the morning I was somewhere else.', 'Same hill. Different place. I said thank you, just in case.'] }
 }
};
