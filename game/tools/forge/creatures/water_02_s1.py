"""WATER 2, STAGE 1. ORCALF, the calf that will be Orcasabre. Tools come from water_02.py and water_01.py, the body is its own.

Power: its back fin is a tongue of clear water, still too soft to stand, and one small calf of light sleeps in it.
ONE IDEA: it roars with its whole body and what comes out is one bubble; the fin has flopped over from the effort.
THE MARK that goes through all three stages: clear water with calves of light in it. Here one, at stage 2 seven, at stage 3 thirty in the great wave.
WHAT IS STILL A CHILD: a ball of a body, the head is half of it, big round eyes, two mitten paddles, apricot where the grown one is white (newborn orcas are).
RING: the pale girdle of foam behind the paddles, not closed yet. SHAPE MOTIF: the breaking edge, here only a soft curl. OUTLINE: a bean that shouts.
"""
import os
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = {n: open(os.path.join(HERE, n + '.py')).read().split('\n') for n in ('water_01', 'water_02')}
def take(n, a, b, *swap):
    """The lines of a grown creature's file from the one that starts with a up to the one that starts with b. swap: (old, new) in that text."""
    S = SRC[n]; i = next(k for k, q in enumerate(S) if q.startswith(a)); j = next(k for k, q in enumerate(S) if k > i and q.startswith(b)); t = '\n'.join(S[i:j])
    for o, w in swap: assert o in t, o; t = t.replace(o, w)
    return '\n' * i + t
def use(n, *a): return compile(take(n, *a), n + '.py', 'exec')
exec(use('water_02', 'import sys', 'YC = ')); import forge; exec(use('water_02', '@njit', 'LV = ')); exec(use('water_02', 'class Orca', "K = Orca('"))
exec(use('water_02', 'def iris', 'hero.eye_paint', ('ix, iy, ir = .02, .05, .74', 'ix, iy, ir = .05, .00, .84'), ('r / .385', 'r / .50'), ("X('#1d5fa4'), X('#08244a')", "X('#2a78bc'), X('#0c3464')"))); hero.eye_paint = iris
class Pup(Orca):
    def _eyes(s, *a, **k): e = Beast._eyes(s, *a, **k); e['rough'] = .8; return e
