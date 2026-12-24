"""FAIRY 7. SELKARINE, the Pearl Diver of the Cliffs. Size 2.8 m.
IDEA: a leopard seal that rises upright out of the dark and wears the whole night sea as a coat: harbour lights shine in the lining, the hem breaks on the ground as real waves with claws of foam, and over the long nose hovers the moon, which came along as a pearl.
STORY: hide the coat and the sea must stay with you. Nobody has dared to for a hundred years.
SKULL: long, flat, almost a reptile, a mouth far too long, small nostrils on top, round black eyes. OUTLINE: a dark S between two hanging sleeves of water, a crown of shell thorns. COLOUR: ink, black green, cold silver; warm only the harbour windows and the moon."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from fairykit import borrow
from fairykit2 import *
from eyes import alive
GLOW = '#9fe8e0'; PI = np.pi; rad = np.radians
borrow(globals(), 'sky_03', 'along', 'Plume')
class Selkie(Plume):
    def _skin(s, P, N):   # the mouth is closed: one long dark line, no cut, no lips
        c, h, r, e = Beast._skin(s, P, N); q = s.hp(P); dy = np.abs(P[:, 1] - s.my(P)) / s.H; z = q[:, 2]; lip = smooth(.012, .004, dy) * (z > s.mz[0]) * (z < s.mz[1]); ins = smooth(.018, .011, dy) * smooth(.40, .72, np.abs(N[:, 1])); c = c / (1 - .55 * lip * (1 - ins))[:, None]
        ln = smooth(.0066, .0022, dy) * smooth(s.mz[0], s.mz[0] + .10, z); return mix(c, hexc('#1c1a34'), .86 * ln), h * (1 - ln) - .0016 * ln, r, e
    def _pal(s, p, t, x, P, N, wob=0.):
        n = len(t)
        if p.get('moon'):   # a pearl that is the moon: soft seas, a layer of nacre, light from inside
            d = unit3(P - MOON); w = noise3(d + 3, 1.6, 4); f = noise3(d + 9, 7., 3) - .5; sea = smooth(.50, .62, w + .10 * f); ir = (.9 * d[:, 1] + .5 * d[:, 0] + .7 * w) % 1; c = mix(np.tile(hexc('#fff0cf'), (n, 1)), ramp(['#ffd9c8', '#dfe6ff', '#d2f6ea', '#fff0cf', '#ffd9c8'], ir), .55); c = mix(c, hexc('#93a0b4'), sea * .62); return c, .003 * f - .004 * sea, np.full(n, .38), c * (.62 - .34 * sea)[:, None]
        if p.get('thorn'):  # shell: black outside, nacre towards the point, ribs of growth
            w = noise3(P, 9., 3) - .5; r = np.abs(((t * 13 + .5 * w) % 1) - .5) * 2; ir = (1.3 * t + .5 * N[:, 1] + .4 * N[:, 0] + .9 * w) % 1; c = mix(ramp(['#4c4a96', '#8f86d0', '#dcbfe2', '#fff2ea'], t ** .9), ramp(['#74dccf', '#8f95f0', '#ea90c8', '#ffcf98', '#74dccf'], ir), .50); return c * (1 - .26 * smooth(.6, 1., r))[:, None], .003 * (1 - r ** 3), np.full(n, .40), c * (.07 + .17 * t + .10 * smooth(.45, .75, w + .5))[:, None]
        if p.get('glim'):   # sea lights: warm and green sparks
            w = noise3(P, 14., 2); c = mix(ramp(['#58d8c4', '#ffe0a0', '#ffc468'], smooth(.30, .60, w)), hexc('#fff6e0'), smooth(.2, .9, N[:, 1]) * .5); return c, np.zeros(n), np.full(n, .35), c * .50
        return Beast._pal(s, p, t, x, P, N, wob)
from lightkit2 import whole_field
field = whole_field()   # wide soft blends without dark pits
K = Selkie('fairy_07'); b = K.b; B = b.bone; H = 1.10; K.alive = .05; K.shade = (.55, .70, .86)
for q in ('moon', 'thorn', 'glim'): K.pal(q, ['#ffffff']); K.pals[q][q] = 1
HC = V(0, 1.71, .42); K.H, K.hc, K.S, K.L = H, HC, 1.3, .6
# ================================================================ the line: tail, hind end, waist, deep chest, shoulders, long neck, skull
Q = [(.33, -1.72, .066), (.20, -1.46, .112), (.19, -1.14, .190), (.25, -.80, .255), (.255, -.46, .246), (.33, -.18, .285), (.56, .04, .345), (.88, .15, .368), (1.16, .13, .325), (1.39, .06, .268), (1.57, .05, .220), (1.66, .15, .186), (1.69, .30, .150)]
n = 48; PT = catmull([V(0, y, z) for y, z, _ in Q], n); RT = pch(np.linspace(0, 1, len(Q)), [q[2] for q in Q])(np.linspace(0, 1, n))
J = dict(tail2=V(0, .21, -1.48), tail1=V(0, .19, -1.12), tail0=V(0, .25, -.78), hips=V(0, .26, -.42), spine=V(0, .42, -.08), chest=V(0, .80, .13), neck=V(0, 1.22, .11), neck1=V(0, 1.48, .05), head=V(0, 1.67, .20))
B('root', None, [0, 0, 0]); [B(q, p, J[q]) for q, p in (('hips', 'root'), ('spine', 'hips'), ('chest', 'spine'), ('neck', 'chest'), ('neck1', 'neck'), ('head', 'neck1'), ('tail0', 'hips'), ('tail1', 'tail0'), ('tail2', 'tail1'))]; B('jaw', 'head', HC + V(0, -.06, -.06))
od = ['tail2', 'tail1', 'tail0', 'hips', 'spine', 'chest', 'neck', 'neck1', 'head']; at = [np.linalg.norm(PT - J[q], axis=1).argmin() for q in od]
def bone_at(i): return od[0] if i < at[1] - 8 else [q for q, a in zip(od, [0] + [(at[k] + (at[k - 1] if k < 4 else at[k])) // 2 for k in range(1, 9)]) if i >= a][-1]
for i in range(n - 1): b.cap(bone_at(i), PT[i], PT[i + 1], RT[i], RT[i + 1], .04)
for bn, c, r_, k in (('chest', (.17, .86, .13), (.22, .30, .25), .10), ('chest', (0, .90, .33), (.24, .32, .20), .11), ('spine', (.17, .33, -.10), (.24, .27, .36), .11), ('tail0', (.12, .25, -.82), (.185, .175, .32), .09), ('neck', (.10, 1.26, .08), (.14, .26, .18), .10)): b.ell(bn, V(*c), V(*r_), k)
K.nk = [J['neck']]; K.nb = J['neck']; K.tail = [V(0, .2, -1.1), V(0, .3, -1.6)]; K.bline = PT; K.nline = PT[-14:]
# folds where the body bends: throat and nape, the flank above the hips
TT = unit3(np.gradient(PT, axis=0))
def fold(s, side, span, r, bn, lean=0.):
    i = s * (n - 1); g_ = lambda A: np.array([np.interp(i, np.arange(n), A[:, k]) for k in range(3)]); p, t = g_(PT), unit(g_(TT)); R = np.interp(i, np.arange(n), RT); X = V(1, 0, 0); Uv = unit(np.cross(t, X)); Uv = Uv if Uv[2 if side in 'fb' else 1] > 0 else -Uv; Uv = -Uv if side == 'b' else Uv
    a = np.radians(np.linspace(0, span, 9)); C = [p + (X * np.sin(z) + Uv * np.cos(z)) * (R - .35 * r) + t * lean * z ** 2 for z in a]; w = r * np.cos(np.linspace(0, 1.45, 9))
    for k in range(8): b.cap(bn, C[k], C[k + 1], max(w[k], .004), max(w[k + 1], .004), .016)
for s, r in ((.800, .020), (.838, .024), (.876, .020)): fold(s, 'f', 85, r, 'neck1', -.02)
# hind flippers, half open and lifted: the end of the S
for i, a in enumerate((2, 14, 27, 40, 54)):
    d = unit(V(np.sin(rad(a)), .62 - .05 * i, -np.cos(rad(a)))); L = (.40, .37, .36, .39, .47)[i]; p = V(.045, .30, -1.62); m = p + d * L * .55; e = p + d * L + V(0, .045, -.02); nn = V(-.35, 1, .5); b.slab('tail2', p, m, .062, .066, nn, .36, .045); b.slab('tail2', m, e, .066, .036, nn, .26, .045)
# fore flippers: the short upper part is hidden in the body, then one broad sabre laid on the ground, five faint finger ridges
F = [V(.24, .66, .14), V(.36, .36, .17), V(.62, .10, .27)]; K.pair('fa', 'chest', F[0]); K.pair('fb', 'fa', F[1]); K.pair('fc', 'fb', F[2])
b.cap('faR', F[0], F[1], .20, .16, .16)
R0, R1 = [V(.33, .35, .27), V(.60, .105, .45), V(.94, .050, .45), V(1.27, .036, .20)], [V(.33, .32, .05), V(.52, .095, .10), V(.70, .048, .06), V(.86, .036, -.08)]
for i in range(5):
    k = i / 4; q = [lerp(a, c, k) for a, c in zip(R0, R1)]; q[3] = q[3] + V(.05, 0, .02) * np.sin(PI * k); C = catmull(q, 10); w = np.interp(np.linspace(0, 1, 10), [0, .45, .8, 1], [.098, .088, .068, .034]); fl = np.interp(np.linspace(0, 1, 10), [0, .4, 1], [.62, .40, .30])
    for j in range(9): tn = unit(C[j + 1] - C[j]); sd = unit(np.cross(tn, V(0, 1, 0))); b.slab('fbR' if j < 3 else 'fcR', C[j], C[j + 1], w[j], w[j + 1], unit(np.cross(sd, tn)), fl[j], (.12, .10, .07, .05)[j] if j < 4 else .035)
b.cut('root', [0, -.10, 0], [3., .10, 3.], .004)
# ================================================================ the skull of a seal: broad and flat, full cheeks and whisker pads, a dip before the brow, a short curved muzzle
h = K.h; e_, c_ = K._e, K._c
e_('head', (0, .002, -.08), (.190, .118, .215), .06); e_('head', (0, .026, .045), (.164, .105, .160), .06); e_('head', (.128, -.052, .03), (.072, .074, .125), .07); e_('head', (.134, -.074, -.11), (.076, .092, .120), .07)
c_('head', (.050, -.012, .06), (.034, -.034, .335), .092, .056, .06); c_('head', (0, .000, .06), (0, -.022, .360), .084, .048, .05); e_('head', (.050, -.062, .345), (.060, .048, .085), .035); e_('head', (0, -.022, .415), (.044, .034, .036), .025)
c_('jaw', (.062, -.116, -.08), (.024, -.112, .325), .066, .038, .05); c_('jaw', (0, -.118, -.08), (0, -.112, .335), .070, .040, .05)
K.nz = .43; nb_ = len(b.p); Beast.mouth(K, -.090, .235, .50, .0030, .2, 0.); del b.p[nb_:]; mc_ = pch([.02, .09, .17, .26, .35, .43, .55], [-.070, -.074, -.088, -.101, -.104, -.092, -.088]); K.my = lambda P: HC[1] + mc_(((P[:, 2] - HC[2]) / H).clip(.02, .55)) * H
b.cut('head', h(.020, -.014, .449), V(.0045, .015, .011) * H, .003 * H, rot(-20, 15, -32))
def eyepaint(x, y):
    """Deep wet sea in a round eye: light from below, one thin moon, two glints."""
    r = np.hypot(x, y); C = np.ones((*x.shape, 3)) * hexc('#050914'); low = smooth(.25, -.95, y) * smooth(1.12, .45, r); C = mix(C, hexc('#3f6fae'), low * .62); C = mix(C, hexc('#b79be0'), smooth(-.35, -.85, y) * smooth(1.05, .70, r) * .40); E = C * (low * .30)[..., None]
    m = smooth(.70, .66, np.hypot(x, y + .04)) * smooth(.66, .71, np.hypot(x - .02, y - .01)); C = mix(C, hexc('#fbe6ee'), m * .6); E = E + hexc('#fbe6ee') * (m * .3)[..., None]
    g = np.maximum(smooth(1.2, .8, np.hypot((x + .27) / .125, (y - .28) / .115)), .8 * smooth(1.2, .7, np.hypot((x - .28) / .06, (y + .24) / .055))); return mix(C, hexc('#ffffff'), g), mix(E, hexc('#ffffff') * .8, g)
K.eyeball((.150, .002, .135), (.84, .10, .54), 0, .108, 1.18, [(-1.0, -.04), (-.70, .47), (.0, .66), (.70, .49), (1.0, .0), (.70, -.58), (.0, -.82), (-.71, -.61)], sink=-.011, hollow=(1.08, .86, .76), lift=.30, rim=(.0036, .0085), paint=eyepaint)
def lidfold(s=1.18, r=.0125):   # the eye reaches a little under the lid: a soft fold of skin above it, or it shows as a dark stroke
    e = K.ball; k = e['R'] / e['z']; T = [(x * s, y * s) for x, y in e['shape'] if y > -.25]; T = sorted(T); Q = [e['c'] + unit(e['u'] * x + e['v'] * y + e['d'] * np.sqrt(max(k * k - x * x - y * y, .02))) * e['R'] * .985 for x, y in T]
    for i in range(len(Q) - 1): w = r * (.45 + .55 * np.sin(PI * (i + .5) / (len(Q) - 1))); b.cap('head', Q[i], Q[i + 1], w, w, .022)
lidfold()
K.freeze()
# ================================================================ crown of shell thorns, grown out of the brow, and the moon
TH = []
for (x, y, z), d, L, r in (((.000, .125, .050), (0, .95, -.10), .62, .034), ((.052, .120, .020), (.34, .90, -.22), .56, .032), ((.098, .100, -.030), (.66, .76, -.34), .46, .029), ((.130, .062, -.090), (.90, .46, -.46), .36, .025), ((.040, .120, -.085), (.18, .80, -.62), .40, .026)):
    p = h(x, y, z); d = unit(V(*d)); TH.append((p, d, L * .68, r * .86)); L *= .68; r *= .86; K.hard2([p - d * .05, p + d * L * .30, p + d * L * .66 + V(0, .02, .02) * L, p + d * L + V(-d[0] * .16, .06, .16) * L], [r * 1.25, r, r * .55, r * .06], 'thorn', 'head', mirror=x > .001, n=22, seg=10)
MOON = HC + V(0, .43, .78); B('moon0', 'head', MOON); ma, mb = np.linspace(-PI / 2, PI / 2, 25), np.arange(44) / 44 * TAU; mv = np.stack([np.outer(np.cos(ma), np.cos(mb)), np.outer(np.sin(ma), np.ones(44)), np.outer(np.cos(ma), np.sin(mb))], 2).reshape(-1, 3); i_, j_ = [q.ravel() for q in np.meshgrid(np.arange(24), np.arange(44), indexing='ij')]; a_, b_ = i_ * 44 + j_, i_ * 44 + (j_ + 1) % 44; mf = np.vstack([np.c_[a_, a_ + 44, b_], np.c_[b_, a_ + 44, b_ + 44]]); K.parts.append(((MOON + mv * .165, mf, np.c_[np.full(len(mv), .5) + 2 * K.T('moon'), np.zeros(len(mv))]), 8, 'moon0', False))
def drop_(c, r):   # one sea light, wedged between two spines
    a, q = np.linspace(-PI / 2, PI / 2, 9), np.arange(14) / 14 * TAU; w = np.stack([np.outer(np.cos(a), np.cos(q)), np.outer(np.sin(a), np.ones(14)) * 1.25, np.outer(np.cos(a), np.sin(q))], 2).reshape(-1, 3); i, j = [z.ravel() for z in np.meshgrid(np.arange(8), np.arange(14), indexing='ij')]; A_, B_ = i * 14 + j, i * 14 + (j + 1) % 14
    K.parts.append(((c + w * r, np.vstack([np.c_[A_, A_ + 14, B_], np.c_[B_, A_ + 14, B_ + 14]]), np.c_[np.full(len(w), .5) + 2 * K.T('glim'), np.zeros(len(w))]), 8, 'head', False))
for i, sx, j, sy, fr in ((0, 1, 1, 1, .42), (1, -1, 2, -1, .34), (2, 1, 3, 1, .30), (0, 1, 4, -1, .56), (1, 1, 2, 1, .52), (2, -1, 3, -1, .46)):
    for fr in np.arange(.08, .6, .01):   # climb until the light just fits between the two
        a, c = [TH[k][0] * V(s, 1, 1) + TH[k][1] * V(s, 1, 1) * TH[k][2] * fr for k, s in ((i, sx), (j, sy))]; r = np.linalg.norm(a - c) / 2 - .42 * (TH[i][3] + TH[j][3])
        if r > .015 + .003 * (i + j) % .007: break
    drop_((a + c) / 2, float(min(r, .022)))
# ================================================================ the coat: the sea at night
from forge import field, grads
S = Paper(K, dict(seaR=('coat', .5, 0, 1, 1), seaL=('coat', 0, 0, .5, 1), surf=('surf', 0, 0, 1, 1), foam=('spray', 0, 0, .5, 1), mist=('spray', .5, 0, 1, 1), whisk=('hair', 0, 0, 1, 1)), dict(coat=2048, surf=1024, spray=1024, hair=64), blend=('spray', 'surf'), mask=('coat',), rough=dict(coat=.50, surf=.30, spray=1., hair=.6))
HZ = .315; towns = ((-.84, .045, 11), (-.68, .06, 13), (-.48, .07, 13), (-.26, .035, 6), (.24, .03, 6), (.45, .07, 13), (.66, .06, 20), (.85, .05, 17)); g_ = np.random.default_rng(12); WIN = [(g_.normal(c, w), HZ - .006 - .085 * g_.uniform(0, 1) ** 1.3, g_.uniform(.75, 1.25), g_.choice(['#ffae3c', '#ffc65c', '#ff8a30'])) for c, w, n_ in towns for _ in range(n_)] + [(-.385, HZ - .100, 2.0, '#fff0c0')]
def sea_(t, X):
    """t: shoulder .. hem, X: left wrist -1 .. right wrist 1, one picture without a seam. Sky, cliffs with a harbour, the sea with trembling lights, one path of the moon in the middle, the glass of the wave."""
    n1, n2, n3, n4 = nz(t, X, 5, 4, 1), nz(t, X, 34, 7, 2), nz(t, X, 60, 22, 3), nz(t, X, 170, 70, 13); g = np.random.default_rng(5); c = rampt(['#131f38', '#13204a', '#1a3a70', '#33708c'], t / HZ); e = c * .30
    near = np.clip(sum(np.exp(-((X - a) / (w_ * 2.)) ** 2) for a, w_, _ in towns), 0, 1); q = X * 62; i_ = np.floor(q); hh = np.abs(np.sin(i_ * 12.9898) * 43758.5453) % 1; roof = (.003 + .013 * hh + .0065 * (1 - 2 * np.abs(q - i_ - .5))) * near
    cl = HZ - .010 - .100 * smooth(.40, .78, nz(t * 0, X, 1, 3.1, 21)) * smooth(.07, .24, np.abs(X)) * smooth(1.04, .84, np.abs(X)) - .007 * nz(t * 0, X, 1, 30, 22) - roof; hz_ = smooth(.80, .98, np.abs(X) + .05 * (n1 - .5)); land = smooth(-.0015, .0015, t - cl) * smooth(HZ + .002, HZ - .001, t) * (1 - .92 * hz_); lc = mix(np.ones((*t.shape, 3)) * hexc('#0a1430'), hexc('#2b5a80'), .65 * smooth(HZ - .05, HZ, t)); c = mix(c, lc, land); e = mix(e, lc * .22, land)
    fog = np.exp(-((t - HZ) / .022) ** 2) * (.22 + .5 * hz_); c = mix(c, hexc('#6fa3b8'), fog * .7); e = e + hexc('#6fa3b8') * (fog * .12)[..., None]
    w = smooth(HZ, HZ + .003, t); d = ((t - HZ) / (1 - HZ)).clip(0, 1); wave = smooth(.50, .72, n2) * smooth(.0, .6, d); sc = rampt(['#23607a', '#134a66', '#0f4058', '#14606c', '#2a9c96', '#9ce4d8'], d ** 1.35 + .08 * (n1 - .5) + .05 * wave) * (1 + .55 * (wave - .3))[..., None]; c = mix(c, sc, w); e = mix(e, sc * (.24 + .22 * smooth(.70, .95, d))[..., None], w)
    gl = np.exp(-(X / (.022 + .10 * d)) ** 2) * w * smooth(.53, .66, n4) * smooth(.95, .35, d); c = mix(c, hexc('#f2f6ea'), gl * .85); e = e + hexc('#e6f2ea') * (gl * .55)[..., None]
    for a, y, r, q in WIN:   # single warm windows; below each one its light trembles on the water in short broken strokes
        if abs(a) > .96: continue
        r = r * (1 + .55 * smooth(.25, .45, a)); col = hexc(q); o = np.exp(-(((X - a) / .0042) ** 4 + ((t - y) / .0042) ** 4) / r ** 4) + .12 * np.exp(-(((X - a) / .011) ** 2 + ((t - y) / .009) ** 2) / r); y1 = HZ + .55 * (HZ - y) + .010; K_ = 4 + int(4 * g.uniform())
        for k in range(K_):
            f = k / K_; yy = y1 + .0125 * k * (1 + .12 * k) * g.uniform(.8, 1.25) + g.normal(0, .003); o = o + (1 - f) ** 1.5 * .85 * np.exp(-((X - a - g.normal(0, .0025 + .007 * f)) / (.0055 + .0065 * f * g.uniform(.4, 1.5))) ** 2 - ((t - yy) / .0020) ** 2)
        o = np.clip(o, 0, 1); c = mix(c, col, o); e = e + col * (o * 1.25)[..., None]
    for _ in range(150): a, y, r = g.uniform(-1, 1), g.uniform(.0, .27), g.uniform(.0010, .0032) * g.uniform(.6, 1.); q = np.exp(-((X - a) ** 2 + (t - y) ** 2) / (r * r)) * (1 - land); c = mix(c, hexc('#e6f2ff'), q); e = e + q[..., None] * .7
    lace = smooth(.075, .015, np.abs(n3 - .5)) * smooth(.72, .98, t); f = np.clip(smooth(.93, 1.0, t + .10 * (n1 - .5) + .10 * (n3 - .5)) + lace * .55, 0, 1); c = mix(c, hexc('#dcefe9'), f * .92); e = mix(e, hexc('#a8d4d0') * .20, f)
    al = smooth(.0, .012, 1 - .07 * n2 - .05 * n3 + .02 - t); rm = smooth(.966, .984, np.abs(X) + .004 * (n1 - .5)) * smooth(1.0, .90, t); c = mix(c, hexc('#eef0fb'), rm * .94); e = mix(e, hexc('#d9def5') * .42, rm); tp = smooth(.030, .0, t) * .55; c = mix(c, hexc('#cfd6f4'), tp); return c, al, e
def surf_(t, x):
    """The last of the wave: black glass over the floor, foam lace, a torn lip."""
    n1, n2, n3 = nz(t, x, 4, 9, 31), nz(t, x, 12, 40, 32), nz(t, x, 26, 80, 33); lace = smooth(.09, .015, np.abs(n2 - .5)) * smooth(.15, .7, t); lip = smooth(.84, .97, t + .22 * (n2 - .5) + .12 * (n3 - .5)); f = np.clip(lace * .42 + lip, 0, 1); c = mix(rampt(['#07141f', '#0a3040', '#14686a', '#58b8ae'], t + .3 * (n1 - .5)), hexc('#e2f3ee'), f); g = np.random.default_rng(8); e = c * (.10 + .10 * f)[..., None]
    for _ in range(26): a, y = g.uniform(-.9, .9), g.uniform(.25, .75); q = np.exp(-((x - a - .006 * (n3 - .5)) / .006) ** 2 - ((t - y) / .012) ** 2); c = mix(c, hexc('#ffc060'), q); e = e + hexc('#ffb04a') * q[..., None]
    rg_ = smooth(.13, .03, np.abs(t - .27 - .10 * (n2 - .5))) * smooth(.40, .58, n3 * .5 + n2 * .5); c = mix(c, hexc('#dff2ee'), rg_ * .85); al = .90 * 1.; al = np.full(t.shape, al) * smooth(.0, .03, 1.03 - .22 * n2 - .12 * n3 - t); return c, al, e
def foam_(t, x): ax = np.abs(x); n1, n2 = nz(t, x, 7, 5, 5), nz(t, x, 26, 20, 6); al = smooth(1., .25, ax + .5 * (n1 - .5)) * smooth(.42, .62, n2 + .26 * (.6 - t)) * smooth(.98, .35, t + .4 * (n1 - .5)) * smooth(0, .15, t); c = rampt(['#6fc0bc', '#cfeae6', '#f2faf6'], t + .3 * (n1 - .5)); return c, np.clip(al, 0, 1) * .75, c * .14
def mist_(t, x): r = np.hypot(x, 2 * t - 1); n1 = nz(t, x, 6, 3, 8); al = smooth(1., .1, r) * smooth(.34, .70, n1) * .34; c = np.ones((*t.shape, 3)) * hexc('#9fc4cc'); return c, al, c * .10
S.paint.update(seaR=lambda t, x: sea_(t, (x + 1) / 2), seaL=lambda t, x: sea_(t, (x - 1) / 2), surf=surf_, foam=foam_, mist=mist_, whisk=lambda t, x: (rampt(['#51606e', '#dfeef2'], t), np.ones(t.shape), rampt(['#000000', '#9fc8d0'], t) * .3))
m, n = 34, 56; u = np.linspace(0, 1, n); U = lambda a: catmull([V(*q) for q in a], 200)[np.linspace(0, 199, n).round().astype(int)]
top = U([(0, 1.72, -.06), (.10, 1.68, -.06), (.20, 1.55, -.02), (.28, 1.38, .05), (.33, 1.22, .12), (.36, 1.06, .18), (.37, .90, .20), (.37, .76, .18)])
for _ in range(12): top = top - grads(K.base, top) * (field(K.base, top) + .014)[:, None] * .7   # the coat begins inside the skin: no edge
top[0, 0] = 0
hem = U([(0, .37, -1.42), (.28, .10, -1.48), (.66, .04, -1.48), (1.06, .04, -1.34), (1.36, .05, -1.08), (1.47, .05, -.78), (1.32, .05, -.44), (1.06, .05, -.14)])
out = unit3((hem - V(0, 0, -.1)) * V(1, 0, 1)); siz = .30 + .85 * (.5 + .5 * np.sin(u * 17. + .9)) ** 1.5 + .12 * np.sin(u * 47 + 1); siz *= smooth(1.08, .82, u) * .5 + .5; P = np.zeros((m, n, 3)); up = V(0, 1, 0)
for j in range(n):
    a, z, o, q = top[j], hem[j], out[j], siz[j] * .62; back = V(0, 0, -.16) * np.exp(-(u[j] / .35) ** 2); C = catmull([a, lerp(a, z, .22) - o * .03 + back * .2, lerp(a, z, .52) - o * .10 + back * .1, lerp(a, z, .82) - o * .07, z, z + o * .13 * q + up * .03 * q, z + o * .22 * q + up * .18 * q, z + o * .31 * q + up * .34 * q, z + o * .47 * q + up * .38 * q, z + o * .62 * q + up * .27 * q], 200); P[:, j] = even(C, m)
v = np.linspace(0, 1, m)[:, None]; fold = (.045 * np.sin(u * 30 + 1.2 * np.sin(u * 9)) + .022 * np.sin(u * 67 + 2)) * smooth(.04, .5, v) * smooth(1.02, .72, v) * smooth(.0, .08, u); P = P + out[None] * fold[..., None]; P[..., 1] = np.maximum(P[..., 1], .012)
fw = unit(hem[-1] - hem[-6]); P = P + fw * ((.080 * np.sin(v * 7.5 + .6)) * smooth(.70, 1., u) * smooth(.08, .35, v) * smooth(1., .85, v))[..., None]   # the front edge flows, it is no ruler
for _ in range(6): q_ = P.reshape(-1, 3); P = (q_ + grads(K.base, q_) * np.maximum(0, (.035 * smooth(.03, .16, v) * np.ones((1, n))).ravel() - .02 * (v * np.ones((1, n)) < .03).ravel() - field(K.base, q_))[:, None] * .8).reshape(m, n, 3)   # water lies on her back, hips and tail, never in them
N = np.cross(np.gradient(P, axis=1), np.gradient(P, axis=0)); N = unit3(N); N = N * np.sign((N * out[None]).sum(-1).mean()); fo = smooth(.35, .70, u)[None] * smooth(.10, .70, v); tl = smooth(.35, .85, v) * (1 - fo); hr = .75 * smooth(.62, .92, v); n1_ = smooth(1.34, 1.58, P[..., 1]); n0_ = smooth(1.0, 1.28, P[..., 1]) - n1_; ch_ = (1 - n1_ - n0_).clip(0) * (1 - hr)
for z, q in ((1, 'fall1'), (-1, 'fall2')): B(q, 'chest', V(z * .55, .85, -.05))
for z, q, fb_ in ((1, 'R', 'fall1'), (-1, 'L', 'fall2')): S.sheet('sea' + q, P * V(z, 1, 1), N * V(z, 1, 1), v, (u[None] * 2 - 1) * z, [('neck1', n1_ * (1 - hr)), ('neck', n0_ * (1 - hr)), ('chest', ch_ * (1 - fo - tl)), ('hips', hr + ch_ * tl), (fb_, ch_ * fo)])
# the surf runs out over the ground in front of her
nf, mf_ = 105, 16; xf = np.linspace(-1, 1, nf); E_ = catmull([V(0, 0, -1.40), V(.62, 0, -1.18), V(1.06, 0, -.66), V(1.26, 0, -.05), V(1.24, 0, .62), V(.98, 0, .98), V(.52, 0, 1.18), V(0, 0, 1.24), V(-.52, 0, 1.18), V(-.98, 0, .98), V(-1.24, 0, .62), V(-1.26, 0, -.05), V(-1.06, 0, -.66), V(-.62, 0, -1.18), V(0, 0, -1.40)], nf); cr = .035 + .20 * (.5 + .5 * np.sin(xf * 13 + 1.1)) ** 1.6 + .03 * np.sin(xf * 41); cr = .012 + (cr - .012) * smooth(-.10, .55, E_[:, 2]); PF = np.zeros((mf_, nf, 3))
for j in range(nf): o = unit(E_[j] - V(0, 0, -.25)); e0 = E_[j] + o * .09 * np.sin(xf[j] * 9 + 2); a = V(0, .020, -.25) + o * .02; q = cr[j]; PF[:, j] = even(catmull([a, lerp(a, e0, .5) + up * (.020 + .006 * np.sin(xf[j] * 23)), lerp(a, e0, .86) + up * (.020 + .10 * q), e0 + up * (.02 + .30 * q), e0 + o * .22 * q + up * (.02 + .85 * q), e0 + o * .62 * q + up * (.02 + .95 * q), e0 + o * .95 * q + up * (.02 + .60 * q)], 120), mf_)
B('swell', 'root', V(0, .02, -.25)); NF = unit3(np.cross(np.gradient(PF, axis=1), np.gradient(PF, axis=0))); NF = NF * np.sign(NF[4, nf // 2, 1]); S.sheet('surf', PF, NF, np.linspace(0, 1, mf_)[:, None], xf[None], 'swell')
# torn foam leaves every crest and falls, spray above it
g = np.random.default_rng(9); shred = lambda p, o, L, w, bn, mir: S.ribbon('foam', catmull([p - o * .10 * L, p + o * .22 * L + up * .05 * L, p + o * .42 * L - up * .02 * L, p + o * .56 * L - up * .16 * L], 6), unit(up + o * .4), np.array([1., 1.3, 1.5, 1.5, 1.3, 1.1]) * w, bn, cup=.35, k=3, mirror=mir)
for j in range(1, n - 1, 2):
    q = siz[j]; o = unit(out[j] + V(-out[j][2], 0, out[j][0]) * g.uniform(-.45, .45)); bn = 'hips'; shred(P[-3, j], o, .26 * q * g.uniform(.6, 1.4), .036 * (.5 + q), bn, True)
    if j % 6 == 1: [S.card('mist', (P[-6, j] + o * .10 + up * .10) * V(z, 1, 1), .20 * q, bn, dirs=((o[0] * z, .3, o[2]),)) for z in (1, -1)]
for j in [q for q in range(5, nf - 5, 4) if E_[q, 2] > .2]: o = unit(E_[j] - V(0, 0, -.25)); shred(PF[-3, j], o, .9 * cr[j] + .05, .03 + .12 * cr[j], 'swell', False)
# whiskers: long, silver, they feel every ship
for i in range(5): a = i / 4; p = h(.098, -.060 - .024 * (i % 2), .310 + .080 * a); d = unit(V(1., -.35 + .30 * (i % 2), .10 + .55 * a)); L = (.30 + .10 * np.sin(PI * a)) * .85; S.tube('whisk', catmull([p, p + d * L * .45 + V(0, .035, .03), p + d * L * .85 + V(0, -.02, -.02), p + d * L * 1.02 + V(0, -.12, -.10)], 12), np.linspace(1., .15, 12) * .0026, 'head', seg=4, mirror=True)
# ================================================================ skin: ink above, cold silver below, leopard spots
def under(A, N): return smooth(.05, .75, N[:, 2] * smooth(.35, .8, A[:, 1]) - N[:, 1] * .8 + .25 * (noise3(A, 6., 3) - .5))
def m_spot(A, N, q, P):
    Q = P + .030 * np.stack([noise3(P + z, 26., 3) - .5 for z in (0, 7, 13)], 1) + .016 * (noise3(P * V(170., 38., 170.), 1., 2) - .5)[:, None] * V(1, 1, 1); d, i = sS_.query(Q, k=3); return (smooth(1.12, .60, d / sW[i]) * sK[i]).max(1) * smooth(1.52, 1.12, P[:, 1]), '#57508a', 0.
def lit_(N, q, P):   # where the moon lies: breast, brow, muzzle; the flanks stay in the blue
    w = noise3(P, 3.2, 3) - .5; br = smooth(-.10, .70, N[:, 2] + .5 * w) * smooth(.28, 1.05, P[:, 1]) * smooth(1.70, 1.50, P[:, 1]) * smooth(.50, .26, np.abs(P[:, 0])); hd = smooth(-.16, .04, q[:, 2]) * smooth(-.65, .15, N[:, 1] + .45 * N[:, 2] + .4 * w) * smooth(1.42, 1.56, P[:, 1]); return np.clip(np.maximum(br, hd), 0, 1), noise3(P + 3, 2.6, 3) + .10 * N[:, 0] + .10 * N[:, 1]
def m_pearl(A, N, q, P): return lit_(N, q, P)[0] * .76, '#dfe2f0', .05
def m_rose(A, N, q, P): k, w = lit_(N, q, P); return k * smooth(.52, .72, w) * .50, '#f3b4c6', .06
def m_lilac(A, N, q, P): k, w = lit_(N, q, P); return k * smooth(.52, .36, w) * .60, '#b6a2e6', .06
def m_throat(A, N, q, P): return smooth(.05, .75, N[:, 2]) * smooth(1.02, 1.30, P[:, 1]) * smooth(1.66, 1.50, P[:, 1]) * .42, '#a3bcc0', 0.
def m_sheen(A, N, q, P): w = noise3(P * V(120., 120., 16.), 1., 3); return smooth(.25, .95, N[:, 1]) * smooth(.02, .22, q[:, 2]) * smooth(.12, .05, np.abs(q[:, 0])) * (.45 + .55 * smooth(.30, .75, w)) * .40, '#fff6f4', .06
def m_moonlit(A, N, q, P): d = MOON - P; l = np.linalg.norm(d, axis=1); return smooth(-.2, .9, (N * d).sum(1) / l) * np.exp(-(l / .55) ** 2) * .62, '#fbe9ee', .08
def m_fleck(A, N, q, P): w = noise3(P + 9, 30., 2); return smooth(.62, .80, w) * .26 * smooth(1.5, 1.0, P[:, 1]), '#7fa6ac', .05
NT = cKDTree(np.vstack([even(top, 300), even(top, 300) * V(-1, 1, 1)]))
def nightly(P): w = noise3(P, 5., 3) - .5; d = NT.query(P)[0]; return np.maximum(smooth(.24, .02, d + .22 * w), smooth(.45, .95, np.abs(P[:, 0]) + .3 * w) * .9)
def m_night(A, N, q, P): return nightly(P), '#1c3170', .10
def m_harbour(A, N, q, P): w = noise3(P * V(3, 16, 3), 5., 3); return smooth(.15, 1., np.abs(N[:, 0])) * smooth(.12, .50, P[:, 1]) * smooth(1.30, .80, P[:, 1]) * (.10 + .12 * smooth(.40, .80, w)) * (np.abs(P[:, 0]) < .45), '#c98a58', .16
def spots_(seed, n, ok, lo=.9):
    g = np.random.default_rng(seed); P = g.uniform((-1.4, lo, -.5), (1.4, 2.25, .8), (60000, 3)); P = P[np.abs(field(K.base, P)) < .05]
    for _ in range(6): P = P - grads(K.base, P) * field(K.base, P)[:, None] * .9
    return P[ok(P) > g.uniform(0, 1, len(P))][:n]
sP = spots_(4, 420, lambda P: np.maximum(smooth(.80, 1.45, P[:, 1]) * smooth(1.66, 1.50, P[:, 1]) * .8, nightly(P))); sR = .0028 + .0065 * np.random.default_rng(6).uniform(0, 1, len(sP)) ** 3; sT_ = cKDTree(sP); print('stars', len(sP))
def m_star(A, N, q, P): d, i = sT_.query(P, k=2); return .9 * smooth(1.25, .70, d / sR[i]).max(1), '#dcecff', .45
sS = spots_(11, 330, lambda P: smooth(.12, .30, P[:, 1]) * smooth(1.48, 1.05, P[:, 1]) * (.35 + .65 * smooth(.10, .34, np.abs(P[:, 0]))), .1); sr_ = np.random.default_rng(12); sW = .013 + .030 * sr_.uniform(0, 1, len(sS)) ** 2.2; sK = sr_.uniform(.30, .68, len(sS)); sS_ = cKDTree(sS)
K.coat('#1c2f5e', '#34508a', '#b9b4d4', 'fur', .026, .42, under=under, tone=.13, gap=.26, nose='#4a3f66', mouthc='#8d84ac', rough=.44, marks=[m_pearl, m_rose, m_lilac, m_spot, m_fleck, m_sheen, m_moonlit, m_night, m_star, lid_line(K, '#1a1838', .0030, .0060)])
K.pose = dict(head=[.10, .10, 0], neck1=[0, .08, 0])
from wonder import wonder
S.install(); wonder(K, power=tuple(MOON), reach=.30)
K.save(tris=34000)
