"""FIRE 6. FURNATUSK, the Ash Digger.
ONE IDEA: after the grass fire the warm ash stands up as a boar and goes back to dig out whoever is stuck.
Impossible body: he IS ash, heaped like a dune, ember red inside. It blows off the great shoulders in broad veils and never gets less. Mane and spine are the grass fire that made him.
Animal family: boar and warthog: wedge head on the ground line, high shoulders, small hoofs, snout, cheek shields.
FACE: long and grave, tired small eyes glowing under a heavy brow; pretends not to notice the squirrel on his neck.
HIS RING: two great tusks of cooled lava that grow out of the jaw and almost close before the face; embers jump the gap. MOTIF: the crescent. Big: tusks. Medium: mane flames, ash plates. Small: ripples of blown ash.
COLOUR: dove lilac, plum shadow, coral embers, orange fire.
DIFFERS from the class: the lowest and widest wedge, pale and cool in colour, head near the ground, dust instead of clean flame.
Power: the gap between the points of the tusks, lava and mane fire, Four-Tusk Toss / Dry Season."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from fire_a_kit import *
PI = np.pi; GLOW = '#ff8a5c'
K = Beast('fire_06'); b = K.b; B = b.bone; K.alive = .06; K.shade = (.50, .44, .62)
S, L = .90, .46
S = .74
def split(bone, j, k=1., g=1.):      # a boar's foot: thin pastern, two toes of horn with a gap, two small ones behind
    b.cap(bone, V(*j), V(j[0], .085, j[2] + .020), .036 * g, .034 * k, .02); b.ell(bone, [j[0], .098, j[2] + .012], [.052 * k, .030 * k, .050 * k], .02)
    for q in (-1, 1):
        c9 = V(j[0] + q * .031 * k, 0, j[2] + .030); K.hard([c9 + V(0, .092, -.012), c9 + V(q * .002, .055, .002), c9 + V(q * .005, .016, .020), c9 + V(q * .006, .001, .024)], np.array([.028, .032, .037, .035]) * k, 2, bone, n=14, seg=14, up=(0, 0, 1))
        K.hard([V(j[0] + q * .030 * k, .135, j[2] - .030), V(j[0] + q * .036 * k, .108, j[2] - .058), V(j[0] + q * .038 * k, .082, j[2] - .062)], np.array([.012, .013, .003]) * k, 2, bone, n=8, seg=8)
K.hoof = split
K.body(S=S, L=L, H=.80, limb=1.72, paw=1.50, hoof=True, wide=1.65, deep=.9, waist=1.6, stance=1.10, neck=[(0, .80, .50), (0, .74, .72), (0, .67, .86)], head=(0, .62, 1.00), nr=(.35, .32, .28), tail=[(0, .80, -.70), (0, .92, -.82), (0, 1.06, -.84), (0, 1.19, -.78), (0, 1.27, -.74), (0, 1.32, -.72)], tr=(.055, .034, .026, .020, .015, .008))
H, HC, h, e, c = K.H, K.hc, K.h, K._e, K._c
# the mountain of the shoulders, a deep chest, small hard hips
b.ell('chest', [0, .80, .28], [.350, .400, .420], .12, rot(12)); b.ell('chest', [0, 1.08, .20], [.200, .220, .360], .14, rot(20)); b.ell('spine', [0, .72, -.12], [.310, .300, .420], .12); b.ell('hips', [0, .72, -.52], [.270, .260, .260], .12); b.ell('chest', [.235, .66, .38], [.140, .270, .210], .08, rot(-10, 0, 8)); b.ell('hips', [.185, .60, -.52], [.130, .240, .210], .08, rot(-14, 0, 4))
b.cap('neck', [0, .84, .48], [0, .72, .90], .30, .20, .14); b.cap('neck', [.13, .70, .46], [.10, .60, .92], .20, .125, .12)      # shoulder, nape and cheek are one line
# legs with joints: a hard elbow and a knob of a wrist in front, a thigh that ends in a sharp hock behind
f, r = K.fr, K.bk
b.ell('faR', lerp(f[0], f[1], .45) + V(.01, 0, .01), [.120, .190, .165], .05, rot(-30)); b.ell('fbR', f[1] + V(0, .012, -.045), [.046, .050, .046], .03); b.ell('fbR', lerp(f[1], f[2], .30) + V(0, 0, .012), [.080, .100, .088], .03); b.ell('fcR', f[2] + V(0, .004, .020), [.066, .046, .058], .02)
b.ell('baR', lerp(r[0], r[1], .50) + V(.01, 0, 0), [.135, .230, .200], .06, rot(-24)); b.ell('bbR', lerp(r[1], r[2], .30), [.080, .105, .092], .03, rot(36)); b.cap('bcR', r[2] + V(0, .035, -.052), r[2] + V(0, -.030, -.012), .030, .036, .02)
# ================= head: a wedge, longer than broad, hollow bridge, wide cheeks, a snout like a plate
K.nz = .82; e('head', (0, .060, -.06), (.235, .225, .270), .08); K.b.slab('head', h(0, .075, .06), h(0, -.110, .72), .170 * H, .074 * H, V(0, 1, .25), .90, .08 * H); e('head', (0, -.118, .765), (.088, .072, .050), .035); e('head', (.165, -.070, .060), (.110, .165, .190), .08); e('head', (.068, -.130, .48), (.052, .066, .20), .06)
b.slab('jaw', h(0, -.185, .02), h(0, -.200, .62), .125 * H, .058 * H, V(0, 1, 0), .62, .06 * H)
K.mouth(-.160, .30, .80, .0055, .27, -3.); b.cut('head', h(.034, -.114, .812), V(.017, .023, .028) * H, .012 * H); K.nos = []
b.cut('head', h(.190, .072, .235), V(.066, .050, .075) * H, .030 * H); c('head', (.090, .148, .285), (.232, .150, .090), .034, .048, .07)
K.look('noble', at=(.155, .070, .222), look=(.72, .06, .69), size=.060, top='#b81e0a', low='#ff8a24', pupil='#180608', lash='#2c1c28', slit=.34, tall=.62, iris=(.04, .0, .80), tilt=-2, lid=0, glow=1.); K.dec[-1]['paint']['edge'] = .07
K.ear((.150, .210, .02), (.330, .430, -.05), .095, flat=.40, face=(.5, 0, 1), mid=.05)
WART = [((.262, -.020, .230), .044), ((.300, -.130, .090), .056), ((.165, -.070, .430), .032), ((.232, .180, .060), .034)]
BRW = [((.110, .182, .270), .017), ((.158, .196, .225), .022), ((.206, .192, .165), .018), ((.128, -.030, .420), .014), ((.215, .010, .290), .015), ((.120, .215, .190), .014)]      # small warts of ash on the brow and under the eye
for q, r9 in BRW: e('head', q, (r9, r9 * .8, r9), .012)      # warts of cooled lava, grown into the hide
for q, r in WART: e('head', q, (r, r * .92, r * 1.05), .035)
K.freeze(); F = FireA(K); F.eyes(glow=.85, calm=0., fibre=1.4, glint=.5, shadow=.6, edge=.06)
NL = catmull([V(0, .78, -.56), V(0, .80, -.10), V(0, .84, .28), V(0, .78, .54), V(0, .70, .80), h(0, .05, -.02), h(0, .04, .16)], 80)
def bone_z(z): return 'hips' if z < -.32 else 'spine' if z < .02 else 'chest' if z < .48 else 'neck' if z < .86 else 'head'
# ================= ash plates: long crescents that follow the wind from the face over the shoulder to the haunch
def ashpaint(cols, heat):      # wind-blown ash in long grooves; the ends are still glowing and crumble away
    def f(p, t, x, P, N): g = noise3(np.c_[x * 3., t * 1.3, P[:, 2] * 1.5], 2.6, 3) - .5; n = noise3(P, 46., 2) - .5; c = ramp(cols, np.clip(.12 + .80 * t + .55 * g, 0, 1)); e_ = smooth(.80, .97, t + .30 * n + .16 * x * t); em = smooth(.70, .84, t + .30 * n + .16 * x * t) * (1 - e_); c = mix(c, X_('#5a3a4e'), em * .8); c = mix(c, X_('#ff8a3a'), e_ * heat); return c, .0012 * g, np.full(len(t), .95), X_('#ff6a22') * (e_ * heat * .75)[:, None]
    return f
F.fn('ash', ashpaint(['#85759a', '#c6b8cf', '#efe6ee'], .95)); F.fn('ashlow', ashpaint(['#62527a', '#a594b4', '#d8c8d8'], .8))
RG = np.random.default_rng(4)
def plate(o, d, flow, L_, w, bone, pal='ash', lift=.10, tip=.06, flat=.24, sag=0., curl=0.):
    p, n = K.hit(V(*o), V(*d), .9); f = unit(V(*flow)); n = unit(n - f * (n @ f)); sd = np.cross(f, n); P = [p - n * w * .35 - f * w * .6, p + f * L_ * .22 + n * L_ * lift * .8, p + f * L_ * .50 + n * L_ * lift * 1.1 + sd * curl * L_ * .06, p + f * L_ * .78 + n * L_ * (lift * .9 + tip * .4) + sd * curl * L_ * .16 - V(0, sag * L_ * .4, 0), p + f * L_ + n * L_ * (tip + lift * .5) + sd * curl * L_ * .30 - V(0, sag * L_, 0)]; K.blade(P, np.array([.80, 1., .74, .34, .015]) * w, n, flat, bone, pal, n_=10, k0=.045, grow=False)
# drifts: low dunes of ash that lie in the hide and run with the wind; only their last end lifts
for r, (z0, k) in enumerate(((.40, 1.), (.02, 1.15), (-.36, .8))):
    for a in np.radians([34, 74, 112]): a = a + (.30 if r % 2 else 0.); plate((0, .80, z0), (np.sin(a), np.cos(a), 0), (.04, .10 * np.cos(a) - .06, -1), .78 * k * RG.uniform(.9, 1.1), .125 * k, bone_z(z0), 'ash' if a < 1.2 else 'ashlow', -.02, .05, .34, .02, 1.1)
for a in np.radians([80, 118]): plate(h(0, .0, .02), (np.sin(a), np.cos(a), 0), (.22, -.16 + .2 * np.cos(a), -1), .62 * H, .090 * H, 'head', 'ash', .01, .10, .30, -.02, .5)
# ================= the grass fire on his back: low between the brows, high on the neck, a line down to the tail
for i, t in enumerate(np.linspace(.0, .97, 24)):
    p0 = bez(NL, t); p, n = K.hit(p0, V(0, 1, 0), .6); hi = np.interp(t, [0, .3, .52, .72, .88, 1], [.13, .22, .40, .42, .26, .13]) * RG.uniform(.82, 1.12); g = i % 2
    if abs(t - .60) < .035: continue
    F.lick(V((.016 if g else -.016) * (t < .93), p[1] - .02, p[2]), V((.10 if g else -.10), 1, -.55), hi * (1.12 if g else .85), .050 if t < .9 else .034, bone_z(p[2]), .09, .30, phase=i * 1.7, more=1)
F.lick(K.tail[-1] - V(0, .02, 0), V(0, 1, -.2), .20, .034, 'tail4', .08)
# ================= ash veils that stream off the shoulders and haunches
F.stuff('ashveil', ['#8f7ea2', '#ad9bbc', '#cbbacd', '#e2c4c4'], glow=(.02, .16), dense=.95, streak=.34, edge='#ff8a60', rag=1.35, root=.26)
for n_, par, at in (('veilA', 'chest', (.30, 1.10, -.10)), ('veilB', 'chest', (.36, .85, -.05)), ('veilC', 'hips', (.24, .85, -.60)), ('veilD', 'neck', (.24, .80, .50))): K.pair(n_, par, at)
W1 = [.18, .30, .32, .19, .03]
for j in range(3):      # the great clouds: three sheets each, off the withers and off the shoulder
    o, y = .07 * j, .07 * j; F.veil([(.10 + o, 1.12, .50 - j * .10), (.20 + o, 1.27, .08), (.30 - o, 1.42 + y, -.38), (.25 + o, 1.58 + y, -.84), (.40 - o, 1.72 + y, -1.34 + .1 * j)], W1, 'ashveil', 'chest', (.55, .75, .25), 'veilAR', .20, mirror=True, bow=.16, n=14, m=6)
    F.veil([(.31 + o * .3, .94, .48 - j * .10), (.42 + o * .3, .98, .05), (.55 - o * .5, 1.02 + y, -.40), (.52 + o, 1.08 + y, -.86), (.68 - o, 1.20 + y, -1.28 + .1 * j)], W1, 'ashveil', 'chest', (.15, 1, .1), 'veilBR', .22, mirror=True, bow=.18, n=14, m=6)
for j in range(2): F.veil([(.36 + .03 * j, .70, .44), (.45 + .03 * j, .64, .10), (.50 + .04 * j, .62, -.28), (.44 + .05 * j, .66, -.70)], [.12, .21, .18, .03], 'ashveil', 'chest', (.15, 1, .1), 'veilBR', .18, mirror=True, bow=.14, n=12, m=5)
for j in range(2): F.veil([(.05 + .07 * j, 1.05, -.18), (.17 + .07 * j, 1.09, -.46), (.28 + .06 * j, .98, -.74), (.36 + .06 * j, .78, -.92), (.42 + .08 * j, .62, -1.14)], [.12, .22, .24, .19, .06], 'ashveil', 'hips', (.8, .5, 0), 'veilCR', .12, mirror=True, bow=.22, n=13, m=6)      # and some of it settles again on the haunches
F.veil([(.17, .80, .78), (.26, .84, .58), (.36, .88, .32), (.44, .96, .04)], [.10, .19, .22, .08], 'ashveil', 'neck', (.2, 1, 0), 'veilDR', .14, mirror=True, bow=.18, n=12, m=5)
# ================= two great tusks of cooled lava: out of the jaw, wide round the snout, their points almost meet before the face; a second pair, short
def tuskpaint(p, t, x, P, N):
    l, i, ed = cracks(P, .060, 5, .5, .05); n = noise3(P, 30., 3) - .5; rg = .5 + .5 * np.cos(t * 60 + 3 * n); c = ramp(['#4a2c34', '#3a2630', '#4a3038', '#33222c', '#1c1219', '#0c070c'], np.clip(t + .06 * n, 0, 1)) * (1 - .22 * rg * smooth(.5, .1, t))[:, None]; hot = smooth(.10, .02, ed) * smooth(.78, .42, t) * smooth(.02, .20, t); c = mix(c, X_('#ff7a20'), hot); return c, -.004 * hot - .002 * rg * smooth(.5, .1, t), np.full(len(t), .85), X_('#ff6a18') * (hot * .85)[:, None]
F.fn('tusk', tuskpaint); F.fn('wart', lambda p, t, x, P, N: tuskpaint(p, .30 + 0 * t, x, P * 1.7, N)); TG = [(.125, -.160, .30), (.330, -.215, .37), (.540, -.100, .43), (.635, .150, .47), (.575, .400, .52), (.375, .575, .56), (.090, .640, .58)]
K.hard2([h(*q) for q in TG], np.array([.080, .088, .080, .068, .050, .030, .002]) * H, 'tusk', 'jaw', True, n=36, seg=14, ridge=.04, rn=5)
K.hard2([h(*q) for q in ((.110, -.110, .32), (.195, -.115, .34), (.262, -.050, .39), (.268, .040, .44))], np.array([.050, .054, .038, .002]) * H, 'tusk', 'head', True, n=18, seg=12, ridge=.03, rn=5)
TC = h(0, .650, .58); B('orbspark', 'head', TC)      # embers that jump from point to point
def spark(p, t, x, P, N): c = np.ones((len(t), 1)) * X_('#ffc05a'); return c, 0 * t, np.full(len(t), .7), c * .95
F.fn('spark', spark)
for o, r in (((.0, .018, .0), .020), ((.040, .006, .0), .012), ((-.042, .004, .004), .011), ((.018, .058, .0), .008), ((-.022, .070, .0), .006)): K.ball(TC + V(*o) * H, r * H, 'spark', 'orbspark', False)
# ================= the squirrel of ash that rides in the mane, and thinks nobody saw it
q0 = bez(NL, .60); sp, _ = K.hit(q0, V(0, 1, 0), .6); Y = sp[1] - .012; Z = sp[2]; B('rider', 'chest' if Z < .48 else 'neck', [0, Y, Z])
b.ell('rider', [0, Y + .075, Z], [.048, .066, .050], .012); b.ell('rider', [0, Y + .160, Z + .034], [.040, .038, .046], .014); b.ell('rider', [0, Y + .150, Z + .074], [.018, .016, .018], .012); b.cap('rider', [.024, Y + .190, Z + .020], [.032, Y + .224, Z + .012], .012, .004, .006); b.cap('rider', [.030, Y + .10, Z + .04], [.014, Y + .100, Z + .082], .011, .009, .006); b.ell('rider', [.030, Y + .030, Z + .035], [.022, .020, .040], .010)
tl = catmull([V(0, Y + .03, Z - .035), V(0, Y + .08, Z - .10), V(0, Y + .18, Z - .10), V(0, Y + .24, Z - .055), V(0, Y + .235, Z - .02)], 10)
for i in range(9): b.cap('rider', tl[i], tl[i + 1], *np.interp([i / 9, (i + 1) / 9], [0, .3, .7, 1], [.018, .040, .044, .014]), .008)
RID = V(0, Y + .12, Z)
# ================= paint
def on_r(P): return smooth(.17, .13, np.linalg.norm((P - RID) * V(1, 1, .9), axis=1)) * (P[:, 1] > Y + .010)
def dune(A, N, q, P): w = P[:, 2] * 7.5 + P[:, 1] * 2.2 + .9 * (noise3(P, 2.6, 3) - .5) * 2; s_ = (w % 1); return smooth(.55, 1., s_) * smooth(1.0, .97, s_) * .55 * (1 - on_r(P)), '#efe6ec', 0.
def embers(A, N, q, P): l, i, ed = cracks(P, .13, 5, .55, .05); lo = np.clip(smooth(.70, .30, P[:, 1]) + .8 * smooth(.2, .8, -N[:, 1]), 0, 1) * smooth(.40, .62, noise3(P, 3.2, 3) + .12 * smooth(.7, .3, P[:, 1])); return smooth(.10, .02, ed) * lo * (q[:, 2] < .1), '#ff7a48', .85
def wart(A, N, q, P):
    m = np.max([smooth(1.7, 1.1, np.linalg.norm(q * V(1, 1, 1) - V(*c9), axis=1) / r) for c9, r in WART], axis=0) if q[:, 0].min() >= 0 else np.max([smooth(1.7, 1.1, np.linalg.norm(np.c_[np.abs(q[:, 0]), q[:, 1:]] - V(*c9), axis=1) / r) for c9, r in WART], axis=0)
    l, i, ed = cracks(P, .030, 5, .5, .05); hot = smooth(.12, .02, ed); return m, mix(X_('#3a2630'), X_('#ff7a30'), hot * .9), .7 * hot
def coals(A, N, q, P):
    Q = np.c_[np.abs(q[:, 0]), q[:, 1:]]; near = np.max([np.exp(-(np.linalg.norm(Q - V(*c9), axis=1) / (r + .035)) ** 2) for c9, r in WART + [((.150, .165, .24), .050), ((.150, .02, .29), .02), ((.120, -.160, .50), .04), ((.150, -.160, .36), .04)]], axis=0); l, i, ed = cracks(P, .042, 8, .55, .05); g = smooth(.085, .015, ed) * smooth(.30, .75, near); return g, '#ff7048', .75
def warm(A, N, q, P): return smooth(.62, .25, P[:, 1]) * .55 * (q[:, 2] < .2), '#c0506a', .05
K.pal('claw', ['#2a1a22']); K.coat('#d3c7da', '#a897b8', '#7a5f8a', tex='powder', size=.040, relief=2.2, rough=.95, tone=.22, gap=.12, bellyw=.35, mouthc='#5a1a22', marks=[dune, warm, embers,
    coals, wart, K.m_head('#6e5880', (0, -.12, .66), (.18, .15, .30), .6), K.m_head('#4a3558', (0, -.118, .80), (.115, .095, .060), .3), K.m_head('#e9deea', (0, .16, .20), (.060, .20, .26), .4),
    lambda A, N, q, P: (on_r(P), mix(X_('#7f6c90'), X_('#cbbccf'), smooth(-.3, .8, N[:, 1])), .03), K.m_dots('#3a1420', [(.030, Y + .168, Z + .066)], .0075)])
_h = b.__class__.__name__
K.pose = dict(root=[0, 0, 0], hips=[.05, -.05, 0], spine=[.03, .06, 0], chest=[.05, .06, 0], neck=[-.02, .14, 0], head=[-.10, .16, .05], faR=[-.62, 0, .02], fbR=[.85, 0, 0], fcR=[.45, 0, 0], faL=[.12, 0, 0], fbL=[-.10, 0, 0], baR=[.10, 0, 0], baL=[-.20, 0, 0], bbL=[.16, 0, 0], tail1=[0, .3, .2])
from wonder import wonder
wonder(K, flow=[('fire', .3)], shed=[('fire', .85)], into='smoke', trace='embers', power=tuple(TC + V(0, 0, .02)), reach=.34)
F.save(tris=46000)