K = Pup('water_02_s1'); K.lift = .14; K.alive = .55; K.shade = (.52, .68, .80); b = K.b; B = b.bone
# ================= the body, a bean: z, y, half width, half height
ST = np.array([(.735, .735, .030, .028), (.700, .738, .120, .100), (.610, .752, .218, .190), (.470, .775, .300, .282), (.280, .795, .346, .346), (.060, .795, .346, .350), (-.180, .775, .300, .308), (-.420, .745, .218, .234), (-.640, .725, .136, .156), (-.830, .725, .078, .092), (-.980, .745, .042, .046)])
M_ = 900; q_ = np.linspace(0, len(ST) - 1, M_); PI = PchipInterpolator; CZ, CY, CW, CH = [PI(range(len(ST)), ST[:, i])(q_) for i in range(4)]; atz = lambda z, A_: np.interp(-np.asarray(z), -CZ, A_)
K.H = H = .80; K.hc = V(0, .800, .380); K.S, K.L = .5, .8; K.nk = [V(0, .80, .2)]; K.nb = V(0, .80, .15); K.tail = [V(0, .73, -.8), V(0, .745, -.98)]; h = K.h
CENT = dict(body0=.24, body1=-.02, body2=-.32, body3=-.58, body4=-.82); B('root', None, [0, 0, 0]); B('body1', 'root', V(0, .78, .02)); B('body0', 'body1', V(0, .79, .14)); B('body2', 'body1', V(0, .76, -.20)); B('body3', 'body2', V(0, .73, -.46)); B('body4', 'body3', V(0, .73, -.72))
B('head', 'body0', V(0, .79, .30)); B('jaw', 'head', V(0, .705, .40)); B('fin', 'body1', V(0, 1.12, -.02)); B('finb', 'fin', V(.03, 1.36, -.06)); B('orb0', 'finb', V(.09, 1.44, -.09)); B('perch', 'root', V(0, 0, 0))
bone_at = lambda z: 'head' if z > .36 else min(CENT, key=lambda n: abs(CENT[n] - z))
zz = np.linspace(.735, -.98, 38)
for z0, z1 in zip(zz[:-1], zz[1:]): b.slab(bone_at((z0 + z1) / 2), V(0, float(atz(z0, CY)), z0), V(0, float(atz(z1, CY)), z1), float(atz(z0, CW)), float(atz(z1, CW)), V(0, 1, 0), float((atz(z0, CH) + atz(z1, CH)) / (atz(z0, CW) + atz(z1, CW))), .05)
b.ell('head', V(0, .900, .400), (.235, .160, .230), .12); b.ell('head', V(.170, .700, .390), (.130, .110, .150), .10); b.ell('body1', V(0, .640, .02), (.250, .200, .320), .12)      # melon, cheeks, a full tummy
b.ell('body1', V(0, 1.105, -.03), (.055, .060, .150), .10)      # the seat of the fin
exec(use('water_02', 'def paddle', "K.pair('pfa'", ('k0 if i < 4 else .014', 'k0 if i < 4 else max(.014, .070 - .011 * (i - 4))'))); K.pair('pfa', 'body0', V(.270, .640, .200)); K.pair('pfb', 'pfa', V(.440, .545, .150)); K.pair('fla', 'body4', V(.020, .748, -.960))
paddle('pf', 'body0', [(.225, .665, .215), (.370, .585, .200), (.500, .520, .140), (.610, .470, .030)], [.085, .112, .100, .030], (.42, .80, .10), .34, ['pfa', 'pfb'])
K.nz = .4; K.nos = []; K.mouth(-.150, .100, .47, .0045, .42, 6.); b.p.pop(); b.cap('jaw', V(0, .610, .47), V(0, .600, .28), .150, .160, .10)
LK = unit(V(.74, .04, .67)); AT = K.drop(b.arrays(), V(.290, .800, .535)[None], LK)[0]; b.ell('head', AT - LK * .086, np.array([.118, .118, .118]), .020)
EYES['pup'] = [(-1.00, -.12), (-.74, .44), (-.22, .74), (.38, .76), (.86, .42), (1.02, -.08), (.66, -.60), (.04, -.80), (-.62, -.62)]
K.look('pup', at=tuple((AT - K.hc) / H), look=tuple(LK), size=.132, top='#1a78a8', low='#c8ffff', slit=.5, tall=.6, tilt=5, lid=0)
E_ = K.dec[-1]; tp = E_['shape'][:int(np.argmax(E_['shape'][:, 0])) + 1]; tc = catmull(np.c_[tp, tp[:, 0] * 0], 17)[:, :2] + V(0, .10); tq = K.drop(b.arrays(), E_['o'] + (E_['u'] * tc[:, :1] + E_['v'] * tc[:, 1:]) * E_['z'], E_['d']); tr = np.interp(np.linspace(0, 1, 17), [0, .25, .6, 1], [.006, .0120, .0140, .006])
for i in range(1, 16): b.cap('head', tq[i] - E_['d'] * tr[i] * .65, tq[i + 1] - E_['d'] * tr[i + 1] * .65, tr[i], tr[i + 1], .018)
K.freeze()
K.pal('tongue', ['#e98a86'])
# ================= clear water: the fin that flops, two little flukes
WAT = []; WS = (512, 1024); BAND = dict(fin=(4, 250), fluke=(262, 508)); exec(use('water_01', 'def grid_', "B('veil1'"))
def leaf(P, W, th, band, bones, n=30, m=25, mirror=False, side=V(0, 0, 1)):
    """A soft blade of water: path P, half widths W across it, half thickness th. t runs to the tip, q round it (0 the front edge, .5 the back edge)."""
    C_ = catmull([V(*q) for q in P], n); s_ = np.linspace(0, 1, n); w, k = PI(np.linspace(0, 1, len(W)), W)(s_), PI(np.linspace(0, 1, len(th)), th)(s_); T = unit3(np.gradient(C_, axis=0)); F_ = unit3(side - T * (T @ side)[:, None]); N_ = np.cross(T, F_); a = np.linspace(0, TAU, m); v = (C_[:, None] + F_[:, None] * (np.cos(a)[None] * w[:, None])[..., None] + N_[:, None] * (np.sin(a)[None] * k[:, None])[..., None]).reshape(-1, 3); f = turned(v, grid_(n, m), (v - np.repeat(C_, m, 0))[grid_(n, m)[:, 0]])
    up = np.repeat(smooth(.30, .60, s_), m); t, q = np.repeat(s_, m), np.tile(a / TAU, n)
    for g, sd in ((1, 'R'), (-1, 'L'))[:2 if mirror else 1]: u = v * V(g, 1, 1); addw(u, f if g > 0 else f[:, ::-1], t, q, band, (bones[0] + (sd if mirror else ''), bones[1] if len(bones) > 1 else None, up)); 
    return C_, T, F_, N_
