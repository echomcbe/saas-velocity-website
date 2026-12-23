"""DARK 4. MEMENTOTH, the Keeper of the Faded Portrait.
Power: the painted owl, in whose pupils a small moon opens and closes like an eye; at the hem its brush strokes turn into living shadow and stream off as night, Owl in the Curtain and Dust of Night.
One idea: the four wings are one old painting. It shows a calm owl. Damp has washed its colours to violet and loosened the strokes at the hem, and the shy moth in the middle is only the owl's beak. One small picture on the moth's back has stayed bright: the same owl when it was small, asleep on a branch in front of the full moon.
What cannot be: from the small moon warm colour spreads over the painting in a ring, and inside the ring everything has its colours again. At the hem the brush strokes have come off the canvas and hang in the air.
Impossible body: canvas, paint and brush. The wings are oil on canvas, the fur is laid in strokes, the tail is a round brush that is still wet.
The world answers: the shadow under the hovering moth is not a moth but the great owl itself, wings spread, and it looks up with two half-open moons.
Ring: two crescent moons, one of bone and one of umber, close into the circle in which the colour returns.
Habitat: a death's-head hawkmoth flies at night, hovers like a hummingbird, steals honey, and carries a face on its back. The owl eyes are borrowed from the owl butterflies.
Colour: umber rose and parchment inside the ring, dusk violet and washed lavender outside, moon ivory in the eyes and moon blue on the back.
Pose: hovering upright, front legs hanging loose round one small stroke of light, the painting thrown open."""
import sys, os, re; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
import kit, struct, json
GLOW = '#e08a6a'
X = hexc; PATCH = []
def clean_unwrap(v, f, n, size, _lib=kit.unwrap):
    """The library atlas with three times the texels for the portrait, plus an honest overlap check by position: a triangle whose own middle texel was painted from more than 2 cm away gets its own clean spot."""
    if PATCH: d = cKDTree(np.vstack(PATCH)).query(v)[0] < 1e-5; v = v.copy(); c = v[d].mean(0); v[d] = c + V(0, 1.2, 0) + (v[d] - c) * 2.6
    m, i, uv = _lib(v, f, n, size)
    if os.environ.get('DRAFT'): return m, i, uv
    P = v[m]; O, _ = kit.raster(uv[i].reshape(-1, 2), np.arange(len(i) * 3).reshape(-1, 3), P[i].reshape(-1, 3).astype(np.float32), size)
    c = np.clip((uv[i].mean(1) * size).astype(int), 0, size - 1); far = np.linalg.norm(O[c[:, 1], c[:, 0]] - P[i].mean(1), axis=1); ar = np.linalg.norm(np.cross(P[i[:, 1]] - P[i[:, 0]], P[i[:, 2]] - P[i[:, 0]]), axis=1) / 2; bad = (far > .02) & (ar > 1e-7)
    k = int(bad.sum()); print('overlap', k, 'tris', round(ar[bad].sum() / ar.sum() * 100, 4), '%, moved to clean texels'); CE, ST = 11, 77
    if not k or k > (ST // CE) * (size // CE): return m, i, uv
    uv = uv * (1 - ST / size); T = P[i[bad]]; X_ = unit3(T[:, 1] - T[:, 0]); Y = unit3(np.cross(np.cross(X_, T[:, 2] - T[:, 0]), X_)); q = np.stack([np.stack([((T[:, j] - T[:, 0]) * A).sum(1) for A in (X_, Y)], 1) for j in range(3)], 1)
    q -= q.min(1, keepdims=True); e1, e2 = uv[i[:, 1]] - uv[i[:, 0]], uv[i[:, 2]] - uv[i[:, 0]]; den = np.sqrt((np.abs(e1[:, 0] * e2[:, 1] - e2[:, 0] * e1[:, 1]).sum() / 2) / ar.sum()) * size; q *= np.minimum(den, (CE - 5) / np.maximum(q.max((1, 2)), 1e-9))[:, None, None]
    o = np.stack([np.arange(k) % (size // CE) * CE + 2.5, size - ST + np.arange(k) // (size // CE) * CE + 2.5], 1); nu = ((q + o[:, None]) / size).reshape(-1, 2).astype(uv.dtype)
    i = i.copy(); mb = m[i[bad]].reshape(-1); i[bad] = (len(m) + np.arange(k * 3)).reshape(-1, 3).astype(i.dtype); return np.r_[m, mb], i, np.r_[uv, nu]
kit.unwrap = clean_unwrap
# ============================================================ wings: a smooth two-faced sheet with veins, camber and a scalloped, dusty hem. Painted in the common plane x (outwards) and z (towards the head), so the owl's face runs on from one wing to the next
class Moth(Beast):
    def _eyes(s, *a, **k): e = super()._eyes(*a, **k); e['rough'] = .8; return e  # the highlight is painted; a glossy shell would lay a grey patch over the dark part of the eye
    wings = []
    def wing(s, hinge, outline, bones, y0, camber, veins, cols=76, rows=17, th=.0046, seed=1, scal=.022):
        """hinge: two points (x, z) on the thorax, front and back. outline: points (x, z) from the front of the hinge round to its back. veins: number of scallops in the hem. bones: root and outer half."""
        r = np.random.default_rng(seed); O = catmull(np.c_[np.array(outline, float), np.zeros(len(outline))], 400)[:, :2]; L_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(O, axis=0), axis=1))]; L_ /= L_[-1]; u = np.linspace(0, 1, cols + 1); Q = np.stack([np.interp(u, L_, O[:, i]) for i in (0, 1)], 1); HN = lerp(np.array(hinge[0], float), np.array(hinge[1], float), u[:, None])
        m0, m1 = veins[1], veins[2]; w = smooth(m0, m0 + .04, u) * smooth(m1, m1 - .04, u); ph = np.clip((u - m0) / (m1 - m0), 0, 1) * veins[0]; k = ph % 1; e = 1 - scal * w * (1 - np.sin(np.pi * k) ** .7) * (1 + .5 * np.sin(ph.astype(int) * 2.4)); t = np.linspace(0, 1, rows) ** .85
        XZ = HN[:, None] + (Q - HN)[:, None] * (t[None, :, None] * e[:, None, None]); x, z = XZ[..., 0], XZ[..., 1]; y = y0 + camber(x, z) + .010 * np.sin(u[:, None] * 40 + 3 * t) * (t[None] ** 3) * w[:, None] * .7
        v = np.stack([x, y, z], -1).reshape(-1, 3); f = np.array([q for a in range(cols) for g in range(rows - 1) for q in ([a * rows + g, (a + 1) * rows + g, a * rows + g + 1], [(a + 1) * rows + g, (a + 1) * rows + g + 1, a * rows + g + 1])]); n = normals(v, f); n = n * np.sign(n[:, 1:2].mean()); H_ = np.tile(t, cols + 1); d = th * (1 - .55 * H_ ** 3)[:, None]
        s.wings.append(dict(v=v, n=n, d=d, f=f, u=np.repeat(u, rows), h=H_, ph=np.repeat(ph, rows), w=np.repeat(w, rows), bones=bones)); s.sheets = s.wings
    def _sheets(s, paint, bn, bi, pair, S):
        S = S * 3 if S > 600 else S * 2; VV, NN, UU, FF, WW, AT, base = [], [], [], [], [], [], 0; BX = [(q['v'][:, [0, 2]].min(0), q['v'][:, [0, 2]].max(0)) for q in s.wings]; pad = .012; k_ = 1 / (sum(h_[0] - l_[0] for l_, h_ in BX) + pad * (len(BX) + 1)); HC = int(np.ceil((max(h_[1] - l_[1] for l_, h_ in BX) + 2 * pad) * k_ * S)); x0 = pad
        for j, q in enumerate(s.wings):
            lo, hi = BX[j]; uv = np.stack([(x0 + q['v'][:, 0] - lo[0]) * k_, (pad + q['v'][:, 2] - lo[1]) * k_], 1); x0 += hi[0] - lo[0] + pad
            for i, side in enumerate((1, -1)):
                v = q['v'] + q['n'] * q['d'] * side; f = q['f']; fl = (np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]) * q['n'][f].mean(1)).sum() * side < 0; f = f[:, ::-1] if fl else f
                w = np.zeros((len(v), len(bn)), np.float32); o = smooth(q['bones'][2], q['bones'][3], q['v'][:, 0]); w[:, bi[q['bones'][0]]] = 1 - o; w[:, bi[q['bones'][1]]] = o
                AT.append((np.c_[v, q['u'], q['h'], q['ph'], q['w'], np.full(len(v), j), np.full(len(v), side)], q['f'] + base, uv)); VV.append(v); NN.append(q['n'] * side); UU.append(uv); FF.append(f + base); WW.append(w); base += len(v)
        v, n, uv, f, w = np.vstack(VV), np.vstack(NN), np.vstack(UU), np.vstack(FF), np.vstack(WW); a = np.vstack([q[0] for q in AT]); O, MK = kit.raster(uv, np.vstack([q[1] for q in AT[::2]]).astype(np.int64), a.astype(np.float32), S); O, MK = O[:HC], MK[:HC]; m = MK.astype(bool); q = O[m]; pc = [wing_paint(q[i:i + 400000].astype(float)) for i in range(0, len(q), 400000)]; col, hm, ro, em = [np.concatenate([z[i] for z in pc]) for i in range(4)]; H_ = np.zeros((HC, S)); H_[m] = hm; uv = uv * np.array([1, S / HC])
        def img(a_, lin=False): z = np.zeros((HC, S, 3), np.float32); z[m] = a_; z = kit.bleed(z, MK); return Image.fromarray(((z if lin else srgb(z)).clip(0, 1) * 255 + .5).astype(np.uint8))
        wl = np.zeros_like(w)
        for i, b_ in enumerate(bn): wl[:, pair(b_, 'L')] += w[:, i]
        nm = Image.fromarray(((kit.bleed(kit.height_normal(H_, O[..., :3], O[..., :3], MK), MK) * .5 + .5) * 255 + .5).astype(np.uint8)); print('wing atlas', S, HC, 'px per m', round(k_ * S)); return dict(name='membrane', v=np.vstack([v, v * V(-1, 1, 1)]), n=np.vstack([n, n * V(-1, 1, 1)]), uv=np.vstack([uv, uv]), f=np.vstack([f, f[:, ::-1] + len(v)]), w=np.vstack([w, wl]), color=img(col), orm=img(np.stack([np.ones(len(ro)), ro, np.zeros(len(ro))], 1), True), normal=nm, emit=img(em), double=True)
    def _hard(s, k, P, sv, N, ed):
        c, h, r, e = super()._hard(k, P, sv, N, ed)
        if k == 8 and 'portrait' in s.pi:
            z = np.floor(sv / 2 + 1e-4).astype(int) == s.pi['portrait']
            if z.any(): c[z], h[z], r[z], e[z] = portrait_paint(P[z])
        return c, h, r, e
