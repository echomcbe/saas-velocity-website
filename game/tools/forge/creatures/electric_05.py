"""ELECTRIC 5. KLEPTOHM, the thief of small lights.
Power: the tail. Between its bands of fur there is no tail at all, only light in two colours, and every band is a light it stole. When it lets go, The Whole Of Tinker Street falls out of it.
One idea: a mask and a tail made of neon. The two lines round its eyes do not stop at the cheeks: they leave the head and stream behind it like the loose ends of a bandit's scarf.
Impossible body: seven bands of night fur float one behind the other, held together by burning gas and small lightning.
Outline: a low prowler with quick long fingers, over it the huge tail in one great hook, and in the hook its hoard.
Something that cannot be: the stolen lights hang in the curve of the tail without a string, and one more hovers over the paw that has just been caught.
Its story: it kept eleven children warm with stolen lamps. The hoard is held the way one holds something for somebody else.
Face: night mask, lilac brows, big eyes with a ring of rose and a ring of aqua, two small fangs.
60 dusk violet and night, 30 hot pink and aqua, 10 lamp yellow.
All three stages stand here; everything that differs hangs on A3(kit, youngster, grown)."""
import sys, os, math
YOUNG = globals().get('YOUNG', 0); ST = YOUNG or 3; os.environ['STAGE'] = str(ST)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from forge import _field, _prim, field; from numba import njit, prange
from fairykit import borrow
from eyes import alive
G_ = globals(); GP = 'electric_04'; GLOW = '#c77bff'
borrow(G_, GP, '_ray', 'owner'); _ray = njit(fastmath=True)(_ray); owner = njit(parallel=True, fastmath=True)(owner)
A3 = lambda a, b_, c_: (a, b_, c_)[ST - 1]
K = Beast('electric_05' + (f'_s{YOUNG}' if YOUNG else '')); b = K.b; B = b.bone; rnd = np.random.default_rng(5); UP = V(0, 1, 0); K.shade = (.74, .66, .92)
K.pal('neonP', ['#ffd6ec', '#ff8cc8', '#ff4fa3'], glow=A3(.55, .8, .92), rough=.5); K.pal('neonC', ['#e6fdff', '#8af2fa', '#3fd6f0'], glow=A3(.55, .8, .92), rough=.5); K.pal('fur5', ['#251c46', '#45346e', '#77589e'], rough=.8); K.pal('furP', ['#251c46', '#4a3474', '#b84f9c', '#ff8ac6'], glow=(.0, .55), rough=.8); K.pal('furC', ['#251c46', '#3a3f7c', '#4a9cc0', '#8af2fa'], glow=(.0, .55), rough=.8); K.pal('pale', ['#4a3a74', '#8f7cba', '#d9ccf2'], rough=.8)
K.pal('lamp', ['#ffffff']); K.pal('claw5', ['#1a1230', '#4a3a78', '#a896d8', '#efe6ff'], glow=(.0, .22), rough=.5); K.pal('fang5', ['#b9a6d8', '#fff8f0'], glow=.05, rough=.5); K.pal('whisk', ['#4a3a74', '#b86ad0', '#ffd6ec'], glow=(.0, .7), rough=.6)
for q_, a_, z_ in (('P', '#ff4fa3', '#ffd0ea'), ('C', '#3fd6f0', '#d6fbff')): K.pal('sash' + q_, [a_, a_, a_], glow=.9, rough=.5); K.pal('tip' + q_, [a_, a_, z_], glow=.9, rough=.5)
K.pal('furD', ['#1a1336', '#33265c', '#584284'], rough=.8); K.pal('core', ['#ffffff', '#ffffff', '#ffffff'], glow=1.); K.pal('halo', ['#ffe9f6', '#e68cff', '#7a5cff'], glow=.95)
# ------------------------------------------------------------ bones: long back, high hips, clever hands
K.S, K.L, K.H = A3(.24, .42, .50), A3(.2, .35, .45), A3(.47, .50, .60); H = K.H; K.hc = A3(V(0, .355, .190), V(0, .535, .345), V(0, .610, .470)); NK = A3(V(0, .270, .110), V(0, .440, .225), V(0, .515, .300)); K.nk = [NK, K.hc]; K.nb = NK; h = K.h
TPTS = A3([(0, .170, -.215), (0, .150, -.310), (0, .185, -.405), (0, .275, -.455), (0, .370, -.445)], [(0, .395, -.300), (0, .365, -.420), (0, .420, -.580), (0, .570, -.690), (0, .745, -.700), (0, .890, -.625), (0, .960, -.500)], [(0, .500, -.400), (0, .440, -.600), (0, .490, -.850), (0, .690, -1.060), (0, .960, -1.120), (0, 1.220, -1.010), (0, 1.370, -.790), (0, 1.370, -.550), (0, 1.250, -.380)])
NSEG = A3(3, 5, 7); TL = catmull([V(*p) for p in TPTS], 241); TS = np.r_[0, np.cumsum(np.linalg.norm(np.diff(TL, axis=0), axis=1))]; LT = TS[-1]; tp = lambda s: V(*[np.interp(s, TS, TL[:, i]) for i in range(3)]); tt = lambda s: unit(tp(min(LT, s + .01)) - tp(max(0, s - .01))); SEG = LT / NSEG; FURL = A3(.80, .74, .70)  # part of a segment that is fur
RT = lambda s: float(np.interp(s / LT, [0, .10, .30, .62, .88, 1.], A3([.040, .058, .070, .072, .058, .030], [.045, .070, .092, .100, .086, .040], [.070, .105, .146, .158, .128, .052])))
B('root', None, [0, 0, 0]); B('hips', 'root', A3([0, .175, -.110], [0, .390, -.190], [0, .470, -.270])); B('spine', 'hips', A3([0, .195, -.030], [0, .395, -.040], [0, .490, -.050])); B('chest', 'spine', A3([0, .215, .060], [0, .375, .120], [0, .445, .170])); B('neck', 'chest', NK); B('head', 'neck', K.hc + V(0, -.05, -.12) * H / .6); B('jaw', 'head', K.hc + V(0, -.12, .12) * H)
for i in range(NSEG): B(f'tail{i}', 'hips' if i == 0 else f'tail{i-1}', tp(i * SEG))
K.tail = [TL[0], TL[60]]
S_, E_, W_ = A3((V(.098, .205, .085), V(.145, .125, .085), V(.140, .048, .150)), (V(.078, .370, .150), V(.112, .215, .090), V(.102, .062, .160)), (V(.112, .425, .215), V(.172, .245, .135), V(.158, .070, .225)))
A_, N_, F_ = A3((V(.100, .165, -.110), V(.160, .100, -.050), V(.150, .045, -.110)), (V(.074, .370, -.190), V(.125, .225, -.095), V(.108, .062, -.215)), (V(.108, .430, -.270), V(.180, .255, -.135), V(.160, .070, -.305)))
K.pair('fa', 'chest', S_); K.pair('fb', 'fa', E_); K.pair('fc', 'fb', W_); K.pair('ba', 'hips', A_); K.pair('bb', 'ba', N_); K.pair('bc', 'bb', F_); GR = {}; mark = lambda n, i0: GR.setdefault(n, []).extend(range(i0, len(b.p))); i0 = len(b.p)
for bn, c0, r0, k in A3((('spine', (0, .185, -.030), (.148, .142, .160), .06), ('chest', (0, .200, .065), (.118, .122, .110), .07), ('hips', (0, .160, -.100), (.152, .140, .138), .07)), (('spine', (0, .385, -.040), (.090, .098, .190), .07), ('chest', (0, .365, .130), (.092, .112, .112), .07), ('hips', (0, .380, -.195), (.094, .108, .118), .07)), (('spine', (0, .478, -.045), (.146, .160, .255), .10), ('chest', (0, .430, .185), (.136, .166, .165), .10), ('hips', (0, .475, -.275), (.152, .168, .175), .10))): b.ell(bn, V(*c0), V(*r0), k)
b.cap('neck', A3(V(0, .225, .070), V(0, .400, .160), V(0, .470, .240)), K.hc + V(0, -.05, -.13) * H, A3(.100, .070, .122), A3(.105, .072, .112), A3(.05, .05, .08)); b.cap('tail0', A3(V(0, .165, -.18), V(0, .390, -.25), V(0, .490, -.34)), tp(SEG * .20), A3(.060, .050, .092), RT(SEG * .2) * .80, A3(.04, .04, .06)); mark('trunk', i0)
i0 = len(b.p); w_ = A3(.62, .60, .92)
b.ell('faR', S_ + V(.006, -.01, .0), V(.098, .130, .112) * w_, .07 * w_); b.cap('faR', S_, E_, .080 * w_, .058 * w_, .05 * w_); b.cap('fbR', E_, W_, .058 * w_, .040 * w_, .03 * w_); b.ell('fbR', lerp(E_, W_, .28) + V(.004, 0, .006), V(.056, .080, .060) * w_, .03 * w_, align(W_ - E_))
b.ell('baR', A_ + V(.012, -.02, .02), V(.110, .155, .150) * w_, .08 * w_); b.cap('baR', A_ + V(.01, -.02, .02), N_, .105 * w_, .066 * w_, .05 * w_); b.cap('bbR', N_, F_, .064 * w_, .040 * w_, .035 * w_); mark('limb', i0); i0 = len(b.p)
CL = []; fw = A3(.72, .92, 1.10)  # long fingers: they pat, turn, unscrew
b.ell('fcR', W_ + V(0, -.026, .030) * fw, V(.046, .026, .046) * fw, .020); b.ell('bcR', F_ + V(0, -.034, .030) * fw, V(.044, .026, .062) * fw, .022)
for i, (x, l) in enumerate(((-.034, .90), (-.012, 1.08), (.012, 1.10), (.034, .94))):
    q0 = W_ + V(x, -.034, .062) * fw; q1 = q0 + V(x * .55, .012, .050 * l) * fw; q2 = q1 + V(x * .25, -.022, .038 * l) * fw; b.cap('fcR', q0, q1, .0150 * fw, .0125 * fw, .010); b.cap('fcR', q1, q2, .0125 * fw, .0095 * fw, .004); CL.append(('fcR', q2, unit(V(x * 2, -.35, 1.)), .030 * fw, i % 2))
