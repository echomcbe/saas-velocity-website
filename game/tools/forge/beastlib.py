"""Shared building blocks for the ring creatures. Import as L; call L.init(seed) first. Every creature lives in its own file in creatures/."""
from kit import *
import json
K = None; LINES, SPOTS = [], []
def init(seed): 
    global K
    K = Kit(sum(map(ord, seed))); K.eye_rough = .32; LINES.clear(); SPOTS.clear(); return K
# ================= building blocks
def fin(pts, wid, bone, mat=7, flat=.16, up=(0, 0, 1), mirror=True, n=26, seg=12): K.parts.append((flatten(sweep(pts, np.array(wid, float), n=n, seg=seg, up=up), flat), mat, bone, mirror))
def lick(p, d, L_, w, bone, nrm, mirror=True, b=1., mat=3, flat=.30, n=20): d = unit(d); s_ = unit(np.cross(nrm, d)) * b * L_; fin([p - d * w * .5, p + d * L_ * .28 + s_ * .09, p + d * L_ * .64 - s_ * .06, p + d * L_ + s_ * .10], [w * .55, w, w * .66, .003], bone, mat, flat, tuple(nrm), mirror, n)
def leaf(p, d, L_, w, bone, nrm, mirror=True, mat=3, droop=.12): d = unit(d); fin([p, p + d * L_ * .38 + V(0, .02, 0) * L_, p + d * L_ * .74, p + d * L_ - V(0, droop, 0) * L_], [w * .20, w, w * .62, .002], bone, mat, .14, tuple(nrm), mirror, 12, 8)
def line(pts, w, glow=1.): LINES.append((K.proj(catmull(pts, 90)), w, glow))
def arc(c, r, a0, a1, n=9, ax=(1, 0, 0), ay=(0, 1, 0)): a = np.radians(np.linspace(a0, a1, n)); return np.asarray(c, float) + r * (np.cos(a)[:, None] * V(*ax) + np.sin(a)[:, None] * V(*ay))
def orb(c, r, bone, mat=3, mirror=True): t = np.linspace(-1, 1, 9); K.hard(np.asarray(c) + np.c_[t * 0, t * r, t * 0], np.sqrt(np.clip(1 - t * t, .0004, 1)) * r, mat, bone, mirror, n=14, seg=14)
def wingb(a, e, w): [K.b.bone(n + c, q if q == 'chest' else q + c, p * V(s_, 1, 1)) for s_, c in ((-1, 'L'), (1, 'R')) for n, q, p in (('wa', 'chest', a), ('wb', 'wa', e), ('wc', 'wb', w))]
def cuff(p, d, r, n, L_, bone, back=(0, 0, -1), mat=7):
    for i in range(n): a = lerp(-1.25, 1.25, i / max(1, n - 1)); o = V(np.sin(a), 0, 0) + V(*back) * np.cos(a); fin([p + o * r * .3 - V(*d) * .03, p + o * (r + L_ * .25) + V(*d) * L_ * .35, p + o * (r + L_ * .62) + V(*d) * L_], [L_ * .16, L_ * .15, .002], bone, mat, .35, tuple(o))
