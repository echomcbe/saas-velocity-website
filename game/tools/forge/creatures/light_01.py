"""LIGHT 1. SOLARYN, the morning that took the shape of a lion.
Power: a small sun in his breast, whose light breaks out through the mane as twelve broad beams and bends round his outline like a wall, "Twelve Rays" and "Long Shade"

ONE IDEA   "When the light came at last it came through him, and it has stayed." His body IS a sunrise: night at the paws and behind, with the
           last stars still in it, then violet, rose and gold, climbing towards the face. Where he walks, day begins.
STORY      The smallest cub once ran up a hill to fetch the sun. That cub is still there, made of pure light, running over the arches of
           light that leap out of the mane, as if over its hill. Solaryn is old now, and the cub in his mane is who he was.
LION       Only the family stays: heavy shoulder, long back, broad nose, quiet king's walk, tufted tail. No coat, no natural colour.
IMPOSSIBLE The mane is a real corona: every flame leaves the skin and is caught by one sun wind that blows from the face backwards. Twelve
           great flames, the twelve rays of his story, run on into dusk. Solar arches rise out of it and fall back in.
LIGHT      Shines out from inside through seams at shoulder and rib and through one seam on the brow.
EYES       A sun standing on the horizon, morning sky above it, its reflection below.
MOTIF      The flame of the corona: broad root, one long curve, one clean tip. Big: mane and tail. Medium: arches, dusk wisps on elbow and hock.
           Small: seams, marks of the face.
COLOUR     Night blue and violet, rose and coral, gold. The gold is the only thing that glows."""
import sys, os, struct; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
from PIL import ImageFilter
import kit
from scipy.optimize import least_squares
from scipy.ndimage import gaussian_filter1d
PI = np.pi; rad = np.radians; X = hexc; X_ = V(1, 0, 0); pch = lambda x, y: PchipInterpolator(x, np.asarray(y, float))
GLOW = '#ffb347'
SKY = ['#0a0c30', '#15164f', '#2b2278', '#55299a', '#9a3398', '#d9467e', '#f96f5a', '#ffa044', '#ffc957', '#ffe594']   # night to day
sky = lambda u: ramp(SKY, np.clip(u, 0, 1))

class Morning(Beast):
    def eyeball(s, at, d, tilt, z, k, lid, sink=.0, hollow=(1.5, 1.3, .72), lift=.36, rim=(.0060, .0105), paint=None):
        """A real ball in a socket with lids. at: point on the head, d: where it looks, z: half width of the opening, k: ball radius / z, lid: outline of the opening."""
        b, H = s.b, s.H; d = unit(V(*d)); u = unit(np.cross(V(0, 1, 0), d)); v = np.cross(d, u); c, n = np.cos(rad(tilt)), np.sin(rad(tilt)); u, v = u * c + v * n, v * c - u * n; z = z * H; R = k * z; L = catmull(np.array([(x, y, 0) for x, y in lid + lid[:1]]), 40)[:-1, :2]
        o = s.drop(b.arrays(), s.h(*at)[None], d)[0]; c0 = o - d * (R + sink * H); b.cut('head', o + d * lift * z, np.array(hollow) * z, .020 * H, np.stack([u, v, d], 1)); b.ell('head', c0, [R - .003] * 3, .012 * H)
        s.ball_ = dict(c=c0, R=R, z=z, u=u, v=v, d=d, shape=L); s.eyepaint = paint; P = np.array([c0 + u * x * z + v * y * z + d * np.sqrt(R * R - (x * x + y * y) * z * z) for x, y in L]); r = lambda y: lerp(*rim, float(smooth(-.35, .45, y))) * H
        for i in range(len(P)): j = (i + 1) % len(P); b.cap('head', P[i], P[j], r(L[i, 1]), r(L[j, 1]), .009 * H)
        s.dec.append(dict(o=c0 + d * R, d=d, u=u, v=v, z=z * 1.1, shape=L, paint=None, bone='head'))
    def _eyes(s, iris, one, S=1024):
        e = s.ball_; nx, ny = 61, 45; Xx, Y = [q.ravel() for q in np.meshgrid(np.linspace(-1.5, 1.5, nx), np.linspace(-1.1, 1.1, ny))]; k = e['R'] / e['z']; Z = np.sqrt(np.clip(k * k - Xx * Xx - Y * Y, .02, None)); D = e['u'] * Xx[:, None] + e['v'] * Y[:, None] + e['d'] * Z[:, None]; p = e['c'] + D * e['z']; n = unit3(D)
        ok = poly(Xx, Y, e['shape']) < .10; g = np.array([t for j in range(ny - 1) for i in range(nx - 1) for t in ([j * nx + i, j * nx + i + 1, (j + 1) * nx + i], [j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i])]); g = g[ok[g].any(1)]; ix, g = np.unique(g, return_inverse=True); g = g.reshape(-1, 3); p, n = p[ix], n[ix]; uv = np.c_[Xx[ix] / 3 + .5, .5 - Y[ix] / 2.2]
        q = np.cross(p[g[:, 1]] - p[g[:, 0]], p[g[:, 2]] - p[g[:, 0]]).sum(0); g = g if q @ e['d'] > 0 else g[:, ::-1]; m = V(-1, 1, 1); y, x = np.mgrid[0:S, 0:S] / (S - 1); C, E = s.eyepaint((x - .5) * 3, (.5 - y) * 2.2)
        col = Image.fromarray((np.dstack([srgb(C.clip(0, 1)), np.ones((S, S))]) * 255 + .5).astype(np.uint8), 'RGBA'); em = Image.fromarray((srgb(E.clip(0, 1)) * 255 + .5).astype(np.uint8))
        return dict(name='eye', v=np.vstack([p, p * m]), n=np.vstack([n, n * m]), uv=np.vstack([uv, uv]), f=np.vstack([g, g[:, ::-1] + len(p)]), w=one(2 * len(p), 'head'), color=col, emit=em, rough=.28)
K = Morning('light_01'); b = K.b; B = b.bone
S, L, H = 1.36, .56, .93; Y_ = S / 1.24
# ------------------------------------------------------------------ body: long legs, deep breast carried high, dry waist
K.quad(S=S, L=L, H=H, wide=1.42, deep=1.12, waist=1.15, limb=1.40, stance=1.06, paw=1.80,
       neck=[(0, 1.29, .50), (0, 1.54, .60), (0, 1.72, .69)], head=(0, 1.88, .90), nr=(.300, .250, .190),
       tail=[(0, 1.17, -.80), (0, 1.02, -1.00), (0, .90, -1.24), (0, .96, -1.52), (0, 1.22, -1.70), (0, 1.52, -1.70)], tr=(.070, .058, .048, .042, .038, .034))
h = K.h; cc, e = K._c, K._e; f_, r_ = K.fr, K.bk
b.ell('chest', [0, .93 * Y_, L * .66], [.232, .345, .35], .10); b.ell('chest', [0, 1.02 * Y_, L + .16], [.215, .30, .19], .10); b.ell('chest', [0, 1.18 * Y_, L + .18], [.20, .21, .18], .10)
b.cap('spine', [0, .955 * Y_, L * .3], [0, .985 * Y_, -L * .75], .235, .195, .10); b.ell('hips', [0, .995 * Y_, -L - .02], [.200, .225, .25], .10)
b.ell('chest', [.205, 1.04 * Y_, L + .01], [.115, .30, .215], .07, rot(-22, 0, 10)); b.ell('faR', f_[1] + V(.006, .12, .02), [.108, .19, .140], .07, rot(-20))
b.ell('baR', lerp(r_[0], r_[1], .5) + V(.010, .03, -.03), [.115, .25, .200], .08, rot(-24, 0, 4)); b.ell('hips', [.11, 1.04 * Y_, -L - .04], [.120, .18, .21], .08, rot(-20))
b.ell('fbR', lerp(f_[1], f_[2], .26) + V(.012, 0, .020), [.080, .175, .092], .05, rot(-7, 0, 4)); b.ell('fbR', lerp(f_[1], f_[2], .22) + V(-.012, 0, -.028), [.066, .155, .072], .05, rot(-10)); b.ell('fbR', f_[1] + V(0, .015, -.050), [.046, .060, .046], .035)
b.ell('fcR', f_[2] + V(0, .005, .006), [.066, .058, .066], .03); b.ell('fcR', f_[2] + V(0, -.035, -.052), [.028, .034, .026], .025); b.cap('fcR', f_[2] + V(0, -.04, .004), f_[3] + V(0, .02, .01), .056, .070, .035)
b.ell('bbR', r_[1] + V(.004, .015, .025), [.070, .086, .068], .05); b.ell('bbR', lerp(r_[1], r_[2], .28) + V(.004, .010, -.030), [.070, .160, .084], .05, rot(40)); b.cap('bbR', lerp(r_[1], r_[2], .5) + V(0, 0, -.030), r_[2] + V(0, .030, -.036), .028, .024, .03)
b.ell('bcR', r_[2] + V(0, .018, -.030), [.036, .050, .038], .02); b.ell('bcR', r_[2] + V(0, -.005, .008), [.046, .050, .045], .03); b.cap('bcR', r_[2], r_[3] + V(0, .02, .01), .048, .062, .03)
TC = catmull([V(*q) for q in K.tail], 40)
for i in range(39): b.cap(f'tail{min(4, i // 8)}', TC[i], TC[i + 1], np.interp(i, [0, 8, 39], [.080, .054, .036]), np.interp(i + 1, [0, 8, 39], [.080, .054, .036]), .03)
# ------------------------------------------------------------------ the face: a drawn shape, not a skull. Broad calm brow, wedge cheeks, a short fine muzzle
Z = .425; K.nz = Z
e('head', (0, .030, -.030), (.215, .180, .225), .06); e('head', (0, .092, .075), (.160, .090, .130), .08); e('head', (.150, -.055, .040), (.092, .110, .120), .08)
b.slab('head', h(0, .072, .150), h(0, -.030, Z - .045), .078 * H, .044 * H, V(0, 1, .30), .74, .045 * H)          # nose bridge, broad between the eyes, fine at the nose
e('head', (0, -.088, .250), (.100, .062, .125), .06); e('head', (.136, -.058, .160), (.056, .028, .085), .035)      # muzzle root, a sharp cheekbone
e('head', (.043, -.098, Z - .070), (.054, .044, .074), .022); e('head', (0, -.092, Z - .058), (.032, .034, .050), .018); e('head', (.080, -.096, .265), (.040, .040, .080), .035); e('head', (.106, -.102, .176), (.054, .046, .088), .050)
e('head', (0, -.038, Z - .008), (.044, .026, .030), .016)                                                            # nose
e('jaw', (0, -.160, .110), (.112, .056, .140), .06); cc('jaw', (0, -.168, .12), (0, -.172, Z - .125), .072, .054, .05); e('jaw', (0, -.180, Z - .105), (.056, .044, .062), .03)
def eyepaint(x, y):
    """A small sun: gold iris with a crown of fine straight rays round the pupil, in a dark violet sky."""
    S_ = x.shape; dx, dy = x - .02, y - .03; r = np.hypot(dx, dy); an = np.arctan2(dy, dx); f = lambda a: a.reshape(*S_, 3); R = .66; C = f(ramp(['#5a2470', '#38145a', '#1c0a3a'], np.clip((r.ravel() - R) / .45, 0, 1)))
    I = f(ramp(['#ffe27a', '#ffc638', '#ff9a22', '#f2641e', '#a82a3a'], np.clip((r.ravel() - .20) / (R - .24), 0, 1))); wv = np.abs(((an / (2 * PI) * 16) % 1) - .5) * 2; tipr = .34 + .22 * wv ** 2.2; ray_ = smooth(.012, -.012, r - tipr); I = mix(I, X('#ffe488'), .62 * ray_); fine = .5 + .5 * np.cos(an * 64); I = I * (1 - .16 * fine * smooth(.34, .56, r))[..., None]; I = mix(I, X('#ffe8a0'), .45 * np.exp(-((dx / .34) ** 2 + ((dy + .40) / .17) ** 2)))
    ir = smooth(R + .015, R - .015, r); C = mix(C, I, ir); C = mix(C, X('#3a0f3e'), .85 * np.exp(-((r - R) / .035) ** 2)); pu = smooth(.300, .275, r); C = mix(C, X('#1a0830'), pu); C = C * (1 - .72 * smooth(.02, .56, y))[..., None]; hi = smooth(1.15, .65, np.hypot((x + .20) / .125, (y - .24) / .135)); C = mix(C, X('#ffffff'), hi)
    return C, C * (.03 + .30 * ir * (1 - pu) * smooth(.60, .1, y) + .4 * hi)[..., None]
