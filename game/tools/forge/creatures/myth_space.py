"""VASTARYN, the Far and the Near. A creature for whom there is no distance: it puts its neck into the far tear, and out of the near one, right before you, comes its head. The head is larger than the neck that went in, because it is nearer.
Body: tall, lean, a breast like a ship's bow, a narrow waist, two very long limbs on blades, no hind legs; the tail goes into a third, small tear and its tip comes out behind you.
Its sign: two tall tears in the air, pointed above and below, held between scythes that grow out of the shoulder blades and never touch."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from myth_skull import *
WHITE = X('#ffffff')
K = begin('myth_space', 12.5, (0, 15.2, 17.0)); W, b, B, h = K.W, K.b, K.b.bone, K.h; H = K.H; K.shade = (.50, .46, .68); K.nap_ = 5.; K.body_ = True; K.nb = V(0, 16., 1.); K.nk = [V(0, 17., 1.2)]
B('hips', 'root', (0, 6.0, -8.6)); B('spine', 'hips', (0, 9.6, -5.4)); B('chest', 'spine', (0, 13.0, -1.6))
# trunk: a deep ribcage that breathes, a drawn-up belly, a strong croup, then one line down into the tail
tube(K, [(0, 2.4, -12.8), (0, 4.4, -10.4), (0, 7.2, -7.6), (0, 10.2, -4.8), (0, 13.2, -2.2), (0, 15.6, -.4)], [1.0, 1.35, 1.25, 1.35, 1.75, 1.60], ['hips', 'spine', 'chest'], .9)
b.ell('chest', (0, 13.0, -1.2), (1.95, 2.9, 2.35), 1.0, rot(-32)); b.ell('spine', (0, 9.0, -4.7), (1.35, 2.0, 1.75), 1.2, rot(-40)); b.ell('hips', (.75, 5.4, -9.4), (1.15, 1.35, 2.0), 1.0, rot(-38))
b.cap('chest', V(0, 16.2, 1.7), V(0, 13.0, 2.0), .60, .50, .8); b.cap('chest', V(0, 13.0, 2.0), V(0, 9.9, -.9), .50, .30, 1.1)      # breastbone
b.ell('chest', (1.05, 14.4, 1.05), (1.05, 1.75, .95), .45, rot(-14, 18, 14)); b.ell('chest', (2.35, 15.0, -.7), (1.15, 1.75, 1.45), .55, rot(-14, 0, 12))      # breast muscle, round shoulder
for q_ in range(4): y_ = 13.2 - 1.15 * q_; b.cap('chest' if q_ < 2 else 'spine', V(1.50 - .12 * q_, y_ + .5, -2.6 - .75 * q_), V(1.18 - .14 * q_, y_ - .8, .10 - .95 * q_), .30, .22, .55)      # ribs, only felt
b.cap('chest', V(1.3, 16.0, -1.5), V(3.4, 17.5, -2.3), .95, .72, 1.0); K.pair('blade', 'chest', (3.0, 17.2, -2.2))      # the long shoulder blade: the scythes come out of it
TL = [(0, 3.0, -12.0), (0, 1.15, -15.0), (0, .75, -18.6), (0, .70, -22.4), (0, 1.3, -26.0)]; p_ = 'hips'
for i in range(4): p_ = B(f'tail{i}', p_, TL[i])
tube(K, TL, [1.05, .92, .74, .56, .42], [f'tail{i}' for i in range(4)], .4)
# two limbs: back to the elbow, forward to a high wrist, then blades. All the weight rests there
SH, EL, WR = V(2.7, 14.6, -.6), V(5.0, 9.6, -3.6), V(4.7, 4.7, 1.0); K.pair('fa', 'chest', SH); K.pair('fb', 'fa', EL); K.pair('fc', 'fb', WR)
tube(K, [SH, V(3.9, 12.6, -1.8), EL], [1.45, 1.10, .72], ['faR'], .7); b.ell('faR', V(3.55, 12.9, -2.6), (.80, 1.75, .85), .45, rot(30)); b.ell('faR', V(3.9, 12.3, -.95), (.72, 1.45, .62), .40, rot(30))      # upper arm: the long muscle behind, the short one in front
b.ell('fbR', EL + V(.10, .15, -.75), (.50, .72, .70), .30, rot(-30)); tube(K, [EL, V(5.05, 7.7, -1.9), WR + V(0, .5, -.25)], [.72, .62, .46], ['fbR'], .35); b.ell('fbR', V(5.25, 8.5, -2.1), (.72, 1.55, .80), .35, rot(-38)); b.ell('fbR', V(4.65, 8.2, -2.7), (.48, 1.35, .50), .35, rot(-38))      # the hard point of the elbow, the two bellies of the forearm
b.ell('fcR', WR + V(0, .1, -.1), (.66, .62, .62), .30); b.cap('fcR', WR, WR + V(.1, -1.9, .85), .56, .60, .4); b.cap('fcR', WR + V(.1, -1.9, .75), WR + V(.08, -3.75, 1.0), .56, .62, .5)      # wrist, back of the hand, heel pad
K.pal('claw', ['#40346c', '#8f82bc', '#ece6fa'], rough=.5)
for d, r_ in ((V(-1.35, 0, 3.0), .44), (V(.15, 0, 3.7), .50), (V(1.75, 0, 2.8), .44)):
    k0 = WR + V(.1, -2.0, .8) + d * .06; k1 = WR * V(1, 0, 1) + d * .52 + V(0, 1.55, 0); k2 = WR * V(1, 0, 1) + d * .86 + V(0, .62, 0); b.cap('fcR', k0, k1, r_ * 1.05, r_, .30); b.ell('fcR', k1, V(1, 1, 1) * r_ * 1.12, .15); b.cap('fcR', k1, k2, r_ * .95, r_ * .85, .16); b.ell('fcR', k2 + V(0, -.22, -.05), V(1.05, .72, 1.2) * r_, .12)      # toe: knuckle up, pad down, the weight on it
    K.hard2([k2 - unit(d) * .25 + V(0, .12, 0), k2 + unit(d) * .45 + V(0, .16, 0), k2 + unit(d) * 1.05 + V(0, -.18, 0), k2 + unit(d) * 1.45 + V(0, -.58, 0)], [r_ * .60, r_ * .66, r_ * .38, .02], 'claw', 'fcR', flat=.55, n=22, seg=12, up=(1, 0, 0))
# ------------------------------------------------ the tears. s runs from the lower point to the upper one
def tear(root, tip, bow, half, nrm, n=61):
    r, t = V(*root), V(*tip); s = np.linspace(0, 1, n)[:, None]; ax = unit(t - r); nr = unit(V(*nrm) - ax * (V(*nrm) @ ax)); sd = np.cross(ax, nr); mid = r + (t - r) * s + sd * bow * np.sin(np.pi * s); w = half * np.sin(np.pi * s ** .82) ** .85; return mid, w[:, 0], sd, nr, ax
def dawn(sd_=2.):      # land one: snow mountains at first light, firs before them
    def fn(t, q, P):
        x, y = q * .8, 2 * t - 1; o = 0 * x; c = ramp(['#ffd9b0', '#ffc0b0', '#c8a8d8', '#7f98d8'], np.clip((y + .1) / 1.0, 0, 1)); sn = np.hypot(x - .25, (y - .22) * 1.6); c = mix(c, X('#fff4d8'), np.clip(smooth(.12, .10, sn) + .5 * np.exp(-(sn / .3) ** 2), 0, 1)); N1 = lambda f, s_, k=4: noise3(np.c_[x * f + s_, o, o], 1., k)
        L = -.02 + .75 * (N1(1.7, sd_) - .35); f_ = noise3(np.c_[x * 5, y * 4, o + sd_], 1., 4); c = mix(c, ramp(['#8fa0cc', '#b8b8dc', '#fff0e8'], np.clip((f_ - .3) * 2.2, 0, 1)), smooth(-.008, .008, L - y))
        L = -.25 + .45 * (N1(2.2, sd_ + 9) - .4); c = mix(c, X('#7f86b8'), smooth(-.008, .008, L - y)); c = mix(c, X('#e8d0dc'), smooth(L - .30, L - .55, y) * .7 * (y < L)); L = -.55 + .20 * (N1(1.5, sd_ + 4) - .4) + .13 * np.abs(((x * 9) % 1) - .5); c = mix(c, X('#3a5a74'), smooth(-.006, .006, L - y)); return c, 1., c * .42
    return fn
def vale(sd_=1.):      # land two: a green river valley at noon
    def fn(t, q, P):
        x, y = q * .8, 2 * t - 1; o = 0 * x; c = ramp(['#fff0c8', '#bfe0f8', '#6fb0ee', '#4f90dc'], np.clip((y + .1) / 1.0, 0, 1)); cl = smooth(.52, .68, noise3(np.c_[x * 1.5, y * 4., o + sd_], 1.6, 4)); c = mix(c, WHITE, cl * .9 * smooth(.0, .2, y))
        for k, (col, y0, f, hh) in enumerate((('#a4bce0', .10, 1.3, .55), ('#74a4b8', -.08, 1.9, .40), ('#6cae62', -.28, 1.3, .24), ('#4a9048', -.52, 2.3, .22))): L = y0 + hh * (noise3(np.c_[x * f + 3 * k + sd_, o, o], 1.6, 3) - .5); g_ = noise3(np.c_[x * 9, y * 12, o + k], 1., 3); c = mix(c, X(col) * (.82 + .36 * g_)[:, None], smooth(-.008, .008, L - y))
        riv = np.abs(x - .22 * np.sin(y * 6 + sd_) * (y + 1)) - .16 * np.clip(-y - .25, 0, None) ** 1.3; c = mix(c, X('#dff4ff'), smooth(.012, -.006, riv) * smooth(-.27, -.33, y)); return c, 1., c * .42
    return fn
def ridge(L_, cols, sd_): return L_, cols, sd_      # one nearer range by itself: a real shape cut along its crest, so nothing clear stands in front
def rangep(cols, sd_):
    def fn(t, q, P): n_ = noise3(P * .55 + sd_, 1., 4); c = ramp(cols, np.clip((1 - t) * .9 + .5 * (n_ - .5), 0, 1)); return c, 1., c * .22
    return fn
def blade_(t, q, P): n_ = noise3(P * 24, 1., 2) - .5; c = mix(ramp(['#4a3d7a', '#5a4c90', '#9a8cc8', '#efe8ff'], np.clip(t * 1.1 - .05, 0, 1)), EDGE, smooth(.55, 1., np.abs(q)) * .25); return c * (1 + .16 * n_)[:, None], 1., c * .04
def folds(t, q, P): v = q * .5 + .5; n_ = noise3(P * 16, 1., 2) - .5; c = ramp(['#4a3d7a', '#5f5196', '#a294d0', '#f2ecff'], np.clip(v * 1.1, 0, 1)) * (1 + .2 * n_)[:, None]; return c, 1., c * (.03 + .18 * smooth(.6, 1., v))[:, None]
def ripples(paint, at, r):      # where the neck goes through, the other day gives way like water: one bright ring, two faint ones
    def fn(t, q, P):
        c, a, e = paint(t, q, P); d = np.linalg.norm(P - at, axis=1) + .16 * (noise3(P * .9, 1., 2) - .5); k_ = np.exp(-((d - r * 1.30) / .15) ** 2) + .50 * np.exp(-((d - r * 1.85) / .13) ** 2) + .25 * np.exp(-((d - r * 2.5) / .13) ** 2); k_ = np.clip(k_, 0, 1); return mix(c * (1 - .35 * smooth(r * 1.7, r * .9, d))[:, None], WHITE, k_ * .85), a, e + (k_ * .5)[:, None] * X('#fff4e0')
    return fn
def opening(g, root, tip, bow, half, nrm, r0, back, layers, bones, deep, stem=None, pale=0.):
    mid, w, sd, nr, ax = tear(root, tip, bow, half, nrm); n = len(w); s = np.linspace(0, 1, n); q = np.linspace(-1, 1, 17)
    def pane(dep, k=1.0): return mid[:, None] + sd[None, None] * (q[None, :] * w[:, None] * k)[..., None] - nr[None, None] * (dep * (w / w.max())[:, None] * (1 - q[None] ** 2))[..., None]
    W.sheet(pane(deep), back, bones, 'place', 420)
    for dep, (L_, cols, sd_) in layers:
        qq = np.linspace(-1, 1, 49); top = np.clip((L_(qq * .8, 0 * qq) + 1) / 2, .02, 1); sv = top[None] * np.linspace(0, 1, 7)[:, None]; at = lambda A: np.interp(sv.ravel(), s, A).reshape(sv.shape); M_ = np.stack([at(mid[:, k]) for k in range(3)], 2); w_ = at(w); W.sheet((M_ + sd * (qq[None] * w_ * .995)[..., None] - nr * (dep * w_ / w.max() * (1 - qq[None] ** 2))[..., None])[:, ::-1], rangep(cols, sd_), bones, 'land', 200)
    for sg, reach in ((-1, 1.10), (1, .97)):      # two scythes, uneven; their points pass one another and never touch
        m = 26; u_ = np.linspace(0, reach, m); C = np.stack([np.interp(np.minimum(u_, 1), s, mid[:, i]) for i in range(3)], 1) + ax * (np.maximum(u_ - 1, 0) * np.linalg.norm(V(*tip) - V(*root)))[:, None]; ww = np.interp(np.minimum(u_, 1), s, w); C = C + sd * (sg * (ww + r0 * .42 + np.maximum(u_ - 1, 0) * half * .9))[:, None]
        if stem is not None: C = np.vstack([V(*stem), V(*stem) * .45 + C[1] * .55, C[2:]])
        rad = r0 * np.array([1.05, 1.15, 1.0, .82, .60, .36, .02]); W.tube(C, list(rad), blade_, bones, 'scythe', 14, 64, 90, flat=.42, up=tuple(sd))
        vv = np.linspace(0, 1, 7); hv = half * .20 * np.sin(np.pi * np.clip(s, .02, .98)) ** .6; ph = sg * 1.3 + g      # thin velvet folds flutter towards the opening
        W.sheet(np.stack([mid + sd * (sg * (w - hv * v_ * (1 + .25 * np.sin(s * 31 + ph))))[:, None] + nr * (.10 + hv * v_ * (.35 + .55 * np.sin(s * 47 + ph)))[:, None] for v_ in vv]).transpose(1, 0, 2)[:, ::1], folds, bones, 'folds', 110)
    return mid, w, sd, nr
B('farA', 'bladeL', (-4.0, 17.8, -2.6)); B('farB', 'farA', (-8.6, 26., -4.6)); B('nearA', 'bladeR', (4.0, 17.4, -1.4)); B('nearB', 'nearA', (8.0, 20., 3.4))
FARN = V(.36, -.06, 1.); hillA = ridge(lambda x, o: -.50 + .5 * (noise3(np.c_[x * 2.6 + 7, o, o], 1., 4) - .35), ['#4a6a8c', '#2f4a66'], 3); hillB = ridge(lambda x, o: -.78 + .55 * (noise3(np.c_[x * 3.4 + 2, o, o], 1., 4) - .30), ['#2c4a5c', '#1f3448'], 5)
PF = V(0, 23.2, 2.6); FT = tear((-4.6, 18.4, -2.8), (-14.2, 43.0, -8.0), -2.2, 4.6, FARN); fd = unit((FT[0][25] - PF) * V(1, 0, 1)); FE = FT[0][25] + (fd - V(0, .28, 0)) * (2.1 / -float(fd @ FT[3]))
FM = opening(0, (-4.6, 18.4, -2.8), (-14.2, 43.0, -8.0), -2.2, 4.6, FARN, 1.05, ripples(dawn(), FE, .80), [(.9, hillA), (.15, hillB)], ['farA', 'farB'], 2.2, (-2.6, 16.4, -2.0))
NEARN = V(-.10, -.05, 1.); hillC = ridge(lambda x, o: -.46 + .4 * (noise3(np.c_[x * 2.4 + 5, o, o], 1., 4) - .35), ['#5a9a50', '#357a40'], 4); hillD = ridge(lambda x, o: -.74 + .5 * (noise3(np.c_[x * 4. + 12, o, o], 1., 4) - .30), ['#3f7f3c', '#25562f'], 6)
NT = tear((4.4, 16.6, -.6), (18.2, 33.0, 9.0), 2.4, 4.6, NEARN); NE = NT[0][23] - V(0, .25, 1.) * (2.1 / float(NT[3] @ V(0, .25, 1.)))
NM = opening(1, (4.4, 16.6, -.6), (18.2, 33.0, 9.0), 2.4, 4.6, NEARN, .92, ripples(vale(), NE, 1.05), [(.9, hillC), (.15, hillD)], ['nearA', 'nearB'], 2.2, (2.6, 16.2, -1.4))
# ------------------------------------------------ the neck that leaves: up like a swan, a turn, and into the far tear
fc = FM[0][25] + V(0, 0, 0); pv = V(0, 23.2, 2.6); dx, dz = fc[0] - pv[0], fc[2] - pv[2]; dd = float(np.hypot(dx, dz)); ya = float(np.arctan2(-dx, -dz)); hgt = fc[1] - pv[1]      # built in the middle, straight back; one bone turns it over to the far tear
fr = pv + V(0, hgt, -dd); nN = [(0, 14.6, .4), (0, 18.8, 2.0), (0, 23.2, 2.6), (0, 27.6, 1.9), (0, 30.6, -.6), (0, 31.4, -3.8), (0, 30.4, -dd * .72 + 2.6), fr, fr + V(0, -.4, -1.9)]; B('neck0', 'chest', nN[1]); B('neck1', 'neck0', pv); B('neck2', 'neck1', nN[4])
def neckp(lit_, a0, a1):
    lc = X(lit_)
    def fn(t, q, P): a = q * np.pi; s1 = noise3(np.c_[P[:, 0] * 22, P[:, 1] * 5, P[:, 2] * 22], 1., 3) - .5; c = mix(np.tile(mf.VELV, (len(t), 1)), mf.SOFT, smooth(.3, 1., np.cos(a)) * .5); c = c * (1 + .5 * s1)[:, None]; c = mix(c, EDGE, smooth(.3, 1., np.abs(np.sin(a))) * .22); k_ = smooth(a0, a1, t); c = mix(c, lc * .8, k_ * .45); return c, 1., lc * (k_ * .12)[:, None]
    return fn
tube(K, nN, [2.0, 1.55, 1.20, 1.02, .92, .86, .80, .76, .25], ['chest', 'neck0', 'neck1', 'neck1', 'neck2'], .5)
# ------------------------------------------------ the head that arrives: built in the middle, two bones carry it over to the near tear; only turns, no jumps
nc = NM[0][23]; piv = V(0, nc[1], .0); L_ = float(np.hypot(nc[0], nc[2] - piv[2])); th = float(np.arctan2(nc[0], nc[2] - piv[2])); S0 = V(0, nc[1], piv[2] + L_); K.hc = h0 = S0 + V(0, 3.4, 10.6); B('far0', 'chest', piv); B('far1', 'far0', S0); B('far2', 'far1', S0 + V(0, 1.4, 3.8)); B('head', 'far2', h(0, .02, -.16)); B('jaw', 'head', h(0, -.10, .02))
tube(K, [S0 + V(0, -.4, -2.1), S0, S0 + V(0, 1.2, 3.2), S0 + V(0, 3.6, 5.6), S0 + V(0, 5.0, 7.8), h(0, .05, -.14)], [.35, 1.02, 1.04, 1.08, 1.20, 1.7], ['far1', 'far1', 'far2', 'head'], .8)
K.grow_ = .66; bones(K); skull(K); gaze(K); nap0 = velvet_nap(K); K.relief_ = relief(K)
def nap(A, N, q, P, c, g):
    c, g = nap0(A, N, q, P, c, g); k_ = smooth(7.5, 1.0, np.linalg.norm(P - fr, axis=1)); return mix(c, X('#ffc8b0') * .8, k_ * .45), g + X('#ffc8b0') * (k_ * .12)[:, None]
# ------------------------------------------------ the third tear, small: the tail goes in back there, its tip comes out behind the one who looks at the head
B('tearA', 'tail3', (0, 1.4, -25.)); B('yard', 'root', (-9.5, 0, 17.5)); B('tipA', 'yard', (-9.5, 2.6, 17.5)); B('tipB', 'tipA', (-8.2, 1.4, 19.6))
opening(2, (0, -.4 + .5, -25.2), (0, 4.0, -25.2), .0, .85, (0, 0, 1.), .16, vale(5.), [], 'tearA', .3); TM = opening(3, (-9.9, .15, 17.2), (-9.0, 6.0, 16.6), .2, 1.15, (.35, 0, 1.), .22, dawn(6.), [], 'yard', .5)
tc = TM[0][24]; W.tube([tc - TM[3] * 1.2, tc, tc + V(.5, .2, 1.5), tc + V(1.7, -.7, 3.0), tc + V(3.4, -1.7, 3.6), tc + V(5.2, -1.75, 3.0)], [.42, .42, .40, .32, .20, .01], lambda t, q, P: (lambda o: (mix(o[0], X('#efe8ff'), smooth(.55, 1., t) * .9), 1., o[2]))(neckp('#ffc8b0', .0, -.01 + .25)(1 - t, q, P)), ['tipA', 'tipB'], 'hide', 14, 40, 70)
W.tube([(-3.0, .0, 20.5), (-3.0, .5, 20.5), (-3.0, 1.1, 20.5), (-3.0, 1.42, 20.5)], [.24, .22, .20, .09], lambda t, q, P: (np.tile(X('#ffe2a0'), (len(t), 1)), 1., np.tile(X('#ffe2a0'), (len(t), 1)) * .3), 'yard', 'man', 8, 10, 12, up=(0, 0, 1)); v, f, uu = orb((-3.0, 1.62, 20.5), .19, 8, 10); W.blobs(v, f, uu, lambda t, q, P: (np.tile(X('#ffe2a0'), (len(t), 1)), 1., np.tile(X('#ffe2a0'), (len(t), 1)) * .3), 'yard', 'man', 12)      # only for scale, leaves with the final
velvet(K, extra=nap, tips=[]); K.pose = dict(far0=[0, th, 0], far1=[0, -th - .10, 0], far2=[0, -.06, 0], head=[.02, -.06, .07], hornR=[-.05, .03, -.045], lidR=[.10, 0, 0], tail0=[0, .10, 0], neck1=[0, ya, 0]); W.rough = dict(place=1., land=1., scythe=.6, folds=.85, hide=.85, man=1.); W.done(); K.save(res=.075, tris=60000)