FP = leaf([(0, 1.090, .000), (.004, 1.235, -.020), (.030, 1.365, -.055), (.100, 1.455, -.095), (.200, 1.480, -.130), (.285, 1.425, -.160), (.325, 1.330, -.180)], [.200, .172, .150, .128, .100, .062, .004], [.044, .046, .046, .042, .034, .020, .002], 'fin', ('fin', 'finb'))
leaf([(.004, .744, -.930), (.090, .756, -1.030), (.220, .795, -1.095), (.350, .870, -1.110), (.440, .965, -1.080)], [.050, .090, .098, .066, .003], [.026, .028, .024, .015, .002], 'fluke', ('fla',), mirror=True)
exec(use('water_02', 'def calfmesh', "K.pal('calf'")); exec(use('water_02', "K.pal('calf'", 'cv, cf')); cv, cf, ct, cu = calfmesh()
k = 14; c_, d = FP[0][k], unit(FP[1][k] * .55 + V(0, .15, .8)); u_ = FP[3][k] if FP[3][k][1] > 0 else -FP[3][k]; x_ = unit(np.cross(u_, d)); M3 = np.stack([x_, np.cross(d, x_), d], 1); K.parts.append(((cv @ M3.T * .190 + c_, cf, np.c_[ct * .998 + 2 * K.T('calf'), cu]), 8, 'orb0', False)); PW = c_
K.pal('drop', ['#d6d0ff']); K.pals['drop']['fn'] = lambda t, u, P, N: (mix(CYAN, WHITE, smooth(-.3, .5, N[:, 1])), 0 * t, 0 * t + .2, mix(CYAN, WHITE, smooth(-.4, .8, N[:, 1])) * .62)
for o, r in ((V(.352, 1.255, -.186), .017), (V(.362, 1.190, -.190), .010)): K.ball(o, r, 'drop', 'finb', False, (1, 1.3, 1))
for o, r in ((V(.004, .706, .796), .042), (V(.050, .772, .846), .019), (V(.012, .832, .872), .012)): K.ball(o, r, 'drop', 'jaw', False)      # the roar
def waterimage():
    H_, W_ = WS; C_, AL, EM = np.zeros((H_, W_, 3)), np.zeros((H_, W_)), np.zeros((H_, W_, 3)); im = lambda a: (a.clip(0, 1) * 255 + .5).astype(np.uint8)
    for b_ in BAND:
        r0, r1 = BAND[b_]; q, t = [e.ravel() for e in np.meshgrid(np.clip((np.arange(r1 - r0) - 2) / (r1 - r0 - 4), 0, 1), np.clip((np.arange(W_) / (W_ - 1) - .004) / .992, 0, 1), indexing='ij')]
        a = q * TAU; x, sd = np.cos(a), np.sin(a); fl = b_ == 'fluke'; n1 = noise3(np.c_[t * 3.2, x * 1.4, sd * .5], 1.2, 3) - .5; th = noise3(np.c_[t * 1.6 + n1, x * 7. + 1.5 * n1, sd * .8], 1.4, 2) - .5; lc = noise3(np.c_[t * 16, x * 9, sd * 2], 1., 3) - .5
        c = ramp([ULTRA * .7, ULTRA, mix(ULTRA, CYAN, .5), CYAN, AQUA], np.clip(.06 + .60 * t + .55 * n1 + .18 * np.abs(x), 0, 1)); tw = smooth(.17, .27, th) * .55 * smooth(.02, .15, t)
        brk = np.maximum(smooth(.62, 1.0, -x + .45 * lc + .30 * t), smooth(.80, .97, t + .16 * lc)); fo = np.maximum(brk * smooth(.10, .30, t), smooth(.090, .015, t + .07 * lc) * (.9 if not fl else 0.)); c = mix(c, WHITE, np.maximum(fo, tw)); al = np.clip(.42 + .30 * n1 + .16 * np.abs(x) ** 3 + .30 * tw, .24, .8); al = np.maximum(al, fo * .96)
        if fl: c = mix(NAVY, c, smooth(.0, .34, t + .2 * n1)); al = np.maximum(al, smooth(.42, .10, t))
        C_[r0:r1], AL[r0:r1], EM[r0:r1] = c.reshape(r1 - r0, W_, 3), al.reshape(r1 - r0, W_), (c * (.10 + .20 * fo + .14 * tw)[:, None]).reshape(r1 - r0, W_, 3)
    return Image.fromarray(np.dstack([im(srgb(C_)), im(AL)]), 'RGBA'), Image.fromarray(im(srgb(EM)))