K.eyeball((.128, .022, .195), (.50, .03, .86), 9, .087, 1.34, [(-1.14, -.44), (-.80, .10), (-.26, .46), (.34, .62), (.88, .54), (1.18, .24), (1.00, -.20), (.54, -.54), (-.10, -.68), (-.76, -.62)], sink=-.004, hollow=(1.42, 1.05, .70), lift=.40, rim=(.0060, .0125), paint=eyepaint)
for q0, q1, r0, r1 in (((.040, .058, .262), (.104, .102, .212), .016, .027), ((.104, .102, .212), (.180, .116, .108), .027, .012)): b.cap('head', h(*q0), h(*q1), r0 * H, r1 * H, .035 * H)   # brow: one clean line that rises to the temple
MX, MY = [0, .022, .046, .072, .098, .122, .16], [-.126, -.134, -.140, -.143, -.146, -.151, -.160]; lipy = lambda x_: np.interp(np.abs(x_), np.linspace(0, .16, 60), catmull(np.c_[MX, MY, np.zeros(7)], 60)[:, 1])
for x_ in np.linspace(.004, .070, 9): b.cut('jaw', h(x_, lipy(x_), Z - .070), V(.0066, .0022, .105) * H, .0045 * H, rot(0, 0, np.degrees(np.arctan2(lipy(x_ + .004) - lipy(max(x_ - .004, 0)), .008))))
b.cut('head', h(.026, -.046, Z + .016), V(.010, .007, .012) * H, .006 * H, rot(0, 30, -24))
D0 = K.hc + V(0, -.030, -.08); b.ell('head', D0 + V(0, .01, -.10), [.24, .235, .11], .06); b.ell('head', D0 + V(0, -.18, -.10), [.17, .15, .12], .06); b.ell('neck', D0 + V(0, -.27, -.18), [.24, .24, .18], .08)
K.freeze()

# ------------------------------------------------------------------ flames: one shape in every size
def paint_(s, p, t, x, P, N, wob=0., base=Beast._pal):
    if 'fl' not in p: return base(s, p, t, x, P, N, wob)
    xs = x * 2 - 1; a = np.abs(xs); w1 = np.sin(xs * 5.5 + t * 7 + P[:, 0] * 9) ; c_ = ramp(p['c'], np.clip(t ** p.get('pw', 1.) + .05 * w1 * smooth(.05, .4, t) + .06 * (a - .4) * smooth(.1, .5, t), 0, 1)); core = np.exp(-(xs / .34) ** 2) * smooth(1., .15, t); c_ = mix(c_, X(p['core']), .55 * core)
    c_ = c_ * (1 - .16 * smooth(.35, .75, np.sin(xs * 9 + t * 5)) * (1 - core))[:, None]; c_ = mix(c_, X(p['fl']), smooth(.74, .98, a) * smooth(.05, .35, t) * p['edge'] * smooth(1., .75, t)); gl = lerp(p['glow'][0], p['glow'][1], t) + p.get('in_', .0) * core
    if s.pi[NAME(s, p)] in FIB: xh = 2 * x - 1; f1_ = np.cos(xh * 15 + 1.1 * np.sin(t * 5 + xh * 2)) * smooth(.02, .2, t); f2_ = np.cos(xh * 34 + 1.7 * np.sin(t * 8)); st_ = (.60 * f1_ + .40 * f2_); c_ = c_ * (1 + .20 * st_ - .10)[:, None]; w1 = w1 + .55 * st_ * smooth(1., .6, t)
    return c_ * (1 - p.get('dim', .3) * smooth(.22, .0, t)[:, None] * V(.45, 1.05, 1.5)).clip(0, 1), .003 * w1 * smooth(.05, .3, t), np.full(len(t), .62), c_ * gl[:, None]
