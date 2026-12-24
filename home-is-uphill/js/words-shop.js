// Every word in the shop.
export default {
  title: 'Keep the Stove Lit',
  intro: 'The people who made this also like supper. If you want to help with that, here\u2019s how.',
  plain: 'This is real money, not wicks. You can walk the whole way home without it: new fires give you warm stones too, and waking at the last fire is always free.',
  test: 'Test shop. No money moves, and nobody is charged.',
  door: { closet: 'Three more outfits', camp: 'Keep the stove lit', campText: 'If you liked the walk and want to help us draw the next island.' },
  goods: {
    supporter: { name: 'Supporter pack', text: 'Three outfits: yellow oilskins, a market-day waistcoat, a jumper knitted wrong.' },
    isle: { name: 'The next island', text: 'Cinder Island. Apple orchards in autumn, black lava, steam, and northern lights at the top. Mum and Mina are on it somewhere.', soon: 'Being drawn. Not for sale until you can walk on it.' },
    stones: { name: 'Five warm stones', text: 'Fall or freeze, and one of them gets you up again right where you are. It keeps the worst of the cold off until the next fire.' },
    sack: { name: 'A sack of warm stones', text: 'Twenty of them. Your coat will hang a bit low.' },
    parcel: { name: 'A parcel from the harbour', text: 'Leather for a coat, three pieces of meat, ten cloudberries, ten arrows, six cartridges and firewood for two fires. It goes straight into your bag.' },
    tip: { name: 'Thank the makers', text: 'Buys us a pot of tea. You get nothing but our thanks, and we mean them.' } },
  tryOn: 'Tap one to try it on.', wear: 'Yours. Tap one to wear it.', owned: 'Yours. Thank you.',
  buy: p => 'Buy for ' + p, give: p => 'Give ' + p, see: 'See the price in the store', restore: 'Restore purchases', close: 'Close the shop',
  pay: {
    head: { stones: 'Buy five warm stones?', sack: 'Buy twenty warm stones?', parcel: 'Buy a parcel?', supporter: 'Buy the supporter pack?', tip: 'Buy us a pot of tea?' },
    text: { stones: 'Each one works once.', sack: 'Each one works once.', parcel: 'You get it once, for this journey.', supporter: 'Three outfits, paid for once and yours to keep.', tip: 'A thank-you, paid once. It unlocks nothing.' },
    price: p => p + ' in real money.', noPrice: 'The store shows you the price before you pay.',
    gate: 'A grown-up does this part.', ask: 'What is ', wrong: 'Not that. Here is another one.', shut: 'That\u2019s three tries. Fetch a grown-up and come back.',
    pay: p => p ? 'Pay ' + p : 'Go to the store',
    yes: { supporter: p => p ? 'Pay ' + p : 'Go to the store', tip: p => p ? 'Pay ' + p : 'Go to the store' }, no: 'Not now', rub: 'Rub out' },
  busy: 'Asking the store.', cancel: 'Nothing was bought.', fail: 'The store didn\u2019t answer. Nothing was bought.', away: 'The store has opened its own page. Come back when you\u2019re done.',
  wait: 'Waiting for somebody to say yes. The clothes turn up by themselves when they do.', waitUsed: 'Waiting for somebody to say yes. It turns up by itself when they do.', thanks: { stones: 'Five warm stones, in your pocket.', sack: 'Twenty warm stones, in your pocket.', parcel: 'It\u2019s in your bag.', supporter: 'Thank you. They\u2019re in your bag, under Clothes.', tip: 'Thank you. The kettle\u2019s on.' },
  back: n => n ? 'Found it. Your outfits are back in your bag.' : 'Nothing to bring back on this account.', noBack: 'The store didn\u2019t answer. Try again in a minute.' };