exec(use('water_01', 'def withwater', 'WG0 = kit', ('(bn, up) in WAT', '(bn, b2, up) in WAT'), ('if up is not None', 'if b2 is not None'), ("names.index('wave0')", 'names.index(b2)'))); WG0 = kit.write_glb
def bend(path, bones, parts, **k):
    """The body bends on one soft line from the head to the tail."""
    bi = {q[0]: i for i, q in enumerate(bones)}; v, w = parts[0]['v'], parts[0]['w'].copy(); nm = ['head', 'body0', 'body1', 'body2', 'body3', 'body4']; ii = [bi[q] for q in nm]; z = v[:, 2]; g, left = [], np.ones(len(z))
    for q, r in ((.36, .16), (.12, .15), (-.18, .15), (-.46, .14), (-.72, .13)): t = smooth(q - r, q + r, z); g.append(left * t); left = left * (1 - t)
    g.append(left); t = w[:, ii].sum(1, keepdims=True); w[:, ii] = t * np.stack(g, 1); near = np.nonzero(np.linalg.norm(np.c_[np.abs(v[:, 0]), v[:, 1:]] - V(.290, .635, .200), axis=1) < .24)[0]; far = np.linalg.norm(np.c_[np.abs(v[near, 0]), v[near, 1:]] - V(.290, .635, .200), axis=1); T_ = KD(v[near]); dd, kk = T_.query(v[near], k=48); gk = np.exp(-(dd / .024) ** 2); gk /= gk.sum(1, keepdims=True); wu = w[near]; fall = smooth(.24, .14, far)[:, None]
    for _ in range(18): wu = lerp(wu, (wu[kk] * gk[..., None]).sum(1), fall)
    w[near] = wu; parts[0]['w'] = w; withwater(path, bones, parts, **k)
