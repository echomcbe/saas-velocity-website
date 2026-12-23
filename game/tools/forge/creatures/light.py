"""LIGHT, end-game. SOLARYN, the sunrise lion: a noble white male lion whose mane is a whole rising sun
and whose tail ends in a golden flame.
His ring is the sun itself: a solid gold band inside the mane with twelve great rays, like a sundial. Warm, kind, commanding."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from hero import *
out, tex = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 2048
GLOW = '#062a90'
S, L = 1.18, .48; K = Hero('light')
TAIL = [(0, 1.08, -.66), (0, .90, -.88), (0, .80, -1.12), (0, .84, -1.36), (0, 1.00, -1.54), (0, 1.24, -1.60)]
K.body(S=S, L=L, H=.90, paw=1.82, limb=1.55, stance=1.22, wide=1.45, deep=1.22, waist=1.30, neck=[(0, 1.10, .50), (0, 1.33, .64), (0, 1.48, .71)], head=(0, 1.62, .82), nr=(.265, .235, .200), tail=TAIL, tr=(.050, .040, .034, .032, .032, .034))
K.feline(ml=1.12, mw=1.30, cheek=1.12, brow=.45, mouth=.25); h = K.h; b = K.b; H = K.H
# broad straight nose bridge, wide nose and a deep chin
K._c('head', (0, .055, .19), (0, .006, K.nz - .035), .070, .058, .05); K._e('head', (0, -.004, K.nz - .006), (.078, .040, .046), .022); K._e('jaw', (0, -.158, K.nz - .13), (.072, .046, .070), .04)
# stronger legs and upper arm
b.cap('fbR', K.fr[1], K.fr[2], .102, .074, .05); b.cap('faR', K.fr[0], K.fr[1], .132, .108, .07); b.cap('baR', K.bk[0], K.bk[1], .160, .102, .08); b.cap('bbR', K.bk[1], K.bk[2], .096, .058, .05); b.cap('fcR', K.fr[2], K.fr[3], .072, .074, .03); b.cap('bcR', K.bk[2], K.bk[3], .060, .068, .03)
b.ell('chest', [.13, S * .82, L + .03], [.13, .20, .14], .08); b.ell('hips', [.11, S * .88, -L - .02], [.12, .17, .17], .08)
# barrel ribs, deep brisket, heavy shoulder and haunch
b.ell('chest', [0, S * .78, L * .62], [.23, .33, .33], .08); b.cap('spine', [0, S * .825, L * .40], [0, S * .840, -L * .75], .215, .180, .07); b.ell('hips', [0, S * .85, -L * .90], [.19, .23, .24], .08); b.ell('chest', [.17, S * .84, L - .02], [.11, .25, .17], .07, rot(-20, 0, 8)); b.ell('hips', [.12, S * .84, -L - .01], [.13, .23, .21], .08, rot(-20))
TC = catmull([V(*q) for q in TAIL], 46)
for i in range(45): b.cap(f'tail{min(4, i // 9)}', TC[i], TC[i + 1], .080 - .028 * smooth(0, 28, i), .080 - .028 * smooth(0, 28, i + 1), .03)
b.ell('chest', [.20, S * .80, L + .00], [.135, .27, .19], .08, rot(-16, 0, 10)); b.ell('faR', K.fr[1] + V(.012, .09, .01), [.115, .17, .13], .07); b.ell('hips', [.17, S * .80, -L - .03], [.14, .25, .23], .08, rot(-22, 0, 6))
# round lion ears
ER = rot(-6, 24, -30)
b.ell('head', h(.185, .200, .010), V(.085, .098, .042) * H, .035, ER); b.cut('head', h(.193, .207, .060), V(.052, .064, .032) * H, .012, ER)
EYE = [(-1.0, -.20), (-.66, .26), (-.05, .54), (.55, .58), (1.08, .48), (.82, .02), (.34, -.40), (-.24, -.50), (-.70, -.44)]
K.decal((.116, .022, .242), (.32, .03, .95), .106, EYE, tilt=9, lid=0, paint=dict(top='#e08600', low='#fff07a', pupil='#2a1503', lash='#4a2a06', slit=.46, tall=.46, iris=(.08, .02, .66), edge=.23, glow=.30))
# the sun: a solid hub behind the face and three layers of rays in one flat disc
D0 = K.hc + V(0, -.015, -.110); RR = .455
b.ell('head', D0 + V(0, 0, -.015), [.31, .31, .070], .05)
def clear_eyes(iris, one, S=512, base=K._eyes):
    d = base(iris, one, S); A = K.b.arrays(); n = len(d['v']) // 2
    for m, i0 in ((1, 0), (-1, n)):
        dr = K.dec[0]['d'] * V(m, 1, 1); v = d['v'][i0:i0 + n]
        for _ in range(30): v += dr * .0016 * (field(A, v) < .0045)[:, None]
    return d
K._eyes = clear_eyes
K.freeze()
def rays(angles, r0, r1, w, z, tint, flat=.34, cup=.06):
    """Straight sword-like rays: broad at the root, one long taper to a sharp point."""
    for i, a in enumerate(angles):
        d = V(np.sin(a), np.cos(a), 0); k = 1. - .10 * smooth(1.9, 3.1, a); p = D0 + d * r0 + V(0, 0, z + .13 * smooth(1.9, 3.1, a))
        if abs(d[0]) < .02: p[0] = 0; d[0] = 0
        L_ = (r1 - r0) * k; C = catmull([p, p + d * L_ * .34 + V(0, 0, .004), p + d * L_ * .67 + V(0, 0, L_ * cup * .45), p + d * L_ + V(0, 0, L_ * cup)], 10)
        R = np.interp(np.linspace(0, 1, 10), [0, .18, .40, .62, .82, 1], [.78, 1., .88, .60, .31, .025]) * w; sd = np.cross(d, V(0, 0, 1))
        for j in range(9): b.slab('head', C[j], C[j + 1], R[j], R[j + 1], V(0, 0, 1), flat, .012 if j == 0 else .002, 1, 1)
        K.locks.append((catmull(C, 26), np.interp(np.linspace(0, 1, 26), np.linspace(0, 1, 10), R), sd, tint))
d12 = np.pi / 6
rays([i * d12 for i in range(7)], .36, .835, .100, -.020, 3., cup=.03)
rays([(i + f_) * d12 for i in range(6) for f_ in (.34, .66)], .36, .620, .052, -.050, 2., cup=.02)
# inner mane: white-gold locks from the face out to the ring
rays([(i + .5) * np.pi / 9 for i in range(6)], .18, .470, .090, -.008, 1.5)
rays([i * np.pi / 8 for i in range(6)], .16, .385, .078, .034, 1.)
# the ring: one smooth solid band of gold, about 6 cm thick
th = np.linspace(0, np.pi, 17); RC = D0 + V(0, 0, .050)
K.hard([RC + V(np.sin(a) * RR, np.cos(a) * RR, .17 * smooth(1.5, 3.14, a)) for a in th], [.034, .034], 3, 'head', n=60, seg=16, up=(0, 0, 1))
# the white mane under the sun: ruff down the neck, long breast locks
ax = [V(0, 1.00, .42), V(0, 1.16, .58), V(0, 1.30, .66)]
K.mane(ax, 1, 4, .54, .140, 'chest', t0=.3, t1=.8, a0=.55, a1=2.3, grav=.65, lift=.04, tip=.01, jit=.05, flat=.55)
for x, y, z, L_, w, a in ((.0, 1.50, .60, .34, .115, .0),):
    p, n = K.hit(V(x * .3, y - .10, z), V(np.sin(a), np.cos(a), -.35)); K.lock(p, V(x * .2, -.95, -.62), n, L_, w, 'neck', .05, .0)
for x, y, L_, w in ((.0, 1.10, .52, .135), (.12, 1.10, .42, .105)): p, n = K.hit(V(x, y, .50), V(x * .5, -.10, 1)); K.lock(p, V(x * .5, -1, -.02), n, L_, w, 'chest', .04, .01, flat=.55)
for a, L_, w in ((.0, .34, .095), (.55, .30, .082), (1.05, .24, .070)):
    p, n = K.hit(h(0, -.14, -.02), V(np.sin(a), -np.cos(a) * .7, .75)); K.lock(p, V(np.sin(a) * .5, -1, .12), n, L_, w, 'head', .03, .01, flat=.55)
# tail plume: a flame that leans back and curls
end = V(*TAIL[-1]); b.ell('tail4', end + V(0, .10, -.005), [.085, .150, .100], .05)
def flame(off, d, L_, w, curl_z, x=0., flat=.45, tint=10.):
    p = end + V(x, off[0], off[1]); d = unit(V(x * 1.2, d[0], d[1])); side = unit(V(0, d[2], -d[1]))
    C = catmull([p, p + d * L_ * .35 + side * curl_z * L_ * .5, p + d * L_ * .70 + side * curl_z * L_ * .25, p + d * L_ - side * curl_z * L_ * .35], 9); R = np.interp(np.linspace(0, 1, 9), [0, .25, .5, .75, .92, 1], [.75, 1.1, .92, .58, .24, .02]) * w
    T = np.gradient(C, axis=0); n = V(1, 0, 0)
    for i in range(8): m = unit(n - unit(T[i]) * np.dot(n, unit(T[i]))); b.slab('tail4', C[i], C[i + 1], R[i], R[i + 1], m, flat, .02 if i == 0 else .003, 1, 1)
    K.locks.append((catmull(C, 26), np.interp(np.linspace(0, 1, 26), np.linspace(0, 1, 9), R), np.array([0, side[1], side[2]]), tint))
flame((.02, 0), (1., -.10), .56, .115, .22)
flame((.02, -.04), (.80, -.62), .40, .078, .30)
flame((.02, .04), (.90, .45), .34, .068, -.30)
flame((-.02, -.05), (.30, -1.), .28, .058, .42)
flame((-.02, .05), (.45, .85), .22, .048, -.42)
flame((.03, 0), (1., -.05), .34, .075, .15, x=.052)
K.claw(.85)
# gold gem on the forehead
gp, gn = K.hit(h(0, .085, .06), V(0, .50, 1.)); gr = .056
K.hard([gp - gn * .030, gp + gn * .006, gp + gn * .022, gp + gn * .032, gp + gn * .036], [gr * .9, gr, gr * .80, gr * .45, .002], 3, 'head', mirror=False, n=16, seg=24, up=(0, 1, 0))
# ---- paint
X = hexc; WHITE, CREAM, SHAD = X('#e9e0cf'), X('#e3c78f'), X('#cc9f5c'); GOLD, AMBER, ORANGE, PALE, DEEPG = X('#e89400'), X('#e06c00'), X('#d23c00'), X('#f0bc38'), X('#b86400')
def skin_paint(P, N):
    q = K.hp(P); x, y, z = np.abs(q[:, 0]), q[:, 1], q[:, 2]; ax_ = np.abs(P[:, 0]); c = mix(WHITE, CREAM, smooth(.0, -.85, N[:, 1])); hm = P[:, 0] * 0
    m = K.furmap(P); t = m['t']; f = m['on']; tn = m['tint']; cr = m['crease']
    # white mane
    g = mix(WHITE, CREAM, smooth(.55, 1., t) * .55); g = mix(g, CREAM, cr * .95); c = mix(c, g, f * (tn == 0))
    # sun rays: white-gold, gold, amber to orange
    rr = np.hypot(P[:, 0], P[:, 1] - D0[1])
    g1 = mix(X('#efdca0'), PALE, smooth(.24, .40, rr))
    g2 = mix(AMBER, ORANGE, smooth(.46, .58, rr))
    g3 = mix(X('#f0ac00'), X('#ec8a00'), smooth(.50, .64, rr)); g3 = mix(g3, ORANGE, smooth(.66, .82, rr))
    g15 = mix(PALE, X('#e89800'), smooth(.32, .44, rr)); ray = np.where((tn == 1)[:, None], g1, np.where((tn == 1.5)[:, None], g15, np.where((tn == 2)[:, None], g2, g3))); ridge = smooth(.22, .0, np.abs(m['x'])) * smooth(.05, .3, t); ray = mix(ray, ray * 1.10 + .02, ridge * .7); ray = mix(ray, ray * X('#d89050'), cr * .65)
    isray = (tn >= 1) & (tn <= 3); c = mix(c, ray, f * isray)
    disc = smooth(D0[1] - .15, D0[1] - .08, P[:, 1]) * smooth(.30, .26, rr) * smooth(.06, .03, P[:, 2] - D0[2]) * smooth(.08, .05, D0[2] - P[:, 2]) * (1 - f); c = mix(c, X('#e8ac20'), disc)
    # flame plume: hot pale core, gold, orange tongues
    fl = (tn == 10) * f; hgt = smooth(end[1] + .05, end[1] + .55, P[:, 1]); core = smooth(.75, .0, np.abs(m['x'])) * smooth(.75, .15, t)
    g4 = mix(GOLD, ORANGE, smooth(.45, .92, t)); g4 = mix(g4, X('#fff0a8'), core); g4 = mix(g4, g4 * X('#e8a050'), cr * .6); c = mix(c, g4, fl)
    body = (1 - f)
    # face
    fr = smooth(.10, .14, z) * (N[:, 2] > -.1) * body * (np.linalg.norm(q, axis=1) < .55)
    s_ = lambda pts, e=.005: smooth(e, -e, poly(x, y, pts))
    line = s_([(.048, -.030), (.095, -.050), (.150, -.040), (.200, -.004), (.262, .070), (.212, -.052), (.155, -.085), (.098, -.084), (.055, -.052)]) * fr
    c = mix(c, X('#c87200'), line)
    brow = s_([(.046, .112), (.100, .132), (.160, .148), (.222, .160), (.158, .163), (.098, .150), (.048, .128)]) * fr; c = mix(c, X('#b06a10'), brow)
    c = mix(c, CREAM, smooth(.050, .030, x) * smooth(-.005, .02, y) * smooth(.12, .09, y) * smooth(.14, .24, z) * body * .8)
    muzzle = smooth(.014, -.014, np.linalg.norm((np.c_[x, y, z] - V(.040, -.085, K.nz - .045)) / V(1.25, 1.0, 1.3), axis=1) - .062) * body; c = mix(c, X('#f4eee0'), muzzle)
    nose = s_([(-.01, .020), (.036, .024), (.060, .010), (.044, -.014), (.016, -.034), (-.01, -.038)], .004) * smooth(K.nz - .050, K.nz - .028, z) * body; c = mix(c, X('#a4645a'), nose)
    philt = smooth(.0060, .002, x) * smooth(-.040, -.048, y) * smooth(-.118, -.108, y) * smooth(K.nz - .075, K.nz - .05, z) * body; c = mix(c, X('#a5744c'), philt)
    lip = smooth(.0095, .003, np.abs(P[:, 1] - K.my(P))) * smooth(.10, .16, z) * (x < .125) * (np.linalg.norm(q, axis=1) < .6) * body; c = mix(c, X('#b98a62'), lip * .9)
    inner = smooth(.075, .058, np.linalg.norm((np.c_[x, y] - V(.193, .207)) / V(1, 1.15), axis=1)) * smooth(-.02, .01, z) * (N[:, 2] > .1); c = mix(c, X('#e08a10'), inner)
    # one curved gold band on each upper leg
    leg = (ax_ > .06) * body
    for y0, z0, z1, k in ((.66, L - .20, L + .26, 2.0), (.76, -L - .18, -L + .30, -1.6)):
        zm = (z0 + z1) / 2; yy = P[:, 1] - (y0 + k * (P[:, 2] - zm) ** 2 * np.sign(1.) * .9); wd = .024 * smooth(.20, .06, np.abs(P[:, 2] - zm)) + .002; band = smooth(.005, -.005, np.abs(yy) - wd) * (P[:, 2] > z0) * (P[:, 2] < z1) * leg * (np.abs(P[:, 2] - zm) < .19); c = mix(c, GOLD, band)
    e = X('#ff6a00')[None] * (f * (tn == 3) * (.02 + .10 * smooth(.66, .82, rr)))[:, None] + X('#ffc040')[None] * (fl * (core * .40 + .05))[:, None] + X('#ffd9a0')[None] * (((tn == 0) | (f < .5)) * (.012 + .030 * smooth(.3, -.6, N[:, 1])))[:, None]
    hm = f * np.sin(m['x'] * 9 + m['id']) * .0008
    return c, hm, np.where(nose > .5, .40, .80), e
def hard_paint(k, P, s, N, ed):
    if k == 3: c = np.tile(X('#d87800'), (len(P), 1)) * (.85 + .35 * smooth(-.2, .9, N[:, 1]))[:, None]; return c, s * 0, s * 0 + .24, c * .22
    c = np.tile(X('#f0a81c'), (len(P), 1)) * (.8 + .25 * smooth(0, .6, s))[:, None]; return c, s * 0, s * 0 + .30, c * 0
K.done(out, tex, skin_paint, hard_paint)