q0 = W_ + V(-.040, -.030, .030) * fw; q1 = q0 + V(-.030, -.004, .026) * fw; b.cap('fcR', q0, q1, .0140 * fw, .0100 * fw, .010); CL.append(('fcR', q1, unit(V(-.7, -.2, .7)), .024 * fw, 0))
for i, x in enumerate((-.032, -.011, .011, .032)): q0 = F_ + V(x, -.040, .080) * fw; q1 = q0 + V(x * .5, -.006, .036) * fw; b.cap('bcR', q0, q1, .0150 * fw, .0110 * fw, .010); CL.append(('bcR', q1, unit(V(x * 2, -.2, 1.)), .026 * fw, i % 2))
mark('hand', i0); i0 = len(b.p)
# ------------------------------------------------------------ the tail: bands of fur that do not touch each other
for i in range(NSEG):
    s0, s1 = i * SEG, i * SEG + SEG * (FURL if i < NSEG - 1 else 1.); m_ = (s0 + s1) / 2; l = (s1 - s0) / 2
    for a, rr in ((-.30, .90), (.28, 1.0)): s = m_ + a * l; b.ell(f'tail{i}', tp(s), V(RT(s) * rr, l * .78, RT(s) * rr), .012, align(tt(s)))
mark('tail', i0)
# ------------------------------------------------------------ head: broad cheeks, a short pointed snout
c, e = K._c, K._e; K.nz = .44; K.nos = []; i0 = len(b.p); mz_ = A3(.80, 1.02, 1.)  # the snout grows last
e('head', (0, .045, -.030), A3((.265, .245, .255), (.225, .205, .235), (.235, .208, .240)), .06); e('head', (.135, -.050, .045), A3((.145, .125, .140), (.112, .105, .130), (.132, .112, .142)), .07); e('head', (0, .050, .120), (.150, .110, .130), .07)
c('head', (0, -.035, .150), (0, -.078, .150 + .235 * mz_), .108, .056, .060); e('head', (.032, -.098, .120 + .250 * mz_), (.044, .036, .056), .024); e('head', (0, -.052, .152 + .278 * mz_), (.034, .027, .027), .010); c('jaw', (0, -.130, .130), (0, -.138, .120 + .230 * mz_), .058, .030, .026); NZ = V(0, -.052, .152 + .278 * mz_)
EN = unit(V(.42, .16, .90)); EX = unit(np.cross(unit(V(.36, 1., -.06)), EN)); eb, et = A3((V(.170, .165, -.035), V(.235, .290, -.060)), (V(.140, .160, -.035), V(.225, .345, -.065)), (V(.148, .165, -.035), V(.232, .335, -.065))); b.slab('head', h(*eb), h(*et), .086 * H, A3(.050, .034, .040) * H, EN, .42, .022 * H); em_ = lerp(eb, et, .47) + EN * .036; b.cut('head', h(*em_), V(.044, .062, .022) * H, .014 * H, np.stack([np.cross(unit(et - eb), EN), unit(et - eb), EN], 1)); mark('face', i0)
EY, ER, D0 = A3((V(.128, .010, .150), .092, unit(V(.40, .02, .92))), (V(.112, .022, .160), .074, unit(V(.44, .03, .90))), (V(.118, .026, .162), .076, unit(V(.46, .03, .89)))); LK = ER / .0585; U0 = unit(np.cross(UP, D0)); V0 = np.cross(D0, U0); borrow(G_, 'electric_03_s1', 'shell')
i0 = len(b.p); shell(0., A3(-.02, -.06, -.14), .86, A3(.76, .70, .60), A3(1.20, 1.22, 1.26), A3(4., 10., 13.)); mark('face', i0)
K.my = lambda P: np.full(len(P), K.hc[1] - .115 * H); K.mz = (.16, .46); K.dec.append(dict(o=h(*(EY + D0 * ER)), d=D0, z=ER * .9 * H))
borrow(G_, GP, 'eyeballs', change={'eyeballs': [("g = unit(V(.50 * m + .10, .02, 1.))", "g = unit(V(.32 * m + A3(.04, .10, .14), A3(-.10, .06, .0), 1.))"), ("RI, PU = 77., 40.", "RI, PU = 77., A3(42., 34., 32.)"), ("['#f59a3a', '#cf6420', '#973a1a', '#5a1f1e', '#2c0f22']", "['#ffc4e4', '#ff6fb4', '#6fe8f2', '#2f8fc4', '#241a48']"), ("top=.22", "top=A3(.34, .30, .20)"), ("'#2a0f28'", "'#1a1230'")]})
K._eyes = eyeballs; NP0 = len(b.p); K.freeze(); K.hit = lambda o, d, far=.9: _ray(K.base, np.asarray(o, float), np.asarray(unit(d), float), float(far)); BASE = b.arrays()[:NP0]; LAB = np.zeros(NP0, int)
for i, n in enumerate(('trunk', 'limb', 'face', 'hand', 'tail')): LAB[GR[n]] = i
# ------------------------------------------------------------ light where there is no tail, and fur that leans over it
borrow(G_, GP, 'lock', 'strike', 'lightning', 'rm', 'eul', 'Rig'); LIT, LCOL = [], []; RINGS = []
def light(P_, k): LIT.append(np.atleast_2d(P_)); LCOL.append(np.full(len(np.atleast_2d(P_)), k))
for i in range(NSEG - 1):
    s0, s1 = i * SEG + SEG * FURL, (i + 1) * SEG; m_ = (s0 + s1) / 2; T = tt(m_); pal = 'neonP' if i % 2 == 0 else 'neonC'; r = RT(m_); g_ = s1 - s0; bn = f'tail{i}'
    if ST == 2 and i == 2: continue  # this one has gone out again
    K.hard2([tp(s) for s in np.linspace(s0 - g_ * .55, s1 + g_ * .55, 6)], np.array([.30, .58, .68, .68, .58, .30]) * r, pal, bn, False, n=14, seg=18)
    e1 = unit(np.cross(T, V(1, 0, 0) if abs(T[0]) < .9 else UP)); e2 = np.cross(T, e1); C_ = [tp(m_) + (e1 * np.cos(a) + e2 * np.sin(a)) * r * .96 for a in np.linspace(0, 2 * np.pi, 21)]
    if ST > 1: K.hard2(C_, np.full(21, A3(.006, .0070, .0105)), pal, bn, False, n=44, seg=8, up=tuple(T))
    light(np.array(C_), i % 2); RINGS.append((tp(m_), T, r, bn, i % 2))