NAME = lambda s, p: next(k for k, v in s.pals.items() if v is p); FIB = set()
K._pal = paint_.__get__(K)
def pal(name, cs, rim='#fff0b4', core='#fff2bc', glow=(.10, .10), edge=.45, in_=.25, dim=.3, pw=1.): K.pal(name, cs, glow=glow, edge=edge); K.pals[name].update(fl=rim, core=core, in_=in_, dim=dim, pw=pw)
pal('f0', ['#d9601e', '#ff9a2a', '#ffbe42', '#ffd878', '#fff0bc'], rim='#ffe6a0', core='#ffcf5c', glow=(.02, .40), dim=.45, in_=.05, edge=.30); pal('f1', ['#b8324a', '#f05a34', '#ff8636', '#ffa650', '#ffd49a'], rim='#ffc284', core='#ffa044', glow=(.02, .34), dim=.48, in_=.05, edge=.30); pal('f1b', ['#a02a5c', '#e04a50', '#fb6a48', '#ff8a5e', '#ffb89a'], rim='#ffa68c', core='#ff8a50', glow=(.02, .30), dim=.48, in_=.05, edge=.30); pal('f2', ['#7c2488', '#c03684', '#e8527e', '#f87a86', '#ffb0a8'], rim='#ff9aa0', core='#f8707a', glow=(.02, .26), in_=.05, dim=.40, edge=.35); pal('great', ['#ff8430', '#f2503f', '#d33d74', '#93309a', '#54299a', '#2b2278'], rim='#f0709a', core='#ff8a4c', glow=(.12, .03), in_=.10)
pal('nape', ['#fb7a48', '#e64c62', '#b83a8a', '#6e2e9c', '#3c2588'], rim='#ff8f86', core='#ff9a62', glow=(.05, .01), in_=.05, edge=.35); pal('brst', ['#ff9a2c', '#ff7230', '#f0504c', '#e0608a', '#f0a0c8'], rim='#ff9e6a', core='#ffa040', glow=(.07, .02), in_=.05, dim=.45); pal('beard', ['#ffcb86', '#ffb050', '#ff8038', '#e84e58'], glow=(.06, .03), in_=.05, dim=.05)
pal('dusk', ['#1a1a5c', '#3a2788', '#74309c', '#c4458e'], rim='#d968a8', core='#5a34a8', glow=(.0, .06), in_=.0, edge=.4); pal('torch', ['#3c2588', '#8e329c', '#d9467e', '#fb7a48', '#ffb63c', '#ffe08a'], core='#ff9a5c', glow=(.02, .34), in_=.06); pal('arc', ['#f0507a', '#ff7a38', '#ffb236', '#ffdc78', '#ffb236', '#ff7a38', '#f0507a'], rim='#ff8a34', core='#ffe9a0', glow=(.22, .22), edge=.6, in_=.16, dim=0.); K.pal('claw', ['#ffcf7a', '#fff3cf'], glow=(.05, .25)); K.pal('cub', ['#ffe08a', '#ffc845', '#ff9c2e', '#ff6c38'], glow=(.50, .24)); pal('cubf', ['#ffd45a', '#ffae34', '#ff7a36'], glow=(.34, .20), in_=.10, dim=0.); K.pal('cube', ['#5a2350'])
K.pal('sunc', ['#fff8d8', '#fff0b4', '#ffdc74', '#ffb03e', '#ff7444', '#d8407c'], glow=(.62, .34))
pal('heart', ['#ffe08a', '#ffc64e', '#ff9f38', '#fb7a40', '#f0605c'], rim='#fff0c0', core='#fffbe0', glow=(.55, .05), in_=.22, dim=0., edge=.35); pal('loop', ['#f0607a', '#ff9a4e', '#ffcf66', '#fff0b4', '#ffcf66', '#ff9a4e', '#f0607a'], rim='#ffc0a0', core='#fffbe4', glow=(.55, .55), edge=.4, in_=.2, dim=0.)
FIB.update(K.pi[n_] for n_ in ('f0', 'f1', 'f1b', 'f2', 'great', 'nape', 'brst', 'heart'))
W_ = dict(flame=((0, .08, .24, .50, .78, .93, 1), (.42, .74, 1., .86, .42, .14, .008)), broad=((0, .10, .34, .62, .85, 1), (.50, .82, 1., .74, .30, .008)), band=((0, .20, .5, .80, 1), (1.6, 1.15, .62, 1.15, 1.6)), lick=((0, .10, .30, .55, .80, 1), (.10, .55, 1., .80, .36, .008)), slim=((0, .10, .26, .48, .74, 1), (.46, .86, 1., .56, .15, .002)), great=((0, .10, .28, .48, .68, .86, 1), (.86, 1., 1., .84, .52, .20, .005)))
def ray(C, w, n, pl, bone, mirror=True, W='flame', th=.36, m=12, nx=5, back=True, ts=(0., 1.)):
    C = catmull([V(*p) for p in C], m) if len(C) < m else np.asarray(C, float); m = len(C); t = np.linspace(0, 1, m); R = PchipInterpolator(*W_[W])(t) * w; T = unit3(np.gradient(C, axis=0)); n = np.asarray(n, float); n = n if n.ndim > 1 else np.tile(n, (m, 1)); n = unit3(n - T * (n * T).sum(1, keepdims=True)); q = np.cross(T, n); v, sv, xv, f = [], [], [], []; o = 0
    for Xs, sg in ((np.linspace(-1, 1, nx), 1), (np.array([1., 0, -1.]), -1))[:1 + bool(back)]:
        for x in Xs: z = (1 - abs(x) ** 2.0) * (1 if sg > 0 else -.55); v.append(C + q * (R * x)[:, None] + n * (R * th * z)[:, None]); sv.append(lerp(ts[0], ts[1], t)); xv.append(np.full(m, (x + 1) / 2))
        for i in range(len(Xs) - 1):
            for j in range(m - 1): a, d = (o + i) * m + j, (o + i + 1) * m + j; f += [[a, a + 1, d], [d, a + 1, d + 1]]
        o += len(Xs)
    v, f = np.concatenate(v), np.array(f); k = (m - 1) * 2 * (nx // 2) + m // 3 * 2; nn = np.cross(v[f[k, 1]] - v[f[k, 0]], v[f[k, 2]] - v[f[k, 0]]); f = f if nn @ n[m // 3] > 0 else f[:, ::-1]
    K.parts.append(((v, f, np.c_[np.concatenate(sv) * .9995 + 2 * K.T(pl), np.concatenate(xv)]), 8, bone, mirror)); return C
def stream(p, d, wind, L_, turn=.17, curl=.30, wob=.0, ph=0., m=16):
    """A flame leaves the skin along d and is caught by the wind; its tip licks up."""
    P = [V(*p)]; d = unit(V(*d)); wd = unit(V(*wind)); sd = unit(np.cross(wd, V(0, 1, .01)))
    for i in range(m - 1): s_ = i / (m - 1); g = unit(wd + V(0, 1, 0) * curl * smooth(.45, 1., s_) + sd * wob * np.sin(ph + s_ * 5.5)); d = unit(d + (g - d) * turn * (1.6 - s_)); P.append(P[-1] + d * L_ / (m - 1))
    return np.array(P)
def flare(C, w, n, pl, bone, licks=((.30, .46, 1), (.48, .40, -1)), mirror=False, W='flame', nx=5, th=.32, open_=.55, back=True):
    ray(C, w, n, pl, bone, mirror, W, th=th, m=len(C), nx=nx, back=back); m = len(C); T = unit3(np.gradient(C, axis=0)); N_ = np.broadcast_to(np.asarray(n, float), (m, 3)); nn = unit3(N_ - T * (T * N_).sum(1, keepdims=True)); q = np.cross(T, nn); Lt = np.linalg.norm(np.diff(C, axis=0), axis=1).sum()
    for t0, k, sg in licks:
        i0 = int(t0 * (m - 1)); mm = max(9, int(m * .62)); s_ = np.linspace(0, 1, mm); base = C[i0] + T[i0] * (s_ * Lt * k)[:, None]; fol = np.array([np.interp(np.clip(t0 + s_ * k, 0, 1), np.linspace(0, 1, m), C[:, c_]) for c_ in range(3)]).T; D = lerp(base, fol, .55) + q[i0] * (sg * (w * .10 * smooth(0, .3, s_) + Lt * k * open_ * .42 * s_ ** 1.7))[:, None] + nn[i0] * (.012 - .10 * k * s_ ** 2)[:, None]; ray(D, w * .58, N_[np.clip((i0 + np.arange(mm) * k * (m - 1) / (mm - 1)).astype(int), 0, m - 1)], pl, bone, mirror, 'lick', th=th, m=mm, nx=max(3, nx - 2), ts=(t0, min(1., t0 + k + .12)))
def wind(a):
    """The sun wind round the face, blowing backwards. a: angle from the crown, + right, - left."""
    s_, a = np.sign(a) or 1, abs(a); return V(s_ * np.interp(a, [0, .5, 1.3, 2.2, PI], [0, .16, .30, .34, 0]), np.interp(a, [0, .7, 1.4, 2.0, 2.6, PI], [.30, .24, .02, -.26, -.70, -1.0]), np.interp(a, [0, 1.4, 2.4, PI], [-1., -1., -.85, -.30]))
rn = np.random.default_rng(7); J = lambda k: rn.uniform(1 - k, 1 + k)
def root(a, z):
    r = V(np.sin(a), np.cos(a), 0); p, n = K.hit(h(0, -.030, z), r, .6); d_ = np.linalg.norm(p - h(0, -.030, z)); return (p if d_ < .27 else h(0, -.030, z) + r * .20), r
line0 = lambda a: np.interp(a, [0, .5, 1.1, 1.7, 2.4, 3.15], [.165, .130, .045, .015, .045, .100])
def tongue(a, z, L_, out=1., back=.55, lick=.50, wob=.05, ph=0., m=16, fwd=.0, lp=2.3, dig=.03, flick=.0):
    """One flame of the corona: opens outwards from the face, is bent back by the sun wind, and licks up at the tip."""
    p, r = root(a, z); t = np.linspace(0, 1, m); tn = V(np.cos(a), -np.sin(a), 0); up = np.interp(abs(a), [0, .5, 1.2, 1.9, 2.5, PI], [.30, .45, .72, .62, .10, -.15])
    return p - r * dig + L_ * (r * (out * t * (1 - .30 * t))[:, None] + V(0, 0, 1) * (fwd * np.sin(PI * np.clip(t * 1.6, 0, 1)) - back * t ** 1.7)[:, None] + V(0, 1, 0) * (lick * up * t ** lp - .45 * flick * t ** 6)[:, None] + r * (flick * t ** 6)[:, None] + tn * (wob * np.sin(ph + t * 6.0) * smooth(0, .4, t))[:, None]), r
def crown(n_, dz, Ls, w, pl, off=0., amax=3.2, W='flame', prof=(1., 1., .92, .80, .72), nx=5, m=14, licks=(), bk=True, th=.32, phs=2.3, ph0=0., **k):
    for i in range(-n_, n_ + 1):
        a = (i + off) * PI / n_
        if abs(a) > min(amax, PI - .01) or (off and i == n_): continue
        L_ = Ls[i % len(Ls)] * np.interp(abs(a), [0, 1.0, 2.0, 2.6, PI], prof) * J(.05); C, r = tongue(a, line0(abs(a)) + dz, L_, ph=ph0 + abs(i + off) * phs, m=m, **k); flare(C, w * (.86 + .28 * (L_ / max(Ls)) ** 1.), unit(r + V(0, 0, .60)), pl, 'head', licks if i % 2 else (), nx=nx, W=W, back=bk, th=th)
crown(54, .006, (.26, .40, .31, .36), .0102, 'f0', 0., fwd=.15, back=-.10, lick=.42, lp=1.3, wob=.065, dig=.040, m=11, nx=3, W='slim', th=.30, phs=.42); crown(41, -.018, (.48, .64, .43, .56), .0152, 'f0', .5, fwd=.17, back=.05, lick=.56, lp=1.5, wob=.090, dig=.045, m=14, nx=3, W='slim', th=.30, phs=.50, ph0=1.4); crown(29, -.055, (.68, .86, .59, .76), .0245, 'f1', 0., fwd=.13, back=.24, lick=.60, lp=1.6, wob=.100, flick=.08, m=15, nx=3, W='slim', th=.28, phs=.62, ph0=2.8)
crown(19, -.105, (.92, .74, .84), .0420, 'f1b', .5, fwd=.06, back=.42, lick=.60, lp=1.8, wob=.100, flick=.12, m=16, nx=3, licks=((.38, .46, 1),), phs=.80, ph0=4.2, th=.28); crown(13, -.172, (.84, 1.08), .0600, 'f2', 0., amax=2.7, back=.55, lick=.60, lp=1.9, wob=.110, flick=.16, m=16, nx=5, licks=((.34, .46, 1), (.52, .36, -1)), phs=1.1, ph0=5.6)
for i in range(12):   # the twelve great flames of his story
    a = (i - 5.5) * PI / 6 * .80; k = np.interp(abs(a), [0, .8, 1.6, 2.4], [1.26, 1.22, 1.06, .84]) * (1., .88, 1.06)[i % 3]; C, r = tongue(a, -.235, k, out=.98, back=.72, lick=.62, wob=.150, lp=1.6, flick=.26, ph=1.2 + i * 2.6, m=24); flare(C, .150, unit(r + V(0, .10, .50)), 'great', 'head', ((.24, .46, 1 if a > 0 else -1), (.42, .42, -1 if a > 0 else 1), (.60, .30, 1 if a > 0 else -1)), nx=7, th=.28, open_=.34, W='great')
# back of the head, nape and withers: the wind lays the flames along the back, and they cool from coral to violet
def lie(p, n, flow, L_, w, bone, pl, lift=.10, tip=.10, mid=False, sway=0., m=9, nx=5):
    d = unit(V(*flow)); d = unit(d - n * np.dot(d, n) * .85); p = p - n * .02
    if mid: d[0] = 0; p[0] = 0; n = unit(n * V(0, 1, 1))
    sd = np.cross(n, d) * L_ * (0 if mid else sway); ray([p - d * .03, p + d * L_ * .33 + n * L_ * lift + sd, p + d * L_ * .68 + n * L_ * lift * 1.1 - sd * .6, p + d * L_ + n * L_ * tip + sd * .5], w, n, pl, bone, not mid, 'flame', m=m, nx=nx, back=True)
for r__, (z, L_, n_, rr) in enumerate(((-.17, .86, 6, .19), (-.22, 1.02, 6, .19), (-.25, .92, 5, .145), (-.27, .80, 4, .095), (-.28, .66, 2, .040))):
    for i in range(n_ + 1):
        a = (i + .5 * r__) * 1.55 / n_
        if a > 1.6: continue
        r = V(np.sin(a), np.cos(a), 0); p = D0 + r * rr + V(0, 0, z + .04); C = stream(p, r * .8 + V(0, .1, -.5 - .35 * max(0, r__ - 1)), wind(a) + V(0, -.34 - .10 * max(0, r__ - 1), 0), L_ * J(.10), .18, .75, .34 if r__ < 2 else .14, i * 1.9 + r__, 16); flare(C, .080, np.cross(unit3(np.gradient(C, axis=0)), np.cross(r, V(0, 0, -1))), 'f2' if r__ == 0 else 'nape', 'head', ((.36, .48, 1),) if r__ < 3 else (), a > .02)
for j, t in enumerate((.04, .20, .36, .52, .68)):
    for i in range(7):
        a = (i + .5 * (j % 2)) * PI / 6.5
        if a > 2.0: continue
        p, T, n = K.aim(K.nline, t, a, .8); lie(p, n, -T * .8 + V(np.sin(a) * .12, -.40 * np.sin(a), -.5), (.46 + .10 * t) * J(.10), .062, 'chest' if t < .3 else 'neck' if t < .6 else 'head', 'nape' if t < .5 else 'f2', .08, .10, a < .01, .06 * (-1) ** i)
# ------------------------------------------------------------------ the source: a small sun has risen in his breast, and the flames of the breast stream out of it
SY = 1.330; SR = .160; o_, n_s = K.hit(V(0, SY, L * .85), V(0, 0, 1), .8); SUN = o_ - V(0, 0, .104)
la, lo_ = np.linspace(0, PI, 22), np.arange(32) / 32 * 2 * PI; ax = unit(V(0, .04, 1)); a1 = X_; a2 = np.cross(ax, a1); sv_ = np.stack([np.outer(np.sin(la), np.cos(lo_)), np.outer(np.sin(la), np.sin(lo_)), np.outer(np.cos(la), np.ones(32))], 2).reshape(-1, 3); sv_ = sv_[:, :1] * a1 + sv_[:, 1:2] * a2 + sv_[:, 2:] * ax
sf = np.array([t for i in range(21) for j in range(32) for t in ([i * 32 + j, (i + 1) * 32 + j, i * 32 + (j + 1) % 32], [i * 32 + (j + 1) % 32, (i + 1) * 32 + j, (i + 1) * 32 + (j + 1) % 32])]); q_ = np.cross(sv_[sf[:, 1]] - sv_[sf[:, 0]], sv_[sf[:, 2]] - sv_[sf[:, 0]]); sf = sf if (q_ * sv_[sf[:, 0]]).sum() > 0 else sf[:, ::-1]
K.parts.append(((SUN + SR * sv_, sf, np.c_[np.clip(np.repeat(la, 32) / (PI * .40), 0, 1) * .9995 + 2 * K.T('sunc'), np.full(len(sv_), .5)]), 8, 'chest', False))
def out_of_sun(n_, rr, Ls, w, pl, off, low, m=11, nx=3):
    for i in range(n_ + 1):
        a = (i + off) * PI / n_
        if a > PI + .01: continue
        e_ = V(np.sin(a), np.cos(a), 0); mid = a < .01 or a > PI - .01; p, n = K.hit(V(e_[0] * rr, SY + e_[1] * rr, L * .80), V(0, 0, 1), .8); L_ = Ls[i % len(Ls)] * np.interp(a, [0, .8, 1.6, PI], [.55, .85, 1., 1.15]) * (1 if mid else J(.10))
        lie(p, n, e_ + V(e_[0] * .3, low, -.25), L_, w, 'chest' if p[1] < 1.52 else 'neck', 'f1' if pl == 'brst' and a < 1.25 else pl, .12, .14, mid, .07 * (-1) ** i, m, nx)
out_of_sun(13, .215, (.52, .66, .46), .044, 'brst', .5, -.80, 12); out_of_sun(14, .180, (.44, .58, .36, .50), .036, 'brst', 0., -.50, 12); out_of_sun(26, .146, (.30, .46, .23, .37), .0140, 'heart', .5, -.22, 11); out_of_sun(30, .134, (.14, .23, .11, .18), .0078, 'heart', 0., -.05, 9)
for i, (x, z, L_, w) in enumerate(((0, -.070, .085, .013), (.022, -.080, .090, .012), (.044, -.100, .100, .012), (.010, -.100, .120, .013), (.032, -.120, .130, .013), (.058, -.135, .125, .012), (0, -.130, .160, .014), (.022, -.155, .170, .014), (.046, -.165, .165, .013), (.072, -.175, .155, .012), (.010, -.185, .200, .015), (.036, -.200, .200, .014))):   # chin: short locks that lie back and run into the breast
    p, n = K.hit(h(x * .9, -.165, Z + z), V(x * .8, -.6, .10), .3); q = p - n * .012; t = q + V(x * .35, -.62 * L_, -.72 * L_); ray([q, lerp(q, t, .34) + n * .016, lerp(q, t, .70) + n * .012, t + V(0, -.010, .012)], w * 1.25, unit(n + V(0, 0, .35)), 'f0', 'jaw', x > 0, 'slim', m=8, nx=3)
# ------------------------------------------------------------------ solar arches, and the cub of light that runs over the highest one
def arch(a0, a1, r0, r1, z0, z1, hi, w, back_=.0, m=34, bone='head'):
    e_ = [V(np.sin(a), np.cos(a), 0) for a in (a0, a1)]; p0, p1 = D0 + e_[0] * r0 + V(0, 0, z0), D0 + e_[1] * r1 + V(0, 0, z1); mid = (a0 + a1) / 2; u = unit(V(np.sin(mid), np.cos(mid), -back_)); s_ = np.linspace(0, 1, m)[:, None]; c0, c1 = p0 + (e_[0] * .72 + u * .62) * hi * 1.33, p1 + (e_[1] * .72 + u * .62) * hi * 1.33; C = (1 - s_) ** 3 * p0 + 3 * (1 - s_) ** 2 * s_ * c0 + 3 * (1 - s_) * s_ ** 2 * c1 + s_ ** 3 * p1
    sd = unit(np.cross(p1 - p0, u)); ray(C, w, sd, 'arc', bone, False, 'band', th=.50, m=m, nx=7); q = np.cross(unit3(np.gradient(C, axis=0)), sd); q = q * np.sign(q[m // 2] @ u)
    for i0, k, sg, ln in ((7, 1, -1, .30), (11, 1, -1, .24), (9, 1, 1, .26), (27, -1, -1, .30), (23, -1, -1, .22), (25, -1, 1, .30)):   # small flares fall back from it like spray
        T = unit3(np.gradient(C, axis=0))[i0] * k; P = [C[i0] + q[i0] * w * .5 * sg]; d = T
        for j in range(9): d = unit(d + q[i0] * sg * .20 + V(0, .05, 0)); P.append(P[-1] + d * ln / 9)
        ray(np.array(P), w * .52, sd, 'arc', bone, False, 'lick', th=.4, m=10, nx=5, ts=(i0 / m, i0 / m - .18 * k))
    return C, q, w
def tube(P, r, pl, bone, mirror=False, seg=8):
    P = np.asarray(P, float); m = len(P); T = unit3(np.gradient(P, axis=0)); R = np.broadcast_to(r, m); u = np.cross(T[0], V(.3, .5, .81)); F_ = []
    for t in T: u = unit(u - t * (u @ t)); F_.append((u, np.cross(t, u)))
    a = np.arange(seg) / seg * 2 * PI; v = np.concatenate([P[i] + R[i] * (np.outer(np.cos(a), F_[i][0]) + np.outer(np.sin(a), F_[i][1])) for i in range(m)]); f = np.array([t for i in range(m - 1) for j in range(seg) for t in ([i * seg + j, i * seg + (j + 1) % seg, (i + 1) * seg + j], [i * seg + (j + 1) % seg, (i + 1) * seg + (j + 1) % seg, (i + 1) * seg + j])])
    q = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (q * (v[f[:, 0]] - P[f[:, 0] // seg])).sum() > 0 else f[:, ::-1]; K.parts.append(((v, f, np.c_[np.repeat(np.linspace(0, 1, m), seg) * .9995 + 2 * K.T(pl), np.full(len(v), .5)]), 8, bone, mirror))
AC, AQ, AW = arch(-1.02, 1.12, .20, .22, -.16, -.44, .98, .056, .22)
SC_ = 1.42; AS = np.r_[0, np.cumsum(np.linalg.norm(np.diff(AC, axis=0), axis=1))]; A0_ = AS[17]; at_ = lambda F_, a: np.array([np.interp(a, AS, F_[:, k]) for k in range(3)])
CP = at_(AC, A0_); B('orb0', 'head', CP); CF = unit(AC[15] - AC[19]); CUp = unit(at_(AQ, A0_)); CUp = unit(CUp - CF * (CUp @ CF)); CS = np.cross(CUp, CF); LA = np.c_[(AC + AQ * AW * .30 - CP) @ CF, (AC + AQ * AW * .30 - CP) @ CUp][8:27] / SC_; LA = LA[np.argsort(LA[:, 0])]
gy = lambda z: float(np.interp(z, LA[:, 0], LA[:, 1]))   # height of the arch below him
def cub():
    from skimage.measure import marching_cubes; import fast_simplification as fs
    lo, hi, st = V(-.13, -.12, -.30), V(.13, .34, .26), .0042; g = np.stack(np.meshgrid(*[np.arange(lo[i], hi[i], st) for i in range(3)], indexing='ij'), -1).astype(np.float32); D = np.full(g.shape[:3], 9., np.float32); U = np.zeros_like(D)
    def add(d, k, u):
        nonlocal D, U
        h_ = np.clip(.5 + .5 * (D - d) / k, 0, 1); D = D * (1 - h_) + d * h_ - k * h_ * (1 - h_); U = U * (1 - h_) + u * h_
    def cap(a, b_, r0, r1, k=.022, u=(0, 0)): a, b_ = V(*a), V(*b_); ab = b_ - a; t = np.clip(((g - a) @ ab) / (ab @ ab), 0, 1); add(np.linalg.norm(g - a - t[..., None] * ab, axis=-1) - (r0 + (r1 - r0) * t), k, u[0] + (u[1] - u[0]) * t)
    def ell(c_, r, k=.02, u=0.): q = (g - V(*c_)) / V(*r); add((np.linalg.norm(q, axis=-1) - 1) * min(r), k, u)
    y0 = .035; cap((0, y0 + .078, .045), (0, y0 + .075, -.075), .043, .040, u=(.05, .30)); ell((0, y0 + .072, .050), (.042, .050, .046), u=.05); ell((0, y0 + .080, -.090), (.043, .045, .046), u=.35)
    cap((0, y0 + .095, .070), (0, y0 + .150, .115), .036, .034, u=(.05, 0)); ell((0, y0 + .178, .128), (.064, .056, .058)); ell((.030, y0 + .158, .150), (.030, .026, .030), .02); ell((-.030, y0 + .158, .150), (.030, .026, .030), .02); ell((0, y0 + .158, .180), (.027, .020, .026), .02, .05)
    for s_ in (1, -1):
        ell((s_ * .052, y0 + .226, .108), (.022, .023, .012), .010, .60); zf, zb = .150 + .022 * s_, -.165 + .018 * s_
        cap((s_ * .024, y0 + .070, .060), (s_ * .027, y0 + .028, .095 + .010 * s_), .027, .021, u=(.10, .35)); cap((s_ * .027, y0 + .028, .095 + .010 * s_), (s_ * .027, gy(zf) + .022, zf), .021, .017, u=(.35, .70)); ell((s_ * .027, gy(zf + .012) + .018, zf + .012), (.021, .016, .026), .012, .80)
        cap((s_ * .025, y0 + .068, -.090), (s_ * .030, y0 + .030, -.075 + .008 * s_), .033, .025, u=(.35, .50)); cap((s_ * .030, y0 + .030, -.078 + .008 * s_), (s_ * .028, y0 + .012, -.130 + .010 * s_), .023, .016, .014, (.50, .65)); cap((s_ * .028, y0 + .012, -.130 + .010 * s_), (s_ * .028, gy(zb) + .020, zb), .016, .015, .014, (.65, .80)); ell((s_ * .028, gy(zb + .010) + .016, zb + .010), (.020, .015, .025), .012, .85)
    T_ = catmull([V(0, y0 + .090, -.120), V(0, y0 + .105, -.165), V(0, y0 + .150, -.200), V(0, y0 + .195, -.225)], 9)
    for i in range(8): cap(T_[i], T_[i + 1], .012, .011, .008, (.4 + i * .06, .46 + i * .06))
    v, f, _, _ = marching_cubes(D, 0.); f = f[:, ::-1]; v, f = fs.simplify((v * st).astype(np.float32), f.astype(np.int32), target_count=4600, agg=3); v = v / st; ij = np.clip(np.round(v).astype(int), 0, np.array(D.shape) - 1); u = U[ij[:, 0], ij[:, 1], ij[:, 2]]; q = v * st + lo; w = CP + SC_ * (CS * q[:, :1] + CUp * q[:, 1:2] + CF * q[:, 2:]); fn = np.cross(w[f[:, 1]] - w[f[:, 0]], w[f[:, 2]] - w[f[:, 0]])
    if (fn * (w[f[:, 0]] - w.mean(0))).sum() < 0: f = f[:, ::-1]
    K.parts.append(((w, f, np.c_[u * .99 + 2 * K.T('cub'), np.full(len(w), .5)]), 8, 'orb0', False)); L3 = lambda *q: CP + SC_ * (CS * q[0] + CUp * q[1] + CF * q[2])
    for c_, r in [((s_ * .026, y0 + .184, .1815), (.0092, .0125, .0060)) for s_ in (1, -1)] + [((0, y0 + .168, .2050), (.0100, .0072, .0060))]:
        la, lo_ = np.linspace(0, PI, 9), np.arange(12) / 12 * 2 * PI; bv = np.stack([np.outer(np.sin(la), np.cos(lo_)), np.outer(np.cos(la), np.ones(12)), np.outer(np.sin(la), np.sin(lo_))], 2).reshape(-1, 3) * V(*r) + V(*c_); bw = CP + SC_ * (CS * bv[:, :1] + CUp * bv[:, 1:2] + CF * bv[:, 2:]); bf = np.array([t for i in range(8) for j in range(12) for t in ([i * 12 + j, i * 12 + (j + 1) % 12, (i + 1) * 12 + j], [i * 12 + (j + 1) % 12, (i + 1) * 12 + (j + 1) % 12, (i + 1) * 12 + j])]); fn = np.cross(bw[bf[:, 1]] - bw[bf[:, 0]], bw[bf[:, 2]] - bw[bf[:, 0]]); bf = bf if (fn * (bw[bf[:, 0]] - bw.mean(0))).sum() > 0 else bf[:, ::-1]; K.parts.append(((bw, bf, np.c_[np.full(len(bw), .5) + 2 * K.T('cube'), np.full(len(bw), .5)]), 8, 'orb0', False))
    for x, L_, y_, z_ in ((0, .080, .222, .150), (0, .098, .222, .108), (.030, .070, .212, .120), (-.030, .070, .212, .120), (0, .080, .190, .072)): ray([L3(x, y0 + y_, z_), L3(x * 1.3, y0 + y_ + L_ * .42, z_ - .006), L3(x * 1.5, y0 + y_ + L_ * .72, z_ - .034), L3(x * 1.6, y0 + y_ + L_ * .92, z_ - .078)], .030, CS + CF * x * 9, 'cubf', 'orb0', False, 'lick', m=8, th=.55)   # his first mane
    for x in (.35, -.35, 0): e_ = L3(0, y0 + .185, -.220); ray([e_, e_ + SC_ * (CUp * .035 + CS * x * .04), e_ + SC_ * (CUp * .075 - CF * .022 + CS * x * .05), e_ + SC_ * (CUp * (.13 - .05 * abs(x)) - CF * .010 + CS * x * .02)], .024, CS + CF * .3 * (1 if x else 0), 'cubf', 'orb0', False, 'lick', m=8, th=.6)
cub()
def loop(p0, p1, u, hi, w, bone, mirror=False, m=22):
    p0, p1, u = V(*p0), V(*p1), unit(V(*u)); s_ = np.linspace(0, 1, m)[:, None]; e0 = unit(p0 - p1); c0, c1 = p0 + u * hi * 1.33 + e0 * hi * .35, p1 + u * hi * 1.33 - e0 * hi * .35; C = (1 - s_) ** 3 * p0 + 3 * (1 - s_) ** 2 * s_ * c0 + 3 * (1 - s_) * s_ ** 2 * c1 + s_ ** 3 * p1; sd = unit(np.cross(p1 - p0, u)); ray(C, w, sd, 'loop', bone, mirror, 'band', th=.6, m=m, nx=5); return C
def spray(C, u, w, bone, spots):   # small flares fall back from a loop like drops from a wave
    m = len(C); T_ = unit3(np.gradient(C, axis=0)); u = unit(V(*u))
    for i0, k, ln, sg in spots:
        T = T_[i0] * k; q = unit(u - T_[i0] * (u @ T_[i0])); P = [C[i0] + q * w * .3 * sg]; d = unit(T + q * .5 * sg)
        for j in range(9): d = unit(d + V(0, -.16, 0) + T * .05); P.append(P[-1] + d * ln / 9)
        ray(np.array(P), w * .62, np.cross(T_[i0], q), 'loop', bone, False, 'lick', th=.5, m=10, nx=5, ts=(.45, .02))
for (x0, y0, z0), (x1, y1, z1), u, hi, w, sp in (((.06, 1.34, -.02), (.06, 1.22, -.70), (.20, 1, -.10), .38, .032, ((6, -1, .20, 1), (9, -1, .16, 1), (13, 1, .26, 1), (16, 1, .18, 1))), ((.01, 1.34, .06), (.03, 1.22, -.58), (.06, 1, -.12), .26, .021, ()), ((.09, 1.33, -.08), (.05, 1.20, -.80), (.32, 1, -.04), .50, .016, ((8, -1, .14, 1),)), ((.00, 1.34, -.16), (.02, 1.22, -.50), (-.25, 1, 0), .17, .014, ())):
    C = loop((x0, y0, z0), (x1, y1, z1), u, hi, w, 'spine'); spray(C, u, w, 'spine', sp)
# ------------------------------------------------------------------ dusk wisps trail from elbow, hock and wrist; the tail ends in the first light
for bone, J0, L_, sc in (('fbR', f_[1] + V(0, .04, -.060), .46, 1.), ('bbR', r_[2] + V(0, .07, -.030), .50, 1.)):
    for i, (dx, dy, k) in enumerate(((.016, .05, 1.), (-.012, .0, .80), (.022, -.05, .62))): p = J0 + V(dx, dy * sc, .010 * i); flare(stream(p + V(0, 0, .03), (dx * 6, -.25, -1), (.12 + dx * 3, .22, -1), L_ * k, .20, 1.1, .45, i * 1.7, 14), .050 - .006 * i, V(1, .35, .1), 'dusk', bone, ((.40, .46, 1),) if i == 0 else (), True)
TE, TT = V(*K.tail[-1]), unit(V(*K.tail[-1]) - V(*K.tail[-2]))
QT = catmull([V(*q_) for q_ in K.tail], 60)
for k, (n_, L_, w, g, sp) in enumerate(((5, .50, .052, .34, .60), (5, .72, .066, .20, .50), (4, .96, .080, .08, .30), (1, 1.12, .084, .03, .0))):
    for i in range(n_):
        a = 2 * PI * (i + .5 * (k % 2)) / n_; j = int(np.clip(59 - g / .034, 0, 58)); p = QT[j]; Tn = unit(QT[j + 1] - QT[max(0, j - 1)]); o1 = unit(np.cross(Tn, X_)); u = X_ * np.sin(a) + o1 * np.cos(a); flare(stream(p + u * .018, Tn + u * sp, V(.0, .55, -.9) + u * .16, L_ * J(.10), .13, 1.0, .60, a * 1.3 + k, 18), w, u, 'torch', 'tail4', ((.34, .48, 1), (.52, .38, -1)) if i % 2 == 0 else ())
K.claw(.52)

# ------------------------------------------------------------------ paint
def lens(pts, w, head=False):
    C = catmull([V(*p) for p in pts], 300); T_ = cKDTree(C)
    def fn(A): d, j = T_.query(A, workers=-1); t = j / 299.; return d, w * np.sin(PI * np.clip(t, .0, 1.)) ** .7 + 1e-5, t
    return fn
side = lambda yz: [K.hit(V(.02, y, z), X_, .5)[0] for y, z in yz]
RAYS = [(-14, 5.0, 1.15, .8), (5, 3.2, .95, .7), (22, 6.0, 1.10, 1.), (41, 3.2, .80, .8), (59, 6.0, .85, 1.), (82, 4.0, .62, .8), (106, 6.5, .60, 1.), (132, 4.0, .46, .7)]; RO = (1.40, .46)   # angle from straight back towards down, half width, length, strength
def beams(A):
    dy, dz = A[:, 1] - RO[0], A[:, 2] - RO[1]; r = np.hypot(dy, dz); th = np.degrees(np.arctan2(-dy, -dz)); m = np.zeros(len(A)); wv = noise3(np.c_[A[:, 0] * 0, A[:, 1:] * 5], 1., 2) - .5
    for c0, w0, l0, g0 in RAYS: d = np.abs((th - c0 - 5 * wv + 180) % 360 - 180); m = np.maximum(m, g0 * np.exp(-(d / (.85 * w0)) ** 7.) * smooth(l0, l0 * .25, r))
    return m * smooth(.62, .85, A[:, 1]) * (A[:, 0] > .02)
STARS = []
for y, z, r in ((1.24, -.66, .034), (1.02, -.50, .016), (1.10, -.86, .018), (.92, -.78, .024), (1.32, -.46, .014), (.72, -.62, .016), (.80, -.60, .010), (.62, -.86, .012), (.98, -.34, .012), (1.16, -.42, .022), (1.30, -.80, .020), (.86, -.98, .024), (.98, -.66, .012), (1.20, -.94, .013), (.50, -.76, .015)): p, n = K.hit(V(.02, y, z), X_, .5); STARS.append((p, n, r))
def _skin(P, N):
    n = len(P); A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; q = K.hp(A); x, y, z = q[:, 0], q[:, 1], q[:, 2]; Yy, Zz = A[:, 1], A[:, 2]; big = noise3(P, 2.6, 3) - .5; fine = noise3(P, 70., 3) - .5
    sz = smooth(-1.15, .60, Zz); u = .63 * np.clip(Yy / 1.42, 0, 1.05) * (.40 + .60 * sz) + .34 * smooth(.25, .95, Zz) * smooth(1.05, 1.75, Yy) + .10 * big * smooth(.1, .8, Yy); u = np.where(Zz < -.86, np.minimum(u, .20) + .10 * smooth(-1.3, -1.75, Zz), u); c_ = sky(u); em = np.zeros((n, 3)); hm = .0008 * fine; ro = np.full(n, .66)
    beh = smooth(.80, .60, Zz) * smooth(1.30, 1.55, Yy); u = u - (u - .34) * .85 * beh; c_ = sky(u)
    # long clouds of dawn, lit from below
    f1 = noise3(np.c_[P[:, 0] * 2.0, (Yy + .10 * np.sin(Zz * 3)) * 9.5, Zz * 1.5] + 5, 1., 4); f2 = noise3(np.c_[P[:, 0] * 2.0, (Yy + .012 + .10 * np.sin(Zz * 3)) * 9.5, Zz * 1.5] + 5, 1., 4); zone = smooth(.17, .30, u) * smooth(.78, .62, u) * smooth(.45, .75, Yy) * smooth(.45, .05, Zz); cl = smooth(.50, .60, f1) * zone; ed = smooth(.0, .05, f2 - f1 + .02) * cl; c_ = mix(c_, sky(u + .17), .75 * cl); c_ = mix(c_, sky(u + .34), .55 * ed); em = em + sky(u + .30) * (.10 * ed)[:, None]
    hz_ = smooth(.42, .66, noise3(P * V(1, 1.6, 1) + 9, 3.2, 3)) * smooth(.34, .16, u); c_ = mix(c_, X('#3c2a96'), .55 * hz_)
    # the last stars
    ng = smooth(.33, .22, u); cell = .075; g = np.floor(P / cell); hs = lambda k: (np.sin(g @ V(12.9898, 78.233, 37.719) + k * 17.17) * 43758.5453) % 1; ce = (g + .5 + .32 * np.stack([hs(1), hs(2), hs(3)], 1) * 2 - .32) * cell; d = np.linalg.norm(P - ce, axis=1); st = smooth(1.2, .5, d / (.0022 + .0040 * hs(4) ** 3)) * (hs(5) > .42) * ng; c_ = mix(c_, X('#eef0ff'), st); em = em + X('#dfe4ff') * (st * .9)[:, None]
    fl = smooth(.05, -.30, Zz) * smooth(.66, 1.06, Yy) * smooth(-1.75, -1.15, Zz); w1 = noise3(np.c_[P[:, 0] * 2.2, (Yy + .16 * np.sin(Zz * 2.2)) * 7.5, Zz * 1.6] + 21, 1., 4); w2 = noise3(np.c_[P[:, 0] * 2.2, (Yy + .020 + .16 * np.sin(Zz * 2.2)) * 7.5, Zz * 1.6] + 21, 1., 4); cm = smooth(.47, .60, w1) * fl; ce_ = np.clip((w1 - w2) * 16 + .25, 0, 1) * cm; cc_ = ramp(['#3a2a9c', '#6a2fa8', '#b83a92', '#f0647a'], np.clip((Zz + 1.2) / 1.05, 0, 1)); c_ = mix(c_, cc_, .70 * cm); c_ = mix(c_, ramp(['#8a4ac8', '#e060a0', '#ff9a78'], np.clip((Zz + 1.2) / 1.05, 0, 1)), .75 * ce_); em = em + cc_ * (.16 * ce_)[:, None]
    for p_, n_, r in STARS: D = A - p_; t1 = unit(np.cross(V(0, 1, 0), n_)); t2 = np.cross(n_, t1); s1, s2 = D @ t1, D @ t2; rr_ = np.hypot(s1, s2) / r; on = np.abs(D @ n_) < .05; m = np.maximum(smooth(.30, .16, rr_), np.exp(-rr_ * 2.6) * np.cos(4 * np.arctan2(s2, s1)) ** 16) * on; hl = np.exp(-(rr_ / .62) ** 2) * .42 * on; c_ = mix(c_, X('#fff6da'), np.clip(m + .5 * hl, 0, 1)); em = em + X('#fff0c4') * (m + hl * (1 - m) * .6)[:, None]
    # light breaks through the seams
    bm = beams(A) * smooth(.86, .70, u); c_ = mix(c_, ramp(['#d9467e', '#ff6f52', '#ffa63e', '#ffcf62'], np.clip(bm * 1.1, 0, 1)), .95 * smooth(.02, .40, bm)); em = em + X('#ff9a3e') * (.26 * bm ** 1.5)[:, None]
    # the face
    hd = smooth(.60, .54, np.linalg.norm(q, axis=1)) * smooth(-.26, -.20, y) * smooth(-.20, -.08, z); X3 = np.c_[x, y, z]; bl = lambda c0, r0, a=1.25, b_=.6: smooth(a, b_, np.linalg.norm((X3 - V(*c0)) / V(*r0), axis=1))
    fc = mix(X('#ffb648'), X('#f0783c'), smooth(.13, .25, x + .3 * np.maximum(0, .08 - z))); fc = mix(fc, X('#ff9d44'), .7 * smooth(.09, .20, y)); fc = mix(fc, X('#ffdf86'), .85 * bl((0, .02, .30), (.050, .09, .16))); fc = mix(fc, X('#ffdaa2'), bl((.045, -.105, Z - .06), (.085, .052, .13))); fc = mix(fc, X('#ffbe7c'), .9 * bl((0, -.185, Z - .10), (.075, .055, .11))); fc = mix(fc, X('#e0503e'), .55 * bl((.150, -.112, .150), (.070, .034, .110))); fc = mix(fc, X('#ffd88c'), .60 * bl((.140, -.045, .165), (.050, .020, .070))); fc = mix(fc, X('#ffe2a0'), .55 * bl((.110, .128, .180), (.075, .022, .075))); fc = mix(fc, X('#e8643a'), .40 * bl((.052, .040, .270), (.020, .060, .070)))
    ey = K.ball_; D = A - ey['c']; eu, ev, ew = D @ ey['u'] / ey['z'], D @ ey['v'] / ey['z'], D @ ey['d']; rr = np.hypot(eu, ev); fr_ = ew > 0; gp = (np.linalg.norm(D, axis=1) - ey['R']) / H
    wing = poly(eu, ev, [(.70, .62), (1.30, .62), (2.05, 1.05), (3.10, 1.95), (2.35, .72), (1.55, .10), (1.05, -.10), (.8, .2)]); tear = poly(eu, ev, [(-1.02, -.26), (-1.30, -.52), (-1.42, -1.05), (-1.30, -1.75), (-1.12, -1.05), (-.86, -.60)]); shd = np.exp(-(rr / 1.75) ** 4) * fr_; fc = mix(fc, X('#e8465e'), .50 * shd); fc = mix(fc, X('#4a1a5e'), .95 * smooth(.10, -.06, np.minimum(wing, tear)) * fr_)
    lw = np.interp(y, [.050, .085, .130, .185, .250], [.0, .010, .0165, .0120, .0]); sm = smooth(.0025, -.0025, x - lw) * (z > .0) * (y > .05); fc = mix(fc, X('#fff6cc'), sm)
    for x0, x1, y0, y1, w0 in ((.040, .072, .112, .205, .0085), (.082, .128, .135, .205, .0065)): t = np.clip((y - y0) / (y1 - y0), 0, 1); m = smooth(.0025, -.0025, np.abs(x - lerp(x0, x1, t ** .8)) - w0 * np.sin(PI * t) ** .8) * (z > .0) * (y > y0) * (y < y1); fc = mix(fc, X('#fff0b4'), m); sm = np.maximum(sm, m * .7)
    nz_ = z > Z - .055; ns = poly(x, y, [(-.01, -.012), (.026, -.010), (.047, -.022), (.043, -.040), (.024, -.056), (.009, -.070), (-.01, -.074)]); fc = mix(fc, X('#2c0f3c'), smooth(.008, .002, ns) * nz_ * .85); fc = mix(fc, mix(X('#4a1a52'), X('#9a4a86'), smooth(-.055, -.012, y)), smooth(.003, -.003, ns) * nz_); fc = mix(fc, X('#1c0826'), smooth(1.15, .75, np.linalg.norm((X3 - V(.026, -.046, Z + .012)) / V(.013, .0100, .022), axis=1)))
    ly = lipy(x); fc = mix(fc, X('#3a1240'), smooth(.0045, .0020, x) * smooth(-.066, -.072, y) * (y > ly) * (z > Z - .11) * .9); k = .0062 * (1.05 - .55 * smooth(.05, .12, x)) * smooth(.150, .25, z) + 1e-5; fc = mix(fc, X('#3a1240'), smooth(1., .45, np.abs(y - ly) / k) * smooth(.112, .094, x) * (z > .145) * .95)
    wn = X3 - V(0, -.030, Z + .01); wr = np.linalg.norm(wn, axis=1) + 1e-6; fa = np.arctan2(wn[:, 1], wn[:, 0] + .004); fb = np.arccos(np.clip(-wn[:, 2] / wr, -1, 1)); fur = noise3(np.c_[fa * 30, fb * 24, wr * 9 + 3], 1., 3) - .5; fur = fur + .6 * (noise3(np.c_[fa * 62, fb * 50, wr * 17], 1., 2) - .5); fon = smooth(.040, .085, wr) * (1 - .8 * smooth(1.6, 1.3, rr) * fr_); fc = fc * (1 + .44 * fur * fon)[:, None]; hm = hm + .0024 * fur * fon * hd * (1 - .5 * smooth(-.05, -.09, y))
    fh = np.exp(-((x / .062) ** 2 + ((y - .135) / .085) ** 2)) * (z > .0); fc = mix(fc, X('#ffe9a4'), .65 * fh); em = em + X('#ffa63e') * (.55 * fh * hd)[:, None]
    c_ = mix(c_, fc, hd); em = em * (1 - hd * (1 - fh))[:, None] + X('#ffce5a') * (sm * hd * .60)[:, None] + fc * (hd * .05)[:, None]; up = smooth(-.7, .3, ev); lid = smooth(1.15, .8, gp / lerp(.006, .015, up)) * smooth(1.75, 1.35, rr) * fr_; c_ = mix(c_, X('#260a38'), lid * lerp(.75, 1., up))
    ld = SUN + V(0, 0, .10) - A; dl = np.linalg.norm(ld, axis=1); lit = np.clip((ld * N).sum(1) / (dl + 1e-6) + .15, 0, 1) * np.exp(-(dl / .62) ** 2) * (1 - hd); c_ = mix(c_, ramp(['#c93a86', '#ff7a52', '#ffb84a'], np.clip(lit * 1.5, 0, 1)), .80 * smooth(.03, .55, lit)); em = em + X('#ff9a48') * (.42 * lit ** 1.4)[:, None]
    return c_, hm, ro, em
K._skin = _skin
# ------------------------------------------------------------------ see-through light: twelve beams that bend round him like a wall, and the morning on the ground
def clearpart(name, G, u, w_, out, bone, pic, rough, one):
    a, m = G.shape[:2]; f = np.array([t for i in range(a - 1) for j in range(m - 1) for t in ([i * m + j, (i + 1) * m + j, i * m + j + 1], [(i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1])]); v = G.reshape(-1, 3); out = np.broadcast_to(out, G.shape).reshape(-1, 3); nn = unit3(np.cross(np.gradient(G, axis=0), np.gradient(G, axis=1)) + 1e-12).reshape(-1, 3); nn = nn * np.sign((nn * out).sum()); q = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (q * out[f[:, 0]]).sum() > 0 else f[:, ::-1]
    C, al, E = pic(); im = lambda a_, *k: Image.fromarray((a_ * 255 + .5).astype(np.uint8), *k); return dict(name=name, v=v, n=nn, uv=np.c_[np.tile(w_, a), np.repeat(u, m)] * .998 + .001, f=f, w=one(len(v), bone), color=im(np.dstack([srgb(C.clip(0, 1)), al.clip(0, 1)]), 'RGBA'), emit=im(srgb(E.clip(0, 1))), rough=rough, double=True)
def beampic(S=512):
    """One beam: a clear white-gold middle, edges that split into rose and violet, and it thins out into the air."""
    y, x = np.mgrid[0:S, 0:S] / (S - 1.); q = np.abs(1 - 2 * y); f = lambda a: a.reshape(S, S, 3); C = mix(f(ramp(['#fff3b8', '#ffdf7a', '#ffc04e', '#ff9a5e', '#f0708e'], x.ravel())), f(ramp(['#ff9a5e', '#ef5f92', '#9d55d6', '#6a4fd8'], x.ravel())), smooth(.42, .88, q)); C = mix(C, X('#fff6cc'), .9 * np.exp(-(q / .20) ** 2) * (1 - x) ** .6); core = np.exp(-(q / .16) ** 2)
    al = (.66 * (1 - smooth(.30, 1., q)) + .26 * core * (1 - x)) * smooth(0., .10, x) * smooth(.92, .06, x) ** 1.25; return C, al, C * (.34 + .40 * core * (1 - x))[..., None]
def wall():
    o = []
    for i in range(12):
        a = (i - 5.5) * PI / 6 * .72; e_ = V(np.sin(a), np.cos(a), 0); tn = V(np.cos(a), -np.sin(a), 0); k = (1., .86, .95)[i % 3] * np.interp(abs(a), [0, 1., 2.1], [1., 1.05, .92]); t = np.linspace(0, 1, 26); rho = pch([0, .22, .50, .78, 1.], [.26, .82, 1.28, 1.58, 1.78])(t) * k; ze = pch([0, .22, .50, .78, 1.], [-.12, -.20, -.44, -.74, -1.06])(t) * (.90 + .10 * k); P = D0 + e_ * rho[:, None] + V(0, 0, 1) * ze[:, None]
        T = unit3(np.gradient(P, axis=0)); n = unit3(np.cross(tn, T)); wv = unit3(tn * np.cos(.45) + n * np.sin(.45) * (1 if a > 0 else -1)); W_b = np.interp(t, [0, .3, .7, 1], [.045, .130, .250, .340]) * (1.15, .80, 1.)[i % 3]; Xs = np.linspace(-1, 1, 5); G = np.stack([P + wv * (W_b * x_)[:, None] for x_ in Xs]); o.append((G, t, Xs, np.cross(wv, T)))
    return o
GX, GZ0, GZ1 = 1.42, -1.95, 1.62
def ground(S=1024):
    """The morning spreads from his forepaws, night still lies behind him, and his long shadow runs away from the light."""
    j, i = np.mgrid[0:S, 0:S] / (S - 1.); x = (j - .5) * 2 * GX; z = lerp(GZ0, GZ1, i); f = lambda a: a.reshape(S, S, 3); dx, dz = x / 1.0, z - .62; r = np.hypot(dx, dz); th = np.arctan2(dx, dz); nz = noise3(np.c_[x.ravel() * 2.2, np.zeros(S * S), z.ravel() * 2.2], 1., 3).reshape(S, S) - .5
    ray_ = .5 + .5 * np.cos(th * 12 + .5 * np.sin(th * 3 + r * 2)); ray_ = smooth(.25, .95, ray_); fin = smooth(.55, 1., .5 + .5 * np.cos(th * 36)); ed = 1.02 + .26 * ray_ + .05 * fin + .10 * nz; g = np.clip(r / ed, 0, 1.2); C = f(ramp(['#fff6cc', '#ffe294', '#ffbe5c', '#ff8a5a', '#e85a8a', '#8a4cc0'], np.clip(g.ravel(), 0, 1))); lines = sum(np.exp(-((r - r0 * (1 + .03 * np.sin(th * 12))) / .012) ** 2) * w0 for r0, w0 in ((.42, .8), (.70, .6), (.98, .4)))
    al = smooth(1.0, .15, g) * (.50 + .28 * ray_) * smooth(-1., .4, dz + .9) + .35 * lines * smooth(1.05, .7, g) * (dz > -.5); em = C * (al * (.55 + .3 * ray_))[..., None]
    Lp = V(0, 3.3, 2.7); sh = np.full((S, S), 9.)
    def seg(p, q, r0, r1):
        nonlocal sh
        k = [Lp[1] / (Lp[1] - p_[1]) for p_ in (p, q)]; a, b_ = [Lp + (p_ - Lp) * k_ for p_, k_ in zip((p, q), k)]; ab = (b_ - a)[[0, 2]]; t = np.clip(((x - a[0]) * ab[0] + (z - a[2]) * ab[1]) / (ab @ ab + 1e-9), 0, 1); sh = np.minimum(sh, np.hypot(x - a[0] - t * ab[0], z - a[2] - t * ab[1]) / lerp(r0 * k[0], r1 * k[1], t))
    for J_, dzs in ((f_, (.20, -.20)), (r_, (-.17, .20))):
        for s_, d_ in zip((1, -1), dzs): P = [V(q[0] * s_, max(q[1], .02), q[2] + d_ * k) for q, k in zip(J_, (0, .15, .6, 1.))]; [seg(P[u], P[u + 1], *rr) for u, rr in enumerate(((.13, .085), (.085, .06), (.06, .085)))]
    seg(V(0, 1.05, .5), V(0, 1.05, -.5), .25, .22); seg(V(0, 1.05, .5), V(0, 1.75, .70), .24, .28); [seg(V(*K.tail[u]), V(*K.tail[u + 1]), .06, .05) for u in range(4)]
    for u in range(12): a_ = (u - 5.5) * PI / 6; c0 = V(0, 1.75, .55); seg(c0, c0 + V(np.sin(a_) * .55, np.cos(a_) * .42, -.10), .20, .03)
    m = smooth(1.12, .55, sh) * smooth(GZ0 + .10, -1.0, z) * smooth(.75, .30, z); C = mix(C, X('#231560'), m); al = np.maximum(al * (1 - m), .62 * m); em = em * (1 - m)[..., None] + X('#2a1a7a') * (.10 * m)[..., None]; rim = smooth(GX, GX * .82, np.abs(x)) * smooth(GZ1, GZ1 - .3, z) * smooth(GZ0, GZ0 + .3, z); return C, al * rim, em * rim[..., None]
def trim(q, lim=.03):
    """Leave out the faces where the picture is empty, so an invisible sheet cannot lie on the floor."""
    al = np.asarray(q['color'])[..., 3] / 255.; S = al.shape[0]; al = np.asarray(Image.fromarray((al * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(2 * int(S / 90) + 1))) / 255.; u = np.clip((q['uv'][q['f']].mean(1) * S).astype(int), 0, S - 1); f = q['f'][al[u[:, 1], u[:, 0]] > lim]; k, f = np.unique(f, return_inverse=True); q = dict(q); q.update({n: q[n][k] for n in ('v', 'n', 'uv', 'w')}); q['f'] = f.reshape(-1, 3); return q
def clears(bi, one):
    q0 = [clearpart('beam', G, (1 - Xs) / 2, t, o_, 'head', beampic if i == 0 else (lambda: (np.zeros((2, 2, 3)), np.zeros((2, 2)), np.zeros((2, 2, 3)))), .9, one) for i, (G, t, Xs, o_) in enumerate(wall())]; k = np.cumsum([0] + [len(q['v']) for q in q0]); bm = dict(q0[0]); bm.update({n: np.vstack([q[n] for q in q0]) for n in ('v', 'n', 'uv', 'w')}); bm['f'] = np.vstack([q['f'] + k[i] for i, q in enumerate(q0)])
    NG = 41; gx, gz = np.linspace(-GX, GX, NG), np.linspace(GZ0, GZ1, NG); G = np.stack([np.stack([np.full(NG, x_), np.full(NG, .004), gz], 1) for x_ in gx]); return [bm, trim(clearpart('ground', G, np.linspace(0, 1, NG), np.linspace(0, 1, NG), V(0, 1, 0), 'perch', ground, .95, one))]
B('perch', 'root', [0, 0, 0]); K.clears = clears; _wg = kit.write_glb
def write_glb(path, bones, parts, quality=90):
    bn = [q[0] for q in bones]; bi = {q: i for i, q in enumerate(bn)}; one = lambda m, q: np.tile(np.eye(len(bn), dtype=np.float32)[bi[q]], (m, 1)); _wg(path, bones, parts + clears(bi, one), quality); d = open(path, 'rb').read(); l = struct.unpack('<I', d[12:16])[0]; j = json.loads(d[20:20 + l])
    for m in j['materials']:
        if m['name'] in ('beam', 'ground'): m['alphaMode'] = 'BLEND'; m.pop('alphaCutoff', None)
    j = json.dumps(j).encode(); j += b' ' * (-len(j) % 4); r = d[20 + l:]; open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 20 + len(j) + len(r)) + struct.pack('<II', len(j), 0x4E4F534A) + j + r)
kit.write_glb = write_glb
# ------------------------------------------------------------------ a slow king's walk: feet are solved so they truly stand on the ground
heads = {q[0]: q[2] for q in b.bones}; par = {q[0]: q[1] for q in b.bones}
def fk(pose):
    M = {}
    for q in heads:
        R = rot(0, 0, np.degrees(pose.get(q, (0, 0, 0))[2])) @ rot(0, np.degrees(pose.get(q, (0, 0, 0))[1])) @ rot(np.degrees(pose.get(q, (0, 0, 0))[0])); G, o = M[par[q]] if par[q] else (np.eye(3), V(0, 0, 0)); at = G @ heads[q] + o; M[q] = (R @ G, at - R @ G @ heads[q])
    return M
K.pose = dict(spine=[0, .03, 0], chest=[-.05, .05, .015], neck=[.05, .20, 0], head=[-.03, .36, .05], tail0=[0, .16, 0], tail1=[0, .16, 0], tail2=[0, .14, 0], tail3=[0, -.10, 0], tail4=[0, -.10, 0])
def step(leg, c_, z, y=0., heel=0., x=0.):
    """Put one paw down: z forward or back from where it stands, heel: how far it has rolled onto its toes (radians)."""
    B_ = [leg[0] + q + leg[1] for q in 'abc']; sg = 1 if leg[1] == 'R' else -1; j = (K.fr if leg[0] == 'f' else K.bk)[3]; sole = V(j[0] * sg, 0, j[2] + (.20 if heel > 0 else -.02)); goal = sole + V(x * sg, y, z)
    def err(a):
        p = dict(K.pose); p[B_[0]] = [a[0], 0, a[3]]; p[B_[1]] = [a[1], 0, 0]; p[B_[2]] = [a[2], 0, -a[3]]; G, o = fk(p)[B_[2]]; fw = G @ V(0, 0, 1); return np.r_[(G @ sole + o - goal) * 10, (np.arcsin(-fw[1]) - heel) * 3, a * .02]
    a = least_squares(err, [c_[0], c_[1], 0, 0]).x; K.pose[B_[0]] = [a[0], 0, a[3]]; K.pose[B_[1]] = [a[1], 0, 0]; K.pose[B_[2]] = [a[2], 0, -a[3]]
step('fR', (-.3, 0), .20, .03); step('fL', (.3, -.2), -.20, .03, .45); step('bR', (.3, .1), -.17, .03, .30); step('bL', (-.3, .1), .20, .03)
K.alive = .04
from wonder import wonder   # the great flames come apart into light, his steps leave light
wonder(K, shed=['great', 'torch'], into='light', flow=['f1', 'f2', 'great', 'nape', 'brst', 'torch'], trace='light', power='sunc', reach=.34)
K.save(res=.0068, tris=33000, head_tex=2.0)
