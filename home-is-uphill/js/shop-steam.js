// Steam. The supporter pack is a piece of downloadable content with its own page on Steam. Steam takes the money and shows the
// price; the game only opens that page and asks whether the pack is owned. window.desk.steam comes from ship/electron/preload.cjs
// and is only there when the Steam library is installed and the numbers in ship/electron/steam.json are filled in.
export function open(steam) {
  const owned = async () => (await steam.owns('supporter')) ? ['supporter'] : [];
  return {
    available: () => true, products: async () => [{ id: 'supporter', price: null }],
    async buy(k) { if ((await owned()).includes(k)) return { ok: true }; return { ok: false, why: await steam.page(k) ? 'away' : 'fail' }; },
    restore: owned, owned, changed(f) { addEventListener('focus', f); setInterval(f, 20000); } };
}