# ============================================================ the painting: thousands of brush strokes laid over each other, big ones first, each with its own bristles, dry end and thickness
ZC = .02; EO, RE = np.array([.455, .135]), .172; RR = .725; PX_, ZL, ZH_, XM = (1000 if os.environ.get('DRAFT') else 2400), -.94, .92, 1.18
n3 = lambda *z, o=2: noise3(np.stack([np.ravel(q) for q in np.broadcast_arrays(*z)], 1), 1., o) - .5
def target(a, b):
    """what the painter wanted: colour, direction of the brush"""
    de, te, rr, an = np.hypot(a - EO[0], b - EO[1]), np.arctan2(b - EO[1], a - EO[0]), np.hypot(a, b), np.arctan2(b, a); w1, w2 = n3(a * 3.1, b * 3.1, 0 * a + 4, o=3), n3(a * 9, b * 9, 0 * a + 8)
    warm = ramp(['#54203a', '#8c3a4a', '#bb5f52', '#d98f6a', '#edc497'], np.clip((de - RE) / .46 + .42 * w1 + .16 * w2, 0, 1)); warm = mix(warm, X('#7a2f48'), smooth(.12, -.45, b) * .45 * smooth(.62, .2, a)); warm = mix(warm, X('#4a1f3c'), smooth(RR - .10, RR, rr) * .60)
    dr = np.clip((rr - RR) / .42, 0, 1); cool = ramp(['#4a2c5c', '#54407c', '#6c5c9c', '#8d82b4', '#a9a1c6'], np.clip(dr + .55 * w1 + .20 * w2, 0, 1)); cool = mix(cool, X('#2a1f44'), smooth(.62, .92, b) * .75)
    o = smooth(RR - .004, RR + .004, rr); return mix(warm, cool, o), np.where(o > .5, an + .10 * np.sin(rr * 9), te + .15 * w1)
def painting():
    rg = np.random.default_rng(11); W_, H_ = int(XM * PX_), int((ZH_ - ZL) * PX_); yy, xx = np.mgrid[0:H_, 0:W_]; ax, by = (xx + .5) / PX_, ZL + (yy + .5) / PX_; q = 4; c0, _ = target(ax[::q, ::q].ravel(), by[::q, ::q].ravel()); C = np.repeat(np.repeat(c0.reshape(ax[::q, ::q].shape + (3,)), q, 0), q, 1)[:H_, :W_] * .8; Hm = np.zeros((H_, W_), np.float32); C = C.astype(np.float32); gx, gy = ((np.arange(W_) + .5) / PX_).astype(np.float32)[None], (ZL + (np.arange(H_) + .5) / PX_).astype(np.float32)[:, None]
    def stroke(x, y, an, L_, w, col, load=1., tip=0.):
        r = (L_ * .5 + w) * 1.05; x0, x1, y0, y1 = [int(np.clip(v_, 0, m_)) for v_, m_ in (((x - r) * PX_, W_), ((x + r) * PX_ + 1, W_), ((y - r - ZL) * PX_, H_), ((y + r - ZL) * PX_ + 1, H_))]
        if x1 - x0 < 3 or y1 - y0 < 3: return
        dx, dy = gx[:, x0:x1] - x, gy[y0:y1] - y; ca, sa = np.cos(an), np.sin(an); s_ = (dx * ca + dy * sa) / (L_ * .5); t = (-dx * sa + dy * ca) / w / (1 - tip * np.clip(s_ + .15, 0, 1.1) ** 2.2) + rg.uniform(-.35, .35) * (s_ ** 2 - .3); nb = max(7, int(w * PX_ * .55)); br = rg.random(nb + 3); br = np.convolve(br, [.25, .5, .25], 'same'); k = np.clip((t + 1) * .5 * nb, 0, nb + 1.); i = k.astype(int); B_ = br[i] + (br[i + 1] - br[i]) * (k - i); end = lerp(.55, 1.02, B_) * load
        al = smooth(1.02, .82, np.abs(t) + .10 * (B_ - .5)) * smooth(-1.02, -.90, s_ + .10 * (B_ - .5)) * smooth(end + .10, end - .06, s_); ed_ = np.exp(-((np.abs(t) - .84) / .10) ** 2); c = col * (1 + .52 * (B_ - .5) + .16 * ed_ + .12 * s_)[..., None]; C[y0:y1, x0:x1] += (c - C[y0:y1, x0:x1]) * al[..., None]; Hm[y0:y1, x0:x1] += (.35 + .8 * B_ + .5 * ed_ - Hm[y0:y1, x0:x1]) * al
    def field_(n, keep, L_, w, order=None, jit=.10, an_=.18, load=1., tint=None):
        P_ = np.c_[rg.uniform(0, XM, n * 6), rg.uniform(ZL, ZH_, n * 6)]; P_ = P_[keep(P_[:, 0], P_[:, 1])][:n]; P_ = P_ if order is None else P_[np.argsort(order(P_[:, 0], P_[:, 1]))]; c, an = target(P_[:, 0], P_[:, 1])
        for (x, y), cc, a_ in zip(P_, c, an): cc = cc * (1 + rg.normal(0, jit)) * (1 + rg.normal(0, jit * .35, 3)); cc = cc if tint is None or rg.random() > tint[1] else mix(cc[None], X(tint[0][rg.integers(len(tint[0]))]), .55)[0]; stroke(x, y, a_ + rg.normal(0, an_), L_ * rg.uniform(.7, 1.25), w * rg.uniform(.75, 1.2), cc, load)
    rr = lambda x, y: np.hypot(x, y); de = lambda x, y: np.hypot(x - EO[0], y - EO[1]); out, inn = (lambda x, y: rr(x, y) > RR - .02), (lambda x, y: (rr(x, y) < RR + .02) & (de(x, y) > RE * .9))
    field_(620, out, .22, .045, lambda x, y: -rr(x, y)); field_(420, inn, .20, .036)
    # feathers outside the ring: rows of single loaded strokes, the inner row over the outer one, each tip a little lighter
    for r in np.arange(RR + .50, RR - .01, -.066):
        nf = int(np.pi * r / .082)
        for i in range(nf + 1):
            an = -np.pi / 2 + (i + .5 * (int(round(r / .066)) % 2) + rg.uniform(-.12, .12)) * np.pi / nf; x, y = r * np.cos(an), r * np.sin(an)
            if x < 0 or not ZL < y < ZH_ or x > XM: continue
            c, _ = target(np.array([x]), np.array([y])); c = c[0] * rg.uniform(.80, 1.20); c = mix(c[None], X(('#b4688a', '#c9a0a8', '#3a2a5e', '#8fa0cc')[rg.integers(4)]), .42)[0] if rg.random() < .22 else c; stroke(x, y, an + rg.normal(0, .07), .140, .043, c * .55, 1.1, .62); stroke(x - .004 * np.cos(an), y - .004 * np.sin(an), an + rg.normal(0, .05), .122, .035, c, 1.1, .62)
            stroke(x + .004 * np.cos(an), y + .004 * np.sin(an), an + rg.normal(0, .06), .095, .0070, mix(c[None], X('#e0d2ea'), .40)[0], .9)
    field_(760, inn, .115, .0170, lambda x, y: -de(x, y), .13, .13, tint=(('#e8b088', '#6a2440', '#b88aa0'), .16)); field_(620, inn, .075, .0085, lambda x, y: -de(x, y), .16, .10, .9, tint=(('#f6dcb0', '#ff9a78', '#4a1a38'), .30))
    # brow: parchment feathers that rise from the beak to the ears in a calm bow, with a plum shadow under them
    bow = lambda x: .165 + .98 * np.maximum(x - .12, 0) ** 1.18
    for lay, (cs, off, L_, w) in enumerate(((('#4a1a36', '#5c2440'), -.050, .13, .022), (('#b98a78', '#c99a80', '#a87078'), .004, .13, .024), (('#e6cfa8', '#f3e4c4', '#dcb894', '#efd6b4'), .012, .095, .013))):
        for x in np.sort(rg.uniform(.13, .86, (60, 90, 130)[lay]))[::-1]: sl = np.arctan(1.16 * max(x - .12, 1e-3) ** .18); stroke(x, bow(x) + off + rg.normal(0, .010 + .006 * lay), sl + rg.normal(.10, .12), L_ * lerp(.7, 1.1, x), w * lerp(1.1, .8, x), X(cs[rg.integers(len(cs))]) * rg.uniform(.88, 1.1) * lerp(1., .72, smooth(.6, .9, x)))
    # the eye: rings of warm colour that spread from the pupil, as they spread from the portrait
    for r in np.linspace(1.06, .40, 15):
        for i in range(int(34 * r) + 6): an = rg.uniform(0, 2 * np.pi); c = X('#2c0f2a') if r > .93 else ramp(['#ffe9c0', '#ffc88a', '#f09a68', '#c9566a', '#7c2c56'], np.array([np.clip((r - .40) / .52 + .10 * np.sin(r * 38), 0, 1)]))[0]; stroke(EO[0] + r * RE * np.cos(an), EO[1] + r * RE * np.sin(an), an + np.pi / 2, .075, .0075, c * rg.uniform(.84, 1.14))
    return C.clip(0, 1.2), Hm
