// Drawing in the style of safety signs: flat shapes, thick round lines, little pictogram people.
(function (root) {
  'use strict';
  const C = { k: '#14130f', w: '#ffffff', y: '#ffc60a', r: '#d5202c', b: '#0a55b5', g: '#00804a', o: '#f07818', s: '#cfd3d6' };
  // Each sign colour has a drawing colour and a contrast colour.
  const SIGN = { y: { bg: C.y, ink: C.k, pap: C.w }, b: { bg: C.b, ink: C.w, pap: C.b }, g: { bg: C.g, ink: C.w, pap: C.g }, w: { bg: C.w, ink: C.k, pap: C.w }, r: { bg: C.r, ink: C.w, pap: C.r } };
  const TAU = Math.PI * 2;

  class Pen {
    constructor(ctx) { this.c = ctx; }
    use(sign) { Object.assign(this, SIGN[sign]); return this; }
    fill(f) { if (f) { this.c.fillStyle = f; this.c.fill(); } return this; }
    stroke(s, w) { if (s) { this.c.strokeStyle = s; this.c.lineWidth = w || 6; this.c.lineJoin = this.c.lineCap = 'round'; this.c.stroke(); } return this; }
    circle(x, y, r, f, s, w) { this.c.beginPath(); this.c.arc(x, y, Math.max(0, r), 0, TAU); return this.fill(f).stroke(s, w); }
    oval(x, y, a, b, rot, f, s, w) { this.c.beginPath(); this.c.ellipse(x, y, Math.max(0, a), Math.max(0, b), rot || 0, 0, TAU); return this.fill(f).stroke(s, w); }
    box(x, y, w, h, r, f, s, lw) { this.c.beginPath(); this.c.roundRect(x, y, Math.max(0, w), Math.max(0, h), r); return this.fill(f).stroke(s, lw); }
    path(p, f, s, w, close) { const c = this.c; c.beginPath(); p.forEach((q, i) => (q.length === 6 ? c.bezierCurveTo(...q) : q.length === 4 ? c.quadraticCurveTo(...q) : i ? c.lineTo(q[0], q[1]) : c.moveTo(q[0], q[1]))); if (close || f) c.closePath(); return this.fill(f).stroke(s, w); }
    line(p, s, w) { return this.path(p, null, s || this.ink, w || 8); }
    text(t, x, y, size, f, o = {}) {
      const c = this.c; c.font = `${o.w || 900} ${size}px Overpass, "Arial Black", sans-serif`; c.textAlign = o.a || 'center'; c.textBaseline = 'middle';
      if (o.max) { let z = size; while (c.measureText(t).width > o.max && z > 9) c.font = `${o.w || 900} ${--z}px Overpass, "Arial Black", sans-serif`; }
      if (o.s) { c.strokeStyle = o.s; c.lineWidth = o.lw || size * 0.25; c.lineJoin = 'round'; c.strokeText(t, x, y + size * 0.11); }
      c.fillStyle = f || this.ink; c.fillText(t, x, y + size * 0.11); return this;
    }
    at(x, y, rot, sc, fn) { const c = this.c; c.save(); c.translate(x, y); if (rot) c.rotate(rot); if (sc !== 1 && sc !== undefined) c.scale(sc, Array.isArray(sc) ? 1 : sc); fn(); c.restore(); return this; }
    // Head and body. hands and feet are [x, y] in the person's own units; y grows downward, head at the top.
    person(x, y, s, o = {}) {
      return this.at(x, y, o.rot || 0, s, () => {
        const k = o.ink || this.ink, L = o.lw || 15;
        const feet = o.feet || [[-14, 100], [14, 100]], hands = o.hands || [[-26, 40], [26, 40]];
        this.line([[0, 52], feet[0]], k, L); this.line([[0, 52], feet[1]], k, L);
        this.box(-17, 2, 34, 58, 15, k);
        const sh = [[-14, 12], [14, 12]]; hands.forEach((h, i) => { const m = o.elbow ? o.elbow[i] : null; this.line(m ? [sh[i], m, h] : [sh[i], h], k, L * 0.82); });
        this.circle(0, -19, 16, k);
        if (o.look !== undefined) for (const e of [-6, 6]) this.circle(e + o.look * 3, -21, 3.4, o.eye || this.bg);
        if (o.mouth) this.c.beginPath(), this.c.arc(o.look * 2 || 0, -15, 5, o.mouth > 0 ? 0.2 : 3.4, o.mouth > 0 ? 2.9 : 6.0), this.stroke(o.eye || this.bg, 2.6);
      });
    }
    // An open hand, fingers up
    hand(x, y, s, rot, f, o) { return this.at(x, y, rot || 0, s, () => { for (let i = 0; i < 4; i++) this.line([[-15 + i * 10, 0], [-19 + i * 12.6, -30 - (i === 1 || i === 2 ? 9 : 0)]], o, 14); this.line([[14, 14], [34, -4]], o, 14); this.box(-21, -12, 42, 44, 14, o); for (let i = 0; i < 4; i++) this.line([[-15 + i * 10, 0], [-19 + i * 12.6, -30 - (i === 1 || i === 2 ? 9 : 0)]], f, 9); this.line([[14, 14], [34, -4]], f, 9); this.box(-18.5, -9.5, 37, 39, 12, f); }); }
    zed(x, y, s, a) { this.c.save(); this.c.globalAlpha = Math.max(0, a); this.text('z', x, y, s); this.c.restore(); }
  }
  root.OneDraw = { Pen, C, SIGN };
})(window);
