"""DARK, stage 3. NOCTHAEL, the night wolf. A tall blue-black wolf in a mantle of night sky that ends in violet, with a silver mask,
one crescent on the brow and a comet for a tail. Loyal, silent, watching. Never demonic."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from hero import *
out, tex = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 2048
GLOW = '#5a6cd8'
S, L = 1.12, .43; K = Hero('dark')
K.body(S=S, L=L, H=.76, paw=1.22, limb=1.20, wide=1.08, neck=[(0, 1.06, .44), (0, 1.27, .55), (0, 1.41, .61)], head=(0, 1.53, .69), nr=(.175, .145, .135), waist=1.08,
       tail=[(0, 1.08, -.64), (0, 1.02, -.90), (0, .96, -1.22), (0, 1.04, -1.56), (0, 1.32, -1.80), (0, 1.70, -1.86)], tr=(.045, .070, .095, .095, .060, .012))
K.canine(ml=.88, mw=.98); h = K.h
K.ear((.112, .135, -.035), (.185, .50, -.085), .088, face=(.30, .05, 1), flat=.40)
EYE = [(-1.0, -.34), (-.62, .10), (.05, .36), (.72, .50), (1.14, .62), (.86, .12), (.34, -.24), (-.30, -.42), (-.72, -.44)]
K.decal((.112, .036, .235), (.52, .04, .85), .072, EYE, tilt=6, lid=.016, paint=dict(top='#0a7f92', low='#6bfff0', slit=.36, tall=.42, iris=(.12, .04, .60), glow=.75))
K.freeze()
# ---- the mantle: long blades of fur from the head down, longest at the breast, tips turn violet
ax = [V(0, 1.06, .38), V(0, 1.24, .53), V(0, 1.44, .62)]
front = lambda a: smooth(1.5, 2.9, a)
K.mane(ax, 4, [5, 6, 6, 7], lambda t, a: lerp(.46, .44, t) + .10 * front(a) * (1 - t * .7), lambda t, a: lerp(.082, .062, t), ['chest', 'neck', 'neck'], t0=.08, t1=1.02, a0=0., grav=.30, lift=.085, tip=.055, jit=.2, tint=lambda t, a: 1.)
for x, y, L_, w in ((.0, .98, .34, .070), (.070, 1.00, .30, .060), (.0, 1.16, .44, .074), (.070, 1.18, .38, .062)): p, n = K.hit(V(x, y, .42), V(x * .5, -.12, 1)); K.lock(p, V(x * .7, -1, .06), n, L_, w, 'chest', .10, .03, tint=1.)
# cheek fur and a swept crest between the ears
for a, L_, y in ((.5, .20, .01), (1.0, .25, -.05), (1.6, .24, -.11), (2.2, .18, -.16)): p, n = K.hit(h(.05, y, -.03), V(1, -.10 - .1 * a, .05)); K.lock(p, V(.66, -.20 - .34 * a, -.72), n, L_, .044, 'head', .08, .10, tint=.5)
for z, L_, x in ((.13, .26, 0), (.0, .32, 0), (-.12, .34, 0), (.04, .24, .050), (-.10, .29, .062)): p, n = K.hit(h(x, .05, z), V(x * 2, 1, .05)); K.lock(p, V(x * 1.7, .55, -.95), n, L_, .044, 'head', .14, -.06, sag=.06, tint=.7)
# ---- comet tail
K.brush(6, 5, lambda t, a: .56 - .10 * t, lambda t, a: .076 - .020 * t, t0=.10, t1=.86, lift=.10, tip=.05, tint=lambda t, a: 2.)
K.claw(.78)
# ---- paint
X = hexc; NAVY, DEEP, BLUE, VIO, PINK, SIL = X('#262b5c'), X('#12142f'), X('#33408c'), X('#7440bd'), X('#ea6cc4'), X('#e6ecfb')
r = np.random.default_rng(4); pick = [K.locks[i] for i in r.choice(len(K.locks), 40, replace=False)]; SP = np.array([l[0][int(r.integers(7, 17))] + 0 for l in pick]); SZ = r.uniform(.018, .040, len(SP)); SP = K.proj(SP)
def skin_paint(P, N):
    q = K.hp(P); x, y, z = np.abs(q[:, 0]), q[:, 1], q[:, 2]; c = mix(NAVY, NAVY * 1.25, smooth(.2, .9, N[:, 1])); c = mix(c, DEEP, smooth(.62, .10, P[:, 1]) * .9); hd = smooth(.33, .30, np.linalg.norm(q * V(1, 1, .62), axis=1) * .8)
    m = K.furmap(P); t = m['t']; f = m['on']; g = mix(NAVY, BLUE, smooth(.05, .45, t)); g = mix(g, VIO, smooth(.50, .82, t)); g = mix(g, PINK, smooth(.80, 1., t)); head = np.isin(m['tint'], (.5, .7)); g = mix(g, mix(NAVY, BLUE, smooth(.2, .9, t)), head * 1.)
    tl = m['tint'] >= 2; tp = smooth(1.18, 1.50, P[:, 1]) * smooth(-1.2, -1.5, P[:, 2]); back = smooth(-.9, -1.6, P[:, 2]); g2 = mix(NAVY, BLUE, smooth(.1, .8, t)); g2 = mix(g2, VIO, back * .75 * smooth(.1, .8, t)); g2 = mix(g2, SIL, smooth(.45, .60, tp + .25 * t + .06 * np.sin(m['id'] * 2.4))); g = np.where(tl[:, None], g2, g)
    strand = np.sin(m['x'] * 11 + 2.2 * noise3(P, 9., 2) * 3 + m['id']); g = g * (1 + .07 * strand * smooth(0, .3, t))[:, None] * (1 - .42 * m['crease'])[:, None]; c = mix(c, g, f); hm = f * strand * .0017
    # face: silver mask cut from three clean shapes, pale muzzle, dark nose
    fr = (N[:, 2] > -.1) & (z > .02) & (f < .5); s_ = lambda pts, e=.006: smooth(e, -e, poly(x, y, pts)) * fr
    mask = np.maximum(s_([(.040, .078), (.085, .116), (.150, .158), (.262, .262), (.205, .158), (.150, .128), (.092, .096)]), s_([(.074, -.050), (.125, -.040), (.180, .002), (.268, .120), (.226, .004), (.180, -.050), (.128, -.076), (.090, -.072)]))
    mask = mask * smooth(.285, .262, z); moon = np.minimum(.052 - np.hypot(x, y - .158), np.hypot(x, y - .186) - .047); mask = np.maximum(mask, smooth(-.004, .004, moon) * fr); c = mix(c, SIL, mask); low = smooth(-.012, .012, (-.098 + .06 * smooth(.25, .5, z)) - y) * smooth(.06, .16, z) * (f < .5); c = mix(c, X('#aab6e2'), low)
    nose = smooth(.050, .044, np.linalg.norm((np.c_[x, y, z] - V(0, -.014, K.nz + .018)) / V(1, .82, 1), axis=1)); c = mix(c, X('#0b0c1c'), nose)
    for C, R in K.earc: D = np.min([seg_d(np.c_[np.abs(P[:, 0]), P[:, 1:]], C[i], C[i + 1])[1] - lerp(R[i], R[i + 1], .5) * .98 for i in range(len(C) - 1)], 0); c = mix(c, X('#6a4bb0'), smooth(.006, -.006, D) * smooth(.0, .35, N[:, 2]))
    st = K.stars(P, SP, SZ) * f; c = mix(c, V(1, 1, 1), st); e = V(.75, .85, 1)[None] * st[:, None] * 1.1 + VIO[None] * (f * (~head) * smooth(.55, 1., t) * .10)[:, None]
    return c, hm, np.where(nose > .5, .30, np.where(mask > .5, .5, .74)), e
def hard_paint(k, P, s, N, ed): c = np.tile(SIL, (len(P), 1)) * (.72 + .28 * smooth(0, .5, s))[:, None]; return c, s * 0, s * 0 + .38, c * 0
K.done(out, tex, skin_paint, hard_paint)
