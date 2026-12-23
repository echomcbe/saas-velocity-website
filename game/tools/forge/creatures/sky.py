"""SKY. The Stormcrown: a titanic raptor-dragon that rides the edge of a storm
sky.py out.glb [tex]"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import beastlib as L; from beastlib import *
name = 'sky'; out, tex = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 2048
K = L.init(name); X = hexc
GLOW = '#5a88c0'  # backdrop light
NAVY, DEEP, SLATE, PALE, SKY, GOLD, GOLD_HI, BLACK = [X(c) for c in ('#111a2e', '#05070d', '#27324a', '#a9b6c8', '#8fdcff', '#79490f', '#e3ac45', '#05050a')]
EYE = dict(shape='slit', top='#ffb81a', low='#fffbd0')
rng = np.random.default_rng(11)

# ================= skeleton (rest pose: standing, symmetrical)
b = K.b; B = b.bone
HIP, SPN, CHS = V(0, 1.12, -.16), V(0, 1.22, .05), V(0, 1.33, .25)
NC = [V(0, 1.46, .40), V(0, 1.78, .64), V(0, 2.08, .60), V(0, 2.24, .76)]
HC = V(0, 2.30, .92); K.hc, K.H = HC, 1.60; K.nb = NC[1]; K.G, K.L, K.leg = .26, .3, 1.1
B('root', None, [0, 0, 0]); B('hips', 'root', HIP); B('spine', 'hips', SPN); B('chest', 'spine', CHS); B('neck', 'chest', NC[1]); B('head', 'neck', HC + V(0, -.04, -.08)); B('jaw', 'head', HC + V(0, -.07, .02))
T = [V(0, 1.11, -.42), V(0, 1.08, -.70), V(0, 1.02, -.98), V(0, .98, -1.24), V(0, .99, -1.48), V(0, 1.04, -1.70)]; K.tail = T; p_ = 'hips'
for i in range(5): p_ = B(f'tail{i}', p_, T[i])
hipj, knee, hock, foot = V(.17, 1.12, -.10), V(.27, .76, .17), V(.28, .42, -.15), V(.29, .095, .05)
for q, c in ((-1, 'L'), (1, 'R')): m = V(q, 1, 1); B('ba' + c, 'hips', hipj * m); B('bb' + c, 'ba' + c, knee * m); B('bc' + c, 'bb' + c, hock * m)
WSC = 1.30
WS = V(.24, 1.56, .18); WE, WW, WT = [WS + (p - V(.19, 1.54, .20)) * WSC for p in (V(.62, 1.91, -.04), V(1.14, 2.34, .06), V(1.50, 2.60, .00))]
wingb(WS, WE, WW)

# ================= body muscles
b.ell('chest', [0, 1.39, .25], [.37, .44, .45], .08, rot(-20, 0, 0)); b.ell('chest', [0, 1.19, .38], [.11, .33, .32], .07, rot(-32, 0, 0))           # ribcage and keel
b.ell('chest', [.19, 1.32, .46], [.22, .31, .24], .035, rot(-24, 16, -14))                                                                     # pectorals
b.ell('chest', [.14, 1.55, .16], [.18, .16, .28], .05, rot(-20, 0, 0))                                                                           # shoulder
b.cap('spine', [0, 1.30, .08], [0, 1.16, -.20], .24, .18, .1); b.ell('hips', [0, 1.13, -.18], [.22, .24, .31], .08)
b.chain(['chest', 'neck', 'neck'], NC, [.29, .215, .17, .14], .08)
b.cap('neck', NC[1] + V(.05, -.05, -.07), V(.12, 1.52, .10), .060, .100, .05); b.cap('neck', NC[2] + V(.035, -.06, .03), V(.085, 1.38, .50), .030, .055, .03)   # neck cords
b.chain([f'tail{min(i, 4)}' for i in range(6)], [V(0, 1.13, -.30)] + T[1:], [.15, .11, .085, .065, .048, .03], .08)
# legs: massive thigh, drumstick, scaled tarsus
b.ell('baR', [.185, 1.01, .00], [.20, .35, .28], .06, rot(-30, 0, 8)); b.ell('baR', [.215, .90, .09], [.135, .25, .155], .035, rot(-36, 0, 6))
b.cap('baR', hipj, knee, .17, .11, .05); b.ell('bbR', lerp(knee, hock, .28) + V(0, 0, -.025), [.115, .21, .135], .035, rot(42, 0, 0)); b.cap('bbR', knee, hock, .10, .048, .03)
b.ell('bcR', hock, [.047, .055, .055], .02); b.cap('bcR', hock, foot, .072, .080, .018); b.cap('bcR', hock + V(0, -.04, -.04), foot + V(0, .06, -.035), .018, .022, .012)
# toes: three forward, one back, with knuckles
TOES = []
for ang, ln in ((-36, .32), (2, .39), (40, .32), (180, .24)):
    a = np.radians(ang + (6 if abs(ang) < 90 else 0)); d = V(np.sin(a), 0, np.cos(a)); p0 = foot + V(0, -.02, 0); p1 = foot + d * ln * .45 + V(0, -.012, 0); p2 = foot + d * ln * .78 + V(0, -.050, 0); p3 = foot + d * ln + V(0, -.042, 0)
    b.cap('bcR', p0, p1, .060, .044, .02); b.ell('bcR', p1, [.050, .046, .050], .012); b.cap('bcR', p1, p2, .040, .035, .01); b.ell('bcR', p2, [.041, .039, .041], .01); b.cap('bcR', p2, p3, .034, .031, .01); TOES.append((p3, d, ln))
# wing arm with deltoid, biceps, forearm
b.cap('waR', WS, WE, .155, .100, .05); b.ell('waR', lerp(WS, WE, .22), [.10, .14, .09], .035, rot(0, 0, -45)); b.ell('waR', lerp(WS, WE, .60) + V(0, 0, .02), [.070, .15, .060], .025, rot(0, 0, -45))
b.cap('wbR', WE, WW, .105, .070, .025); b.ell('wbR', lerp(WE, WW, .25), [.075, .17, .055], .022, rot(0, 0, -50)); b.ell('wbR', WE, [.10] * 3, .02); b.cap('wcR', WW, WT, .072, .022, .018); b.ell('wcR', WW, [.085] * 3, .016)
b.cap('waR', WS, lerp(WE, WW, .55), .018, .012, .06)                                                                                             # leading edge tendon
b.ell('head', HC + V(0, .00, -.012), [.166, .182, .282], .05)

# ================= own geometry helpers
def grid_part(cols, s, bone, mat, mirror, flip=False):
    """cols: list of point rows (each n x 3); one smooth strip between neighbours."""
    C = np.stack(cols, 1); n, m = C.shape[:2]; v = C.reshape(-1, 3); f = []
    for i in range(n - 1):
        for j in range(m - 1): a, c, d, e = i * m + j, i * m + j + 1, (i + 1) * m + j, (i + 1) * m + j + 1; f += [[a, d, c], [c, d, e]]
    f = np.array(f); f = f[:, ::-1] if flip else f
    K.parts.append(((v, f, np.repeat(np.asarray(s, float), m)), mat, bone, mirror))

def feather(base, d, Ln, w, nrm, lead, bone, tier=6, bend=0., lift=0., n=9, shaft=True, mirror=True, narrow=0., two=False, p=3.0, back=5, glow=False, rag=.13):
    """A soft broad feather with a raised centre shaft and a slightly ragged vane. tier picks its colour band, back that of the far side."""
    base = np.asarray(base, float); d = unit(d); nrm = unit(np.asarray(nrm, float) - d * np.dot(nrm, d)); sd = np.cross(nrm, d)
    if np.dot(sd, lead) < 0: sd = -sd
    t = np.linspace(0, 1, n) ** .9; j = rng.integers(8); sag = rng.uniform(.4, 1.6)
    C = base + d * (Ln * t)[:, None] - sd * (bend * sag * Ln * t ** 2)[:, None] + nrm * (lift * Ln * np.sin(t * np.pi * .9) - .022 * sag * Ln * t ** 3)[:, None]
    wd = w * np.minimum(1, .50 + 2.4 * t) * np.clip(1 - t ** p, 0, 1) ** .55 * (1 - narrow * smooth(.5, .8, t))
    def side(f):
        q = 1 + rng.uniform(-rag, rag * .6, n) * smooth(.2, .6, t)
        if rng.random() < .55: q[rng.integers(n // 2, n - 1)] *= .62   # a split in the vane
        x = wd * f * q; x[-1] = .002; return x[:, None]
    a, bb = side(.40), side(.60); th = (.020 * wd + .0025)[:, None]; le, tr = C + sd * a, C - sd * bb
    for sg in ((1, -1) if two else (1,)):
        s_ = (tier if sg > 0 else back) * 8 + j + .999 * t; mid = C + nrm * th * sg * (1 if sg > 0 else .4); fl = np.dot(np.cross(d, -sd), nrm * sg) < 0
        grid_part([le, mid, tr], s_, bone, 4, mirror, fl)
        if shaft:
            sw = (.016 * wd + .0026)[:, None] * (1 - t * .7)[:, None]; m2 = mid + nrm * sg * .004; k = int(n * .86)
            tip_ = glow and sg > 0; grid_part([(m2 + sd * sw)[:k], (m2 + nrm * sg * sw)[:k], (m2 - sd * sw)[:k]], s_[:k], bone, 3 if tip_ else 8, mirror, fl)

def loft(rings, bone, mat, mirror=False, s=None, n=4, closed=True):
    """Hard-planed form: each ring is k points; every longitudinal face is its own strip so ridges stay sharp."""
    R = np.array(rings, float); R = np.stack([catmull(R[:, j], (len(R) - 1) * n + 1) for j in range(R.shape[1])], 1); k = R.shape[1]; s = np.linspace(0, 1, len(R)) if s is None else np.full(len(R), s)
    cen = R.mean(1)
    for j in range(k if closed else k - 1):
        A, C = R[:, j], R[:, (j + 1) % k]
        i = len(R) // 3; nn = np.cross(R[i + 1, j] - A[i], C[i] - A[i]); o = (A[i] + C[i]) / 2 - cen[i]
        grid_part([A, C], s, bone, mat, mirror, np.dot(nn, o) < 0)

def horn_(pts, wid, bone, mat=7, flat=.42, up=(1, 0, 0), mirror=True, n=26, seg=6):
    fin([V(*p) for p in pts], np.array(wid) * (HS if bone in ('head', 'jaw') and w_scale else 1), bone, mat, flat, up, mirror, n, seg)
w_scale = True

# ================= THE FACE: a living raptor-dragon head
HS = 2.18
h = lambda x, y, z: HC + V(x, y, z) * HS
r_ = lambda *a: np.array(a, float) * HS
bz = lambda z: z if z < .16 else .16 + (z - .16) * .80
def skin_cap(a, c, ra, rc, k=.016): b.cap('head', h(*a), h(*c), ra * HS, rc * HS, k * HS)
skin_cap((.045, .082, .165), (.092, .100, .040), .022, .030); skin_cap((.092, .100, .040), (.085, .115, -.090), .030, .022)     # brow bulge
skin_cap((.052, -.022, .120), (.088, -.038, -.030), .026, .042); skin_cap((.088, -.038, -.030), (.060, -.055, -.120), .042, .035)   # cheek and jaw muscle
skin_cap((.000, .085, .150), (.000, .110, -.060), .040, .060)                                                                    # forehead
skin_cap((.052, .050, .150), (.040, .012, .185), .014, .016, .008)                                                               # cere
b.cut('head', h(.128, .036, .036), r_(.052, .034, .074), .006 * HS, rot(-22, 0, 0))                                               # socket
b.cut('head', h(.082, -.072, .075), r_(.030, .008, .110), .008 * HS, rot(8, 14, 0))                                              # gape fold
def beak(rows, bone, mat):
    R = []
    for z, top, sx, sy, ex, ey in rows:
        z = bz(z); R.append([h(0, top, z), h(sx * .62, lerp(top, sy, .25), z - .006), h(sx, sy, z - .012), h(ex, ey, z - .03), h(0, ey + .018, z - .02), h(-ex, ey, z - .03), h(-sx, sy, z - .012), h(-sx * .62, lerp(top, sy, .25), z - .006)])
    loft(R, bone, mat, False, n=5)
beak([(.06, .108, .062, .070, .092, -.030), (.13, .114, .050, .062, .074, -.040), (.20, .104, .042, .048, .064, -.040), (.29, .100, .035, .040, .050, -.040),
      (.39, .074, .030, .022, .038, -.050), (.465, .016, .022, -.022, .027, -.078), (.498, -.072, .014, -.096, .015, -.128), (.482, -.165, .008, -.170, .008, -.180), (.450, -.225, .001, -.226, .001, -.228)], 'head', 1)
beak([(.02, -.052, .066, -.072, .072, -.088), (.11, -.064, .052, -.086, .056, -.096), (.22, -.068, .034, -.084, .036, -.090), (.31, -.068, .018, -.078, .018, -.083), (.375, -.066, .002, -.070, .002, -.072)], 'jaw', 1)
horn_([h(.070, -.034, .10), h(.066, -.046, .18), h(.046, -.044, .27), h(.028, -.060, bz(.41)), h(.011, -.13, bz(.472))], [.010, .009, .008, .007, .002], 'head', 5, .8)   # cutting edge
horn_([h(.043, -.048, .29), h(.045, -.082, .30), h(.036, -.103, .293)], [.014, .008, .001], 'head', 1, .5)                                                              # tomial tooth
horn_([h(.052, .050, .178), h(.050, .058, .205), h(.043, .050, .235)], [.002, .007, .001], 'head', 5, .45)                                                              # nostril
horn_([h(.0, -.094, .02), h(.0, -.080, .13), h(.0, -.076, .24)], [.022, .018, .002], 'jaw', 2, .4, (0, 1, 0), False)                                                     # tongue
# eye: a domed amber almond, slit pupil, heavy lids
ES = 1.28
def eh(p): q = h(.096, .042, .036); return q + (h(*p) - q) * V(1, ES, ES)
def patch(ring, c, bone, mat, val=.5, mirror=True):
    ring = [V(*q) for q in ring]; c = V(*c)
    for i in range(len(ring)):
        a_, b_ = ring[i], ring[(i + 1) % len(ring)]; m1, m2 = lerp(a_, c, .5) + (c - (a_ + b_) / 2) * V(1, 0, 0) * .28, lerp(b_, c, .5) + (c - (a_ + b_) / 2) * V(1, 0, 0) * .28
        for q0, q1 in (([a_, b_], [m1, m2]), ([m1, m2], [c, c])): grid_part([np.array(q0), np.array(q1)], [val, val], bone, mat, mirror, np.cross(q0[1] - q0[0], q1[0] - q0[0])[0] < 0)
EC = h(.096, .040, .038)
patch([eh((.085, .014, .100)), eh((.090, .044, .070)), eh((.092, .068, .022)), eh((.090, .072, -.026)), eh((.090, .042, -.010)), eh((.090, .016, .030)), eh((.087, .006, .068))], eh((.107, .040, .034)), 'head', 9)
patch([eh((.108, .020, .048)), eh((.108, .046, .050)), eh((.108, .066, .030)), eh((.108, .040, .030))], eh((.111, .043, .040)), 'head', 5)
patch([eh((.111, .054, .058)), eh((.111, .060, .052)), eh((.111, .054, .047)), eh((.111, .049, .052))], eh((.112, .054, .052)), 'head', 2)
horn_([eh((.080, .008, .118)), eh((.104, .058, .082)), eh((.114, .083, .022)), eh((.100, .086, -.040)), eh((.090, .074, -.072))], [.006, .017, .019, .013, .002], 'head', 5, .75)   # upper lid
horn_([eh((.080, .008, .118)), eh((.098, .000, .068)), eh((.102, .012, .012)), eh((.098, .050, -.034)), eh((.086, .078, -.052))], [.004, .010, .011, .008, .002], 'head', 5, .75)    # lower lid
horn_([h(.085, -.006, .098), h(.100, -.020, .032), h(.102, .000, -.035), h(.096, .030, -.080)], [.002, .007, .005, .001], 'head', 5, .6)                              # wrinkle
# brow horn: grows out of the forehead over the eye and sweeps back
loft([[h(.040, .098, .185), h(.058, .086, .182), h(.044, .082, .178)], [h(.070, .136, .10), h(.130, .086, .10), h(.078, .082, .095)], [h(.078, .156, .0), h(.150, .112, -.01), h(.084, .100, -.01)],
      [h(.094, .186, -.14), h(.152, .146, -.15), h(.100, .126, -.14)], [h(.128, .250, -.32), h(.160, .220, -.33), h(.130, .208, -.32)], [h(.176, .322, -.54), h(.180, .314, -.54), h(.176, .308, -.54)]], 'head', 1, True)
for p0, p1, p2, p3, w in (((.070, .10, -.07), (.13, .135, -.25), (.18, .14, -.43), (.23, .215, -.62), .030), ((.085, .015, -.10), (.145, .000, -.24), (.19, -.020, -.36), (.23, .03, -.50), .024)):
    horn_([h(*p0), h(*p1), h(*p2), h(*p3)], [w * .7, w, w * .6, .001], 'head', 1, .5, (1, 0, 0))
horn_([h(.070, -.100, .02), h(.088, -.150, -.07), h(.10, -.165, -.18)], [.018, .013, .001], 'jaw', 1, .45)   # jaw spur
# tall swept crest: broad plumes that close into one shape
for i, (y, z, dy, dz, Ln, x, w) in enumerate(((.115, .05, .95, -.55, .66, .0, .27), (.12, -.01, .78, -.8, .80, .03, .29), (.11, -.06, .55, -1, .86, .055, .29), (.08, -.10, .32, -1, .82, .075, .28), (.04, -.12, .12, -1, .70, .09, .26))):
    feather(h(x, y, z), (x * 1.3, dy, dz), Ln, w, (1, .1, 0), (0, 1, 0), 'head', 7, bend=-.07, n=11, two=True, p=2.6, mirror=x > 0, back=7, rag=.06)
# cheek and throat feathers frame the face
for i, (y, z, x, dy, Ln, tr_) in enumerate(((.075, -.085, .085, .18, .42, 5), (.035, -.10, .10, .04, .46, 5), (-.005, -.105, .095, -.08, .46, 5), (-.045, -.095, .09, -.2, .44, 6), (-.082, -.07, .075, -.34, .40, 6), (-.105, -.02, .045, -.45, .34, 6), (.11, -.09, .04, .35, .40, 5))):
    feather(h(x, y, z), (x * .7, dy, -1), Ln, .14, (1, .15, 0), (0, 1, 0), 'head', tr_, bend=.05, n=9, p=2.4)

# ================= body plumage
def plume(c, dirn, rad, Ln, w, flow, lift, bone, tier=None, n=7, p_=2.3, out=.0):
    p, sn = K.on(c, dirn, rad)
    if np.linalg.norm((p - V(0, 1.30, .66)) * V(1, .8, .6)) < .17: return
    fl = unit(V(*flow)); fl = unit(fl - sn * np.dot(fl, sn) * .8); tr_ = tier if tier is not None else (6 if sn[2] * .9 - sn[1] * .45 > .12 else 5)
    feather(p - fl * Ln * .14 - sn * .012 + sn * out, fl + sn * lift + rng.normal(size=3) * .07, Ln * rng.uniform(.82, 1.18), w * rng.uniform(.85, 1.12), sn, (0, 1, 0), bone, tr_, bend=.03, lift=.05, n=n, shaft=rng.random() < .5, mirror=p[0] > .03, p=p_)
C = catmull([NC[3] + V(0, -.02, -.05), NC[2], NC[1], NC[0] + V(0, .02, 0)], 40); Tn = np.gradient(C, axis=0)
for r in range(9):     # neck: deep soft collar rows
    t = r / 8; j = int(t * 39); d = unit(Tn[j]); u = unit(np.cross(V(1, 0, 0), d)); u = u if u[1] > -.3 else -u
    for i in range(7):
        a = lerp(0, np.pi, (i + .5 * (r % 2)) / 6.5)
        if a > np.pi + .01: continue
        plume(C[j], u * np.cos(a) + V(1, 0, 0) * np.sin(a), .6, .20 + .16 * t, .12 + .06 * t, -d, .20, 'neck')
for r, (yy, zz, cnt) in enumerate(((1.62, .34, 6), (1.50, .34, 7), (1.38, .30, 8), (1.26, .28, 8), (1.15, .24, 7), (1.28, .06, 8), (1.20, -.08, 8), (1.15, -.22, 8), (1.10, -.36, 7))):   # breast, flanks, back
    for i in range(cnt):
        a = lerp(0, np.pi, (i + .5 * (r % 2)) / (cnt - .5))
        if a > np.pi + .01: continue
        nn = V(np.sin(a), np.cos(a), .35 if r < 5 else .0); plume(V(0, yy, zz), nn, .8, .32 + .010 * r, .19, (0, -.55 if r < 5 else -.15, -1), .17, 'chest' if r < 5 else 'spine' if r < 7 else 'hips')
for r, (t_, Ln, cnt) in enumerate(((.02, .34, 9), (.28, .36, 9), (.54, .36, 8), (.80, .34, 8), (1.0, .28, 7))):   # thighs: heavy feathered trousers
    c = lerp(hipj, knee, t_) + V(.02, 0, 0)
    for i in range(cnt):
        a = lerp(-1.7, 3.3, (i + .5 * (r % 2)) / cnt); plume(c, unit(V(np.cos(a), 0, -np.sin(a))), .4, Ln, .17, (.04, -.85, -.55), .14, 'baR', 6 if np.sin(a) < -.2 else 5, p_=2.0)
rc = NC[2] + V(0, .06, .05); ax = unit(NC[3] - NC[1]); up_ = unit(np.cross(V(1, 0, 0), ax)); up_ = up_ if up_[1] > 0 else -up_
for ring, (back_, out_, Ln, w, tr_, cnt, off) in enumerate(((.00, 1.0, .42, .20, 6, 10, 0.), (.16, .75, .60, .24, 6, 10, .5))):   # pale ruff that frames the head
    for i in range(cnt):
        a = lerp(.10, np.pi - .05, (i + off) / (cnt - .5)); rad = unit(up_ * np.cos(a) + V(1, 0, 0) * np.sin(a)); d = unit(rad * out_ + V(0, -.15, -1.0))
        base = rc - ax * back_ + rad * .13
        feather(base, d, Ln * (1.15 if a > 2.2 else 1) * rng.uniform(.9, 1.1), w, unit(rad + ax * 1.6), d * 0 + V(0, 1, 0), 'neck', tr_, bend=.03, lift=.05, n=9, two=True, back=6, p=2.3, mirror=np.sin(a) > .12, rag=.07)
for i in range(13):    # nape mane
    t = i / 12; C_ = catmull([NC[3] + V(0, 0, -.08), NC[2], NC[1], NC[0], V(0, 1.66, .06)], 40); j = int(t * 39); p = K.top(C_[j], (0, .55, -.83) if t < .8 else (0, 1, -.2), .55)
    feather(p + V(0, -.03, .02), (0, .28, -1) if t < .5 else (0, .08, -1), .30 + .30 * np.sin(np.pi * min(1, t * .85 + .1)), .15, (1, 0, 0), (0, 1, 0), 'neck' if t < .7 else 'chest', 7, bend=-.05, mirror=False, n=9, two=True, back=7)

# ================= WINGS
FZ = V(0, 0, 1)
def arm(u):  # u: 0 shoulder, .33 elbow, .72 wrist, 1 hand tip
    return np.array([np.interp(u, [0, .33, .72, 1], [WS[i], WE[i], WW[i], WT[i]]) for i in range(3)])
wbone = lambda u: 'waR' if u < .3 else 'wbR' if u < .70 else 'wcR'
def D(deg, z=0.): a = np.radians(deg); return unit(V(np.cos(a), np.sin(a), z))
ang = lambda u: np.interp(u, [0, .15, .33, .55, .72, 1], [-102, -96, -83, -62, -40, 20])
# row 4: broad primaries; only the last seven fingertips part
ANG = np.r_[np.linspace(-46, 8, 10), np.linspace(17, 72, 7)]; LEN = np.r_[np.linspace(1.00, 1.36, 10), [1.50, 1.60, 1.66, 1.62, 1.48, 1.28, 1.05]]
for i, (an, Ln) in enumerate(zip(ANG, LEN)):
    fing = i >= 10; u = lerp(.68, .99, (i / 16) ** .9); Ln = Ln * WSC
    feather(arm(u) + V(0, -.01, -.02 - .004 * i), D(an, -.05), Ln, Ln * (.19 if fing else .235), FZ, D(an + 90), 'wcR', 4, bend=.07, lift=.012, n=13, narrow=.40 if fing else .0, two=True, p=3.6, glow=i >= 11, rag=.06)
# row 3: long secondaries, then the tertials on the upper arm
for i in range(24):
    t = i / 23; u = lerp(.05, .70, t); an = np.interp(u, [.05, .24, .45, .70], [-104, -93, -74, -49]); Ln = np.interp(u, [.05, .3, .7], [.66, .98, 1.08]) * WSC * (1 + .035 * (i % 2))
    feather(arm(u) + V(0, 0, -.004 - .0022 * i), D(an, -.04), Ln, Ln * .22, FZ, D(an + 90), wbone(u), 3, bend=.05, lift=.01, n=9, two=True, p=4.2, rag=.07)
# row 2: medium coverts
for off, cnt, ln, tier, fr, back in ((.072, 30, .50, 2, 1, 5), (-.072, 24, .52, 5, -1, 5)):
    for i in range(cnt):
        u = lerp(.02, .96, (i + .5) / cnt); an = ang(u) + rng.uniform(-4, 4); Ln = ln * WSC * (.70 + .5 * np.sin(np.pi * min(1, u * .9 + .08))) * rng.uniform(.9, 1.1)
        feather(arm(u) + D(ang(u) + 180) * .03 + V(0, 0, off * (1 - .3 * u) - .0016 * (i % 4) * fr), D(an, -.04 * fr), Ln, Ln * .27, FZ * fr, D(an + 90), wbone(u), tier, bend=.04, lift=.015 * fr, n=7, shaft=fr > 0, p=3.0)
# row 1: small coverts, scales wrapping the arm
for fr in (1, -1):
    for r_, (drop, off, ln, cnt) in enumerate(((-.085, .060, .17, 36), (-.020, .120, .19, 36), (.065, .140, .23, 34), (.150, .118, .27, 30))):
        if fr < 0 and r_ == 2: continue
        for i in range(cnt):
            u = lerp(.0, .97, (i + .5 * (r_ % 2)) / cnt); an = ang(u) + rng.uniform(-7, 7); Ln = ln * WSC * (1.05 - .35 * u) * rng.uniform(.85, 1.15)
            feather(arm(u) + D(ang(u)) * drop * (1 - .5 * u) - D(an) * Ln * .25 + V(0, 0, fr * off * (1 - .45 * u)), D(an, -.05 * fr), Ln, Ln * .42, FZ * fr, D(an + 90), wbone(u), 0 if r_ < 3 else 1, n=5, shaft=False, p=2.2, back=5)
# alula and wrist claw
for i, (an, Ln) in enumerate(((62, .40), (48, .50), (34, .40))):
    feather(WW + V(.02, .03, .05 - .012 * i), D(an), Ln, .13, FZ, D(an + 90), 'wcR', 5, bend=.1, n=8, two=True)
horn_([WW + V(-.02, .03, .03), WW + V(-.03, .15, .07), WW + V(.03, .23, .09), WW + V(.11, .24, .09)], [.040, .030, .017, .001], 'wcR', 2, .7, (0, 0, 1))
# scapulars over the wing root
for i in range(10):
    t = i / 9; p = lerp(V(.14, 1.74, .24), V(.32, 1.58, -.10), t)
    feather(p, V(.45 - .25 * t, -.22, -1), .42 + .20 * np.sin(np.pi * t), .19, (.5, 1, .3), (1, 0, 0), 'chest', 5, bend=-.03, n=9, p=2.6)

# ================= tail: fan and four long ribbon streamers
for i, an in enumerate((0, 8, 17, 26, 36, 47, 59)):
    a = np.radians(an); feather(T[3] + V(.01 + .012 * i, -.004 * i, .06), (np.sin(a), -.05, -np.cos(a)), 1.35 - .07 * i, .29, (0, 1, .05), (1, 0, 0), 'tail3', 7, bend=-.03, n=11, mirror=i > 0, two=True, p=3.5, back=7)
def streamer(pts, w0, fan):
    C = catmull(pts, 36); Tn = np.gradient(C, axis=0); t = np.linspace(0, 1, 36); sd = np.cross(V(0, 1, 0), Tn); sd /= np.linalg.norm(sd, axis=1, keepdims=True); up = np.cross(Tn, sd); up /= np.linalg.norm(up, axis=1, keepdims=True)
    tw = (t * 2.4 + .5)[:, None]; side = sd * np.cos(tw) + up * np.sin(tw); face = up * np.cos(tw) - sd * np.sin(tw); w = (w0 * (1 - .72 * t) + .006)[:, None]
    for sg in (1, -1):
        m = C + face * .006 * sg
        grid_part([C + side * w, m, C - side * w], 7 * 8 + .999 * t, 'tail2', 4, True, sg < 0)
    for j_ in range(2, 33, 3):
        d_ = unit(Tn[j_])
        for q in (1, -1): feather(C[j_], unit(d_ + side[j_] * q * .36), fan * (.85 - .010 * j_), .27 - .0030 * j_, face[j_], side[j_] * q, 'tail2', 7, bend=.08, n=7, shaft=j_ % 9 == 6, two=True, p=2.4, back=7)
    d = unit(Tn[-1])
    for i, a in enumerate((-.42, -.2, 0, .2, .42)):
        sd_ = side[-1]; feather(C[-3], unit(d + sd_ * a), fan * (1.1 - .7 * abs(a)), .26, face[-1], sd_ * (1 if a >= 0 else -1), 'tail2', 7, bend=.06, n=9, two=True, back=7, glow=abs(a) < .1)

streamer([T[3] + V(.05, .02, 0), V(.28, .98, -1.75), V(.70, .74, -2.30), V(1.10, .50, -2.75), V(1.55, .50, -3.05), V(1.95, .76, -3.15)], .15, .75)

# ================= great talons
for (p, d, ln) in TOES:
    back = d[2] < 0; k_ = 1.15 if back else 1.
    horn_([p - d * .02 + V(0, .016, 0), p + d * .105 * k_ + V(0, .045, 0), p + d * .205 * k_ + V(0, .000, 0), p + d * .235 * k_ + V(0, -.078, 0)], [.043, .035, .019, .001], 'bcR', 2, .62, tuple(np.cross(V(0, 1, 0), d)), seg=8)
horn_([hock + V(0, -.02, -.035), hock + V(0, -.08, -.10), hock + V(0, -.17, -.12)], [.022, .014, .001], 'bcR', 2, .6)

# ================= the storm core in the breast
pc, sn = K.on(V(0, 1.30, .30), (0, -.12, 1), .7); up = unit(V(0, 1, 0) - sn * sn[1]); sx = V(1, 0, 0)
def on_plane(x, y, o): return pc + sx * x + up * y + sn * o
def gem(cx, cy, rx, ry, o, s_, mirror=False, mat=3):
    ring = [on_plane(cx + rx * a, cy + ry * b_, o) for a, b_ in ((0, 1), (.62, .28), (1, -.05), (.55, -.45), (0, -1), (-.55, -.45), (-1, -.05), (-.62, .28))]; c = on_plane(cx, cy + ry * .08, o + rx * .7)
    for i in range(len(ring)): grid_part([np.array([ring[i], ring[(i + 1) % len(ring)]]), np.array([c, c])], [s_, s_], 'chest', mat, mirror)
gem(0, 0, .058, .125, .004, 4.2)
for y0, y1, x0, x1, w in ((.165, .075, .025, .105, .018), (.07, .02, .080, .150, .015), (-.075, -.085, .060, .135, .016), (-.155, -.185, .020, .085, .014)):   # claws of dark gold holding it
    horn_([on_plane(x0, y0 * .8, .012), on_plane((x0 + x1) / 2, (y0 + y1) / 2 + .02, .028), on_plane(x1, y1, -.015)], [w * .5, w, .001], 'chest', 5, .4, tuple(sn))
for k_, (y, x, rx, ry) in enumerate(((.20, .0, .018, .040), (.265, .0, .012, .030), (.32, .0, .009, .022), (-.19, .0, .014, .032), (-.25, .0, .009, .022))):
    p_, s2 = K.on(V(0, pc[1] + y - .03, .30), (0, .05, 1), .7)
    grid_part([np.array([p_ + V(0, ry, .006), p_ + V(rx, 0, .006), p_ + V(0, -ry, .006)]), np.array([p_ + V(0, 0, .020)] * 3)], [4.6] * 3, 'chest' if y < .2 else 'neck', 3, False)

CORE = pc.copy()
# ================= paint
def skin_paint(P, N):
    q = np.abs(P) * V(1, 0, 0) + P * V(0, 1, 1); n1, n2 = noise3(P, 6., 3), noise3(P, 55., 3); y = P[:, 1]
    front = smooth(.15, .7, N[:, 2] * .9 - N[:, 1] * .45 + (n1 - .5) * .4)
    c = mix(X('#121825'), X('#6d7789'), front * smooth(.8, 1.1, y))
    hd = np.linalg.norm((q - HC) * V(1, 1, .8), axis=1) / HS; face = smooth(.24, .16, hd)
    legm = smooth(.68, .52, y); fl = lambda p, n: np.c_[np.sign(p[:, 0]) * .05, -.5 * np.ones(len(p)) - smooth(.7, .4, p[:, 1]), -np.ones(len(p)) * smooth(.4, .7, p[:, 1])]
    fh, fid, fe = fur(K, P, N, lambda p: np.full(len(p), .055), fl, None, .085)
    sh, sid, se = scales(P, N, lambda p: np.where(p[:, 1] < .2, .020, .030), fl, amp=.17, seed=4)
    band_ = np.abs((y * 30 + n1) % 1. - .5); scute = smooth(.5, .3, band_) * smooth(.3, .7, N[:, 2]) * (y > .13)
    wr = noise3(P, 90., 3) - .5
    h_ = fh * (1 - legm) * (1 - face) + (sh * .8 + scute * .004) * legm + wr * .0035 * face + (n2 - .5) * .0008
    c = c * (1 + (np.where(legm > .5, sid, fid) - .5) * .35 * (1 - face))[:, None]; c = mix(c, c * .45, np.where(legm > .5, se, fe * (1 - face)) * .6)
    skinc = mix(X('#6b5442'), X('#3c3438'), smooth(.35, .75, n1)) * (1 + (sid - .5) * .6 + .25 * scute)[:, None]; c = mix(c, skinc, legm)
    d_eye = np.linalg.norm((q - EC) * V(.5, 1, .8), axis=1) / HS; lines = .5 + .5 * np.sin(d_eye * 420 + n1 * 5)
    fc = mix(X('#161218'), X('#40323a'), smooth(.45, .75, n1)) * (1 + wr * .7)[:, None]; cere = smooth(.05, .02, np.linalg.norm(q - h(.048, .035, .165), axis=1) / HS); fc = mix(fc, X('#6e5434'), cere)
    c = mix(c, fc, face); h_ = h_ + lines * .0022 * smooth(.11, .05, d_eye) * face; c = mix(c, X('#050406'), smooth(.082, .056, d_eye))
    d = np.linalg.norm((P - CORE) * V(1.35, .8, 1), axis=1); g = np.exp(-(d / .15) ** 2) * (N[:, 2] > -.1)
    vein = smooth(.90, .985, 1 - np.abs(noise3(P * V(1, .55, 1), 11., 2) - .5) * 3.2); g = np.clip(g ** 1.5 * .9 + vein * np.exp(-(d / .40) ** 2) * .8, 0, 1)
    c = mix(c, X('#5aa8e8'), g); ro = np.clip(.75 + .2 * (n2 - .5), .3, .9)
    return c, h_, ro, X('#6cc8ff') * (g * 1.0)[:, None]
def hard_paint(k, P, s, N, ed):
    n, n2 = noise3(P, 9., 3), noise3(P, 70., 3); code = np.floor(s + 1e-4); t = np.clip(s - code, 0, 1); tier = np.floor(code / 8 + 1e-4).astype(int); shade = (code % 8) / 7.; O = np.zeros((len(P), 3)); z0 = np.zeros(len(P))
    Q = np.abs(P) * V(1, 0, 0) + P * V(0, 1, 1); wd = np.linalg.norm(Q - WS, axis=1)
    x, y, z = np.abs(P[:, 0]) / HS, (P[:, 1] - HC[1]) / HS, (P[:, 2] - HC[2]) / HS
    #              0 lesser     1 median pale  2 greater      3 secondaries  4 primaries    5 storm back   6 pale breast  7 crest and tail
    #              0 small       1 small lower  2 medium       3 secondaries  4 primaries    5 storm back   6 pale breast  7 crest and tail
    root = np.array([X(h_) for h_ in ('#0d1426', '#1b2741', '#313f5c', '#48577a', '#3c4a6c', '#0d1322', '#8d97aa', '#101728')])
    tipc = np.array([X(h_) for h_ in ('#23345a', '#3c4f76', '#7887a4', '#e9eef6', '#dfe6f0', '#2e3a57', '#d6dde8', '#93a2bd')])
    at = np.array([.60, .60, .58, .56, .62, .80, .55, .80])
    if k in (4, 8):
        ti = np.clip(tier, 0, 7); c = mix(root[ti] * .65, root[ti], smooth(.05, .35, t)); c = mix(c, tipc[ti], smooth(at[ti] - .20, at[ti] + .16, t))
        c = c * (1 - .25 * smooth(.95, 1., t))[:, None]
        barb = noise3(np.c_[P[:, 0] + P[:, 1], P[:, 1] - P[:, 0], P[:, 2]] * V(1, .10, 1), 80., 2); c = c * (.80 + .38 * shade + .22 * (barb - .5) + .2 * (n - .5))[:, None]
        if k == 8: c = mix(c, X('#aab3c2'), np.where(ti[:, None] == 6, -.0, .28)[:, 0] if False else .26); c = np.where((ti == 6)[:, None], c * .6, c)
        tipglow = smooth(.62, .97, t) * (tier == 4) * smooth(2.25, 2.75, wd); c = mix(c, X('#55bfff'), tipglow)
        return c, (barb - .5) * .0036, .78 + .1 * barb, X('#2a9cff') * (tipglow * .65)[:, None]
    if k == 3:
        core = tier >= 0; core = s >= 4 if False else np.zeros(len(P), bool)
        r_ = np.linalg.norm((P - CORE) * V(1.6, .75, .4), axis=1); isc = (r_ < .2) & (np.abs(P[:, 0]) < .12) & (P[:, 2] > CORE[2] - .06)
        g = smooth(.55, .90, t); c = mix(X('#c8d0de'), X('#8fdcff'), g); e = X('#38a8ff') * (g * 1.1)[:, None]
        hot = smooth(.085, .01, r_); c[isc] = mix(X('#1668d8'), X('#d8f6ff'), hot)[isc]; e[isc] = (mix(X('#3aa4ff'), X('#e8fbff'), hot) * 1.25)[isc]
        return c, z0, .4 + z0, e
    if k == 1:  # grown horn: smoky at the root, warm amber along the beak, black hook, growth ridges
        c = mix(X('#4a3826'), X('#e0b266'), smooth(.09, .22, z) * smooth(.46, .30, z) + .35 * (n - .5)); c = mix(c, X('#0c0a0c'), np.maximum(smooth(.27, .40, z - .3 * y), smooth(-.05, -.25, z)))
        c = mix(c, X('#7d776c'), smooth(.62, .9, N[:, 1]) * smooth(-.1, -.3, z) * .35); ridge = np.sin((z + y * .5 + n * .03) * 210.) * (.4 + .6 * n)
        streak = noise3(P * V(3, 3, .7), 45., 2); c = c * (.72 + .5 * streak + .10 * ridge)[:, None]; return c, ridge * .0011 + (n2 - .5) * .0014, .46 + .25 * n2, O
    if k == 5:  # leather: lids, nostril, wrinkles
        c = mix(X('#0b0b10'), X('#2a2026'), smooth(.4, .8, n)); return c * (.8 + .4 * n2)[:, None], (noise3(P, 130., 2) - .5) * .004, .7 + z0, O
    if k == 9:  # amber eye
        d_ = np.hypot(z - .038, y - .040); hot = smooth(.070, .0, d_); c = mix(X('#d85a00'), X('#ffd84a'), hot); return c, z0, .1 + z0, mix(X('#e86400'), X('#ffcf40'), hot) * 1.2
    if k == 2:
        eye_ = (np.abs(y - .058) < .014) & (np.abs(z - .054) < .012) & (x > .09)
        tongue = (x < .04) & (y > -.12) & (y < -.05) & (z > .0) & (z < .28)
        c = mix(X('#3b3028'), X('#08070a'), smooth(.05, .35, t)); c = c * (.8 + .4 * n)[:, None]; c[tongue] = X('#5c1f2c'); c[eye_] = 1.; e = np.where(eye_[:, None], 1.0, 0.) * np.ones((len(P), 3))
        return c, (n2 - .5) * .001, np.where(tongue, .3, .28), e
    return np.tile(DEEP, (len(P), 1)), z0, .7 + z0, O
def sheet_paint(r, u, t, n, P): z = np.zeros(len(P)); return np.tile(NAVY, (len(P), 1)), z, z + .5, np.zeros((len(P), 3))
L.finish(out, skin_paint, hard_paint, sheet_paint, EYE, tex, res=.0095, tris=30000)