OUTL = dict(  # mask outlines in (forward, up); m is the muzzle tip
    full=lambda m: [(m + .20, -.170), (m + .02, -.118), (.36, -.095), (.24, -.112), (.13, -.165), (.02, -.190), (-.06, -.140), (-.13, -.050), (-.14, .030), (-.02, .065), (.05, .090), (-.02, .150), (-.16, .230), (-.20, .330), (.10, .380), (m + .15, .20)],
    half=lambda m: [(m + .20, -.095), (m + .02, -.080), (.40, -.050), (.30, -.040), (.20, -.050), (.06, -.030), (-.10, .010), (-.24, .050), (-.12, .110), (-.26, .200), (-.24, .340), (.10, .380), (m + .15, .20)],
    jag=lambda m: [(m + .20, -.165), (m + .00, -.120), (.44, -.070), (.40, -.150), (.31, -.080), (.25, -.180), (.15, -.090), (.07, -.215), (-.03, -.080), (-.17, -.130), (-.10, .020), (-.22, .060), (-.04, .130), (-.20, .220), (-.20, .330), (.10, .380), (m + .15, .20)],
    leaf=lambda m: [(m + .20, -.050), (m + .02, -.045), (.42, -.020), (.32, -.055), (.22, -.105), (.10, -.150), (-.10, -.235), (-.04, -.120), (-.14, -.040), (.00, .050), (.04, .095), (-.04, .150), (-.24, .250), (-.20, .340), (.10, .380), (m + .15, .20)],
    moth=lambda m: [(m - .02, .060), (m - .04, -.030), (.36, -.040), (.28, -.105), (.12, -.150), (-.05, -.125), (-.17, -.020), (-.06, .065), (-.02, .120), (-.18, .230), (-.20, .340), (.10, .380), (.40, .250)])
def mask(at, H, style='full', ml=.86, mw=.54, mh=.92, crests=(), th=.026, beak=0., slit_=(.120, .027), jaw=1.1, tilt=27, cheek=.74, smile=-1, fangs=((.36, .10, 0), (.22, .055, 0), (.44, .080, 1), (.30, .05, 1)), eye2=None, bones=True, fw=1., sculpt=None, res=.0058, tris=9000):
    K.H, K.hc = H, np.asarray(at, float); b, h = K.b, K.h; bones and (b.bone('head', 'neck', h(0, -.10, -.12)), b.bone('jaw', 'head', h(0, -.13, .03))); K.head(ml=ml, mw=mw, mh=mh, cheek=cheek, brow=.8, chin=jaw, smile=smile, cran=(.232, .220, .285), nose=.6); Ah = b.arrays(); m_ = .20 + .30 * ml; op = []
    if eye2: K.eye(bulge=.80, **eye2['eye']); op.append((K.ec, K.eR, eye2['slit']))
    K.eye(at=(.135, .018, .205), look=(.60, .03, .80), size=max(.095, slit_[0] * .80), upper=52, lower=54, tilt=tilt, bulge=.80); op.append((K.ec, K.eR, slit_)); K.op = op
    def m(q):
        p = lambda a, c, ra, rb, k=.03: q.cap('head', h(*a), h(*c), ra * H, rb * H, k * H); p((0, .085, .27), (0, -.010, m_), .072, .052)
        if style in ('full', 'jag'): p((0, -.015, m_ + .01), (0, -.115 - .05 * beak, m_ + .06 + .12 * beak), .050, .008, .025)
        p((.035, .062, .360), (.210, .175, .150), .036, .046, .03)
        for a, c, ra in crests: p(a, c, ra, .003)
        if sculpt: sculpt(q, p)  # p(a, b, ra, rb, blend) adds a tapered ridge in head units; q.cut(...) carves
        for c_, R_, sl in op: q.cut('head', c_ + R_[:, 2] * .05 * H, np.array([sl[0], sl[1], .20]) * H, .004 * H, R_)
    K.shell(m, 'head', None, res=res * max(1, H / .8), tris=tris, under=Ah, skinned=(th * H, lambda P: poly(((P - K.hc) / H)[:, 2], ((P - K.hc) / H)[:, 1], OUTL[style](m_)) * H, .02))
    for z, L2, up_ in fangs: zz = .16 + z * ml; y = K.my(h(0, 0, zz)[None])[0]; g = -1 if not up_ else 1; p, nn = K.on(V(0, y - g * .025 * H, h(0, 0, zz)[2]), V(1, 0, 0)); K.hard([p - nn * .012 * H, p + nn * .010 * H + V(0, g * L2 * .45, 0) * H, p + nn * .003 * H + V(0, g * L2, -.02 * (L2 > .15)) * H], np.array([.015, .012, .001]) * H * fw * (1 + 2 * max(0, L2 - .1)), 2, 'jaw' if up_ else 'head', n=14, seg=10, up=(0, 0, 1))
