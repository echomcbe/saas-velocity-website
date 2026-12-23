"""DARK, end-game form. NOCTHAEL, the eclipse wolf. Two great silver horns curve round until they almost close: a black sun held over his
head. The phases of the moon glow along his side, night sky hangs from his neck and his tail is a comet. Loyal, silent, watching. Never demonic."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from hero import *
out, tex = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 2048
GLOW = '#6a70c8'
S, L = 1.14, .47; K = Hero('dark')
K.body(S=S, L=L, H=.84, paw=1.38, limb=1.42, wide=1.22, deep=1.08, neck=[(0, 1.10, .48), (0, 1.30, .61), (0, 1.43, .68)], head=(0, 1.55, .77), nr=(.200, .165, .150), waist=1.18,
       tail=[(0, 1.08, -.70), (0, 1.02, -.96), (0, .96, -1.30), (0, 1.04, -1.66), (0, 1.32, -1.92), (0, 1.72, -2.00)], tr=(.055, .085, .115, .115, .070, .012))
K.canine(ml=.88, mw=.98); h = K.h
K.ear((.112, .135, -.035), (.185, .50, -.085), .088, face=(.30, .05, 1), flat=.40)
EYE = [(-1.0, -.34), (-.62, .10), (.05, .36), (.72, .50), (1.14, .62), (.86, .12), (.34, -.24), (-.30, -.42), (-.72, -.44)]
K.decal((.112, .036, .235), (.52, .04, .85), .072, EYE, tilt=6, lid=.016, paint=dict(top='#0a7f92', low='#6bfff0', slit=.36, tall=.42, iris=(.12, .04, .60), glow=.75))
K.freeze()
# ---- the mantle: long blades of fur from the head down, longest at the breast, tips turn violet
ax = [V(0, 1.06, .42), V(0, 1.27, .58), V(0, 1.47, .69)]
front = lambda a: smooth(1.5, 2.9, a)
K.mane(ax, 4, [6, 6, 6, 7], lambda t, a: lerp(.46, .44, t) + .10 * front(a) * (1 - t * .7), lambda t, a: lerp(.082, .062, t), ['chest', 'neck', 'neck'], t0=.04, t1=1.02, a0=0., grav=.30, lift=.07, tip=.055, jit=.2, tint=lambda t, a: 1.)
for x, y, L_, w in ((.085, .99, .34, .066), (.0, .97, .40, .080), (.075, 1.17, .42, .070), (.0, 1.19, .50, .084)): p, n = K.hit(V(x, y, .42), V(x * .5, -.12, 1)); K.lock(p, V(x * .7, -1, .06), n, L_, w, 'chest', .10, .03, tint=1.)
# cheek fur and a swept crest between the ears
for a, L_, y in ((.5, .20, .01), (1.0, .25, -.05), (1.6, .24, -.11), (2.2, .18, -.16)): p, n = K.hit(h(.05, y, -.03), V(1, -.10 - .1 * a, .05)); K.lock(p, V(.66, -.20 - .34 * a, -.72), n, L_, .044, 'head', .08, .10, tint=.5)
for z, L_, x in ((.13, .26, 0), (.0, .32, 0), (-.12, .34, 0), (.04, .24, .050), (-.10, .29, .062)): p, n = K.hit(h(x, .05, z), V(x * 2, 1, .05)); K.lock(p, V(x * 1.7, .55, -.95), n, L_, .044, 'head', .14, -.06, sag=.06, tint=.7)
# ---- comet tail
K.brush(6, 5, lambda t, a: .56 - .10 * t, lambda t, a: .076 - .020 * t, t0=.10, t1=.86, lift=.10, tip=.05, tint=lambda t, a: 2.)
K.claw(.9)
# shadow licks off the back of every ankle, like dark flame
for bn, j in (('fcR', K.fr[2]), ('bcR', K.bk[2])):
    for a, L_, y in ((0., .26, -.02), (.9, .20, -.05), (-.9, .20, -.05)): d = V(np.sin(a), 0, -np.cos(a)); p, n = K.hit(V(j[0], j[1] + y, j[2]), d, .2); K.lock(p, d * .55 + V(0, .80, -.25), n, L_, .036, bn, .16, .10, curl=a * .4, tint=4.)
# ---- the eclipse: two horns that rise from behind the ears and almost close into a ring
CR, RR = h(0, .62, -.20), .50; TH = np.radians(np.linspace(-128, 82, 26)); E1 = CR + np.c_[RR * np.cos(TH) * 1.0, RR * np.sin(TH), -.10 * np.cos(TH) * 0 + .05 * np.sin(TH)]; E1 = E1[E1[:, 0] > .004]; q_ = np.linspace(0, 1, len(E1)); base = h(.075, .12, -.10)
E1 = np.vstack([[base], E1[2:]]); q_ = np.linspace(0, 1, len(E1)); HW = np.interp(q_, [0, .10, .35, .62, .86, 1], [.036, .050, .078, .062, .030, .002]); K.fins = (E1, HW)
v_, f_, s_ = sweep(E1, HW, n=70, seg=18, up=(0, 0, 1)); K.parts.append((flatten((v_, f_, s_), .42), 1, 'head', True))
# ---- paint
X = hexc; NAVY, DEEP, BLUE, VIO, PINK, SIL = X('#262b5c'), X('#12142f'), X('#33408c'), X('#7440bd'), X('#ea6cc4'), X('#e6ecfb')
r = np.random.default_rng(4); pick = [K.locks[i] for i in r.choice(len(K.locks), 40, replace=False)]; SP = np.array([l[0][int(r.integers(7, 17))] + 0 for l in pick]); SZ = r.uniform(.018, .040, len(SP)); SP = K.proj(SP)
def skin_paint(P, N):
    q = K.hp(P); x, y, z = np.abs(q[:, 0]), q[:, 1], q[:, 2]; c = mix(NAVY, NAVY * 1.25, smooth(.2, .9, N[:, 1])); c = mix(c, DEEP, smooth(.62, .10, P[:, 1]) * .9); hd = smooth(.33, .30, np.linalg.norm(q * V(1, 1, .62), axis=1) * .8)
    m = K.furmap(P); t = m['t']; f = m['on']; g = mix(NAVY, BLUE, smooth(.05, .45, t)); g = mix(g, VIO, smooth(.50, .82, t)); g = mix(g, PINK, smooth(.80, 1., t)); head = np.isin(m['tint'], (.5, .7)); g = mix(g, mix(NAVY, BLUE, smooth(.2, .9, t)), head * 1.)
    tl = (m['tint'] >= 2) & (m['tint'] < 4); tp = smooth(1.18, 1.50, P[:, 1]) * smooth(-1.2, -1.5, P[:, 2]); back = smooth(-.9, -1.6, P[:, 2]); g2 = mix(NAVY, BLUE, smooth(.1, .8, t)); g2 = mix(g2, VIO, back * .75 * smooth(.1, .8, t)); g2 = mix(g2, SIL, smooth(.45, .60, tp + .25 * t + .06 * np.sin(m['id'] * 2.4))); g = np.where(tl[:, None], g2, g)
    strand = np.sin(m['x'] * 11 + 2.2 * noise3(P, 9., 2) * 3 + m['id']); g = g * (1 + .07 * strand * smooth(0, .3, t))[:, None] * (1 - .42 * m['crease'])[:, None]; c = mix(c, g, f); hm = f * strand * .0017
    # face: silver mask cut from three clean shapes, pale muzzle, dark nose
    fr = (N[:, 2] > -.1) & (z > .02) & (f < .5); s_ = lambda pts, e=.006: smooth(e, -e, poly(x, y, pts)) * fr
    mask = np.maximum(s_([(.040, .078), (.085, .116), (.150, .158), (.262, .262), (.205, .158), (.150, .128), (.092, .096)]), s_([(.074, -.050), (.125, -.040), (.180, .002), (.268, .120), (.226, .004), (.180, -.050), (.128, -.076), (.090, -.072)]))
    mask = mask * smooth(.285, .262, z); moon = np.minimum(.052 - np.hypot(x, y - .158), np.hypot(x, y - .186) - .047); mask = np.maximum(mask, smooth(-.004, .004, moon) * fr); c = mix(c, SIL, mask); low = smooth(-.012, .012, (-.098 + .06 * smooth(.25, .5, z)) - y) * smooth(.06, .16, z) * (f < .5); c = mix(c, X('#aab6e2'), low)
    nose = smooth(.050, .044, np.linalg.norm((np.c_[x, y, z] - V(0, -.014, K.nz + .018)) / V(1, .82, 1), axis=1)); c = mix(c, X('#0b0c1c'), nose)
    for C, R in K.earc: D = np.min([seg_d(np.c_[np.abs(P[:, 0]), P[:, 1:]], C[i], C[i + 1])[1] - lerp(R[i], R[i + 1], .5) * .98 for i in range(len(C) - 1)], 0); c = mix(c, X('#6a4bb0'), smooth(.006, -.006, D) * smooth(.0, .35, N[:, 2]))
    # the phases of the moon along the flank: crescent, half, full, half, crescent
    for i, (zz, ph) in enumerate(((.135, -.62), (-.005, 0.), (-.165, 9.), (-.325, 0.), (-.465, .62))):
        yy = 1.02 + .030 * np.sin(i * .785); R_ = (.040, .048, .062, .048, .040)[i]; dy, dz = P[:, 1] - yy, P[:, 2] - zz; r_ = np.hypot(dy, dz); disc = smooth(R_ + .002, R_ - .002, r_); sg = 1. if i < 2 else -1.
        cut = 1. if ph > 5 else smooth(-.002, .002, np.hypot(dy, dz + sg * R_ * .62) - R_ * .86) if ph else smooth(-.002, .002, dz * sg); mo = disc * cut * (np.abs(P[:, 0]) > .06) * (f < .5); ring_ = smooth(.0045, .002, np.abs(r_ - R_)) * (np.abs(P[:, 0]) > .06) * (f < .5); MO = np.maximum(MO, np.maximum(mo, ring_ * .75)) if i else np.maximum(mo, ring_ * .75)
    c = mix(c, X('#dff3ff'), MO); g4 = mix(DEEP, VIO, smooth(.25, 1., t)); c = np.where(((m['tint'] == 4) & (f > .5))[:, None], g4, c)
    st = K.stars(P, SP, SZ) * f; c = mix(c, V(1, 1, 1), st); e = V(.75, .85, 1)[None] * st[:, None] * 1.1 + VIO[None] * (f * (~head) * smooth(.55, 1., t) * .10)[:, None] + V(.55, .85, 1.)[None] * (MO * .55)[:, None]
    return c, hm, np.where(nose > .5, .30, np.where(mask > .5, .5, .74)), e
def hard_paint(k, P, s, N, ed):
    if k == 1:  # silver outside, night violet with a cold light along the inner edge
        A_ = np.c_[np.abs(P[:, 0]), P[:, 1:]]; rr = np.linalg.norm((A_ - CR)[:, :2], axis=1) - RR; w = np.interp(s, np.linspace(0, 1, len(HW)), HW) + .004; q = rr / w; c = mix(X('#5d3fb0'), SIL, smooth(-.62, -.30, q)); c = mix(NAVY, c, smooth(.02, .16, s)); gl = smooth(-.60, -.92, q) * smooth(.05, .2, s); c = mix(c, X('#9ff4ff'), gl); return c, s * 0, s * 0 + .42, c * (gl * 1.1)[:, None]
    c = np.tile(SIL, (len(P), 1)) * (.72 + .28 * smooth(0, .5, s))[:, None]; return c, s * 0, s * 0 + .38, c * 0
K.done(out, tex, skin_paint, hard_paint)
