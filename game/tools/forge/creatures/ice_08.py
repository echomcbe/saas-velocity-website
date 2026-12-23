"""ICE 8. NIVALUNE, the Soft Blizzard.
ONE IDEA: a blizzard that holds the shape of an owl. Only the moon face is still; behind it wings, body and tail ARE driven snow, torn long by one wind.
CANNOT BE: near its face the snow has stopped falling, three flakes hang where the silence caught them.
Power: the snow moon of its face, frost crystals grow out of its rim and fill with white light, Frost Disc.
ANIMAL: owl. Round face disc, short hook beak, head turned far round while the body flies on, feathered feet.
HIS RING: the disc itself with its crown of frost.
MOTIF: the crescent (lids, near wing, far wing). FLOW: one wind, from the forehead back into the storm.
COLOUR: white snow over ultramarine and violet shadow, one half-moon gold in the face, the brightest spot.
DIFFERS: the only flier of open air in the class; no hard edge but the moon; one wing sweeps forward round the body, the other trails back into the storm."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from ice_a_kit import *
K = Frost('ice_08'); S = K.film; b = K.b; B = b.bone; rg = np.random.default_rng(8); tn = K.tint
tn('cov', ['#7f8cf0', '#cfe0ff', '#ffffff'], barbs=.25, under=.30, edgec='#ffffff'); tn('cov2', ['#b9c6fa', '#ffffff', '#ffffff'], barbs=.2, under=.28); tn('arm', ['#dfe8ff', '#ffffff'])
tn('ice', ['#6f8cf2', '#a9d4ff', '#eafaff', '#ffffff'], glow=(.06, .40), rough=.4); tn('ice2', ['#4a3fc4', '#8a86f4', '#cfe6ff'], glow=(.03, .25), rough=.4); tn('beak', ['#4a3a9c', '#2a1f66', '#140d3a'], rough=.45); tn('claw', ['#4a3a90', '#1c1440'], rough=.45); tn('lid', ['#6d62c4', '#cfc8f8', '#f6f2ff', '#fffdf4'], glow=(.0, .06))
YAW = -.60; AZ = rad(30); r_, f_ = V(np.cos(AZ), 0, -np.sin(AZ)), V(np.sin(AZ), 0, np.cos(AZ)); cy, sy = np.cos(-YAW), np.sin(-YAW)
def I(x, y, z): w = r_ * x + Y_ * y + f_ * z; return V(cy * w[0] + sy * w[2], w[1], -sy * w[0] + cy * w[2])      # picture frame (right, up, near) -> model before the body is turned
WD = unit(I(1, .10, -.10) - I(0, 0, 0))
# ================================================================ body: a warm core that lies on the wind
H = 1.50; hc = V(0, 1.72, .36); c = V(0, 1.26, .02); K.H, K.hc, K.S, K.L = H, hc, 1.2, .5; h = K.h; K.nb = V(0, 1.44, .22); K.nk = [K.nb, hc]; T0 = V(0, 1.06, -.52); K.tail = [T0, T0 + V(0, -.05, -.3)]
B('root', None, [0, 0, 0]); B('hips', 'root', c - V(0, .08, .22)); B('spine', 'hips', c); B('chest', 'spine', c + V(0, .08, .12)); B('neck', 'chest', K.nb); B('head', 'neck', h(0, -.10, -.08)); B('jaw', 'head', h(0, -.09, .10)); B('tail0', 'hips', T0)
b.ell('chest', c + V(0, .07, .12), [.25, .25, .26], .10, rot(-28)); b.ell('spine', c - V(0, .02, .10), [.22, .21, .32], .10, rot(-20)); b.cap('hips', c - V(0, .08, .26), T0, .15, .04, .10); b.cap('neck', K.nb, hc - V(0, .06, .08), .20, .24, .10)
K.limb('b', 'hips', [(.10, 1.16, -.06), (.125, .98, .02), (.13, .90, -.10)], [.085, .060, .034], None, bulge=(1.2, 1.1)); K.pair('bc', 'bb', V(.13, .90, -.10))
for i, a in enumerate((-.5, .0, .5)):
    d = unit(V(np.sin(a), -.75, -.35 + .5 * np.cos(a))); p = V(.13, .895, -.10); m_ = p + d * .07; q = p + d * .12; b.cap('bcR', p, m_, .028, .024, .02); b.cap('bcR', m_, q, .024, .018, .012); e_ = unit(d + V(0, -.3, -1.)); K.hard2([q - d * .012, q + d * .022, q + d * .034 + e_ * .035, q + d * .020 + e_ * .075], [.0160, .0145, .0090, .0010], 'claw', 'bcR', n=14, seg=9)
# ================================================================ head: a snow moon
e, cc = K._e, K._c; K.nz = .28
e('head', (0, .012, -.050), (.240, .228, .200), .05); e('head', (0, -.004, .046), (.272, .264, .125), .05); b.ell('head', h(.116, .010, .262), V(.130, .150, .100) * H, .070 * H, rot(0, 14, 0), -1); cc('head', (0, .150, .118), (0, .020, .160), .024, .022, .06); cc('head', (.030, .112, .142), (.165, .108, .110), .016, .014, .06)
def moon(x, y):
    """A half moon of old gold: pale at its foot, amber where the lid throws its shadow."""
    dx, dy = x, y + .16; r = np.hypot(dx, dy) / 1.02; q = nz(y * .5 + .5, x, 3., 3., 4) - .5; C = R3(['#fff3c0', '#ffd766', '#f0a52c', '#b4601a', '#4a2140'], .08 + .44 * smooth(-.65, .45, y + .20 * q) + .45 * smooth(.80, 1., r)); C = C * (1 + .28 * q)[..., None]; C = mix(C, hexc('#fff3c0'), .7 * bump(r - .46, .035) * smooth(.3, -.3, y)); C = mix(C, hexc('#160d2c'), smooth(.375, .325, r)); E = C * (.42 * smooth(.38, .48, r) * smooth(.30, -.60, y))[..., None]
    return alive(C, E, x, y, iris=(.0, -.16, 1.02), pupil=(.35, .35), calm=.45, glow=.5, shadow=.45, top=.34, light=(-.28, .16))
LID = [(-1.02, .10), (-.62, .30), (-.05, .36), (.52, .25), (1.03, -.02), (.88, -.44), (.46, -.76), (-.10, -.86), (-.62, -.66), (-.95, -.26)]
K.eyeball((.116, .018, .100), (.30, -.02, .95), -5, .0900, 1.24, LID, sink=-.006, hollow=(1.25, 1.20, .45), lift=.30, rim=(.0040, .0060), paint=moon); K.freeze(); K.dec[-1]['z'] *= .72
E_ = K.ball; k_ = E_['R'] / E_['z'] * 1.075; ph = np.linspace(0, 1, 41); LC = catmull(np.array([(x, y, 0) for x, y in LID + LID[:1]]), 41)[:, :2]; ot = np.array([1.17 * unit(V(x, y + .12, 0))[:2] for x, y in LC])
G = np.stack([(lambda P2: E_['c'] + (E_['u'] * P2[:, :1] + E_['v'] * P2[:, 1:] + E_['d'] * np.sqrt(np.clip(k_ ** 2 - (P2 ** 2).sum(1), .001, None))[:, None]) * E_['z'])(lerp(LC, ot, q)) for q in np.linspace(0, 1, 6)]); K.grid(G, ph * 0 + .5, np.linspace(0, 1, 6), E_['d'], 'lid', 'head', True, False, 0.); (v, f, sx), *w = K.parts[-1]; K.parts[-1] = ((v, f, np.c_[2 * K.T('lid') + np.repeat(np.linspace(0, .98, 6), 41), np.zeros(len(v))]), *w)
K.hard2([h(0, .010, .148), h(0, -.024, .186), h(0, -.066, .204), h(0, -.106, .188), h(0, -.128, .170)], np.array([.012, .023, .021, .011, .001]) * H, 'beak', 'head', mirror=False, n=26, seg=14, up=(1, 0, 0))
# frost grows out of the rim: a rhythm of long needles with small ones leaning against them, longest where the wind takes them
FA = rad(np.array([-86, -68, -47, -29, -8, 12, 27, 49, 66, 84])); FL = np.array([.10, .06, .13, .08, .17, .12, .24, .16, .30, .21])
def sprig(p, d, L, r, side, sd):
    """One needle of hoar frost with small ones leaning on it, like a fir twig."""
    K.crystal(p, d, L, r, 'ice', 'head', sides=5, twist=sd, mirror=False)
    for j in range(int(2 + L / .10)):
        t = .16 + .17 * j; s_ = 1 if j % 2 else -1
        if t < .85: K.crystal(p + d * L * t, unit(d + side * s_ * .85 + V(0, 0, .10 * s_)), L * .42 * (1 - t * .75), r * .50, 'ice', 'head', sides=4, twist=j, mirror=False)
for s_ in (1, -1):
    for i, (a, l) in enumerate(zip(FA, FL)): d = V(np.cos(a) * s_, np.sin(a), .10); l = l * H * (1.35 if s_ > 0 else .82) * rg.uniform(.9, 1.1); sprig(h(*(d * V(.255, .248, 0) + V(0, -.004, .045))), unit(d), l, .013 + .030 * l, unit(V(-d[1], d[0], 0)), i * 1.7)
for k, (N_, r0, l, w, pl, z, ti) in enumerate(((84, .258, .075, .0070, 'cov2', .062, .30), (50, .256, .086, .0130, 'cov2', .040, .02), (44, .250, .120, .0180, 'cov', .010, -.25))):
    for j in range(N_): a = TAU * (j + .5 * (k % 2)) / N_; d = V(np.cos(a), np.sin(a), 0); K.quill(h(*(d * V(r0, r0 * .97, 0) + V(0, -.004, z))), d + V(.10, 0, ti), V(0, 0, 1) - d * ti, l * H * rg.uniform(.75, 1.3), w * H, pl, 'head', 'shard', bend=.05, camber=.2, m=6, nx=3, mirror=False)      # a soft hem of rime between moon and storm
# ================================================================ one wind for everything
ULT = ['#ffffff', '#dfeaff', '#9db4fb', '#6f6cf0', '#5a3fd0']; WHT = ['#ffffff', '#ffffff', '#eaf3ff', '#bcd2ff', '#9a93f4']; DEEP = ['#8d94f6', '#5a55dc', '#3b34b4', '#4a35c0', '#8f7cf0']
S.tex('white', 1024, 384, torn(WHT, 3.1, .62, .10), blend=False); S.tex('white2', 1024, 384, torn(WHT, 5.3, .46, .10), blend=False); S.tex('ultra', 1024, 384, torn(ULT, 8.2, .56, .07), blend=False); S.tex('deep', 1024, 384, torn(DEEP, 11.4, .60, .03, lit='#a9a4ff'), blend=False); S.tex('mist', 512, 256, snowstream(['#ffffff', '#eef4ff', '#c9d2ff', '#b0a4f8'], 7.7, 1., .22, .50))
def wind(p, d0, L, bend=(.05, .75), m=16, wob=.10, up=0.):
    """A path that starts in direction d0 and is taken along by the wind; neighbours ripple together."""
    P = [np.asarray(p, float)]; d0 = unit(d0)
    for i in range(m - 1): t = i / (m - 2.); q = P[-1]; d = unit(lerp(d0, WD + Y_ * up, smooth(*bend, t))); s = 5.2 * (q @ WD) + 2.6 * q[1] + 1.7 * q[2]; P.append(q + unit(d + (Y_ * np.sin(s) + np.cross(WD, Y_) * np.cos(s * .8)) * wob * 4 * t) * L / (m - 1))
    return np.array(P)
def sail(name, p, d0, L, w, side, bone, cup=.22, wave=.10, **k): C = wind(p, d0, L, **k); m = len(C); S.ribbon(name, C, side, w * np.interp(np.linspace(0, 1, 8), [0, .15, .5, 1], [.30, .95, 1.2, 1.35]), bone, n=5, cup=cup, wave=wave, ph=rg.uniform(0, 6))
def wing(sd, pts, dirs, lens, near):
    """Arm of down, two rows of true feathers at the shoulder, everything else torn snow, in three layers: deep shadow, blue, white on top."""
    AC = catmull([I(*p) for p in pts], 101); AT = unit3(np.gradient(AC, axis=0)); kn = np.linspace(0, 1, len(dirs)); DV = pch(kn, [unit(I(*q)) for q in dirs]); LV = pch(kn, lens); nm = [f'w{q}{sd}' for q in 'abc']; B(nm[0], 'chest', AC[0]); B(nm[1], nm[0], AC[30]); B(nm[2], nm[1], AC[62]); wb = lambda u: nm[0] if u < .30 else nm[1] if u < .62 else nm[2]; at = lambda u: AC[int(np.clip(u, 0, 1) * 100)]; tg = lambda u: AT[int(np.clip(u, 0, 1) * 100)]
    def nrm(u): d = DV(u); n = unit(np.cross(tg(u), d)); return n if n @ I(0, .1, 1) > 0 else -n
    for i in range(3): s_ = slice([0, 28, 60][i], [32, 64, 101][i]); K.rope(AC[s_], np.interp(np.linspace(0, 1, 101)[s_], [0, .3, .7, 1], [.105, .070, .046, .012]), 'arm', nm[i], seg=9, mirror=False, t=np.linspace(0, 1, 101)[s_])
    for nme, n_, kl, w, off, back, da0 in (('deep', 15, 1.02, .150, -.055, .0, .06), ('ultra', 17, 1.0, .135, -.022, .0, .0), ('ultra', 9, .84, .10, .004, -.01, .02), ('white2', 17, .92, .125, .014, -.01, -.03), ('white', 16, .60, .115, .040, -.02, -.02), ('white', 15, .34, .100, .062, -.03, .02)):
        for i in range(n_):
            u = lerp(.03, .99, (i + rg.uniform(.2, .8)) / n_)
            if near and nme == 'deep' and u > .62: continue
            d = unit(DV(u) + tg(u) * (da0 + rg.normal(0, .05))); sail(nme, at(u) + nrm(u) * off + d * back, d, LV(u) * kl * rg.uniform(.86, 1.14), w * rg.uniform(.85, 1.15), tg(u), wb(u), bend=(.12, .95), up=rg.uniform(-.10, .10))
    for k, (n_, L, w, pl, off) in enumerate(((9, .30, .052, 'cov', .066), (9, .20, .044, 'cov2', .078))):
        for sg in (1, -1):
            for i in range(n_): u = lerp(.0, .34, (i + .5 * (k % 2)) / (n_ - .5)); n = nrm(u) * sg; K.quill(at(u) + n * off * lerp(1., .5, u), unit(DV(u) + tg(u) * .12), n, L * rg.uniform(.9, 1.1) * lerp(1, .8, u), w, pl, wb(u), 'shard', bend=-.10, camber=.25, m=8, nx=3, mirror=False)
    for i in range(30): u = (i + .5) / 30.; n = nrm(u); lead = -unit(DV(u)); sail(('white', 'white2', 'ultra')[i % 3], at(u) + lead * lerp(.10, .03, u) + n * (.02 if i % 2 else -.03), unit(tg(u) * -.35 + n * (.55 if i % 2 else -.55) + DV(u) * .7), LV(u) * rg.uniform(.30, .62), lerp(.085, .042, u), tg(u), wb(u), bend=(.2, .9))
    for i in range(6): u = i / 5. * .30 + .01; n = nrm(u); lead = -unit(DV(u)); K.quill(at(u) + lead * lerp(.085, .02, u), unit(tg(u) + lead * .12), unit(lead + n * .6), .22 * lerp(1, .7, u), .050, 'cov2', wb(u), 'shard', bend=-.10, camber=.45, m=7, nx=3, mirror=False)
wing('R', [(.12, 1.44, .22), (.56, 1.56, .46), (.72, 1.26, .86), (.22, .98, 1.12), (-.46, .98, 1.02), (-.88, 1.16, .74)], [(.55, -1, -.1), (.8, -1, -.05), (.75, -1, .10), (.75, -.9, .15), (.9, -.75, .1), (1., -.5, .05)], [.70, .90, 1.02, 1.10, 1.05, .80], True)
wing('L', [(-.10, 1.50, -.18), (.10, 2.02, -.42), (.60, 2.38, -.66), (1.22, 2.50, -.86), (1.86, 2.34, -.98)], [(.55, -1, -.1), (.75, -.9, 0), (.9, -.55, 0), (1., -.25, 0), (1., .02, 0)], [.85, 1.15, 1.35, 1.35, .95], False)
# ================================================================ body and tail: snow lies on it like down at the breast and leaves it behind
BL = line([(0, 1.50, .30), (0, 1.36, .16), (0, 1.24, -.06), (0, 1.14, -.30), T0], 60); BT = unit3(np.gradient(BL, axis=0))
for r0 in range(1, 9):
    q = r0 / 8.; j = int(q * 59); T = BT[j]; u_ = unit(np.cross(T, X_)); u_ = u_ if u_[1] > 0 else -u_; n_ = 13
    for k in range(n_):
        a = TAU * (k + .5 * (r0 % 2)) / n_; o = u_ * np.cos(a) + X_ * np.sin(a); p, n = K.rays(BL[j], o, .5); p, n = p[0], n[0]; top = np.cos(a); bn = 'chest' if q < .4 else 'spine' if q < .7 else 'hips'
        if q < .55: K.quill(p - n * .010, T + n * .16, n, .20 * rg.uniform(.85, 1.15), .046, 'cov2' if top > -.4 else 'cov', bn, 'shard', bend=-.05, camber=.25, m=7, nx=3, mirror=False)
        if r0 >= 2: sail(('white', 'white2', 'ultra')[(k + r0) % 3] if top > -.35 else ('ultra', 'deep')[k % 2], p + n * .012, T + n * .22, lerp(.55, 1.15, q) * rg.uniform(.8, 1.2), .095, np.cross(n, T), bn if q < .9 else 'tail0', bend=(.15, .9), up=rg.uniform(-.15, .10))
for i in range(9): B(f'veil{i}', 'tail0' if i < 5 else 'wcL', T0) if i < 2 else None
for i in range(7): a = TAU * i / 7; o = X_ * np.sin(a) + Y_ * np.cos(a); sail(('white2', 'ultra', 'deep')[i % 3], T0 + o * .05 + V(0, 0, .06), V(0, -.15, -1.) + o * .35, rg.uniform(1.0, 1.45), .13, np.cross(o, WD), f'veil{i % 2}', bend=(.05, .7), up=.05 * np.cos(a))
for i in range(6): p = I(lerp(.5, 1.5, i / 5.), lerp(.85, 2.1, (i * .618) % 1), lerp(.5, -.8, (i * .38) % 1)); S.ribbon('mist', wind(p, WD, 1.15, wob=.14), Y_, .16, f'veil{i % 2}', n=5, cup=.2, wave=.15, ph=i)
K.lay()
for i in range(9): p = I(lerp(-.10, .35, i / 8.), lerp(1.30, .92, (i * .618) % 1), .46 + .05 * (i % 3)); sail(('white2', 'ultra', 'white')[i % 3], p, I(.6, -.5, .3), rg.uniform(.75, 1.15), .085, Y_, 'chest', bend=(.0, .6), wob=.14)      # its own snow blows across its breast
# three flakes the silence caught
S.tex('flake', 256, 256, flake('#ffffff', '#cbd6ff', .50))
for i, (x, y, z, r, ro) in enumerate(((-.98, 2.02, .55, .085, .2), (-1.16, 1.62, .75, .055, .6), (-.62, 2.28, .30, .050, .0))): B(f'orb{i}', 'root', I(x, y, z)); S.card('flake', I(x, y, z), r, f'orb{i}', roll=ro, face=unit(I(.15 * i - .1, .08, 1)))
# ================================================================ coat and pose
def m_moon(A, N, q, P):
    r = np.hypot(q[:, 0] / .27, (q[:, 1] + .004) / .262); s = noise3(np.c_[q[:, :2] * 9, q[:, 0] * 0], 1., 3) - .5; c = ramp(['#ffffff', '#fdfbff', '#eceaff', '#d5dcff'], np.clip(.55 * r ** 2.4 + .45 * s, 0, 1)); g = smooth(.72, 1.30, np.hypot((q[:, 0] - .10) / .27, (q[:, 1] - .115) / .262) + .16 * s); c = mix(c, ramp(['#fff6d2', '#ffe9a0', '#ffd264'], np.clip(g * .8 + .5 * s, 0, 1)), g * .92); return smooth(1.10, 1.0, r) * (q[:, 2] > .0), c, (.12 + .20 * g)
def m_sea(A, N, q, P): d = [np.hypot((q[:, 0] - x) / w, (q[:, 1] - y) / g) for x, y, w, g in ((-.03, .185, .040, .024), (.10, .205, .024, .018), (-.155, -.125, .034, .028), (.13, -.165, .042, .024), (.045, -.205, .020, .014))]; return np.max([smooth(1.1, .7, k) for k in d], 0) * (q[:, 2] > .05) * .34, '#a9b2f2', .03
def m_eyes(A, N, q, P): d = np.linalg.norm(A - (E_['c'] + E_['d'] * E_['R']), axis=1) / H; return smooth(.128, .092, d) * .42, '#b9acf2', .03
K.coat('#eef3ff', '#c9d4ff', '#8f9af4', 'fur', .03, .5, tone=.08, gap=.12, marks=[m_moon, m_sea, m_eyes])
K.lift = .25; K.pose = dict(root=[0, YAW, 0], head=[.05, .82, -.13], neck=[0, .12, 0])
from wonder import wonder
wonder(K, shed=['cov'], into='snow', trace='frost', power=tuple(h(0, .0, .26)), reach=.40)
K.save(tris=26000)