def horn(a, pts, w, flat=.5, up=(0, 0, 1), mat=7, mirror=True, n=34): fin([K.h(*a)] + [K.hc + V(*p) for p in pts], np.array(w) * K.H, 'head', mat, flat, up, mirror, n, 14)
def regal(S=1.28, L=.46, G=.27, neck=None, leg=1., tail=None, tr=(.075, .055, .042, .032, .02), paw=.095, toes=3, neck_r=(.80, .60, .46, .40), deep=1.):
    b = K.b; B = b.bone; hs = S / 1.28; K.G, K.L, K.leg = G, L, S; NC = [V(*p) for p in neck]; K.nb = NC[1]; T = tail or [V(0, S + .10, -L * 1.45), V(0, S + .12, -L * 1.45 - .3), V(0, S - .05, -L * 1.45 - .62), V(0, S - .12, -L * 1.45 - .95), V(0, S + .08, -L * 1.45 - 1.22), V(0, S + .36, -L * 1.45 - 1.36)]; K.tail = T
    B('root', None, [0, 0, 0]); B('hips', 'root', [0, S, -L]); B('spine', 'hips', [0, S + .04, 0]); B('chest', 'spine', [0, S, L * .8]); B('neck', 'chest', NC[1]); p = 'hips'
    for i in range(5): p = B(f'tail{i}', p, T[i])
    x, y = G * .72, G * .66; K.fr = f = [V(x * .85, S - .06 * hs, L * .80), V(x, S * .60, L * .66), V(x * 1.02, S * .30, L * .96), V(x * 1.02, S * .07, L * .92)]; K.bk = r = [V(y * .8, S - .04 * hs, -L * .95), V(y, S * .60, -L * .58), V(y * 1.02, S * .36, -L * 1.34), V(y * 1.02, S * .07, -L * 1.14)]
    for q, c in ((-1, 'L'), (1, 'R')): m = V(q, 1, 1); B('fa' + c, 'chest', f[0] * m); B('fb' + c, 'fa' + c, f[1] * m); B('fc' + c, 'fb' + c, f[2] * m); B('ba' + c, 'hips', r[0] * m); B('bb' + c, 'ba' + c, r[1] * m); B('bc' + c, 'bb' + c, r[2] * m)
    b.ell('chest', [0, S - .03, L * .82], [G * .88, G * 1.32 * deep, G * 1.22], .1); b.ell('chest', [0, S - G * .9 * deep, L * 1.05], [G * .50, G * .80, G * .60], .10); b.cap('spine', [0, S + .02, L * .5], [0, S + .06, -L * .7], G * .78, G * .60, .16); b.ell('hips', [0, S + .02, -L * .98], [G * .76, G * .90, G * .98], .12); b.ell('chest', [0, S + G * .85, L * .55], [G * .50, G * .42, G * .9], .12)
    b.chain(['chest', 'neck', 'neck'], NC, np.array(neck_r) * G, .10); b.chain([f'tail{min(i, 4)}' for i in range(6)], [V(0, S + .06, -L * 1.1)] + T[1:], [G * .42] + list(np.array(tr)), .08); g = leg
    b.ell('faR', f[0] + V(.01, -.05 * hs, 0), [.098 * g, .25 * hs, .160 * g], .07, rot(-14, 0, 6)); b.cap('faR', f[0] - V(0, .08 * hs, 0), f[1], .105 * g, .070 * g, .05); b.ell('fbR', lerp(f[1], f[2], .22), [.060 * g, .14 * hs, .074 * g], .04, rot(-18, 0, 0)); b.cap('fbR', f[1], f[2], .066 * g, .048 * g, .03); b.ell('fcR', f[2], [.050 * g] * 3, .02); b.cap('fcR', f[2], f[3], .046 * g, .050 * g, .02)
    b.ell('baR', r[0] + V(.01, -.10 * hs, .03), [.118 * g, .29 * hs, .200 * g], .08, rot(-16, 0, 6)); b.cap('baR', r[0] - V(0, .14 * hs, 0), r[1], .120 * g, .076 * g, .05); b.ell('bbR', lerp(r[1], r[2], .25), [.058 * g, .13 * hs, .080 * g], .04, rot(38, 0, 0)); b.cap('bbR', r[1], r[2], .072 * g, .046 * g, .03); b.ell('bcR', r[2], [.050 * g] * 3, .02); b.cap('bcR', r[2], r[3], .046 * g, .050 * g, .02)
    K.claws = []; K._paw('fcR', V(f[3][0], 0, f[3][2] + .02), paw, toes); K._paw('bcR', V(r[3][0], 0, r[3][2] + .02), paw, toes); K.add_claws(paw * 11); return NC, T
