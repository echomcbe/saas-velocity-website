// A PRETEND STORE, for making the game only. No money moves. ship/build.mjs leaves this file out of every copy that is sold,
// and js/shop.js only opens it on this computer with ?teststore in the address.
// ?teststore=cancel, =wait, =fail and =offline make every purchase end that way.
const KEY = 'homeisuphill.pretendstore', read = () => { try { return JSON.parse(localStorage.getItem(KEY)) || []; } catch (e) { return []; } }, soon = v => new Promise(ok => setTimeout(() => ok(v), 350));
export function open() {
  const mood = new URLSearchParams(location.search).get('teststore');
  return {
    test: true, log: [], available: () => mood !== 'offline',
    products: () => soon(mood === 'offline' ? [] : [{ id: 'supporter', price: '$3.99' }, { id: 'stones', price: '$0.99' }, { id: 'sack', price: '$2.99' }, { id: 'parcel', price: '$1.99' }, { id: 'tip', price: '$1.99' }]),
    async buy(id) { this.log.push(id); if (['cancel', 'wait', 'fail'].includes(mood)) return soon({ ok: false, why: mood }); if (id === 'supporter') localStorage.setItem(KEY, JSON.stringify([...new Set([...read(), id])])); return soon({ ok: true, tx: 'pretend-' + Date.now() }); },
    restore: () => soon(read()) };
}