nr_ = A3(5, 6, 8)
for i in range(NSEG):
    fl = SEG * (FURL if i < NSEG - 1 else 1.); last = i == NSEG - 1
    for row, (u, L_) in enumerate(((.34, .60), (.70, .58)) if not last else ((.20, .52), (.46, .56), (.70, .62), (.86, .60))):
        s = i * SEG + fl * u; T = tt(s); e1 = unit(np.cross(T, V(1, 0, 0))); 
        for j in range(nr_):
            a = np.pi * (j + .5 * (row % 2) + .25) / nr_; u_ = V(1, 0, 0) * np.sin(a) + e1 * np.cos(a); p, n = K.hit(tp(s), u_, RT(s) * 1.6); pal = ('furP' if i % 2 == 0 else 'furC') if row and not (ST == 2 and i == 2) else 'fur5'
            lock(p, n, T, SEG * L_ * rnd.uniform(.85, 1.15), RT(s) * A3(.26, .24, .22), pal, f'tail{i}', True, .16)
# ------------------------------------------------------------ ruff, bib, elbows; along the spine the hair stands on end
from fairykit import pelt, follow
def zone(P): O = owner(BASE, P)[:, 0].astype(int); q = K.hp(P); return LAB[O], q, np.abs(q[:, 0])
def keep(P, N):
    lb, q, X = zone(P); ear = (q[:, 1] > .135) & (X > .075); return np.where(lb == 2, (q[:, 2] < .010 - .5 * np.clip(q[:, 1], 0, 1)) & ~ear, np.where(lb == 0, True, (lb == 1) & (P[:, 1] > K.S * .32)))