CAN, CHM = painting()
def wing_paint(q):
    """a: outwards, b: towards the head, both from the middle of the portrait."""
    from scipy.ndimage import map_coordinates
    P, u, h, ph, wv, j, side = q[:, :3], q[:, 3], q[:, 4], q[:, 5], q[:, 6], q[:, 7], q[:, 8]; a, b = P[:, 0], P[:, 2] - ZC; n = len(a); up = side > 0; o1 = lambda x: X(x) * np.ones((n, 1)); at_ = [np.clip((b - ZL) * PX_ - .5, 0, CHM.shape[0] - 1.01), np.clip(a * PX_ - .5, 0, CHM.shape[1] - 1.01)]; c = np.stack([map_coordinates(CAN[..., i], at_, order=1) for i in range(3)], 1); hm = map_coordinates(CHM, at_, order=1)
    rr, ang, ea, eb = np.hypot(a, b), np.arctan2(b, a), a - EO[0], b - EO[1]; ir = np.hypot(ea, eb) / RE; streak = n3(ang * 60, rr * 14, j, o=2); em = np.zeros((n, 3))
    # the ring where the colour comes back: a moon of bone and a moon of umber, and a breath of light on its inner side
    sh = .050; bone = smooth(.004, -.004, rr - RR) * smooth(-.004, .004, np.hypot(a + sh, b) - RR + .002); dark = smooth(.004, -.004, rr - RR - .026) * smooth(-.004, .004, np.hypot(a + sh * 1.5, b) - RR + .026) * (1 - bone); bc = ramp(['#e8b98c', '#f8e6c2', '#fff4dc'], .5 + 1.1 * streak); D_ = np.where(j < .5, np.maximum(smooth(.44, .71, ang), smooth(.10, -.22, ang)), np.maximum(smooth(-.50, -.25, ang), smooth(-.98, -1.27, ang))); spl = 1.0 * n3(rr * 150, ang * 5, j + 20) + .5 * n3(rr * 40, ang * 9, j + 5); left_ = smooth(-.05, .05, .60 + spl - 1.22 * D_); c = mix(c, o1('#2a1230'), np.maximum(bone, dark) * (1 - left_) * .45); bone, dark = bone * left_, dark * left_; c = mix(c, o1('#3a1a34') * (1 + .9 * streak)[:, None], dark * .92); c = mix(c, bc, bone); breath = np.exp(-(np.clip(RR - .03 - rr, 0, 1) / .055) ** 2) * (rr < RR - .02); breath = breath * (1 - D_); c = mix(c, o1('#ffd9a0'), breath * .30); em += bc * (bone * .42)[:, None] + X('#ff9a60') * (breath * .10)[:, None]
    # pupil, the small bright portrait mirrored in it, calm lids
    mr = np.hypot(ea, eb + .004); MR = .046; lidm = eb + .004 - (.012 - 9. * ea ** 2); disc = smooth(.0016, -.0016, mr - MR); open_ = disc * smooth(.0018, -.0018, lidm); cr_ = n3(ea * 46, eb * 46, 0 * a + 6., o=3); pu = smooth(.44, .41, ir); c = mix(c, o1('#0d0a22'), pu); hal = np.exp(-(np.clip(mr - MR, 0, 1) / .013) ** 1.3) * pu * (1 - disc); c = mix(c, o1('#8f86d8'), hal * .55); c = mix(c, mix(o1('#39336c'), o1('#544a90'), np.clip(.5 + 1.4 * cr_, 0, 1)), disc * pu)
    mc = ramp(['#cbb48e', '#f4e2b8', '#fffaea'], np.clip(.80 + 1.5 * cr_ - .5 * smooth(.6, 1., mr / MR), 0, 1)); pu_, pv_ = ea / MR, eb / MR; h2 = smooth(.03, -.03, pv_ - (-.42 + .13 * np.sin(pu_ * 3.1 + .6))); h1 = smooth(.03, -.03, pv_ - (-.64 + .12 * np.sin(pu_ * 2.3 - 1.1))); tn_ = n3(pu_ * 9, pv_ * 9, 0 * a + 2., o=3); bx_ = pu_ - .30 - .05 * np.sin(pv_ * 7.); tr = smooth(.030 + .035 * smooth(-.45, -.66, pv_), .0, np.abs(bx_)) * (pv_ > -.66) * (pv_ < .0)
    for q0, q1, q2, q3 in ((.30, -.34, .52, -.16), (.30, -.26, .10, -.10), (.31, -.18, .42, .03)): h_ = np.clip(((pu_ - q0) * (q2 - q0) + (pv_ - q1) * (q3 - q1)) / ((q2 - q0) ** 2 + (q3 - q1) ** 2), 0, 1); tr = np.maximum(tr, smooth(.026, .0, np.hypot(pu_ - q0 - h_ * (q2 - q0), pv_ - q1 - h_ * (q3 - q1))))
    for q0, q1, q2 in ((.52, -.13, .13), (.10, -.07, .12), (.40, .06, .14), (.27, -.02, .12)): tr = np.maximum(tr, smooth(.03, -.03, np.hypot((pu_ - q0) / 1.15, pv_ - q1) - q2 + .10 * tn_))
    mx_, my_ = np.abs(pu_ + .30), pv_ + .06; mt_ = np.maximum(smooth(.03, -.02, np.hypot((mx_ - .10) / 1.0, (my_ - .05 - .35 * (mx_ - .10)) / .62) - .095), smooth(.03, -.02, np.hypot(mx_ - .065, (my_ + .075) / .9) - .062)); mc = mix(mc, X('#c79a86'), h2 * .85); mc = mix(mc, X('#7a4a68'), h1 * .92); mc = mix(mc, X('#4a2648'), tr * .92); mc = mix(mc, X('#6a3a62'), mt_ * .95); c = mix(c, mc, open_ * pu); ln_ = disc * np.exp(-(lidm / .0026) ** 2) * pu; c = mix(c, o1('#141030'), ln_ * .85); em += mc * (open_ * pu * .34)[:, None] + X('#7a70d8') * (hal * .30)[:, None] + c * (smooth(.92, .86, ir) * (1 - pu) * .26)[:, None]
    lid = smooth(-.006, .006, eb - RE * (.46 + .20 * np.cos(ea / RE * 1.4) - .10 * ea / RE)) * smooth(1.07, 1.03, ir); lo = smooth(.006, -.006, eb + RE * (.80 - .10 * (ea / RE) ** 2)) * smooth(1.07, 1.03, ir); ls = n3(ea * 40, eb * 12, j + 2); c = mix(c, ramp(['#6a2c44', '#a85a5c', '#cf8f78'], np.clip(.5 + ls + .8 * (eb / RE - .7), 0, 1)), np.maximum(lid, lo)); em *= (1 - np.maximum(lid, lo))[:, None]; rim_ = smooth(.016, .004, np.abs(eb - RE * (.46 + .20 * np.cos(ea / RE * 1.4) - .10 * ea / RE))) * smooth(1.05, 1., ir); c = mix(c, o1('#2a0e26'), rim_ * .9)
    # wing veins under the canvas; old varnish with its net of fine cracks, only where the colour is warm
    k = ph % 1; k = np.minimum(k, 1 - k); vein = smooth(.060, .012, k * np.clip(h, .25, 1)) * wv * smooth(.30, .50, h); c = mix(c, c * .62, vein * .50 * (1 - smooth(1.08, 1., ir)) * (1 - bone)); x1, x2 = n3(a * 13, b * 13, j * 0 + 1., o=2), n3(a * 13, b * 13, j * 0 + 7., o=2); crk = np.maximum(smooth(.012, .003, np.abs(x1)), smooth(.012, .003, np.abs(x2))) * smooth(RR + .02, RR - .06, rr); c = mix(c, c * .55, crk * .42)
    # hem: the paint has flaked off, raw parchment canvas shows, with loose threads
    fl_ = n3(a * 11, b * 11, j + 13, o=3); bare = smooth(.925, .945, h + .13 * fl_) * smooth(.0, .3, wv); weave = .5 + .25 * np.sin(a * 2 * np.pi / .0085) + .25 * np.sin(b * 2 * np.pi / .0085); cv = ramp(['#a8857c', '#dcbf9c', '#f6e4c0'], np.clip(weave * .8 + .8 * n3(a * 5, b * 5, j), 0, 1)); lip = bare * (1 - smooth(.940, .965, h + .13 * fl_)); c = mix(c, cv, bare); c = mix(c, c * .50, lip * .8)
    c = mix(c, o1('#2a1230'), smooth(.26, .10, a) * .72); c = np.where(up[:, None], c, c * V(1.06, 1.03, 1.04)); em *= (1 - bare)[:, None]; return c, .0016 * hm * (1 - bare) + .0008 * weave * bare + .0010 * vein - .0006 * crk, np.where(bare > .5, .92, .55), em
from eyes import alive
from fairykit import borrow
borrow(globals(), 'fairy_03', 'cells')
def eye_paint(x, y, shape, **k):
    """The eye of a night moth: honeycomb, violet dark above, and at its foot the old gold of the portrait's frame. (The honeycomb is Velvalier's, fairy_03.)"""
    n = x.shape; d = poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2]).reshape(n); r = np.hypot(x / .92, y / .92); cw, cf = cells(x * (1 + .10 * r * r), y * (1 + .10 * r * r), .112)
    low = np.clip(.44 - .60 * y + .10 * x, 0, 1); c = ramp(['#0a0616', '#170d2e', '#34205e', '#74405e', '#c4832e', '#ffd584'], low.ravel()).reshape(*n, 3); sh = np.exp(-(np.hypot(x + .30, y - .40) / .44) ** 2); c = mix(c, X('#7d62d6'), .55 * sh * (.45 + .8 * cf)); c = c * (.72 + .60 * cf)[..., None]; c = c * (1 - .62 * smooth(.17, .03, cw))[..., None]; c = mix(c, X('#ffe0a0'), .28 * smooth(.55, .95, cw) * low ** 1.5)
    e = c * (.05 + .30 * low ** 2)[..., None]; p = smooth(1.25, .70, np.hypot(x / .36, (y - .02) / .44)); c = mix(c, X('#06040e'), .84 * p); e = e * (1 - .9 * p)[..., None]
    an_ = np.arctan2(y, x); hair = noise3(np.stack([np.cos(an_) * 34, np.sin(an_) * 34, r * 2.2], -1).reshape(-1, 3), 1., 2).reshape(n) - .5; inn = smooth(.012, -.012, d + .03 + .16 * hair); c = mix(mix(np.broadcast_to(X('#4a1c34'), c.shape), X('#8a4a58'), np.clip(.5 + 2.2 * hair, 0, 1) * .8), c, inn); e = e * inn[..., None]; c, e = alive(c, e, x, y, iris=(.0, .0, .98), pupil=(.36, .44), calm=1, edge=.02, glint=.5); return np.dstack([c, smooth(.012, -.012, d - .035 + .10 * np.clip(hair, 0, 1))]), e
import hero; hero.eye_paint = eye_paint
K = Moth('dark_04'); b = K.b; K.alive = .10; K.shade = (.58, .42, .60); K.lift = 0.
# ============================================================ body: a stout velvet spindle; head low before a high round back
K.bug(head=((0, .645, .345), (.142, .130, .124)), thorax=((0, .660, .05), (.200, .180, .230), 4), abdomen=[((0, .628, -.190), (.170, .156, .220), 8), ((0, .585, -.420), (.142, .130, .225), 12), ((0, .530, -.640), (.092, .086, .210), 16)],
      legs=[[(.075, .530, .215), (.190, .400, .330), (.190, .200, .300), (.180, .060, .345)], [(.110, .520, .080), (.330, .440, .080), (.360, .210, .050), (.420, .050, .080)], [(.095, .520, -.060), (.260, .430, -.220), (.300, .190, -.300), (.330, .050, -.400)]], legr=(.022, .0135, .0090, .0055), H=.52, neck=.09)
