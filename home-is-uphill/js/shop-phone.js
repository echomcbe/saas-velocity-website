// The App Store (StoreKit 2) and Google Play Billing, both through one Capacitor plugin, @capgo/native-purchases.
// The two products are made in App Store Connect and Play Console with these names. Until they exist there, the store sends
// back nothing, available() stays false and there is no shop.
export const SKU = { supporter: 'supporter_pack', tip: 'tip_tea' };
const id = sku => Object.keys(SKU).find(k => SKU[k] === sku), kept = l => [...new Set(l.filter(t => !t.revocationDate && (t.purchaseState === undefined || String(t.purchaseState) === '1' || /purchased/i.test(t.purchaseState))).map(t => id(t.productIdentifier)).filter(k => k === 'supporter'))];
export function open(cap) {
  const N = cap.registerPlugin ? cap.registerPlugin('NativePurchases') : cap.Plugins.NativePurchases, bought = async () => kept((await N.getPurchases({ productType: 'inapp', onlyCurrentEntitlements: true })).purchases || []); let up = false;
  return {
    available: () => up,
    async products() { up = false; const { isBillingSupported } = await N.isBillingSupported(); if (!isBillingSupported) return []; const { products } = await N.getProducts({ productIdentifiers: Object.values(SKU), productType: 'inapp' }), l = products.map(p => ({ id: id(p.identifier), price: p.priceString })).filter(p => p.id && p.price); up = l.length > 0; return l; },
    async buy(k) {
      try { const t = await N.purchaseProduct({ productIdentifier: SKU[k], productType: 'inapp', quantity: 1, isConsumable: k === 'tip' }); return t && t.verificationError ? { ok: false, why: 'fail' } : { ok: true }; }
      catch (e) { const c = String((e && e.code) || '') + ' ' + String((e && e.message) || ''); return { ok: false, why: /cancel/i.test(c) ? 'cancel' : /pending/i.test(c) ? 'wait' : 'fail' }; }
    },
    async restore() { await N.restorePurchases(); return bought(); }, owned: bought,
    changed(f) { N.addListener('transactionUpdated', f); } };
}
