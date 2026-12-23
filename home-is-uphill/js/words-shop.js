// Every word in the shop.
export default {
  title: 'Keep the Stove Lit',
  intro: 'The people who made this also like supper. If you want to help with that, here\u2019s how.',
  plain: 'This is real money, not wicks. Nothing here makes a climb easier or a night warmer, and the whole story is there without it.',
  test: 'Test shop. No money moves, and nobody is charged.',
  door: { closet: 'Three more outfits', camp: 'Keep the stove lit', campText: 'If you liked the walk and want to help us draw the next island.' },
  goods: {
    supporter: { name: 'Supporter pack', text: 'Three outfits: yellow oilskins, a market-day waistcoat, a jumper knitted wrong.' },
    isle: { name: 'The next island', text: 'Hagg Island. Bog, fog, one black peak and a postmistress with no boat.', soon: 'Being drawn. Not for sale until you can walk on it.' },
    tip: { name: 'Thank the makers', text: 'Buys us a pot of tea. You get nothing but our thanks, and we mean them.' } },
  tryOn: 'Tap one to try it on.', wear: 'Yours. Tap one to wear it.', owned: 'Yours. Thank you.',
  buy: p => 'Buy for ' + p, give: p => 'Give ' + p, see: 'See the price in the store', restore: 'Restore purchases', close: 'Close the shop',
  pay: {
    head: { supporter: 'Buy the supporter pack?', tip: 'Buy us a pot of tea?' },
    text: { supporter: 'Three outfits, paid for once and yours to keep.', tip: 'A thank-you, paid once. It unlocks nothing.' },
    price: p => p + ' in real money.', noPrice: 'The store shows you the price before you pay.',
    gate: 'A grown-up does this part. What is', wrong: 'Not that. Here is another one.', shut: 'That\u2019s three tries. Fetch a grown-up and come back.',
    yes: { supporter: p => p ? 'Pay ' + p : 'Go to the store', tip: p => p ? 'Pay ' + p : 'Go to the store' }, no: 'Not now', rub: 'Rub out' },
  busy: 'Asking the store.', cancel: 'Nothing was bought.', fail: 'The store didn\u2019t answer. Nothing was bought.', away: 'The store has opened its own page. Come back when you\u2019re done.',
  wait: 'Waiting for somebody to say yes. The clothes turn up by themselves when they do.', thanks: { supporter: 'Thank you. They\u2019re in your bag, under Clothes.', tip: 'Thank you. The kettle\u2019s on.' },
  back: n => n ? 'Found it. Your outfits are back in your bag.' : 'Nothing to bring back on this account.', noBack: 'The store didn\u2019t answer. Try again in a minute.' };