h = K.h; hc = K.hc; H = K.H; e = K._e; tc = V(0, .660, .05)
b.ell('chest', [0, .705, .000], [.165, .150, .190], .08); b.ell('chest', [0, .590, .170], [.150, .130, .110], .08)
e('head', (0, .085, .075), (.17, .13, .12), .05); e('head', (0, -.010, .150), (.095, .125, .095), .06); e('jaw', (0, -.150, .100), (.070, .050, .070), .045)
PL = [h(*q) for q in ((.040, -.140, .110), (.064, -.158, .215), (.070, -.095, .305), (.060, .010, .338), (.050, .070, .318))]; [b.cap('head', PL[i], PL[i + 1], (.034, .043, .042, .030)[i] * H, (.043, .042, .030, .010)[i] * H, (.03, .012, .010, .010)[i] * H * 2) for i in range(4)]
EYES['moth'] = [(np.cos(a_), .97 * np.sin(a_)) for a_ in np.radians(np.arange(180, -180, -36))]
K.look('moth', at=(.176, .036, .132), look=(.72, .07, .69), size=.142, top='#6a1c48', low='#ffb070', tilt=0, slit=.56, tall=.72, iris=(.0, .0, .92), glow=.50, white='#4a1c34', lid=.006, lash='#120a12', pupil='#14061a')
K.freeze()
# ============================================================ colours of the added parts
K.pal('fur', ['#3a1830', '#6a2c46', '#a4555c'], barbs=.5); K.pal('dusk', ['#2e2048', '#54407c', '#8d7eb8'], barbs=.5); K.pal('ruff', ['#8a4458', '#d09a84', '#f0d8b4', '#fdf0d4'], rim='#fff6e2', barbs=.35, rimw=.05); K.pal('band', ['#8a4a5c', '#e0b090', '#fbe8c6'], rim='#fff2da', barbs=.35, rimw=.05); K.pal('palp', ['#6a2c46', '#c07a70', '#f0d0ae'], barbs=.35); K.pal('gilt', ['#a05a2c', '#f0b45c', '#ffe6a4'], barbs=.3, glow=(.05, .30)); K.pal('brush', ['#e8d0ae', '#e0a884', '#e8605e', '#ff8a5a', '#ffd08a'], barbs=.6, glow=(0, .45))
K.pal('shaft', ['#4a2038', '#a0605c', '#f0d0a4'], rough=.6); K.pal('comb', ['#7a4066', '#d09a94', '#fdeccb']); K.pal('tongue', ['#5a1c34', '#a04450', '#e08a68'], rough=.4); K.pal('claw', ['#2a1430', '#8a5a78']); K.pal('portrait', ['#ece0c8'])
# ============================================================ wings
cam = lambda sag: lambda x, z: .055 * np.sin(np.clip((x - .10) / .80, 0, 1) * 2.2) + sag * (z - ZC) ** 2 - .05 * np.clip(x - .55, 0, 1) ** 1.5
K.pair('wa', 'chest', (.125, .735, .085)); 
b.bone('wbR', 'waR', V(.50, .78, .16)); b.bone('wbL', 'waL', V(-.50, .78, .16)); K.pair('va', 'chest', (.120, .715, -.020)); b.bone('vbR', 'vaR', V(.43, .75, -.24)); b.bone('vbL', 'vaL', V(-.43, .75, -.24))
K.wing([(.10, .16), (.10, .00)], [(.10, .17), (.22, .34), (.44, .455), (.66, .545), (.85, .690), (.965, .860), (1.020, .800), (1.015, .60), (1.055, .40), (1.045, .19), (.970, -.010), (.840, -.140), (.68, -.165), (.44, -.100), (.22, -.040), (.10, -.01)], ('waR', 'wbR', .38, .62), .735, cam(-.10), (8, .42, .80), seed=2)
K.wing([(.10, .04), (.10, -.10)], [(.10, .06), (.28, .06), (.50, .02), (.74, -.04), (.90, -.16), (.935, -.32), (.875, -.49), (.755, -.62), (.600, -.715), (.440, -.785), (.310, -.850), (.225, -.760), (.180, -.590), (.150, -.38), (.120, -.20), (.10, -.12)], ('vaR', 'vbR', .30, .55), .715, cam(-.08), (8, .22, .80), seed=5)

# ============================================================ fur: every lock is a curved blade that follows the skin, then lets go
PX, PY = [0, .12, .28, .50, .76, 1], [.60, .92, 1., .80, .40, .0]; prof = PchipInterpolator(PX, PY); XF = np.array([-1, 0, 1.]); CF = np.array([0, 1., 0]); LK = []
def lk(p, n, d, L_, w, pal, bone, lift=.10, d2=None, free=.55, sink=.010, thick=.42, mid=None):
    p = np.asarray(p, float); mid = (abs(p[0]) < .004 and bone[-1] != 'R') if mid is None else mid
    if mid: p = p * V(0, 1, 1); n = unit(np.asarray(n) * V(0, 1, 1)); d = V(*d) * V(0, 1, 1); d2 = None if d2 is None else V(*d2) * V(0, 1, 1)
    LK.append((p, np.asarray(n, float), unit(V(*d)), unit(V(*(d if d2 is None else d2))), L_, w, pal, bone, lift, free, sink, thick, mid))
def grow(m=8):
    """Trace all locks over the skin at once and turn them into clean two-sided blades."""
    n_ = len(LK); P = np.array([q[0] for q in LK]); N = np.array([q[1] for q in LK]); D1, D2 = np.array([q[2] for q in LK]), np.array([q[3] for q in LK]); Le, W_, LF, FR, SI, TH = [np.array([q[i] for q in LK]) for i in (4, 5, 8, 9, 10, 11)]; md = np.array([q[12] for q in LK]); C = np.zeros((m, n_, 3)); Q = np.zeros((m, n_, 3)); pos = P.copy(); hist = N.copy(); nx, kx = len(XF), np.array([-1, 1.])
    for k in range(m):
        t = k / (m - 1); C[k] = pos + hist * (-SI * max(0., 1 - t * 5) + LF * Le * t ** 1.15 + .003)[:, None]; Q[k] = hist; g = grads(K.base, pos); hug = smooth(FR + .25, FR, t); d = unit3(D1 + (D2 - D1) * smooth(0, 1, t)); dn = (d * g).sum(1); d = unit3(d - g * (dn * np.where(dn < 0, 1., hug))[:, None]); pos = pos + d * (Le / (m - 1))[:, None]; f = field(K.base, pos); g = grads(K.base, pos); pos = pos - g * (np.where(f < 0, f, f * hug))[:, None]; hist = unit3(hist + (g - hist) * (.55 * hug)[:, None]); hist[md] *= V(0, 1, 1); pos[md] *= V(0, 1, 1)
    for i, q in enumerate(LK):
        c_ = C[:, i]; T = unit3(np.gradient(c_, axis=0)); n = Q[:, i]; n = unit3(n - T * (n * T).sum(1, keepdims=True)); B_ = np.cross(T, n); t = np.linspace(0, 1, m); w = prof(t) * W_[i]
        F = (c_[:, None] + B_[:, None] * (w[:, None] * XF)[..., None] + n[:, None] * (w[:, None] * (TH[i] * CF - .22 * XF ** 2))[..., None]).reshape(-1, 3); G = (c_[:, None] + B_[:, None] * (w[:, None] * kx)[..., None] + n[:, None] * (w[:, None] * (-.10 - .12 * kx ** 2))[..., None]).reshape(-1, 3); fc = []
        for k, o, r in ((nx, 0, 1), (2, len(F), 0)):
            for a in range(m - 1):
                for x in range(k - 1): j = o + a * k + x; z = [[j, j + 1, j + k], [j + 1, j + k + 1, j + k]]; fc += [y[::-1] for y in z] if r else z
        v = np.vstack([F, G]); fc = np.array(fc); a0 = v[fc[0]]; nn = np.cross(a0[1] - a0[0], a0[2] - a0[0]); fc = fc if np.dot(nn, n[0]) > 0 else fc[:, ::-1]; K.parts.append(((v, fc, np.c_[np.r_[np.repeat(t, nx), np.repeat(t, 2)] + 2 * K.T(q[6]), np.abs(np.r_[np.tile(XF, m), np.tile(kx, m)])]), 8, q[7] if not q[12] else q[7].replace('R', ''), not q[12]))
AX_ = catmull([V(0, .655, .30), V(0, .665, .20), V(0, .665, .05), V(0, .635, -.15), V(0, .600, -.35), V(0, .555, -.55), V(0, .510, -.74), V(0, .485, -.84)], 80); zt = lambda z: float(np.interp(-z, -AX_[:, 2], np.linspace(0, 1, len(AX_)))); ring = lambda z, a: K.aim(AX_, zt(z), a, .5); r_ = np.random.default_rng(4); q_ = lambda x, k=.12: x * r_.uniform(1 - k, 1 + k)
AP, PZ, ZM, PA = V(0, 0, .012), .012, .80, (.112, .148)   # the portrait: middle and half sizes
inpic = lambda p, g=1.: p[1] > .70 and (p[0] / PA[0]) ** 2 + ((p[2] - PZ) / PA[1]) ** 2 < g
FULL = K.base; keep_ = b.p; b.p = [q for q in b.p if not re.match(r'l\d', q[1])]; BODY = b.arrays(); b.p = keep_; K.base = BODY  # fur of the body must never root on a leg that later moves away
SEG = (-.205, -.315, -.425, -.535, -.640, -.735)
bn_ = lambda z: 'chest' if z > -.09 else 'tail0' if z > -.30 else 'tail1' if z > -.53 else 'tail2'
# ---- abdomen: smooth velvet; every ring ends in a fine fringe, a pale crescent on top that thins out at the sides
for i, z in enumerate(SEG):
    m_ = 20 - 2 * i
    for a in np.linspace(0, 3.05, m_): p, T, n = ring(z + .040, a); lk(p, n, T, q_(.078 - .024 * smooth(.6, 1.5, a)), .0118 - .0006 * i, 'band' if a < 1.15 else 'fur', bn_(z + .04), .07, None, .75, .006)
    for a in np.linspace(.12, 3.0, m_ - 4): p, T, n = ring(z + .085, a); lk(p, n, T, q_(.075), .0115 - .0006 * i, 'dusk' if a < 1.6 else 'fur', bn_(z + .08), .04, None, .80, .006)
for r, (z, L_) in enumerate(((-.745, .15), (-.790, .17))):
    for a in np.linspace(0 if r else .15, 3.0, 11): p, T, n = ring(z, a); lk(p, n, T + n * .06, q_(L_ * 1.35), .0120, 'brush', 'tail2', .02, T + n * .03, .3, .008)
# ---- thorax: velvet that parts round the portrait; the frame is a wreath of short gold fur
for i, z in enumerate((.235, .20, .165, .13, .095, .06, .02, -.02, -.06, -.10, -.14)):
    for a in np.linspace(.0 if i % 2 else .08, 2.25, 15):
        p, T, n = ring(z, a)
        if inpic(p, 1.55) or p[2] > .22 and a < .3: continue
        s_ = np.sign(p[2] - PZ); lk(p, n, V(.35 * np.sin(a), 0, -1), q_(.115), .0118, 'fur' if a < 1.35 or i % 3 else 'dusk', 'chest', .07, V(.2 * np.sin(a), 0, -1), .65)
for i in range(26):
    a = np.pi * (1 - (i + .3) / 26); k = 1.02 + .05 * (i % 2); px, pz = PA[0] * k * np.sin(a), PZ + PA[1] * k * np.cos(a); p, n = K.hit(V(px, .66, pz), V(0, 1, 0), .4); tg = unit(V(-np.cos(a) * PA[0], 0, np.sin(a) * PA[1])); o_ = unit(V(np.sin(a) / PA[0], 0, np.cos(a) / PA[1])); lk(p, n, tg + o_ * .22, .062, .0115 * (1.15 - .5 * abs(i / 13 - 1)), 'gilt', 'chest', .07, tg - o_ * .05, .8, .004, .6, mid=False)
# ---- shoulder tufts over the wing roots
for r in (0, 1):
    for i, z in enumerate(np.linspace(.16, -.07, 10)): p, n = K.hit(V(.04, .705 - .035 * r, z), V(1, .55 - .4 * r, 0), .4); lk(p, n, V(.6, .0, -1), q_(.125), .0140, 'dusk', 'chest', .06, V(.4, .0, -1), .7)