def flow(P, N):
    lb, q, X = zone(P); return np.where((lb == 2)[:, None], np.c_[.45 * N[:, 0], .30 * N[:, 1] - .18, -np.ones(len(P))], np.where((lb == 0)[:, None], np.c_[.10 * N[:, 0], -.22 - .30 * np.abs(N[:, 0]), -np.ones(len(P))], np.c_[0 * X, -np.ones(len(P)), -.55 * np.ones(len(P))]))
def ruffy(P): return smooth(K.L * .45, K.L * .72, P[:, 2])  # head, neck and breast
def flen(P, N): lb, q, X = zone(P); return A3(.70, .72, 1.) * np.where(lb == 2, lerp(.070, .125, smooth(.02, -.16, q[:, 2])), np.where(lb == 0, lerp(.066, .118, ruffy(P)) + .030 * smooth(.2, -.6, N[:, 1]), .052 + .050 * smooth(.2, -.7, N[:, 2])))
def fgap(P, N): lb, q, X = zone(P); return A3(.52, .56, .72) * np.where(lb == 2, .0215, np.where(lb == 0, lerp(.050, .030, ruffy(P)), .040))
def fpal(P, N): lb, q, X = zone(P); u = noise3(P, 9., 3); return np.where((lb == 2) & (q[:, 2] > -.075 + .06 * (u - .5)) & (q[:, 1] < .10), 'pale', np.where(u > .52, 'fur5', 'furD'))
pelt(K, (0, K.S * .30, -K.L - .10), (.34, K.hc[1] + .22 * H, K.hc[2] + .12 * H), keep, flow, flen, fgap, lambda P, N: np.where(P[:, 2] > K.hc[2] - .10 * H, 'head', np.where(P[:, 2] > .12, 'chest', np.where(P[:, 2] > -.18, 'spine', 'hips'))), fpal, lift=.12, width=.105, sag=.12, n0=110000, m=4, name='coat')
if ST > 1:
    for k in range(A3(0, 9, 15)):  # static
        s = k / A3(1, 8, 14); y0, z0 = A3(0, .385, .470), lerp(A3(0, .150, .230), A3(0, -.230, -.330), s); bn = 'chest' if s < .3 else 'spine' if s < .7 else 'hips'
        for x in (.12, .42): p, n = K.hit(V(0, y0, z0), V(x, 1., 0)); lock(p, n, V(.0, .30, -1.), A3(0, .072, .115) * rnd.uniform(.8, 1.25), A3(0, .0085, .0125), 'furP' if (k + (x > .2)) % 2 else 'furC', bn, True, .95)
