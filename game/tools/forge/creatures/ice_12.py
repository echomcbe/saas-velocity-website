"""ICE 12. CLIORIEL, the Lantern Heart.
ONE IDEA: one drop of living glass with a lamp for a heart. A small head that looks out of it with two dark points, clear as water round the heart, violet where it runs out into the tail.
CANNOT BE: you look right through its body, and the only thing in there is a heart that glows.
Power: the coral heart, its light runs through the glass into both wings, Light Under the Ice.
ANIMAL: sea angel (Clione). Two broad rowing wings, a clear pointed body, two small feelers, six hidden arms.
ITS RING: the tail, curled into an open ring.
MOTIF: the drop (body, heart, eyes, wings). FLOW: from the heart outward.
COLOUR: crystal aqua and white, violet at the edges, and one strong coral.
DIFFERS: the smallest of the class; the only clear one; one single form without neck or waist; big dark eyes with an ice star, a frost flower inside the clear head, six mouth cones folded under the chin like a blossom that opens in the attack."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from ice_a_kit import *
K = Frost('ice_12'); S = K.film; b = K.b; B = b.bone; tn = K.tint; K.alive = .02; K.shade = (.74, .74, .95)
tn('heart', ['#ff3a3a', '#ff5a40', '#ff8a58', '#ffe0a8'], glow=1.5, rough=.5); tn('arm', ['#ffd9d0', '#ffa294', '#ff8574'], glow=.08, rough=.6); tn('feel', ['#eefaff', '#cfe6fb', '#a58cf0', '#ff7f72'], glow=(.02, .35)); tn('frost', ['#a9b8f8', '#e6f4ff', '#ffffff'], glow=(.05, .30)); tn('lid', ['#8a9be6', '#cfe2fb', '#e9f6ff', '#f2faff'])
L = line([(0, 2.020, -.060), (0, 1.840, -.005), (0, 1.620, .030), (-.045, 1.420, .060), (-.105, 1.200, .080), (-.075, .960, .050), (.045, .730, .000), (.200, .560, -.030), (.370, .470, .000), (.520, .510, .050), (.590, .635, .080), (.545, .740, .080), (.470, .720, .070)], 121); tq = np.linspace(0, 1, 121)
MR = pch([0, .014, .042, .080, .120, .170, .240, .320, .400, .490, .590, .690, .800, .910, 1], [.004, .084, .150, .176, .176, .196, .254, .306, .300, .240, .160, .098, .056, .028, .003])(tq)
H = .80; hc = V(0, 1.820, .000); K.H, K.hc, K.S, K.L = H, hc, 1.2, .3; h = K.h; HC = L[44] + V(0, 0, .01); K.nk = [L[40], hc]; K.nb = L[40]; K.tail = [L[60], L[80]]
B('root', None, [0, 0, 0]); B('chest', 'root', HC); B('neck', 'chest', L[34]); B('head', 'neck', L[18]); MB = V(0, 1.668, .128); MA = unit(V(0, -.60, .80)); B('jaw', 'head', MB - MA * .035); B('heart', 'chest', HC); TB = [f'tail{i}' for i in range(6)]; TJ = [62, 72, 82, 92, 102, 111]
for i, j in enumerate(TJ): B(TB[i], TB[i - 1] if i else 'chest', L[j])
# ================================================================ the milky core of the drop: it carries the face and ends in a point above the heart
for j in range(6, 42, 3): b.cap('head' if j < 26 else 'neck', L[j], L[j + 3], .017 + .010 * float(bump(j - 12, 5)), .017 + .010 * float(bump(j - 9, 5)), .02)      # only a fine frosted nerve runs through the clear head ...
b.ell('head', h(0, .010, -.02), [.030, .028, .026], .02); b.cap('head', h(.02, .008, .0), h(.098, .002, .060), .014, .036, .02)      # ... and two lobes carry the eyes
LID = [(-1.0, -.16), (-.82, .30), (-.40, .64), (.14, .74), (.66, .58), (1.02, .20), (.98, -.28), (.62, -.70), (.06, -.88), (-.52, -.74), (-.90, -.46)]
def deep(x, y):
    '''A drop of polar night with one small star of ice in it.'''
    r = np.hypot(x, y) / .98; c = R3(['#04061e', '#070c34', '#10195a', '#1c2a7c', '#22338c'], np.clip(.95 * smooth(.35, 1., r), 0, 1)); e_ = c * 0.
    dx, dy = x + .34, y + .02; q = np.hypot(dx, dy); a = np.arctan2(dy, dx) + PI / 6; f = np.abs((a / (PI / 3) + .5) % 1 - .5) * PI / 3; u, v = q * np.cos(f), q * np.sin(f); st = np.exp(-(v / (.013 * (1.15 - u / .46).clip(.25, 1))) ** 2) * smooth(.45, .26, u)      # six fine arms ...
    for u0, l0 in ((.10, .075), (.18, .110), (.27, .080), (.35, .045)): w_ = (u - u0) * np.cos(PI / 3) + v * np.sin(PI / 3); st = np.maximum(st, .85 * np.exp(-(((u - u0) * np.sin(PI / 3) - v * np.cos(PI / 3)) / .0095) ** 2) * smooth(-.005, .01, w_) * smooth(l0, l0 * .55, w_))      # ... each with side twigs
    halo_ = .75 * np.exp(-(q / .52) ** 2) + .25 * np.exp(-(q / .16) ** 2); spot = smooth(.115, .085, np.hypot(x + .10, (y - .50) * 1.15)); c = mix(c, hexc('#6fb4ff'), np.clip(halo_, 0, .85)); c = mix(c, hexc('#dcf6ff'), np.clip(.95 * st, 0, 1)); c = mix(c, V(1, 1, 1), spot); return c, e_ + c * (.75 * st + 1.1 * halo_ + .4 * spot)[..., None]
LID = [(np.cos(q) * 1.0, np.sin(q) * 1.0) for q in np.linspace(PI, -PI, 17)[:-1]]
K.eyeball((.118, .002, .080), (.78, .0, .63), 0, .0650, 1.04, LID, sink=-.012, hollow=(.70, .70, .02), lift=.0, rim=(.0008, .0008), paint=deep); K.freeze()
# the frost flower that grows behind the eyes
tn('flo', ['#ff8f98', '#b9b2ff', '#8fd8ff', '#ffffff'], glow=(.10, .35), rough=.35); FL = h(0, .085, -.060)
for ring, (n_, l_, w_, tilt, ph) in enumerate(((9, .205, .0380, .04, .0), (9, .160, .0330, .30, .35), (6, .090, .0250, .80, .2))):
    for i in range(n_):
        a = TAU * i / n_ + ph + PI / 2; o = V(np.cos(a), np.sin(a), 0); d = unit(o + V(0, 0, tilt)); L__ = l_ * (1 + .10 * np.sin(i * 2.4)); K.quill(FL + d * .010, d, unit(V(0, 0, 1) - d * d[2]), L__, w_, 'flo', 'head', 'shard', bend=-.10, camber=.35, m=8, nx=3, mirror=False)
        for u, sg in ((.45, 1), (.45, -1), (.68, 1), (.68, -1)): sd = np.cross(V(0, 0, 1), o) * sg; K.crystal(FL + d * L__ * u, unit(d + sd * 1.1), L__ * .26 * (1.2 - u), .0036, 'snowc' if 'snowc' in K.pi else tn('snowc', ['#bfe6ff', '#ffffff'], glow=(.10, .40), rough=.3) or 'snowc', 'head', mirror=False, sides=4)
# six mouth cones, folded like a blossom under the chin; each on its own bone at its base, and they fold outward in the attack
tn('mcone', ['#ffe6ea', '#ff9f92', '#ff6f62', '#ffd2b0', '#fff2e6'], glow=(.10, .35), rough=.5); MU = unit(np.cross(X_, MA)) * -1.; MU = MU * np.sign(MU[1])
for k in range(6):
    a = rad((-60, 0, 60, 120, 180, 240)[k]); o = X_ * np.sin(a) + MU * np.cos(a); up_ = np.cos(a) > .1; p0 = MB + o * .036 - MA * .045; bn = f'cone{k}'; B(bn, 'head', p0); C = line([p0, p0 + MA * .050 + o * .026, p0 + MA * .115 + o * .018, p0 + MA * .165 - o * .010, p0 + MA * .200 - o * .030], 18); K.rope(C, [.022, .030, .026, .014, .0015], 'mcone', bn, seg=9, up=o, flat=.8, mirror=False)
    for q in range(3): j_ = 5 + 4 * q; K.crystal(C[j_] - o * .016, unit(MA * .6 - o), .018, .0035, 'snowc', bn, mirror=False, sides=4)      # small hooks of ice inside
# ================================================================ the heart, a drop of its own with two chambers
Beast.ball(K, HC, .185, 'heart', 'heart', mirror=False); (v, f, sx), *w_ = K.parts[-1]; q = (v - HC) / .185; an = np.arctan2(q[:, 0], q[:, 2]); y_ = q[:, 1]; w = np.interp(y_, [-1, -.7, -.2, .35, .8, 1], [.10, .30, .72, .98, .90, .80]) * (1 + .13 * np.sin(an * 3 + 2.6 * y_) * smooth(-.8, .1, y_) * smooth(1., .7, y_)); q = np.stack([q[:, 0] * w * .92 + .10 * y_ + .10 * y_ ** 2, y_ * 1.35, q[:, 2] * w * .80], 1); K.parts[-1] = ((HC + q * .185, f, sx), *w_)      # a lamp of living coral: three soft folds that turn as they run down to a point
# fine organs: veins of light from the lamp into head, wings and tail, a curled gut of violet pearl, a few ice crystals that drift in the clear body
tn('vein', ['#ffd9a8', '#ffb49a', '#ffe9dc', '#e9dcff'], glow=(.75, .30), rough=.5); tn('gut', ['#ffb7c4', '#b79cf4', '#8f86f0', '#d8d0ff'], glow=.12, rough=.5); tn('snowc', ['#bfe6ff', '#ffffff'], glow=(.10, .40), rough=.3)
for k in range(5):
    a = TAU * k / 5 + .3; t_ = np.linspace(0, 1, 26); j_ = lerp(48., 100., t_); C = np.stack([np.interp(j_, np.arange(121), L[:, q]) for q in range(3)], 1); rr = np.interp(j_, np.arange(121), MR) * .62 * smooth(0, .25, t_) * (1 + .15 * np.sin(9 * t_ + k)); C = C + (X_ * np.cos(a + 1.6 * t_)[:, None] + V(0, 0, 1.) * np.sin(a + 1.6 * t_)[:, None]) * rr[:, None]
    for bn, s_ in (('chest', slice(0, 9)), ('tail0', slice(8, 15)), ('tail1', slice(14, 20)), ('tail2', slice(19, 26))): K.rope(C[s_], np.interp(np.linspace(0, 1, 26)[s_], [0, .5, 1], [.0085, .0055, .0015]), 'vein', bn, seg=5, mirror=False, t=np.linspace(0, 1, 26)[s_])
for sx, k in ((1, 0), (-1, 0), (1, 1), (-1, 1)): C = line([HC + V(.05 * sx, .10, .02), HC + V((.13 + .03 * k) * sx, .16 + .06 * k, .06 - .10 * k), V((.10 + .06 * k) * sx, 1.47 + .06 * k, .06 - .08 * k), V((.03 + .06 * k) * sx, 1.58 + .05 * k, .05)], 16); K.rope(C, [.008, .006, .004, .0015], 'vein', 'chest', seg=5, mirror=False)
t_ = np.linspace(0, 1, 60); j_ = lerp(58., 78., t_); C = np.stack([np.interp(j_, np.arange(121), L[:, q]) for q in range(3)], 1) + (X_ * np.cos(TAU * 2.6 * t_)[:, None] + V(0, 0, 1.) * np.sin(TAU * 2.6 * t_)[:, None]) * (lerp(.085, .020, t_))[:, None]; K.rope(C, [.004, .017, .020, .014, .003], 'gut', 'chest', seg=7, mirror=False)
for i, (j, a, q, l) in enumerate(((39, .6, .70, .040), (43, 2.6, .78, .030), (47, 4.2, .74, .046), (52, 1.2, .76, .034), (56, 5.4, .72, .040), (62, 3.0, .66, .030), (67, .2, .62, .026), (36, 3.9, .66, .028))):
    p = L[j] + (X_ * np.cos(a) + V(0, 0, 1) * np.sin(a)) * MR[j] * q * .62; B(f'orb{i}', 'chest' if j < 62 else 'tail0', p)
    for k in range(3): d = V(np.cos(PI * k / 3 + a), np.sin(PI * k / 3 + a), .25); [K.crystal(p, d * z, l, .0060, 'snowc', f'orb{i}', mirror=False, sides=4, twist=a) for z in (1, -1)]
# ================================================================ glass: one skin from crown to tail
def glass(t, x):
    a = np.abs(x); th = nz(t, np.cos(x * PI), 2.4, 1.2, 3, 3) - .5; c = R3(['#f4fdff', '#eefaff', '#d6f1fd', '#bfe6fb', '#a9c4fa', '#9f8cf2', '#8468e6', '#b9a2ff'], np.clip(t * 1.05 + .10 * th, 0, 1)); hp = np.exp(-((t - .370) / .125) ** 2); c = mix(c, hexc('#ff7566'), .60 * hp); fr = np.abs(nz(t, np.cos(x * PI) + .3 * np.sin(x * PI), 9, 5, 21, 4) - .5) * 2; fern = smooth(.09, .0, fr) * (smooth(.30, .22, t) * smooth(.05, .12, t) * .0 + smooth(.62, .85, t) * .5)
    rimh = (bump(np.abs(x + .42), .055) + bump(np.abs(x - .58), .055)) * smooth(.012, .05, t) * smooth(.21, .14, t); sh = .8 * rimh + bump(x + .20 + .10 * (t - .4), .030) * smooth(.17, .23, t) * smooth(.62, .46, t) + .8 * bump(x + .17 + .5 * (t - .10), .020) * smooth(.035, .07, t) * smooth(.175, .11, t) + .55 * bump(x + .30 + .10 * (t - .4), .013) * smooth(.20, .26, t) * smooth(.58, .44, t) + .5 * bump(x - .42, .03) * smooth(.16, .26, t) * smooth(.66, .5, t); c = mix(c, V(1, 1, 1), np.clip(.9 * sh + fern, 0, 1))
    al = .05 + .05 * smooth(.02, .09, t) * smooth(.34, .15, t) + .30 * smooth(.055, .0, t) + .14 * hp + .40 * smooth(.60, .90, t) + .62 * sh + .3 * fern + .06 * th; return c, np.clip(al, 0, .95), c * (.03 + .60 * hp + .05 * smooth(.6, .9, t))[..., None]
S.tex('glass', 1280, 512, glass, rough=.5); names = ['head', 'neck', 'chest', *TB]; ctr = np.array([11, 22, 45, *[j + 4 for j in TJ]]) / 120.; m = 81; jj = np.linspace(0, 1, m); C = np.stack([np.interp(jj, tq, L[:, k]) for k in range(3)], 1); R_ = np.interp(jj, tq, MR); T = unit3(np.gradient(C, axis=0)); F_ = unit3(np.cross(X_, T)); F_ = F_ * np.sign(F_[30] @ V(0, 0, 1)); a = np.linspace(-PI, PI, 37); tt, xx = np.meshgrid(jj, a / TAU + .5, indexing='ij'); N = F_[:, None] * np.cos(a)[None, :, None] + X_ * np.sin(a)[None, :, None]
wt = [(q, np.tile(np.interp(jj, ctr, np.eye(len(ctr))[i])[:, None], (1, 37))) for i, q in enumerate(names)]; S.grid('glass', C[:, None] + N * R_[:, None, None], N, tt, xx, wt)
def inner(t, x): c, al, e_ = glass(t, x); return c, np.clip(.05 + .22 * smooth(.26, .32, t) * smooth(.60, .52, t) + .35 * smooth(.55, .8, t), 0, 1), e_
S.tex('inner', 256, 64, inner, rough=.5); s0 = 20; S.grid('inner', C[s0:, None] + N[s0:] * (R_[s0:] * .84)[:, None, None], N[s0:], tt[s0:], xx[s0:], [(q, w[s0:]) for q, w in wt])
S.tex('glow', 128, 128, halo('#ff9a7c', '#ff5a50', .75, .48)); S.card('glow', HC + V(0, 0, -.08), .560, 'heart')
# ================================================================ two broad wings in one slow stroke
def petal(t, x):
    w = pch([0, .05, .20, .42, .64, .84, .95, 1], [.84, .90, .96, .99, .92, .62, .30, .0])(np.clip(t, 0, 1)); d = w - np.abs(x); th = nz(t, x, 2.5, 3, 5, 3) - .5; hot = smooth(.52, .0, t + .20 * np.abs(x) + .10 * th); c = R3(['#ffd2c8', '#e4f6ff', '#bfe9fb', '#b4cdfb', '#b7a4f8'], t + .12 * th); c = mix(c, hexc('#ff7566'), .88 * hot); rb = np.max([bump(x / np.maximum(w, .05) - q0 * smooth(0, .45, t), .055) for q0 in (-.72, -.38, 0, .38, .72)], 0) * smooth(.95, .35, t); fr = np.abs(nz(t, x, 8, 8, 21, 4) - .5) * 2; fern = smooth(.12, .0, fr) * smooth(.34, .03, d); c = mix(c, V(1, 1, 1), np.clip(.38 * rb + .75 * fern, 0, 1)); e1 = smooth(.13, .02, d); c = mix(c, hexc('#9d86f2'), .75 * e1); fin = smooth(.032, .008, d); c = mix(c, V(1, 1, 1), .7 * fin)
    al = smooth(-.004, .012, d) * np.clip(.34 + .34 * hot + .14 * rb + .30 * fern + .40 * e1 + .12 * th, 0, .97) * smooth(0, .05, t); return c, al, c * (.05 + .85 * hot + .10 * fern)[..., None]
S.tex('petal', 1024, 640, petal, rough=.6)
for sd, s_, pts in (('R', 1, [(.070, 1.415, .010), (.50, 1.620, -.120), (.84, 1.900, -.180), (1.20, 2.060, -.080), (1.46, 2.020, .160)]), ('L', -1, [(.050, 1.420, .010), (.50, 1.360, .040), (.80, 1.160, .180), (.98, .880, .360), (1.00, .600, .520)])):
    W_ = line([V(*p) * V(s_, 1, 1) for p in pts], 44); nm = [f'w{q}{sd}' for q in 'abc']; [B(q, 'chest' if i == 0 else nm[i - 1], W_[[0, 14, 28][i]]) for i, q in enumerate(nm)]; u = np.tile(np.linspace(0, 1, 44)[:, None], (1, 13)) + .06 * np.linspace(-1, 1, 13)[None] ** 2; ro_ = .40 if sd == 'L' else .24; hb = smooth(.02, .78, u); hc_ = .52 * smooth(.30, 1.05, u); ww = [('chest', smooth(ro_, .0, u)), (nm[0], (1 - hb) * (1 - smooth(ro_, .0, u))), (nm[1], hb * (1 - hc_) * (1 - smooth(ro_, .0, u))), (nm[2], hb * hc_ * (1 - smooth(ro_, .0, u)))]      # the bend runs through the whole wing
    for off in (0., .022): S.ribbon('petal', W_ + V(0, 0, off), V(-.22 * s_, .92, .32), [.13, .30, .40, .40, .32], ww, n=13, cup=.24, wave=.04)
# ================================================================ two feelers that grow out of the head
C = line([h(.075, .150, .040), h(.120, .300, .075), h(.190, .430, .070), h(.290, .500, .010), h(.360, .465, -.060)], 22); K.pair('fe', 'head', C[0]); K.rope(C, [.003, .027, .034, .031, .027, .023, .019, .016, .0135, .0115, .010, .0095, .009, .0095, .011, .012, .009, .002], 'feel', 'feR', seg=9, mirror=True)
# ================================================================ coat and pose
def m_lamp(A, N, q, P): d = HC - P; r = np.linalg.norm(d, axis=1); return smooth(.52, .12, r) * np.clip((N * d).sum(1) / r + .55, 0, 1), '#ff7566', .40
EB = dict(K.ball)
def drop(sg):
    '''The whole eye is one drop of polar night without a seam: light stands behind the ice star, and the rim is thin and clear like a jelly lens.'''
    D = unit(V(.26 * sg, .04, .97)); Q = unit(np.cross(Y_, D)); U = np.cross(D, Q); HL = unit(V(.18 + .10 * sg, .62, .76))
    def paint(t, x):
        a_ = x * PI; N = np.stack([np.sin(PI * t) * np.sin(a_ + PI), np.cos(PI * t), np.sin(PI * t) * np.cos(a_ + PI)], -1); w = np.arccos(np.clip(N @ D, -1, 1)); th = np.arctan2(N @ U, N @ Q) + PI / 6; q = w * .62; f = np.abs((th / (PI / 3) + .5) % 1 - .5) * PI / 3; u, v = q * np.cos(f), q * np.sin(f); st = np.exp(-(v / (.012 * (1.15 - u / .46).clip(.25, 1))) ** 2) * smooth(.45, .26, u)
        for u0, l0 in ((.10, .075), (.18, .110), (.27, .080), (.35, .045)): w_ = (u - u0) * np.cos(PI / 3) + v * np.sin(PI / 3); st = np.maximum(st, .85 * np.exp(-(((u - u0) * np.sin(PI / 3) - v * np.cos(PI / 3)) / .0095) ** 2) * smooth(-.005, .01, w_) * smooth(l0, l0 * .55, w_))
        c = R3(['#0a1040', '#141f66', '#2f3fa8', '#7f86ec', '#b9b4fa'], np.clip(.10 + .62 * smooth(.75, 2.0, w) - .16 * N[..., 1], 0, 1)); hl = np.exp(-(w / .50) ** 2); c = mix(c, hexc('#5fa8ff'), .85 * hl); spot = smooth(.20, .13, np.arccos(np.clip(N @ HL, -1, 1))); c = mix(c, hexc('#e8fbff'), np.clip(st, 0, 1)); c = mix(c, V(1, 1, 1), spot); return c, np.ones(t.shape), c * (.10 + .75 * hl + .8 * st + .5 * spot)[..., None]
    return paint
for sg in (1, -1): S.tex(f'drop{sg + 1}', 512, 1024, drop(sg), blend=False, rough=.28); S.shell(f'drop{sg + 1}', EB['c'] * V(sg, 1, 1), EB['R'] * 1.13, 'head', n=25, m=40)
def m_eye(A, N, q, P): return smooth(1.13, 1.07, np.linalg.norm(A - EB['c'], axis=1) / EB['R']), mix(np.broadcast_to(hexc('#22338c'), (len(P), 3)), hexc('#8f86f0'), smooth(.5, -1., ((A - EB['c']) @ V(0, 1, 0)) / EB['R'])), .12      # the whole ball is one dark drop, socket and all
def m_ice(A, N, q, P): fr = np.abs(noise3(P * V(1, .8, 1), 9., 4) - .5) * 2; return smooth(.07, .0, fr) * .55 * smooth(.10, -.02, q[:, 2]), '#ffffff', .05
K.coat('#d9ccf6', '#eaf0ff', '#ffffff', 'slick', .05, .3, tone=.06, gap=.05, marks=[m_ice, m_lamp, m_eye])
K.lift = .40; K.pose = dict(root=[-.04, .16, -.16], head=[.05, .06, .12], feL=[0, 0, .12], feR=[.08, 0, 0])
K.extra = dict(whole=True, lid='#a9bdf2')
from wonder import wonder
wonder(K, trace='frost', power=tuple(HC), reach=.30)
K.save(res=.0060, tris=5000)
