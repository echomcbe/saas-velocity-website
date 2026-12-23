"""ELECTRIC 12. RAMPERE, the answer to thunder.
Power: his horns. They are not horn, they are the last thunder, stacked ring on ring like the waves of a sound and rolled up into two gigantic spirals. The rings light up one after another towards the heart of the spiral; when both hearts are white a bolt jumps between them: Thunder Answers.
One idea: a ram who talks with the storm and always has the last word.
Impossible body: a storm hangs round his neck. Chest and shoulders are one dark thundercloud with copper evening light on its heads and lightning running about inside it. From the hooves light climbs up in the legs.
Pose: as on the highest needle of the cliffs, hooves close together, chest high, the head lowered to strike, eyes on you.
Differs from the class: 01 sits, 02 coils, 03 flies upright, 04 lies low, 05 prowls, 07 charges. He stands on one spot, two circles wider than his own body; the only one whose power is sound.
Motif: ring in ring. 60 storm indigo, 30 copper rose, 10 electric blue, gold at the very tips."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from electric_a_kit import *
from wonder import wonder
K = Beast('electric_12'); GLOW = '#58b8ff'; F = Volt(K); g = np.random.default_rng(12)
S, L, H = 1.04, .40, .70
K.quad(S=S, L=L, H=H, neck=[(0, .97, .42), (0, 1.16, .58), (0, 1.30, .69)], head=(0, 1.35, .80), tail=[(0, .96, -.54), (0, .97, -.62), (0, .93, -.69), (0, .86, -.73), (0, .79, -.74), (0, .72, -.72)], tr=(.055, .05, .045, .04, .03, .010), nr=(.19, .15, .125), limb=1.02, wide=1.06, deep=1.06, paw=.98, hoof=True, waist=.92)
b, B = K.b, K.b.bone; h = K.h
mo_ = K.mouth; K.mouth = lambda y, z0, z1, o=.0065, w=.2, up=0.: mo_(y - .004, z0 + .05, z1, o, w, -5.)   # an earnest mouth, no smile
K.long(ml=.66, mw=1.22, brow=1.0, nose=1.10, cheek=1.0)
b.ell('head', h(0, .12, .02), V(.180, .11, .16) * H, .05 * H); b.cap('head', h(0, .10, .18), h(0, .015, .46), .062 * H, .050 * H, .05 * H)      # skull cap, strong roman nose
b.cap('head', h(.085, -.075, .27), h(.150, -.030, .06), .022 * H, .034 * H, .03 * H)   # brow, cheekbone
b.ell('jaw', h(0, -.185, .20), V(.050, .040, .11) * H, .04 * H)
K.ear((.150, .015, -.04), (.400, -.060, .03), .062, face=(.2, .3, 1.))
b.ell('hips', V(.115, .94, -.36), V(.175, .215, .215), .08)   # full haunch: the root of the hind leg stays inside when he goes down
# ------------------------------------------------------------ eyes: real ones, deep under the brow
EG = unit(V(.62, -.04, .78)); EC = h(.106, .016, .112); ER = .083 * H; b.cap('head', h(.055, .078, .225), h(.178, .100, .060), .030 * H, .038 * H, .075 * H); socket(K, 'head', EC, EG, ER, (.98, .70), roll=-6, lid=1.16, k=.026)
b.cap('head', h(.105, -.070, .32), h(.140, -.060, .04), .022 * H, .050 * H, .08 * H); b.cap('neck', h(0, -.10, -.02), V(0, 1.02, .56), .115, .150, .10); K.freeze(); ball_eye(F, 'eye_', EC, EG, ER, ('#4a1c06', '#c4701a', '#ffd27a'), rim='#160a08', white='#1c1220', pupil=(.62, .26), size=.74, glow=.22, up=(.16, 1, 0))
# ------------------------------------------------------------ the storm he wears: one dark mass, and tufts of real cloud that wrap it and break off
MB = [((0, .84, .44), (.200, .235, .180)), ((0, 1.04, .38), (.205, .180, .20)), ((0, 1.14, .52), (.165, .150, .165)), ((0, 1.24, .60), (.135, .120, .130)), ((.10, .98, .24), (.135, .200, .180)), ((0, 1.10, .16), (.110, .085, .22)), ((0, .68, .48), (.120, .110, .100))]
i0 = len(b.p); bnm = lambda p: 'neck' if p[1] > 1.06 and p[2] > .40 else 'chest' if p[2] > -.02 else 'hips'
for c, r in MB: b.ell(bnm(c), V(*c), V(*r), .08)
K.freeze(); cl_ = lambda P: np.min([np.linalg.norm((np.c_[np.abs(P[:, 0]), P[:, 1:]] - V(*c)) / V(*r), axis=1) for c, r in MB], 0); face_free = lambda P: np.linalg.norm((P - K.h(0, -.02, .22)) / V(1, 1, 1.35), axis=1) > .255
# along the spine the cloud gets smaller towards the tail
for i, z in enumerate(np.linspace(.04, -.56, 8)):
    q, n = K.hit(V(0, .92, z), V(0, 1, 0), .5); r = lerp(.090, .030, i / 7) * g.uniform(.88, 1.14); b.ell(bnm(q), q - n * r * .25, V(r * 1.05, r * .80, r * 1.25), .034)
    if i < 7: q, n = K.hit(V(0, .92, z - .04), V(.75, 1, 0), .5); b.ell(bnm(q), q - n * r * .40, V(r * .85, r * .60, r * 1.1), .034)
K.freeze()
CLOUD = np.array([[*q[2:5], *q[5:8]] for q in b.p[i0:]])
Fl = Fleece(F, {'top': ('#5a2f58', '#a85a62', '#e09a78', '#f8cfae', '#fff2e2'), 'mid': ('#2c1f58', '#5a3a7c', '#94588c', '#cc8590', '#f2c0ac'), 'low': ('#161238', '#2a2260', '#4c3a86', '#7e5ea6', '#b892c6'), 'lit': ('#2c2670', '#5048b0', '#7c80e4', '#b0bcff', '#f4f6ff')}, hot='#6f8cff', S=768, wool=1.)
P, N = scatter_skin(K, 16000, (0, .45, -.20), (.45, 1.50, .78), .150, lambda P, N: (cl_(P) < 1.22) & face_free(P) & (np.linalg.norm((np.c_[np.abs(P[:, 0]), P[:, 1:]] - h(.30, -.02, -.02)) / V(1.5, 1, 1), axis=1) > .10) & (np.linalg.norm(np.c_[np.abs(P[:, 0]), P[:, 1:]] - EC, axis=1) > .185), 4)
for p, n in zip(P, N):   # great painted billows wrap him; where the cloud ends they stand up and tear off
    y = p[1] + .10 * n[1] + g.uniform(-.13, .13); q = g.random(); pal = 'lit' if q < .24 and .72 < y < 1.10 else 'top' if y > 1.08 else 'mid' if y > .88 else 'low'; m_ = p[0] < .035; p = p * V(not m_, 1, 1); edge = p[1] < .74 or p[2] < .14; Fl.tuft(p, n * V(not m_, 1, 1), (0, 1, -.35), g.uniform(.48, .60), pal, bnm(p), mirror=not m_, dome=.17, stand=.62 if edge else 0, wide=1.15, lift=.012)
# real curls, little snail shells of cloud: they make the outline of the wool and thin out over back and haunch
K.pal('curlT', ['#7a3f58', '#c87c68', '#f2b894', '#fff0dc'], rough=.95); K.pal('curlM', ['#3a2768', '#7a4a88', '#c0828c', '#efc0b0'], rough=.95); K.pal('curlL', ['#1c1748', '#3a2f78', '#66509e', '#a486c4'], rough=.95); K.pal('curlB', ['#2c2870', '#4a50b8', '#7f92f0', '#cfdcff'], glow=(.10, .22), rough=.95)
def curl(p, n, R_, pal, bone, mir):
    n = unit(n + g.normal(size=3) * .22); a0 = unit(np.cross(n, V(0, 1, 0) + g.normal(size=3) * .3)); b0 = np.cross(n, a0); s_ = np.linspace(0, 1, 12); an_ = g.uniform(0, 6.28) + g.choice([-1, 1]) * s_ * 2 * np.pi * 1.40; rr = R_ * (1 - .86 * s_ ** .85); F.tube(p + n * (R_ * (-.10 + .62 * s_))[:, None] + (a0 * np.cos(an_)[:, None] + b0 * np.sin(an_)[:, None]) * rr[:, None], R_ * (.42 - .20 * s_), pal, bone, seg=5, mirror=mir, cap=False, raw=True)
cn = 0
for (p, n) in zip(*scatter_skin(K, 14000, (0, .56, -.74), (.45, 1.50, .74), .058, lambda P, N: (P[:, 1] > .62) & face_free(P) & (np.linalg.norm(np.c_[np.abs(P[:, 0]), P[:, 1:]] - EC, axis=1) > .165), 11)):
    back = smooth(.12, -.62, p[2]); low_ = smooth(1.02, .74, p[1]); wool = cl_(p[None])[0] < 1.16
    if wool:
        if not (p[1] < .78 or p[1] > 1.02 or g.random() < .62): continue
    elif p[2] > .10 or g.random() > 1.15 - .50 * back - .60 * low_: continue
    y = p[1] + .10 * n[1] + g.uniform(-.08, .08); m_ = p[0] < .03; p = p * V(not m_, 1, 1); n = n * V(not m_, 1, 1); R_ = g.uniform(.046, .066) if wool else lerp(.050, .020, np.clip(back * .75 + low_ * .45, 0, 1)) * g.uniform(.85, 1.15)
    curl(p + n * (.045 if wool else .0), n, R_, 'curlB' if wool and g.random() < .16 else 'curlT' if y > 1.08 else 'curlM' if y > .88 else 'curlL', bnm(p), not m_); cn += 1
print('curls', cn)
for i, z in enumerate(np.linspace(.0, -.22, 3)):
    p, n = K.hit(V(0, .92, z), V(0, 1, 0), .5); sz = lerp(.46, .34, i / 2); Fl.tuft(p, n, (0, .3, -1), sz, 'top' if i % 3 else 'mid', bnm(p), mirror=False, dome=.26, stand=.62, wide=1.0, lift=.01)
print('fleece', len(P))
# ------------------------------------------------------------ the horns: thunder, stacked and rolled up
TURN, SH = 2.10, .50; n_ax = unit(V(.60, .06, .80)); Cc = K.hc + V(.565, .335, -.10); e1 = unit(V(1, 0, 0) - n_ax * n_ax[0]); e2 = np.cross(n_ax, e1); e2 = e2 if e2[1] > 0 else -e2; R0 = .535; A0 = np.radians(206)
def spiral(u): a = A0 - u * TURN * 2 * np.pi; r = R0 * SH ** (u * TURN); O = e1 * np.cos(a)[:, None] + e2 * np.sin(a)[:, None]; return Cc + O * r[:, None] + n_ax * ((1 - SH ** (u * TURN)) * .26)[:, None], r, O
NR = 23; q0 = np.linspace(0, TURN * NR, int(TURN * NR * 6) + 1); u = q0 / (TURN * NR); m = len(u); C, r, O = spiral(u); k = smooth(.085, 0, u)[:, None]; root = K.hc + V(.062, .075, -.02) * H / .6; C = C * (1 - k) + (root + (C - C[0]) * .50) * k; f_ = q0 % 1
prof = np.interp(f_, [0, .12, .30, .60, .84, .92, 1.], [.90, .84, .86, .95, 1.10, 1.09, .92]); TH = r * .27 * prof * (1 - .34 * smooth(.10, 0, u)) * smooth(1.0, .95, u) ** .5 + .003; T = unit3(np.gradient(C, axis=0)); A_ = unit3(O - T * (O * T).sum(1)[:, None]); W_ = np.cross(T, A_); SG = 26; an = np.linspace(0, 2 * np.pi, SG + 1); sec = 1 + .13 * np.cos(an) - .05 * np.cos(2 * an)
G = C[:, None] + (A_[:, None] * (np.cos(an) * .92 * sec)[None, :, None] + W_[:, None] * (np.sin(an) * sec)[None, :, None]) * TH[:, None, None]; v = G.reshape(-1, 3); fc = gridf(m, SG + 1); fc = fc if np.cross(v[fc[0, 1]] - v[fc[0, 0]], v[fc[0, 2]] - v[fc[0, 0]]) @ (v[fc[0]].mean(0) - C[0]) > 0 else fc[:, ::-1]
DU = np.linalg.norm(np.gradient(C, u, axis=0), axis=1)
def ring_t(P, t):   # where on the spiral is this point? Asked of the point itself: the baked number slips to the next turn where two turns nearly touch
    A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; o = np.array(t, float).copy()
    for i in range(0, len(A), 20000): D = A[i:i + 20000, None] - C[None]; al = np.einsum('ijk,jk->ij', D, T); ds = np.linalg.norm(D, axis=2); al2 = np.where(ds < 1.45 * TH[None], np.abs(al), 9.); j = al2.argmin(1); k_ = np.arange(len(j)); good = al2[k_, j] < 1.; o[i:i + 20000] = np.where(good, np.clip(u[j] + al[k_, j] / DU[j], 0, 1), o[i:i + 20000])
    return o
def p_horn(p, t, x, P, N):   # copper crest, storm blue slope, light in every gap: dim at the skull, white at the heart
    t = ring_t(P, t); q = t * TURN * NR; f = q % 1; n1 = noise3(P, 6., 4) - .5; n2 = noise3(P, 38., 3) - .5; w_ = f + .10 * n1; crest = smooth(.50, .84, w_) * smooth(1., .95, f); c = ramp(['#0d1138', '#1b2160', '#2b3590', '#3a55c8'], np.clip(.25 + .55 * t + .5 * n1 + .25 * n2, 0, 1)); cop = mix(np.tile(hexc('#b4603a'), (len(t), 1)), hexc('#ffd68a'), smooth(.35, 1., t)); c = mix(c, cop, crest * .95); c = mix(c, hexc('#ffe9c0'), smooth(.80, .88, w_) * smooth(.97, .93, f) * (.35 + .5 * t))
    fine = .5 + .5 * np.cos(2 * np.pi * f * 4); e = np.minimum(f, 1 - f); lit = .06 + .94 * smooth(.12, .85, t) ** 1.2; e1_ = np.where(f < .5, f, (1 - f) * 2.5); core = smooth(.095, .02, e1_); wide = np.exp(-(e1_ / .22) ** 2) * lit; fork_ = np.abs(noise3(P, 11., 3) - .5) * 2; a = np.maximum(core, smooth(.040, .010, fork_) * smooth(.55, .10, f) * .8 * lit); bl = mix(np.tile(hexc('#2a6cf0'), (len(t), 1)), hexc('#eaf8ff'), lit); c = mix(c, hexc('#3f8cff'), wide * .55); c = mix(c, bl, a * (.35 + .65 * lit)); return c, .0016 * fine - .003 * a, np.full(len(t), .62), bl * (a * lit)[:, None] + hexc('#2f7cff') * (wide * .35)[:, None]
F.fn('horn', p_horn); F.mesh(v, fc, 'horn', np.repeat(u, SG + 1), np.tile(np.linspace(0, 1, SG + 1), m), 'head', True)
heart = C[-1]; HR = r[-1] * .55; F.fn('heart', lambda p, t, x, P, N: (np.tile(hexc('#f4fbff'), (len(t), 1)), 0 * t, 0 * t + .9, np.tile(hexc('#e8f7ff'), (len(t), 1)))); K.ball(heart, HR * .55, 'heart', 'head', True)
def glowball(u, v): r_ = np.hypot(u * 2 - 1, v * 2 - 1); a = np.exp(-(r_ / .42) ** 2) * smooth(1, .75, r_); c = mix(np.tile(hexc('#3f8cff'), (len(u), 1)), hexc('#e8f8ff'), np.exp(-(r_ / .25) ** 2)); return c, c, a * .9
F.glass('glow', glowball, 256); w3 = np.linspace(-1, 1, 3); F.pane('glow', heart + n_ax * .02 + (e1[None, None] * w3[None, :, None] + e2[None, None] * w3[:, None, None]) * .17, None, 'head', True)
a_, z_ = heart + V(-.05, .01, .19), heart * V(-1, 1, 1) + V(.05, .01, .19); mid = F.zig(a_, z_, .070, 23, 5, (0, .02, .10)); F.bolt(heart, heart * V(-1, 1, 1), .0165, 'head', forks=3, seed=23, thin=.95, fork=.24, sag=(0, .05, .10), glow=4.5, pts=even(np.vstack([heart, lerp(heart, a_, .5) + V(.012, .012, 0), mid, lerp(heart * V(-1, 1, 1), z_, .5) + V(-.012, .012, 0), heart * V(-1, 1, 1)]), len(mid) + 16))      # from ball to ball, in front of the inner turns
# ------------------------------------------------------------ light that climbs from the hooves
VN = []
for n_, J in (('f', K.fr), ('b', K.bk)):
    for s_ in range(3):
        gg = np.random.default_rng(40 + s_ + 7 * (n_ == 'b')); a = [.4, 2.3, 4.4][s_]; top = [2.35, 1.7, 1.25][s_]; ts = np.linspace(0, top, 26); Q = []
        for t in ts: i = min(2, int(t)); j = [3, 2, 1, 0]; p = lerp(J[j[i]], J[j[i + 1]], t - i); a += gg.uniform(-.55, .55); Q.append(p + V(np.cos(a), 0, np.sin(a)) * .10)
        Q = K.proj(np.array(Q)); VN.append(np.c_[even(Q, 220), np.linspace(.0052, .0010, 220)])
VN = np.vstack(VN); VT = cKDTree(VN[:, :3]); veins = lambda A, N, q, P: (lambda d, j: (smooth(1.15, .85, d / VN[j, 3]), hexc('#bfe8ff'), smooth(.0008, .0035, VN[j, 3])))(*VT.query(A, workers=2)); veinh = lambda A, N, q, P: (lambda d, j: (smooth(5.5, 1., d / VN[j, 3]) * .55, hexc('#2f7cff'), .6))(*VT.query(A, workers=2))
def cloudskin(P, N):   # lit from above in copper, from within in blue: the light sits deep between the billows
    A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; d = np.min([np.linalg.norm((A - q[:3]) / q[3:], axis=1) for q in CLOUD], 0); on = smooth(1.34, 1.10, d) * face_free(P) * smooth(-.16, .02, P[:, 2]); li, re = boil(P, N, .17); up = np.clip(.30 + .30 * N[:, 1] + .55 * (P[:, 1] - 1.0) + .60 * li, 0, 1); c = ramp(['#1a1444', '#3a2c74', '#7a4a80', '#c8786e', '#f2b48e', '#ffe6cc'], up)
    w = noise3(P, 4.6, 2); gl = smooth(.53, .70, w) * smooth(.60, .15, up) * (.55 + .45 * smooth(.1, -.3, li)); c = mix(c, hexc('#8fa8ff'), gl * .45); return on, c, .014 * re, hexc('#6f86ff') * (gl * .40)[:, None] + c * .05
sk0 = K._skin
def skin(P, N):
    c, hm, ro, em = sk0(P, N); q = K.hp(P); hd = smooth(.62, .50, np.linalg.norm(P - K.hc, axis=1) / H) * (np.linalg.norm(em, axis=1) < .02)      # the head wears short hair that runs from the horns down to the nose
    w_ = noise3(q, 5., 2) - .5; Q_ = np.c_[q[:, 0] + .020 * w_, q[:, 1] + .020 * w_, q[:, 2] * .10]; st = .55 * noise3(Q_, 46., 1) + .45 * noise3(Q_ + 7., 21., 1); st = np.clip((st - .5) * 1.5 + .5, 0, 1); bz = blaze(None, None, q, None)[0] * hd
    bz = np.clip(bz + (st - .5) * 1.5 * bz * (1 - bz) * 4, 0, 1) * (bz > .02); c = mix(c, ramp(['#a05a3c', '#c07a50', '#d6946a', '#e6b088'], st), bz * .97); c = c * (1 + (.55 * (st - .5) * hd * (1 - bz)))[:, None]; hm = hm * (1 - .9 * bz) + .0012 * (st - .5) * hd
    on, c2, h2, e2 = cloudskin(P, N); w = on[:, None]; return c * (1 - w) + c2 * w, hm * (1 - on) + h2 * on, np.maximum(ro, on * .95), em * (1 - w) + e2 * w
K._skin = skin
_h0 = K._hard
def hard(k, P, sv, N, ed):
    if k == 2: e = smooth(.055, .0, P[:, 1]); c = mix(np.tile(hexc('#141232'), (len(P), 1)), hexc('#a8e0ff'), e * .85); return c, 0 * e, np.full(len(P), .55), hexc('#58b8ff')[None] * (e * .9)[:, None]
    return _h0(k, P, sv, N, ed)
K._hard = hard
blaze = lambda A, N, q, P: (smooth(.010, -.010, np.abs(q[:, 0]) - np.interp(q[:, 2], [.05, .22, .40, .52], [.020, .034, .050, .040])) * (q[:, 1] > -.05) * (q[:, 2] > .03), hexc('#c8784e'), 0.)
K.coat('#3a2f62', '#1c1a44', '#120f2c', 'fur', .036, 1.1, marks=[K.m_region('#7a4260', (0, 1.02, -.42), (.14, .10, .40), .6), K.m_region('#5a3a6a', (.16, .90, -.42), (.06, .16, .16), .6), blaze, K.m_head('#0c0a20', (.135, .030, .20), (.095, .070, .10), .5), K.m_head('#1c1636', (0, -.125, .46), (.12, .062, .12), .35), veinh, veins], legs='#0f0d28', nose='#1a1024', mouthc='#1a0a18', tone=.34, gap=.75, sizef=lambda p: np.where(np.linalg.norm(p - K.hc, axis=1) < .75 * H, .0092, .024))
# ------------------------------------------------------------ the pose: hooves together, chest high, the head goes down to strike
Y0 = .085; K.pose = {'hips': [-.13, 0, 0], 'spine': [-.03, .03, 0], 'chest': [.02, .06, 0], 'neck': [.16, .20, 0], 'head': [.30, .46, .06]}
R = Rig(K)
for sd, q in (('R', 1), ('L', -1)):
    fj, bj = K.fr[3], K.bk[3]; R.leg(['fa' + sd, 'fb' + sd, 'fc' + sd], V(q * fj[0], 0, fj[2] + .03), (q * .075, Y0, .40 + .05 * q), [0, 0, 0]); R.leg(['ba' + sd, 'bb' + sd, 'bc' + sd], V(q * bj[0], 0, bj[2] + .03), (q * .095, Y0, -.20 - .07 * q), [0, 0, 0], guess=(-.4, 0, 0, .3))
wonder(K, trace='sparks', power=tuple(heart * V(0, 1, 1) + V(0, .10, 0)), reach=.50)
from solid import solid; solid(K)      # small holes must not dissolve into the skin
F.save(tris=56000)