def floaty(S, NC, rad, nr, G=.26):  # legless body along a curve
    b = K.b; B = b.bone; B('root', None, [0, 0, 0]); B('hips', 'root', S[1]); B('spine', 'hips', lerp(S[0], S[1], .5)); B('chest', 'spine', S[0]); B('neck', 'chest', NC[1]); K.nb, K.G, K.L, K.leg, K.tail = NC[1], G, .3, 1.4, S[1:]; p = 'hips'
    for i in range(5): p = B(f'tail{i}', p, S[i + 1])
    b.chain(['chest', 'neck', 'neck'], NC, nr, .1); b.chain(['spine', 'tail0', 'tail1', 'tail2', 'tail3', 'tail4'], S, rad, .1)

def beast(S=1.1, L=.50, G=.30, neck=None, leg=1.25, paw=.125, toes=3, tail=None, tr=(.080, .060, .046, .034, .020), neck_r=(.86, .68, .56, .48), deep=1., tuck=.10, ribs=.016, cut_=1., wide=1.):
    """Muscled quadruped. S shoulder height, L half length, G girth, leg limb thickness, tuck how far the waist pulls up, ribs height of the rib ridges, cut_ how sharply muscles separate (1 athletic, .5 soft). Returns neck and tail points; K.fr / K.bk are the front and hind joints."""
    b = K.b; B = b.bone; hs = S / 1.28; K.G, K.L, K.leg = G, L, S; NC = [V(*p) for p in neck]; K.nb = NC[1]; T = [V(*p) for p in tail] if tail is not None else [V(0, S + .06, -L * 1.42), V(0, S + .04, -L * 1.42 - .34), V(0, S - .16, -L * 1.42 - .68), V(0, S - .28, -L * 1.42 - 1.04), V(0, S - .12, -L * 1.42 - 1.38), V(0, S + .20, -L * 1.42 - 1.58)]; K.tail = T; g = leg; kb = .035 / cut_
    B('root', None, [0, 0, 0]); B('hips', 'root', [0, S, -L]); B('spine', 'hips', [0, S + .04, 0]); B('chest', 'spine', [0, S, L * .8]); B('neck', 'chest', NC[1]); p = 'hips'
    for i in range(5): p = B(f'tail{i}', p, T[i])
    x, y = G * .80 * wide, G * .74 * wide; K.fr = f = [V(x * .84, S - .04 * hs, L * .92), V(x, S * .58, L * .56), V(x * 1.02, S * .25, L * .84), V(x * 1.02, S * .065, L * .98)]; K.bk = r = [V(y * .80, S - .02 * hs, -L * .92), V(y * 1.12, S * .57, -L * .50), V(y * 1.06, S * .33, -L * 1.44), V(y * 1.06, S * .065, -L * 1.16)]
    for q, c in ((-1, 'L'), (1, 'R')): m = V(q, 1, 1); B('fa' + c, 'chest', f[0] * m); B('fb' + c, 'fa' + c, f[1] * m); B('fc' + c, 'fb' + c, f[2] * m); B('ba' + c, 'hips', r[0] * m); B('bb' + c, 'ba' + c, r[1] * m); B('bc' + c, 'bb' + c, r[2] * m)
    # trunk: deep ribcage, pulled-up waist, ridge of spine
    b.ell('chest', [0, S - .04 * hs, L * .62], [G * .80, G * 1.22 * deep, L * .74], .08); b.ell('chest', [0, S - G * .62 * deep, L * .98], [G * .50, G * .66, G * .56], .08); b.cap('spine', [0, S + .03 + tuck * .3, L * .1], [0, S + .05 + tuck * .4, -L * .72], G * .66, G * .50, .12); b.ell('hips', [0, S + .03, -L * .98], [G * .66, G * .78, G * .92], .10)
    for i in range(6 if ribs else 0):
        z = L * (.72 - .19 * i); w = G * (.80 - .035 * i); P_ = [V(np.sin(a) * w * 1.0, S - .02 + np.cos(a) * G * (1.12 - .05 * i) * deep, z - .10 * (1 - np.cos(a))) for a in np.linspace(.75, 2.15, 5)]; [b.cap('chest' if i < 3 else 'spine', P_[j], P_[j + 1], ribs * 1.3, ribs * 1.1, .030) for j in range(4)]
    for i in range(9): z = lerp(L * .95, -L * 1.25, i / 8); b.ell('chest' if i < 3 else 'spine' if i < 6 else 'hips', [0, S + G * (.80 - .22 * smooth(0, 1, i / 8)) + .02, z], [.022, .030, .045], .035)
    b.chain(['chest', 'neck', 'neck'], NC, np.array(neck_r) * G, .08); b.chain([f'tail{min(i, 4)}' for i in range(6)], [V(0, S + .05, -L * 1.08)] + T[1:], [G * .42] + list(np.array(tr)), .08)
    # neck cords and chest muscle
    b.cap('neck', lerp(NC[2], NC[3], .5) + V(G * neck_r[3] * .80, .0, -.02), V(G * .16, S - .10 * hs, L * 1.28), G * .14, G * .16, kb); b.cap('neck', lerp(NC[1], NC[2], .6) + V(G * neck_r[2] * .55, .03, -.04), V(x * .80, S + .10 * hs, L * .72), G * .17, G * .20, kb * 1.2); b.ell('chest', [G * .34, S - .17 * hs, L * 1.12], [.105 * g, .15 * hs, .085 * g], kb, rot(10, 20, 0))
    # foreleg
    b.ell('chest', [x * .70, S + .10 * hs, L * .62], [.050 * g, .17 * hs, .115 * g], kb, rot(-24, 0, 14)); b.ell('faR', lerp(f[0], f[1], .12) + V(.012, 0, .012), [.080 * g, .135 * hs, .105 * g], kb, rot(-20, 0, 6)); b.ell('faR', lerp(f[0], f[1], .52) + V(.006, .01, -.042 * g), [.062 * g, .165 * hs, .080 * g], kb, rot(-34, 0, 0)); b.ell('faR', lerp(f[0], f[1], .62) + V(0, 0, .040 * g), [.046 * g, .115 * hs, .046 * g], kb, rot(-30, 0, 0)); b.cap('faR', f[0] - V(0, .06, 0), f[1], .070 * g, .052 * g, .04); b.ell('fbR', f[1] + V(0, .015, -.030), [.034 * g, .044 * g, .036 * g], .02)
    b.ell('fbR', lerp(f[1], f[2], .26) + V(.010, 0, .012), [.050 * g, .135 * hs, .056 * g], kb * .8, rot(-34, 0, 0)); b.ell('fbR', lerp(f[1], f[2], .30) + V(-.012, 0, -.020), [.040 * g, .12 * hs, .044 * g], kb * .8, rot(-34, 0, 0)); b.cap('fbR', f[1], f[2], .044 * g, .034 * g, .03); b.ell('fcR', f[2], [.042 * g, .040 * g, .044 * g], .018); b.cap('fcR', f[2], f[3], .034 * g, .040 * g, .018); b.cap('fcR', f[2] + V(0, -.02, -.030 * g), f[3] + V(0, .02, -.030 * g), .012 * g, .014 * g, .012)
    # hind leg
    b.ell('baR', r[0] + V(.0, .0, .02), [.100 * g, .175 * hs, .150 * g], kb, rot(-20, 0, 8)); b.ell('baR', lerp(r[0], r[1], .55) + V(.006, 0, .030 * g), [.078 * g, .20 * hs, .085 * g], kb, rot(-34, 0, 4)); b.ell('baR', lerp(r[0], r[1], .55) + V(.004, -.02, -.085 * g), [.062 * g, .19 * hs, .070 * g], kb, rot(-12, 0, 0)); b.cap('baR', r[0] - V(0, .10, 0), r[1], .085 * g, .056 * g, .05); b.ell('bbR', r[1] + V(0, .0, .022), [.044 * g, .050 * g, .040 * g], .02)
    b.ell('bbR', lerp(r[1], r[2], .26) + V(.004, .004, -.018), [.050 * g, .070 * g, .145 * hs], kb * .8, rot(-28, 0, 0)); b.cap('bbR', r[1], r[2], .050 * g, .030 * g, .03); b.cap('bbR', lerp(r[1], r[2], .45) + V(0, .050 * g, -.030 * g), r[2] + V(0, .020 * g, -.024 * g), .017 * g, .014 * g, .014); b.ell('bcR', r[2] + V(0, .006, -.012), [.034 * g, .042 * g, .044 * g], .016); b.cap('bcR', r[2], r[3], .032 * g, .038 * g, .016); b.cap('bcR', r[2] + V(0, -.02, -.026 * g), r[3] + V(0, .02, -.030 * g), .012 * g, .014 * g, .012)
    K.claws = []; K._paw('fcR', V(f[3][0], 0, f[3][2] + .02), paw, toes); K._paw('bcR', V(r[3][0], 0, r[3][2] + .02), paw * .94, toes); K.add_claws(paw * 12); return NC, T
