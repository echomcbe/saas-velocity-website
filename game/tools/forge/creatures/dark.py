"""DARK. DUSKRYN, THE MOON'S SHADOW. The moon was lonely without a shadow, so she cut one out of the night sky.
A long-legged night prowler, part panther, part fox, part sighthound, wearing a mane of midnight with stars in it.
dark.py out.glb [tex]"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import beastlib as L; from beastlib import *
import json, kit, forge
from PIL import Image
name = 'dark'; out, tex = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 2048
K = L.init(name); X = hexc; K.alive = .6; K.eye_rough = .12; b = K.b; B = b.bone; rng = np.random.default_rng(7)
GLOW = '#3f5f8a'  # backdrop light
# materials: 3 moonlight (the hovering crescent), 4 velvet fur, 8 mane of night sky, 9 silver whiskers
EYE = dict(shape='slit', size=.085, tall=.78, iris=.97, glow=1.25, shine=.8, top='#14707e', low='#d4fbf6', ring='#03131a', white='#041018', pupil='#02090e')
# ================= ragged, soft edges for the sheets of the mane (alpha cut in the membrane texture)
def soft_write(path, bones, parts, quality=90):
    for p in parts:
        if p['name'] != 'membrane': continue
        S = p['color'].size[0]; R_ = len(K.sheets); yy, xx = np.mgrid[0:S, 0:S].astype(float) / S; a = np.ones((S, S))
        for r, q in enumerate(K.sheets):
            if q['r'] != 0: continue
            t = np.clip((yy * R_ - r - .02) / .96, 0, 1); u = np.clip((xx - .01) / .98, 0, 1); m = (yy * R_ >= r) & (yy * R_ < r + 1)
            g = np.random.default_rng(100 + r); k1, k2 = g.uniform(0, 1, 40), g.uniform(0, 1, 90)
            w = u + .025 * np.sin(t * 9 + r); s1 = np.interp(w * 9, np.arange(40) - 4, k1); s2 = np.interp(w * 31, np.arange(90) - 8, k2)
            keep = 1.03 - .52 * s1 - .26 * s2                                   # each strand ends at its own length
            gap = (np.abs(((w * 7 + s1) % 1.) - .5) < .10 * smooth(.30, .85, t))  # slits opening toward the ends
            edge = np.minimum(u, 1 - u) < (.04 + .16 * s2) * smooth(.05, .5, t)
            a = np.where(m, ((t < keep) & ~gap & ~edge).astype(float), a)
        p['color'] = Image.fromarray(np.dstack([np.asarray(p['color'].convert('RGB')), (a * 255).astype(np.uint8)]), 'RGBA')
    forge.write_glb(path, bones, parts, quality=84)
kit.write_glb = soft_write
# ================= skeleton
NB = V(0, 1.27, .64); K.nb = NB
TAIL = [V(0, 1.11, -.74), V(0, .99, -1.06), V(0, .90, -1.40), V(0, .95, -1.76), V(0, 1.15, -2.04), V(0, 1.45, -2.16)]; K.tail = TAIL
FR = [V(.165, 1.030, .450), V(.190, .665, .315), V(.188, .265, .465), V(.192, .085, .545)]; BK = [V(.150, 1.020, -.500), V(.205, .680, -.265), V(.200, .345, -.700), V(.202, .075, -.600)]; K.fr, K.bk = FR, BK
HC = V(0, 1.585, .900)
B('root', None, [0, 0, 0]); B('hips', 'root', [0, 1.08, -.50]); B('spine', 'hips', [0, 1.08, -.08]); B('chest', 'spine', [0, 1.10, .36]); B('neck', 'chest', NB); p_ = 'hips'
for i in range(5): p_ = B(f'tail{i}', p_, TAIL[i])
for q, c_ in ((-1, 'L'), (1, 'R')): m = V(q, 1, 1); B('fa' + c_, 'chest', FR[0] * m); B('fb' + c_, 'fa' + c_, FR[1] * m); B('fc' + c_, 'fb' + c_, FR[2] * m); B('ba' + c_, 'hips', BK[0] * m); B('bb' + c_, 'ba' + c_, BK[1] * m); B('bc' + c_, 'bb' + c_, BK[2] * m)
H = .60; K.H = H; K.hc = HC; h = K.h
B('head', 'neck', h(0, -.10, -.12)); B('jaw', 'head', h(0, -.11, .02))
# ---- trunk: deep chest, high withers, a supple dipping back, small tucked waist, round haunch
b.ell('chest', [0, 1.035, .385], [.190, .255, .295], .08); b.ell('chest', [0, .915, .520], [.130, .165, .165], .07, rot(22, 0, 0)); b.ell('chest', [0, 1.195, .340], [.120, .125, .230], .09)
b.cap('spine', [0, 1.085, .12], [0, 1.085, -.32], .150, .122, .10); b.ell('hips', [0, 1.075, -.510], [.165, .180, .245], .09, rot(-12, 0, 0))
# ---- neck: strong and arched
b.chain(['chest', 'neck', 'neck'], [V(0, 1.11, .46), V(0, 1.30, .66), V(0, 1.47, .77), HC + V(0, -.05, -.06)], [.170, .125, .102, .095], .08)
b.cap('neck', [0, 1.05, .60], [0, 1.40, .84], .095, .060, .06); b.cap('neck', [0, 1.34, .58], [0, 1.60, .80], .075, .055, .06)
# ---- forelegs: big shoulders, long clean forearms
b.ell('chest', [.120, 1.140, .420], [.072, .215, .135], .045, rot(28, 0, 8)); b.ell('faR', [.170, .930, .455], [.092, .170, .140], .04, rot(20, 0, 6)); b.ell('faR', [.165, .880, .355], [.066, .165, .085], .03, rot(30, 0, 4))
b.cap('faR', FR[0], FR[1], .086, .055, .04); b.ell('fbR', FR[1] + V(0, .015, -.030), [.040, .052, .045], .035)
b.ell('fbR', lerp(FR[1], FR[2], .25) + V(.004, 0, .012), [.064, .165, .074], .03, rot(-21, 0, 0)); b.cap('fbR', FR[1], FR[2], .056, .042, .03)
b.ell('fcR', FR[2], [.048, .048, .052], .03); b.cap('fcR', FR[2], FR[3], .043, .056, .03)
# ---- hind legs: long thigh, sharp hock
b.ell('baR', lerp(BK[0], BK[1], .36) + V(.008, 0, -.008), [.098, .255, .175], .045, rot(-33, 0, 5)); b.cap('baR', BK[0], BK[1], .100, .058, .045); b.cap('baR', BK[0] + V(0, -.04, -.115), BK[1] + V(0, -.03, -.085), .070, .030, .04)
b.ell('bbR', lerp(BK[1], BK[2], .25) + V(.004, .004, -.018), [.058, .085, .165], .03, rot(-38, 0, 0)); b.cap('bbR', BK[1], BK[2], .050, .032, .03); b.cap('bbR', lerp(BK[1], BK[2], .35) + V(0, .035, -.048), BK[2] + V(0, .025, -.026), .018, .015, .018)
b.ell('bcR', BK[2], [.037, .048, .052], .02); b.cap('bcR', BK[2], BK[3], .038, .050, .025)
# ---- big soft paws, claws sheathed
K.claws = []; K._paw('fcR', V(FR[3][0] + .004, 0, FR[3][2] + .03), .112, 4); K._paw('bcR', V(BK[3][0] + .002, 0, BK[3][2] + .03), .100, 4)
b.chain([f'tail{min(i, 4)}' for i in range(6)], [V(0, 1.11, -.60)] + TAIL[1:], [.100, .070, .058, .050, .040, .022], .07)
# ================= head: fine fox and panther face, closed mouth
def E(bn, c, r, k=.03, R=None): b.ell(bn, h(*c), np.array(r) * H, k * H, R)
def C(bn, a, c, ra, rb, k=.03): b.cap(bn, h(*a), h(*c), ra * H, rb * H, k * H)
E('head', (0, .020, -.010), (.180, .165, .200), .09)
C('head', (0, -.030, .100), (0, -.078, .385), .100, .046, .06)      # muzzle
C('head', (0, .058, .130), (0, -.040, .405), .052, .026, .04)       # nose bridge
C('jaw', (0, -.128, .060), (0, -.135, .330), .060, .027, .03)       # chin
E('jaw', (0, -.130, .010), (.105, .060, .110), .05)
E('head', (.105, -.070, .030), (.095, .092, .125), .06)             # cheek
E('head', (.048, -.082, .280), (.050, .045, .075), .025)            # whisker pad
E('head', (0, -.060, .420), (.044, .032, .034), .016)               # nose
C('head', (.030, .082, .200), (.170, .075, .060), .030, .024, .04)  # brow
b.cut('head', h(.030, -.062, .456), np.array([.014, .010, .016]) * H, .006 * H, rot(0, 30, 0))
K.eye(at=(.110, .006, .165), look=(.52, .02, .85), size=.074, upper=35, lower=34, tilt=19, bulge=.80)
EC, ER = K.ec, K.er
# ================= ears: tall, swept back, running into the mane
K.ear(h(.105, .105, -.020), h(.255, .560, -.235), .100, 'head', depth=.45, face=(.25, -.1, 1), inner=2, outer=3, curve=.16)
def part(pts, rad, mat, bone, mirror=True, flat=1., up=(0, 0, 1), n=18, seg=8):
    q = sweep(pts, np.array(rad, float), n=n, seg=seg, up=up); K.parts.append((q if flat == 1. else flatten(q, flat), mat, bone, mirror))
part([h(.085, .095, -.030), h(.150, .255, -.085), h(.210, .420, -.160), h(.255, .560, -.240)], [.030, .020, .012, .001], 4, 'head', True, .5, (.3, 0, 1), n=18)   # thick back rim
part([h(.150, .100, -.010), h(.215, .250, -.050), h(.245, .410, -.140), h(.256, .560, -.235)], [.020, .014, .009, .001], 4, 'head', True, .5, (.3, 0, 1), n=18)
# whiskers and brow feelers: fine silver
for dy, dz, ln, lift_ in ((-.075, .315, .34, .04), (-.095, .285, .28, -.03), (-.060, .330, .24, .11)):
    p = h(.068, dy, dz); part([p, p + V(.085, .01 + lift_ * .2, -.02) * ln * 2.2, p + V(.15, lift_, -.13) * ln * 2., p + V(.17, lift_ - .06, -.30) * ln * 1.9], [.0032, .0022, .0014, .0003], 9, 'head', n=16, seg=4)
# ================= soft locks
A_ = K.b.arrays(); vv, ff = polygonise(A_, V(-.6, 0, -2.4), V(.6, 2.0, 1.4), .015)
names_ = [q[0] for q in K.b.bones]; bi_ = {q: i for i, q in enumerate(names_)}; pair_ = lambda q, c_: bi_[q[:-1] + c_] if q[-1] in 'LR' and q[:-1] + 'R' in bi_ else bi_[q]; side_ = np.array([[pair_(q, 'L'), pair_(q, 'R')] for q in names_])
def lay(pts, wd, mat, root_, flat, up, rows=5, bones=None, mirror=None):
    """Soft locks: a low tent of three rows, smooth shaded, curving along the lock."""
    if bones is None: bones = [names_[i] for i in np.argmax(skin(A_, root_, len(K.b.bones), side_), 1)]
    for i in range(len(pts)):
        C_ = catmull(pts[i], rows); T_ = np.gradient(C_, axis=0); T_ /= np.linalg.norm(T_, axis=1, keepdims=True) + 1e-9
        A2 = np.cross(T_, up[i]); A2 /= np.linalg.norm(A2, axis=1, keepdims=True) + 1e-9; B2 = np.cross(A2, T_); t01 = np.linspace(0, 1, rows); r_ = np.interp(t01, [0, .25, .5, .75, 1], [.60, 1., .80, .46, .02]) * wd[i]
        v = np.stack([C_ + A2 * r_[:, None], C_ + B2 * r_[:, None] * flat * .9, C_ - A2 * r_[:, None]], 1)
        v = np.vstack([v.reshape(-1, 3), C_[-1] + T_[-1] * .004]); t = np.r_[np.repeat(t01, 3), 1.]; f = []
        for k in range(rows - 1):
            for j in range(3): m_ = (j + 1) % 3; p, q_, m, o = k * 3 + j, k * 3 + m_, (k + 1) * 3 + j, (k + 1) * 3 + m_; f += [[p, m, q_], [q_, m, o]]
        K.parts.append(((v, np.array(f), t), int(mat), bones[i], bool(root_[i, 0] > .035) if mirror is None else mirror))
def coat(seed, spacing, pick, flow, ln, wk, lift, droop=.2, var=.3, mat=4, flat=.34, spread=.14):
    """Locks over every part of the skin that pick() chooses, lying along flow."""
    sd, _ = scatter(vv, ff, lambda P: np.full(len(P), spacing), seed); sd = sd[sd[:, 0] > -.01]; n = grads(A_, sd); sd_i = pick(sd, n); sd, n = sd[sd_i], n[sd_i]; m = len(sd); r = np.random.default_rng(seed)
    Ln = (ln(sd) if callable(ln) else np.full(m, ln)) * r.uniform(1 - var, 1 + var, m)
    fl = flow(sd) if callable(flow) else np.tile(np.array(flow, float), (m, 1)); fl = fl / np.linalg.norm(fl, axis=1, keepdims=True)
    d = fl - n * (fl * n).sum(1, keepdims=True) * .9; d += np.cross(n, d) * r.normal(0, spread, (m, 1)); d /= np.linalg.norm(d, axis=1, keepdims=True) + 1e-9
    wd = wk * np.clip(Ln, .05, .30); down = V(0, -1, 0)
    p0 = sd - n * (wd * .5)[:, None] - d * (wd * .5)[:, None]
    p1 = sd + d * (Ln * .32)[:, None] + n * (Ln * lift * .6 + wd * .30)[:, None]
    p2 = sd + d * (Ln * .66)[:, None] + n * (Ln * lift * .85 + wd * .2)[:, None] + down * (droop * Ln * .25)[:, None]
    p3 = sd + d * (Ln * .98)[:, None] + n * (Ln * lift)[:, None] + down * (droop * Ln * .55)[:, None] + np.cross(n, d) * r.normal(0, .10, (m, 1)) * Ln[:, None]
    for p_, cl in ((p1, .5), (p2, .6), (p3, .4)):
        for _ in range(2): f_ = field(A_, p_); p_ += grads(A_, p_) * np.clip(wd * cl - f_, 0, None)[:, None]
    lay(np.stack([p0, p1, p2, p3], 1), wd, mat, sd, flat, n); return m
def hd_of(P): return (np.abs(P) * V(1, 0, 0) + P * V(0, 1, 1) - HC) / H
def off_head(P, r=.34): return np.linalg.norm(hd_of(P), axis=1) > r
# short velvet where the light catches the outline: back, haunch, thighs, lower legs
coat(3, .060, lambda P, N: (N[:, 1] > -.2) & (P[:, 2] < .30) & (P[:, 2] > -.95) & (P[:, 1] > .80), (0, -.30, -1), .085, .22, .12, mat=4)
coat(5, .070, lambda P, N: (N[:, 2] < -.30) & (P[:, 1] > .55) & (P[:, 1] < 1.0) & (P[:, 2] < -.25), (0, -.75, -1), .17, .15, .16, .3)   # trousers
coat(6, .040, lambda P, N: (np.abs(P[:, 0]) > .08) & (P[:, 1] > .55) & (P[:, 1] < .82) & (P[:, 2] > .10) & (P[:, 2] < .50) & (N[:, 2] < -.45), (0, -.8, -1), .24, .11, .22, .35)   # elbow feathering
coat(8, .040, lambda P, N: (P[:, 1] < .46) & (P[:, 1] > .20) & (N[:, 2] < -.55) & (P[:, 2] > -.1), (0, -1, -.6), .11, .13, .25, .3)
coat(9, .045, lambda P, N: (P[:, 1] < .50) & (P[:, 1] > .26) & (N[:, 2] < -.55) & (P[:, 2] < -.1), (0, -1, -.6), .10, .13, .22, .3)
# cheek ruff: soft points swept back from the jaw
def cheek(P, N): q = hd_of(P); return (np.linalg.norm(q * V(1, 1.1, .9), axis=1) < .30) & (q[:, 2] < .075) & (q[:, 2] > -.16) & (q[:, 0] > .09) & (q[:, 1] < -.005)
coat(11, .026, cheek, (.45, -.30, -1), .17, .16, .34, .15, .35, 4, .34, .08)
def crown(P, N): q = hd_of(P); return (np.linalg.norm(q, axis=1) < .28) & (q[:, 2] < .02) & (q[:, 1] > .08)
coat(12, .030, crown, (.1, .25, -1), .21, .17, .20, .05, .35, 8)
# chest ruff, high on the sides so the crescent stays clear
coat(13, .045, lambda P, N: (P[:, 2] > .28) & (P[:, 2] < .62) & (np.abs(P[:, 0]) > .12) & (P[:, 1] > .84) & (P[:, 1] < 1.25) & (N[:, 2] < .45), (.1, -.55, -1), .16, .17, .18, .3)
# nape and shoulder cloak
def capepick(P, N): return (P[:, 2] > .16) & (P[:, 2] < .86) & (N[:, 1] * .8 - N[:, 2] * .5 > .05) & (P[:, 1] > 1.14) & off_head(P, .29)
coat(14, .048, capepick, lambda P: np.c_[np.sign(P[:, 0]) * .12, np.full(len(P), -.05), np.full(len(P), -1.)], .34, .15, .24, .2, .35, 8)
coat(15, .060, capepick, (.05, .22, -1), .46, .10, .30, .1, .3, 8, spread=.2)
# ================= THE MANE: a piece of the night sky, streaming from the head over the shoulders and far behind
def sheet3(path, width, bone, up=(1, 0, 0), U=34, K_=5, ph=0.):
    """One flowing sheet: a centre path, a width profile, a gentle twist."""
    C_ = catmull(path, U); T_ = np.gradient(C_, axis=0); T_ /= np.linalg.norm(T_, axis=1, keepdims=True); t = np.linspace(0, 1, U)
    S_ = np.cross(T_, np.array(up, float)); S_ /= np.linalg.norm(S_, axis=1, keepdims=True); N_ = np.cross(S_, T_); w = np.interp(t, [0, .2, .55, 1], [width * .35, width, width * .85, width * .30])
    cur = [C_ + S_ * (w * q)[:, None] + N_ * (abs(q) * w * .35 * np.sin(t * 7 + ph))[:, None] for q in (-1., 0., 1.)]
    K.sheet(cur, [bone] * 3, 0., 0., 0, U, K_, end=1.)
def stream(path, count, ln_w, spread, bone_at, mat=8, seed=1, wave=.05, flat=.30, rows=9, mirror=True):
    """Long hair streaming along a guide path, each lock starting a little further on."""
    r = np.random.default_rng(seed); G_ = catmull(path, 60); pts, wd, up, rt, bn = [], [], [], [], []
    for i in range(count):
        a = r.uniform(0, .55) ** 1.3; e = min(1., a + r.uniform(.30, .60)); idx = np.linspace(a, e, 4) * 59; P_ = np.array([G_[int(j)] * (1 - j % 1) + G_[min(59, int(j) + 1)] * (j % 1) for j in idx])
        o = r.normal(0, 1, 3) * np.array(spread); ph = r.uniform(0, 6.28); wv = np.c_[np.sin(ph + np.arange(4) * 2.1) * .4, np.sin(ph + np.arange(4) * 2.1), np.zeros(4)] * wave
        P_ = P_ + o * np.array([.35, .75, 1.05, 1.45])[:, None] + wv * np.array([0, .6, 1, 1])[:, None]
        pts.append(P_); wd.append(ln_w * r.uniform(.55, 1.35)); up.append(unit(V(1, r.normal(0, .5), r.normal(0, .3)))); rt.append(P_[0]); bn.append(bone_at(a, P_[0]))
    lay(np.array(pts), np.array(wd), mat, np.array(rt), flat, np.array(up), rows, bn, mirror)
def mane_bone(a, p): return 'head' if p[2] > .82 and p[1] > 1.55 else 'neck' if p[2] > .50 else 'chest' if p[2] > -.05 else 'spine'
# guide waves, from the top crest down to the shoulder drape
M1 = [V(.035, 1.740, .890), V(.065, 1.890, .600), V(.085, 1.800, .240), V(.100, 1.660, -.100), V(.110, 1.770, -.460), V(.105, 2.000, -.720)]
M2 = [V(.075, 1.680, .820), V(.155, 1.700, .520), V(.215, 1.540, .220), V(.240, 1.400, -.140), V(.250, 1.470, -.520), V(.230, 1.660, -.920)]
M3 = [V(.100, 1.560, .760), V(.195, 1.470, .540), V(.265, 1.270, .320), V(.300, 1.135, .020), V(.320, 1.175, -.340), V(.300, 1.360, -.720)]
M4 = [V(.090, 1.430, .760), V(.185, 1.260, .620), V(.255, 1.040, .430), V(.300, .910, .150), V(.335, .940, -.150)]
sheet3(M1, .150, 'chest', ph=0.); sheet3(M2, .155, 'chest', up=(1, .7, 0), ph=2.); sheet3(M3, .135, 'chest', up=(1, .45, 0), ph=4.); sheet3(M4, .085, 'chest', up=(1, .2, 0), ph=1.)
sheet3([V(.050, 1.650, .760), V(.080, 1.720, .420), V(.120, 1.560, .060), V(.135, 1.520, -.320), V(.140, 1.700, -.640), V(.125, 1.920, -.800)], .120, 'chest', ph=3.)
for i, (path, n_, w_, spr) in enumerate(((M1, 70, .042, (.030, .060, .040)), (M2, 80, .042, (.035, .065, .040)), (M3, 70, .038, (.030, .055, .040)), (M4, 36, .032, (.025, .045, .035)))):
    stream(path, n_, w_, spr, mane_bone, seed=20 + i)
    stream(path, n_ // 3, w_ * .30, np.array(spr) * 2.0, mane_bone, seed=30 + i, wave=.10, flat=.2)   # loose smoke-like wisps
# ================= the tail: long, full and flowing
def tail_bone(a, p): zs = [t_[2] for t_ in TAIL]; return f'tail{max(0, min(4, sum(p[2] < z for z in zs) - 1))}'
TL = TAIL + [V(0, 1.78, -2.20), V(0, 2.02, -2.38)]
def tpath(dx, dy, dz, grow=1.): return [p + V(dx, dy, dz) * grow * w for p, w in zip(TL, (.15, .55, .90, 1.05, 1.05, .95, .60, .10))]
for i, (off, w_, ph) in enumerate(((( .030, .15, -.02), .15, 0.), ((.135, -.01, 0), .14, 2.), ((.055, -.17, .02), .13, 4.))):
    pth = tpath(*off); tt = catmull(pth, 7)
    for k_, (a, e) in enumerate(((0, 4), (2, 7))): sheet3(list(tt[a:e]), w_ * (1 - .1 * k_), f'tail{1 + 2 * k_}', up=(1, off[1] * 3, 0), U=24, ph=ph + k_)
def tstream(seed, count, wk, spread, lmin, lmax, wave, flat=.3):
    r = np.random.default_rng(seed); G_ = catmull(TL, 60); pts, wd, up, rt, bn = [], [], [], [], []
    for i in range(count):
        a = r.uniform(.04, .82); e = min(1., a + r.uniform(lmin, lmax)); P_ = G_[(np.linspace(a, e, 4) * 59).astype(int)]; ang = r.uniform(0, 6.283); o = V(np.sin(ang), np.cos(ang), 0) * spread * r.uniform(.4, 1.25) * (.55 + np.sin(np.pi * min(1, e * .95)))
        o[0] = abs(o[0]); P_ = P_ + o * np.array([.15, .60, .95, 1.10])[:, None] + V(0, 1, 0) * np.sin(r.uniform(0, 6) + np.arange(4) * 2.)[:, None] * wave * np.array([0, .7, 1, 1])[:, None]
        pts.append(P_); wd.append(wk * r.uniform(.6, 1.35)); up.append(unit(V(np.cos(ang), np.sin(ang), .1))); rt.append(P_[0] + V(.05, 0, 0)); bn.append(tail_bone(a, P_[0]))
    lay(np.array(pts), np.array(wd), 8, np.array(rt), flat, np.array(up), 9, bn, True)
tstream(41, 150, .046, .150, .18, .40, .04); tstream(42, 55, .013, .260, .20, .45, .08, .2)
# ================= a thin crescent of moonlight hovering behind the shoulders
MC = V(0, 2.115, .02); B('halo', 'chest', MC)
part([MC + V(0, np.sin(np.radians(a)), -np.cos(np.radians(a))) * .215 for a in np.linspace(-150, 70, 9)], [.0008, .018, .033, .040, .033, .018, .0008], 3, 'halo', False, .35, (1, 0, 0), n=48, seg=10)
# ================= moonlight lines
L.line([h(.028, .100, .235), h(.085, .112, .175), h(.140, .100, .085), h(.170, .085, -.015)], .0075, 1.0)                    # brow
L.line([h(.150, -.012, .150), h(.170, -.035, .060), h(.185, -.045, -.040)], .006, .8)                                      # below the eye
L.line([V(.20, 1.19, .50), V(.27, 1.13, .39), V(.27, .99, .35), V(.25, .87, .40), V(.22, .78, .42)], .0125, 1.0)           # shoulder sweep
L.line([V(.25, .80, .355), V(.26, .62, .37), V(.255, .44, .44), V(.25, .27, .50), V(.245, .14, .57)], .0085, .9)           # foreleg
L.line([V(.28, 1.07, -.42), V(.29, .90, -.40), V(.27, .74, -.30)], .009, .7)                                               # haunch
# ================= paint
SILVER, TEAL, MOON = X('#cfe0f2'), X('#3fd6cc'), X('#eaf4ff')
def mir(P): return np.abs(P) * V(1, 0, 0) + P * V(0, 1, 1)
def stars(P, cell=.052, seed=1, frac=.55):
    """Tiny silver stars on a jittered grid: returns brightness 0..1."""
    Q = P / cell; c = np.floor(Q).astype(np.int64); best = np.zeros(len(P))
    hs = lambda a: (((c[:, 0] * 73856093) ^ (c[:, 1] * 19349663) ^ (c[:, 2] * 83492791) ^ (a * 2654435761)) % 100003) / 100003.
    j = np.stack([.25 + .5 * hs(seed + i) for i in range(3)], 1); d = np.linalg.norm((Q - c - j) * cell, axis=1); big = hs(seed + 5); on = hs(seed + 7) < frac
    rad = .0050 + .0085 * big ** 3; return smooth(rad, rad * .35, d) * on * (.45 + .55 * big)
def crescent(P, N):
    """The moon on the chest: horns up, thick at the bottom. Returns coverage and its distance field."""
    x, y = P[:, 0], P[:, 1]; wob = (noise3(P, 30., 3) - .5) * .008
    d1 = np.hypot(x, y - 1.045) - .170; d2 = np.hypot(x, y - 1.130) - .160; d = np.maximum(d1, -d2) + wob
    on = smooth(.004, -.004, d) * smooth(.45, .62, P[:, 2]) * (N[:, 2] > -.15) * (y < 1.22); return on, d
def skin_paint(P, N):
    q = mir(P); n1, n2 = noise3(P, 3.5, 4), noise3(P, 45., 3); y = P[:, 1]; hd = (q - HC) / H; ih = smooth(.50, .38, np.linalg.norm(hd * V(1, 1.05, .85), axis=1))
    flow = lambda p, n: np.where((np.linalg.norm((np.abs(p) * V(1, 0, 0) + p * V(0, 1, 1) - HC) / H, axis=1) < .45)[:, None], np.c_[np.sign(p[:, 0]) * .5, -.1 * np.ones(len(p)), -np.ones(len(p))], np.c_[np.sign(p[:, 0]) * .08, -.25 - 1.7 * smooth(.9, .55, p[:, 1]), -np.ones(len(p)) * (1 - .75 * smooth(.9, .55, p[:, 1]))])
    fh, fid, fe = fur(K, P, N, lambda p: np.where(np.linalg.norm((np.abs(p) * V(1, 0, 0) + p * V(0, 1, 1) - HC) / H, axis=1) < .45, .016, .030), flow, 1., .075, long=3.0)
    lit = smooth(-.3, 1., N[:, 1] * .85 + N[:, 2] * .25 + (n1 - .5) * .9)
    c = mix(X('#070a14'), X('#18233f'), lit); c = c * (1 + (fid - .5) * .60)[:, None]; c = mix(c, c * .45, fe * .55)
    sheen = smooth(.55, .95, noise3(P * V(1.4, 1, .5), 26., 3)) * smooth(.1, .9, N[:, 1] + .2); c = mix(c, X('#31497a'), sheen * .45)
    ro = .66 + .16 * (n2 - .5); h_ = fh * (1 - .6 * ih) + (n2 - .5) * .0008; e = np.zeros((len(P), 3))
    # face: soft pale mask round the eyes, dark nose leather, closed mouth
    de = np.linalg.norm(q - EC, axis=1) / ER; lid = smooth(1.85, 1.30, de); c = mix(c, X('#02040a'), lid)
    liner = smooth(1.34, 1.22, de) * smooth(1.04, 1.12, de); c = mix(c, X('#9fc4dc'), liner * .55 * ih)
    nose = smooth(.066, .052, np.linalg.norm((hd - V(0, -.058, .425)) * V(1, 1.35, 1.1), axis=1) + (noise3(P, 60., 2) - .5) * .008)
    c = mix(c, X('#05060a'), nose); ro = lerp(ro, .22, nose); h_ = h_ * (1 - nose) + nose * (noise3(P, 140., 2) - .5) * .0012
    c = mix(c, X('#010206'), smooth(.022, .012, np.linalg.norm((hd - V(.030, -.062, .450)) * V(1, 1.5, 1), axis=1)))
    ym = -.108 - .06 * np.clip(.30 - hd[:, 2], -.1, .3) * .9 + .022 * smooth(.14, .06, hd[:, 2])
    mouth = smooth(.008, .002, np.abs(hd[:, 1] - ym)) * (hd[:, 2] > .07) * (hd[:, 2] < .43) * ih; c = mix(c, X('#010207'), mouth); h_ = h_ - mouth * .002
    pale = smooth(.02, -.03, hd[:, 1] - ym) * (hd[:, 2] > .04) * ih; c = mix(c, X('#586a8c'), pale * .7)
    bar = smooth(.028, .008, np.abs(hd[:, 0])) * smooth(.02, .10, hd[:, 2]) * smooth(.36, .20, hd[:, 2]) * (hd[:, 1] > -.02); c = mix(c, X('#3b5580'), bar * .55 * ih)
    # moonlight lines
    g = np.zeros(len(P)); halo = np.zeros(len(P))
    for c_, w, gl in L.LINES:
        t = np.linspace(.03, .97, len(c_)); wt = w * np.sin(np.pi * t) ** .55; d, i = cKDTree(c_).query(q); d = d + (n2 - .5) * .002
        g = np.maximum(g, smooth(1.05, .55, d / wt[i]) * gl); halo = np.maximum(halo, smooth(4.5, 1., d / wt[i]) * gl)
    c = mix(c, X('#274a72'), halo * .35); c = mix(c, SILVER, g); e = e + X('#9fd4f0') * (g * .42)[:, None]
    # the crescent moon on the chest
    on, d = crescent(P, N); ring = smooth(.030, .006, np.abs(d)) * (1 - on) * smooth(.45, .62, P[:, 2]) * (y < 1.22) * (N[:, 2] > -.15)
    crat = noise3(P, 24., 4); moon = mix(X('#9fb4cf'), X('#f2f8ff'), smooth(.30, .68, crat)); moon = moon * (.9 + .2 * fid)[:, None]
    c = mix(c, X('#2c5a7c'), ring * .5); c = mix(c, moon, on); e = e + moon * (on * .36)[:, None] + TEAL * (ring * .035)[:, None]
    # toes catch a little moonlight
    toe = smooth(.075, .02, y) * smooth(.3, .9, N[:, 2]); c = mix(c, X('#3c5078'), toe * .5)
    return c, h_, np.clip(ro, .15, .9), e
def night(P, s, deep=1.):
    """Colour of the night-sky mane: blue-black at the root, deep blue within, moon-washed at the ends, stars inside."""
    n, n2, neb = noise3(P, 2.6, 4), noise3(P * V(1, 2.4, .5), 30., 3), noise3(P + 11, 4.5, 4)
    c = mix(X('#03050f'), X('#0b1a40'), smooth(.02, .42, s + (n - .5) * .5)); c = mix(c, X('#1d4272'), smooth(.45, .85, s + (n - .5) * .7)); c = mix(c, X('#7fa6d0'), smooth(.80, 1.02, s + (n2 - .5) * .5) * .8)
    c = c * (.62 + .76 * n2)[:, None]; cloud = smooth(.52, .75, neb); c = mix(c, X('#175a6c'), cloud * .55)
    st = stars(P, .050, 1, .50) * smooth(.05, .25, s); st2 = stars(P, .024, 9, .16) * .55
    k = np.clip(st + st2, 0, 1); c = mix(c, MOON, k)
    e = MOON * (k * 1.05)[:, None] + X('#1a4a86') * (smooth(.45, .9, s) * .10 * deep)[:, None] + X('#1f7c84') * (cloud * .08)[:, None]
    return c, (n2 - .5) * .003, e
def hard_paint(k, P, s, N, ed):
    n, n2 = noise3(P, 8., 3), noise3(P * V(1, .5, .5), 60., 3); z = np.zeros(len(P))
    if k == 4:
        hd = (mir(P) - HC) / H; lit = smooth(-.2, 1., N[:, 1] + (n - .5) * .6)
        c = mix(X('#060912'), mix(X('#131d36'), X('#24365c'), lit), smooth(.05, .55, s)); c = mix(c, X('#6f8dbb'), smooth(.62, 1., s + (n2 - .5) * .5) * .75); c = c * (.70 + .6 * n2)[:, None]
        e = X('#1c4a80') * (smooth(.75, 1., s) * .05)[:, None]
        return c, (n2 - .5) * .003, .66 + .1 * n, e
    if k == 8: c, hm, e = night(P, s); return c, hm, .62 + .2 * n, e
    if k == 3: c = mix(X('#bfe4f4'), X('#ffffff'), smooth(.35, .7, n)); return c, z, .4 + z, mix(X('#7fc8e8'), X('#f4fcff'), smooth(.3, .7, n)) * .95
    if k == 9: return mix(X('#6c84a8'), X('#f0f7ff'), smooth(0, .7, s)), z, .4 + z, SILVER * (s * .22)[:, None]
    return np.tile(X('#080b14'), (len(P), 1)), z, .6 + z, np.zeros((len(P), 3))
def sheet_paint(r, u, t, n, P):
    r, u, t = [np.broadcast_to(np.asarray(q), (len(P),)) for q in (r, u, t)]; w = noise3(P, 50., 3); strand = noise3(np.c_[u * 26, t * 1.6, r * 7], 1., 3)
    c, hm, e = night(P, t * .85); c = c * (.55 + .9 * strand)[:, None]; hm = (strand - .5) * .006; ro = .68 + .1 * w
    ear_in = r == 2; ear_out = r == 3
    if ear_in.any():
        inner = mix(X('#0c1830'), X('#2b6f80'), smooth(.55, .05, np.abs(u - .5) * 2) * smooth(.0, .35, t) * smooth(.95, .45, t)); inner = inner * (.7 + .6 * strand)[:, None]
        c[ear_in] = inner[ear_in]; e = e.copy(); e[ear_in] = (X('#1f8a92') * (.12 * smooth(.6, .1, np.abs(u - .5) * 2) * smooth(.8, .3, t))[:, None])[ear_in]
    if ear_out.any():
        outer = mix(X('#0a1022'), X('#1b2a4c'), smooth(.0, .8, t + (w - .5) * .3)) * (.75 + .5 * strand)[:, None]
        rim = smooth(.80, .97, np.abs(u - .5) * 2); outer = mix(outer, X('#7f9fc8'), rim * .6); c[ear_out] = outer[ear_out]; e[ear_out] = (X('#1f4a80') * (rim * .08)[:, None])[ear_out]
    return c, hm, ro, e
K.finish(out, skin_paint, hard_paint, sheet_paint, EYE, tex, res=.0075, tris=40000, head_tex=2.2); json.dump(dict(H=float(K.H), hc=[float(q) for q in K.hc]), open(out + '.json', 'w'))
