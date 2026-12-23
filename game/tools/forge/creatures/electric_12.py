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
K.long(ml=.66, mw=1.22, brow=1.0, nose=1.10, cheek=1.0)
b.ell('head', h(0, .12, .02), V(.180, .11, .16) * H, .05 * H); b.cap('head', h(0, .10, .18), h(0, .015, .46), .062 * H, .050 * H, .05 * H)      # skull cap, strong roman nose
b.cap('head', h(.050, .090, .245), h(.200, .125, .105), .032 * H, .034 * H, .025 * H); b.cap('head', h(.085, -.075, .27), h(.150, -.030, .06), .022 * H, .034 * H, .03 * H)   # brow, cheekbone
b.ell('jaw', h(0, -.185, .20), V(.050, .040, .11) * H, .04 * H)
K.ear((.150, .015, -.06), (.385, -.085, -.12), .062, face=(.3, .3, 1.))
# ------------------------------------------------------------ the storm he wears: round heads on round heads
MB = [((0, .84, .44), (.205, .235, .185)), ((0, 1.04, .40), (.215, .185, .20)), ((0, 1.16, .52), (.180, .150, .165)), ((.10, .98, .26), (.135, .200, .170)), ((0, 1.13, .20), (.120, .085, .20)), ((0, .66, .48), (.120, .120, .110))]
i0 = len(b.p)
for c, r in MB: b.ell('neck' if c[1] > 1.1 and c[2] > .4 else 'chest', V(*c), V(*r), .05)
K.freeze(); cl_ = lambda P: np.min([np.linalg.norm((np.c_[np.abs(P[:, 0]), P[:, 1:]] - V(*c)) / V(*r), axis=1) for c, r in MB], 0)
head_free = lambda P: np.linalg.norm((P - K.h(0, 0, .12)) / V(1, 1, 1.25), axis=1) > .30
bnm = lambda p: 'neck' if p[1] > 1.06 and p[2] > .40 else 'chest'
for gap, r0, k_, seed in ((.150, .110, .070, 2), (.090, .054, .036, 5), (.046, .024, .014, 8)):
    P, N = scatter_skin(K, 16000, (0, .45, -.10), (.45, 1.45, .80), gap, lambda P, N: (cl_(P) < 1.22) & head_free(P) & (N[:, 2] < .985), seed)
    for p, n in zip(P, N): r = r0 * g.uniform(.78, 1.22) * (1. + .25 * n[1]); p = p * V(p[0] > .035, 1, 1); b.ell(bnm(p), p + n * r * .12, V(1, .92, 1) * r, k_)
    K.freeze()
CLOUD = np.array([[*q[2:5], max(q[5:8])] for q in b.p[i0:]]); CT = cKDTree(CLOUD[:, :3])
K.look('noble', at=(.128, .022, .240), look=(.44, .04, .90), size=.112, top='#f08a10', low='#ffe38a', tilt=3, lid=.016, pupil='#1a0a06', lash='#0c0814', slit=.40, tall=.15, iris=(.04, .0, .92), glow=.8)
F.eyes(pupil=(.40, .15), glow=1.); K.freeze()
# ------------------------------------------------------------ the horns: thunder, stacked and rolled up
TURN, SH = 2.10, .50; n_ax = unit(V(.60, .06, .80)); Cc = K.hc + V(.565, .335, -.10); e1 = unit(V(1, 0, 0) - n_ax * n_ax[0]); e2 = np.cross(n_ax, e1); e2 = e2 if e2[1] > 0 else -e2; R0 = .535; A0 = np.radians(206)
def spiral(u): a = A0 - u * TURN * 2 * np.pi; r = R0 * SH ** (u * TURN); O = e1 * np.cos(a)[:, None] + e2 * np.sin(a)[:, None]; return Cc + O * r[:, None] + n_ax * ((1 - SH ** (u * TURN)) * .26)[:, None], r, O
NR = 23; q0 = np.linspace(0, TURN * NR, int(TURN * NR * 6) + 1); u = q0 / (TURN * NR); m = len(u); C, r, O = spiral(u); k = smooth(.085, 0, u)[:, None]; root = K.hc + V(.062, .075, -.02) * H / .6; C = C * (1 - k) + (root + (C - C[0]) * .50) * k; f_ = q0 % 1
prof = np.interp(f_, [0, .12, .30, .60, .84, .92, 1.], [.90, .84, .86, .95, 1.10, 1.09, .92]); TH = r * .27 * prof * (1 - .34 * smooth(.10, 0, u)) * smooth(1.0, .95, u) ** .5 + .003; T = unit3(np.gradient(C, axis=0)); A_ = unit3(O - T * (O * T).sum(1)[:, None]); W_ = np.cross(T, A_); SG = 26; an = np.linspace(0, 2 * np.pi, SG + 1); sec = 1 + .13 * np.cos(an) - .05 * np.cos(2 * an)
G = C[:, None] + (A_[:, None] * (np.cos(an) * .92 * sec)[None, :, None] + W_[:, None] * (np.sin(an) * sec)[None, :, None]) * TH[:, None, None]; v = G.reshape(-1, 3); fc = gridf(m, SG + 1); fc = fc if np.cross(v[fc[0, 1]] - v[fc[0, 0]], v[fc[0, 2]] - v[fc[0, 0]]) @ (v[fc[0]].mean(0) - C[0]) > 0 else fc[:, ::-1]
def p_horn(p, t, x, P, N):   # copper crest, storm blue slope, light in every gap: dim at the skull, white at the heart
    q = t * TURN * NR; f = q % 1; n1 = noise3(P, 6., 4) - .5; n2 = noise3(P, 38., 3) - .5; w_ = f + .10 * n1; crest = smooth(.50, .84, w_) * smooth(1., .95, f); c = ramp(['#0d1138', '#1b2160', '#2b3590', '#3a55c8'], np.clip(.25 + .55 * t + .5 * n1 + .25 * n2, 0, 1)); cop = mix(np.tile(hexc('#b4603a'), (len(t), 1)), hexc('#ffd68a'), smooth(.35, 1., t)); c = mix(c, cop, crest * .95); c = mix(c, hexc('#ffe9c0'), smooth(.80, .88, w_) * smooth(.97, .93, f) * (.35 + .5 * t))
    fine = .5 + .5 * np.cos(2 * np.pi * f * 4); e = np.minimum(f, 1 - f); lit = .06 + .94 * smooth(.12, .85, t) ** 1.2; e1_ = np.where(f < .5, f, (1 - f) * 2.5); core = smooth(.095, .02, e1_); wide = np.exp(-(e1_ / .22) ** 2) * lit; fork_ = np.abs(noise3(P, 11., 3) - .5) * 2; a = np.maximum(core, smooth(.040, .010, fork_) * smooth(.55, .10, f) * .8 * lit); bl = mix(np.tile(hexc('#2a6cf0'), (len(t), 1)), hexc('#eaf8ff'), lit); c = mix(c, hexc('#3f8cff'), wide * .55); c = mix(c, bl, a * (.35 + .65 * lit)); return c, .0016 * fine - .003 * a, np.full(len(t), .62), bl * (a * lit)[:, None] + hexc('#2f7cff') * (wide * .35)[:, None]
