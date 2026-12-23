"""FIRE 6. FURNATUSK, the Ash Digger.
ONE IDEA: after the grass fire the warm ash stands up as a boar and goes back to dig out whoever is stuck.
Impossible body: he IS ash, heaped like a dune, ember red inside. It blows off the great shoulders in broad veils and never gets less. Mane and spine are the grass fire that made him.
Animal family: boar and warthog: wedge head on the ground line, high shoulders, small hoofs, snout, cheek shields.
FACE: long and grave, tired small eyes glowing under a heavy brow; pretends not to notice the squirrel on his neck.
HIS RING: four tusks of cooled lava that hang free before the face, tip to tip. MOTIF: the crescent. Big: tusks. Medium: mane flames, ash plates. Small: ripples of blown ash.
COLOUR: dove lilac, plum shadow, coral embers, orange fire.
DIFFERS from the class: the lowest and widest wedge, pale and cool in colour, head near the ground, dust instead of clean flame.
Power: the ring of tusks before the face, lava and mane fire, Four-Tusk Toss / Dry Season."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from fire_a_kit import *
PI = np.pi; GLOW = '#ff8a5c'
K = Beast('fire_06'); b = K.b; B = b.bone; K.alive = .06; K.shade = (.50, .44, .62)
S, L = .90, .46
S = .74
K.body(S=S, L=L, H=.80, limb=2.35, paw=1.75, hoof=True, wide=1.65, deep=.9, waist=1.6, stance=1.10, neck=[(0, .80, .50), (0, .74, .72), (0, .67, .86)], head=(0, .62, 1.00), nr=(.30, .27, .23), tail=[(0, .80, -.70), (0, .92, -.82), (0, 1.06, -.84), (0, 1.19, -.78), (0, 1.27, -.74), (0, 1.32, -.72)], tr=(.055, .034, .026, .020, .015, .008))
H, HC, h, e, c = K.H, K.hc, K.h, K._e, K._c
# the mountain of the shoulders, a deep chest, small hard hips
b.ell('chest', [0, .80, .28], [.350, .400, .420], .12, rot(12)); b.ell('chest', [0, 1.08, .20], [.200, .220, .360], .14, rot(20)); b.ell('spine', [0, .72, -.12], [.310, .300, .420], .12); b.ell('hips', [0, .72, -.52], [.270, .260, .260], .12); b.ell('chest', [.235, .66, .38], [.140, .270, .210], .08, rot(-10, 0, 8)); b.ell('hips', [.185, .60, -.52], [.130, .240, .210], .08, rot(-14, 0, 4))
# ================= head: a wedge, longer than broad, hollow bridge, wide cheeks, a snout like a plate
K.nz = .82; e('head', (0, .060, -.06), (.235, .225, .270), .08); K.b.slab('head', h(0, .075, .06), h(0, -.110, .72), .170 * H, .074 * H, V(0, 1, .25), .90, .08 * H); e('head', (0, -.118, .765), (.088, .072, .050), .035); e('head', (.165, -.070, .060), (.110, .165, .190), .08); e('head', (.068, -.130, .48), (.052, .066, .20), .06)
b.slab('jaw', h(0, -.185, .02), h(0, -.200, .62), .125 * H, .058 * H, V(0, 1, 0), .62, .06 * H)
K.mouth(-.162, .24, .80, .0065, .30, 1.); b.cut('head', h(.034, -.114, .812), V(.017, .023, .028) * H, .012 * H); K.nos = []
b.cut('head', h(.185, .070, .225), V(.070, .055, .070) * H, .040 * H); c('head', (.050, .172, .290), (.222, .128, .130), .030, .034, .07)
K.look('noble', at=(.150, .075, .232), look=(.70, .10, .70), size=.082, top='#e23c1c', low='#ffc45a', pupil='#22060c', lash='#2a1626', slit=.42, tall=.62, iris=(.06, .02, .60), tilt=-6, lid=.016, glow=.9)
K.ear((.150, .210, .02), (.330, .430, -.05), .095, flat=.40, face=(.5, 0, 1), mid=.05)
K.freeze(); F = FireA(K); F.eyes(glow=.75, calm=.2)
NL = catmull([V(0, .78, -.56), V(0, .80, -.10), V(0, .84, .28), V(0, .78, .54), V(0, .70, .80), h(0, .05, -.02), h(0, .04, .16)], 80)
def bone_z(z): return 'hips' if z < -.32 else 'spine' if z < .02 else 'chest' if z < .48 else 'neck' if z < .86 else 'head'
# ================= ash plates: long crescents that follow the wind from the face over the shoulder to the haunch
def ashpaint(cols, heat):      # wind-blown ash in long grooves; the ends are still glowing and crumble away
    def f(p, t, x, P, N): g = noise3(np.c_[x * 7., t * 1.3, P[:, 2] * 1.5], 2.6, 3) - .5; n = noise3(P, 46., 2) - .5; c = ramp(cols, np.clip(.12 + .80 * t + .55 * g, 0, 1)); e_ = smooth(.80, .97, t + .30 * n + .16 * x * t); em = smooth(.70, .84, t + .30 * n + .16 * x * t) * (1 - e_); c = mix(c, X_('#5a3a4e'), em * .8); c = mix(c, X_('#ff8a3a'), e_ * heat); return c, .004 * g, np.full(len(t), .95), X_('#ff6a22') * (e_ * heat * .75)[:, None]
    return f
F.fn('ash', ashpaint(['#85759a', '#c6b8cf', '#efe6ee'], .95)); F.fn('ashlow', ashpaint(['#62527a', '#a594b4', '#d8c8d8'], .8))
RG = np.random.default_rng(4)
def plate(o, d, flow, L_, w, bone, pal='ash', lift=.10, tip=.06, flat=.24, sag=0., curl=0.):
    p, n = K.hit(V(*o), V(*d), .9); f = unit(V(*flow)); n = unit(n - f * (n @ f)); sd = np.cross(f, n); P = [p - n * w * .35 - f * w * .6, p + f * L_ * .22 + n * L_ * lift * .8, p + f * L_ * .50 + n * L_ * lift * 1.1 + sd * curl * L_ * .06, p + f * L_ * .78 + n * L_ * (lift * .9 + tip * .4) + sd * curl * L_ * .16 - V(0, sag * L_ * .4, 0), p + f * L_ + n * L_ * (tip + lift * .5) + sd * curl * L_ * .30 - V(0, sag * L_, 0)]; K.blade(P, np.array([.80, 1., .74, .34, .015]) * w, n, flat, bone, pal, n_=10, k0=.045, grow=False)
for r, (z0, k) in enumerate(((.46, .95), (.22, 1.2), (-.04, 1.05), (-.32, .8))):      # great ash shoals over the shoulder: broad at the root, long, thin, lifting off at the tips
    for a in np.radians([22, 50, 80, 108]): a = a + (.24 if r % 2 else 0.); plate((0, .80, z0), (np.sin(a), np.cos(a), 0), (.06, .16 * np.cos(a) + .02, -1), .66 * k * RG.uniform(.88, 1.12), .118 * k, bone_z(z0), 'ash' if a < 1.2 else 'ashlow', .06, .22, .24, -.10, .8)
for r, z0 in enumerate((.10, -.06)):      # cheek shields
    for a in np.radians([70, 102, 134]): a = a + .25 * r; plate(h(0, .0, z0), (np.sin(a), np.cos(a), 0), (.35, -.10 + .25 * np.cos(a), -1), (.46 + .06 * r) * H, .066 * H, 'head', 'ash', .08, .16, .24, -.05, .6)
for a in np.radians([112, 140, 166]): plate((0, .70, .72), (np.sin(a), np.cos(a), 0), (0, -.7, -.8), .34, .058, 'neck', 'ashlow', .08, .12, .24, 0., .4)
for zz, xx in ((.44, .24), (.30, .26)): plate((.05, .44, zz - .02), (1, 0, .1), (0, -1, -.25), .34, .055, 'faR', 'ashlow', .05, .08, .24)
# ================= the grass fire on his back: low between the brows, high on the neck, a line down to the tail
for i, t in enumerate(np.linspace(.0, .97, 24)):
    p0 = bez(NL, t); p, n = K.hit(p0, V(0, 1, 0), .6); hi = np.interp(t, [0, .3, .52, .72, .88, 1], [.13, .22, .40, .42, .26, .13]) * RG.uniform(.82, 1.12); g = i % 2
    if abs(t - .60) < .035: continue
    F.lick(V((.016 if g else -.016) * (t < .93), p[1] - .02, p[2]), V((.10 if g else -.10), 1, -.55), hi * (1.12 if g else .85), .050 if t < .9 else .034, bone_z(p[2]), .09, .30, phase=i * 1.7, more=1)
F.lick(K.tail[-1] - V(0, .02, 0), V(0, 1, -.2), .20, .034, 'tail4', .08)
# ================= ash veils that stream off the shoulders and haunches
F.stuff('ashveil', ['#a08fb0', '#b4a2c0', '#cdbccd', '#e0b8b4'], glow=(.02, .20), dense=.82, streak=.42, edge='#ff7a50', rag=1.5)
for n_, par, at in (('veilA', 'chest', (.30, 1.10, -.10)), ('veilB', 'chest', (.36, .85, -.05)), ('veilC', 'hips', (.24, .85, -.60))): K.pair(n_, par, at)
for j, (y9, o9) in enumerate(((0., 0.), (.05, -.07))):
    F.veil([(.12, 1.20, .34 - j * .2), (.24, 1.30, -.06), (.34 + o9, 1.42 + y9, -.46), (.28 + o9, 1.62 + y9, -.84), (.42 + o9, 1.78 + y9, -1.22)], [.16, .26, .30, .25, .10], 'ashveil', 'chest', (.50, .8, .3), 'veilAR', .18, mirror=True)
    F.veil([(.30, .98, .30 - j * .2), (.41, 1.00, -.08), (.54 + o9, 1.06 + y9, -.46), (.50 + o9, 1.18 + y9, -.86), (.66 + o9, 1.30 + y9, -1.20)], [.16, .26, .28, .22, .08], 'ashveil', 'chest', (.12, 1, .1), 'veilBR', .20, mirror=True)
F.veil([(.17, .92, -.36), (.25, .95, -.68), (.34, .92, -1.02), (.30, 1.02, -1.40)], [.16, .22, .19, .06], 'ashveil', 'hips', (.3, 1, 0), 'veilCR', .18, mirror=True)
F.veil([(.30, .62, .40), (.42, .50, .12), (.50, .48, -.22), (.46, .54, -.56)], [.10, .15, .14, .05], 'ashveil', 'chest', (.1, 1, .1), 'veilBR', .16, mirror=True)
# ================= four tusks of cooled lava, free in the air, tip to tip
TC = h(0, -.03, .62); TR_ = .41; K.TC = TC; B('ringpoint', 'head', TC)
def tuskpaint(p, t, x, P, N):
    l, i, ed = cracks(P, .055, 5, .5, .05); n = noise3(P, 30., 3) - .5; c = ramp(['#ff9a30', '#8a2a1a', '#2c1c24', '#3a2830', '#5a3a3c', '#ff8a3a'], np.clip(t + .06 * n, 0, 1)); hot = smooth(.10, .02, ed) * smooth(.95, .15, t); ro = smooth(.16, .02, t); ti = smooth(.90, 1., t); c = mix(c, X_('#ff7a20'), hot); return c, -.004 * hot, np.full(len(t), .85), X_('#ff6a18') * (hot * .75 + .8 * ro + .7 * ti)[:, None]
F.fn('tusk', tuskpaint)
for nm, a0, a1, w in (('tuskup', 82, 6, .056), ('tusklow', -82, -2, .076)):      # both pairs mirrored: up from the chin, down from the brow
    K.pair(nm, 'head', TC + V(np.cos(np.radians((a0 + a1) / 2)) * TR_, np.sin(np.radians((a0 + a1) / 2)) * TR_, 0)); aa = np.radians(np.linspace(a0, a1, 7)); P = [TC + V(np.cos(q) * TR_ * 1.10, np.sin(q) * TR_, .10 * np.cos(q) ** 2 * -1 + .04 * j / 6) for j, q in enumerate(aa)]; K.hard2(P, np.array([.42, .92, 1., .84, .58, .30, .015]) * w, 'tusk', nm + 'R', True, n=30, seg=14, ridge=.04, rn=5, up=(0, 0, 1))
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
def warm(A, N, q, P): return smooth(.62, .25, P[:, 1]) * .55 * (q[:, 2] < .2), '#c0506a', .05
K.pal('claw', ['#2a1a22']); K.coat('#d3c7da', '#a897b8', '#7a5f8a', tex='hide', size=.045, relief=.8, rough=.95, tone=.20, gap=.30, bellyw=.35, mouthc='#5a1a22', marks=[dune, warm, embers,
    K.m_head('#6e5880', (0, -.12, .66), (.18, .15, .30), .6), K.m_head('#4a3558', (0, -.118, .80), (.115, .095, .060), .3), K.m_head('#5e4872', (.16, .070, .235), (.105, .070, .11), .35), K.m_head('#e9deea', (0, .16, .20), (.060, .20, .26), .4), K.m_line('#ff8a58', [(.215, .02, .22), (.235, -.05, .16), (.215, -.13, .10)], .010, .5, head=True), K.m_line('#ff8a58', [(.175, -.005, .28), (.18, -.07, .24), (.16, -.13, .20)], .008, .5, head=True),
    lambda A, N, q, P: (on_r(P), mix(X_('#b8a4c0'), X_('#fff0e4'), smooth(-.2, .8, N[:, 1])), .12), K.m_dots('#3a1420', [(.030, Y + .168, Z + .066)], .0075)])
_h = b.__class__.__name__
K.pose = dict(root=[0, 0, 0], hips=[.05, -.05, 0], spine=[.03, .06, 0], chest=[.05, .06, 0], neck=[-.02, .14, 0], head=[-.10, .16, .05], faR=[-.62, 0, .02], fbR=[.85, 0, 0], fcR=[.45, 0, 0], faL=[.12, 0, 0], fbL=[-.10, 0, 0], baR=[.10, 0, 0], baL=[-.20, 0, 0], bbL=[.16, 0, 0], tail1=[0, .3, .2])
from wonder import wonder
wonder(K, flow=[('fire', .3)], shed=[('ash', .8), ('fire', .85)], into='smoke', trace='embers', power=tuple(TC + V(0, 0, .02)), reach=.34)
F.save(tris=46000)