def scales(P, N, size, flow, fade=None, amp=.10, keel=.16, seed=3):
    """Overlapping dragon scales over the whole skin. size(points) and flow(points, normals) are functions. Returns relief, per-scale random, dark gap line."""
    v, f, n = K.mesh; c = v[f].mean(1); sd, ss = scatter(v, f, size, seed); _, i = cKDTree(v).query(sd); h, who, ed = shingles(P, N, sd, ss, flow(sd, n[i]), 1.15, 8, keel); a = 1. if fade is None else fade; r = np.random.default_rng(seed).random(len(sd))[who]; return np.clip(h, 0, 1.1) * ss[who] * amp * 2. * a, r, smooth(.80, 1.0, ed) * a
def curl(c, r, turns=1.4, a0=0., ax=(0, 0, 1), ay=(0, 1, 0), n=18, grow=.12):
    """Points of a spiral flourish, for gold inlay with line()."""
    t = np.linspace(0, 1, n); a = a0 + t * turns * 6.283; q = r * (grow + (1 - grow) * t); return np.asarray(c, float) + (np.cos(a) * q)[:, None] * V(*ax) + (np.sin(a) * q)[:, None] * V(*ay)
def finish(out, skin, hard, sheet, eye, tex=2048, res=.0105, tris=30000):
    K.finish(out, skin, hard, sheet, eye, tex, res=res, tris=tris); json.dump(dict(H=float(K.H), hc=[float(q) for q in K.hc]), open(out + '.json', 'w'))