# ---- collar and bib: the pale ruff of a night flier, longest at the throat
for r, (z, L_, w_, bk, lf) in enumerate(((.280, .110, .0120, .45, .02), (.255, .135, .0125, .80, .03), (.225, .150, .0130, 1.2, .04))):
    for a in np.linspace(.06 * (r % 2), 3.12, 28): p, T, n = ring(z, a); lk(p, n, n + T * bk, q_(L_ * (1.0 + .20 * smooth(1.6, 3., a)), .16), w_, 'ruff', 'chest', lf, n * .45 + T * (bk + .60) - V(0, .25, 0), .0, .012, .40)
for i, z in enumerate((.185, .15, .11, .065, .015)):
    for a in np.linspace(1.80 if i % 2 else 1.92, 3.13, 13): p, T, n = ring(z, a); lk(p, n, n * .5 + T, q_(.135 - .010 * i, .16), .0130, 'ruff' if i < 3 else 'fur', 'chest', .05, T + n * .1, .25)
grow(7); LK.clear(); K.base = FULL
# ---- trousers on the thighs
for l in range(3):
    A_, B_ = b.bones[b.names[f'l{l}aR']][2], b.bones[b.names[f'l{l}bR']][2]
    for u in (.56, .72, .88):
        for a in np.arange(6) / 6 * 6.283 + u * 3:
            Q = align(B_ - A_); d = Q[:, 0] * np.cos(a) + Q[:, 2] * np.sin(a); o_ = lerp(A_, B_, u); p, n = K.hit(o_, d, .3)
            if np.linalg.norm(p - o_) < .034: lk(p, n, unit(B_ - A_), q_(.060 - .025 * u), .0075, 'fur', f'l{l}aR', .12, None, -.2, .004)
grow(7); LK.clear(); K.base = BODY
# ---- face: a parted crown, pale brow tufts swept back, soft cheeks, and the two furry palps, a mouse's muzzle, under which the tongue is rolled up
for x, z, L_ in ((0, .16, .060), (.022, .145, .062), (.044, .125, .065), (0, .11, .070), (.030, .095, .075), (.058, .075, .075), (0, .055, .080), (.030, .035, .085), (.062, .015, .085), (0, -.01, .09), (.035, -.03, .09), (.070, -.05, .085), (.100, -.03, .08)): p, n = K.hit(h(x, .03, z), V(x * .8, 1, .1), .3); lk(p, n, V(x * 2, .35, -1), q_(L_), .0098, 'fur', 'head', .08, V(x * 2, .4, -1), .7, .004)
for y, z in ((.02, -.02), (-.03, -.01)): p, n = K.hit(h(.06, y, z), V(1, -.1, 0), .3); lk(p, n, V(.3, .0, -1), q_(.055), .0095, 'fur', 'head', .05, V(.2, .0, -1), .8, .004)
grow(7); K.base = FULL
import darkkit as dk
dk.use(K); _pn = lambda q: (q[:, 2] > .19) & (np.abs(q[:, 0]) < .125) & (q[:, 0] > .012)
dk.facefur(h(0, -.02, .24), lambda P, N, q: (np.linalg.norm(q * V(1, 1, .9) - V(0, 0, .03), axis=1) < .36) & (q[:, 2] > -.10) & (np.linalg.norm(q - V(.070, .180, .100), axis=1) > .030),
    lambda P, N, q: np.where(_pn(q)[:, None], V(0, 3.2, .4) + np.c_[(q[:, 0] - .065) * 14, 0 * q[:, :2]], V(0, .35, -.9)), h(0, -.30, -.12), h(.36, .30, .42), L=(.012, .022), gap=(.0046, .0066), width=.17, lift=.09, rim=.0, reach=(.02, .14), tint=['#34142c', '#8a4058', '#e0a890'], mixt=(.25, .40), sway=.22, name='mothfur')
# ============================================================ antennae: tall double combs, every tooth a real one
def antenna():
    K.pair('ear', 'head', h(.070, .180, .100)); m = 44; C = catmull([h(.066, .165, .095), h(.150, .42, .150), h(.300, .74, .110), h(.500, 1.02, -.040), h(.700, 1.18, -.260), h(.800, 1.20, -.420)], m); K.hard2(list(C[::4]) + [C[-1]], np.interp(np.linspace(0, 1, 12), [0, .15, 1], [.0105, .0085, .0022]), 'shaft', 'earR', n=30, seg=7)
    T = unit3(np.gradient(C, axis=0)); F = unit3(V(.35, .25, 1.)[None] - T * (T @ V(.35, .25, 1.))[:, None]); S_ = np.cross(T, F); W_ = PchipInterpolator([0, .10, .32, .65, .9, 1], [.020, .062, .112, .088, .038, .014]); vs, fs_, sl, base = [], [], [], 0; t = np.linspace(0, 1, 5)
    for i, u in enumerate(np.linspace(.050, .988, 54)):
        j = u * (m - 1); j0 = min(m - 2, int(j)); k = j - j0; c, T_, F_, D = [lerp(q[j0], q[j0 + 1], k) for q in (C, T, F, S_)]
        for sg in (1, -1):
            L_ = float(W_(u)); d = unit(D * sg + T_ * .55 + F_ * .28); q = c + d * (t * L_)[:, None] + (T_ * .30 - F_ * .20) * (t ** 2 * L_)[:, None]; wv = T_ * .0036; ww = np.array([1., 1.05, .9, .6, .08])[:, None]; up = F_ * .0018
            v = np.vstack([q - wv * ww, q + up * ww, q + wv * ww, q - up * ww]); vs.append(v); sl.append(np.c_[np.tile(.15 + .85 * t, 4) + 2 * K.T('comb'), np.repeat([1., 0, 1., 0], 5)])
            for a in range(4):
                for g in range(4): x = [base + a * 5 + g, base + (a + 1) % 4 * 5 + g, base + a * 5 + g + 1, base + (a + 1) % 4 * 5 + g + 1]; fs_ += [[x[0], x[1], x[2]], [x[1], x[3], x[2]]] if sg > 0 else [[x[1], x[0], x[2]], [x[3], x[1], x[2]]]
            base += 20
    v, f = np.vstack(vs), np.array(fs_); a0 = v[f[:32]]; nn = np.cross(a0[:, 1] - a0[:, 0], a0[:, 2] - a0[:, 0]); cen = v[:20].mean(0); f = f if ((a0.mean(1) - cen) * nn).sum() > 0 else f[:, ::-1]; K.parts.append(((v, f, np.vstack(sl)), 8, 'earR', True))
antenna()
# ============================================================ the tongue: a neat curl under the face
for l in range(3): e_ = V(*{0: (.180, .060, .345), 1: (.420, .050, .080), 2: (.330, .050, -.400)}[l]); a_ = b.bones[b.names[f'l{l}cR']][2]; K.claws.append((f'l{l}cR', e_, unit(e_ - a_), .30))
K.claw(1.)
# ============================================================ the picture that stayed bright: the owl when it was small, asleep on a branch in front of the full moon
G = lambda x, c, w: np.exp(-((x - c) / w) ** 2)
def cameo(u, v):
    """Height of the relief and the painted parts. u: across, v: up (towards the moth's head), both -.8..+.8."""
    e_ = .012; ell_ = lambda x, y, a, b_: np.hypot(x / a, y / b_) - 1; in_ = lambda d, k=.10: smooth(k, -k, d); moon = in_(ell_(u - .06, v - .12, .50, .50), .03); far = -.40 + .06 * np.sin(u * 5.5 + 1.) + .03 * np.sin(u * 13)
    body = in_(ell_(u, v + .10, .215 - .05 * (v + .10), .300)); head = in_(ell_(u, v - .175, .200, .165)); x = np.abs(u); tuft = smooth(e_, -e_, np.maximum(np.maximum(x - .195, .085 + .10 * smooth(.25, .42, v) - x), v - (.27 + 1.25 * (x - .085)))) * (v > .20); br_ = -.395 + .05 * np.sin(u * 3. + .4); bw = .034 - .014 * u; branch = smooth(e_, -e_, np.abs(v - br_) - bw); twig = smooth(e_, -e_, np.abs(v - br_ - .9 * (u - .42)) - .014) * (u > .42) * (u < .66); owl = np.maximum.reduce([body, head, tuft])
    eye = [smooth(.013, .003, np.abs(np.hypot((x - .085) * 1., v - .215) - .062)) * (v < .200), smooth(.055, .035, np.hypot((x - .0) * 1.9, v - .125))]
    return .10 * moon + .30 * branch * (1 - owl) + .46 * owl * np.sqrt(np.clip(1 - np.minimum(np.hypot(u / .24, (v + .10) / .34), np.hypot(u / .22, (v - .175) / .19)) ** 2, 0, 1)) + .16 * owl + .20 * twig * (1 - owl), dict(moon=moon, far=smooth(-.02, .02, far - v), owl=owl, head=np.maximum(head, tuft), branch=np.maximum(branch, twig), eye=eye[0] * head, beak=eye[1] * head, br=br_)
def portrait_paint(P):
    U_, V_ = P[:, 0] / PA[0], (P[:, 2] - PZ) / PA[1]; u, v = U_ * ZM, V_ * ZM + .02; H_, m = cameo(u, v); R_ = np.hypot(U_, V_); n = len(u); x = np.abs(u); o1 = lambda x: X(x) * np.ones((n, 1)); w1, w2 = n3(u * 3, v * 14, 0 * u, o=3), n3(u * 22, v * 6, 0 * u + 5); em = np.zeros((n, 3)); dm = np.hypot(u - .06, v - .12)
    c = ramp(['#8fc0e6', '#4f86cc', '#2d52a4', '#1a2a70'], np.clip((v + .45) / 1.1 + .30 * w1, 0, 1)); c = mix(c, o1('#d8eefc'), np.exp(-(np.clip(dm - .50, 0, 1) / .10) ** 2) * .55); em += c * .28; mo = ramp(['#fff8e0', '#ffeec0', '#efd29a'], np.clip(.35 + dm * .5 + 1.3 * n3(u * 6, v * 6, 0 * u + 2, o=3), 0, 1)); c = mix(c, mo, m['moon']); em = mix(em, mo * .70, m['moon']); cl = smooth(.10, .26, n3(u * 1.8 + 3, v * 8, 0 * u + 9, o=3)) * smooth(.55, .1, np.abs(v + .12)); c = mix(c, o1('#cfe2f6'), cl * .45); c = mix(c, o1('#31508e') * (1 + .6 * w1)[:, None], m['far']); em = em * (1 - .6 * m['far'])[:, None]
    bc_ = mix(o1('#2a1c3c'), o1('#7a5a78'), np.clip(.35 + 1.4 * w2 + 6 * (v - m['br']), 0, 1)); c = mix(c, bc_, m['branch']); em = em * (1 - m['branch'])[:, None]
    row = (v + .5 + .9 * x ** 2 + .05 * w2) / .074; k_ = np.floor(row); cell = (u / .088 + .5 * (k_ % 2)) % 1 - .5; fr_ = row % 1; fe = smooth(.10, .02, np.abs(np.abs(cell) * (1.5 + 1.2 * (1 - fr_)) - fr_ * .9 + .05)) * smooth(.95, .5, fr_); wing_ = smooth(-.018, .018, x - .150 + 1.5 * np.clip(v + .02, -1, 1) ** 2 * (v > -.02) + .5 * (v + .02) ** 2 * (v < -.02)); oc = mix(o1('#c9b08e'), o1('#f2dfb8'), np.clip(.5 + .9 * w2, 0, 1)); oc = mix(oc, o1('#7a5470'), fe * .65 * (v < .05)); wc = mix(o1('#4a3466'), o1('#8a6a94'), np.clip(.4 + 1.2 * w2 + .4 * fe, 0, 1)); oc = mix(oc, wc, wing_); fd = np.hypot((x - .080) / .105, (v - .185) / .115); hd = mix(o1('#5a3f70'), o1('#957498'), np.clip(.4 + 1.3 * w2, 0, 1)); hd = mix(hd, o1('#f0dcb6') * (.94 + .3 * w2)[:, None], smooth(1.02, .94, fd)); hd = mix(hd, o1('#3a2250'), smooth(.10, .02, np.abs(fd - 1.02)) * .7); oc = mix(oc, hd, m['head'] * smooth(.015, .055, v + .9 * (x - .09) ** 2 * (x > .09))); oc = mix(oc, o1('#23123a'), m['eye']); oc = mix(oc, o1('#3a2238'), m['beak'] * .9); oc = oc * (.62 + .38 * smooth(-.42, -.22, v))[:, None]; c = mix(c, oc, m['owl']); em = mix(em, oc * .16, m['owl'])
    c = mix(c, c * .55, smooth(.90, 1., R_) * .6); return c, .0022 * H_ + .0005 * w2, np.full(n, .55), em
