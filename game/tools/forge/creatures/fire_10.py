"""FIRE 10. IGNUAROK, the King of the Rim.
ONE IDEA: a volcano rim that got up and counts: ring after ring of light runs through him from the throat to the tail, one for everybody who came home.
Impossible body: a cooled crust, broken into rings like the terraces of a crater, over a body of living heat. Out of the spine stands a crest of black spears with fire between them.
Animal family: marine iguana: blunt face with a crown of cones, heavy jowls, dewlap, propped up on both arms, endless tail.
FACE: broad, blunt, still; small eyes that count you too.
HIS RING: the rings of heat that run round his whole body, one behind the other. The dewlap is a lit sail on long bones. MOTIF: the ring. Big: body rings. Medium: dewlap and crest. Small: iris.
COLOUR: basalt violet, old rose crust, orange heat, gold.
DIFFERS from the class: 9 m, the heaviest; chest up on two pillars like a throne; light in bands; one small lizard of ember climbs him (measure).
Power: the dewlap; rings of heat run out from it, Loosened Spines / The King Comes Down."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from fire_a_kit import *
PI = np.pi; GLOW = '#ff8a3c'
K = Beast('fire_10'); b = K.b; B = b.bone; K.alive = .04; K.shade = (.50, .42, .60)
H = K.H = .60; K.S, K.L = .8, .5; HC = K.hc = V(0, 1.330, .860); h = K.h; e, c = K._e, K._c
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .50, -.60]); B('spine', 'hips', [0, .56, -.15]); B('chest', 'spine', [0, .72, .28]); B('neck', 'chest', [0, .98, .55]); B('head', 'neck', HC + V(0, -.05, -.14)); B('jaw', 'head', HC + V(0, -.07, 0))
CL = catmull([V(0, 1.27, .74), V(0, 1.10, .62), V(0, .88, .46), V(0, .70, .20), V(0, .57, -.18), V(0, .49, -.60), V(0, .40, -1.00), V(0, .30, -1.42), V(0, .21, -1.86), V(0, .14, -2.32), V(0, .10, -2.80), V(0, .085, -3.20)], 90)
CR = np.interp(np.linspace(0, 1, 90), [0, .06, .14, .25, .34, .43, .52, .64, .78, .90, 1], [.235, .290, .375, .455, .450, .385, .300, .210, .130, .070, .014]); CT = unit3(np.gradient(CL, axis=0)); CS = np.r_[0, np.cumsum(np.linalg.norm(np.diff(CL, axis=0), axis=1))]; TB = [V(0, .42, -.92), V(0, .33, -1.28), V(0, .245, -1.70), V(0, .175, -2.10), V(0, .125, -2.50), V(0, .095, -2.88)]; p_ = 'hips'
for i, q in enumerate(TB): p_ = B(f'tail{i}', p_, q)
def bat(z): return 'neck' if z > .56 else 'chest' if z > .10 else 'spine' if z > -.38 else 'hips' if z > -.92 else f'tail{int(np.clip(np.searchsorted([1.28, 1.70, 2.10, 2.50, 2.88], -z), 0, 5))}'
for i in range(0, 89): u = unit(V(0, 1, 0) - CT[i] * CT[i][1]) if abs(CT[i][1]) < .9 else V(0, 0, -1); b.slab(bat(CL[i][2]), CL[i], CL[i + 1], CR[i], CR[i + 1], u, float(np.interp(i, [0, 25, 45, 60, 89], [1.05, .86, .88, 1.15, 1.30])), .06)
b.ell('chest', [.27, .78, .36], [.25, .28, .28], .10)
def limb(n, par, pts, rad, fw, k=1.):
    P = [V(*q) for q in pts]; K.pair(n + 'a', par, P[0]); K.pair(n + 'b', n + 'a', P[1]); K.pair(n + 'c', n + 'b', P[2]); b.cap(n + 'aR', P[0], P[1], rad[0], rad[1], .08); b.ell(n + 'aR', lerp(P[0], P[1], .5) + V(0, .02, 0), [rad[0] * 1.25, rad[0] * 1.10, rad[0] * 1.25], .06); b.cap(n + 'bR', P[1], P[2], rad[1] * .98, rad[2], .04); b.ell(n + 'bR', lerp(P[1], P[2], .32), [rad[1] * 1.12, rad[1] * 1.5, rad[1] * 1.15], .05); q = V(P[2][0], .062, P[2][2] + .02); b.ell(n + 'cR', q, [rad[2] * 1.45, .075, rad[2] * 1.45], .05)
    for i in range(5): a = np.arctan2(fw[0], fw[2]) + (i - 2) * .40; d = V(np.sin(a), 0, np.cos(a)); L_ = (.21 + .05 * np.sin(PI * (i + .6) / 5)) * k; b.cap(n + 'cR', q + d * .07, q + d * L_ * .62 + V(0, .018, 0), .046, .040, .02); b.cap(n + 'cR', q + d * L_ * .62 + V(0, .018, 0), q + d * L_ - V(0, .018, 0), .040, .032, .012); K.claws.append((n + 'cR', q + d * (L_ + .01) - V(0, .020, 0), d + V(0, -.15, 0), 2.6))
limb('fa', 'chest', [(.34, .82, .36), (.735, .650, .330), (.720, .130, .560)], (.215, .172, .140), unit(V(.40, 0, 1)), 1.1); limb('ba', 'hips', [(.28, .50, -.58), (.690, .580, -.330), (.730, .120, -.470)], (.220, .168, .122), unit(V(.8, 0, 1)))
# ================= head: blunt, massive jowls
K.nz = .52; e('head', (0, .03, -.04), (.225, .200, .260), .08); K.b.slab('head', h(0, .010, .10), h(0, -.030, .430), .195 * H, .150 * H, V(0, 1, .1), .86, .08 * H); e('head', (0, .015, .445), (.125, .090, .075), .06); e('head', (.170, -.085, -.020), (.120, .150, .170), .08); b.slab('jaw', h(0, -.155, .00), h(0, -.140, .405), .190 * H, .135 * H, V(0, 1, 0), .50, .06 * H)
for i in range(7): x = (i + .3) / 7 * .26; y_ = -.100 + (.35 * x * x - .012 * np.cos(x * 24)); b.cut('jaw', h(x, y_, .26), V(.26 / 7 * 1.25, .0068, .31) * H, .010 * H, rot(1, 0, np.degrees(np.arctan(.7 * x))))
K.my = lambda P: (lambda x: HC[1] + (-.100 + .35 * x * x - .012 * np.cos(x * 24)) * H)(np.clip(np.abs(P[:, 0]) / H, 0, .26)); K.mz = (-.02, .58); K.nos = []; b.cut('head', h(.060, .045, .505), V(.020, .015, .022) * H, .010 * H); b.cut('head', h(.200, .060, .190), V(.070, .052, .075) * H, .035 * H); c('head', (.075, .125, .255), (.235, .130, .060), .030, .044, .05)
K.look('noble', at=(.176, .058, .185), look=(.76, .06, .62), size=.072, top='#d8481a', low='#ffd65a', pupil='#1c0a10', lash='#140c12', slit=.36, tall=.70, iris=(.05, .03, .64), tilt=2, lid=.018, glow=.9)
# dewlap: one broad sail under the chin
DW = V(0, .960, .980); b.slab('neck', V(0, 1.16, 1.02), V(0, .60, .92), .260, .240, V(1, 0, 0), .20, .06); b.ell('neck', [0, .84, 1.06], [.052, .330, .260], .04)
# crown of cones over the snout and brow, big scale on the jowl
CO = [(0, .125, .330, .055), (.062, .120, .300, .045), (0, .165, .235, .075), (.080, .160, .200, .060), (.145, .165, .120, .055), (0, .195, .130, .095), (.080, .200, .080, .075)]
K.pal('cone', ['#8a5a62', '#d8a49c', '#f6dccb', '#fff0dc'], rough=.8)
K.freeze(); F = FireA(K); F.eyes(glow=.7, calm=.15)
for x, y, z, L_ in CO: p, n = K.hit(h(x * .3, 0, z * .6), V(x * .7, y, z * .4), .6); n = unit(n + V(0, .5, -.15)); K.blade([p - n * .02, p + n * L_ * H * .45, p + n * L_ * H * 1.05 + V(0, 0, -.008)], np.array([.050, .036, .003]) * H, (0, 0, 1), .95, 'head', 'cone', n_=6, k0=.02, grow=False)
for z0, y0 in ((-.02, -.08), (.10, -.12), (-.10, .02)): p, n = K.hit(h(0, y0, z0), V(1, 0, 0), .6); b.ell('head', p, V(.022, .055, .055) * H * (1.25 if z0 == -.02 else .8), .010)
K.pal('claw', ['#241c22', '#6a4a4a', '#e8b89c'], rough=.5); K.claw(1.6)
# ================= the crest: black spears of glass, fire between them
def spear(p, t, x, P, N): c = ramp(['#ff7a1c', '#5a1c22', '#201822', '#2c2230', '#8a5a5c'], t); ho = smooth(.24, .0, t); ed = smooth(.75, 1., x) * smooth(.9, .3, t); c = mix(c, X_('#ff7a24'), ed * .6); return c, 0 * t, np.full(len(t), .5), X_('#ff6a14') * (ho * .8 + ed * .4)[:, None]
F.fn('spear', spear); RG = np.random.default_rng(6); hi = lambda s_: np.interp(s_, [0, .25, .7, 1.2, 1.9, 2.8, 4.2], [.75, 1.35, 1.60, 1.25, .80, .46, .10])
k = 0; s_ = .02
while s_ < CS[-1] - .25:
    i = int(np.searchsorted(CS, s_)); i = min(i, 88); T = CT[i]; u = unit(V(0, 1, 0) - T * T[1]) if abs(T[1]) < .9 else V(0, 0, -1); u = u if u[1] > 0 or i < 8 else -u; p, n = K.hit(CL[i], u, .7); L_ = hi(s_) * RG.uniform(.85, 1.12); d = unit(u + T * .55); w = .11 * L_ + .012
    if k % 2 == 0: K.leaf(p - u * .03, d, V(1, 0, 0), L_ * .50, w, 'spear', bat(CL[i][2]), 'blade', bend=0., side=-.18, fold=0., mirror=False, thick=w * .28, m=7)
    else: F.lick(p - u * .02, d, L_, .044 + .070 * L_, bat(CL[i][2]), .08, .5, phase=k * 1.7)
    s_ += .060 + .045 * hi(s_); k += 1
p, n = K.hit(h(0, .06, -.10), V(0, 1, -.1), .4); K.leaf(p - n * .02, V(0, 1, -.5), V(1, 0, 0), .15, .040, 'spear', 'head', 'blade', side=-.18, fold=0., mirror=False, thick=.014, m=7); F.lick(p + V(0, -.02, -.06), V(0, 1, -.7), .19, .05, 'head', .1, .4)
# ================= one small lizard of ember climbs to the crest
def emb(p, t, x, P, N): c = ramp(['#ffe9a0', '#ffb63a', '#ff7a1c', '#e2420c'], t); return c, 0 * t, np.full(len(t), .7), c * .75
F.fn('emb', emb)
for z, a, r9 in ((.14, 24, .15),):
    j = int(np.argmin(np.abs(CL[8:60, 2] - z))) + 8; T = CT[j]; u = unit(V(0, 1, 0) - T * T[1]); a = np.radians(a); p, n = K.hit(CL[j], u * np.cos(a) + V(np.sin(a), 0, 0), .8); up = unit(V(0, 1, 0) - n * n[1] - V(0, 0, .5)); up = unit(up - n * (up @ n)); q = np.cross(n, up); up = unit(up + q * r9); q = np.cross(n, up); o = p + n * .012; l = .10; bn = bat(z)
    K.hard2([o + up * l * .55, o + up * l * .42, o + up * l * .26, o, o - up * l * .28, o - up * l * .60 + q * l * .12, o - up * l * 1.05 - q * l * .12], np.array([.05, .13, .085, .15, .11, .05, .01]) * l, 'emb', bn, False, flat=.6, n=14, seg=7, up=tuple(q))
    for f_, sg in ((.16, 1), (.16, -1), (-.22, 1), (-.22, -1)): r_ = o + up * l * f_; K.hard2([r_, r_ + q * sg * l * .24 + up * l * .06, r_ + q * sg * l * .30 + up * l * .20], np.array([.05, .042, .012]) * l, 'emb', bn, False, n=5, seg=5)
# ================= paint: terraces of crust, heat between them
TREE = cKDTree(CL)
def along(P): d, j = TREE.query(P); f = ((P - CL[j]) * CT[j]).sum(1); return CS[j] + f, d / np.maximum(CR[j], 1e-3), j
def ringmask(P, w=.11):
    s_, dd, j = along(P); wob = .16 * (noise3(P, 4.5, 3) - .5) + .05 * (noise3(P, 17., 2) - .5); u = np.clip((s_ + wob + .02) / .215, 0, 99); f = np.abs((u % 1) - .5) * 2; return f, u, dd, s_
def trunk(A, q): return smooth(1.75, 1.35, along(A * V(1, 1, 1))[1]) * smooth(.30, .42, np.linalg.norm(q * V(1, 1, .9), axis=1))
def terrace(A, N, q, P): f, u, dd, s_ = ringmask(P); return smooth(.10, .70, f) * trunk(A, q) * .75, mix(X_('#2c2430'), X_('#0f0a12'), smooth(.6, .9, f)), 0.
def heat(A, N, q, P):
    f, u, dd, s_ = ringmask(P); br = .55 + .45 * np.cos(u * 6.283 / 4.); l, i, ed = cracks(P, .055, 12, .4, .05); m = smooth(.72, .84, f - .50 * (i - .30) - .22 * smooth(.22, .0, ed) + .04) * trunk(A, q) * smooth(.62, .80, np.linalg.norm(q * V(1, 1, .8), axis=1)); return m, ramp(['#ff5a14', '#ff9a2c', '#ffe08a'], smooth(.70, 1., f)), (.55 + .45 * br) * lerp(1.15, .40, np.clip(s_ / CS[-1], 0, 1))
def crust(A, N, q, P): l, i, ed = cracks(P, .060, 7, .55, .05); return smooth(.07, .0, ed) * .85, '#120c14', 0.
def finec(A, N, q, P): l, i, ed = cracks(P, .024, 7, .6, .05); return smooth(.10, .0, ed) * .40, '#1a131c', 0.
def rose(A, N, q, P): return np.clip(smooth(-.1, .9, N[:, 1] + .9 * (noise3(P, 6., 4) - .5)) * .75, 0, 1), '#b4807e', 0.
def hot(A, N, q, P): l, i, ed = cracks(P, .15, 9, .5, .05); return smooth(.075, .02, ed) * np.clip(smooth(.45, .08, P[:, 1]) + smooth(.25, .9, -N[:, 1]), 0, 1) * smooth(.45, .6, noise3(P, 3., 2)), '#ff6a1c', .8
DT = V(0, 1.17, .88)
def dewl(A, N, q, P):      # the sail of skin under the chin: heat shines through it, darker towards the throat
    r = np.linalg.norm((P - DT)[:, 1:], axis=1); on = smooth(.11, .08, np.abs(P[:, 0])) * smooth(.86, .93, P[:, 2]) * (q[:, 1] < -.16); return on, ramp(['#4a1624', '#a02c1c', '#ff7a24', '#ffc458'], np.clip(r / .56 + .25 * (noise3(P, 9., 3) - .5), 0, 1)), .10 + .50 * smooth(.14, .34, r)
def dring(A, N, q, P):      # its long bones fan out from the throat
    d = P - DT; r = np.linalg.norm(d[:, 1:], axis=1); a = np.degrees(np.arctan2(d[:, 2], -d[:, 1])); f = np.abs(((a + 6 * np.sin(r * 9)) / 15.) % 1 - .5) * 2; on = smooth(.11, .08, np.abs(P[:, 0])) * smooth(.86, .93, P[:, 2]) * (q[:, 1] < -.16); return on * smooth(.72, .90, f) * smooth(.04, .10, r) * smooth(.66, .54, r) * .8, '#4a1624', 0.
def face(A, N, q, P): return smooth(.52, .36, np.linalg.norm(q, axis=1)) * smooth(-.5, .6, N[:, 1] + .4) * .55, '#c08c88', 0.
K.coat('#4a3a48', '#3a2e3c', '#2a2029', tex='rock', size=.035, relief=1., rough=.88, tone=.22, gap=.35, bellyw=.5, mouthc='#5a1420', mouthglow=.3, marks=[
    rose, face, crust, finec, terrace, hot, heat, dewl, dring, K.m_head('#2a1f2a', (.19, .055, .19), (.10, .065, .11), .4), K.m_line('#ff8a3c', [(.225, .0, .20), (.255, -.05, .12), (.262, -.10, .02)], .010, .7, head=True)])
K.pose = dict(root=[0, 0, 0], hips=[0, -.10, 0], spine=[0, .08, 0], chest=[-.03, .08, 0], neck=[-.02, .12, 0], head=[.10, .16, .05], tail0=[0, -.20, 0], tail1=[0, -.34, 0], tail2=[0, -.40, 0], tail3=[0, -.40, 0], tail4=[0, -.36, 0], tail5=[0, -.30, 0], faaR=[0, .06, 0], baaL=[0, .1, 0])
from wonder import wonder
wonder(K, flow=[('fire', .3)], shed=[('fire', .85)], into='embers', trace='embers', power=tuple(DW + V(0, 0, .14)), reach=.36)
from solid import solid; solid(K)
F.save(tris=52000)
