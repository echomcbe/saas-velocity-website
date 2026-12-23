"""LEAF 12. EUCALULL, the keeper of naps.

One idea: a round sleeper that breathes in worry and breathes out dreams. While it sleeps its fur turns into the evening.
Power: the breath at its nose, a stream of gum leaves that comes in grey and goes out as mint light and swells into dream bubbles, Everyone Else Sleeps
Real animal, still readable: a koala, by the broad nose, the round ball of a body and the hug. Everything else is grown: ears that are two enormous gum leaves, a mantle of hanging leaves, a body that is dusk.
What cannot be: the evening sky stands in its back and belly; the dreams of others float round it, a bright tree in each, and it holds one of them in its arms so that nobody is alone.
Motif: the hanging gum leaf. Big: ears. Medium: mantle. Small: breath.
Colour: eucalyptus blue and mint, dusk violet below, guava pink inside the ears. The light: mint, in the bubbles.
Differs from the others of the class: the only one asleep, the only ball, light in soft globes; ears wider than the animal."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from leaf_a_kit import *
GLOW = '#a9f0cf'
from fairykit import borrow
borrow(globals(), 'sky_02', 'PROF', 'along', 'Plume')
class Sl(Leafy, Plume): hugs = []; _eyes = Beast._eyes
K = Sl('leaf_12'); b = K.b; B = b.bone; X_ = V(1, 0, 0); rr = np.random.default_rng(12)
# ---- colours
def earart(P, N, t, x, c, e): c, h, e = veined('#ffe0d0', 11, .07, rim='#ff9aa0', rimw=.05, amt=.5)(P, N, t, x, c, e); return c, h, e + c * (.10 * smooth(.5, 0, x))[:, None]
K.paint('ear', ['#e88a98', '#f4a8a4', '#f0b8a8', '#a8dcc0', '#5fb8a8'], earart, rough=.62); K.paint('earb', ['#3f7f9a', '#5fa8b0', '#8ad0be', '#5fb8a8'], veined('#d8fff0', 11, .07, rim='#ff9aa0', rimw=.05, amt=.45), rough=.62)
for n_, c_ in (('m0', ['#4a86a8', '#7ac4bc', '#c4f2d8']), ('m1', ['#3c5f9a', '#5a9cb8', '#a4e4d0']), ('m2', ['#2c4a80', '#4a7ab0', '#8cc4d4']), ('m3', ['#25406e', '#3f6aa0', '#8ab8d0'])): K.paint(n_, c_, veined('#f0fff4', 7, .10, rim='#f0a8b0', rimw=.05, amt=.35), rough=.64)
K.paint('claw', ['#4a3a6e', '#2a2148'], rough=.5); K.paint('stem', ['#c85a6a', '#e88a7a'], rough=.6)
K.paint('breath', ['#8a86a8', '#8ad0c0', '#a8f8d4', '#eafff2'], veined('#ffffff', 5, .14, amt=.4), glow=(.25, .45), rough=.6); K.paint('air', ['#8a86b8', '#9ae8cc', '#d8fff0', '#a8f8d8'], glow=(.35, .55), rough=.6)
BUB = []
def bubart(P, N, t, x, c, e):
    """Glass of a dream: a bright tree in evening light, a clear rim."""
    O = np.array([q[0] for q in BUB]); R = np.array([q[1] for q in BUB]); i = np.argmin(np.linalg.norm(P[:, None] - O[None], axis=2) / R[None], 1); D = (P - O[i]) / R[i][:, None]; ang = np.arctan2(D[:, 0], D[:, 2]); r = np.linalg.norm(D * V(1, 1, 1), axis=1); out = c * 0; gl = np.zeros(len(P)); vw = unit(V(.95, 0, .55)); sd = np.cross(vw, V(0, 1, 0)); u = D @ sd; y = D[:, 1]; face = np.abs(D @ vw)
    sky = ramp(['#4a4a9a', '#4aa8b0', '#a0f0d0', '#ffeec0'], np.clip(.95 - np.hypot(u, y + .05) * .95, 0, 1)); hue = i % 3; g_ = noise3(np.c_[u * 5 + i * 7, y * 5, 0 * y], 1., 3) - .5
    crown = np.minimum(np.minimum(np.hypot(u, (y - .20) * 1.15) - .36, np.hypot(u - .27, (y - .06) * 1.2) - .21), np.hypot(u + .28, (y - .08) * 1.2) - .20) + .20 * g_; trunk = np.abs(u - .04 * np.sin(y * 7)) - (.045 + .10 * smooth(-.36, -.52, y)); trunk = np.where((y < .1) & (y > -.52), trunk, 9.); hill = y + .46 + .18 * u * u
    far = y + .22 + .10 * np.sin(u * 4 + hue * 2) + .05 * np.sin(u * 11 + hue); sky = mix(sky, hexc('#5aa6b8'), smooth(.03, -.03, far) * .55)          # hills a long way off, mist between, small trees on them
    for k, (tu, tr) in enumerate(((-.62, .085), (-.44, .06), (.56, .095), (.72, .06))): ty = -.20 - .10 * np.sin(tu * 4 + hue * 2) - .05 * np.sin(tu * 11 + hue); sky = mix(sky, hexc('#3f8aa6'), smooth(.02, -.02, np.hypot(u - tu, (y - ty - tr * .9) * .85) - tr) * .6)
    sky = mix(sky, hexc('#ffe9d0'), .45 * np.exp(-((y + .33) / .09) ** 2))
    c1 = np.array([hexc(q) for q in ('#ffc6d0', '#fff0a0', '#c8ffd8')])[hue]; sky = mix(sky, hexc('#1f5a5e'), smooth(.03, -.03, hill) * .9); sky = mix(sky, hexc('#5a2a5a'), smooth(.02, -.01, trunk) * .95); sky = mix(sky, c1 * (.75 + .5 * smooth(-.2, .4, y + g_))[:, None], smooth(.03, -.03, crown)); gl = .28 + .40 * smooth(.03, -.03, crown); rim = smooth(.42, .10, face); sky = mix(sky, hexc('#e6fff4'), rim * .8); sheen = smooth(.62, .74, r2 := np.hypot(u, y)) * smooth(.92, .80, r2) * smooth(.35, .95, (y * .75 - u * np.sign(D @ vw) * .66) / np.maximum(r2, .05)); sky = mix(sky, hexc('#f4fffa'), sheen * .38); hl = smooth(.16, .10, np.hypot(u + .42 * np.sign(D @ vw) * 1., (y - .52) * 1.)); sky = mix(sky, hexc('#ffffff'), 0 * hl)
    return sky, 0 * t, sky * (gl + .35 * rim)[:, None]
K.paint('bub', ['#ffffff'], bubart, rough=.25)
# ---- body: a ball that leans on what it holds
H = .92; hc = V(0, .735, .135); K.H, K.hc, K.S, K.L = H, hc, .5, .3; M = lambda x, y, z: hc + V(x, y, z); K.nk, K.nb = [V(0, .58, .05), hc], V(0, .58, .05)
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .22, -.10]); B('spine', 'hips', [0, .36, -.10]); B('chest', 'spine', [0, .48, -.02]); B('neck', 'chest', [0, .60, .05]); B('head', 'neck', M(0, -.09, -.06)); B('jaw', 'head', M(0, -.09, .04))
b.ell('hips', [0, .235, -.09], [.305, .235, .290], .10); b.ell('spine', [0, .38, -.07], [.285, .250, .265], .12); b.ell('chest', [0, .52, .0], [.225, .150, .190], .12); b.cap('neck', [0, .56, .02], M(0, -.03, -.03), .175, .170, .10)
K.bleg = [V(.175, .20, -.02), V(.300, .165, .200), V(.235, .070, .310)]
for q, p in zip(('ba', 'bb', 'bc'), K.bleg): K.pair(q, {'ba': 'hips', 'bb': 'ba', 'bc': 'bb'}[q], p)
b.ell('baR', [.245, .185, .090], [.120, .145, .185], .06, rot(10, 24, 0)); b.cap('bbR', [.300, .150, .19], [.235, .085, .29], .078, .058, .05); b.ell('bcR', [.232, .088, .335], [.066, .078, .058], .03, rot(-14, 10, 0))
for i, a in enumerate((-.9, -.3, .3, .9)): p = V(.232 + .055 * np.sin(a), .128 + .030 * np.cos(a), .372); b.ell('bcR', p, [.021, .028, .021], .010); K.claws.append(('bcR', p + V(0, .022, .010), V(a * .2, .8, .6), .55))
BC, BR0 = V(0, .375, .365), .165; HD = unit(V(.84, -.02, .55)); AR = [V(.205, .515, .03), V(.325, .385, .20), BC + HD * (BR0 + .036)]          # the dream it holds, and the hand that lies on it
K.limb('f', 'chest', AR, [.092, .074, .052], None, bulge=(1.25, 1.2), k=.06); HF = unit(V(-.55, 0, .84)); b.cap('fbR', AR[2], BC + unit(HD + HF * .22) * (BR0 + .022), .050, .040, .03)
for i, (up_, ln) in enumerate(((.62, .62), (.26, .82), (-.10, .86), (-.44, .72), (.95, .20))):          # four fingers and a thumb, soft pads, one claw each
    t_ = unit(HF + V(0, up_, 0)); Q_ = [BC + unit(HD + V(0, up_ * .16, 0) + t_ * q) * (BR0 + h) for q, h in ((.16, .022), (.16 + ln * .36, .024), (.16 + ln * .72, .017))]
    b.cap('fbR', Q_[0], Q_[1], .0215, .0195, .010); b.cap('fbR', Q_[1], Q_[2], .0195, .0170, .006); K.claws.append(('fbR', Q_[2] + unit(Q_[2] - Q_[1]) * .010, unit(Q_[2] - Q_[1]) - unit(Q_[2] - BC) * .15, .62))
# ---- head: broad, soft cheeks, one big nose, two sleeping lids
c, e = K._c, K._e; m_ = lambda *a: tuple(q / H for q in a)
b.ell('head', hc, [.215, .180, .185], .06); b.ell('head', M(.115, -.055, .045), [.115, .105, .125], .07); b.cap('head', M(0, .035, .13), M(0, -.045, .185), .072, .070, .06); b.ell('head', M(0, -.085, .165), [.092, .058, .070], .04); b.ell('head', M(0, -.004, .232), [.046, .066, .036], .012); b.ell('jaw', M(0, -.122, .120), [.085, .045, .085], .04)
b.cut('head', M(.112, .006, .172), [.074, .050, .030], .045, rot(4, 30, -8)); LO, LD = M(.108, .002, .142), unit(V(.44, .04, .90)); b.ell('head', LO, [.066, .048, .046], .012, rot(0, 26, -10)); b.cap('head', M(.055, .068, .178), M(.165, .070, .120), .020, .016, .045)
K.nz = .26; K.mouth(-.102 / H, .185 / H, .25 / H, .0018, .044, 0., .0); K.nos = []; K.freeze()
LU = unit(np.cross(V(0, 1, 0), LD)); LV = np.cross(LD, LU); lidy = lambda x: -.020 - .020 * (1 - x * x) - .010 * x
# ---- the ears: two enormous gum leaves with fold, wave and thickness
EO, _ = K.hit(M(.10, .06, -.01), V(.85, .75, -.10), .3); K.pair('ear0', 'head', EO); EN = unit(V(.10, .52, .85)); ED = unit(V(.93, .36, -.12))
def ear():
    m, nx = 30, 13; t = np.linspace(0, 1, m); X = np.linspace(-1, 1, nx); C = catmull([EO - ED * .03, EO + V(.16, .105, -.005), EO + V(.38, .085, .015), EO + V(.57, -.055, .045), EO + V(.66, -.265, .075)], m); T = unit3(np.gradient(C, axis=0)); N0 = unit3(EN - T * (T @ EN)[:, None]); Q = np.cross(T, N0); W = pch([0, .05, .16, .38, .62, .84, .95, 1], [.030, .070, .150, .205, .178, .095, .034, .001])(t)
    G = np.stack([C + Q * (W * x)[:, None] + N0 * (W * (.36 * abs(x) ** 1.4) + .020 * np.sin(t * 15 + (1.3 if x > 0 else 0)) * abs(x) ** 2.2 * smooth(0, .2, t) * (1 - t ** 5) - .010 * np.abs(np.sin((t - .20 * abs(x)) * PI * 11)) * abs(x) * (1 - t))[:, None] for x in X]); th = (.0065 * (1.05 - np.abs(X) ** 3))[:, None, None] * N0[None]
    i, j = [q.ravel() for q in np.meshgrid(np.arange(nx - 1), np.arange(m - 1), indexing='ij')]; F = np.concatenate([np.c_[i * m + j, i * m + j + 1, (i + 1) * m + j], np.c_[(i + 1) * m + j, i * m + j + 1, (i + 1) * m + j + 1]])
    for sg, pal in ((1, 'ear'), (-1, 'earb')):
        v = (G + sg * th); nn = np.tile(N0, (nx, 1)) * sg; f = F; vv = v.reshape(-1, 3); q = np.cross(vv[f[:, 1]] - vv[f[:, 0]], vv[f[:, 2]] - vv[f[:, 0]]); f = f if (q * nn[f[:, 0]]).sum() > 0 else f[:, ::-1]
        for bn, a_, z_ in (('ear0R', 0, m - 1),): jj = np.tile(np.r_[j, j], 1); keep = (jj >= a_) & (jj < z_); K.mesh(vv, f[keep], np.tile(t, nx), np.repeat(np.abs(X), m), pal, bn, True)
    K.tube(C[:27] - N0[:27] * .004, [.020, .013, .009, .003], 'stem', 'ear0R', seg=7, raw=True, mirror=True) if False else None
ear()
# ---- mantle: gum leaves hang in loose tiers from the nape over shoulders and back, longer and darker further down
def tier(o, up_, a0, a1, cnt, L, w, pal, bone, lift, jit=.18):
    G_ = {}
    for i in range(cnt): a = lerp(a0, a1, (i + .5) / cnt) + rr.normal(0, .05); p, n = K.hit(o, V(np.sin(a), up_, np.cos(a)), .6); k = rr.uniform(1 - jit, 1 + jit * 1.6); d = unit(V(0, -1, 0) + n * n[1]) + n * lift + V(np.cos(a), 0, -np.sin(a)) * rr.normal(0, .18); G_.setdefault(0, []).append((p - n * .006, d, n, L * k, w * rr.uniform(1.0, 1.35), -.12, rr.normal(0, .14)))
    K.blades(G_[0], pal, bone, 'lance', 9, 5, fold=.28, thick=.05, mirror=True, back=False)
tier(V(0, .30, -.08), .05, 1.35, PI, 12, .25, .036, 'm3', 'hips', .12); tier(V(0, .40, -.08), .10, 1.15, PI, 12, .24, .036, 'm2', 'spine', .13); tier(V(0, .50, -.05), .10, 1.0, PI, 12, .22, .034, 'm1', 'chest', .15); tier(V(0, .58, -.01), .20, .95, PI, 11, .19, .032, 'm0', 'chest', .18); tier(V(0, .66, .04), .25, 1.35, PI, 10, .16, .029, 'm0', 'neck', .20)
for i, a in enumerate((1.62, 1.86, 2.10, 2.36)): p, n = K.hit(M(0, -.02, .045), V(np.sin(a), np.cos(a), .02), .4); K.blade(p - n * .004, V(n[0] * .7, -.75, -.15) - n * (V(n[0] * .7, -.75, -.15) @ n) + n * .38, n, .115 - .008 * i, .024, 'm0', 'head', bend=-.2, prof='lance', mirror=True, m=8, nx=5, fold=.28)
K.claw(1.)
# ---- dreams: one in its arms, three that rise on its breath
def bubble(o, r, bone, parent): BUB.append((V(*o), r)); B(bone, parent, o); K.orb(o, r, 'bub', bone, (0, 1, 0), 19, 28)
bubble(tuple(BC), BR0, 'dream', 'chest')
BR = catmull([M(.02, -.02, .27), M(-.04, -.06, .40), V(-.16, .74, .74), V(-.22, .98, .78), V(-.10, 1.24, .56), V(.10, 1.42, .22), V(.20, 1.52, -.10)], 90)
for i, (t, r, off) in enumerate(((.40, .125, (0, .02, .03)), (.70, .100, (0, .04, .0)), (.97, .080, (0, .04, 0)))): bubble(BR[int(t * 89)] + V(*off), r, f'orb{i}', 'head')
B('veil0', 'head', BR[0]); TB = unit3(np.gradient(BR, axis=0))          # the breath: a loose double turn of gum leaves, grey at the nose, mint further out
# leaves that drift through the evening of its fur: three slow currents round belly, thigh and back
for ph, y0, y1, cnt, L0 in ((.25, .47, .30, 13, .062), (.75, .36, .17, 12, .074), (1.1, .25, .10, 9, .066)):
    for i in range(cnt):
        q = (i + .5) / cnt; a = lerp(ph, 2.95, q) + rr.normal(0, .05); y = lerp(y0, y1, .5 - .5 * np.cos(q * PI)) + .030 * np.sin(q * 9 + ph * 4) + rr.normal(0, .008); u_ = V(np.sin(a), 0, np.cos(a)); p, n = K.hit(V(0, y, -.07), u_, .6)
        if np.linalg.norm(p - BC) < BR0 + .05 or p[0] < .02: continue
        d = V(np.cos(a), -.45 + .6 * np.cos(q * 9 + ph * 4) + rr.normal(0, .25), -np.sin(a)); L = L0 * rr.uniform(.7, 1.25); K.hug(p, d, n, L, L * .17, 'breath', 'hips' if y < .33 else 'spine', 'petal', .007, .006, .10, side=rr.normal(0, .25), mirror=True, m=8, nx=3)
K.lay()
# ---- skin
def mask(A, N, q, P): D = A - M(.112, .008, .15); r = np.linalg.norm(D / V(.092, .062, .12), axis=1); return smooth(1.25, .80, r) * .45, ramp(['#4a8aa4', '#5a9ab0', '#6fb0b4'], np.clip(r, 0, 1)), 0.
def lid(A, N, q, P):
    D = A - LO; x = D @ LU / .058; y = D @ LV; on = smooth(1.14, 1.04, np.hypot(x, (y + .004) / .046)) * (D @ LD > .0); up = smooth(-.001, .001, y - lidy(x)); g = np.clip((y - lidy(x)) / .06, 0, 1); c = ramp(['#a4e0d4', '#86ccc6', '#68b2ba'], g); c = mix(np.tile(hexc('#5fa0b0'), (len(P), 1)), c, up); return on * .8, c, 0.
def line(A, N, q, P): D = A - LO; x = D @ LU / .058; y = D @ LV; ln = lambda y0, w: smooth(w, w * .5, np.abs(y - y0)) * smooth(1.10, 1.0, np.abs(x)) * (D @ LD > 0); return ln(lidy(x), .0050), '#241d50', 0.
def nose(A, N, q, P): D = (A - M(0, -.004, .232)) / V(.050, .070, .042); r = np.linalg.norm(D, axis=1); return smooth(1.12, 1.02, r), ramp(['#17142e', '#2a2650', '#5a5a94'], np.clip(.5 + .5 * N[:, 1] + .2 * N[:, 2], 0, 1)), 0.
def muzzle(A, N, q, P): D = (A - M(0, -.085, .175)) / V(.110, .070, .085); return smooth(1.25, .75, np.linalg.norm(D, axis=1)) * .85, '#eefff2', 0.
def dusk(A, N, q, P): w = noise3(P, 4., 3) - .5; y = A[:, 1] + .10 * w; c = ramp(['#1f4468', '#2f6a86', '#4a94a4', '#6ab4bc', '#9ae0c8'], np.clip((y - .06) / .60, 0, 1)); return smooth(.74, .60, y) * (np.linalg.norm(A - hc, axis=1) > .17), c, .03
def evening(A, N, q, P):
    """From the chest down the fur thins out into a blue-green dusk: stars above, long clouds, the last light behind far hills with gum trees on them."""
    n6 = noise3(P, 6., 3) - .5; hair = noise3(P * V(1, .22, 1), 60., 2) - .5; y = A[:, 1]; u = np.arctan2(A[:, 0], A[:, 2] + .07); t = np.clip((y - .085) / .40 + .05 * n6, 0, 1)
    c = ramp(['#f6d2a0', '#c8b89c', '#6aa4a4', '#357a8e', '#235a78', '#1f4468', '#1c3458'], t); cl = smooth(.50, .66, noise3(np.c_[u * 1.6, y * 15 + .5 * n6, 0 * u], 1.3, 3)) * smooth(.95, .45, t); c = mix(c, ramp(['#ffe6b8', '#a8d0c0', '#4a88a0'], t * 1.3), .55 * cl); st_ = smooth(.80, .85, noise3(P, 62., 1)) * smooth(.45, .75, t); c = mix(c, hexc('#f0fff0'), st_)
    for k, (y0, am, f, col) in enumerate(((.150, .030, 2.2, '#4a8a92'), (.112, .030, 3.4, '#1f5264'), (.070, .024, 4.6, '#12303f'))):
        hl = y0 + am * np.sin(u * f + k * 2.) + .010 * np.sin(u * f * 3.7 + k); m = smooth(.004, -.004, y - hl)
        if k: a = u * (5 + 2 * k) + k * .4; i_ = np.floor(a); h = np.abs(np.sin(i_ * 12.99 + k)); w = (a - i_ - .5) / (5 + 2 * k) * .28; th = .030 + .040 * h; yy = y - hl; m = np.maximum(m, np.maximum(smooth(.0035, .0020, np.abs(w)) * (yy > -.01) * (yy < th), smooth(.003, -.003, np.hypot(w, (yy - th) * 1.5) - .016 - .010 * h - .012 * (noise3(P, 40., 2) - .5)))) * (h > .0)
        c = mix(c, hexc(col), m)
    return smooth(.535, .420, y + .10 * n6 + .10 * hair), c, .10 + .16 * smooth(.35, .05, t) * (y > .11) + .7 * st_
def paws(A, N, q, P): return np.maximum(smooth(.10, .05, np.linalg.norm(A - AR[2] + V(.045, 0, 0), axis=1)), smooth(.375, .395, A[:, 2]) * smooth(.24, .16, A[:, 1])) * .7, '#3a6a8a', 0.
def dreamlight(A, N, q, P): D = V(0, .375, .365) - A; l = np.linalg.norm(D, axis=1); return .60 * np.exp(-((l - .165) / .11) ** 2) * np.clip((D * N).sum(1) / (l + 1e-6) + .25, 0, 1), '#a8ffd8', .30
K.coat('#5fa8b4', '#7ac8bc', '#dff8e8', 'fur', .040, marks=[dusk, evening, muzzle, mask, lid, line, nose, paws, dreamlight], mouthc='#6a5aa8', tone=.12, gap=.32); K.shade = (.60, .56, .82)
K.pose = dict(neck=[.06, .0, .06], head=[.10, .06, .13], ear0R=[0, 0, -.05], ear0L=[0, -.06, .16], root=[0, -.26, 0])
from wonder import wonder
wonder(K, flow=[('ear', .5), ('earb', .5), ('m3', .4), ('m2', .4), 'breath'], trace='mist', power=tuple(M(0, -.02, .30)), reach=.24, colors=['#1c3458', '#4a94a4', '#f6d2a0'])
from solid import solid; solid(K)
K.save(res=.0056, tris=44000)