kit.write_glb = bend
# ================= paint
def coat(A, N, q, P):
    n = len(P); x, y, z = np.abs(A[:, 0]), A[:, 1], A[:, 2]; w, hh, yc = atz(z, CW), atz(z, CH), atz(z, CY); v = np.arctan2(x / w, (y - yc) / hh) / np.pi; r = np.hypot(x / w, (y - yc) / hh); limb = smooth(1.12, 1.30, r) * smooth(.40, .34, z) * smooth(-.10, -.02, z) * (y < .72); body = 1 - limb; s1 = noise3(P * V(3., 3., .9), 1.5, 3) - .5
    c = mix(NAVY, INK, smooth(.1, .9, N[:, 1] * .6 + .3 + s1 * .5)); c = mix(c, SEA, smooth(.35, -.35, N[:, 1] + s1 * .4) * .55); c = mix(c, ULTRA, smooth(-.45, -.95, z) * .55); rel = np.zeros(n); em = np.zeros((n, 3))
    fo = noise3(P, 9., 3) - .5; lip = (K.my(P) - yc); vm = np.arctan2(x / w, lip / hh) / np.pi; up = smooth(.44, .52, z); vb = np.interp(z, [-.80, -.55, -.30, -.05, .15, .30, .44, .52], [1.02, .900, .800, .745, .725, .660, .600, .575]); sd = np.where(up > .5, lip - (y - yc), (v - lerp(vb, vm, up)) * 3.14 * (w + hh) / 2)
    wm = lerp(smooth(-.005, .006, sd + .014 * fo), smooth(-.004, .004, sd), up) * body; ap = X('#f2a468'); cream = X('#fff1da'); wc = mix(ap, cream, smooth(.010, .125, sd + .06 * fo)); wc = mix(wc, AQUA, smooth(.62, .44, y) * .35); c = mix(c, wc, wm); em += wc * (.05 * wm)[:, None]
    # the patch behind the eye, a soft drop, and the pale saddle behind the fin
    pz, pv = z - .235, (v - .375) * 1.05; e1 = .112 - np.hypot(pz / 1.18 + .22 * pv, pv * 1.55 + .20 * pz); mk = smooth(-.004, .007, e1 * .9 + .010 * fo) * body; c = mix(c, mix(ap, cream, smooth(.0, .06, e1)), mk); em += ap * (.05 * mk)[:, None]; rel += .0012 * mk
    e2 = .070 - np.hypot((z + .30) / 1.6, (v - .150) * 1.05 + .28 * (z + .30)); sa = smooth(-.010, .020, e2 + .020 * fo) * body; c = mix(c, mix(ap, MIST, .72), sa * .8)
    # one tide line, the first of many: it runs along the white from the cheek to the tail and glows a little
    d = np.abs(-sd - .040 - .010 * np.sin(z * 15.)); ln = smooth(-.0015, .0020, .0070 * smooth(-.70, -.30, z) * smooth(.40, .20, z) - d) * body * smooth(-.68, -.5, z) * smooth(.40, .28, z); c = mix(c, CYAN, ln * .9); em += CYAN * (ln * .40)[:, None]
    hl = np.exp(-(np.linalg.norm((A * V(0, 1, 1) + V(1, 0, 0) * x[:, None] - V(.270, .725, .500)) / V(.07, .040, .060), axis=1)) ** 2); rel += 0 * hl
    tt = smooth(.34, .60, x); lc = mix(NAVY, ULTRA, smooth(.3, 1., tt)) * (1 + .3 * s1)[:, None]; lc = mix(lc, mix(ap, cream, .5), smooth(.05, -.45, (N[:, 0] * np.sign(P[:, 0]) * .42 + N[:, 1] * .80 + N[:, 2] * .10) / .91) * .8); c = mix(c, lc, limb); em *= (1 - limb)[:, None]; bh = np.exp(-(((z - .330 - 3. * x * x) / .008) ** 2)) * smooth(.040, .026, x) * (y > .95); rel -= .005 * bh; c = mix(c, INK * .6, bh * .8)
    lb = smooth(.0090, .0035, np.abs(y - K.my(A))) * smooth(.40, .48, z); c = mix(c, X('#2a0f22'), lb * .92); rel -= .0060 * smooth(.016, .002, np.abs(y - K.my(A))) * smooth(.40, .48, z); em *= (1 - lb)[:, None]; K.rel = rel; K.limb = limb; K.wetf = smooth(.3, .45, z) * smooth(.6, .3, v); K.cut = np.ones(n); K.em_ = em; return np.ones(n), c, 0.
K.coat('#040a16', '#081a33', '#fff1da', 'slick', .05, relief=.06, tone=.0, bellyw=.5, mouthc='#a34a4e', rough=.42, marks=[coat])
K.pose = dict(root=[-.20, 0, .05], body0=[-.06, .10, 0], head=[-.08, .12, .08], body2=[.14, -.12, 0], body3=[.26, -.20, 0], body4=[.30, -.22, .05], flaR=[0, 0, .10], flaL=[0, 0, -.06], pfaR=[-.02, -.05, .05], pfbR=[0, 0, .10], pfaL=[.0, .10, -.10], fin=[-.05, 0, -.04])
from wonder import wonder
wonder(K, trace='ripples', power=tuple(PW), reach=.24)
K.save(res=.0050, tris=26000)
