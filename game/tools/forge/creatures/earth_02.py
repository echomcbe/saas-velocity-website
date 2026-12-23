"""EARTH 2. ANKYLADE, the Walking Rampart. The last piece of the great wall, still on duty. When the rest of the wall was lost, this end of it stood up and yawned.
It is not an ankylosaur in armour, it is a fortress that took an ankylosaur's shape: the neck comes out of the front gate, the tail out of the back gate, two gates
stand open in its sides, and somebody is home behind every window. The stones are four hundred years old: chipped, mossy, a few have fallen out, and only deep in the joints
glimmers what holds them, turquoise. The windows are warm: somebody has lit the lamps.
Power: the gate tower on its tail, a furnace of turquoise light. When it hits the ground the wall answers, and block after block jumps out of the earth in a line behind
the club (attack: Siege Shock; that is an effect of the game, not part of the model).
What cannot be: the lost wall is still there, behind it, as pale light. Tower after tower, thinner and thinner. It is guarding a wall only it can see.
Outline: low oval rampart with four towers, a tail that swings a whole gate tower. Face: broad, sleepy, kind; battlements for a brow; the pupil is a doorway with a light in it.
Motif: the battlement tooth (brow, wall, towers, tail, ghosts). Colour runs like an evening up the wall: dusk violet, terracotta pink, saffron. Two lights: turquoise is the power, amber is home."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import hero, earthkit as ek
from eyes import alive
from plans import *
from scipy.optimize import least_squares
GLOW = '#3fe0cf'; DR = bool(os.environ.get('DRAFT')); QK = float(os.environ.get('QK', 0)); X = hexc
def abx(P): return np.c_[np.abs(P[:, 0]), P[:, 1:]]
def gate_eye(x, y, shape, lash='#2a1730', edge=.07, **_):
    """The eye of a guard: turquoise, darker towards the middle like the way in under a gate, and the pupil is an open door with a light standing in it."""
    n = x.shape; d = poly(x.ravel(), y.ravel(), catmull(np.c_[np.vstack([shape, shape[:1]]), np.zeros(len(shape) + 1)], 90)[:-1, :2]).reshape(n); ix, iy, R_ = .02, -.04, .80; u, v = (x - ix) / R_, (y - iy) / R_; r = np.hypot(u, v); a = np.arctan2(u, v)
    I = mix(mix(X('#0a6b78'), X('#25c3b8'), smooth(.75, -.1, v)), X('#b4fff0'), smooth(.1, -.9, v)); ring = smooth(.78, .40, r); I = mix(I, X('#0b5a68'), ring * .60); I = I * (1 - .55 * smooth(.80, 1.04, r))[..., None]; c = mix(X('#6d4a66'), I, smooth(1.03, .97, r)); g = smooth(1.05, .9, r) * (1 - .6 * ring)
    w, top, bot = .27, .08, -.42; dw = np.where(v > top, np.hypot(u, v - top) - w, np.maximum(np.abs(u) - w, bot - v)); pu = smooth(.02, -.02, dw); c = mix(c, X('#f2b35a'), smooth(.085, .030, dw) * .55 * smooth(-.52, -.10, v) * (1 - pu)); c = mix(c, X('#1c0f2b'), pu); g = g * (1 - pu); fl = np.exp(-(u / .085) ** 2 - ((v + .16) / .20) ** 2) * pu; ha = np.exp(-(u / .20) ** 2 - ((v + .16) / .34) ** 2) * pu; c = mix(c, X('#2fb7ad'), ha * .55); c = mix(c, X('#b8fff0'), smooth(.45, .8, fl)); e = c * (g * .42 + smooth(.4, .8, fl) * 1.1 + ha * .25)[..., None]
    sh = smooth(-.34, .0, d) * smooth(-.15, .30, y); c = c * (1 - .12 * sh)[..., None]; e = e * (1 - .7 * sh)[..., None];
    inn = smooth(.012, -.012, d + .02); c = mix(np.broadcast_to(X(lash), c.shape), c, inn); e = e * inn[..., None]; up = edge * (.55 + .85 * smooth(-.25, .25, y)); return np.dstack([c, smooth(.012, -.012, d - up)]), e
hero.eye_paint = lambda x, y, shape, **k: alive(*gate_eye(x, y, shape, **k), x, y, iris=(0.02, -0.04, 0.8), pupil=(0.33, 0.44), calm=0.6, edge=0.06)
# ================================================================ one hewn block: soft bevels, slightly pillowed, never quite square
SG = np.array([(a, c, e) for a in (-1, 1) for c in (-1, 1) for e in (-1, 1)], float); BI = lambda i, a: i * 3 + a; BF = []
for a in range(3):
    o1, o2 = [q for q in range(3) if q != a]
    for s_ in (-1, 1):
        cs = [i for i in range(8) if SG[i, a] == s_]; cs = sorted(cs, key=lambda i: np.arctan2(SG[i, o1], SG[i, o2])); BF += [[BI(cs[k], a), BI(cs[(k + 1) % 4], a), 24 + a * 2 + (s_ > 0)] for k in range(4)]
    for i in range(8):
        if SG[i, a] < 0: j = i + [4, 2, 1][a]; BF += [[BI(i, o1), BI(j, o1), BI(j, o2)], [BI(i, o1), BI(j, o2), BI(i, o2)]]
BF += [[BI(i, 0), BI(i, 1), BI(i, 2)] for i in range(8)]; BF = np.array(BF)
def bverts(h, ch, bulge, jr=None, cc=None):
    h = V(*h); jj = np.ones((8, 3)) if jr is None else jr; m = min(h); v = np.concatenate([[SG[i] * (h * jj[i] - ch * m * (1. if cc is None else cc[i]) * (1 - np.eye(3)[a])) for a in range(3)] for i in range(8)]); f = np.array([np.eye(3)[a] * s_ * (h[a] + bulge * m) for a in range(3) for s_ in (-1, 1)]); return np.vstack([v, f])
_t = bverts((1, 1, 1), .2, .05); _n = np.cross(_t[BF[:, 1]] - _t[BF[:, 0]], _t[BF[:, 2]] - _t[BF[:, 0]]); _k = (_n * _t[BF].mean(1)).sum(1) < 0; BF[_k] = BF[_k][:, ::-1]
BL = [t for t in BF if (t < 24).all()]
for a in range(3):      # the same block for small bricks, without the pillow
    for s_ in (-1, 1): cs = sorted([i for i in range(8) if SG[i, a] == s_], key=lambda i: np.arctan2(SG[i, [q for q in range(3) if q != a][0]], SG[i, [q for q in range(3) if q != a][1]])); BL += [np.array([BI(cs[0], a), BI(cs[1], a), BI(cs[2], a)]), np.array([BI(cs[0], a), BI(cs[2], a), BI(cs[3], a)])]
BL = np.array(BL); _n = np.cross(_t[BL[:, 1]] - _t[BL[:, 0]], _t[BL[:, 2]] - _t[BL[:, 0]]); _k = (_n * _t[BL].mean(1)).sum(1) < 0; BL[_k] = BL[_k][:, ::-1]
STONE = []; rng = np.random.default_rng(11)
class Wall(Beast):
    def drop(s, A, q, d):
        t = np.linspace(.16, -.16, 220) * s.H; q = np.asarray(q, float); f = field(A, (q[:, None] + d * t[None, :, None]).reshape(-1, 3)).reshape(len(q), -1) < 0; i = np.argmax(f, 1); return q + d * np.where(f.any(1), t[i], 0.)[:, None]
    def block(s, c, R, h, bone, mirror=True, paint=None, jit=.105, ch=.15, bulge=.028, tap=0., chip=.34, **kw):
        """c middle, R columns (along, up, out), h half sizes. tap: wider at the top."""
        v = bverts(h, ch, bulge, 1 + rng.uniform(-jit, jit, (8, 3)), 1 + (rng.random(8) < chip) * rng.uniform(.9, 3.2, 8)); v[:, 0] *= 1 + tap * v[:, 1] / h[1]; STONE.append(((paint or stonepaint), dict(c=V(*c), R=R, h=V(*h), id=rng.random(), **kw), mirror)); v, F_ = (v[:24], BL) if max(h) < .080 else (v, BF); s.parts.append(((V(*c) + v @ R.T, F_.copy(), np.full(len(v), len(STONE) - 1.)), 7, bone, mirror))
    def mesh7(s, v, f, bone, mirror, paint, **kw):
        STONE.append((paint, kw, mirror)); s.parts.append(((np.asarray(v, float), np.asarray(f), np.full(len(v), len(STONE) - 1.)), 7, bone, mirror))
    def _hard(s, k, P, sv, N, ed):
        if k != 7: return super()._hard(k, P, sv, N, ed)
        n = len(P); c, h, r, e = np.zeros((n, 3)), np.zeros(n), np.full(n, .7), np.zeros((n, 3)); i = np.round(sv).astype(int); o = np.argsort(i, kind='stable'); cut = np.r_[0, np.nonzero(np.diff(i[o]))[0] + 1, n]
        for a, z in zip(cut[:-1], cut[1:]):
            if z <= a: continue
            q = o[a:z]; fn, kw, mir = STONE[i[q[0]]]; A, M = (abx(P[q]), N[q] * np.c_[np.where(P[q, :1] < 0, -1, 1), np.ones((len(q), 2))]) if mir else (P[q], N[q]); c[q], h[q], r[q], e[q] = fn(A, M, **kw)
        return c, h, r, e
    def _skin(s, P, N):
        """Dusk violet hide with the joints of a wall in it; under the stones it is nothing but light."""
        c, h, r, e = super()._skin(P, N); A = abx(P); q = hq(P); hd = smooth(-.34, -.20, q[:, 2]) * (A[:, 1] > .3); l, i, d_ = cracks(A * V(1, 1.25, 1), .086, 5, .28, .055); lg = 1 - hd
        c = c * (1 + .16 * (i - .5) * lg - .40 * l * lg)[:, None]; h = h + (.006 * smooth(0, .4, d_) - .004 * l) * lg; k = core(A) * lg; gl = X('#7ff5e6'); li = l * lg * smooth(.16, .50, A[:, 1]) * (1 - k); c = mix(c, X('#2a8f8c'), li * .5); e = e + X('#2fd0c0') * (li * .14)[:, None]
        w = noise3(A, 7., 3) - .5; cc = mix(X('#123440'), X('#2bb0a5'), smooth(.45, .80, .5 + w)); c = mix(c, cc, k); e = e * (1 - k)[:, None] + cc * (k * np.clip(.20 + .5 * w, 0, 1))[:, None]; dn = np.linalg.norm((q - NO_) / V(.022, .016, .026), axis=1); c = c * lerp(.25, 1., smooth(.7, 1.3, dn))[:, None]
        r = r * 0 + .78; l2, i2, d2 = cracks(A * V(1., 1.2, .85), .021, 23, .22, .12); dm = smooth(.02, .5, d2); ck = hd * smooth(.56, .36, q[:, 2]); c = mix(c, X('#e8a28c'), ck * .26 * (i2 > .80)); c = mix(c, X('#40205a'), ck * .34 * (i2 < .20)); c = c * (1 + ck * (.34 * (i2 - .5) + .14 * dm - .08))[:, None]; c = mix(c, c * V(.50, .34, .52), l2 * ck * .75); h = h + ck * .0036 * dm      # an old hide: small matt plates, laid like the stones of a wall
        l4, i4_, d4 = cracks(A * V(1., 1.1, .9), .066, 57, .24, .10); big = ck * smooth(-.06, .03, q[:, 1] + .05 * w) * smooth(.40, .26, q[:, 2]); c = c * (1 + big * (.22 * (i4_ - .5)))[:, None]; c = mix(c, c * V(.36, .26, .42), l4 * big * .85); h = h + big * (.0055 * smooth(.02, .45, d4) - .002 * l4)      # larger ones on brow and forehead
        rd_ = lambda Q, f, s_: 1 - np.abs(2 * noise3(Q + s_, f, 3) - 1); fold = lambda x_: (smooth(.925, .985, x_), smooth(.80, .925, x_) * (1 - smooth(.925, .985, x_)))      # wrinkles: thin dark lines with a swollen edge
        ck2 = hd * smooth(.50, .34, q[:, 2]) * smooth(.06, -.03, q[:, 1]) * smooth(-.34, -.18, q[:, 2]); nk2 = smooth(.0, -.16, q[:, 2]) * (A[:, 1] > .30) * lg; Q1 = A @ rot(-22, 0, 0) * V(.9, 1.5, .42); L1, s1 = fold(rd_(Q1, 7.5, 3.)); L2, s2_ = fold(rd_(A * V(1., 1.25, .8), 21., 9.)); L3, s3_ = fold(rd_(A * V(.7, .35, 1.6), 8., 15.))
        wr_ = np.clip(L1 * ck2 + .50 * L2 * (.45 + .55 * hd) + L3 * nk2, 0, 1); wl_ = np.clip(s1 * ck2 + .4 * s2_ * hd + s3_ * nk2, 0, 1); c = c * (1 - .56 * wr_ + .10 * wl_)[:, None]; h = h - .0060 * L1 * ck2 - .0024 * L2 - .0070 * L3 * nk2 + .0026 * wl_; r = np.minimum(r + .10 * wr_, .95)
        c, h, r = ek.eyeskin(c, h, r, A, N, q, EO, ED, hd, .015, ('#43214f', '#6c3672'), ('#94507c', '#cc7c88'), '#2a1234', size=(.112, .102, .112), u0=(.080, .073), folds=(1.10, 1.36, 1.64), deep=.0040)
        # the beak: horn that grew ring by ring, worn pale at the tip, with pores and old scratches
        x_ = np.abs(q[:, 0]); bn = noise3(A, 11., 3) - .5; bk = smooth(.318, .352, q[:, 2] + .05 * bn - .10 * smooth(.0, .10, q[:, 1]) + .16 * smooth(.02, -.10, q[:, 1]) * smooth(.30, .36, q[:, 2]) * 0) * hd; dt = np.linalg.norm((q - TIP) * V(.9, 1.15, 1.), axis=1); u_ = dt / .0150 + 1.5 * bn + .5 * noise3(A, 30., 2); gl_ = .5 + .5 * np.cos(u_ * 6.283); gr = smooth(.34, .02, gl_) * (.45 + .55 * noise3(A + 7, 9., 2)); st_ = noise3(q * V(70., 70., 9.), 1., 2) - .5; cb = ramp(['#fff0cf', '#f0cf98', '#c98f6a', '#7d4a58', '#4c2a4a'], np.clip(dt / .27 + .16 * bn + .22 * st_, 0, 1))
        _, i4, e4 = cracks(A, .017, 41, .25); po = smooth(.60, .40, 1 - np.clip(e4, 0, 1)) * (i4 > .62) * smooth(.05, .11, dt); sc = smooth(.80, .88, noise3(q @ rot(0, 0, 35) * V(16., 130., 16.), 1., 2)); cb = cb * (1 - .42 * gr - .50 * po)[:, None]; cb = mix(cb, X('#fff4da'), sc * .45); ed_ = np.exp(-((dy_ := (P[:, 1] - s.my(P)) / s.H) - .016) ** 2 / .012 ** 2); cb = mix(cb, X('#ffeccb'), ed_ * .35 * (np.abs(st_) > .08)); nk_ = dn < 1.5
        c = mix(c, np.where(nk_[:, None], cb * lerp(.25, 1., smooth(.7, 1.3, dn))[:, None], cb), bk * smooth(.004, .010, np.abs(dy_))); h = h * (1 - .8 * bk) + bk * (-.0030 * gr - .0026 * po + .0012 * st_ - .0016 * sc); r = lerp(r, .58 + .25 * gr, bk); c = c * (1 - .45 * np.exp(-((bk - .5) / .28) ** 2))[:, None]
        c, h, r, e = ek.lichen(c, h, r, e, A, LICH, ['#4a6b4c', '#98ad74', '#e6dfa0']); c, h, r, e = ek.seat(c, h, r, e, A, N, SEAT, .036, dark='#1c0d26', cols=['#28482c', '#567f3c', '#9cbd57', '#d8e08c'], mortar='#c99a86'); return c, h, r, e
def ramp3(y): return mix(mix(X('#6a4378'), X('#c0607a'), smooth(.02, .58, y)), mix(X('#e29076'), X('#f8c68e'), smooth(1.0, 1.4, y)), smooth(.55, 1.05, y))
def stonepaint(P, N, c, R, h, id, tone=0., hue=None, lit=1., y0=None, ax=2):
    """Colour runs up the wall like an evening. Faces that look inwards catch the light of the core."""
    q = (P - c) @ R; t = np.clip(.5 - q[:, ax] / (2 * h[ax]), 0, 1); w = noise3(P, 5., 3) - .5; g = noise3(P, 26., 2) - .5; yy = (P[:, 1] if y0 is None else y0 + q[:, 1]) + .16 * (id - .5) + .10 * w; b = ramp3(yy) if hue is None else mix(X(hue[0]), X(hue[1]), smooth(-h[1], h[1], q[:, 1] + .03 * w)); u5 = (id * 7.31) % 1; b = mix(b, X('#8a7a92') if u5 < .5 else X('#c9a27c'), .34 * smooth(.62, .95, abs(2 * u5 - 1)) * np.ones(len(P))); q7 = q / V(*h).min(); bed = np.sin((q[:, 1] + .35 * q[:, 0] * (id - .5)) * 6.283 / .030 + 9 * noise3(P, 9., 2) + 40 * id); g3 = noise3(P + 5, 60., 2) - .5; cl_ = noise3(P * V(1, 1, 1) + 19 * id, 13., 2) - .5; b = b * (1 + tone + .30 * (id - .5) + .26 * w + .42 * g + .34 * g3 + .30 * cl_ + .10 * bed * (id > .35))[:, None]
    ed = np.sort(np.abs(q) / h, 1)[:, 1]; b = mix(b, mix(b, X('#f3dcc0'), .5), smooth(.80, .95, ed) * smooth(.02, .16, w + .5 * g) * .7); b = b * (1 - .18 * smooth(.62, .52, ed) * smooth(.40, .50, ed))[:, None]; nq = np.abs(q) / h; raw = smooth(2.34, 2.58, nq.sum(1) + .10 * g); b = mix(b, mix(b, X('#e9cfae'), .55) * (1 + .5 * g)[:, None], raw * .75); fr = 1 - smooth(.35, .62, t); e1 = np.maximum(nq[:, 0], nq[:, 3 - ax]); jm = smooth(.66, 1.02, e1 + .60 * w + .35 * g) * smooth(.45, .58, noise3(P + 11, 2.7, 3) + .10 * N[:, 1]) * fr * (.9 if hue is None else .6); pit = smooth(.70, .80, noise3(P + 2, 30., 2)); b = b * (1 - .42 * pit)[:, None]; crk = smooth(.965, .992, 1 - np.abs(2 * noise3(P + 31 * id, 7.5, 3) - 1)) * (id > .45); b = b * (1 - .55 * crk)[:, None]
    mo = smooth(.60, .74, noise3(P, 3.6, 3) + .16 * N[:, 1] + .10 * w) * smooth(-.5, .2, N[:, 1] + .6 * w) * (1. if hue is None else .55 * (N[:, 1] > .3)) * smooth(1.50, 1.1, P[:, 1]); b = mix(b, ramp(['#28482c', '#567f3c', '#9cbd57', '#d8e08c'], np.clip(.40 + 1.0 * g + .8 * w, 0, 1)), np.maximum(mo * .85, jm * .92)); mo = np.maximum(mo, jm); b = b * (1 - .58 * smooth(.30, .72, t))[:, None]; k = smooth(.78, 1.04, t) * lit * (1 - mo); b = mix(b, X('#2aa79c'), k * .55); return b, .0065 * g + .005 * w + .0040 * g3 + .0050 * cl_ + .0016 * bed * (id > .35) + mo * (.003 + .007 * g) - .005 * pit - .006 * crk, np.full(len(P), .86) + .10 * mo, X('#2fc9bb') * (k * .30)[:, None]
def panepaint(P, N, c, R, h, dim=1.):
    """dim 1: a window with a lamp behind it, 0: an open gate, 2: a window in the lost wall, 3: the furnace in the tail."""
    q = (P - c) @ R; v = q[:, 1] / h[1]; u = q[:, 0] / h[0]; ca, cb = [('#d8640f', '#ffe9a6'), ('#d8640f', '#ffe9a6'), ('#5fb4cc', '#effffa'), ('#0d4a56', '#9ff5e6')][int(dim)]; b = mix(X(ca), X(cb), np.exp(-(u / .8) ** 2 - ((v + .25) / .8) ** 2)); b = b * (1 if dim > .5 else .72); bar = np.maximum(smooth(.15, .09, np.abs(u)), smooth(.11, .06, np.abs(v + .1))) * (dim == 1); b = mix(b, X('#4a2a50'), bar); return b, 0 * v, np.full(len(P), .4), b * ((1 - bar) * (.55, 1., .5, .75)[int(dim)])[:, None]
K = Wall('earth_02'); b = K.b; B = b.bone; K.shade = (.56, .46, .66); K.alive = .5; SAF = ('#c6673c', '#f3b752')
EYES['guard'] = [(-1.02, -.14), (-.66, .20), (-.06, .30), (.56, .25), (1.02, .0), (.84, -.42), (.34, -.74), (-.26, -.76), (-.80, -.46)]
# ================================================================ body: a low broad core on four short columns
H = K.H = 1.22; K.S, K.L, K.G, K.leg = 1.0, .9, .3, .5; K.hc = V(0, .74, 1.50); h = K.h; hq = lambda P: (abx(P) - K.hc) / H; N = [V(0, .66, .84), V(0, .69, 1.10)]; K.nk = N; K.nb = N[0]; NT = 5
T = K.tail = [V(0, .66, -1.12), V(0, .67, -1.40), V(0, .67, -1.67), V(0, .67, -1.93), V(0, .67, -2.18), V(0, .67, -2.42)]
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .62, -.55]); B('spine', 'hips', [0, .64, -.05]); B('chest', 'spine', [0, .62, .42]); B('neck', 'chest', N[0]); B('head', 'neck', h(0, -.02, -.24)); B('jaw', 'head', h(0, -.13, -.02)); p = 'hips'
for i in range(NT): p = B(f'tail{i}', p, T[i])
F_ = [V(.48, .50, .50), V(.575, .330, .46), V(.565, .170, .54), V(.565, .07, .555)]; R_ = [V(.48, .52, -.62), V(.590, .350, -.50), V(.575, .185, -.64), V(.575, .07, -.62)]; K.fr, K.bk = F_, R_
for q, c in ((-1, 'L'), (1, 'R')):
    m = V(q, 1, 1)
    for i, z in enumerate('abc'): B('f' + z + c, 'chest' if i == 0 else 'f' + 'abc'[i - 1] + c, F_[i] * m)
    for i, z in enumerate('abc'): B('b' + z + c, 'hips' if i == 0 else 'b' + 'abc'[i - 1] + c, R_[i] * m)
b.ell('hips', [0, .66, -.46], [.690, .420, .74], .14); b.ell('spine', [0, .66, -.05], [.700, .400, .80], .14); b.ell('chest', [0, .64, .36], [.650, .370, .62], .14); b.slab('neck', V(0, .66, .78), N[1], .360, .300, V(0, 1, 0), .84, .14); b.slab('neck', N[1], h(0, -.02, -.10), .300, .290, V(0, 1, 0), .84, .12)
TR = [.260, .185, .150, .125, .110, .105]
for i in range(NT): b.slab(f'tail{i}', T[i], T[i + 1], TR[i], TR[i + 1], V(0, 1, 0), .90, .08)
b.slab('hips', V(0, .66, -.80), T[0], .44, TR[0], V(0, 1, 0), .80, .16); K.freeze(); CORE = K.base
b.cap('faR', F_[0], F_[1], .205, .165, .10); b.cap('fbR', F_[1], F_[2], .165, .142, .06); b.cap('fcR', F_[2], F_[3], .145, .158, .05); b.cap('baR', R_[0], R_[1], .240, .185, .10); b.cap('bbR', R_[1], R_[2], .180, .148, .06); b.cap('bcR', R_[2], R_[3], .150, .162, .05); NAILS = []
for bone, j, n_ in (('fcR', F_[3], 3), ('bcR', R_[3], 3)):
    c = V(j[0], .055, j[2] + .020); b.ell(bone, c, V(.185, .075, .180), .05)
    for a in (-.72, 0, .72): d = V(np.sin(a), 0, np.cos(a)); q = c + d * V(.140, 0, .140); b.ell(bone, q, V(.066, .058, .066), .022, rot(0, np.degrees(a))); NAILS.append((bone, q + d * .034, a))
# ================================================================ head: broad and soft, heavy cheeks, a short blunt beak that almost smiles
c_, e_ = K._c, K._e
e_('head', (0, .020, -.060), (.310, .195, .250), .06); e_('head', (0, -.030, .150), (.270, .160, .260), .08); e_('head', (.205, -.080, -.020), (.130, .110, .190), .07); b.slab('head', h(0, -.050, .24), h(0, -.092, .475), .195 * H, .122 * H, V(0, 1, .20), .62, .08 * H); e_('head', (0, -.096, .488), (.100, .060, .060), .04); c_('head', (0, -.004, .350), (0, -.058, .512), .030, .024, .045); e_('head', (.080, -.028, .420), (.044, .036, .060), .035)
b.slab('jaw', h(0, -.175, -.04), h(0, -.180, .38), .235 * H, .125 * H, V(0, 1, 0), .36, .06 * H); e_('jaw', (0, -.180, .430), (.096, .042, .062), .04)
K.nz = .60; K.freeze(); NO, NN = K.hit(h(.075, -.035, .38), V(.60, .16, 1.), .4); NO_ = (NO - K.hc) / H; b.cut('head', NO, V(.018, .013, .022) * H, .010 * H, align(NN)[:, [0, 2, 1]]); K.mouth(-.142, .15, .62, .0060, .34, 2., .035)
c_('head', (0, -.074, .512), (0, -.162, .566), .040, .011, .035); c_('head', (0, -.044, .516), (0, -.030, .566), .019, .006, .016); K.freeze()      # the beak ends in a small hook, and the egg tooth it broke its shell with never fell off
for z_, y_, r_ in ((.405, .010, .013), (.452, .008, .017), (.330, .008, .010)): p, n = K.hit(h(0, (K.my(h(.10, 0, z_)[None])[0] - K.hc[1]) / H + y_, z_), V(1, 0, .12), .5); b.cut('head', p, V(r_, r_ * .9, r_ * 1.3) * H, .004 * H, rot(20 * z_ * 9, 0, 30))      # chips along the edge
TIP = V(0, -.100, .570)
ED = unit(V(.78, .14, .62)); p, n = K.hit(h(0, .028, .100), ED, .6); EO = (p - K.hc) / H; print('eye', EO.round(3), n.round(2)); b.cut('head', h(*(EO + ED * .008)), V(.079, .030, .066) * H, .024 * H, align(ED)); b.ell('head', h(*(EO - ED * .064)), V(.082, .046, .070) * H, .006 * H, align(ED)); K.freeze()
K.look('guard', at=tuple(EO - ED * .009), look=tuple(ED), size=.068, tilt=-3, lid=.021, lash='#38204a'); D0 = K.dec[-1]; D0['paint'] = dict(lash='#38204a', edge=.045); FULL = K.base
# ================================================================ the rampart: an oval wall, three courses and battlements, four towers, gates front, back and at both sides
WA, WB, WZ, WE = .845, 1.12, -.09, .80
def oval(a, off=0.): s_, c = np.sin(a), np.cos(a); return V((WA + off) * np.sign(s_) * abs(s_) ** WE, 0, WZ + (WB + off) * np.sign(c) * abs(c) ** WE)
AA = np.linspace(0, np.pi, 1200); OV = np.array([oval(a) for a in AA]); AL = np.r_[0, np.cumsum(np.linalg.norm(np.diff(OV, axis=0), axis=1))]; at = lambda s_: np.interp(s_, AL, AA)
def frame(a, lean=0.): t = unit(oval(a + .004) - oval(a - .004)); o = unit(np.cross(t, V(0, 1, 0))); o = o if np.dot(o, oval(a) - V(0, 0, WZ)) > 0 else -o; up = unit(V(0, 1, 0) - o * lean); out = unit(np.cross(np.cross(up, V(0, 1, 0)) if 0 else t, up)); out = out if np.dot(out, o) > 0 else -out; return np.stack([np.cross(up, out), up, out], 1)
zbone = lambda z: 'chest' if z > .28 else 'spine' if z > -.42 else 'hips'
LIFT = lambda z: np.interp(z, [-1.2, -.6, .1, .7, 1.0], [.02, .06, .02, -.03, -.02])
TW = {'f': (np.radians(37), .165, 1.34, 'chest', 'ring0'), 'b': (np.radians(146), .200, 1.52, 'hips', 'ring1')}; s_of = lambda a: np.interp(a, AA, AL)
KEEP = [(s_of(TW['f'][0]), .185), (s_of(TW['b'][0]), .215)]; SG0 = s_of(np.radians(88)); GR = .150; GY = .620
def free(s0, s1): return all(s1 < c - r * .92 or s0 > c + r * .92 for c, r in KEEP)
def spans():
    """The stretches of wall between the towers."""
    e = [(0., KEEP[0][0] - KEEP[0][1])] if 0 else []; return e + [(KEEP[0][0] + KEEP[0][1], KEEP[1][0] - KEEP[1][1])]
WQ = ((-.50, .700, .020), (-.36, .905, .018), (.35, .905, .018), (.50, .690, .021), (.64, .910, .018), (-.62, .905, .018)); MISS = (.0, .03, .05, .08, .11, .20)
CO = [(.455, .118, .168, .100), (.573, .112, .160, .096), (.685, .108, .152, .092), (.793, .103, .145, .087), (.896, .098, .138, .083), (.994, .094, .131, .078)]      # base height, height, length, half depth
for (s0, s1) in spans():
    for ci, (y0, hh, ln, dp) in enumerate(CO):
        cs_ = [s0]
        while s1 - cs_[-1] > ln * .55: x_ = cs_[-1]; cs_.append(min(s1, x_ + ln * rng.uniform(.62, 1.38) * lerp(.66, 1.08, smooth(.02, .34, min(x_ - s0, s1 - x_, abs(x_ - SG0) - .10)))))
        cs_[-1] = s1
        for a0, a1 in zip(cs_[:-1], cs_[1:]):
            if a1 - a0 < .04: continue
            m = (a0 + a1) / 2; a = at(m); o = oval(a, -.015 * ci); y = y0 + hh / 2 + LIFT(o[2]); hw = (a1 - a0) / 2 - .0085; gh = GR * 1.62 if y0 + hh / 2 < GY + .05 else np.sqrt(max(0., .262 ** 2 - (y0 + hh / 2 - .02 - GY) ** 2))
            if gh > .02:      # room for the side gate
                g0, g1 = SG0 - gh, SG0 + gh
                if a0 > g0 and a1 < g1: continue
                if a0 < g1 and a1 > g0:
                    if m < SG0: a1 = min(a1, g0)
                    else: a0 = max(a0, g1)
                    if a1 - a0 < .035: continue
                    m = (a0 + a1) / 2; a = at(m); o = oval(a, -.015 * ci); hw = (a1 - a0) / 2 - .0085
            if rng.random() < MISS[ci] and min(max(abs(m - SG0 - q) / .13, abs(y - LIFT(o[2]) - y_) / .10) for q, y_, _ in WQ) > 1: continue      # fallen out long ago
            Rm = frame(a, .16); K.block(o + V(0, y, 0) + Rm[:, 2] * rng.uniform(-.018, .018), Rm @ rot(*rng.uniform(-3.2, 3.2, 3)), (hw, hh / 2 * rng.uniform(.90, .99) - .006, dp), zbone(o[2]), chip=.34)
    n = int(round((s1 - s0) / .118)); w = (s1 - s0) / n
    for k in range(n):      # battlements
        if k % 2 or rng.random() < .16: continue
        a = at(s0 + (k + .5 + rng.uniform(-.10, .10)) * w); o = oval(a, -.095); y = 1.100 + .056 + LIFT(o[2]); Rm = frame(a, .16); bh = .054 * rng.choice([1., 1., .82, .55]); K.block(o + V(0, y - .054 + bh, 0), Rm @ rot(*rng.uniform(-4, 4, 3)), (w * rng.uniform(.44, .58), bh, .052), zbone(o[2]), hue=SAF, lit=.7, tap=-.10, chip=.45)
def arch(c, R, r, w_, dep, nb, legs, bone, mirror=True, hue=None, half=np.pi / 2, lh=.17, lit=1.):
    """A gate: wedge stones round an opening of radius r, and door posts."""
    for k in range(nb):
        t = (k + .5) / nb * 2 * half - half; d = R[:, 0] * np.sin(t) + R[:, 1] * np.cos(t); u = np.cross(d, R[:, 2]); m = r + w_ / 2
        if not mirror and np.sin(t) < -1e-6 : continue
        K.block(c + d * m, np.stack([u, d, R[:, 2]], 1), (m * half / nb - .008, w_ / 2, dep * (1.12 if k == nb // 2 and nb % 2 else 1)), bone, mirror or np.sin(t) > 1e-6, tap=(w_ / 2) / m, hue=hue if hue else (SAF if k == nb // 2 and nb % 2 else None), lit=lit)
    for j in range(legs):
        for q in (-1, 1) if mirror else (1,): K.block(c + R[:, 0] * q * (r + w_ / 2) - R[:, 1] * (lh * (j + .5)), R, (w_ / 2 - .004, lh / 2 - .009, dep), bone, True, lit=lit)
def pane(c, R, w, hh, bone, mirror=True, n=8, dim=1.):
    """The light in an opening: an arch-shaped plate."""
    a = np.linspace(0, np.pi, n); pts = [(-w, -hh)] + [(-w * np.cos(t), hh - w + w * np.sin(t)) for t in a] + [(w, -hh)]; v = np.array([V(*c)] + [V(*c) + R[:, 0] * x + R[:, 1] * y for x, y in pts]); m = len(pts); f = np.array([[0, 1 + (k + 1) % m, 1 + k] for k in range(m)]); nn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (nn @ R[:, 2]).sum() > 0 else f[:, ::-1]; K.mesh7(v, f, bone, mirror, panepaint, c=V(*c), R=R, h=V(w, hh, 1), dim=dim)
def window(c, R, w, hh, bone, mirror=True, hue=('#8a4a78', '#ffc98e')):
    """A small lit window with a raised stone frame. c on the face of the wall."""
    pane(c + R[:, 2] * .006, R, w, hh, bone, mirror); a = np.linspace(0, np.pi, 7); I = [(-w, -hh)] + [(-w * np.cos(t), hh - w + w * np.sin(t)) for t in a] + [(w, -hh)]; g = w * .42; O = [(-w - g, -hh)] + [(-(w + g) * np.cos(t), hh - w + (w + g) * np.sin(t)) for t in a] + [(w + g, -hh)]; m = len(I); P3 = lambda q, z: np.array([c + R[:, 0] * x + R[:, 1] * y + R[:, 2] * z for x, y in q]); v = np.vstack([P3(I, -.004), P3(I, g * .7), P3(O, g * .7), P3(O, -.004)]); f = []
    for l in range(3):
        for k in range(m - 1): i0, i1, j0, j1 = l * m + k, l * m + k + 1, (l + 1) * m + k, (l + 1) * m + k + 1; f += [[i0, i1, j1], [i0, j1, j0]]
    f = np.array(f); nn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); k = m - 1; f = f if (nn[2 * k:4 * k] @ R[:, 2]).sum() > 0 else f[:, ::-1]; K.mesh7(v, f, bone, mirror, stonepaint, c=V(*c), R=R, h=V(w + g, hh + g, g), id=.7, hue=hue, lit=0.); K.block(c - R[:, 1] * (hh + g * .45) + R[:, 2] * g * .45, R, (w * 1.75, g * .55, g * 1.0), bone, mirror, hue=hue, lit=0., jit=0)
# ---- side gates: an arch, light inside, two steps down
a = at(SG0); Rm = frame(a, .10); o = oval(a, .012); gz = zbone(o[2]); GC = o + V(0, GY + LIFT(o[2]), 0); arch(GC, Rm, GR, .080, .120, 11, 2, gz, lh=.076); pane(GC - V(0, .055, 0) - Rm[:, 2] * .055, Rm, GR, GR + .055, gz, n=12, dim=0.)
for q in (-1, 1):      # the doors stand open
    Rd = Rm @ rot(0, q * 62); K.block(GC + Rm[:, 0] * q * (GR + .010) - V(0, .045, 0) + Rm[:, 2] * .165, Rd, (.066, .135, .013), gz, hue=('#7a3a6a', '#e8923e'), lit=0., jit=.02)
for j in range(2): K.block(GC + Rm[:, 2] * (.070 + .085 * j) - V(0, .178 + .050 * j, 0), Rm, (GR * (1.02 + .22 * j), .022, .046), gz, hue=('#a4547a', '#ffc98e'), lit=.5, jit=.02)
for q, y_, w_ in WQ:     # windows between gate and towers, all of them lit
    a = at(SG0 + q); o = oval(a, -.030); Rm = frame(a, .16); window(o + V(0, y_ + LIFT(o[2]), 0) + Rm[:, 2] * .098, Rm, w_, w_ * 1.65, zbone(o[2]))
# ---- towers
def split(ys, hh): return [(a0 + (a1 - a0) * i / m, a0 + (a1 - a0) * (i + 1) / m, f) for a0, a1, f in ys for m in [max(1, int(round((a1 - a0) / hh)))] for i in range(m)]
def tower(c, R, r, ys, k, bone, ring, a_win=(), crown=1.30, mirror=True, hue=None, y0=None, lit=1., mer=6, lamp=False, tw=0., nodraw=None):
    """Drum of k stones a course; ys: list of (bottom, top, radius factor). The crown spreads and carries the battlements, on a bone of its own."""
    ax = R[:, 1]
    for li, (a0, a1, f) in enumerate(ys):
        for j in range(k):
            t = (j + .5 * (li % 2)) / k * 6.283 + tw; d = R[:, 0] * np.sin(t) + R[:, 2] * np.cos(t); u = np.cross(ax, d); rr = r * f
            if (nodraw and nodraw(li, t)) or (li > 1 and hue is None and r > .12 and rng.random() < .045): continue
            K.block(c + ax * (a0 + a1) / 2 + d * (rr - .042 + rng.uniform(-.006, .008)), np.stack([u, ax, d], 1), (rr * np.tan(np.pi / k) * .93, (a1 - a0) / 2 - .0075, .048 + .10 * r), bone, mirror, hue=hue, y0=None if y0 is None else y0 + (a0 + a1) / 2, lit=lit, jit=.035)
    top = ys[-1][1]; B(ring, bone, c + ax * top) if not mirror else [B(ring + q, bone, (c + ax * top) * V(m, 1, 1)) for q, m in (('L', -1), ('R', 1))]; rb = ring if not mirror else ring + 'R'; rr = r * crown
    for j in range(k): t = (j + .5) / k * 6.283 + tw; d = R[:, 0] * np.sin(t) + R[:, 2] * np.cos(t); u = np.cross(ax, d); K.block(c + ax * (top + .045) + d * (rr - .055), np.stack([u, ax, d], 1), (rr * np.tan(np.pi / k) * .94, .036, .062 + .06 * r), rb, mirror, tap=.10, hue=hue or ('#d0637a', '#f2a07a'), y0=None, lit=lit, jit=.02)
    for j in range(mer): t = (j + .5) / mer * 6.283 + tw; d = R[:, 0] * np.sin(t) + R[:, 2] * np.cos(t); u = np.cross(ax, d); K.block(c + ax * (top + .092 + r * .30) + d * (rr - .045), np.stack([u, ax, d], 1), (rr * np.tan(np.pi / mer) * .56, r * .29, .036 + .04 * r), rb, mirror, tap=-.10, hue=SAF, lit=.6, jit=.03)
    n = 12; t = np.arange(n) / n * 6.283; v = np.concatenate([[c + ax * y + (R[:, 0] * np.sin(q) + R[:, 2] * np.cos(q)) * f for q in t] for y, f in ((ys[0][0] + .02, r * ys[0][2] * .72), (top, r * ys[-1][2] * .74), (top + .07, rr * .70), (top + .075, .002))]); f = np.array([z for l in range(3) for j in range(n) for z in ([l * n + j, l * n + (j + 1) % n, (l + 1) * n + j], [l * n + (j + 1) % n, (l + 1) * n + (j + 1) % n, (l + 1) * n + j])]); nn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (nn[:2 * n] * (v[f[:2 * n]].mean(1) - c - ax * ys[0][0])).sum() > 0 else f[:, ::-1]; K.mesh7(v, f, bone, mirror, corepaint, y1=0.)
    for (y, t, w, hh, f) in a_win: d = R[:, 0] * np.sin(t) + R[:, 2] * np.cos(t); u = np.cross(ax, d); window(c + ax * y + d * (r * f + .010 + .10 * r), np.stack([u, ax, d], 1), w, hh, bone, mirror)
def corepaint(P, N, y1): w = noise3(P, 8., 2) - .5; b = mix(X('#0f2c38'), X('#239a92'), smooth(.42, .78, .5 + w)); return b, 0 * w, np.full(len(P), .7), b * .26
for key, (a, r, top, bone, ring) in TW.items():
    o = oval(a, -.045); L_ = LIFT(o[2]); th = np.arctan2(o[0], o[2] - WZ); Rm = rot(0, np.degrees(th)); lv = [(.44, .64, 1.10), (.64, .84, 1.0), (.84, 1.03, .96), (1.03, top - .02, .95)]; ys = [(q + L_, z + L_, f) for q, z, f in lv]; tower(o, Rm, r, split(ys, .096), 11, bone, ring, mer=8, a_win=[(y_ + L_, t, w_, w_ * 1.65, .96) for y_, w_, t in ((.735, .021, .30), (.735, .021, 1.30), (.935, .024, -.10), (.935, .024, .80), (.935, .021, 1.60), (1.14, .021, .35), (1.14, .021, 1.25)) + (((1.31, .024, .80), (1.31, .021, -.10)) if key == 'b' else ())])
# ---- front gate round the neck, back gate over the tail
arch(V(0, .715, .985), rot(-8), .400, .125, .110, 17, 4, 'chest', mirror=False, lh=.078, half=np.pi / 2); arch(V(0, .700, -1.185), rot(6) @ np.diag([1., 1., -1.]) @ np.diag([-1., 1., 1.]), .285, .115, .100, 13, 3, 'hips', mirror=False, lh=.080)
# ---- the court on its back: paving that follows the arch of the spine
for i, z in enumerate(np.linspace(.74, -.94, 8)):
    for j, (x, w) in enumerate(((0., .118), (.262, .118), (.505, .100))):
        zz = z + (.0 if j != 1 else .02)
        if abs(x) > .45 and (z > .55 or z < -.75): continue
        p = V(x, 1.6, zz); t = np.linspace(0, 1.2, 400); q = p - V(0, 1, 0) * t[:, None]; k = np.argmax(field(CORE, q) < 0); p = q[k]; n = grads(CORE, p[None])[0]; n = n / np.linalg.norm(n); f_ = unit(V(0, 0, 1) - n * n[2]); K.block(p + n * (.045 + .012 * rng.random()), np.stack([np.cross(n, f_), n, f_], 1) if 0 else np.stack([np.cross(f_, n), n, f_], 1) @ np.eye(3), (w, .034, .108), zbone(zz), x > .01, hue=('#b0567c', '#f0a07c') if (i + j) % 3 else ('#c8643e', '#ffbe52'), lit=1., ax=1, tone=.02)
# ---- the town: little houses climb the arch of its back, a stair runs up the wall, and the oldest tree of all stands in the middle
def ground_at(x, z): t = np.linspace(0, 1.2, 400); q = V(x, 1.6, z) - V(0, 1, 0) * t[:, None]; return q[np.argmax(field(CORE, q) < 0)] + V(0, .075, 0)
ROOF = [('#a83f34', '#f08a4a'), ('#d9763a', '#ffc24a'), ('#8c3a5e', '#e0707c'), ('#2a7f86', '#7fdccb')]
def house(x, z, w, d, hh, yaw, roof, bone):
    g_ = ground_at(x, z); R = rot(0, yaw); K.block(g_ + V(0, hh / 2, 0), R, (w, hh / 2 + .02, d), bone, False, hue=('#c98a74', '#ffe0b4'), lit=0., jit=.03, tone=.02); q = [(-w * 1.22, 0), (0, w * 1.15), (w * 1.22, 0)]
    v = np.array([g_ + V(0, hh, 0) + R @ V(a, b_, s_ * d * 1.20) for s_ in (-1, 1) for a, b_ in q]); f = ek.outer(v, np.array([[0, 1, 2], [3, 5, 4], [0, 3, 4], [0, 4, 1], [1, 4, 5], [1, 5, 2], [0, 2, 5], [0, 5, 3]])); v, f = ek.harden(v, f)
    def tiles(P, N, **k): q_ = (P - g_) @ R; u = ((q_[:, 1] - hh) / .019) % 1; w_ = noise3(P, 30., 2) - .5; c = mix(X(ROOF[roof][0]), X(ROOF[roof][1]), np.clip((q_[:, 1] - hh) / (w * 1.15) + .5 * w_, 0, 1)); return c * (1 - .40 * smooth(.30, .0, u))[:, None], .003 * u, np.full(len(P), .85), c * 0
    K.mesh7(v, f, bone, False, tiles)
    for s_ in (-1, 1):      # a lit window or two on every side
        pane(g_ + R @ V(0, hh * .56, s_ * d * 1.06), R @ rot(0, 0 if s_ > 0 else 180), w * .24, hh * .20, bone, False, n=5)
        for o_ in ((-.45, .45) if d > .050 else (0.,)): pane(g_ + R @ V(s_ * w * 1.06, hh * .56, o_ * d), R @ rot(0, 90 * s_), d * .20 if d > .05 else w * .24, hh * .20, bone, False, n=5)
for i, (x, z, w, d, hh, yaw, rf) in enumerate(((.46, .50, .058, .070, .150, 20, 0), (.24, .60, .052, .064, .170, -12, 1), (-.10, .62, .056, .066, .180, 8, 2), (-.40, .54, .060, .070, .150, -24, 1), (.55, .24, .056, .068, .170, 84, 1), (.30, .30, .062, .082, .230, 12, 2), (.02, .34, .058, .070, .250, 78, 0), (-.30, .28, .062, .080, .220, -8, 3), (-.55, .20, .056, .066, .170, 92, 0), (.54, -.02, .054, .064, .180, 76, 3), (.34, .04, .058, .066, .240, -20, 0), (-.32, .00, .060, .068, .240, 14, 1), (-.54, -.12, .056, .070, .180, 96, 2), (.56, -.30, .056, .068, .170, 98, 0), (.40, -.52, .060, .072, .200, 24, 2), (.12, -.66, .058, .068, .190, -10, 1), (-.18, -.62, .060, .074, .200, 16, 0), (-.46, -.42, .058, .068, .180, -30, 3), (.10, -.88, .050, .060, .150, 6, 3), (-.30, -.86, .050, .060, .140, -14, 2))): os.environ.get('HEAD') or house(x, z, w, d, hh, yaw, rf, zbone(z))
ek.tree(K, lambda v, f, fn, bone, mirror=False: K.mesh7(v, f, bone, mirror, fn), ground_at(.04, -.24) - V(0, .04, 0), .66, 'spine', seed=5, lean=(.10, -.22), cols=['#22402a', '#4a7a36', '#9cc04e', '#eaf08a'], lumps=7)
NST = 13; ST0, ST1 = SG0 + .30, KEEP[1][0] - KEEP[1][1] + .02
for i in range(NST):      # the stair up the outside of the wall
    t = i / (NST - 1); a = at(lerp(ST0, ST1, t)); o = oval(a, .100); Rm = frame(a, .16); K.block(o + V(0, lerp(.500, 1.070, t) + LIFT(o[2]), 0), Rm, ((ST1 - ST0) / NST * .60, .020, .060), zbone(o[2]), hue=('#c8643e', '#ffcf7a'), lit=.25, jit=.02)
# ================================================================ cuffs of stone round the legs, a sleeve of stone round the tail
for bone, J0, J1, y, r in (('fbR', F_[1], F_[2], .250, .205), ('bbR', R_[1], R_[2], .265, .220)):
    for j in range(24):
        t = (j % 12 + .5 * (j // 12) + rng.uniform(-.10, .10)) / 12 * 6.283; d = V(np.sin(t), 0, np.cos(t)); yy = y + (-.040, .040)[j // 12] + rng.uniform(-.005, .005); c0 = lerp(J0, J1, np.clip((J0[1] - yy) / (J0[1] - J1[1]), 0, 1)) * V(1, 0, 1) + V(0, yy, 0)
        if d[0] < -.62 or j in (4, 17): continue
        p, n = K.hit(c0, d, .5); rr = np.linalg.norm(p - c0); K.block(p + d * .008, np.stack([np.cross(V(0, 1, 0), d), V(0, 1, 0), d], 1), ((rr + .02) * np.tan(np.pi / 12) * rng.uniform(.82, .96), .034 * rng.uniform(.86, 1.05), .034), bone, True, tap=.03, jit=.06, tone=.06)
for i in range(NT):
    c = lerp(T[i], T[i + 1], .5); L_ = np.linalg.norm(T[i + 1] - T[i]); r = (TR[i] + TR[i + 1]) / 2 + .058; k = 7
    for j in range(k): t = (j + .5 * 0) / k * 6.283; d = V(np.sin(t), np.cos(t), 0); mid = j == 0; (np.sin(t) >= -1e-6) and K.block(c + d * r * V(1, .92, 1), np.stack([np.cross(V(0, 0, -1), d), V(0, 0, -1), d], 1), (r * np.tan(np.pi / k) * .90, L_ * .40, .036), f'tail{i}', not mid, tap=-.05, jit=.03, hue=(('#b0567c', '#f0a07c') if (i + j) % 2 else ('#c8643e', '#ffbe52')) if j < 2 else ('#5c3b70', '#c8627a'))
# ================================================================ the gate tower at the end of the tail. Its axis runs on from the tail, its gate looks up (forward, once the tail is raised)
CL = T[-1]; RT_ = np.stack([V(-1, 0, 0), V(0, 0, -1), V(0, 1, 0)], 1); CR = .275
tower(CL, RT_, CR, [(-.02, .12, .56), (.12, .28, .84), (.28, .39, 1.0), (.39, .50, 1.0), (.50, .61, 1.0), (.61, .72, 1.0)], 13, 'tail4', 'ring2', a_win=[(.52, t, .038, .070, 1.0) for t in (1.57, -1.57, 2.7, -2.7)], mirror=False, crown=1.26, hue=None, y0=.55, mer=7, nodraw=lambda li, t: li in (2, 3, 4, 5) and abs((t + np.pi) % 6.283 - np.pi) < .50)
Rg = RT_; gc = CL + V(0, 0, -.52) + V(0, CR - .035, 0); arch(gc, Rg, .100, .062, .070, 5, 2, 'tail4', lh=.115, hue=('#d0637a', '#ffc98e'), mirror=False) if 0 else None
for k in range(5): t = (k + .5) / 5 * np.pi - np.pi / 2; d = Rg[:, 0] * np.sin(t) + Rg[:, 1] * np.cos(t); u = np.cross(d, Rg[:, 2]); K.block(gc + d * .136, np.stack([u, d, Rg[:, 2]], 1), (.136 * np.pi / 10 - .006, .036, .080), 'tail4', False, tap=.26, hue=SAF if k == 2 else ('#d0637a', '#f7b184'))
for q in (-1, 1):
    for j in range(2): K.block(gc + Rg[:, 0] * q * .136 - Rg[:, 1] * (.060 + .118 * j), Rg, (.036, .053, .076), 'tail4', False, hue=('#b0567c', '#f0a07c'))
pane(gc - Rg[:, 1] * .070 + Rg[:, 2] * .012, Rg, .100, .172, 'tail4', False, n=12, dim=3.)
K.pal('fire', ['#1fb8ae', '#8ff8e8', '#f2fff8'], glow=(.9, 1.4), rough=.5); K.ball(CL + V(0, .0, -.86), .085, 'fire', 'ring2', mirror=False, sq=(1, 1, 1.25))
for i in range(5): t = i / 5 * 6.283 + .4; k = (.075, .055, .085, .050, .066)[i]; c = CL + V(np.sin(t) * .52, np.cos(t) * .52, -.16 - .10 * (i % 2)); B(f'orb{i}', 'tail4', c); K.block(c, rot(40 * i, 70 * i, 25 * i), (k, k * .74, k * .86), f'orb{i}', False, hue=('#b0567c', '#ffbe72') if i % 2 else ('#c8643e', '#ffd08a'))      # stones it has already pulled out of the ground circle the tower
# ================================================================ battlements for a brow, plates on the skull, small hanging towers on the cheeks
SEAT = []; LICH = [(K.hit(h(0, y_, z_), V(1, -.05, .20), .7)[0], r_) for y_, z_, r_ in ((-.074, .200, .030), (-.112, .120, .048), (-.060, -.010, .036), (-.215, .060, .042), (-.150, -.075, .056), (-.020, -.150, .044), (-.196, .180, .022), (-.090, .262, .018), (-.128, .040, .018))]
def seated(P, N, c, R, h, id, tone=0., hue=None, **k):
    """A stone of the wall that grows out of the hide: mortar at its foot, moss climbing up from the joint."""
    b_, hh, r, e = stonepaint(P, N, c, R, h, id, tone, hue, lit=0.); d = field(FULL, abx(P)); w = noise3(P, 17., 3) - .5; g = noise3(P, 60., 2) - .5; t = smooth(.030, .010, d + .03 * w); b_ = mix(b_, X('#c99a86') * (1 + .5 * g)[:, None], t); m = smooth(.085, .012, d + .15 * w); b_ = mix(b_, ramp(['#28482c', '#567f3c', '#9cbd57', '#d8e08c'], np.clip(.42 + g + .6 * w, 0, 1)), m * .9); b_ = b_ * (1 - .66 * smooth(.014, -.006, d))[:, None]; return b_, hh + m * (.004 + .007 * g), np.maximum(r, .92 * np.maximum(m, t)), e * 0
def grow(p, n, Rb, sz, mirror, **k):
    sz = np.array(sz, float); Ro = Rb[:, [0, 2, 1]] * V(1, -1, 1); c = ek.sink(K, p, n, Ro, sz[[0, 2, 1]], part=.80, most=1.7); SEAT.append((c, Rb, sz)); K.block(c, Rb, tuple(sz), 'head', mirror, paint=seated, **k); return c
BW = [(x, .185 - .95 * x * x - .25 * x) for x in np.arange(7) * .043]
for i, (x, z) in enumerate(BW):      # a low parapet that follows the brow, and a tooth on every second stone
    p, n = K.hit(h(x * .92, -.02, z), V(x * 1.1, 1., .10), .8); n = unit(n * .30 + V(x * .75, 1., -.02)); f_ = unit(V(x * 5.5, 0, 1.) - n * np.dot(V(x * 5.5, 0, 1.), n)); Rb = np.stack([np.cross(n, f_), n, f_], 1); c0 = grow(p, n, Rb, (.0230 * H, .026 * H, .032 * H), x > 0, hue=('#96546c', '#cf8f74'), jit=.02); i % 2 == 0 and K.block(c0 + n * (.026 + .029) * H, Rb, (.0245 * H, .032 * H, .024 * H), 'head', x > 0, hue=SAF, lit=0., tap=-.08, jit=.02)
for i, z in enumerate((.095, .030, -.035, -.100, -.165)):
    for j, x in enumerate(np.array((0, .078, .156, .234)) + .039 * (i % 2)):
        if (i == 0 and j > 1) or (i == 1 and j > 2): continue
        p, n = K.hit(h(x * .86, -.02, z - .10 * x), V(x * 1.7, 1., (z - .02) * .8), .8); f_ = unit(V(0, 0, 1) - n * n[2]); grow(p, n, np.stack([np.cross(f_, n), n, f_], 1), (.0355 * H, .026 * H, .0290 * H), x > 0, hue=('#b0567c', '#f0a07c') if (i + j) % 2 else ('#8c4a80', '#e88a78'), ax=1)
p, n = K.hit(h(.10, -.060, -.120), V(1, .04, -.10), .8); tc = p + V(.050, -.070, 0); tower(tc, rot(0, 78), .072, [(-.085, -.02, .42), (-.02, .055, .84), (.055, .145, 1.)], 6, 'head', 'ring3', a_win=[(.095, 0., .018, .030, .95)], crown=1.24, mer=5)
# ================================================================ the lost wall: pale light, tower after tower, thinner and thinner
def ghost(P, N, c, R, h, id, fade): q = (P - c) @ R; ed = np.sort(np.abs(q) / h, 1)[:, 1]; v = P[:, 1]; b = mix(X('#4a5fb0'), X('#45c8d0'), smooth(.0, 1.0, v)); b = mix(b, X('#b8fbe8'), smooth(.8, 1.75, v)); n1, n2 = noise3(P, 9., 3) - .5, noise3(P, 34., 2) - .5; li = smooth(.86, .985, ed + .10 * n2) * smooth(-.12, .16, n1); b = b * (1 + .5 * (id - .5) + .9 * n1 + .5 * n2)[:, None]; b = mix(b, X('#eafff6'), li * .7); return b * .42, .004 * n2, np.full(len(P), .7), b * ((.22 + .20 * n1 + .42 * li) * fade)[:, None]
def gwin(P, N, c, R, h, dim=1.): b = np.broadcast_to(X('#3a2a62'), P.shape); return b, 0 * P[:, 0], np.full(len(P), .6), b * .2
WP = catmull(np.array([(.55, 0, -2.10), (-.55, 0, -2.35), (-1.45, 0, -2.05), (-2.10, 0, -1.40), (-2.45, 0, -.55)], float), 200); WL = np.r_[0, np.cumsum(np.linalg.norm(np.diff(WP[:, [0, 2]], axis=0), axis=1))]; TOTAL = WL[-1]; print('ghost length', TOTAL.round(2))
def gp(s_): i = [np.interp(s_, WL, WP[:, k]) for k in range(3)]; j = [np.interp(s_ + .02, WL, WP[:, k]) for k in range(3)]; t = unit(V(*j) - V(*i)); return V(*i), t
GT = np.linspace(.04, .96, 5) * TOTAL; UP = V(0, 1, 0)
def sunk(c, rows): return int(round(rows * (1 - smooth(-.55, -1.75, c[0]))))      # right behind it the wall still stands deep in the ground (so nobody who walks behind it loses sight of it), further on it has risen
def lost(f, y): return rng.random() + 9 * (y < .30) < .52 * smooth(.25, 1.05, f) * (.55 + .7 * (1 - y))      # what is still remembered: the tops longest
for i, s0 in enumerate(GT):
    f = s0 / TOTAL; c, t = gp(s0); B(f'veil{i}', 'root', c); r = .235 * lerp(1., .84, f); top = lerp(1.66, 1.50, f); ny = 7; fd = lerp(1., .6, f); th0 = np.arctan2(.59 * 1, .81); kk = 8; sq = lerp(1., .80, f); S = sunk(c, 4) * top / ny
    for l in range(ny + 2):
        cr, me = l == ny, l == ny + 1; y = (l + .5) / ny * top if l < ny else top + (.045 if cr else .150); rr = r * (1.24 if l >= ny else 1.)
        for j in range(kk):
            if me and j % 2: continue
            a = (j + .5 * (l % 2 if l < ny else 0)) / kk * 6.283; d = V(np.sin(a), 0, np.cos(a)); y - S > 0 and (me or cr or not lost(f, l / ny - S / top)) and K.block(c + d * (rr - .03) + V(0, y - S, 0), np.stack([np.cross(UP, d), UP, d], 1), V(rr * np.tan(np.pi / kk) * .93 * sq, (top / ny / 2 - .008) * sq if l < ny else .036 if cr else .062, .036), f'veil{i}', False, paint=ghost, fade=fd, jit=.09, bulge=.02, ch=.15, chip=.26)
    for q in (-.62, .62): d = V(np.sin(th0 + q), 0, np.cos(th0 + q)); pane(c + d * (r * 1.02) + UP * (top * .80 - S), np.stack([np.cross(UP, d), UP, d], 1), .034, .075, f'veil{i}', False, dim=2.)
    if i < len(GT) - 1:
        s1 = GT[i + 1]; n = int(round((s1 - s0 - 2 * r) / .200))
        for k in range(n):
            sm = s0 + r + (k + .5) / n * (s1 - s0 - 2 * r); f2 = sm / TOTAL; p, t = gp(sm); o = np.cross(t, UP); hh = lerp(1.14, 1.02, f2); w = (s1 - s0 - 2 * r) / n; sq = lerp(1., .80, f2); S = sunk(p, 3) * hh / 5
            for l in range(6):
                if l == 5 and k % 2: continue
                (l + .5) / 5 * hh > S and (l >= 4 or not lost(f2, l / 5 - S / hh)) and K.block(p + V(0, (l + .5) / 5 * hh - S, 0) + t * (.25 * w * (1 if l % 2 else -1)), np.stack([t, UP, o], 1), V((w / 2 - .008) * sq, (hh / 10 - .008) * sq, .042), f'veil{i}', False, paint=ghost, fade=lerp(1., .6, f2), jit=.09, bulge=.02, ch=.15, chip=.26)
# ================================================================ grass and small ferns have taken root on top of the wall
if not os.environ.get('HEAD'):
    gt = np.random.default_rng(77)
    for i in range(30):
        s0, s1 = spans()[0]; o = oval(at(gt.uniform(s0, s1)), -.085); q = V(o[0] * gt.choice([-1, 1]), 1.066 + LIFT(o[2]), o[2]); ek.tuft(K, q, gt.uniform(.050, .095), zbone(o[2]), seed=i, n=4, cols=('#2f5130', '#6f9a44', '#d3dc82'), wind=(.1, -.25))
# ================================================================ nails, hide, pose
def hoof(P, N, c, R, h, id): b_, hh, rr, ee = stonepaint(P, N, c, R, h, id, hue=('#7a4a62', '#d9a07e'), lit=0.); return b_, hh, rr, ee
for bone, q, a in NAILS: K.block(q - V(0, .006, 0), rot(-24, np.degrees(a)), (.050, .046, .040), bone, paint=hoof, tap=-.22, ch=.34, jit=.09, chip=.3)
core = lambda A: smooth(.035, .010, field(CORE, A)) * smooth(.40, .56, A[:, 1]) * smooth(1.02, .86, A[:, 2]) * smooth(-1.10, -1.0, A[:, 2])
K.coat('#4a2f66', '#5a3a78', '#7d5a9c', 'plain', .050, 1., tone=.16, rough=.6, mouthc='#3a1838', marks=[K.m_below('#6d4a90', .24, .14, .0), (lambda A, N, q, P: (smooth(-.30, -.12, q[:, 2]) * (A[:, 1] > .30), '#b5607e', 0.)), K.m_head('#e08c80', (0, -.06, .34), (.24, .13, .26), .8), K.m_head('#ffd9ac', (0, -.120, .50), (.150, .090, .100), .5), K.m_head('#6b3f78', tuple(EO), (.150, .120, .150), .45),
    (lambda A, N, q, P: (smooth(-.135, -.20, q[:, 1]) * (q[:, 2] > -.3) * (q[:, 2] < .34), '#8a4f86', 0.))])
def step(J, dz, dy=0., toe=0.):
    R = lambda p, d: V(0, d[1] * np.cos(p) - d[2] * np.sin(p), d[1] * np.sin(p) + d[2] * np.cos(p)); D = [J[i + 1] - J[i] for i in range(3)]; goal = J[3] - J[0] + V(0, dy, dz); fn = lambda q: np.r_[(R(q[0], D[0]) + R(q[0] + q[1], D[1]) + R(toe, D[2]) - goal)[1:] * 20, q * .02]; a, c = least_squares(fn, [0., .05]).x; return [a, 0, 0], [c, 0, 0], [toe - a - c, 0, 0]
P_ = dict(neck=[-.03, .0, 0], head=[.05, .02, -.05], tail0=[.24, .0, 0], tail1=[.32, .05, 0], tail2=[.34, .05, 0], tail3=[.30, .04, 0], tail4=[.16, .03, .0])
for n, J, dz in (('fR', F_, .08), ('fL', F_, -.06), ('bR', R_, -.07), ('bL', R_, .07)):
    for q, r in zip('abc', step(J, dz)): P_[n[0] + q + n[1]] = r
K.pose = P_; print('hard tris', sum(len(q[0][1]) * (1 + bool(q[3])) for q in K.parts), 'parts', len(K.parts))
from wonder import wonder
def forgotten(A, N, q, P):      # the remembered wall gets fainter tower by tower and drifts away as light at its far end
    d, i = cKDTree(WP[:, [0, 2]]).query(P[:, [0, 2]]); f = WL[i] / TOTAL; return smooth(.42, .22, d) * smooth(-1.60, -1.75, P[:, 2] - 1.5 * smooth(-1.2, -1.6, P[:, 0])) * smooth(.45, 1.02, f + .22 * (noise3(P, 7., 2) - .5) + .10 * smooth(.6, 1.7, P[:, 1])), 0
wonder(K, ends=[forgotten], into='light', trace='mist', power=tuple(T[-1] + V(0, .16, -.52)), reach=.46)
K.save(res=.0085, tris=36000)