F.fn('horn', p_horn); F.mesh(v, fc, 'horn', np.repeat(u, SG + 1), np.tile(np.linspace(0, 1, SG + 1), m), 'head', True)
heart = C[-1]; HR = r[-1] * .55; F.fn('heart', lambda p, t, x, P, N: (np.tile(hexc('#f4fbff'), (len(t), 1)), 0 * t, 0 * t + .9, np.tile(hexc('#e8f7ff'), (len(t), 1)))); K.ball(heart, HR * .55, 'heart', 'head', True)
def glowball(u, v): r_ = np.hypot(u * 2 - 1, v * 2 - 1); a = np.exp(-(r_ / .42) ** 2) * smooth(1, .75, r_); c = mix(np.tile(hexc('#3f8cff'), (len(u), 1)), hexc('#e8f8ff'), np.exp(-(r_ / .25) ** 2)); return c, c, a * .9
F.glass('glow', glowball, 256); w3 = np.linspace(-1, 1, 3); F.pane('glow', heart + n_ax * .02 + (e1[None, None] * w3[None, :, None] + e2[None, None] * w3[:, None, None]) * .17, None, 'head', True)
F.bolt(heart + V(-.02, .0, .04), heart * V(-1, 1, 1) + V(.02, .0, .04), .0165, 'head', forks=3, amp=.085, seed=23, bow=(0, .02, .16), thin=.95, fork=.24, sag=(0, .05, .10), glow=4.5)
# ------------------------------------------------------------ light that climbs from the hooves
VN = []
for n_, J in (('f', K.fr), ('b', K.bk)):
    for s_ in range(3):
        gg = np.random.default_rng(40 + s_ + 7 * (n_ == 'b')); a = [.4, 2.3, 4.4][s_]; top = [2.35, 1.7, 1.25][s_]; ts = np.linspace(0, top, 26); Q = []
        for t in ts: i = min(2, int(t)); j = [3, 2, 1, 0]; p = lerp(J[j[i]], J[j[i + 1]], t - i); a += gg.uniform(-.55, .55); Q.append(p + V(np.cos(a), 0, np.sin(a)) * .10)
        Q = K.proj(np.array(Q)); VN.append(np.c_[even(Q, 220), np.linspace(.0052, .0010, 220)])
