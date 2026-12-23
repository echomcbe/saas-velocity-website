"""FIRE 7. FRILLARE, the Standing Sun.
ONE IDEA: a lizard as small as a hare opens its collar, and the noon sun stands there. It is the most surprised of all.
Impossible body: the frill is no skin with a colour but the surface of a sun: boiling grains of light, dark spots, a white-hot rim, flares that rise from it and fall back. White gold behind the head, saffron, scarlet, dark red at the rim. Six great flares curl over the rim.
Animal family: frilled lizard: upright sprint on long hind legs, elbows out, whip tail as a counterweight.
FACE: the flat long wedge of a frilled lizard, spiny crest, level mouth with tiny teeth, slit golden eyes that check whether the bluff has worked.
HIS RING: the frill. MOTIF: the pleat. Big: sun. Medium: flares. Small: flame marks on the tail.
COLOUR: saffron and cream body, plum back and feet, scarlet to white-gold sun.
DIFFERS from the class: the only one that is almost all disc; two thin legs under a sun, running, tiny, open shy face.
Power: the open frill, it gathers daylight and lets it go in one burst, The Sun Stands Up / Pleated Mirror."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from firekit import *
PI = np.pi; GLOW = '#ffb03c'
K = Beast('fire_07'); b = K.b; B = b.bone; K.alive = .10; K.shade = (.56, .42, .60)
# ================= body: a small pear on runner's legs
H = K.H = .60; K.S, K.L = .62, .2; HC = K.hc = V(0, .960, .165); h = K.h; e, c = K._e, K._c
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .435, -.06]); B('spine', 'hips', [0, .52, -.03]); B('chest', 'spine', [0, .63, .015]); B('neck', 'chest', [0, .745, .06]); B('head', 'neck', HC + V(0, -.07, -.07)); B('jaw', 'head', HC + V(0, -.06, .02))
b.ell('hips', [0, .440, -.055], [.092, .098, .105], .05); b.ell('spine', [0, .525, -.010], [.098, .115, .090], .05, rot(-14)); b.ell('chest', [0, .640, .030], [.094, .090, .080], .05, rot(-10)); b.cap('neck', [0, .690, .040], [0, .880, .125], .066, .068, .05)
TP = [V(0, .43, -.13), V(0, .40, -.33), V(0, .42, -.56), V(0, .53, -.78), V(0, .72, -.94), V(0, .93, -.98), V(0, 1.08, -.90)]; K.tail = TP; TL = catmull(TP, 40); TR = np.interp(np.linspace(0, 1, 40), [0, .15, .4, .7, 1], [.074, .056, .036, .020, .004]); p_ = 'hips'
for i in range(6): p_ = B(f'tail{i}', p_, TP[i])
for i in range(39): b.cap(f'tail{min(5, int(i / 39 * 6))}', TL[i], TL[i + 1], TR[i], TR[i + 1], .05 if i < 4 else .01)
LEG = K.limb('b', 'hips', [(.066, .450, -.045), (.118, .300, .085), (.112, .150, -.075), (.115, .045, -.010)], [.072, .042, .023, .022], 'talon', .92, 3, (1.32, 1.10), k=.035)
ARM = K.limb('f', 'chest', [(.078, .672, .035), (.180, .590, .035), (.235, .655, .165)], [.030, .022, .0165], 'hand', .62, 4, (1.15, 1.15), k=.03)
# more flesh on shoulder and thigh
b.ell('chest', [.082, .668, .030], [.048, .052, .050], .03); b.ell('faR', [.118, .640, .035], [.046, .040, .040], .03, rot(0, 0, 38)); b.ell('baR', [.098, .385, .015], [.066, .100, .080], .04, rot(-38))
# ================= head: the flat, long wedge of a frilled lizard: broad at the hinge of the jaw, low over the eyes, a straight snout
K.nz = .55; b.slab('head', h(0, .035, -.170), h(0, .022, .280), .172 * H, .098 * H, V(0, 1, .05), .62, .06 * H); b.slab('head', h(0, .016, .200), h(0, -.004, .510), .114 * H, .066 * H, V(0, 1, .08), .56, .06 * H); e('head', (.034, .024, .515), (.022, .017, .026), .022); e('head', (.128, -.035, -.050), (.070, .078, .120), .06); e('head', (0, .040, -.150), (.140, .105, .110), .07)
b.slab('jaw', h(0, -.092, -.080), h(0, -.078, .515), .150 * H, .034 * H, V(0, 1, 0), .40, .05 * H)
for i in range(7): x = (i + .3) / 7 * .22; b.cut('jaw', h(x, -.058, .275), V(.22 / 7 * 1.25, .0036, .315) * H, .008 * H)
K.my = lambda P: HC[1] - .058 * H + 0 * P[:, 0]; K.mz = (-.04, .59); b.cut('head', h(.046, .028, .532), V(.013, .0085, .018) * H, .004 * H, rot(0, 35)); K.nos = []
e('head', (.105, .060, .150), (.062, .062, .095), .05); b.cut('head', h(.146, .066, .218), V(.046, .052, .064) * H, .022 * H); c('head', (.050, .070, .350), (.108, .140, .200), .010, .016, .04); c('head', (.108, .140, .200), (.152, .112, .040), .016, .013, .045)      # the ridge runs from the nose over the eye into the temple
EYES['wary'] = [(-1.0, -.12), (-.68, .30), (-.08, .48), (.52, .46), (1.0, .12), (.94, -.20), (.52, -.56), (-.10, -.70), (-.72, -.48)]
K.look('wary', at=(.128, .064, .190), look=(.66, .14, .74), size=.076, top='#d8400c', low='#ffc23a', pupil='#1c0614', lash='#1e0a18', slit=.17, tall=.74, iris=(.03, -.03, .80), tilt=2, lid=.008, glow=1.); K.dec[-1]['paint']['edge'] = .06
K.nline = catmull([V(0, .69, .04), V(0, .88, .125)], 40); K.bline = catmull([V(0, .74, .05), V(0, .52, -.03), V(0, .43, -.13)], 40); K.freeze(); F = Fire(K); F.eyes(glow=1.0, calm=0., fibre=1.5, shadow=.65, glint=.40, edge=.06)
# ================= the sun: a pleated bowl round the neck, open under the throat like a cloak
FC = V(0, .985, .070); TI = rot(-7); B('frill', 'neck', FC); NP = 34; R0 = .600; A1 = 146.
def rimr(a): d = np.abs(np.degrees(a)); return R0 * (1 - .42 * smooth(95, 146, d))
tri = lambda a: np.arcsin(np.sin(a * NP * 180 / A1 / 2 * PI / PI)) / (PI / 2)
rag = lambda a: .045 * np.sin(a * 5.3 + .6) + .085 * (.35 + .65 * np.sin(a * 1.9 + .8) ** 2) * (np.abs(np.sin(a * 6.3 + 1.1 * np.sin(a * 2.3 + .7))) ** .6 * -1 + .7) + .030 * np.sin(a * 3.7 + 2.) + .012 * np.sin(a * 23 + 2 * np.sin(a * 4))
def bowl(a, r):
    """r 0 at the neck, 1 at the rim; a from the top, both arrays"""
    R = .085 + (rimr(a) * (1 + rag(a) * r ** 3) - .085) * r; z = -.050 + .235 * r ** 1.6 - .13 * smooth(.72, 1.0, r) * (r - .72) / .28 + .016 * tri(a) * smooth(.15, .6, r) * smooth(1.05, .8, r); return FC + np.stack([np.sin(a) * R, np.cos(a) * R, z], -1) @ TI.T
def fan(fn, na, nr, pal, bone, a1=A1):
    a, r = np.meshgrid(np.radians(np.linspace(-a1, a1, na)), np.linspace(0, 1, nr), indexing='ij'); v = fn(a, r); gu, gv = np.gradient(v, axis=0), np.gradient(v, axis=1); n = unit3(np.cross(gu, gv)); n = n if n[na // 2, nr // 2, 2] > 0 else -n; q = lambda s_: (v + n * s_ * .0035).reshape(-1, 3); I = np.arange(na * nr).reshape(na, nr); o = I[:-1, :-1].ravel(); f = np.vstack([np.c_[o, o + nr, o + 1], np.c_[o + 1, o + nr, o + nr + 1]]); g = np.cross(q(1)[f[0, 1]] - q(1)[f[0, 0]], q(1)[f[0, 2]] - q(1)[f[0, 0]]); f = f if g @ n[0, 0] > 0 else f[:, ::-1]; m = na * nr; t = r.ravel() * .99; K.parts.append(((np.vstack([q(1), q(-1)]), np.vstack([f, f[:, ::-1] + m]), np.c_[np.r_[t, t] + 2 * K.T(pal), np.zeros(2 * m)]), 8, bone, False))
SUNR = ['#fff4cc', '#ffe28a', '#ffc040', '#ff9a1c', '#fb640e', '#dc2f12', '#a81420', '#5e0c26']
def p_sun(p, t, x, P, N):
    q = (P - FC) @ TI; a = np.arctan2(q[:, 0], q[:, 1]); pl = tri(a); Q = np.c_[q[:, 0], q[:, 1], 0 * a]; _, i, ed = cracks(Q, .025, 4, .30, .04); n = noise3(Q, 5., 3) - .5; n2 = noise3(np.c_[np.cos(a) * 9, np.sin(a) * 9, t * 1.6], 2.2, 3) - .5
    big = noise3(np.c_[Q[:, :2], 0 * a + 4], 11., 3) - .5; v = np.clip(t ** 1.15 * 1.02 + .16 * n + .20 * n2 * smooth(.1, .4, t) + .26 * big * smooth(.12, .4, t) + .12 * (i - .5) * smooth(.15, .4, t), 0, 1); c = ramp(SUNR, v); gr = smooth(.0, .24, ed); c = mix(c * .80, c, 1 - (1 - gr) * smooth(.15, .4, t)); c = c * (1 + .06 * pl)[:, None]
    ed_ = smooth(.965, .99, t); c = mix(c, X_('#ff7a1a'), ed_); g = lerp(.60, .30, smooth(.0, .9, t)) * (.62 + .42 * gr) + .15 * smooth(.35, 0, t) + .5 * ed_; bk = smooth(.1, -.3, N @ TI[:, 2]) * smooth(.06, .35, t); rb = smooth(.35, .0, np.abs(pl)) * bk; c = mix(c, c * V(.42, .22, .34) + X_('#3a0f2c') * .5, bk * .85); c = mix(c, X_('#3a0f2c'), rb * .6); g = g * (1 - .8 * bk); return c, .0016 * gr, np.full(len(t), .7), c * g[:, None]
F.fn('sun', p_sun); fan(bowl, NP * 6 + 1, 16, 'sun', 'frill')
# six great flares: they leave the rim, rise and curl over it, left and right as in a mirror, the tallest above the head
BACKIN = .10; BACK = FC + V(0, 0, -6.)
for d, L_, w, cu in ((9, .42, .085, -1), (48, .33, .074, -1), (94, .25, .062, -1), (-31, .37, .078, 1), (-70, .30, .068, 1), (-112, .21, .054, 1)):
    for m_, (dd, kl, kw, kc, dz) in enumerate(((0, 1., 1., 1., 0.), (9 * cu, .62, .62, .8, .02), (-8 * cu, .46, .55, .5, -.01))):
        a = np.radians(d + dd); p = bowl(np.array([a]), np.array([.80]))[0] - TI @ V(0, 0, .040); L = L_ * kl; dn = float(rimr(np.array([a]))[0]); o = unit(TI @ V(np.sin(a), np.cos(a), 0)); s_ = TI @ V(np.cos(a), -np.sin(a), 0) * cu * kc; f_ = TI @ V(0, 0, 1.)
        Q9 = catmull([p - o * .02, p + o * (.05 + BACKIN * dn + L * .16) - s_ * L * .08 - f_ * .01, p + o * (.05 + BACKIN * dn + L * .48) - s_ * L * .13 + f_ * (.03 + dz), p + o * (.05 + BACKIN * dn + L * .80) + s_ * L * .02 + f_ * (.08 + dz), p + o * (.05 + BACKIN * dn + L * .97) + s_ * L * .26 + f_ * (.13 + dz), p + o * (.05 + BACKIN * dn + L * .92) + s_ * L * .50 + f_ * (.17 + dz)], 14); F.tongue(Q9[[0, 3, 6, 9, 11, 13]], w * kw, 'frill', face=BACK, more=1 if m_ == 0 else 0, core=False)
        if m_ < 2: K.hard2(Q9[[0, 2, 4, 6, 8, 10, 11, 12]], np.array([.06, .55, .92, .80, .56, .36, .24, .02]) * w * kw * .70, 'fire', 'frill', False, flat=.62, n=14, seg=9)
K.pal('tooth', ['#e8c890', '#ffeccc'], rough=.6)
for i, z in enumerate(np.linspace(.06, .45, 18)): p, n = K.hit(h(0, -.040, z), V(1, 0, .12), .5); q = V(p[0], h(0, -.046, 0)[1], p[2]) - unit(n * V(1, 0, 1)) * .0052 * H; K.hard2([q, q - V(0, .006 * H, 0), q - V(0, .0125 * H, 0)], np.array([.0050, .0042, .0006]) * H, 'tooth', 'head', True, n=6, seg=7)
K.pal('spine', ['#4c1638', '#a8301c', '#ffb04a'], rough=.7)      # low crest of spiny scales from the nose to the neck
for i, z in enumerate(np.linspace(.40, -.24, 13)): p, n = K.hit(h(0, .0, z), V(0, 1, 0), .5); L9 = np.interp(z, [-.24, -.10, .15, .40], [.075, .070, .045, .022]) * H; K.blade([p - n * .010, p + n * L9 * .5 - V(0, 0, L9 * .25), p + n * L9 * .95 - V(0, 0, L9 * .75)], np.array([.024, .017, .002]) * H * np.interp(z, [-.1, .4], [1., .6]), (1, 0, 0), .5, 'head', 'spine', n_=6, k0=.008, grow=False)
K.pal('claw', ['#2a0a20', '#5a1a34', '#ffb04a'], rough=.5); K.claw(1.0)
F.lick(TP[-1] - V(0, .02, 0), V(0, .8, .6), .20, .030, 'tail5', .08)
# ================= colours of the body
def body_under(A, N): return smooth(.10, .55, N[:, 2] * .9 - N[:, 1] * .35) * smooth(.13, .06, A[:, 0]) * (A[:, 1] > .36) * (A[:, 2] > -.12) * smooth(.88, .82, A[:, 1])
sd = lambda P: cKDTree(TL).query(P)[1] / 39.
def lit(A, N, q, P): f = smooth(.40, .72, P[:, 1]) * smooth(-.35, .45, N[:, 2]) * smooth(.15, .08, A[:, 0]) * (np.linalg.norm(q, axis=1) > .25); return f, ramp(['#ff6a14', '#ff9a24', '#ffc850'], smooth(.45, .84, P[:, 1]) - .30 * smooth(.25, .5, np.abs(((P[:, 1] * 30 + .8 * A[:, 0] / .1) % 1) - .5) * 1.)), .24
def taper(A, N, q, P):
    d, j = cKDTree(TL).query(P); s_ = j / 39.; on = (d < .10) * (P[:, 2] < -.12); sd_ = np.abs(P[:, 0]) / np.maximum(TR[j], 1e-3); k = np.clip(s_ / .72, 0, 1); w = 1.15 * (1 - k) ** .8; return on * smooth(1.05, .85, np.abs(sd_ - .05) / np.maximum(w, .02)) * smooth(-.55, -.25, N[:, 1] - .3 * N[:, 2]) * smooth(1., .90, k), '#4c1638', 0.
def plumback(A, N, q, P): return smooth(.10, -.45, N[:, 2] - .25 * N[:, 1] + .35 * (noise3(P, 7., 2) - .5)) * (P[:, 2] > -.32) * smooth(.12, .22, P[:, 1]), '#4c1638', 0.
def tailhot(A, N, q, P): d, j = cKDTree(TL).query(P); return smooth(.66, 1., j / 39.) * (P[:, 2] < -.4) * .85, '#ffb03a', .7
K.coat('#4c1638', '#e2651c', '#f59a3c', tex='scales', size=.018, relief=1.6, under=body_under, legs=None, gap=.75, tone=.30, mouthc='#5a1030', marks=[
    K.m_region('#4c1638', (0, .56, -.16), (.085, .26, .11), .9), taper, tailhot, lit, plumback,
    K.m_below('#4c1638', .17, .16), K.m_region('#4c1638', (.240, .690, .180), (.085, .090, .095), .4),
K.m_head('#ff9a30', (0, -.02, .42), (.12, .06, .20), .6), K.m_head('#ffd48a', (0, -.095, .26), (.19, .036, .36), .35), K.m_head('#4c1638', (0, .13, -.06), (.19, .075, .30), .35), K.m_dots('#2a0a18', [(.046, .028, .532)], .013, head=True), K.m_line('#a82a24', [(.018, .06, .46), (.030, .09, .30), (.040, .12, .10)], .030, head=True), K.m_line('#4c1638', [(.050, .078, .35), (.112, .136, .205), (.152, .105, .04)], .022, head=True, taper=False), K.m_line('#4c1638', [(.170, .025, .10), (.180, -.010, -.02), (.175, -.040, -.14)], .022, head=True)])
K.pose = dict(root=[0, -.10, 0], hips=[.12, -.22, .04], spine=[0, .14, 0], chest=[-.04, .20, -.03], neck=[-.04, .20, 0], head=[-.02, .16, .08], baR=[-1.10, 0, .10], bbR=[.75, 0, 0], bcR=[.30, 0, 0], baL=[.22, 0, 0], bbL=[-.16, 0, 0], bcL=[-.12, 0, 0], faR=[0, .1, .10], fbR=[0, 0, .15], faL=[0, .1, .15], tail0=[.05, -.22, 0], tail1=[0, -.34, 0], tail2=[0, -.36, 0], tail3=[.10, -.30, 0], tail4=[.15, -.25, 0], tail5=[0, -.2, 0])
from wonder import wonder
wonder(K, flow=[('fire', .25)], shed=[('fire', .85)], into='embers', trace='embers', power=tuple(FC + V(0, .02, .22)), reach=.30)
from solid import solid; solid(K)
F.save(tris=42000)