for bn, q, d, l, k in CL: K.hard2([q - d * l * .35, q + d * l * .35 + UP * l * .10, q + d * l * .75, q + d * l - UP * l * .22], np.array([.30, .32, .20, .02]) * l, 'claw5', bn, True, n=9, seg=8)
# ------------------------------------------------------------ the mask: two lines of neon that leave the face
def onface(x, y, z, up=.0060): o = h(0, -.01, .02); p, n = K.hit(o, h(x, y, z) - o); return p + n * up * H
FA = [(.028, .068, .30), (.075, .122, .26), (.140, .140, .20), (.205, .112, .11), (.250, .062, .02)]; FB = [(.062, -.040, .30), (.112, -.066, .24), (.172, -.068, .17), (.226, -.046, .08), (.255, -.012, .00)]
SA = A3([], [(.285, .030, -.10), (.325, .045, -.20), (.360, .100, -.28)], [(.290, .020, -.10), (.335, .030, -.24), (.350, .110, -.40), (.350, .225, -.56), (.410, .285, -.75), (.520, .265, -.92), (.585, .330, -1.08)]); SB = A3([], [(.290, .010, -.09), (.335, .075, -.18), (.345, .140, -.27)], [(.295, .015, -.09), (.345, .070, -.22), (.340, .055, -.40), (.365, .155, -.57), (.395, .310, -.73), (.500, .345, -.88), (.600, .285, -1.02)])
if ST > 1:
    K.pair('veil0', 'head', h(.262, .02, -.05)); K.pair('veil1', 'veil0', h(*SA[len(SA) // 2]))
    for Fc, St, pal, k in ((FA, SA, 'neonP', 0), (FB, SB, 'neonC', 1)):
        Q = [onface(*q) for q in Fc]; tr = catmull(Q, 24); K.hard2(Q, np.interp(np.linspace(0, 1, len(Q)), [0, .2, 1], [.0020, .0066, .0082]) * H, pal, 'head', True, n=34, seg=8); light(np.r_[tr, tr * V(-1, 1, 1)], k); m = len(St) // 2 + 1; Z = [Q[-1]] + [h(*q) for q in St]; ZC = catmull(Z, 41); r_ = np.interp(np.linspace(0, 1, 41), [0, .25, .7, 1], [.0082, .0125, .0095, .0008]) * H; j = int(40 * (m - 1) / (len(Z) - 1)) + 1
        K.hard2(list(ZC[:j + 1]), r_[:j + 1], pal.replace('neon', 'sash'), 'veil0R', True, n=34, seg=8); K.hard2(list(ZC[j - 1:]), r_[j - 1:], pal.replace('neon', 'tip'), 'veil1R', True, n=34, seg=8)
for i, (y, l) in enumerate(((-.082, .20), (-.098, .24), (-.114, .19))): p, n = K.hit(h(0, y, .10 + .250 * mz_), V(1, 0, .15)); K.hard2([p - n * .004, p + V(.45, .04 - .05 * i, .06) * l * H, p + V(1., .10 - .12 * i, -.12) * l * H], np.array([.0042, .0030, .0004]) * H, 'whisk', 'head', True, n=9, seg=5)
fz = float(K.hit(h(.028, -.118, .10), V(0, 0, 1.))[0][2]); K.hard2([V(.030 * H, K.hc[1] - .106 * H, fz - .028 * H), V(.031 * H, K.hc[1] - .124 * H, fz - .014 * H), V(.030 * H, K.hc[1] - .146 * H, fz - .012 * H)], np.array([.0100, .0082, .0008]) * H, 'fang5', 'head', True, n=9, seg=8)
# ------------------------------------------------------------ pose
G = Rig(); POSE = A3(dict(hips=[-.62, .06, .02], spine=[-.06, .02, 0], chest=[-.02, .02, 0], neck=[.30, .04, 0], head=[.34, .14, .13], jaw=[0, 0, 0], tail0=[.30, .55, 0], tail1=[-.10, .35, 0], tail2=[-.10, .25, 0]),
    dict(hips=[-1.08, .02, .04], spine=[-.12, .03, .03], chest=[-.04, .05, .03], neck=[.46, .05, 0], head=[.62, .16, .10], jaw=[.10, 0, 0], tail0=[1.00, .16, 0], tail1=[.10, .12, 0], tail2=[0, .10, .04], tail3=[0, .08, .04], tail4=[0, .08, 0]),
    dict(hips=[.03, .04, 0], spine=[.03, .07, .02], chest=[.05, .09, -.03], neck=[-.04, .15, 0], head=[-.02, .26, -.08], jaw=[0, 0, 0], tail0=[0, -.10, 0], tail1=[0, -.10, .02], tail2=[0, -.06, .03], tail3=[0, .06, .04], tail4=[0, .12, .04], tail5=[0, .14, 0], tail6=[0, .12, 0]))
for n, v in POSE.items(): G.set(n, v)
borrow(G_, 'electric_04_s1', 'foot'); FR, BR = (S_, E_, W_), (A_, N_, F_)
def back(n): R, t = G.g(n); return lambda v: (np.asarray(v) - t) @ R
sh = {c_: G.at_('chest', S_ * V(m, 1, 1)) for c_, m in (('R', 1), ('L', -1))}; hp_ = {c_: G.at_('hips', A_ * V(m, 1, 1)) for c_, m in (('R', 1), ('L', -1))}
if ST == 3:  # low, one paw in the air, caught
    foot('f', 'L', FR, 'chest', W_ + V(.01, 0, .06), (1, .1, -.7), (1, .1, -.6), (0, .1, 1), 6); foot('b', 'R', BR, 'hips', F_ + V(.01, 0, .10), (1, .1, .9), (1, .1, .8), (0, .1, 1), 6); foot('b', 'L', BR, 'hips', F_ + V(0, 0, -.06), (1, .1, .9), (1, .1, .8), (0, .1, 1), 4)
    foot('f', 'R', FR, 'chest', (.255, .285, .500), (1, -.6, -.5), (1, .1, -.6), (0, .6, 1), 0); G.turn('fcR', rot(-58, 14, -8)); HOLD = [(V(.285, .408, .635), .046, 0)]
elif ST == 2:  # up on its toes: look what I have
    for c_, dz in (('R', .10), ('L', .03)): foot('b', c_, BR, 'hips', (abs(hp_[c_][0]) + .035, .062, hp_[c_][2] + dz), (.5, 0, 1), (.6, 0, 1), (0, .1, 1), 14)
    foot('f', 'R', FR, 'chest', sh['R'] + V(.105, .235, .070), (1, .0, -.2), (1, .1, -.6), (0, .3, 1), 0); G.turn('fcR', rot(-78, 10, -10)); foot('f', 'L', FR, 'chest', (sh['L'] + V(-.075, -.165, .085)) * V(-1, 1, 1), (1, -.1, -.4), (1, .1, -.6), (0, .3, 1), 0); G.turn('fcL', rot(20, -20, 10)); HOLD = [(G.end * 0 + sh['R'] + V(.115, .370, .115), .044, 0)]
else:  # it sits, and holds its one light in both hands
    for c_ in 'RL': foot('b', c_, BR, 'hips', (.120, .045, hp_[c_][2] + .135), (1, .3, .5), (.8, .1, .6), (0, .1, 1), 24)
    LG = V(0, sh['R'][1] - .060, sh['R'][2] + .150)
    for c_, m in (('R', 1), ('L', -1)): foot('f', c_, FR, 'chest', LG + V(.052, -.012, -.062) if m > 0 else LG * V(-1, 1, 1) + V(.052, -.012, -.062), (1, -.6, .0), (1, .1, -.4), (0, .3, 1), 0); G.turn('fc' + c_, rot(-30, -34 * m, -30 * m))
    HOLD = [(LG, .040, 0)]
K.pose = {n: list(map(float, v)) for n, v in G.p.items()}
# ------------------------------------------------------------ the hoard
def lamp(p, r, k, bn):
    """One stolen light: a round drop that still knows it was a bulb. k: 0 yellow, 1 rose, 2 mint."""
    PR = np.array([(-1., .02), (-.95, .31), (-.80, .60), (-.55, .84), (-.25, .97), (.05, 1.), (.34, .92), (.60, .75), (.80, .57), (.86, .55), (.87, .66), (1.02, .64), (1.16, .52), (1.27, .32), (1.33, .13), (1.50, .10), (1.52, .02)]); nu, nv = 18, len(PR)
    v = np.array([V(w_ * np.cos(q), y_, w_ * np.sin(q)) for y_, w_ in PR for q in np.arange(nu) / nu * 6.2832]); f = np.array([t for i in range(nv - 1) for j in range(nu) for t in ([i * nu + j, (i + 1) * nu + j, i * nu + (j + 1) % nu], [i * nu + (j + 1) % nu, (i + 1) * nu + j, (i + 1) * nu + (j + 1) % nu])]); q = v[f[len(f) // 2 - 60]]; f = f if np.cross(q[1] - q[0], q[2] - q[0]) @ (q.mean(0) * V(1, 0, 1)) > 0 else f[:, ::-1]; tt_ = np.repeat((PR[:, 0] + 1.) / 2.52, nu) * .28 + .02 + k / 3.
    K.parts.append(((np.asarray(p) + v * r, f, np.c_[2 * K.T('lamp') + np.clip(tt_, .01, .98), np.zeros(len(v))]), 8, bn, False)); light(np.asarray(p) + v[::5] * r, 2)
def arc(a, c_, amp, r_, seed, br, bn, tip=(1., .10), bk=None): lightning(strike(a, c_, (0, 0, 0), amp, r_, seed, br, 0, tip), bn, bk, hw=4.5)
for i, (p, r, k) in enumerate(HOLD): bn = 'veil2'; q = back('chest')(p); B(bn, 'chest', q); lamp(q, r, k, bn); [arc(q + unit(V(*d)) * r * .9, q + unit(V(*d)) * r * 2.3, .13, .0022, 90 + j, 0, bn) for j, d in enumerate(A3(((-.8, -.3, .5), (.8, -.3, .5), (.1, -1., .4)), ((-.6, .8, .3), (.7, .6, .3), (.1, 1., -.3)), ((1., .35, .1), (.8, -.6, .4), (.5, .9, -.3))))]
HO = []
if ST == 3:
    CT = V(0, .915, -.700); HO = [(CT + V(.005, -.015, .0), .064, 0), (CT + V(.075, .115, .070), .043, 0), (CT + V(-.070, -.120, .095), .039, 1), (CT + V(.060, -.110, -.105), .048, 0), (CT + V(-.075, .105, -.075), .036, 2), (CT + V(-.010, .030, .175), .031, 0)]
elif ST == 2: HO = [(tp(LT) + V(.02, .070, .050), .030, 1)]
for i, (p, r, k) in enumerate(HO):
    bn = f'veil{i + 3}'; B(bn, f'tail{min(NSEG - 1, 3)}', p); lamp(p, r, k, bn); d = np.array([np.linalg.norm(p - q[0]) for q in RINGS]); j = int(np.argmin(d)); q, T, rr, _, _ = RINGS[j]; u = unit((p - q) - T * ((p - q) @ T)); arc(q + u * rr * .98, p - unit(p - q) * r * .9, .10, .0030, 30 + i, 2, bn, (.8, .6))
g_ = np.random.default_rng(3)
for i, (q, T, r, bn, k) in enumerate(RINGS):  # it jumps over every gap on the outside
    if ST == 1 and i: continue
    e1 = unit(np.cross(T, V(1, 0, 0))); 
    for j in range(A3(1, 2, 3)): a = g_.uniform(0, 6.28); u = e1 * np.cos(a) + V(1, 0, 0) * np.sin(a); a2 = a + g_.uniform(-.7, .7); u2 = e1 * np.cos(a2) + V(1, 0, 0) * np.sin(a2); l = SEG * .30; arc(q - T * l + u * r * 1.02, q + T * l + u2 * r * 1.02, .16, .0030 * A3(.6, .8, 1.), 100 + i * 7 + j, 1, bn, (.5, .5))
# ------------------------------------------------------------ paint
LP, LC_ = np.vstack(LIT), np.concatenate(LCOL); LTR = [cKDTree(LP[LC_ == k]) if (LC_ == k).any() else None for k in range(3)]; PK, CY, YE = hexc('#ff4fa3'), hexc('#3fe0f0'), hexc('#ffc95a')
K.coat('#2f2356', '#4a3878', '#6a5a98', 'fur', A3(.014, .015, .020), nose=None, mouthc='#1a1030', rough=.84); skin0 = K._skin
YC = lambda X: np.interp(X, [0, .06, .15, .22, .27], [.020, .036, .038, .032, .015]); HH = lambda X: np.interp(X, [0, .05, .12, .20, .27], A3([.030, .080, .120, .095, .045], [.022, .060, .100, .085, .045], [.022, .060, .100, .085, .045]))
def skin(P, N):
    c0, hm, ro, em = skin0(P, N); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; q = K.hp(P); X = np.abs(q[:, 0]); O = owner(BASE, P); lb = LAB[O[:, 0].astype(int)]; n1, n2 = noise3(P, 5., 4) - .5, noise3(P, 22., 3) - .5; up = N[:, 1]; Nm = np.c_[N[:, 0] * np.sign(P[:, 0] + 1e-9), N[:, 1:]]; ao = np.clip(field(BASE, A + Nm * .035) / .035, 0, 1); st_ = noise3(P * V(1.6, 1.6, .32), 34., 3) - .5
    # night fur: indigo below, dusk violet on the back, fine lighter hairs combed backwards
    k = np.clip(.10 + .40 * smooth(K.S * .35, K.S * 1.30, P[:, 1]) + .22 * up + .16 * ao + .45 * n1 + .30 * st_, 0, 1); c_ = ramp(['#130e2a', '#2a1f50', '#4d3a80', '#7a5ca8', '#a98acb'], k); l0 = c0.mean(1, keepdims=True); c_ = c_ * np.clip(.80 + .20 * l0 / (l0.mean() + 1e-6), .6, 1.4); em = np.zeros((len(P), 3)); ro = np.full(len(P), .84)
    bl = smooth(K.S * .74, K.S * .50, P[:, 1]) * smooth(A3(.10, .06, .10), .02, A[:, 0]) * (lb == 0); c_ = mix(c_, ramp(['#4a3a74', '#8f7cba'], np.clip(.5 + n1 + st_, 0, 1)), bl * .55)
    # gloves: from the elbow down it gets darker, until only the fingertips are light
    z = np.maximum((lb == 1) * smooth(K.S * .50, K.S * .20, P[:, 1]), lb == 3); c_ = mix(c_, ramp(['#0d0a20', '#1d1638', '#352a5a'], np.clip(.35 + .4 * up + n1, 0, 1)), z * .88)
    # tail: every band a touch darker at its root, lit from the gap behind it
    z = lb == 4
    if z.any(): _, j = cKDTree(TL).query(P[z]); s = TS[j]; i = np.minimum((s / SEG).astype(int), NSEG - 1); fr = s / SEG - i; g = np.zeros((len(P), 3)); lit = np.zeros(len(P)); lit[z] = np.clip(smooth(FURL * .52, FURL, fr) * (i < NSEG - 1) + smooth(FURL * .28, 0, fr) * .9 * (i > 0), 0, 1); w = np.where((smooth(FURL * .28, 0, fr) > .02) & (i > 0), (i - 1) % 2, i % 2); g[z] = np.where(w[:, None] == 0, PK, CY); c_ = mix(c_, g * .85 + .08, lit * .42); em = em + g * (lit * .16)[:, None]
    # face
    z = (lb == 2) * 1.; fc = ramp(['#2a1f50', '#4d3a80', '#8467b0', '#b79ad6'], np.clip(.34 + .30 * up + .55 * n1 + .35 * st_ + .10 * ao, 0, 1)); dy = q[:, 1] - YC(X); hh = HH(X); fr = smooth(-.14, -.02, q[:, 2])
    br = np.exp(-((dy - hh - .030) / .028) ** 2) * fr * smooth(.02, .07, X) * smooth(.29, .22, X); fc = mix(fc, hexc('#dccff4') * (1 + .5 * st_)[:, None], br * .85); mu = smooth(1.15, .70, np.hypot(X / .105, (q[:, 1] + .100) / .062)) * smooth(.12, .22, q[:, 2]); fc = mix(fc, hexc('#d2c2ee') * (1 + .5 * st_)[:, None], mu * .85)
    cn = smooth(.040, .016, X + .02 * n2) * smooth(.10, .20, q[:, 2]) * smooth(-.075, -.04, q[:, 1]); fc = mix(fc, hexc('#1c1438'), cn * .8); wob = A3(.35, .10, .05) * (n1 * 2 + n2); ms = smooth(1.10, .90, np.abs(dy) / hh + wob) * fr
    if ST == 1: fc = mix(fc, mix(hexc('#5a2a66'), hexc('#ff6fb4'), np.clip(.30 + .8 * n1 + .5 * st_, 0, 1)), ms * .72); em = em + PK * (ms * z * .05)[:, None]; ms = ms * 0
    fc = mix(fc, ramp(['#070512', '#150e2c', '#2a1f4a'], np.clip(.35 + .30 * up + .8 * n1 + .3 * st_, 0, 1)), ms * .96)
    sd = np.linalg.norm(np.c_[X, q[:, 1:]] - EY, axis=1) - ER; so = np.exp(-np.clip(sd, 0, None) / .010); fc = fc * (1 - .50 * so)[:, None]; rim = np.exp(-((sd - .012) / .007) ** 2) * smooth(-.2, .4, up) * (ST > 1); fc = mix(fc, hexc('#6a4aa0'), rim * .5)
    ei = np.exp(-(np.linalg.norm((np.c_[X, q[:, 1:]] - em_) / V(.050, .085, .045), axis=1)) ** 3); fc = mix(fc, hexc('#ff7ab8'), ei * .80); er = smooth(.70, 1.0, np.clip((q[:, 1] - .16) / (et[1] - .13), 0, 1.2)) * (X > .1) * (1 - ei); fc = mix(fc, hexc('#130e2a'), er * .7)
    no = smooth(1.25, .95, np.linalg.norm((np.c_[X, q[:, 1:]] - NZ) / V(.036, .029, .034), axis=1)); fc = mix(fc, hexc('#120a22') + .10 * smooth(.3, .9, up)[:, None], no); nh = smooth(.0105, .0065, np.linalg.norm((np.c_[X, q[:, 1:]] - (NZ + V(.017, -.006, .020))) / V(1, .8, 2.), axis=1)); fc = fc * (1 - .8 * nh)[:, None]
    ly = q[:, 1] - np.interp(q[:, 2], [.14, .22, .34, .50], [-.088, -.110, -.121, -.114]); li = np.exp(-(ly / .0052) ** 2) * smooth(.13, .19, q[:, 2]) * (N[:, 2] > -.5); ph = np.exp(-(X / .0045) ** 2) * (q[:, 1] < NZ[1]) * (ly > 0) * (q[:, 2] > NZ[2] - .06); fc = fc * (1 - .78 * np.maximum(li, ph))[:, None]
    c_ = mix(c_, fc, z); em = em * (1 - z)[:, None] + PK * (z * ei * .20)[:, None]; hm = hm * (1 - .75 * z * np.maximum(no, ms * .6)) - .0030 * li * z; ro = np.where((z > 0) & (no > .5), .42, ro); c_ = c_ * (.62 + .38 * ao)[:, None]
    # every light it carries falls on its fur
    for k, col, w, a in ((0, PK, .115, .34), (1, CY, .105, .30), (2, YE, .150, .46)):
        if LTR[k] is None: continue
        d = LTR[k].query(P, workers=-1)[0]; g = np.exp(-(d / (w * A3(.55, .75, 1.) * (1 - z * (.72 if k < 2 else .35)))) ** 1.3) * (.45 + .55 * ao) * (1 - z * (.35 if k < 2 else .78)); c_ = mix(c_, col * .9 + .06, g * a); em = em + col * (g * a * .26)[:, None]
    nz_ = no * z; c_ = mix(c_, mix(hexc('#150c28'), hexc('#5a4688'), .55 * smooth(.25, .95, up)), nz_ * .92); em = em * (1 - .9 * nz_)[:, None]; return c_, hm, np.clip(ro, .3, .98), em
K._skin = skin; _pal = K._pal
def palpaint(p, t, x, P, N, wob=0.):
    if p is K.pals['lamp']:
        k = np.clip(np.floor(t * 3 + 1e-4), 0, 2).astype(int); u = np.clip((t - k / 3. - .02) / .28, 0, 1); n1 = noise3(P, 26., 3) - .5; C = [ramp(q, np.clip(1 - u / .74 + .10 * n1, 0, 1)) for q in (['#e8641a', '#ff9a2e', '#ffc850', '#fff0b0', '#fffdf0'], ['#a82a8a', '#f050a4', '#ff9ccc', '#ffe0f0', '#fffafd'], ['#1f86b4', '#3fd0d8', '#96f4e8', '#e0fff6', '#fbfffe'])]; c_ = np.where(k[:, None] == 0, C[0], np.where(k[:, None] == 1, C[1], C[2])); cup = smooth(.725, .745, u)
        cc_ = ramp(['#1a1232', '#3a2a66', '#7a5fb0'], np.clip(.25 + .45 * N[:, 1] + 1.2 * n1, 0, 1)); return mix(c_, cc_, cup), .0008 * n1 * cup, .5 + .3 * cup, c_ * ((1 - cup) * (.96 - .30 * smooth(.35, .72, u)))[:, None]
    return _pal(p, t, x, P, N, wob)
K._pal = palpaint
from wonder import wonder
wonder(K, colors=['#1a1238', '#ff4fa3', '#3fe0f0'], ends=[('halo', .1, 2.6)], shed=[('halo', -.10, 1.)], into='sparks', trace='sparks', heart=tuple(map(float, G_['A3'](V(0, .2, 0), V(0, .39, 0), V(0, .48, 0)))), power=RINGS[-1][3], reach=A3(.10, .20, .36))
follow(K)
from zapkit import firm; firm(K)
K.save(res=A3(.0034, .0044, .0046), tris=A3(38000, 48000, 58000))