def cameo_mesh():
    nr, na = 26, 72; r = np.linspace(0, 1, nr) ** .9; an = np.linspace(0, 2 * np.pi, na, endpoint=False); u, v = np.outer(r, np.cos(an)).ravel(), np.outer(r, np.sin(an)).ravel(); x, z = u * PA[0], PZ + v * PA[1]; ys = np.linspace(.66, .95, 200); F_ = np.array([field(K.base, np.stack([x, np.full(len(x), y), z], 1)) for y in ys]); y = ys[np.argmax(F_ > 0, 0)]
    Pg = np.stack([x, y, z], 1); g = grads(K.base, Pg); Pg = Pg - g * field(K.base, Pg)[:, None]; g = grads(K.base, Pg); H_ = cameo(u * ZM, v * ZM + .02)[0]; R_ = np.hypot(u, v); Pg = Pg + g * (.0015 + (.0060 + .0085 * H_) * smooth(1., .90, R_))[:, None]; Pg[:, 0] = x; Pg[:, 2] = z
    f = np.array([q for i in range(nr - 1) for j in range(na) for q in ([i * na + j, (i + 1) * na + j, i * na + (j + 1) % na], [(i + 1) * na + j, (i + 1) * na + (j + 1) % na, i * na + (j + 1) % na])]); ar = np.linalg.norm(np.cross(Pg[f[:, 1]] - Pg[f[:, 0]], Pg[f[:, 2]] - Pg[f[:, 0]]), axis=1); f = f[ar > 1e-9]; a0 = Pg[f[-1]]; f = f if np.cross(a0[1] - a0[0], a0[2] - a0[0])[1] > 0 else f[:, ::-1]; PATCH.append(Pg); K.parts.append(((Pg, f, np.c_[np.zeros(len(Pg)) + 2 * K.T('portrait') + .5, np.zeros(len(Pg))]), 8, 'chest', False))
cameo_mesh()
# ============================================================ brush strokes that have come off the canvas: some still hold on at the hem, some already hang in the air
SM = []; COLS = 7
def loose(p, d, n, L_, w, bone, turn, seed, col, mirror=True, m=13, wave=.12, arch=.16):
    d = unit(V(*d)); n = unit(V(*n) - d * (V(*n) @ d)); s_ = np.cross(n, d); t = np.linspace(0, 1, m); an = turn * (t - .3 * t ** 2) + wave * np.sin(t * 4 + seed) * t; T = d * np.cos(an)[:, None] + s_ * np.sin(an)[:, None]; C = V(*p) + np.r_[np.zeros((1, 3)), np.cumsum(T[:-1], 0)] * L_ / (m - 1) + n * (.10 * L_ * np.sin(2.6 * t + seed * 1.7) * t)[:, None]; S_ = np.cross(n, T); w_ = w * np.interp(t, [0, .12, .6, 1], [.80, 1., 1.02, .90]); M_ = np.cross(T, S_); v = np.stack([C - S_ * w_[:, None], C + M_ * (w_ * arch)[:, None], C + S_ * w_[:, None]], 1).reshape(-1, 3); nn = unit3(np.stack([M_ - S_ * .3, M_, M_ + S_ * .3], 1).reshape(-1, 3)); uv = np.stack([np.tile((col + np.array([.02, .5, .98])) / COLS, m), np.repeat(t * .996 + .002, 3)], 1); f = np.array([z for r in range(m - 1) for k in range(2) for a in [r * 3 + k] for z in ([a, a + 1, a + 3], [a + 1, a + 4, a + 3])]); SM.append((v, nn, uv, f, bone, mirror))
rs = np.random.default_rng(21); K.pair('veil0', 'chest', (.90, .80, .56)); K.pair('veil1', 'chest', (.92, .78, -.40)); MAIN = (0, 1, 0, 2, 1, 0, 1, 5, 0, 1, 2, 0, 3, 1, 0, 4)
for j, (W_, lo_u, hi_u, k_, tw) in enumerate(((K.wings[0], .375, .735, 15, .55), (K.wings[1], .325, .745, 15, -.45))):
    G_, N_ = W_['v'].reshape(77, 17, 3), W_['n'].reshape(77, 17, 3)
    def at_(u, h): a = u * 76; a0 = min(75, int(a)); g = h * 16; g0 = min(15, int(g)); f_ = lambda Q: lerp(lerp(Q[a0, g0], Q[a0 + 1, g0], a - a0), lerp(Q[a0, g0 + 1], Q[a0 + 1, g0 + 1], a - a0), g - g0); return f_(G_), unit(f_(N_))
    for r, (h_, L_, w_) in enumerate(((.93, .27, .040), (.80, .25, .036))):  # an outer row, and an inner one that lies over it on both faces of the wing
        for i, u in enumerate(np.linspace(lo_u, hi_u, k_) + (r * .5 * (hi_u - lo_u) / (k_ - 1))):
            p, n = at_(u, h_); q_, _ = at_(u, 1.); q0, _ = at_(u, .6); d = unit(q_ - q0); ta = np.cross(n, d) * np.sign(np.cross(n, d) @ V(0, 0, 1) + 1e-9); f_ = np.sin(np.pi * (u - lo_u) / (hi_u - lo_u)); d = unit(d + ta * tw * (.5 + .5 * f_)); bn2 = W_['bones'][1] if p[0] > (W_['bones'][2] + W_['bones'][3]) / 2 else W_['bones'][0]; ear_ = 1 + .55 * np.exp(-((u - .43) / .035) ** 2) * (j == 0)
            for sd_ in ((1, -1) if r else (1,)): loose(p + n * (.009 * sd_ if r else .0), d, n * sd_, L_ * ear_ * rs.uniform(.85, 1.2), w_ * rs.uniform(.85, 1.15), bn2, .45 * np.sign(tw) * sd_ * rs.uniform(.6, 1.3), i * 2.3 + j + r, MAIN[(i * 5 + r * 3 + j * 2) % 16])
    for i, (u, o, L_, c_) in enumerate(((.500, .235, .30, 1), (.600, .240, .34, 3), (.690, .225, .26, 0)) if j == 0 else ((.420, .230, .28, 2), (.530, .240, .32, 4), (.640, .225, .26, 1))):  # free strokes that swim round the painting
        p, n = at_(u, 1.); q0, _ = at_(u, .6); d = unit(p - q0); ta = np.cross(n, d) * np.sign(np.cross(n, d) @ V(0, 0, 1) + 1e-9) * np.sign(tw); loose(p + d * o + n * .03 * (-1) ** i - ta * L_ * .5, ta + d * .25, n, L_, .032, f'veil{j}R', -.95 * np.sign(tw), i * 1.9, c_)
# ---- the power: night that runs off the hem of the painting
NS = []
NK = 6
def wisp(p, d, n, L_, w, bone, turn, seed, mirror=True, m=18, tilt=0., wave=.35, col=None):
    """a ribbon of shadow that thins out into smoke; `turn`: how far it curls in the plane whose normal is n"""
    d = unit(V(*d)); n = unit(V(*n) - d * (V(*n) @ d)); s_ = np.cross(n, d); t = np.linspace(0, 1, m); an = turn * t ** 1.8 + wave * np.sin(t * 5.5 + seed) * t; T = d * np.cos(an)[:, None] + s_ * np.sin(an)[:, None]; C = V(*p) + np.r_[np.zeros((1, 3)), np.cumsum(T[:-1], 0)] * L_ / (m - 1) + n * (.05 * L_ * np.sin(4.2 * t + seed * 1.7) * t)[:, None]; S_ = np.cross(n, T); S_ = S_ * np.cos(tilt) + n * np.sin(tilt); w_ = w * np.interp(t, [0, .25, .6, 1], [.55, .95, 1.15, .55]); M_ = np.cross(T, S_); v = np.stack([C - S_ * w_[:, None], C + M_ * (w_ * .28)[:, None], C + S_ * w_[:, None]], 1).reshape(-1, 3); nn = unit3(np.stack([M_ - S_ * .5, M_, M_ + S_ * .5], 1).reshape(-1, 3)); j = len(NS) % 6 if col is None else col; uv = np.stack([np.tile((j + np.array([.03, .5, .97])) / NK, m), np.repeat(t * .996 + .002, 3)], 1); f = np.array([z for r in range(m - 1) for k in range(2) for a in [r * 3 + k] for z in ([a, a + 1, a + 3], [a + 1, a + 4, a + 3])]); NS.append((v, nn, uv, f, bone, mirror))
def ribbon(p, d, n, L_, w, bone, turn, seed, col): d = unit(V(*d)); wisp(V(*p) - d * .10, d, n, L_ * 1.35, w * 1.55, bone, turn * .45, seed, True, tilt=.35 * np.sin(seed * 3), wave=.5); wisp(V(*p) - d * .07 + V(*n) * .02, d + V(*n) * .15, n, L_ * .95, w * 1.2, bone, -turn * .35, seed + 2, True, tilt=-.4, wave=.6)
rn_ = np.random.default_rng(31)
for j, (W_, lo_u, hi_u, k_, tw) in enumerate(((K.wings[0], .385, .725, 9, .75), (K.wings[1], .335, .735, 8, -.6))):
    G_, N_ = W_['v'].reshape(77, 17, 3), W_['n'].reshape(77, 17, 3)
    for i, u in enumerate(np.linspace(lo_u, hi_u, k_)): a_ = int(round(u * 76)); p, q0, n = G_[a_, -1], G_[a_, 9], N_[a_, -1]; d = unit(p - q0); ta = np.cross(n, d) * np.sign(np.cross(n, d) @ V(0, 0, 1) + 1e-9); ribbon(p + d * .02 - n * .012, d + ta * tw, n, rn_.uniform(.46, .62) * (1.35 if j == 0 and i < 2 else 1.), rn_.uniform(.060, .080), W_['bones'][1] if p[0] > .45 else W_['bones'][0], .9 * np.sign(tw) * rn_.uniform(.5, 1.3), i * 1.9 + j, i % 3)
