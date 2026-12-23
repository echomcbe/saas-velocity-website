"""FIRE, end-game form. PYRAXIS, the furnace dragon. A towering four-legged dragon in overlapping obsidian plates with fire burning in the
seams, a crown of ringed ivory horns, a mane of living flame and two gigantic wings that each carry a burning eye. Proud, regal, hot-tempered.
Power: the open throat, white-orange fire gathers there and lights jaw and chest, thin flames run along horns and back, the ground cracks and glows under his claws, Crater Breath."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from hero import *
out, tex = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 2048
GLOW = '#4f86c6'
S, L = 1.22, .56; K = Hero('fire'); b = K.b
NK = [(0, 1.22, .54), (0, 1.54, .86), (0, 1.86, .94)]
K.body(S=S, L=L, H=1.10, limb=1.80, wide=1.50, deep=1.26, waist=1.30, paw=2.0, toes=3, neck=NK, head=(0, 2.04, 1.08), nr=(.280, .200, .155),
       tail=[(0, 1.12, -.82), (0, .98, -1.20), (0, .72, -1.72), (0, .56, -2.30), (0, .66, -2.86), (0, 1.02, -3.24)], tr=(.185, .160, .125, .092, .060, .022)); h = K.h
c, e = K._c, K._e; H = K.H
# ---- head: a long wedge with hard planes, hollow cheeks and a hooked upper lip
e('head', (0, .015, -.03), (.158, .145, .225), .06); e('head', (0, .070, .14), (.098, .066, .170), .07); c('head', (0, .040, .16), (0, -.022, .560), .076, .029, .08); e('head', (.030, -.050, .390), (.040, .036, .195), .035); e('head', (.022, -.008, .565), (.018, .018, .040), .018)
e('head', (0, -.055, .575), (.026, .030, .026), .02); c('head', (.092, -.062, .230), (.150, -.040, .020), .020, .038, .04); e('head', (.108, -.085, .010), (.058, .080, .120), .05)
e('jaw', (0, -.130, .120), (.084, .048, .160), .05); c('jaw', (0, -.128, .16), (0, -.112, .515), .050, .032, .04); e('jaw', (0, -.128, .500), (.032, .034, .034), .02)
b.cut('jaw', h(0, -.092, .440), np.array([.20, .0085, .235]) * H, .010 * H, rot(3)); b.cut('head', h(.032, .008, .590), np.array([.012, .010, .024]) * H, .008 * H, rot(0, -28)); K.nz = .60
K.my = lambda P: K.hc[1] - .092 * H - np.tan(np.radians(3)) * (P[:, 2] - K.hc[2] - .44 * H)
b.cut('head', h(.158, .042, .290), np.array([.066, .046, .085]) * H, .022 * H)
EYE = [(-1.05, -.30), (-.55, .02), (.05, .22), (.70, .40), (1.15, .58), (.95, .10), (.40, -.26), (-.25, -.40), (-.75, -.42)]
K.decal((.116, .034, .225), (.60, .06, .80), .092, EYE, tilt=10, lid=.014, paint=dict(top='#ff6a00', low='#ffe45c', pupil='#1a0503', lash='#120405', slit=.24, tall=.86, iris=(.10, .02, .62), glow=1.))
A_, E_, W_ = V(.20, 1.40, .28), V(.86, 1.98, -.08), V(1.42, 2.78, .10)
for q, s_ in ((-1, 'L'), (1, 'R')): m = V(q, 1, 1); b.bone('wa' + s_, 'chest', A_ * m); b.bone('wb' + s_, 'wa' + s_, E_ * m); b.bone('wc' + s_, 'wb' + s_, W_ * m)
b.bone('perch', 'root', V(0, 0, -.45)); [b.bone(f'orb{i}', 'root', V(*q)) for i, q in enumerate(((1.0, .9, .5), (-.9, 1.1, .3), (.7, 1.5, -1.1), (-1.0, .8, -1.2)))]
b.ell('chest', A_ + V(-.02, -.06, 0), [.120, .150, .190], .08, rot(0, 0, -30)); b.cap('waR', A_, lerp(A_, E_, .42), .098, .078, .07)
K.freeze()
# tint: 1 mane flame, 2 tail flame, 3 back spine, 4 head blade, 5 armour plate, 6 nose plate
def blade(pts, rad, nrm, flat, bone, tint, n_=9, k0=.010):
    C = catmull(pts, n_); R = np.interp(np.linspace(0, 1, n_), np.linspace(0, 1, len(rad)), rad); nrm = unit(V(*nrm))
    for q in range(n_ - 1): T = unit(C[q + 1] - C[q]); b.slab(bone, C[q], C[q + 1], R[q], R[q + 1], unit(nrm - T * np.dot(nrm, T)), flat, k0 if q == 0 else .001, 1, 1)
    K.locks.append((catmull(C, 26), np.interp(np.linspace(0, 1, 26), np.linspace(0, 1, n_), R), unit(np.cross(C[-1] - C[0], nrm)), tint))
hb = lambda pts, rad, nrm, flat, tint=4.: blade([h(*q) for q in pts], np.array(rad) * H, nrm, flat, 'head', tint)
hb([(.022, .072, .375), (.090, .118, .235), (.165, .158, .080), (.250, .235, -.170)], [.016, .030, .036, .002], (-.25, 1, .35), .85)
hb([(.016, .098, .300), (.062, .150, .120), (.112, .225, -.080)], [.014, .026, .002], (-.35, 1, .3), .8)
for y, L_, dy, w_ in ((.020, .30, .42, .040), (-.045, .40, .12, .050), (-.110, .34, -.16, .048), (-.150, .23, -.46, .038)):
    p, n = K.hit(h(.03, y, -.02), V(1, 0, -.15)); d = unit(V(.62, dy, -1.)); q = L_ * H * 1.25; blade([p + V(-.03, 0, .05), p + d * q * .32 + n * .035, p + d * q * .70 + n * .030 + V(0, dy * .02, 0), p + d * q + n * .055 + V(0, dy * .10, 0)], np.array([.044, .046, .026, .001]) * H, n, .42, 'head', 4.)
for z, L_, w_ in ((.215, .15, .036), (.320, .13, .030), (.415, .11, .024)): p, n = K.hit(h(0, .0, z), V(0, 1, 0), .3); K.lock(p, V(0, .22, -1.), n, L_ * H, w_ * H, 'head', .06, .16, flat=.45, tint=6.)
for z, L_ in ((.10, .13), (.22, .11), (.33, .09)): p, n = K.hit(h(0, -.12, z), V(0, -1, 0), .3); K.lock(p, V(0, -.75, -.8), n, L_ * H, .030 * H, 'jaw', .10, .10, flat=.4, tint=4.)
# ---- armour: overlapping leaf-shaped plates that follow the muscles
def plate(p, d, n, L_, w, bone, lift=.10): K.lock(p, d, n, L_, w, bone, lift, .07, flat=.24, tint=5.)
ax = catmull([V(0, 1.30, .40), V(0, 1.54, .78), V(0, 1.84, .92), V(0, 2.00, .97)], 60)
def frame(C, t): j = int(np.clip(t, 0, 1) * (len(C) - 1)); T = unit(C[min(len(C) - 1, j + 1)] - C[max(0, j - 1)]); u = unit(np.cross(T, V(1, 0, 0))); return C[j], T, (u if u[1] > 0 or u[2] < -.7 else -u)
def aim(C, t, a, far=.6): o, T, u = frame(C, t); n = u * np.cos(a) + V(np.sin(a), 0, 0); p, sn = K.hit(o, n, far); return p, T, sn
for i in range(8):
    t = .10 + i * .105
    for a in (1.38, 1.92): p, T, n = aim(ax, t + (.05 if a > 1.6 else 0), a); plate(p, -T + V(.05, -.10, -.35 if a < 1.6 else -.1), n, .29 - .012 * i, .094 - .005 * i, 'chest' if t < .28 else 'neck')
def rows(o, d, spots, bone, flow):
    for y, z, L_, w_ in spots: p, n = K.hit(V(o, y, z), d); plate(p, V(*flow), n, L_, w_, bone, .12)
rows(.10, V(1, .15, 0), [(1.26, .60, .30, .105), (1.24, .40, .30, .105), (1.10, .70, .28, .100), (1.09, .51, .32, .112), (1.07, .32, .28, .100), (.94, .62, .27, .092), (.93, .45, .26, .090)], 'chest', (.12, -.80, -.55))
rows(.10, V(1, .1, 0), [(1.16, -.44, .30, .105), (1.14, -.66, .30, .105), (1.00, -.36, .28, .100), (.99, -.56, .32, .112), (.96, -.76, .27, .095), (.84, -.44, .26, .090), (.82, -.62, .25, .088)], 'baR', (.10, -.80, -.45))
fr, bk = K.fr, K.bk
for bone, a, c_, k in (('fbR', fr[1], fr[2], 1.), ('bbR', bk[1], bk[2], .9)):
    for t in (.02, .30, .58): o = lerp(a, c_, t); p, n = K.hit(o, V(.25, 0, 1), .3); plate(p, V(.05, -1, .10), n, .20 * k, .072 * k, bone, .10)
    for t, L_ in ((.10, .24), (.45, .17)): o = lerp(a, c_, t); p, n = K.hit(o, V(.3, 0, -1), .3); K.lock(p, V(.18, .45, -1.), n, L_ * k, .048 * k, bone, .12, .16, flat=.36, tint=3.)
tl = catmull(K.tail, 80)
for i in range(8):
    t = .02 + i * .070; j = int(t * 79)
    for a in (.95, 1.65): o = tl[j]; T = unit(tl[j + 1] - tl[max(0, j - 1)]); u = unit(np.cross(T, V(1, 0, 0))); u = u if u[1] > 0 else -u; p, n = K.hit(o, u * np.cos(a) + V(np.sin(a), 0, 0), .4); plate(p, T, n, .26 - .016 * i, .088 - .006 * i, 'hips' if t < .06 else f'tail{min(4, int(t * 5))}')
# ---- the mane and the torch: slim tongues in three lengths
def tongue(p, d, n, L_, w, bone, tint=1., lift=.10, tip=.16, curl=0.): K.lock(p, d, n, L_, w, bone, lift, tip, -.14, curl, .40, tint)
for i in range(9):
    t = .10 + i * .098
    for a, k in ((0., 1.), (.42, .80), (.88, .62)):
        p, T, n = aim(ax, t + (.045 if a == .42 else 0), a); p[0] = p[0] if a else 0.; g = (1.12, .66, .88)[(i + int(a * 3)) % 3]; tongue(p, V(np.sin(a) * .42, .42, -1.), n, (.78 - .26 * abs(t - .5)) * k * g, .072 * k ** .5, 'chest' if t < .28 else 'neck', 1., .12, .20, (.9, -.9)[i % 2])
for x, y, z, L_ in ((0, .10, -.14, .62), (.055, .09, -.16, .50), (.02, .06, -.22, .56)): p, n = K.hit(h(x, .0, z), V(0, 1, -.35), .4); p[0] = p[0] if x else 0; tongue(p, V(x * 4, .62, -1.), n, L_, .062, 'head', 1., .10, .24, .8)
for i in range(5):
    for j in range(5):
        t = .66 + i * .075; o = tl[int(t * 79)]; T = unit(tl[min(79, int(t * 79) + 1)] - tl[int(t * 79) - 1]); u = unit(np.cross(T, V(1, 0, 0))); a = np.pi * (j + .5 * (i % 2)) / 4.5; n = u * np.cos(a) + V(np.sin(a), 0, 0); p, sn = K.hit(o, n, .3); p[0] = 0 if a < .05 else p[0]; tongue(p, T + V(0, .26, 0), sn, (.34 + .15 * i) * (1. if j % 2 else .72), .054 + .004 * i, f'tail{min(4, int(t * 5))}', 2., .18, .14, (.9, -.9)[j % 2])
# ---- back spines: obsidian blades with burning tips
sp = catmull([V(0, 1.30, .10), V(0, 1.22, -.40), V(0, 1.14, -.82), V(0, .98, -1.22), V(0, .74, -1.70), V(0, .60, -2.10)], 60)
for i in range(12):
    j = int(i / 11 * 59); T = unit(sp[min(59, j + 1)] - sp[max(0, j - 1)]); u = unit(np.cross(T, V(1, 0, 0))); u = u if u[1] > 0 else -u; p, sn = K.hit(sp[j], u, .5); k = np.interp(i, [0, 2, 5, 11], [1.0, 1.45, 1.25, .45]); bn = 'chest' if i < 2 else 'spine' if i < 4 else 'hips' if i < 5 else 'tail0' if i < 7 else 'tail1' if i < 10 else 'tail2'; d = unit(u * 1.0 - V(0, 0, 1) * .75)
    blade([p - u * .05, p + d * .10 * k + u * .05 * k, p + d * .22 * k + u * .04 * k, p + d * .36 * k - V(0, 0, .06 * k)], np.array([.085, .078, .048, .002]) * k, (1, 0, 0), .22, bn, 3.)
# ---- ringed ivory crown
horn = lambda pts, r, rn, rg=.055: K.hard([h(*q) for q in pts], np.array(r) * H, 1, 'head', n=64, seg=16, up=(1, 0, 0), ridge=rg, rn=rn)
horn([(.080, .070, .00), (.130, .215, -.14), (.225, .345, -.38), (.275, .560, -.66), (.225, .860, -.86), (.150, 1.08, -.92)], (.042, .060, .054, .040, .022, .002), 19, .028); horn([(.115, .030, -.05), (.245, .090, -.20), (.385, .130, -.42), (.450, .270, -.66), (.430, .420, -.78)], (.032, .042, .034, .018, .002), 13, .028); horn([(.050, .105, .10), (.066, .205, -.02), (.080, .320, -.20)], (.018, .022, .002), 6)
def tooth(z, L_, k, y=-.075, up=-1, bone='head'): p, n = K.hit(h(0, y, z), V(1, 0, 0), .3); K.hard([p - n * .013 - V(0, up * .014, 0), p - n * .003 + V(0, up * L_ * .25, 0), p - n * .003 + V(0, up * L_ * .65, 0), p - n * .006 + V(0, up * L_, 0)], np.array([.012, .012, .007, .0008]) * k, 2, bone, n=10, seg=9, up=(0, 0, 1))
for z, L_, k in ((.545, .034, .7), (.500, .066, 1.05), (.450, .030, .7), (.405, .034, .7), (.360, .030, .7), (.310, .046, .85), (.265, .026, .6)): tooth(z, L_, k)
for z, L_, k in ((.475, .052, .9), (.425, .026, .65), (.380, .028, .65), (.335, .034, .7), (.290, .024, .6)): tooth(z, L_, k, -.118, 1, 'jaw')
K.claw(1.6, 1)
v_, f_, s_ = sweep([h(0, -.120, .18), h(0, -.112, .32), h(0, -.104, .44), h(0, -.112, .500)], np.array([.040, .044, .032, .002]) * H, n=18, seg=12, up=(1, 0, 0)); K.parts.append(((v_, f_, s_), 9, 'jaw', False))
# ---- wings: heavy arm with thorns, long fingers, veined membrane
arm = lambda P, r, bn: K.hard(P, r, 5, bn, n=40, seg=14, up=(0, 0, 1))
arm([A_ + V(.06, .02, 0), lerp(A_, E_, .5) + V(-.02, .05, .02), E_], [.082, .092, .070, .064], 'waR'); arm([E_, lerp(E_, W_, .4) + V(.03, -.02, .02), W_], [.066, .072, .048, .052], 'wbR')
F = [[W_, V(2.05, 3.42, .06), V(2.72, 3.60, -.20), V(3.26, 3.40, -.52)], [W_, V(2.20, 2.98, -.14), V(2.86, 2.74, -.52), V(3.28, 2.24, -.90)], [W_, V(2.02, 2.52, -.32), V(2.46, 2.00, -.78), V(2.66, 1.42, -1.12)], [W_, V(1.70, 2.20, -.42), V(1.88, 1.62, -.88), V(1.90, 1.10, -1.18)]]
for f in F: arm(f, [.048, .034, .027, .016, .003], 'wcR')
thorn = lambda p, d, L_, r, bn: K.hard([p - V(*d) * .02, p + V(*d) * L_ * .45, p + V(*d) * L_ + V(.10, .02, 0) * L_], [r, r * .8, .002], 1, bn, n=14, seg=11, up=(0, 0, 1))
thorn(W_, (-.30, .95, .15), .34, .040, 'wcR'); thorn(W_ + V(-.03, -.03, .02), (-.80, .55, .25), .22, .030, 'wcR')
for t, L_ in ((.10, .20), (.34, .16), (.58, .13)): thorn(lerp(E_, W_, t) + V(-.02, .02, .02), (-.85, .50, .15), L_, .030, 'wbR')
C = catmull(F[0], 60)
for q in range(9): j = 5 + q * 6; T = unit(C[j + 1] - C[j]); K.flame(C[j] - V(0, .015, 0), T * .75 + V(-.10, .55, -.20), [.30, .44, .34, .52, .38, .50, .34, .40, .26][q], .062 - .003 * q, 'wcR', curl=(0, .45, 0))
for f in F[1:2]: C = catmull(f, 40); thorn(C[14], (-.35, .93, .1) if f is F[0] else (.2, .7, .68), .11, .022, 'wcR')
for q, L_ in enumerate((.62, .50, .38)): K.flame(E_ + V(-.01, .00, -.02 - q * .03), (-.30 + q * .22, .55 - q * .30, -.75), L_, .075, 'wbR', curl=(0, .5, 0))
el = [E_, V(1.02, 1.62, -.44), V(1.10, 1.22, -.86), V(1.04, .92, -1.12)]; fl = [A_ + V(.02, -.02, -.05), V(.24, 1.30, -.12), V(.22, 1.20, -.46), V(.16, 1.14, -.78)]
K.sheet(F + [el, fl], ['wcR'] * 4 + ['wbR', 'chest'], .05, .20, 0, 26, 9, (0, 0, -1), .985)
# ---- his power. The fire gathers in the throat: see mouth_fire below
def blob(c, r, sq, kind, bone, mirror=False, n=9, m=14): a, q = np.linspace(-np.pi / 2, np.pi / 2, n), np.arange(m) / m * 2 * np.pi; v = np.stack([np.outer(np.cos(a), np.cos(q)), np.outer(np.sin(a), np.ones(m)), np.outer(np.cos(a), np.sin(q))], 2).reshape(-1, 3); f = np.array([x for i in range(n - 1) for j in range(m) for k in [(j + 1) % m] for x in ([i * m + j, (i + 1) * m + j, i * m + k], [i * m + k, (i + 1) * m + j, (i + 1) * m + k])]); K.parts.append(((v * V(*sq) * r + c, f, np.clip(.30 - .30 * v[:, 2], 0, 1)), kind, bone, mirror))
HN = [[(.080, .070, .00), (.130, .215, -.14), (.225, .345, -.38), (.275, .560, -.66), (.225, .860, -.86), (.150, 1.08, -.92)], [(.115, .030, -.05), (.245, .090, -.20), (.385, .130, -.42), (.450, .270, -.66), (.430, .420, -.78)]]
for pts, r_, js in ((HN[0], .046, (9, 15, 21, 27, 33, 39, 45, 51)), (HN[1], .034, (14, 23, 32, 41, 50))):      # thin flames that run up the back of the horns
    C = catmull([h(*q) for q in pts], 60)
    for n_, j in enumerate(js): T = unit(C[j + 1] - C[j]); bk_ = unit(V(0, .35, -1) - T * np.dot(V(0, .35, -1), T)); k = (1 - j / 75); K.flame(C[j] + bk_ * r_ * H * k * .80, T * .9 + bk_ * .42, (.20, .145, .175)[n_ % 3] * (.7 + .5 * k), .017 + .010 * k, 'head', curl=(0, .5, -.12))
for i in range(11):                                              # and along the back, between the blades
    j = int((i + .5) / 11 * 58); T = unit(sp[j + 1] - sp[max(0, j - 1)]); u = unit(np.cross(T, V(1, 0, 0))); u = u if u[1] > 0 else -u; bn = 'chest' if i < 2 else 'spine' if i < 4 else 'hips' if i < 5 else 'tail0' if i < 7 else 'tail1' if i < 10 else 'tail2'
    for sg in (0, 1): a = .30 * sg; n_ = u * np.cos(a) + V(np.sin(a), 0, 0); q, sn = K.hit(sp[j], n_, .5); q[0] = q[0] if sg else 0.; K.flame(q - n_ * .02, n_ * .8 - T * -.15 + V(0, .25, -.75), (.34 - .012 * i) * (.70 if sg else 1.) * (1 if i % 2 else .8), .034 - .0012 * i, bn, curl=(0, .5, 0), mirror=bool(sg))
ER_ = np.random.default_rng(17)
for i in range(34): q = V(*[(1.0, .9, .5), (-.9, 1.1, .3), (.7, 1.5, -1.1), (-1.0, .8, -1.2)][i % 4]) + ER_.uniform(-1, 1, 3) * V(.55, .75, .55) * (1, .7)[i % 2]; blob(q, ER_.uniform(.008, .019), (1, 2.0, 1), 4, f'orb{i % 4}', n=3, m=4)
GC, GR = V(0, 0, -.40), 1.12
# ---- paint
X = hexc; COAL, EMB, WINE, CRIM, GOLD, AMB, ORG, YEL, RED, IVO, INK = X('#3a222b'), X('#1c1118'), X('#7a1b22'), X('#b3262a'), X('#f6b04a'), X('#b9551c'), X('#ff6408'), X('#ffd042'), X('#c21a08'), X('#f3e7cf'), X('#0d0609')
def unit3(a): return a / (np.linalg.norm(a, axis=1, keepdims=True) + 1e-9)
def fire(t): g = mix(X('#ffe27a'), YEL, smooth(.0, .15, t)); g = mix(g, ORG, smooth(.10, .50, t)); g = mix(g, RED, smooth(.55, .92, t)); return mix(g, X('#6a0d10'), smooth(.88, 1., t) * .7) * .84
def ssize(p): r = np.abs(p[:, 0]); s = np.interp(p[:, 1], [.10, .45, .85, 1.5, 1.9], [.030, .042, .066, .056, .040]); s = np.where(p[:, 2] > 1.02, np.where(p[:, 1] > 1.7, .024, s), s); return np.where(p[:, 2] < -1.0, np.interp(-p[:, 2], [1., 2.4], [.060, .036]), s)
def sflow(p, n): d = np.zeros_like(p); d[:, 1] = -.55; d[:, 2] = -1.; low = p[:, 1] < .75; d[low] = V(0, -1, -.2); d[p[:, 2] > 1.1] = V(0, .1, -1); return d
def skin_paint(P, N):
    q = K.hp(P); x, y, z = np.abs(q[:, 0]), q[:, 1], q[:, 2]; m = K.furmap(P); t, f, T = m['t'], m['on'], m['tint']; bare = 1 - f; hd = (z > -.12) & (y > -.35)
    # belly: pale gold plates, fire in the seams, hottest over the heart
    body = (P[:, 2] > -.95) & (P[:, 2] < 1.4) & (z < .02); front = P[:, 2] > .52; wd = np.interp(P[:, 1], [.62, .86, 1.05, 1.25, 1.6, 1.9], [.02, .13, .17, .165, .125, .10]); axz = np.interp(P[:, 1], [1.1, 1.22, 1.54, 1.86, 2.0], [.45, .54, .86, .94, 1.0]); legs = smooth(.21, .17, np.abs(P[:, 0])) * smooth(.62, .74, P[:, 1])
    bl = np.where(front, smooth(wd + .006, wd - .006, np.abs(P[:, 0])) * smooth(-.02, .02, P[:, 2] - axz), smooth(.50, .56, -N[:, 1]) * legs) * body * bare; a_ = np.where(P[:, 1] > 1.12, P[:, 1] * 1.05, 1.18 + (P[:, 2] - .60) * .55) + np.abs(P[:, 0]) * .28; w = a_ / .092; fr_ = w - np.floor(w)
    # scales over everything that is not belly, blade or flame
    rl, rn, ed = plates(K, P, N, ssize, lambda p, n: np.ones(len(p)), sflow, .085, 1.2, .12); sc = bare * (1 - bl); hot = np.clip(smooth(.42, .06, P[:, 1]) + .8 * np.exp(-((np.abs(P[:, 0]) - .1) ** 2 + (P[:, 1] - 1.02) ** 2 + (P[:, 2] - .72) ** 2) / .10) + .7 * smooth(-1.4, -2.2, P[:, 2]), 0, 1) * ~hd
    up = smooth(-.1, .9, N[:, 1]); c = mix(COAL, WINE, np.clip(up * .55 + (rn - .5) * .55, 0, 1)); c = mix(c, CRIM, smooth(.75, 1., rn) * up * .35); c = c * (1 - .55 * ed)[:, None]; hm = rl * sc; sg = ed ** 2 * hot * sc
    c = mix(c, ORG, sg * .85); em = ORG * (sg * .55)[:, None]
    gd = mix(AMB, GOLD, smooth(.04, .55, fr_)); heart = np.exp(-((P[:, 1] - 1.10) / .28) ** 2) * front; sm = smooth(.13, .02, fr_); gd = mix(gd, X('#ff6a12'), heart * .62); gd = mix(gd, mix(X('#8a3a14'), ORG, .35 + .65 * heart), sm); c = mix(c, gd, bl); hm = hm + bl * .014 * smooth(0, .16, fr_) * (1 - fr_ * .6); em = em + ORG * (bl * sm * (.22 + .75 * heart))[:, None] + ORG * (bl * heart * .16)[:, None]
    # head: burning mouth, golden jaw line, ember nostrils, dark eye socket
    dy = (P[:, 1] - K.my(P)) / H; jw = smooth(-.004, .004, -.100 - y + .02 * smooth(.3, .6, z)) * (z > .06) * smooth(.30, .50, -N[:, 1]) * bare; c = mix(c, WINE, jw); mo = smooth(.020, .013, np.abs(dy + .000)) * smooth(.35, .7, np.abs(N[:, 1])) * (z > .10) * (x < .20) * bare; deep = smooth(.066, .044, x); lv = mix(X('#4a0a0c'), mix(X('#8a120a'), X('#ff8a1a'), smooth(.52, .20, z)), deep); c = mix(c, lv, mo); em = em + lv * (mo * deep * smooth(.60, .20, z) * .9)[:, None]
    ns = globals().get('NOSTRIL', 1.) * smooth(.017, .009, np.linalg.norm((np.c_[x, y, z] - V(.032, .008, .592)) * V(1, 1, .6), axis=1)); c = mix(c, X('#2a0806'), ns); em = em + X('#c22a04') * (ns * .35)[:, None]; so = smooth(1.5, .9, np.sqrt(((x - .118) / .075) ** 2 + ((y - .036) / .052) ** 2 + ((z - .225) / .085) ** 2)) * bare; c = c * (1 - .55 * so)[:, None]
    # blades: black body, crimson root, thin burning rim
    sx = np.abs(m['x']); rim = smooth(.72, .98, sx) * smooth(.12, .35, t); pl = mix(WINE * 1.15, COAL, smooth(.0, .45, t)); pl = mix(pl, EMB, smooth(.45, .95, t) * .7); ln = np.exp(-(sx / .10) ** 2) * smooth(.95, .3, t); pl = mix(pl, CRIM, ln * .45); gr = .5 + .5 * np.sin(t * 46 - sx * 7); pl = pl * (.90 + .16 * gr)[:, None]
    pe = mix(pl, ORG, np.maximum(rim, smooth(.86, 1., t)) * .80); hb_ = mix(mix(COAL, CRIM * .9, smooth(.0, .5, t)), YEL, smooth(.80, 1., t) * .9); hb_ = mix(hb_, CRIM, ln * .5) * (.92 + .12 * gr)[:, None]; bs = mix(mix(EMB, WINE, smooth(0, .4, t)), ORG, smooth(.45, .95, t)); bs = mix(bs, YEL, smooth(.85, 1., t)); np_ = mix(COAL, CRIM * .85, smooth(.1, .9, t)) * (.92 + .12 * gr)[:, None]
    g = fire(np.clip(t + .16 * (sx - .4) + .05 * np.sin(m['id'] * 2.1), 0, 1)); k_ = lambda v: (T == v)[:, None]; g = np.where(k_(5), pe, np.where(k_(4), hb_, np.where(k_(3), bs, np.where(k_(6), np_, g)))); so_ = T > 2; g = g * (1 - .50 * m['crease'] * so_)[:, None]; c = mix(c, g, f)
    hm = hm + f * np.where(so_, .0016 * gr + .0030 * np.exp(-(sx / .16) ** 2), .0022 * np.sin(sx * 7 + t * 5)); ge = np.where(T == 5, np.maximum(rim, smooth(.86, 1., t)) * .42, np.where(T == 3, smooth(.45, 1., t) * .55, np.where(T == 4, smooth(.80, 1., t) * .4, 0.))); fl_ = f * (T < 3); em = em * (1 - f)[:, None] + g * (fl_ * lerp(.42, .30, smooth(0, .9, t)))[:, None] + ORG * (f * ge)[:, None]
    lp = np.exp(-(np.linalg.norm((P - V(0, 1.80, 1.12)) / V(.30, .42, .36), axis=1)) ** 2) * smooth(-.1, .7, N[:, 2]) * (P[:, 1] < 2.02) * (P[:, 1] < K.my(P) - .02); jl = smooth(.42, .10, np.linalg.norm(np.c_[x, y, z] - V(0, -.11, .26), axis=1)) * smooth(-.02, -.06, dy) * smooth(.1, .8, N[:, 1] + .4) * hd; em = em + (c * .6 + .10 * X('#ff9a3c')) * X('#ffb060') * (np.maximum(lp * .75, jl * .60))[:, None]
    return c, hm, np.where(bl > .5, .56, .66), em
def hard_paint(k, P, s, N, ed):      # the library paints the kinds 1 to 9 only
    if k == 4: g = mix(X('#ff9c2a'), X('#ff4a0c'), smooth(0, .6, s)); return g, s * 0, s * 0 + .7, g * .9
    if k == 8:
        _, i, e = cracks(P * V(1, 0, 1), .26, 4, .6); n1, n2 = noise3(P, 6., 3) - .5, noise3(P, 40., 3) - .5; c = mix(X('#120b0e'), X('#43323a'), np.clip(.42 + .55 * (i - .5) + .5 * n1 + .5 * n2, 0, 1)); h_ = smooth(1.02, .40, s + .35 * n1); w_ = lerp(.008, .044, h_); hot = smooth(w_, w_ * .3, e) * smooth(.02, .2, h_); ha = smooth(w_ * 4.5, w_, e) * h_; hc_ = mix(X('#8a1a06'), X('#ff5410'), smooth(0, .5, h_)); hc_ = mix(hc_, X('#ffb040'), smooth(.5, 1., h_)); c = mix(mix(c, X('#7a1c08'), ha * .8), hc_, hot); return c, -.009 * smooth(.09, .0, e) + .004 * n2, s * 0 + .8, ORG * (ha * .30)[:, None] + hc_ * (hot * .95)[:, None]
    if k == 9: g = mix(X('#7a0f12'), X('#e2472a'), smooth(.2, .9, s)); return g, s * 0, s * 0 + .5, g * .22
    if k == 3: g = fire(.30 + s * .70); return g, s * 0, s * 0 + .7, g * .42
    if k == 5:
        w = s * 26; fr_ = w - np.floor(w); c = mix(COAL, WINE, smooth(-.2, .9, N[:, 1]) * .7); c = mix(c, CRIM, smooth(.5, 1., fr_) * .22) * (1 - .45 * smooth(.16, .0, fr_))[:, None]; return c, .004 * smooth(0, .3, fr_), s * 0 + .64, c * 0
    if k == 1: gr = .5 + .5 * np.cos(s * 94); c = mix(X('#2a1518'), X('#8a5638'), smooth(.04, .26, s)); c = mix(c, IVO, smooth(.20, .62, s)); c = c * (1 - .42 * gr * np.clip(1 - s, 0, 1) ** .6)[:, None]; return c, -.0012 * gr * (1 - s), s * 0 + .44, c * 0
    return np.tile(IVO, (len(P), 1)) * lerp(.62, 1., smooth(0, .4, s))[:, None], s * 0, s * 0 + .4, np.zeros((len(P), 3))
SUN = (2.02, 2.16, .34)
def sheet_paint(r, u, t, n, P):
    g = mix(X('#5a0d10'), X('#c92c0a'), smooth(.0, .34, t)); g = mix(g, X('#f4620e'), smooth(.28, .66, t)); g = mix(g, X('#ffb52e'), smooth(.62, .98, t)); fb = np.abs((u * n) % 1 - .5) * 2; g = mix(g, X('#7a120c'), smooth(.80, 1., fb) * .45 * smooth(1., .6, t))
    _, sid, ce = cracks(P * V(1, 1, .6), .20, 4, .5); vn = smooth(.055, .015, ce) * smooth(.99, .55, t); _, _, c2 = cracks(P * V(1, 1, .6), .075, 9, .5); v2 = smooth(.07, .02, c2) * smooth(.9, .3, t); g = g * (.90 + .20 * sid)[:, None]; g = mix(g, X('#7c130a'), np.maximum(vn * .45, v2 * .14)); rim = smooth(.955, .980, t + .012 * np.sin(u * 190)); g = mix(g, X('#ffe680'), rim); ch = smooth(.90, .94, t) * (1 - rim); g = mix(g, X('#c4300a'), ch * .55)
    # the ring he carries: a burning dragon eye on each wing, in a ring of flames that climb
    dx, dy = P[:, 0] - SUN[0], P[:, 1] - SUN[1]; d = np.hypot(dx, dy) / SUN[2]; a = np.arctan2(dy, dx) / 6.2832
    fi = np.arccos(np.clip(dy / SUN[2] / np.maximum(d, 1e-6), -1, 1)); s1 = (fi + .95 * (d - 1) * np.sin(fi) ** .85 + .05 * np.sin((d - 1) * 11) * np.sin(fi)) / np.pi * 8; k1 = np.round(s1); FL = lerp(.46, .66, .5 + .5 * np.cos(k1 / 8 * np.pi)) * np.where(k1 % 2 > .5, .78, 1.)      # tongues of real fire: left and right alike, all of them climb, nothing turns
    w1 = np.clip(1 - (d - 1.0) / FL, 0, 1) ** .8 * .47; o1 = smooth(.05, -.03, np.abs(s1 - k1) - w1 + .10 * smooth(.16, .0, w1)) * (d > .98) * (d < 1 + FL); bg = smooth(1.72, 1.45, d); g = mix(g, X('#4a090d'), bg * .90); rg = smooth(.045, .0, np.abs(d - 1.) - .085); hot = np.clip(1 - (d - 1) / FL, 0, 1)
    g = mix(g, mix(X('#d8300a'), X('#ffb226'), hot), o1); g = mix(g, X('#ffe06a'), rg)
    ex, ey = dx / SUN[2], dy / SUN[2]; hw = .170 * np.clip(1 - (np.abs(ey) / .74) ** 1.9, 0, 1); sd = np.abs(ex) - hw - .030 * smooth(.74, .90, np.abs(ey)); w_ = a * 6.2832; q = np.maximum(smooth(.0, .60, sd), smooth(.60, .86, d))
    ry = .5 + .5 * np.sin(w_ * 44 + 1.7 * np.sin(w_ * 5 + 1) + 1.1 * np.sin(w_ * 11)); r2 = .5 + .5 * np.sin(w_ * 19 + 2.2 * np.sin(w_ * 3 + 2)); q = np.clip(q + (.20 * (ry - .5) + .22 * (r2 - .5)) * smooth(.02, .22, sd), 0, 1)
    ir = mix(X('#ffd860'), X('#ffa81c'), smooth(.0, .22, q)); ir = mix(ir, X('#ff6c0c'), smooth(.20, .60, q)); ir = mix(ir, X('#a81f06'), smooth(.60, .98, q)); up = smooth(-.10, .85, ey); ir = ir * (1 - .34 * up)[:, None]; ie = lerp(.86, .30, smooth(.05, .9, q)) * (1 - .45 * up)
    lb = smooth(.70, .87, d); ir = mix(ir, X('#2a060a'), lb); sl = smooth(.022, -.014, sd) * (np.abs(ey) < .75); ir = mix(ir, X('#120305'), sl); ie = ie * (1 - lb) * (1 - sl); eye = smooth(.925, .895, d); g = mix(g, ir, eye); lit = np.maximum.reduce([rg, eye * ie, o1 * .55 * hot + o1 * .25])
    return g, -.002 * vn - .001 * v2, t * 0 + .60, g * (lerp(.10, .40, smooth(.1, 1., t)) * (1 - bg) * (1 - .5 * vn) + .58 * lit)[:, None]
from wonder import wonder
wonder(K, trace='sparks', power=tuple(h(0, -.075, .42)), reach=.34)
import kit as kit_, struct
def ground_card(bn, bi, one, S=640, m=9):
    """The ground cracks and glows under him. A flat card with a soft edge, so it lies in the floor instead of on it. Picture only: the game hides the bone."""
    x, z = np.meshgrid(np.linspace(-1, 1, S), np.linspace(-1, 1, S)); P = np.stack([GC[0] + x * GR, 0 * x, GC[2] + z * GR], -1).reshape(-1, 3); r = np.hypot(x, z).ravel(); n = noise3(P, 3.0, 4) - .5; c, _, _, e = hard_paint(8, P, np.clip(r * 1.05, 0, 1), P, None); a = smooth(.96, .40, r + .55 * n) * .94; g = np.linspace(-1, 1, m); gx, gz = np.meshgrid(g, g); v = np.stack([GC[0] + gx * GR, 0 * gx + .004, GC[2] + gz * GR], -1).reshape(-1, 3)
    f = np.array([t for i in range(m - 1) for j in range(m - 1) for o in [i * m + j] for t in ([o, o + m, o + 1], [o + 1, o + m, o + m + 1])]); uv = np.stack([(gx + 1) / 2, (gz + 1) / 2], -1).reshape(-1, 2); q = lambda z_: (np.clip(z_, 0, 1).reshape(S, S, -1) * 255 + .5).astype(np.uint8); return dict(name='steam_ground', v=v, n=np.tile(V(0, 1, 0), (len(v), 1)), uv=uv, f=f, w=one(len(v), 'perch'), color=Image.fromarray(q(np.c_[srgb(c), a]), 'RGBA'), emit=Image.fromarray(q(srgb(e * a[:, None]))), rough=.9, double=False)
def mouth_fire(bn, bi, one, S=512):
    """Clear tongues of fire. Their roots sit on the tongue, their tips follow the upper jaw: they rise when the mouth opens and lie flat between the teeth when it is shut."""
    from plans import ramp
    R_ = np.random.default_rng(12); jo = V(*[q[2] for q in b.bones if q[0] == 'jaw'][0]); Rj = rot(np.degrees(.36)); jaw = lambda q: jo + Rj @ (q - jo); hw = lambda q: (q - K.hc) / H; Vv, Ff, Uu, Ww, k = [], [], [], [], 0
    T = [((sg * x0, -.092, z0), [(sg * .056, -.188, .350), (sg * x1 * .92, -.158, z1 - .01), (sg * (x1 + .012), y2, z1 + dz), (sg * (x1 + .006 + dx), y3, z1 + dz * .4)], w_) for sg in (1, -1) for x0, z0, x1, z1, dz, dx, y2, y3, w_ in ((.022, .235, .100, .455, .020, .010, -.030, .075, .036), (.030, .260, .118, .395, -.005, .030, -.020, .050, .030), (.018, .300, .084, .520, .030, -.010, -.050, .040, .026), (.030, .210, .128, .335, -.020, .030, -.050, .006, .022))]
    T += [((x0, -.090, z0), [(x0 * 1.4, -.196, z0 + .13), (x1, -.212, z1 - .03), (x1 * 1.25, y2 - .02, z1 + .03), (x1 * 1.3 + dx, y3, z1 + .050)], w_) for x0, z0, x1, z1, y2, y3, dx, w_ in ((.0, .200, .010, .500, -.110, -.020, .012, .044), (.020, .230, .040, .470, -.120, -.045, .010, .036), (-.020, .230, -.044, .480, -.115, -.030, -.012, .036), (.010, .270, .022, .540, -.140, -.075, -.004, .028), (-.012, .180, -.020, .430, -.130, -.070, .0, .044))]
    UR = np.random.default_rng(77)      # no tongue like the other: some short and broad, some long and thin, all fine at the root
    for r0, pts, w_ in T:
        kl, kw = UR.uniform(.50, .98), UR.uniform(.70, 1.15); p0_ = np.array(pts[0]); pts = [p0_ + (np.array(q) - p0_) * kl + UR.normal(0, .010, 3) * i for i, q in enumerate(pts)]; w_ = w_ * kw
        q0 = jaw(h(*r0)); C = catmull([q0] + [h(*(np.array(q) + R_.normal(0, .004, 3))) for q in pts], 16); n = len(C); u = np.linspace(0, 1, n); tg = np.gradient(C, axis=0); wd_ = lerp(.30, 1.25, smooth(.02, .62, u)) * lerp(1., .8, smooth(.6, 1., u)); tg /= np.linalg.norm(tg, axis=1)[:, None]; col = R_.integers(4); fl = R_.integers(2)
        for ref in (V(1, 0, 0), V(.35, .2, 1)):
            sd = ref - tg * (tg @ ref)[:, None]; sd /= np.linalg.norm(sd, axis=1)[:, None] + 1e-9; wj = 1 - smooth(.30, .85, u); o = 3
            for e in range(o):
                P_ = C + sd * ((e / (o - 1)) * 2 - 1) * w_ * H * 1.25 * wd_[:, None]
                for a in range(n): M = wj[a] * np.c_[Rj, jo - Rj @ jo] + (1 - wj[a]) * np.c_[np.eye(3), np.zeros(3)]; Vv.append(np.linalg.solve(M[:, :3], P_[a] - M[:, 3]))
                x = (e / (o - 1)); x = 1 - x if fl else x; Uu.append(np.c_[np.full(n, (col + .02 + .96 * x) / 4), .003 + .994 * u]); Ww.append(one(n, 'jaw') * wj[:, None] + one(n, 'head') * (1 - wj)[:, None])
            Ff += [t for e in range(o - 1) for a in range(n - 1) for c in [k + e * n + a] for t in ([c, c + n, c + 1], [c + 1, c + n, c + n + 1])]; k += o * n
    v, f = np.array(Vv), np.array(Ff); y, x = np.mgrid[0:S, 0:S * 4 // 4] / S; ci = np.floor(x * 4).astype(int); x = (x * 4 - ci) * 2 - 1; y = (np.mgrid[0:S, 0:S][0] + .5) / S; ph = np.array([.3, 2.1, 4.0, 5.2])[ci]; fq = np.array([1.1, 1.5, 1.3, .9])[ci]
    n1 = noise3(np.stack([x * 1.6 + ci * 7, y * 2.2, 0 * x], -1).reshape(-1, 3), 2.2, 3).reshape(S, S) - .5; n2 = noise3(np.stack([x * 4 + ci * 5, y * 1.6, 0 * x + 3], -1).reshape(-1, 3), 3.0, 3).reshape(S, S) - .5
    c0 = .30 * np.sin(y * 6.283 * fq + ph) * y + .22 * n1; w0 = 1.02 * np.clip(y, 0, 1) ** .30 * np.clip(1 - y, 0, 1) ** .55 * .74 + .004; d = np.abs(x - c0) / w0; w2 = .52 * smooth(.25, .40, y) * np.clip((.78 - y) / .4, 0, 1) ** .8 + .003; d2 = np.abs(x - c0 - (.34 + .45 * (y - .3)) * np.where(ci % 2 == 0, 1, -1)) / w2; d = np.minimum(d, d2) + .55 * n2 * smooth(.05, .5, y)
    heat = np.clip(1 - d, 0, 1) * (1 - .55 * y) + .24 * smooth(.30, .0, y); c = ramp(['#a81402', '#ee3a04', '#ff6e08', '#ffa018', '#ffd04a', '#fff0b0'], np.clip(heat * 1.05, 0, 1).ravel()).reshape(S, S, 3); a = smooth(1.02, .38, d) * smooth(.0, .07, y) * smooth(.99, .55, y) * smooth(1., .90, np.abs(x)) * lerp(.96, .72, y); q = lambda z_: (np.clip(z_, 0, 1) * 255 + .5).astype(np.uint8)
    return dict(name='steam_fire', v=v, n=kit_.normals(v, f), uv=np.vstack(Uu), f=f, w=np.vstack(Ww), color=Image.fromarray(np.dstack([q(srgb(c * .20)), q(a)]), 'RGBA'), emit=Image.fromarray(q(srgb(c * .62))), rough=.9, double=True)
K.extra = [ground_card, mouth_fire]; _wg = kit_.write_glb
def write_glb(path, bones, parts, *a, **k):
    bn = [q[0] for q in bones]; bi = {q: i for i, q in enumerate(bn)}; one = lambda m, q: np.tile(np.eye(len(bn), dtype=np.float32)[bi[q]], (m, 1)); _wg(path, bones, parts + [g(bn, bi, one) for g in K.extra], *a, **k); d = open(path, 'rb').read(); l = struct.unpack('<I', d[12:16])[0]; j = json.loads(d[20:20 + l])
    for m in j['materials']:
        if m['name'][:5] == 'steam': m['alphaMode'] = 'BLEND'; m.pop('alphaCutoff', None)
    j = json.dumps(j).encode(); j += b' ' * (-len(j) % 4); r = d[20 + l:]; open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 20 + len(j) + len(r)) + struct.pack('<II', len(j), 0x4E4F534A) + j + r)
kit_.write_glb = write_glb
_ey = K._eyes; K._eyes = lambda *a, **k: (lambda q: {**q, 'v': q['v'] + q['n'] * .0075 * H})(_ey(*a, **k))      # the eye lies a touch in front, so that its own lid line shows and no skin pokes through
K.done(out, tex, skin_paint, hard_paint, sheet_paint, res=.0070, tris=100000)
