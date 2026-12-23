"""EARTH 3. PANGODA, the Rolling Roof. A roof that came alive and took the shape of a pangolin. For nine nights it lay on a little house with a family of mice
inside, and it has kept the house: its body is a paper lantern, and the coat is five tiers of carved green stone that hang in the air round it.
Power: the two great digging picks of black stone with amber light in their cracks. When they come down the ground opens like a termite hill and earth, boulders
and tiles lose their weight and hang round it (attack: Mound Breaker). Even at rest the floor under its feet is broken and pebbles rise out of the light.
Warm light shines out between them; there is a row of tiny windows under every eave; the shadows of the mice move on its belly.
Outline: a tower of upswept roofs, widest at the ground, with a shy long face looking out from under the smallest one. The tail is the stairway down, step by
step, and its end is still rolled up like a carpet: the spiked wheel it becomes when it rolls. Nine loose tiles, one for each night, circle it: the ring.
Eyes: two lanterns, the pupil is a dark room with one small flame in it. Earth: everything is heavy: stone tiles with broken edges and moss, clods of soil, boulders.
Motif: the upturned tile in three sizes (roofs, steps, loose tiles). 60 deep green stone / 25 amber light / 15 soil, moss and pale celadon face."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import hero, earthkit as ek
from eyes import alive
from plans import *
GLOW = '#ffb23e'; DR = bool(os.environ.get('DRAFT')); QK = float(os.environ.get('QK', 0)); X = hexc
STONE = []
def abx(P): return np.c_[np.abs(P[:, 0]), P[:, 1:]]
def lamp_eye(x, y, shape, lash='#06201c', edge=.07, **_):
    """A lantern for an eye: ribbed amber paper round a dark room, and in the room one small flame."""
    n = x.shape; d = poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2]).reshape(n); ix, iy, R_ = .02, -.02, .80; r = np.hypot(x - ix, y - iy) / R_; u = (y - iy) / R_
    I = mix(mix(X('#b8400a'), X('#ff9a22'), smooth(.85, .05, u)), X('#ffe28a'), smooth(.15, -.85, u)); rb = np.abs(((u * 4.6 + .5) % 1) - .5) * 2; I = I * (1 - .30 * smooth(.80, 1., rb) * smooth(.4, .55, r))[..., None]; I = I * (1 - .55 * smooth(.78, 1.04, r))[..., None]
    c = mix(X('#0c2f2a'), I, smooth(1.06, .98, r)); g = smooth(1.05, .9, r); pu = smooth(1.05, .93, np.hypot((x - ix) / (.43 * R_), (y - iy) / (.52 * R_))); c = mix(c, X('#160a08'), pu); g = g * (1 - pu)
    fx, fy = (x - ix) / R_, (y - iy) / R_ + .17; w = .125 * np.sin(np.pi * np.clip((fy + .16) / .46, 0, 1) ** .62) + 1e-3; fl = smooth(1.15, .75, np.abs(fx - .03 * np.sin(fy * 9)) / w) * (fy > -.16) * (fy < .30); ha = np.exp(-(fx / .20) ** 2 - ((fy - .02) / .24) ** 2) * pu; c = mix(c, X('#d9560e'), ha * .75); c = mix(c, X('#fff2b0'), fl); e = c * (g * .62 + fl * 1.2 + ha * .35)[..., None]
    sh = smooth(-.34, .0, d) * smooth(-.05, .35, y); c = c * (1 - .12 * sh)[..., None]; e = e * (1 - .6 * sh)[..., None];
    inn = smooth(.012, -.012, d + .02); c = mix(np.broadcast_to(X(lash), c.shape), c, inn); e = e * inn[..., None]; up = edge * (.55 + .85 * smooth(-.25, .25, y)); return np.dstack([c, smooth(.012, -.012, d - up)]), e
hero.eye_paint = lambda x, y, shape, **k: alive(*lamp_eye(x, y, shape, **k), x, y, iris=(0.02, -0.03, 0.72), pupil=(0.46, 0.55), calm=1, edge=0.07)
class Roof(Beast):
    def drop(s, A, q, d):
        """Same as the library one, but all rays in one go."""
        t = np.linspace(.16, -.16, 220) * s.H; q = np.asarray(q, float); f = field(A, (q[:, None] + d * t[None, :, None]).reshape(-1, 3)).reshape(len(q), -1) < 0; i = np.argmax(f, 1); return q + d * np.where(f.any(1), t[i], 0.)[:, None]
    def _pal(s, p, t, x, P, N, wob=0.):
        """Heavy green stone: pale veins, a carved border and rib, chipped edges that show the raw stone, moss where rain would lie, amber light in a few cracks."""
        if not p.get('tile'): return super()._pal(p, t, x, P, N, wob)
        e = np.maximum(t, .50 * t + .56 * x ** 2.4); w = noise3(P, 7., 3) - .5; g = noise3(P, 42., 3) - .5; c = ramp(p['c'], np.clip(.12 + .62 * e + .60 * w + .34 * g, 0, 1)); vn = np.exp(-((noise3(P * V(1, .6, 1) + 9, 5., 4) - .5) / .010) ** 2); c = mix(c, X('#a5d8ac'), vn * .42)
        gr = np.exp(-((e - .775) / .026) ** 2); rb = np.exp(-(x / .085) ** 2) * smooth(.18, .32, t) * smooth(.74, .66, t); c = c * (1 - .58 * np.maximum(gr, .75 * rb))[:, None]; h = .0030 * g - .0034 * gr - .0024 * rb
        ch = smooth(.89, .97, e + .20 * (noise3(P, 26., 2) - .5)); c = mix(c, ramp(['#4f7a5c', '#8fb08a', '#d3dcb4'], np.clip(.5 + 1.3 * g, 0, 1)), ch * .80); h = h - .0016 * ch; c = c * (1 - .62 * smooth(.36, .10, t))[:, None]
        m = smooth(.44, .60, .42 * N[:, 1] + 1.15 * (noise3(P + 3, 6.5, 3) - .5) + .12 * smooth(.8, .3, t)) * smooth(.12, .3, t); c = mix(c, ramp(ek.MOSS, np.clip(.42 + 1.2 * g + .5 * w, 0, 1)), m * .92); h = h + m * (.003 + .008 * g)
        l, _, _ = cracks(P, .070, 5, .5, .05); l = l * smooth(.52, .66, noise3(P + 5, 4., 2)) * (1 - m); c = mix(c, X('#ffb23c'), l); return c, h - .002 * l, np.full(len(t), .70) + .2 * m, X('#ff9a24') * (l * 1.0)[:, None]
    def _hard(s, k, P, sv, N, ed):
        if k != 7: return super()._hard(k, P, sv, N, ed)
        n = len(P); c, h, r, e = np.zeros((n, 3)), np.zeros(n), np.full(n, .7), np.zeros((n, 3)); i = np.round(sv).astype(int); o = np.argsort(i, kind='stable'); ct = np.r_[0, np.nonzero(np.diff(i[o]))[0] + 1, n]
        for a, z in zip(ct[:-1], ct[1:]):
            if z > a: q = o[a:z]; c[q], h[q], r[q], e[q] = STONE[i[q[0]]](P[q], N[q])
        return c, h, r, e
    def _skin(s, P, N):
        """Pale glaze on face and hands, a lantern for a body, a cord of light for a tail."""
        c, h, r, e = super()._skin(P, N); A = abx(P); q = hq(P); n1 = noise3(A, 30., 2) - .5; c = c * (1 + .10 * n1)[:, None]; r = r * 0 + .42
        l, i, _ = cracks(A, .020, 7, .4, .05); hd = smooth(-.10, .02, q[:, 2]) * (A[:, 1] > .90); c = c * (1 - .07 * l * hd - .13 * l * (1 - hd) + .10 * (i - .5) * (1 - hd))[:, None]
        ck = hd * smooth(.44, .30, q[:, 2]) * smooth(1.0, 1.35, np.linalg.norm((q - V(*EO)) / V(.135, .125, .135), axis=1)) * smooth(-.36, -.24, q[:, 1]); l2, i2, d2 = cracks(A * V(1., 1.25, .85), .0165, 11, .22, .13); dm = smooth(.02, .55, d2)      # fine stone scales on the cheek, each with its own shade, a few with gold in the seam
        sc = mix(X('#8fcdb0'), X('#f4fbe6'), np.clip(.25 + .75 * i2, 0, 1)); c = mix(c, c * .55 + sc * .45, ck * .85); c = c * (1 + ck * (.10 * dm - .06))[:, None]; c = mix(c, X('#5fa98c'), l2 * ck * .62); gs = l2 * ck * smooth(.60, .72, noise3(A, 11., 2)); c = mix(c, X('#ffb84a'), gs * .9); e = e + X('#ff9a2e') * (gs * .35)[:, None]; h = h + ck * .0021 * dm; r = r + ck * .12
        # lids: the same stone scales, matt, dark at the lash and paler with every row, until single green scales lie between the pale ones; three folds above the eye
        xa = unit(np.cross(V(0, 1, 0), ED)); ya = np.cross(ED, xa); w_ = q - V(*EO); lu, lv = w_ @ xa, w_ @ ya; dd = np.hypot(lu / .128, (lv - .010) / .118); l3, i3, d3 = cracks(A * V(1., 1.45, .9), .0125, 19, .20, .14); dl = smooth(.02, .55, d3); near = np.linalg.norm(w_ / V(.150, .140, .150), axis=1); far_ = near + .62 * (i3 - .5) + .30 * (noise3(A, 14., 2) - .5); ld = hd * smooth(1.60, 1.20, far_); tn = smooth(.75, 1.70, near)
        fo = sum(k_ * np.exp(-((dd - t_ - .05 * np.sin(lu * 40 + t_ * 9)) / .038) ** 2) for t_, k_ in ((1.06, 1.), (1.27, .85), (1.49, .55))) * smooth(-.010, .055, lv) * hd; lc = mix(mix(X('#0d463a'), X('#1f7a62'), i3), mix(X('#4fae8c'), X('#a8dcbc'), i3), tn); c = mix(c, lc * (.78 + .30 * dl)[:, None], ld * .92); c = mix(c, X('#0a3329'), np.clip(l3 * ld * (.55 - .30 * tn) + fo * .60, 0, .85)); h = h + ld * .0018 * dl - .0052 * fo; r = np.maximum(r, lerp(.42, .92, np.maximum(ld, hd * smooth(2.0, 1.4, near))))
        cl, hl, el = lantern(P, A, N); m = smooth(.012, .004, field(CORE, P)) * smooth(-.30, -.24, A[:, 2]) * (1 - smooth(.90, .935, A[:, 1])); c = mix(c, cl, m); h = h * (1 - m) + hl * m; e = e * (1 - m)[:, None] + el * m[:, None]
        t = smooth(-.235, -.30, A[:, 2]) * (A[:, 1] < .62); rb = np.abs(((A[:, 2] / .030 + .15 * A[:, 0]) % 1) - .5) * 2; ct = mix(X('#ffc65a'), X('#d8661a'), smooth(.0, 1.1, -N[:, 1] + .4 * smooth(.6, 1., rb))); roll = smooth(-1.44, -1.52, A[:, 2]); lo = np.maximum(smooth(.10, -.35, N[:, 1]), roll); ct = mix(ct, X('#0b3d34'), lo); c = mix(c, ct, t); e = e * (1 - t)[:, None] + ct * (t * (1 - lo) * (.75 - .45 * smooth(.6, 1., rb)) * (1 - roll))[:, None]; h = h + t * .003 * (1 - rb)
        dn = np.linalg.norm((q - V(*NOS)) / V(.018, .013, .020), axis=1); c = c * lerp(.15, 1., smooth(.8, 1.25, dn))[:, None]
        dy = (P[:, 1] - s.my(P)) / s.H; on = smooth(MZ[0], MZ[0] + .03, q[:, 2]) * smooth(MZ[1] + .02, MZ[1], q[:, 2]); ln = np.exp(-(dy / .0060) ** 2) * on; lp = np.exp(-((dy + .016) / .010) ** 2) * on; c = mix(c, X('#e8a070'), lp * .5); c = mix(c, X('#123530'), ln * .92); h = h - .003 * ln + .0012 * lp
        return c, h, r, e
K = Roof('earth_03'); b = K.b; B = b.bone; K.shade = (.45, .62, .56); K.alive = .30
# ================================================================ the plan
H = K.H = .76; K.S, K.L, K.G, K.leg = .8, .3, .2, .3; K.hc = V(0, 1.105, .215); h = K.h; hq = lambda P: (abx(P) - K.hc) / H; N = [V(0, .895, .045), V(0, .985, .115)]; K.nk = N; K.nb = N[0]; NT = 9
T = K.tail = [V(0, .400, -.215), V(0, .355, -.40), V(0, .285, -.60), V(0, .222, -.80), V(0, .164, -1.00), V(0, .112, -1.20), V(0, .072, -1.38), V(0, .054, -1.54), V(0, .054, -1.66)]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .30, -.05]); B('spine', 'hips', [0, .48, -.05]); B('chest', 'spine', [0, .70, -.01]); B('neck', 'chest', N[0]); B('head', 'neck', h(0, -.08, -.10)); B('jaw', 'head', h(0, -.10, .04)); p = 'hips'
for i in range(NT): p = B(f'tail{i}', p, T[i])
F_ = [V(.128, .800, .055), V(.270, .715, .110), V(.325, .792, .255), V(.338, .820, .312)]; R_ = [V(.105, .24, .02), V(.165, .165, .115), V(.150, .075, .080), V(.150, .040, .115)]; K.fr, K.bk = F_, R_
for q, c in ((-1, 'L'), (1, 'R')):
    m = V(q, 1, 1)
    for i, z in enumerate('abc'): B('f' + z + c, 'chest' if i == 0 else 'f' + 'abc'[i - 1] + c, F_[i] * m)
    for i, z in enumerate('abc'): B('b' + z + c, 'hips' if i == 0 else 'b' + 'abc'[i - 1] + c, R_[i] * m)
# ================================================================ the lantern: one soft barrel, narrower to the top
b.ell('hips', [0, .305, -.045], [.224, .195, .208], .08); b.ell('spine', [0, .490, -.040], [.236, .215, .216], .09); b.ell('chest', [0, .730, .000], [.176, .180, .166], .09); b.chain(['neck', 'neck', 'neck'], [V(0, .84, .025), N[0], N[1], h(0, -.05, -.08)], [.118, .098, .090, .092], .06); K.freeze(); CORE = K.base
RT = [.090, .070, .056, .046, .038, .032, .029, .028, .028]
b.cap('hips', V(0, .37, -.14), T[0], .125, RT[0], .06)
for i in range(NT - 1): b.cap(f'tail{i}', T[i], T[i + 1], RT[i], RT[i + 1], .04)
# the end of the tail is still rolled up
SC = V(0, .226, T[-1][2]); spiral = lambda a: SC + V(0, -np.cos(a), -np.sin(a)) * (.172 - .0132 * a); SA = np.linspace(0, 9.8, 40)
for i in range(39): b.cap(f'tail{NT - 1}', spiral(SA[i]), spiral(SA[i + 1]), lerp(.030, .012, SA[i] / 9.8), lerp(.030, .012, SA[i + 1] / 9.8), .012 if i < 2 else .002)
# ================================================================ head: a drop that ends in a thin bent nose, large eyes, nothing hard
c_, e_ = K._c, K._e
e_('head', (0, .020, -.030), (.185, .178, .205), .05); e_('head', (.082, -.045, .070), (.098, .092, .120), .06); SN = [(0, -.005, .10), (0, -.030, .23), (0, -.068, .35), (0, -.118, .455)]
for i, (r0, r1) in enumerate(((.128, .092), (.092, .064), (.064, .043))): c_('head', SN[i], SN[i + 1], r0, r1, .05)
e_('head', (0, -.128, .480), (.041, .034, .032), .014); b.chain('jaw', [h(0, -.105, .04), h(0, -.118, .22)], [.066 * H, .044 * H], .05 * H); c_('jaw', (0, -.118, .22), (0, -.156, .410), .041, .022, .005)
MZ = (.265, .430); K.my = lambda P: K.hc[1] + H * np.interp((P[:, 2] - K.hc[2]) / H, [.10, .265, .33, .43, .50], [-.075, -.083, -.100, -.135, -.155]); K.nz = .46; NOS = (.021, -.121, .505); K.freeze()
ED = unit(V(.74, .10, .66)); p, n = K.hit(h(0, .030, .150), ED, .5); EO = (p - K.hc) / H; print('eye', EO.round(3), n.round(2)); b.cut('head', h(*(EO + ED * .016)), V(.115, .030, .110) * H, .036 * H, align(ED)); b.ell('head', h(*(EO - ED * .050)), V(.118, .054, .112) * H, .014 * H, align(ED)); K.freeze()
EYES['lamp'] = [(-1.02, .02), (-.70, .30), (-.10, .40), (.52, .34), (1.00, .02), (.82, -.40), (.34, -.76), (-.24, -.80), (-.76, -.52)]
K.look('lamp', at=tuple(EO - ED * .004), look=tuple(ED), size=.100, tilt=-9, lid=.022, lash='#06201c'); D0 = K.dec[-1]; D0['paint'] = dict(lash='#06201c', edge=.06)
b.cut('head', h(*NOS), V(.009, .008, .014) * H, .005 * H, rot(0, 24, 20)); K.freeze()
# ================================================================ limbs: short, soft, hands folded
b.ell('chest', F_[0] + V(-.004, .000, .002), [.078, .080, .080], .035); b.cap('faR', F_[0], F_[1], .060, .040, .03); b.ell('faR', F_[1] + V(.012, -.006, -.010), [.047, .045, .047], .018); b.cap('fbR', F_[1], F_[2], .041, .027, .02); b.ell('fbR', lerp(F_[1], F_[2], .30) + V(.004, -.004, .004), [.046, .046, .062], .022, align(F_[2] - F_[1])[:, [0, 2, 1]]); b.ell('fcR', lerp(F_[2], F_[3], .62), [.040, .044, .056], .014, align(F_[3] - F_[2])[:, [0, 2, 1]])
b.cap('baR', R_[0], R_[1], .105, .080, .05); b.cap('bbR', R_[1], R_[2], .078, .062, .04); b.ell('bcR', V(.150, .042, .110), [.074, .044, .096], .03, rot(0, 12)); FT = []
for a in (-.55, 0, .55): d = V(np.sin(a + .2), 0, np.cos(a + .2)); q = V(.150, .032, .112) + d * V(.060, 0, .078); b.ell('bcR', q, [.026, .028, .030], .010, rot(0, np.degrees(a))); FT.append((q, d))
K.freeze(); FULL = K.base
def hitA(A, o, d, far=.7): d = unit(V(*d)); t = np.linspace(0, far, 260); f = field(A, V(*o) + d * t[:, None]); i = np.nonzero(f > 0)[0]; p = V(*o) + d * t[i[0] if len(i) else -1]; return p, grads(A, p[None])[0]
# ================================================================ roof tiles
for nm, c in (('t0', ['#0a2a22', '#125243', '#26806a', '#5fb090']), ('t1', ['#0a2c20', '#15593f', '#2c8760', '#6ab58a']), ('t2', ['#0b2526', '#134848', '#256f68', '#56a090'])): K.pal(nm, c, rim='#f0a53a', rough=.50); K.pals[nm].update(tile=1, edge_glow=.10)
for nm, c in (('e0', ['#0a2a22', '#14594a', '#2a8a70', '#66b896']), ('e1', ['#0a2c20', '#176046', '#30906a', '#74be94'])): K.pal(nm, c, rim='#ffbe52', rough=.48); K.pals[nm].update(tile=1, edge_glow=.22)
K.pal('under', ['#ffe9a0', '#e08a28', '#4a2a10'], glow=(.85, .04), rough=.6); K.pal('lamp', ['#fff0b4', '#ffb640', '#c8601a'], glow=(1.05, .22), rough=.6); K.pal('lamp0', ['#c87a24', '#7a3a12', '#33200f'], glow=(.10, .0), rough=.6); K.pal('lampf', ['#4a2210', '#8a4a1c', '#c8601a'], glow=(.04, .16), rough=.7); rng = np.random.default_rng(3); rb_ = np.random.default_rng(12); NTILE = [0]; add = ek.adder(K, STONE)
VT, VW = [0, .22, .50, .72, .88, .96, 1.], [.88, .96, 1., 1., .98, .93, .80]; EW = [.86, .96, 1., 1., .98, .92, .74]; EL = [.62, .86, 1., 1., .97, .90, .72]; ES = [.90, .98, 1., 1., .96, .84, .60]; SHAPE = [None]; UND = [None]
def rooftile(p, f, n, L_, w, bone, eave=False, lift=.13, arch=.30, mirror=True, tip=1.):
    """One curved tile with real thickness: rooted under the skin, arched across, its pointed tip turned up."""
    f = unit(f); n = unit(n - f * np.dot(n, f)); s_ = np.cross(f, n); nv, nx = (7, 7) if (L_ > .200 or eave) and not QK else (6, 5); hb = 0 if eave else nv // 2 - 1; v = np.linspace(0, 1, nv) ** .85; x = np.linspace(-1, 1, nx); W_ = PchipInterpolator(VT, SHAPE[0] or (EW if eave else VW))(v) * w; th = .27 * w + .0062; up = (lift * v ** 2.1 + (.20 * tip if eave else .05) * v ** 5) * L_ + .010 * L_ - .10 * L_ * (1 - v) ** 3
    xm = W_[:, None] * np.repeat(x[None], nv, 0); vm = np.repeat((v * L_ - .10 * L_)[:, None], nx, 1); bite = rb_.random(); sd_ = 0 if rb_.random() < .5 else -1; k_ = rb_.integers(2, nv - 1); xm[k_, sd_] *= 1 - (rb_.uniform(.14, .34) if bite < .30 else 0.); co_ = rb_.random() < .26; xm[-1, sd_] *= .45 if co_ else 1.; vm[-1, sd_] -= L_ * (rb_.uniform(.10, .20) if co_ else 0.); hz = rb_.uniform(-1, 1, (nv, nx)) * .006 * (L_ / .15) * smooth(.1, .3, v)[:, None]; top = p + f * vm[..., None] + s_ * xm[..., None] + n * (up[:, None] + hz + arch * W_[:, None] * (1 - x[None] ** 2))[..., None]; bot = top - n * (th * (1 - .55 * v))[:, None, None]
    G = lambda a, fl: [q for i in range(hb if fl else 0, nv - 1) for j in range(nx - 1) for q in (([a + i * nx + j, a + (i + 1) * nx + j, a + i * nx + j + 1], [a + i * nx + j + 1, a + (i + 1) * nx + j, a + (i + 1) * nx + j + 1]) if not fl else ([a + i * nx + j, a + i * nx + j + 1, a + (i + 1) * nx + j], [a + i * nx + j + 1, a + (i + 1) * nx + j + 1, a + (i + 1) * nx + j]))]
    m = nv * nx; pal = f"{'e' if eave else 't'}{rng.integers(2 if eave else 3)}"; ring = [i * nx for i in range(nv)] + [(nv - 1) * nx + j for j in range(1, nx)] + [i * nx + nx - 1 for i in range(nv - 2, -1, -1)]; tv, xv = np.repeat(v, nx), np.tile(np.abs(x), nv); fT = np.array(G(0, False)); vt = top.reshape(-1, 3); nn = np.cross(vt[fT[:, 1]] - vt[fT[:, 0]], vt[fT[:, 2]] - vt[fT[:, 0]]); fl = (nn @ n).sum() < 0; fT = fT[:, ::-1] if fl else fT
    K.parts.append(((vt, fT, np.c_[tv + 2 * K.T(pal), xv]), 8, bone, mirror)); vb = bot.reshape(-1, 3); fB = np.array(G(0, True)); fB = fB[:, ::-1] if fl else fB; e = [[ring[i], ring[i + 1]] for i in range(len(ring) - 1)]; vr = np.vstack([vt[ring], vb[ring]]); k = len(ring); fR = np.array([q for i in range(k - 1) for q in ([i, i + 1, k + i], [i + 1, k + i + 1, k + i])]); c = vt.mean(0); nr = np.cross(vr[fR[:, 1]] - vr[fR[:, 0]], vr[fR[:, 2]] - vr[fR[:, 0]]); fR = fR if (nr * (vr[fR].mean(1) - c)).sum() > 0 else fR[:, ::-1]
    K.parts.append(((vb, fB, np.c_[tv * (.95 if eave else .6) + 2 * K.T(UND[0] or ('lamp' if eave else 'under')), xv]), 8, bone, mirror)); K.parts.append(((vr, fR, np.c_[np.tile(np.clip(tv[ring] * 0 + .98, 0, 1), 2) + 2 * K.T(pal), np.tile(xv[ring], 2)]), 8, bone, mirror)); NTILE[0] += (len(fT) + len(fB) + len(fR)) * (1 + bool(mirror))
# ---- five roofs. Every tier hangs free in the air on its own bone and is widest at its corners
OPEN = np.radians(132)
def tier(bone, parent, y0, zc, r0, fall, flare, nc, L_, rows=((0., 40), (.34, 54), (.62, 66)), corner=1., a1=OPEN):
    """One roof: rows of tiles on a ring round the body, open in front. Path: from the wall at height y0 out by `flare`, down by `fall`, hollow like a pagoda roof."""
    B(bone, parent, V(0, y0, zc)); ex = V(1.03, 0, .96)
    for ri, (t, ang) in enumerate(rows):
        last = ri == len(rows) - 1; m = nc if ri % 2 == (len(rows) - 1) % 2 else nc - .5; js = np.arange(nc + 1) if ri % 2 == (len(rows) - 1) % 2 else np.arange(nc) + .5
        for j in js:
            a = j / nc * a1; o = V(np.sin(a), 0, -np.cos(a)) * ex; r_ = r0 + flare * t ** 1.12; y = y0 - fall * (1 - (1 - t) ** 1.6); mid = j == 0; k = abs(np.cos(1.5 * np.pi * j / nc)) ** 5 * corner; ps = np.radians(ang); f = V(0, -np.cos(ps), 0) + o * np.sin(ps); n = V(0, np.sin(ps), 0) + o * np.cos(ps); p = V(0, y, zc) + o * r_; w = (r_ + L_ * .45) * a1 / nc * .60
            UND[0] = 'lampf' if last and bone == 'veil1' and j >= nc - 2 else None      # beside the belly the bright roots of the undersides looked like a row of loose teeth
            if last: rooftile(p, f, n, L_ * (1 + .32 * k), w * (1 + .06 * k), bone, True, .16 + .20 * k, .26, not mid, .6 + 1.5 * k)
            else: rooftile(p, f, n, L_ * .92, w, bone, False, .10, .26, not mid)
    UND[0] = None
    return lambda a, dr=0., dy=0.: V(0, y0 - fall * .62 + dy, zc) + V(np.sin(a), 0, -np.cos(a)) * ex * (r0 + flare + dr)
E1 = tier('veil0', 'neck', .925, .035, .118, .085, .085, 6, .118, rows=((0., 44), (.50, 62)))
E2 = tier('veil1', 'chest', .725, -.005, .200, .115, .120, 9, .150, a1=np.radians(119))
E3 = tier('veil2', 'spine', .500, -.040, .252, .125, .150, 9, .176)
E4 = tier('veil3', 'hips', .285, -.040, .255, .130, .190, 12, .196)
# ---- the smallest roof grows from the brow: rows run back over the skull and end in an eave that sweeps up behind the head
HR = V(.214, .212, .235) * H; HC_ = h(0, .012, -.030); B('veil4', 'head', HC_ + V(0, .20, 0) * H)
def crown(ph, a): cp, sp, ca, sa = np.cos(ph), np.sin(ph), np.cos(a), np.sin(a); d = V(sa, ca * sp, ca * cp); return HC_ + d * HR, unit(V(0, ca * cp, -ca * sp) * HR + V(sa * .10, -sa * .16, -sa * .10) * H), unit(d / HR)
for ri, (ph, am, nc, L_) in enumerate(((46, 40, 2, .100), (72, 60, 3, .124), (102, 80, 3, .146), (132, 92, 4, .172))):
    last = ri == 3; js = np.arange(nc + 1) if ri % 2 == 0 else np.arange(nc) + .5
    for j in js:
        a = np.radians(j / nc * am); p, f, n = crown(np.radians(ph - 10 * np.sin(a)), a); mid = j == 0; w = HR[0] * np.radians(am) / nc * .62 * (1.05 if last else 1); q = (p + f * L_ * .7 - D0['o'])
        if np.hypot((q @ D0['u']) / D0['z'] / 1.45, (q @ D0['v']) / D0['z'] / 1.15) < 1 and not last: continue
        k = [.55, 0, .95, .1, 0][int(j)] if last else 0; rooftile(p, unit(f + n * (.40 if last else .14)), n, L_ * (1 + .50 * k), w * (1 + .10 * k), 'veil4', last, (.20 + .16 * k) if last else .10, .26, not mid, .6 + 1.2 * k)
# ---- the stairway: flat steps, each a little lower and smaller than the one before, light in the risers
NS = 14; zs = np.linspace(0, 1, NS) ** .94; TZ = np.array([q[2] for q in T]); SHAPE[0] = ES
for i, t in enumerate(zs):      # every step is a small roof edge of its own: level, corners lifted, light under it
    z = lerp(-.262, -1.560, t); y = lerp(.505, .092, t ** .90); w = np.interp(t, [0, .3, .7, 1], [.150, .165, .128, .092]); bn = f'tail{max(0, min(NT - 2, int(np.searchsorted(-TZ, -z) - 1)))}'
    rooftile(V(0, y, z + .045), V(0, 0, -1), V(0, 1, 0), .118 - .010 * t, w, bn, True, .0, -.13, False, .25)
SHAPE[0] = None
for i, t in enumerate((np.arange(12) + .5) / 12): z = lerp(-.30, -1.50, t); y = lerp(.415, .066, t ** .90); w = np.interp(t, [0, 1], [.085, .044]); bn = f'tail{max(0, min(NT - 2, int(np.searchsorted(-TZ, -z) - 1)))}'; rooftile(V(np.interp(t, [0, 1], [.088, .034]), y, z + .03), V(.12, -.16, -1), V(.92, .35, 0), .165 - .045 * t, w, bn, False, .13, .24)
# ---- the rolled-up end: a wheel of tiles whose points stand off
a = -.10; SHAPE[0] = ES; UND[0] = 'lamp0'
while a < 9.2:      # the same steps, rolled up: each a little smaller, light only in the joints
    r_ = .172 - .0132 * max(a, 0); k = lerp(1., .46, max(a, 0) / 9.2); L_ = .100 * k; am = a + L_ * .42 / r_; p = spiral(max(a, 0)) if a > 0 else spiral(0) + V(0, 0, -a * r_); n = V(0, -np.cos(am), -np.sin(am)); f = V(0, -np.cos(am + .01) + np.cos(am), -np.sin(am + .01) + np.sin(am)); rooftile(SC + n * (r_ + .030 * k) - unit(f) * L_ * .36, f, n, L_, .094 * k, f'tail{NT - 1}', True, .0, -.10, False, .12); a += L_ * .80 / r_
SHAPE[0] = None; UND[0] = None; K.pal('flame', ['#c8661a', '#ffb040', '#ffe6a0'], glow=(.5, .8), rough=.5); K.ball(spiral(9.8), .021, 'flame', f'tail{NT - 1}', mirror=False)
# ---- nine loose tiles, one for each night
SHAPE[0] = EL; UND[0] = 'lamp0'
for i in range(9):
    a = np.radians(82 + i * 33.5); o = V(np.sin(a), 0, np.cos(a)); c = V(0, .80, -.02) + o * V(.70, 0, .66) + V(0, -.17 * np.cos(a - np.radians(36)) + .035 * np.sin(i * 2.4), 0); B(f'orb{i}', 'root', c); f = unit(V(np.cos(a), .18 * np.sin(i * 1.7), -np.sin(a))); n = unit(o * .75 + V(0, .75, 0) + V(*np.sin(np.array([1.3, 2.1, 3.7]) * (i + 1))) * .22); L_ = (.170, .125, .150, .110, .165, .130, .155, .115, .140)[i]; rooftile(c - f * L_ * .4, f, n, L_, L_ * .34, f'orb{i}', True, .12, .28, False, 1.)
SHAPE[0] = None; UND[0] = None
# ---- small lanterns under the front corners, three sizes
K.pal('cord', ['#0a3a32', '#1c7a5e'], rough=.6); K.pal('paper', ['#c8500e', '#ffb03a', '#ffe08a', '#ffb03a', '#c8500e'], glow=(1., 1.), rough=.6)
for E, bn, sz in ((E2, 'veil1', .021), (E3, 'veil2', .026), (E4, 'veil3', .032)):
    q = E(OPEN if bn != 'veil1' else np.radians(119), .055, -.012); K.hard2([q - V(0, .006, 0), q - V(0, .012, 0), q - V(0, .022, 0)], [.0028, .0028, .0028], 'cord', bn, n=5, seg=5); K.ball(q - V(0, .022 + sz * 1.1, 0), sz, 'paper', bn, sq=(1, 1.15, 1)); K.ball(q - V(0, .022, 0), sz * .50, 'cord', bn, sq=(1, .42, 1)); K.ball(q - V(0, .022 + sz * 2.2, 0), sz * .50, 'cord', bn, sq=(1, .42, 1))
# ---- small tiles run down the upper arm and end over the elbow
ua = unit(F_[1] - F_[0]); u1 = unit(V(1, .30, .30) - ua * np.dot(V(1, .30, .30), ua)); u2 = np.cross(ua, u1)
for i, (t, L_, w, m) in enumerate(((-.16, .082, .034, 3), (.18, .080, .032, 2), (.50, .078, .030, 3), (.80, .084, .029, 2))):
    for j in range(m): a = (j - (m - 1) / 2) * .78; d = u1 * np.cos(a) + u2 * np.sin(a); p, n = hitA(FULL, lerp(F_[0], F_[1], t), d, .3); rooftile(p + n * .004, unit(ua - n * np.dot(ua, n)), n, L_, w * 1.10, 'faR', False, .05, .16, True, .2)
# ================================================================ claws: picks of amber
K.pal('claw', ['#0f1a18', '#2c4038', '#5f7a68', '#a9c0a0'], glow=(.0, .0), rough=.6); hd = unit(F_[3] - F_[2]); o = F_[3]      # the source: one great pick to each hand, two short ones beside it
ek.pick(add, [o - hd * .045, o + V(.002, .050, .050), o + V(.004, .075, .160), o + V(.000, .035, .275), o + V(-.008, -.070, .365), o + V(-.012, -.160, .395)], [.026, .050, .052, .042, .026, .002], 'fcR', rows=11, seg=7, seed=1)
for k, (dx, dy, L_, r) in enumerate(((.046, -.012, .118, .021), (-.044, -.014, .118, .021))): p = o + V(dx, dy, 0); ek.pick(add, [p - hd * .034, p + V(dx * .10, .020, .040), p + V(dx * .16, .002, .040 + L_ * .50), p + V(dx * .10, -.075, .030 + L_ * .84)], [.017, r, r * .74, .001], 'fcR', rows=7, seg=6, seed=3 + k)
for q, d in FT: K.hard2([q - d * .010 + V(0, .006, 0), q + d * .026 + V(0, .006, 0), q + d * .054 - V(0, .014, 0)], [.0155, .0160, .003], 'claw', 'bcR', flat=1.15, n=10, seg=10)
# ================================================================ the lantern: paper in front, a wall with windows at the sides and behind
def mouse(x, y, s_, look=1):
    """Shadow of a sitting mouse, about s_ tall. < 0 inside."""
    x, y = x / s_ * look, y / s_; E = lambda cx, cy, rx, ry: np.hypot((x - cx) / rx, (y - cy) / ry) - 1; bd = E(-.05, .30, .27, .31) * .28; hd_ = E(.17, .68, .185, .16) * .17; ns = E(.34, .63, .10, .065) * .07; e1, e2 = E(.05, .90, .115, .125) * .12, E(.24, .90, .095, .11) * .10; tl = np.abs(np.hypot(x + .42, y - .16) - .17) - .022; tl = np.where((x < -.22) & (y < .30), tl, 9.); pw = E(.20, .36, .13, .04) * .05; return np.minimum.reduce([bd, hd_, ns, e1, e2, tl, pw]) * s_
WY = (.795, .560, .335); WN = (3, 4, 4)
def lantern(P, A, N):
    x, y, z = P[:, 0], P[:, 1], P[:, 2]; ph = np.arctan2(A[:, 0], z + .04); n1 = noise3(A, 9., 3) - .5; n2 = noise3(A * V(1, 5, 1), 24., 2) - .5
    # paper: hoops of bamboo, brightest in the middle where the flame stands
    k = ((y - .115) / .0525); rb = np.abs((k % 1) - .5) * 2; hoop = smooth(.80, .97, rb); g = np.exp(-((y - .44) / .32) ** 2) * np.exp(-(x / .20) ** 2); c = mix(X('#c24e0e'), X('#ffab32'), smooth(.0, .55, g)); c = mix(c, X('#ffe79c'), smooth(.55, 1., g + .12 * n1)); gl = (.35 + .65 * g) * (1 - .62 * hoop) * (1 + .22 * n2); ro = smooth(.18, .80, ph) + .55 * smooth(.62, .84, y) + .45 * smooth(.30, .16, y); ro = np.clip(ro, 0, 1); c = mix(c, X('#a8420e'), ro * .72); gl = gl * (1 - .74 * ro); c = c * (1 - .50 * hoop)[:, None]
    # wall: dark lacquer, a row of arched windows under every eave
    w = smooth(.80, .87, ph); cw = mix(X('#062420'), X('#0f4a3e'), smooth(-.3, .5, n1 + .5 * N[:, 1])); gw = np.zeros(len(P))
    for yw, nw in zip(WY, WN):
        st = (np.pi - .92) / nw; j = np.floor((ph - .92) / st); u = ((ph - .92) / st - j - .5) * st * np.interp(yw, [.33, .56, .80], [.20, .20, .165]); v_ = y - yw; hw, hh = .0215, .030; dw = np.where(v_ > .008, np.hypot(u, v_ - .008) - hw, np.maximum(np.abs(u) - hw, -v_ - hh)); on = (j >= 0) & (j < nw); fr = smooth(.0085, .006, np.abs(dw - .004)) * on; pane = smooth(.001, -.002, dw) * on; bar = np.maximum(smooth(.0032, .0020, np.abs(u)), smooth(.0032, .0020, np.abs(v_ + .004))); lit = np.where((j + nw) % 5 == 2, .25, 1.)
        cw = mix(cw, X('#d9952e'), fr * .9); cp = mix(X('#ffe08a'), X('#ff9422'), smooth(-.03, .03, v_)); m_ = smooth(.002, -.002, mouse(u + .002, v_ + .030, .046)) * (yw == .560) * (np.abs(j - 1) < .1) * (x > 0); cw = mix(cw, cp * lit[:, None], pane * (1 - bar)); cw = mix(cw, X('#4a1a08'), m_ * pane); gw = np.maximum(gw, pane * (1 - bar) * lit * (1 - .85 * m_) * 1.05)
    c = mix(c, cw, w); gl = gl * (1 - w) + gw * w; po = np.exp(-((ph - .835) / .030) ** 2); c = mix(c, X('#0b3a32'), po); gl = gl * (1 - po); return c, (.0045 * (1 - rb) * (1 - w) + .004 * po), c * gl[:, None]
def cap2(x, y, a, b_, r0, r1): ax, ay = b_[0] - a[0], b_[1] - a[1]; t = np.clip(((x - a[0]) * ax + (y - a[1]) * ay) / (ax * ax + ay * ay), 0, 1); return np.hypot(x - a[0] - ax * t, y - a[1] - ay * t) - (r0 + (r1 - r0) * t)
def ell2(x, y, cx, cy, rx, ry, q=0.): c, s_ = np.cos(q), np.sin(q); u, v = (x - cx) * c + (y - cy) * s_, -(x - cx) * s_ + (y - cy) * c; return (np.hypot(u / rx, v / ry) - 1) * min(rx, ry)
def soft(ds, k):
    r = ds[0]
    for d in ds[1:]: h_ = np.clip(k - np.abs(r - d), 0, None) / k; r = np.minimum(r, d) - h_ * h_ * k * .25
    return r
def line2(x, y, pts, r0, r1): q = catmull(np.c_[np.array(pts, float), np.zeros(len(pts))], 22)[:, :2]; n = len(q); return np.minimum.reduce([cap2(x, y, q[i], q[i + 1], lerp(r0, r1, i / n), lerp(r0, r1, (i + 1) / n)) for i in range(n - 1)])
def sitting(x, y, arm=.30, ay=.50):
    """A mouse that sits up: big round ears, a pointed nose, a long tail. One unit tall, looks to the right."""
    b_ = soft([ell2(x, y, -.05, .235, .235, .245, .25), cap2(x, y, (.0, .36), (.09, .60), .150, .110), ell2(x, y, .13, .665, .155, .125, -.15), cap2(x, y, (.19, .655), (.345, .610), .078, .022)], .07); ears = np.minimum(ell2(x, y, .015, .865, .118, .130, .35), ell2(x, y, .195, .870, .088, .112, -.15)); ears = np.minimum(ears, np.minimum(cap2(x, y, (.05, .74), (.02, .82), .05, .05), cap2(x, y, (.16, .75), (.185, .82), .045, .04)))
    return np.minimum.reduce([b_, ears, cap2(x, y, (-.10, .030), (.21, .026), .034, .028), cap2(x, y, (.06, .47), (arm, ay), .042, .026), line2(x, y, [(-.20, .10), (-.36, .035), (-.52, .06), (-.60, .20), (-.52, .33), (-.42, .30)], .026, .011)])
def sleeping(x, y): return np.minimum.reduce([soft([ell2(x, y, 0, .20, .36, .20), ell2(x, y, .28, .150, .16, .12, -.2), cap2(x, y, (.36, .13), (.48, .07), .06, .02)], .06), ell2(x, y, .20, .30, .085, .095, .5), ell2(x, y, .32, .275, .06, .075, .2), line2(x, y, [(-.30, .08), (-.42, .03), (-.20, .015), (.10, .02), (.30, .015)], .026, .012)])
def scene(x, y):
    """Supper time: the mother tells a story, one child leans over the table to hear it better, and the smallest already sleeps in the hammock."""
    M = lambda cx, y0, s_, look, fn, **k: fn((x - cx) * look / s_, (y - y0) / s_, **k) * s_; fy = .322; r = [M(-.074, fy, .222, 1, sitting, arm=.36, ay=.62), M(.099, fy, .150, -1, sitting, arm=.33, ay=.44)]
    r += [cap2(x, y, (-.162, fy - .004), (.160, fy - .004), .0045, .0045), cap2(x, y, (.004, fy + .054), (.058, fy + .054), .0046, .0046), cap2(x, y, (.010, fy), (.012, fy + .052), .0036, .0036), cap2(x, y, (.052, fy), (.050, fy + .052), .0036, .0036), ell2(x, y, .020, fy + .066, .0125, .0110), cap2(x, y, (.044, fy + .058), (.044, fy + .068), .0050, .0045)]
    X0, Y0 = .062, .578; hx = np.clip((x - X0) / .070, -1, 1); hy = Y0 - .030 * (1 - hx * hx); r += [np.hypot(np.maximum(np.abs(x - X0) - .070, 0), y - hy) * .85 - .0042, soft([ell2(x, y, X0 - .006, Y0 - .020, .040, .0165), ell2(x, y, X0 + .034, Y0 - .008, .0180, .0135, .3)], .008), ell2(x, y, X0 + .026, Y0 + .010, .0100, .0112), ell2(x, y, X0 + .044, Y0 + .009, .0078, .0096), line2(x, y, [(X0 - .040, Y0 - .022), (X0 - .055, Y0 - .040), (X0 - .048, Y0 - .062), (X0 - .034, Y0 - .066)], .0036, .0020)]
    r += [cap2(x, y, (X0 - .070, Y0), (X0 - .082, Y0 + .090), .0030, .0030), cap2(x, y, (X0 + .070, Y0), (X0 + .082, Y0 + .090), .0030, .0030)]; return np.minimum.reduce(r)
from scipy.spatial import Delaunay
from skimage.measure import find_contours
gs = .0028 if not QK else .005; gx, gy = np.arange(-.19, .20, gs), np.arange(.30, .69, gs); XX, YY = np.meshgrid(gx, gy, indexing='ij'); ZZ = scene(XX.ravel(), YY.ravel()).reshape(XX.shape); pt = [(gx[0] + q[0] * gs, gy[0] + q[1] * gs) for co in find_contours(ZZ, 0.) for q in co[::2 if len(co) > 60 else 1]]; ix = np.argwhere(ZZ < -.0035)[::1]; ix = ix[(ix[:, 0] % 4 == 0) & (ix[:, 1] % 4 == 0)]; pt = np.vstack([np.array(pt), np.c_[gx[ix[:, 0]], gy[ix[:, 1]]]]); pt = np.unique(pt.round(5), axis=0); tr = Delaunay(pt).simplices; ce = pt[tr].mean(1); keep = scene(ce[:, 0], ce[:, 1]) < 0; e2 = pt[tr]; d1, d2 = e2[:, 1] - e2[:, 0], e2[:, 2] - e2[:, 0]; ar = np.abs(d1[:, 0] * d2[:, 1] - d1[:, 1] * d2[:, 0]); tr = tr[keep & (ar > 1e-9)]
zt = np.linspace(.05, .30, 120); hz = np.array([zt[np.argmax(field(CORE, np.c_[np.full(120, x), np.full(120, y), zt]) > 0)] for x, y in pt]); hz = np.array([np.interp(0, field(CORE, np.c_[np.full(5, x), np.full(5, y), z + np.linspace(-.004, .003, 5)]), z + np.linspace(-.004, .003, 5)) for (x, y), z in zip(pt, hz)]); sv = np.c_[pt, hz + .0030]; f3 = tr; nn = np.cross(sv[f3[:, 1]] - sv[f3[:, 0]], sv[f3[:, 2]] - sv[f3[:, 0]]); f3 = np.where(nn[:, 2:] > 0, f3, f3[:, ::-1]); K.pal('shade', ['#a8480f', '#5a1d07', '#3a1005'], glow=(.30, .0), rough=.8); td = np.clip(-scene(pt[:, 0], pt[:, 1]) / .014, 0, 1); YB = [('hips', .0, .40), ('spine', .40, 9.)]; K.parts.append(((sv, f3, np.c_[td + 2 * K.T('shade'), td * 0]), 8, 'spine', False)); print('shadow tris', len(f3))
q = K.hit(V(.044, .322 + .083, .0), V(0, 0, 1), .5)[0]; K.pal('flame2', ['#ffd060', '#fffbe0'], glow=(1.4, 1.6), rough=.5); K.ball(q + V(0, 0, .001), .0075, 'flame2', 'spine', mirror=False, sq=(.75, 1.5, .5))
# ================================================================ skin: celadon, honey on the cheeks, a green tear line from the eye down the nose
# ================================================================ earth without weight: boulders and clods hang in the gaps between the tiers, the floor is broken open
def tilt_out(a): return V(np.sin(a), 0, -np.cos(a))
HANG = [(118, .745, .345, .050, 'stone', 'chest'), (62, .770, .330, .040, 'clod', 'chest'), (-100, .755, .350, .056, 'clod', 'chest'), (-35, .750, .330, .040, 'stone', 'chest'), (100, .520, .455, .070, 'clod', 'spine'), (42, .500, .440, .052, 'stone', 'spine'), (-118, .515, .450, .066, 'stone', 'spine'), (-62, .500, .455, .058, 'clod', 'spine'),
        (122, .285, .545, .084, 'stone', 'hips'), (74, .270, .565, .060, 'clod', 'hips'), (-94, .285, .570, .092, 'clod', 'hips'), (-128, .270, .520, .050, 'stone', 'hips'), (105, .080, .640, .060, 'stone', 'root'), (-112, .090, .640, .070, 'stone', 'root'), (30, .110, .600, .056, 'clod', 'root'), (-150, .420, .520, .040, 'stone', 'spine')]
for i, (a, y, r_, z, kd, bn) in enumerate(HANG): c = tilt_out(np.radians(a)) * r_ + V(0, y, -.03); B(f'veil{i + 5}', bn, c); ek.rock(add, c, z, f'veil{i + 5}', seed=i + 21, kind=kd, sq=(1, .78, .90) if kd == 'stone' else (1.15, .52, .95), crack=.8 if z > .065 and kd == 'stone' else 0.)
B('perch', 'root', [0, 0, 0]); ek.ground(add, [(.15, .11), (-.15, .11)], R=.80, centre=(0, .04), seed=5, n=84, green=.18)
ek.pebbles(add, 20, R=(.28, .72), y=(.03, .50), centre=(0, .10), seed=9, keepout=lambda p: (abs(p[0]) < .24 and p[2] > -.1 and p[1] > .20) or (np.hypot(p[0], p[2]) < .46 and p[1] > .12 and p[2] < .15))
K.coat('#0f4a40', '#1b6a58', '#8fcfa8', 'plain', .050, 1., tone=.10, rough=.4, nose=None, under=lambda A, N: 0 * A[:, 0], marks=[
    (lambda A, N, q, P: (smooth(.88, 1.00, A[:, 1]) * smooth(-.12, .02, q[:, 2]), '#dcf3d8', 0.)), K.m_head('#f3fbe4', (.05, -.05, .20), (.13, .11, .18), .8), K.m_head('#a6dcb8', (0, -.095, .42), (.08, .07, .10), .8), K.m_head('#17483e', (0, -.130, .495), (.050, .042, .034), .3),
    (lambda A, N, q, P: (smooth(1.35, .55, np.linalg.norm((q - V(*EO)) / V(.135, .125, .135), axis=1)) * .8, '#1c6a56', 0.)), K.m_head('#ffb25a', (.150, -.095, .070), (.050, .036, .070), .8),
    (lambda A, N, q, P: (smooth(.03, .10, (A - F_[1]) @ unit(F_[2] - F_[1])) * (A[:, 2] > .16) * (A[:, 1] > .60) * (A[:, 1] < .86), '#cdebcd', 0.)), (lambda A, N, q, P: (smooth(.115, .055, A[:, 1]) * (A[:, 2] > -.02) * (A[:, 0] > .05), '#bfe3c4', 0.)), (lambda A, N, q, P: (smooth(.17, .03, np.linalg.norm(A - F_[3], axis=1)) * .85, '#ffb04a', .22))])
# ================================================================ pose: hands folded, looks past you; the stairs lie round it and end in the wheel
ry = lambda a: rot(0, np.degrees(a)); rz = lambda a: rot(0, 0, np.degrees(a))
def eul(R): y = np.arcsin(-R[2, 0]); return [float(np.arctan2(R[2, 1], R[2, 2])), float(y), float(np.arctan2(R[1, 0], R[0, 0]))]
P_ = dict(spine=[.02, .02, 0], chest=[.03, .03, 0], neck=[.06, -.02, 0], head=[.16, -.05, -.08]); YW = np.array([.70, .66, .58, .48, .34, .20, .10, .05, .05]); G_ = np.eye(3)
for i in range(NT): Gi = ry(YW[:i + 1].sum()); P_[f'tail{i}'] = eul(Gi @ G_.T); G_ = Gi
K.pose = P_; print('tile tris', NTILE[0], 'hard tris', sum(len(q[0][1]) * (1 + bool(q[3])) for q in K.parts), 'parts', len(K.parts))
from wonder import wonder
wonder(K, trace='dust', power=(.338, .880, .470), reach=.26)      # its own glow, the turning roofs and the circling tiles are the magic; its steps leave lamplight
K.save(res=.0056, tris=40000)