def night(bn, bi, one, S):
    pr = lambda q: q[:-1] + 'L' if q[-1] == 'R' and q[:-1] + 'L' in bi else q; v, n, uv, f, w, gr, o = [], [], [], [], [], [], 0
    for a, b_, c_, d, q, m in NS:
        for k in range(2 if m else 1): e_ = V(-1, 1, 1) if k else 1.; gr.append((sum(len(z) for z in f), sum(len(z) for z in f) + len(d))); v.append(a * e_); n.append(b_ * e_); uv.append(c_); f.append((d[:, ::-1] if k else d) + o); w.append(one(len(a), pr(q) if k else q) if isinstance(q, str) else (lambda g: one(len(a), q[0]) * (1 - g) + one(len(a), q[1]) * g)(smooth(q[2], q[3], c_[:, 1])[:, None].astype(np.float32))); o += len(a)
    cw = S // 4; Wd = cw * NK; y, x = np.mgrid[0:S, 0:Wd]; j = x // cw; u = (x % cw + .5) / cw * 2 - 1; t = (y + .5) / S; P3 = np.stack([u * 1.4 + j * 7.1 + .5 * np.sin(t * 6 + j), t * 3.2, j * 3.3 + t * .6], -1).reshape(-1, 3); n1 = noise3(P3, 1.3, 4).reshape(S, Wd); n2 = noise3(np.stack([u * 5 + j * 5.3 + .9 * np.sin(t * 7 + j * 2), t * 2.4, j * 1.7 + 0 * t], -1).reshape(-1, 3), 1., 3).reshape(S, Wd)
    ed = smooth(1.0, .45, np.abs(u + .35 * (n1 - .5))); a = ed * smooth(.0, .10, t) * smooth(1.02, .45, t + .30 * (n1 - .5)); a = a * (1 - smooth(.25, .85, t) * smooth(.62, .38, n2) * .95); a = np.clip(a * .92, 0, 1); a[:, :] *= (np.abs(u) < .97); c = ramp(['#06050f', '#100c30', '#2c2374', '#7f66d4', '#d8c4f4'], np.clip(t * 1.05 + .5 * (n2 - .5), 0, 1).ravel()).reshape(S, Wd, 3); em = c * (.06 + .42 * smooth(.3, 1., t))[..., None]
    im = lambda q: Image.fromarray((srgb(q.clip(0, 1)) * 255 + .5).astype(np.uint8)); return dict(name='night', v=np.vstack(v), n=np.vstack(n), uv=np.vstack(uv), f=np.vstack(f), w=np.vstack(w), color=Image.fromarray(np.dstack([np.asarray(im(c)), (a * 255 + .5).astype(np.uint8)]), 'RGBA'), emit=im(em), rough=.95, double=True, blend=True, groups=gr)
def owlshade(bn, bi, one, S):
    """its shadow on the ground, for the picture (bone perch): the great owl of the painting with its wings spread, and it looks up with two half-open moons"""
    from PIL import ImageDraw
    from scipy.ndimage import gaussian_filter
    Z = 768; gy, gx = np.mgrid[0:Z, 0:Z]; x, y = (gx + .5) / Z * 3. - 1.5, (gy + .5) / Z * 2.6 - 1.2; im = Image.new('L', (Z, Z), 0); dr = ImageDraw.Draw(im); q_ = lambda P_: [((a + 1.5) / 3. * Z, (b_ + 1.2) / 2.6 * Z) for a, b_ in P_]; el = lambda a, b_, r1, r2: [(a + r1 * np.cos(z), b_ + r2 * np.sin(z)) for z in np.linspace(0, 6.283, 60)]
    dr.polygon(q_(el(0, -.10, .37, .68)), fill=255); dr.polygon(q_(el(0, .58, .40, .36)), fill=255); dr.polygon(q_([(-.20, -.60), (.20, -.60), (.30, -1.08), (.10, -1.02), (0, -1.12), (-.10, -1.02), (-.30, -1.08)]), fill=255)
    for s_ in (1, -1):
        dr.polygon(q_([(s_ * a, b_) for a, b_ in catmull(np.array([(.12, .86, 0), (.24, 1.00, 0), (.44, 1.22, 0), (.40, .98, 0), (.385, .70, 0)]), 30)[:, :2]]), fill=255); dr.polygon(q_([(s_ * a, b_) for a, b_ in catmull(np.array([(.20, .30, 0), (.50, .50, 0), (.85, .56, 0), (1.10, .40, 0), (1.05, .10, 0), (.70, -.10, 0), (.30, -.30, 0)]), 60)[:, :2]]), fill=255)
        for i, a_ in enumerate(np.radians([38, 22, 6, -10, -27, -45, -62])): b0 = np.array([.88 - .075 * i, .36 - .035 * i]); L_ = (.52, .56, .57, .55, .52, .50, .48)[i]; d_ = np.array([np.cos(a_), np.sin(a_)]); o_ = np.array([-d_[1], d_[0]]); t = np.linspace(0, 1, 16); w_ = .092 * np.interp(t, [0, .5, .85, 1], [.8, 1, .75, .05]); C = b0 + d_ * (t * L_)[:, None] - np.array([0, 1.]) * (.06 * t ** 2)[:, None]; dr.polygon(q_([tuple(z * np.array([s_, 1])) for z in np.vstack([C + o_ * w_[:, None], (C - o_ * w_[:, None])[::-1]])]), fill=255)
    A = np.asarray(im, float) / 255; far = smooth(-.6, 1.2, y); a = gaussian_filter(A, 2.2) * (1 - far) + gaussian_filter(A, 7) * far; soft = gaussian_filter(A, 12); n1 = noise3(np.stack([x * 5, y * 5, 0 * x], -1).reshape(-1, 3), 1., 4).reshape(Z, Z) - .5; edge = np.exp(-((a - .5) / .22) ** 2)
    c = np.ones((Z, Z, 3)) * X('#080618'); c = mix(c, X('#4a3aa0'), edge * .55); em = c * (edge * .10)[..., None]; al = a * .86 * (1 + .12 * n1)
    for s_ in (1, -1): ex, ey = (x - s_ * .175), (y - .60) / 1.25; rr = np.hypot(ex, ey); disc = smooth(.133, .125, rr); lid_ = ey - (.040 - 2.6 * ex ** 2 - .16 * s_ * ex); op = disc * smooth(.007, -.007, lid_); hal = np.exp(-(np.maximum(rr - .13, 0) / .075) ** 1.4) * (1 - disc); cr_ = noise3(np.stack([x * 16, y * 13, 0 * x + 3], -1).reshape(-1, 3), 1., 3).reshape(Z, Z) - .5; mc = ramp(['#cbb48e', '#f4e2b8', '#fffaea'], np.clip(.75 + 1.3 * cr_, 0, 1).ravel()).reshape(Z, Z, 3); c = mix(c, X('#6a5cc8'), hal * .55); c = mix(c, X('#2c2660'), disc); c = mix(c, mc, op); em = mix(em, mc * .95, op) + X('#7a6cf0') * (hal * a * .20)[..., None]; al = np.maximum(al, disc * .97)
    u_ = unit(V(-.36, 0, -1.)); s_ = V(-u_[2], 0, u_[0]); vv, uv = [], []
    for i in range(5):
        for k in range(5): p, q = k / 4, i / 4; vv.append(V(0, YG, .12) + s_ * (p * 3. - 1.5) * 1.02 + u_ * (q * 2.6 - 1.2) * 1.30); uv.append((p, q))
    f = np.array([z for i in range(4) for k in range(4) for z in ([i * 5 + k, (i + 1) * 5 + k, i * 5 + k + 1], [i * 5 + k + 1, (i + 1) * 5 + k, (i + 1) * 5 + k + 1])]); vv = np.array(vv); f = f if np.cross(vv[f[0, 1]] - vv[f[0, 0]], vv[f[0, 2]] - vv[f[0, 0]])[1] > 0 else f[:, ::-1]
    im = lambda q: Image.fromarray((srgb(q.clip(0, 1)) * 255 + .5).astype(np.uint8)); return dict(name='owlshade', v=vv, n=np.tile(V(0, 1., 0), (len(vv), 1)), uv=np.array(uv), f=f, w=one(len(vv), 'perch'), color=Image.fromarray(np.dstack([np.asarray(im(c)), (al.clip(0, 1) * 255 + .5).astype(np.uint8)]), 'RGBA'), emit=im(em), rough=1., double=True, blend=True, groups=[(0, len(f))])
b.bone('perch', 'root', V(0, 0, 0)); YG = -.50  # the ground under the hovering moth, in rest coordinates
def strokes(bn, bi, one, S):
    pr = lambda q: q[:-1] + 'L' if q[-1] == 'R' and q[:-1] + 'L' in bi else q; v, n, uv, f, w, gr, o = [], [], [], [], [], [], 0
    for a, b_, c_, d, q, m in SM:
        for k in range(2 if m else 1): e_ = V(-1, 1, 1) if k else 1.; gr.append((sum(len(z) for z in f), sum(len(z) for z in f) + len(d))); v.append(a * e_); n.append(b_ * e_); uv.append(c_); f.append((d[:, ::-1] if k else d) + o); w.append(one(len(a), pr(q) if k else q)); o += len(a)
    cw = S // 4; Wd = cw * COLS; y, x = np.mgrid[0:S, 0:Wd]; j = x // cw; u = (x % cw + .5) / cw * 2 - 1; t = (y + .5) / S; r = np.random.default_rng(3); br = r.random((COLS, cw)); br = np.stack([np.convolve(q, k_ := np.array([.2, .6, .2]), 'same') for q in br]); lo = np.stack([np.interp(np.arange(cw), np.linspace(0, cw, 7), r.random(7)) for _ in range(COLS)]); B_ = br[j, x % cw]; L_ = lo[j, x % cw]; n1 = noise3(np.stack([u * 7 + j * 9.1, t * 2.4, j * 3.3 + 0 * t], -1).reshape(-1, 3), 1., 3).reshape(S, Wd)
    end = .40 + .34 * B_ + .30 * L_; al = smooth(1.0, .90, np.abs(u) + .10 * (n1 - .5) + .06 * (B_ - .5)) * smooth(0, .035, t - .05 * B_) * smooth(end + .10, end - .08, t + .25 * (n1 - .5)); base = X
    pal_ = [('#4a3478', '#7a68b4', '#a79ad0'), ('#7f74ac', '#aea6cc', '#d6cfe2'), ('#7a3a5e', '#b0647c', '#dba0a0'), ('#a8443e', '#e07f5c', '#ffc08a'), ('#c9977a', '#f0d2a6', '#fff0cc'), ('#2a1a44', '#4a3470', '#6a549a'), ('#ff9a4a', '#ffd488', '#fff6d6')]; c = np.zeros((S, Wd, 3)); g_ = np.array([.06, .06, .08, .30, .24, .05, .95])[j]
    for i in range(COLS): z = j == i; c[z] = ramp(list(pal_[i]), np.clip(.5 + .9 * (B_[z] - .5) + .5 * (n1[z] - .5) + .25 * (np.abs(u[z]) > .8), 0, 1))
    nt = smooth(.42, .92, t + .30 * (n1 - .5)) * (j < 6) * np.array([1., .8, .9, .55, .45, 1., 0.])[j]; c = mix(c, X('#0b0822'), nt); g_ = g_ * (1 - nt)
    im = lambda q: Image.fromarray((srgb(q.clip(0, 1)) * 255 + .5).astype(np.uint8)); return dict(name='strokes', v=np.vstack(v), n=np.vstack(n), uv=np.vstack(uv), f=np.vstack(f), w=np.vstack(w), color=Image.fromarray(np.dstack([np.asarray(im(c)), (al.clip(0, 1) * 255 + .5).astype(np.uint8)]), 'RGBA'), emit=im(c * g_[..., None]), rough=.6, double=True, blend=True, groups=gr)