VN = np.vstack(VN); VT = cKDTree(VN[:, :3]); veins = lambda A, N, q, P: (lambda d, j: (smooth(1.15, .85, d / VN[j, 3]), hexc('#bfe8ff'), smooth(.0008, .0035, VN[j, 3])))(*VT.query(A, workers=2)); veinh = lambda A, N, q, P: (lambda d, j: (smooth(5.5, 1., d / VN[j, 3]) * .55, hexc('#2f7cff'), .6))(*VT.query(A, workers=2))
# lightning inside the cloud: threads that run a hand deep, seen as light through it
LN = []
for i, (a_, c_) in enumerate((((.12, 1.20, .16), (.17, .74, .50)), ((.05, .98, .62), (.20, .84, .22)))): z = F.zig(a_, c_, .20, 60 + i, 5); z = K.proj(even(z * V(1, 1, 1) + (z - V(0, .95, .30)) * 1.2, 160)); z = np.stack([gaussian_filter(z[:, i], 2.) for i in range(3)], 1); LN.append(np.c_[z, .3 + .7 * np.sin(np.pi * np.linspace(0, 1, 160))])
LN = np.vstack(LN); LT = cKDTree(LN[:, :3])
def cloudskin(P, N):
    A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; d, j = CT.query(A, k=6, workers=2); on = smooth(.022, .004, (d - CLOUD[j, 3]).min(1)) * (cl_(P) < 1.9); n1, n2 = noise3(P, 7., 4) - .5, noise3(P, 30., 3) - .5; li, re = boil(P, N, .115); up = np.clip(.36 + .16 * N[:, 1] + .95 * (P[:, 1] - .98) + .20 * n1 + .62 * li, 0, 1); c = ramp(['#0e0c2a', '#241c52', '#4c2f6c', '#a4566a', '#eea882', '#ffe2bc'], up * 1.02)
    s_ = np.sort(d - CLOUD[j, 3], 1); crease = smooth(.010, .0, s_[:, 1] - s_[:, 0]); c = c * (1 - .12 * crease)[:, None]; dl, jl = near(LN, A, N * np.where(P[:, :1] < 0, V(-1, 1, 1), 1.), .06); gl = LN[jl, 3]; core = smooth(1.2, .7, dl / (.0062 * gl)); wide = np.exp(-(dl / .050) ** 2) * gl; c = mix(c, hexc('#7f8cff'), wide * .55); c = mix(c, hexc('#eefaff'), core * .95); e = hexc('#5a8cff') * (wide * .30)[:, None] + hexc('#e6f6ff') * core[:, None]; return on, c, .016 * re, e
sk0 = K._skin
def skin(P, N): c, hm, ro, em = sk0(P, N); on, c2, h2, e2 = cloudskin(P, N); w = on[:, None]; return c * (1 - w) + c2 * w, hm * (1 - on) + h2 * on, np.maximum(ro, on * .95), em * (1 - w) + e2 * w
K._skin = skin
_h0 = K._hard
def hard(k, P, sv, N, ed):
    if k == 2: e = smooth(.055, .0, P[:, 1]); c = mix(np.tile(hexc('#141232'), (len(P), 1)), hexc('#a8e0ff'), e * .85); return c, 0 * e, np.full(len(P), .55), hexc('#58b8ff')[None] * (e * .9)[:, None]
    return _h0(k, P, sv, N, ed)
K._hard = hard
blaze = lambda A, N, q, P: (smooth(.010, -.010, np.abs(q[:, 0]) - np.interp(q[:, 2], [.05, .22, .40, .52], [.020, .034, .050, .040])) * (q[:, 1] > -.05) * (q[:, 2] > .03), hexc('#c8784e'), 0.)
K.coat('#3a2f62', '#1c1a44', '#120f2c', 'fur', .024, .55, marks=[K.m_region('#7a4260', (0, 1.02, -.42), (.14, .10, .40), .6), K.m_region('#5a3a6a', (.16, .90, -.42), (.06, .16, .16), .6), blaze, K.m_head('#8a4c58', (.125, -.045, .16), (.05, .040, .16), .5), K.m_head('#0c0a20', (.118, .030, .215), (.115, .085, .10), .45), K.m_head('#b8683a', (0, -.09, .50), (.085, .05, .06), .5), veinh, veins], legs='#0f0d28', nose='#1a1024', mouthc='#1a0a18', tone=.20, gap=.35)
# ------------------------------------------------------------ the pose: hooves together, chest high, the head goes down to strike
Y0 = .085; K.pose = {'hips': [-.13, 0, 0], 'spine': [-.03, .03, 0], 'chest': [.02, .06, 0], 'neck': [.16, .20, 0], 'head': [.30, .46, .06]}
R = Rig(K)
for sd, q in (('R', 1), ('L', -1)):
    fj, bj = K.fr[3], K.bk[3]; R.leg(['fa' + sd, 'fb' + sd, 'fc' + sd], V(q * fj[0], 0, fj[2] + .03), (q * .075, Y0, .40 + .05 * q), [0, 0, 0]); R.leg(['ba' + sd, 'bb' + sd, 'bc' + sd], V(q * bj[0], 0, bj[2] + .03), (q * .095, Y0, -.20 - .07 * q), [0, 0, 0], guess=(-.4, 0, 0, .3))
R.leg
wonder(K, trace='sparks', power=tuple(heart * V(0, 1, 1) + V(0, .10, 0)), reach=.50)
F.save()