def fitted(fn, n=52, thr=.07):
    """a floor picture cut to its own outline: a see-through sheet hides the soft shadow of the studio under it, so nothing may lie where the picture is empty"""
    def g(*a):
        out = []; res = fn(*a)
        for d in (res if isinstance(res, list) else [res]):
            A = np.asarray(d['color'])[..., 3] / 255.; M = np.linalg.lstsq(np.c_[d['uv'], np.ones(len(d['uv']))], d['v'], rcond=None)[0]; S = len(A); k = lambda i: int(i * S / n); on = np.array([[A[k(i):k(i + 1) + 1, k(j):k(j + 1) + 1].max() > thr for j in range(n)] for i in range(n)]); gx, gy = np.meshgrid(np.linspace(0, 1, n + 1), np.linspace(0, 1, n + 1)); uv = np.c_[gx.ravel(), gy.ravel()]; v = np.c_[uv, np.ones(len(uv))] @ M
            f = np.array([t for i in range(n) for j in range(n) if on[i, j] for o in [i * (n + 1) + j] for t in ([o, o + 1, o + n + 1], [o + 1, o + n + 2, o + n + 1])]); a0 = v[f[0]]; f = f if np.cross(a0[1] - a0[0], a0[2] - a0[0])[1] > 0 else f[:, ::-1]; use = np.unique(f); ix = np.full(len(v), -1); ix[use] = np.arange(len(use)); f = ix[f]
            out.append({**d, 'v': v[use], 'uv': uv[use], 'n': np.tile(d['n'][:1], (len(use), 1)), 'w': np.tile(d['w'][:1], (len(use), 1)), 'f': f, 'groups': [(0, len(f))]})
        return out if isinstance(res, list) else out[0]
    return g
K.extra = [strokes, night]; _wg = kit.write_glb
def write_glb(path, bones, parts, quality=90):
    bn = [q[0] for q in bones]; bi = {q: i for i, q in enumerate(bn)}; one = lambda m, q: np.tile(np.eye(len(bn), dtype=np.float32)[bi[q]], (m, 1)); _wg(path, bones, parts + [g(bn, bi, one, 512) for g in K.extra], quality); d = open(path, 'rb').read(); l = struct.unpack('<I', d[12:16])[0]; j = json.loads(d[20:20 + l])
    for m in j['materials']:
        if m['name'] in ('strokes', 'night', 'owlshade'): m['alphaMode'] = 'BLEND'; m.pop('alphaCutoff', None)
        if m['name'].startswith('eye'): m['pbrMetallicRoughness']['roughnessFactor'] = .85
    j = json.dumps(j).encode(); j += b' ' * (-len(j) % 4); r = d[20 + l:]; open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 20 + len(j) + len(r)) + struct.pack('<II', len(j), 0x4E4F534A) + j + r)
kit.write_glb = write_glb
# ============================================================ the coat under the fur
cresc = K.m_head('#9a5a70', (.182, -.002, .150), (.160, .154, .16), .12); mask = K.m_head('#341430', (.178, .034, .150), (.152, .148, .16), .10); muz = K.m_head('#a8606a', (0, -.08, .25), (.10, .09, .08), .5); lz = lambda A_, P: smooth(.50, .40, A_[:, 1]) * smooth(.06, .10, A_[:, 0]) * (P[:, 2] > -.45); legs_ = lambda A_, N, q, P: (lz(A_, P) * .85, '#3a1c3e', 0.); rings_ = lambda A_, N, q, P: (lz(A_, P) * smooth(.30, .26, A_[:, 1]) * smooth(.35, .6, np.sin(A_[:, 1] * 2 * np.pi / .062)) * .8, '#e8c8a8', 0.)
def bands(A_, N, q, P):
    """Velvet rings of the abdomen: umber, dusk, then a pale crescent that is widest on the back."""
    z = P[:, 2]; e_ = np.array(SEG); i = np.clip(np.searchsorted(-e_, -z), 0, len(e_) - 1); f0 = np.r_[-.10, e_[:-1]][i]; s_ = np.clip((f0 - z) / (f0 - e_[i]), 0, 1); a = np.arctan2(A_[:, 0], P[:, 1] - np.interp(-z, -AX_[:, 2], AX_[:, 1])); on = smooth(-.10, -.13, z) * smooth(-.80, -.76, z); w = .20 * smooth(1.25, .15, a); c = mix(X('#74304a') * np.ones((len(z), 1)), X('#5a4688'), smooth(.25, .60, s_) * smooth(1.9, 1.2, a)); c = mix(c, X('#2a1034'), smooth(.10, .0, s_) * .7 + smooth(.14, .02, np.abs(s_ - (.94 - w))) * smooth(1.4, 1.1, a) * .6); c = mix(c, X('#f4dcb8'), smooth(.97 - w, 1. - w, s_) * smooth(1.25, 1.0, a)); return on, c, 0.
palp_ = lambda A_, N, q, P: (smooth(.17, .24, q[:, 2]) * smooth(.14, .11, np.abs(q[:, 0])), '#c48478', 0.)
K.coat('#5e2a40', '#4a2440', '#9a5860', 'fur', .026, .9, tone=.2, gap=.35, rough=.78, mouthc='#2a0e1e', marks=[bands, legs_, rings_, palp_], sizef=lambda q: np.where(np.linalg.norm((q - K.hc) / H, axis=1) < .36, .012, .022))
# ============================================================ pose: hovering upright
def Rm(p, y, r): cx, sx, cy, sy, cz, sz = np.cos(p), np.sin(p), np.cos(y), np.sin(y), np.cos(r), np.sin(r); return np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1.]]) @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]) @ np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
def eul(R): y = np.arcsin(np.clip(-R[2, 0], -1, 1)); return [float(np.arctan2(R[2, 1], R[2, 2])), float(y), float(np.arctan2(R[1, 0], R[0, 0]))]
par = {q[0]: q[1] for q in b.bones}; at = {q[0]: V(*q[2]) for q in b.bones}
def world(n): return np.eye(3) if n is None else Rm(*K.pose.get(n, [0, 0, 0])) @ world(par[n])
def minrot(u, v): u, v = unit(u), unit(v); c_ = np.cross(u, v); s_ = np.linalg.norm(c_); c0 = u @ v; k_ = np.array([[0, -c_[2], c_[1]], [c_[2], 0, -c_[0]], [-c_[1], c_[0], 0]]); return np.eye(3) + k_ + k_ @ k_ * ((1 - c0) / max(s_ ** 2, 1e-12))
def turn(n, tip, d):
    """Turn bone n so that the line from it to `tip` (rest coordinates) looks along d, given in the frame of the posed chest."""
    Rp = world(par[n]); K.pose[n] = eul(minrot(Rp @ (V(*tip) - at[n]), world('chest') @ V(*d)))
K.pose = dict(chest=[-.70, .06, 0], head=[.66, .16, .03], tail0=[.06, 0, 0], tail1=[.10, 0, 0], tail2=[.12, 0, 0], waR=[-.46, -.10, .05], waL=[-.46, -.02, -.05], vaR=[-.46, -.10, .05], vaL=[-.46, -.02, -.05], earR=[.05, 0, 0], earL=[-.03, 0, .04])
TIP = [(.180, .060, .345), (.420, .050, .080), (.330, .050, -.400)]; WAY = [((.42, -.50, -.62), (-.34, -.62, .70), (-.62, -.10, .40)), ((.66, -.62, -.20), (-.05, -.80, -.50), (.20, -.55, -.75)), ((.52, -.35, -.75), (-.05, -.45, -.88), (.10, -.25, -.95))]
WC = world('chest').T; WAY[0] = [WC @ unit(V(*d)) for d in ((.62, -.74, .26), (-.10, -.62, .78), (-.52, .22, .82))]; WAY[1] = (WAY[1][0], WAY[1][1], (.05, -.70, -.70))
for l in range(3):
    for sd, M_ in (('R', V(1, 1, 1)), ('L', V(-1, 1, 1))):
        for c_, nx_, w_ in zip('abc', 'bcd', WAY[l]): t_ = at[f'l{l}{nx_}{sd}'] if nx_ != 'd' else V(*TIP[l]) * M_; turn(f'l{l}{c_}{sd}', t_, V(*w_) * M_)
def posed(n): return at[n] if par[n] is None else posed(par[n]) + world(par[n]) @ (at[n] - at[par[n]])
tp = [posed(f'l0c{sd}') + world(f'l0c{sd}') @ (V(*TIP[0]) * M_ - at[f'l0c{sd}']) for sd, M_ in (('R', V(1, 1, 1)), ('L', V(-1, 1, 1)))]; mid_ = (tp[0] + tp[1]) / 2 + V(0, .018, .012); vr = at['chest'] + world('chest').T @ (mid_ - posed('chest')); b.bone('veil2', 'chest', vr); TW = lambda d: world('chest').T @ V(*d)
print('hands', np.round(tp, 3).tolist())
for k_, (o_, d_, L_, w_, tn) in enumerate((((-.060, -.020, 0), (.9, .30, .1), .135, .0165, -1.5), ((-.030, .012, .006), (.8, .55, .0), .080, .0085, -1.9))): loose(vr + TW(o_), TW(d_), TW((0, .15, 1)), L_, w_, 'veil2', tn, 1. + k_, 6, False, wave=.0)
# ============================================================ magic for the game: the loose strokes flow and let go of small flakes of paint
from wonder import wonder
_sm = cKDTree(np.vstack([q[0] for q in SM + NS])); _st = np.concatenate([q[2][:, 1] for q in SM + NS])
def stk_(a, b_, k=1.):
    def f(A_, N, q, P): d, i = _sm.query(A_); return k * (d < .003) * smooth(a, b_, _st[i]), '#000000', 0.
    return f
wonder(K, shed=[stk_(.4, .8)], into='smoke', flow=[stk_(.1, .9, .7)], trace='dust', colors=['#3a1a34', '#b0647c', '#ffd9a0'], power='chest', reach=.34)
if __name__ == '__main__': K.save(tris=26000)
