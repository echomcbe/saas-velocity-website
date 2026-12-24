"""LIGHT 1. SOLARYN, the morning that took the shape of a lion.
Power: a small sun in his breast, whose light breaks out through the mane as twelve broad beams and bends round his outline like a wall, "Twelve Rays" and "Long Shade"

ONE IDEA   "When the light came at last it came through him, and it has stayed." His body IS a sunrise: night behind him, with the
           last stars still in it, then violet, rose and gold, climbing towards the face. Light runs down his legs in veins and stands in his paws: where he walks, day begins.
STORY      The smallest cub once ran up a hill to fetch the sun. Solaryn is old now, and the light he fetched has never left his breast.
LION       Only the family stays: heavy shoulder, long back, broad nose, quiet king's walk, tufted tail. No coat, no natural colour.
IMPOSSIBLE The mane is a real corona: every flame leaves the skin and is caught by one sun wind that blows from the face backwards. Twelve
           great flames, the twelve rays of his story, run on into dusk.
LIGHT      Shines out from inside through seams at shoulder and rib and through one seam on the brow.
EYES       A sun standing on the horizon, morning sky above it, its reflection below.
MOTIF      The flame of the corona: broad root, one long curve, one clean tip. Big: mane and tail. Medium: dusk wisps on elbow and hock.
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
        far = np.hypot(*L.T); j = int(far.argmax())   # a lid point outside the ball would become NaN here and kill the build much later
        if not far[j] <= .98 * k: raise ValueError(f'eyeball: the lid reaches {far[j]:.3f} at ({L[j, 0]:.3f}, {L[j, 1]:.3f}) after smoothing, but the ball has k = {k}: take k >= {far[j] / .98:.3f} or draw that point closer')
        o = s.drop(b.arrays(), s.h(*at)[None], d)[0]; c0 = o - d * (R + sink * H); b.cut('head', o + d * lift * z, np.array(hollow) * z, .020 * H, np.stack([u, v, d], 1)); b.ell('head', c0, [R - .003] * 3, .012 * H)
        s.ball_ = dict(c=c0, R=R, z=z, u=u, v=v, d=d, shape=L); s.eyepaint = paint; P = np.array([c0 + u * x * z + v * y * z + d * np.sqrt(R * R - (x * x + y * y) * z * z) for x, y in L]); r = lambda y: lerp(*rim, float(smooth(-.35, .45, y))) * H
        for i in range(len(P)): j = (i + 1) % len(P); b.cap('head', P[i], P[j], r(L[i, 1]), r(L[j, 1]), .009 * H)
        s.dec.append(dict(o=c0 + d * R, d=d, u=u, v=v, z=z * 1.1, shape=L, paint=None, bone='head'))
    def _eyes(s, iris, one, S=1024):
        e = s.ball_; nx, ny = 61, 45; Xx, Y = [q.ravel() for q in np.meshgrid(np.linspace(-1.5, 1.5, nx), np.linspace(-1.1, 1.1, ny))]; k = e['R'] / e['z']; Z = np.sqrt(np.clip(k * k - Xx * Xx - Y * Y, .02, None)); D = e['u'] * Xx[:, None] + e['v'] * Y[:, None] + e['d'] * Z[:, None]; p = e['c'] + D * e['z']; n = unit3(D)
        ok = poly(Xx, Y, e['shape']) < .10; g = np.array([t for j in range(ny - 1) for i in range(nx - 1) for t in ([j * nx + i, j * nx + i + 1, (j + 1) * nx + i], [j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i])]); g = g[ok[g].any(1)]; ix, g = np.unique(g, return_inverse=True); g = g.reshape(-1, 3); p, n = p[ix], n[ix]; uv = np.c_[Xx[ix] / 3 + .5, .5 - Y[ix] / 2.2]
        q = np.cross(p[g[:, 1]] - p[g[:, 0]], p[g[:, 2]] - p[g[:, 0]]).sum(0); g = g if q @ e['d'] > 0 else g[:, ::-1]; m = V(-1, 1, 1); y, x = np.mgrid[0:S, 0:S] / (S - 1); C, E = s.eyepaint((x - .5) * 3, (.5 - y) * 2.2)
        col = Image.fromarray((np.dstack([srgb(C.clip(0, 1)), np.ones((S, S))]) * 255 + .5).astype(np.uint8), 'RGBA'); em = Image.fromarray((srgb(E.clip(0, 1)) * 255 + .5).astype(np.uint8))
        return dict(name='eye', v=np.vstack([p, p * m]), n=np.vstack([n, n * m]), uv=np.vstack([uv, uv]), f=np.vstack([g, g[:, ::-1] + len(p)]), w=one(2 * len(p), 'head'), color=col, emit=em, rough=.6)
K = Morning('light_01'); b = K.b; B = b.bone
S, L, H = 1.36, .56, 1.20; Y_ = S / 1.24
# ------------------------------------------------------------------ body: long legs, deep breast carried high, dry waist
K.quad(S=S, L=L, H=H, wide=1.42, deep=1.12, waist=1.15, limb=1.40, stance=1.06, paw=1.80,
       neck=[(0, 1.29, .50), (0, 1.54, .60), (0, 1.72, .69)], head=(0, 1.89, .94), nr=(.300, .250, .190),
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
b.ell('fbR', lerp(f_[1], f_[2], .30) + V(.034, 0, .034), [.036, .135, .040], .016, rot(-6, 0, 5)); b.ell('fbR', lerp(f_[1], f_[2], .28) + V(.026, .01, -.040), [.036, .125, .038], .016, rot(-9, 0, 4)); b.ell('faR', lerp(f_[0], f_[1], .62) + V(.052, .02, .052), [.050, .145, .062], .020, rot(-16, 0, 6)); b.ell('faR', lerp(f_[0], f_[1], .66) + V(.050, .02, -.062), [.050, .150, .060], .020, rot(-26, 0, 6))
b.ell('baR', lerp(r_[0], r_[1], .50) + V(.068, .02, .070), [.050, .190, .078], .022, rot(-22, 0, 4)); b.ell('baR', lerp(r_[0], r_[1], .52) + V(.066, .03, -.070), [.050, .180, .070], .022, rot(-30, 0, 4)); b.ell('bbR', lerp(r_[1], r_[2], .26) + V(.034, .012, -.036), [.036, .125, .048], .016, rot(38))
TC = catmull([V(*q) for q in K.tail], 40)
for i in range(39): b.cap(f'tail{min(4, i // 8)}', TC[i], TC[i + 1], np.interp(i, [0, 8, 39], [.080, .054, .036]), np.interp(i + 1, [0, 8, 39], [.080, .054, .036]), .03)
# ------------------------------------------------------------------ the face: a drawn shape, not a skull. Broad calm brow, wedge cheeks, a short fine muzzle
Z = .458; K.nz = Z
e('head', (0, .030, -.030), (.215, .180, .225), .06); e('head', (0, .122, .062), (.166, .092, .134), .09); e('head', (.150, -.055, .040), (.092, .110, .120), .08)
b.slab('head', h(0, .112, .150), h(0, -.016, Z - .066), .066 * H, .050 * H, V(0, 1, .42), .80, .052 * H)          # the long straight bridge of a lion: broad between the eyes, only a little finer at the nose
e('head', (0, -.066, .262), (.100, .088, .140), .05); e('head', (.136, -.058, .160), (.056, .028, .085), .035)      # muzzle root, a sharp cheekbone
e('head', (.050, -.090, Z - .080), (.064, .064, .082), .026); e('head', (0, -.088, Z - .060), (.034, .038, .052), .018); e('head', (.074, -.098, .315), (.040, .044, .085), .035); e('head', (.106, -.102, .176), (.054, .046, .088), .050); e('head', (.128, .004, .150), (.058, .040, .070), .045)   # ... and the cheekbone that carries the eye
e('head', (0, -.030, Z - .022), (.050, .027, .032), .030)                                                            # nose
e('jaw', (0, -.160, .110), (.112, .056, .140), .06); cc('jaw', (0, -.168, .12), (0, -.174, Z - .160), .070, .050, .05); e('jaw', (0, -.186, Z - .138), (.050, .044, .058), .03)
from eyes import alive
def eyepaint(x, y):
    """A small sun: gold iris with a crown of fine straight rays round the pupil, in a dark violet sky."""
    S_ = x.shape; dx, dy = x - .00, y - .01; r = np.hypot(dx, dy); an = np.arctan2(dy, dx); f = lambda a: a.reshape(*S_, 3); R = .66; C = f(ramp(['#5a2470', '#38145a', '#1c0a3a'], np.clip((r.ravel() - R) / .30, 0, 1)))
    I = f(ramp(['#ffd24e', '#ffb92c', '#ff921c', '#ee5f1c', '#a02838'], np.clip((r.ravel() - .20) / (R - .24), 0, 1))); wv = np.abs(((an / (2 * PI) * 16) % 1) - .5) * 2; tipr = .34 + .22 * wv ** 2.2; ray_ = smooth(.028, -.022, r - tipr); I = mix(I, X('#ffd860'), .62 * ray_); fine = .5 + .5 * np.cos(an * 64); I = I * (1 - .16 * fine * smooth(.34, .56, r))[..., None]; I = mix(I, X('#ffd45e'), .45 * np.exp(-((dx / .34) ** 2 + ((dy + .40) / .17) ** 2)))
    ir = smooth(R + .015, R - .015, r); C = mix(C, I, ir); C = mix(C, X('#3a0f3e'), .85 * np.exp(-((r - R) / .035) ** 2)); pu = smooth(.262, .232, r); C = mix(C, X('#1a0830'), pu); C = C * (1 - .30 * smooth(.10, .60, y))[..., None]
    return alive(C, C * (.02 + ir * (1 - pu) * (.30 + .55 * np.exp(-((dx / .50) ** 2 + ((dy + .26) / .34) ** 2))))[..., None], x, y, iris=(.00, .01, .66), pupil=(.36, .36), top=.58, calm=1)
for q0, q1, r0, r1 in (((.040, .138, .206), (.108, .163, .170), .004, .007), ((.108, .163, .170), (.186, .140, .088), .007, .004)): b.cap('head', h(*q0) - V(0, .004, .006) * H, h(*q1) - V(0, .004, .008) * H, r0 * .60 * H, r1 * .60 * H, .100 * H)   # brow: one clean line that rises to the temple
e('head', (0, .152, .030), (.138, .066, .112), .08)   # behind the dip the forehead rises into the mane
K.eyeball((.138, .068, .196), (.50, .02, .86), 8, .082, 1.34, [(-1.12, -.32), (-.86, .10), (-.42, .40), (.14, .48), (.70, .38), (1.12, .08), (1.00, -.17), (.54, -.42), (-.06, -.54), (-.70, -.50)], sink=-.016, hollow=(1.52, 1.10, .82), lift=.40, rim=(.0055, .0085), paint=eyepaint)   # after the brow, so that no brow can swell over the open eye
LIP = pch([0, .030, .060, .100, .160, .240, .320, .400, .450], [-.122, -.145, -.158, -.163, -.156, -.146, -.141, -.143, -.151]); lipu = lambda x_, z_: np.clip(np.abs(x_) + Z - .020 - z_, 0, .45)   # u runs from the middle under the nose round the pad and back to the corner
def lippt(u, find):
    y = float(LIP(u))
    for _ in range(3):
        f = np.pi / 2 * min(u / .158, 1.); d = V(np.sin(f), 0, np.cos(f)); o = h(0, y, min(Z - .078, Z + .080 - u)); q = find(o + d * (.06 + .05 * np.sin(f)) * H * (1 if u < .3 else 1.25), d); k = (q - K.hc) / H; y = float(LIP(lipu(k[0], k[2])))
    return q, d
_AR = b.arrays(); GR = [lippt(u, lambda o, d: K.drop(_AR, o[None], d)[0]) for u in np.linspace(.004, .430, 40)]
for (q, d), u in zip(GR, np.linspace(.004, .430, 40)): op = np.exp(-((u - .15) / .060) ** 2); b.cut('jaw', q - V(0, .004 * op, 0), V(.0095, .0046 + .0022 * op, .0095) * H * (1 if u < .40 else .8), .0045 * H)
b.cut('head', h(.026, -.046, Z + .016), V(.010, .007, .012) * H, .006 * H, rot(0, 30, -24))
D0 = K.hc + V(0, -.030, -.08); b.ell('head', D0 + V(0, .01, -.10), [.27, .265, .12], .06); b.ell('head', D0 + V(0, -.18, -.10), [.19, .16, .13], .06); b.ell('neck', D0 + V(0, -.27, -.18), [.24, .24, .18], .08)
WING = [(.70, .60), (1.15, .62), (1.55, .84), (2.15, 1.26), (1.72, .70), (1.30, .28), (.90, .22)]
K.freeze()

# ------------------------------------------------------------------ flames: one shape in every size
def paint_(s, p, t, x, P, N, wob=0., base=Beast._pal, plain=False):
    if p is s.pals.get('great') and not plain:
        c0, h0, r0, e0 = paint_(s, p, t, x, P, N, wob, base, True); cell = .062; g_ = np.floor(P / cell); hs = lambda k: (np.sin(g_ @ V(12.9898, 78.233, 37.719) + k * 17.17) * 43758.5453) % 1; ce = (g_ + .5 + .5 * np.stack([hs(1), hs(2), hs(3)], 1) - .25) * cell; d_ = np.linalg.norm(P - ce, axis=1); st = smooth(1.2, .4, d_ / (.0040 + .0060 * hs(4) ** 3)) * (hs(5) > .30) * smooth(.40, .62, t); return mix(c0, X('#fff6e0'), st), h0, r0, e0 + X('#ffeec0') * (st * 1.0)[:, None]
    if p is s.pals.get('sunc'): t = np.clip(t + .55 * (noise3(P, 30., 3) - .5) * smooth(.0, .30, t + .10), 0, 1)
    if p.get('skin'): c_, _, _, e_ = K._skin(P, N); xs = np.abs(x * 2 - 1); return (c_ * lerp(*p.get('ct', (.86, 1.14)), t)[:, None] * (1 - .12 * xs)[:, None] + .04 * smooth(.6, 1., t)[:, None]).clip(0, 1), .0004 * np.sin(xs * 14 + t * 5), np.full(len(t), .84), e_
    if 'fl' not in p: return base(s, p, t, x, P, N, wob)
    xs = x * 2 - 1; a = np.abs(xs); w1 = np.sin(xs * 5.5 + t * 7 + P[:, 0] * 9) ; c_ = ramp(p['c'], np.clip(t ** p.get('pw', 1.) + .05 * w1 * smooth(.05, .4, t) + .06 * (a - .4) * smooth(.1, .5, t), 0, 1)); core = np.exp(-(xs / .34) ** 2) * smooth(1., .15, t); c_ = mix(c_, X(p['core']), .55 * core)
    c_ = c_ * (1 - .16 * smooth(.35, .75, np.sin(xs * 9 + t * 5)) * (1 - core))[:, None]; c_ = mix(c_, X(p['fl']), smooth(.74, .98, a) * smooth(.05, .35, t) * p['edge'] * smooth(1., .75, t)); gl = lerp(p['glow'][0], p['glow'][1], t) + p.get('in_', .0) * core
    if s.pi[NAME(s, p)] in FIB: xh = 2 * x - 1; f1_ = np.cos(xh * 15 + 1.1 * np.sin(t * 5 + xh * 2)) * smooth(.02, .2, t); f2_ = np.cos(xh * 34 + 1.7 * np.sin(t * 8)); st_ = (.60 * f1_ + .40 * f2_); c_ = c_ * (1 + .20 * st_ - .10)[:, None]; w1 = w1 + .55 * st_ * smooth(1., .6, t)
    return c_ * (1 - p.get('dim', .3) * smooth(.22, .0, t)[:, None] * V(.45, 1.05, 1.5)).clip(0, 1), .003 * w1 * smooth(.05, .3, t), np.full(len(t), .62), c_ * gl[:, None]
NAME = lambda s, p: next(k for k, v in s.pals.items() if v is p); FIB = set()
def paint2(s, p, t, x, P, N, wob=0.):
    c_, h_, r_, e_ = paint_(s, p, t, x, P, N, wob)
    if p is s.pals.get('sunc') or p.get('skin'): return c_, h_, r_, e_
    g_ = np.exp(-(np.linalg.norm(P - LAMP, axis=1) / .25) ** 2); c_ = mix(c_, X('#ffb84e'), .42 * g_); return c_, h_, r_, e_ + c_ * (.46 * g_)[:, None]   # the light of the breast lies on every strand near it
K._pal = paint2.__get__(K)
def pal(name, cs, rim='#fff0b4', core='#fff2bc', glow=(.10, .10), edge=.45, in_=.25, dim=.3, pw=1.): K.pal(name, cs, glow=glow, edge=edge); K.pals[name].update(fl=rim, core=core, in_=in_, dim=dim, pw=pw)
pal('f0', ['#ff9a30', '#ffb236', '#ffc84e', '#ffdc80', '#fff0bc'], rim='#ffe6a0', core='#fff0a8', glow=(.62, .58), dim=.0, in_=.26, edge=.30); pal('f1', ['#f06a30', '#ff7a30', '#ff8636', '#ffa650', '#ffd49a'], rim='#ffc284', core='#ffc866', glow=(.52, .46), dim=.04, in_=.20, edge=.30); pal('f1b', ['#a02a5c', '#e04a50', '#fb6a48', '#ff8a5e', '#ffb89a'], rim='#ffa68c', core='#ffab62', glow=(.36, .40), dim=.10, in_=.16, edge=.30); pal('f2', ['#7c2488', '#c03684', '#e8527e', '#f87a86', '#ffb0a8'], rim='#ff9aa0', core='#ff9a80', glow=(.22, .32), in_=.12, dim=.18, edge=.35); pal('great', ['#ff8430', '#f2503f', '#d33d74', '#93309a', '#54299a', '#2b2278'], rim='#f0709a', core='#ff8a4c', glow=(.12, .03), in_=.10)
pal('nape', ['#fb7a48', '#e64c62', '#b83a8a', '#6e2e9c', '#3c2588'], rim='#ff8f86', core='#ff9a62', glow=(.05, .01), in_=.05, edge=.35); pal('brst', ['#ff9a2c', '#ff7230', '#f0504c', '#e0608a', '#f0a0c8'], rim='#ff9e6a', core='#ffa040', glow=(.07, .02), in_=.05, dim=.45); pal('beard', ['#ffcb86', '#ffb050', '#ff8038', '#e84e58'], glow=(.06, .03), in_=.05, dim=.05)
pal('dusk', ['#1a1a5c', '#3a2788', '#74309c', '#c4458e'], rim='#d968a8', core='#5a34a8', glow=(.0, .06), in_=.0, edge=.4); pal('torch', ['#3c2588', '#8e329c', '#d9467e', '#fb7a48', '#ffb63c', '#ffe08a'], core='#ff9a5c', glow=(.02, .34), in_=.06); pal('arc', ['#f0507a', '#ff7a38', '#ffb236', '#ffdc78', '#ffb236', '#ff7a38', '#f0507a'], rim='#ff8a34', core='#ffe9a0', glow=(.22, .22), edge=.6, in_=.16, dim=0.); K.pal('claw', ['#ffcf7a', '#fff3cf'], glow=(.05, .25)); K.pal('cub', ['#ffe08a', '#ffc845', '#ff9c2e', '#ff6c38'], glow=(.50, .24)); pal('cubf', ['#ffd45a', '#ffae34', '#ff7a36'], glow=(.34, .20), in_=.10, dim=0.); K.pal('cube', ['#5a2350'])
K.pal('sunc', ['#fff6d2', '#ffe9a0', '#ffd060', '#ffac3c', '#ff8a34', '#f8743a'], glow=(.95, .60))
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
    r = V(np.sin(a), np.cos(a), 0); p, n = K.hit(h(0, -.030, z), r, .6); d_ = np.linalg.norm(p - h(0, -.030, z)); return (p if d_ < .36 else h(0, -.030, z) + r * .27), r
line0 = lambda a: np.interp(a, [0, .28, .62, 1.1, 1.7, 2.4, 3.15], [.110, .125, .070, .000, -.035, .010, .075])
def tongue(a, z, L_, out=1., back=.55, lick=.50, wob=.05, ph=0., m=16, fwd=.0, lp=2.3, dig=.03, flick=.0):
    """One flame of the corona: opens outwards from the face, is bent back by the sun wind, and licks up at the tip."""
    p, r = root(a, z); t = np.linspace(0, 1, m); tn = V(np.cos(a), -np.sin(a), 0); up = np.interp(abs(a), [0, .5, 1.2, 1.9, 2.5, PI], [.30, .45, .72, .62, .10, -.15])
    return p - r * dig + L_ * (r * (out * t * (1 - .30 * t))[:, None] + V(0, 0, 1) * (fwd * np.sin(PI * np.clip(t * 1.6, 0, 1)) - back * t ** 1.7)[:, None] + V(0, 1, 0) * (lick * up * t ** lp - .45 * flick * t ** 6)[:, None] + r * (flick * t ** 6)[:, None] + tn * (wob * np.sin(ph + t * 6.0) * smooth(0, .4, t))[:, None]), r
EAR_A = .66
def crown(n_, dz, Ls, w, pl, off=0., amax=3.2, W='flame', prof=(1., 1., .92, .80, .72), nx=5, m=14, licks=(), bk=True, th=.32, phs=2.3, ph0=0., vw=(1.,), **k):
    for i in range(-n_, n_ + 1):
        a = (i + off) * PI / n_
        if abs(a) > min(amax, PI - .01) or (off and i == n_) or (dz > -.03 and abs(abs(a) - EAR_A) < (.25 if dz > 0 else .21)): continue
        L_ = Ls[i % len(Ls)] * np.interp(abs(a), [0, 1.0, 2.0, 2.6, PI], prof) * J(.05); C, r = tongue(a, line0(abs(a)) + dz, L_, ph=ph0 + abs(i + off) * phs, m=m, **k); flare(C, w * vw[(i * 5 + (i // 7)) % len(vw)] * (.86 + .28 * (L_ / max(Ls)) ** 1.), unit(r + V(0, 0, .60)), pl, 'head', licks if i % 2 else (), nx=nx, W=W, back=bk, th=th)
VW = (1.30, .46, .82, .34, 1.02, .60, .40, .92, .52); crown(74, .006, (.24, .37, .27, .34, .20, .31), .0100, 'f0', 0., bk=False, fwd=.05, back=.02, lick=.42, lp=1.3, wob=.065, dig=.040, m=11, nx=3, W='slim', th=.30, phs=.31, vw=VW); crown(54, -.018, (.45, .62, .39, .53, .33), .0158, 'f0', .5, bk=False, fwd=.07, back=.13, lick=.56, lp=1.5, wob=.090, dig=.045, m=14, nx=3, W='slim', th=.30, phs=.39, ph0=1.4, vw=VW); crown(29, -.055, (.64, .82, .56, .72), .0260, 'f1', 0., fwd=.06, back=.28, lick=.60, lp=1.6, wob=.100, flick=.08, m=15, nx=3, W='slim', th=.28, phs=.62, ph0=2.8, vw=(1.15, .62, .90, .48, 1.02))
crown(19, -.105, (.92, .74, .84), .0420, 'f1b', .5, fwd=.06, back=.42, lick=.60, lp=1.8, wob=.100, flick=.12, m=16, nx=3, licks=((.38, .46, 1),), phs=.80, ph0=4.2, th=.28); crown(13, -.172, (.84, 1.08), .0600, 'f2', 0., amax=2.7, back=.55, lick=.60, lp=1.9, wob=.110, flick=.16, m=16, nx=5, licks=((.34, .46, 1), (.52, .36, -1)), phs=1.1, ph0=5.6)
for i in range(12):   # the twelve great flames of his story: bundles of four broad soft strands in one calm curve (thin wavy ones turn into bent sticks from afar), dawn at the root, night with its stars at the end
    a0 = (i - 5.5) * PI / 6 * .80; k0 = np.interp(abs(a0), [0, .8, 1.6, 2.4], [1.26, 1.22, 1.06, .84]) * (1., .88, 1.06)[i % 3]
    for j in range(4): a = a0 + (j - 1.5) * .062; C, r = tongue(a, -.225 - .012 * (j % 2), k0 * (1.02, .90, 1.12, .94)[j], out=.98, back=.72, lick=.62, wob=.060, lp=1.6, flick=.24, ph=1.2 + i * 2.6 + (j - 1.5) * .30, m=20); ray(C, .056 * (.9, 1., 1.15, .95)[j], unit(r + V(0, .10, .50)), 'great', 'head', False, 'flame', th=.34, m=20, nx=3)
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
for r__, (k, L_, w, n_) in enumerate(((1.25, .15, .0100, 13), (.85, .22, .0120, 13), (.50, .31, .0140, 12), (.20, .40, .0160, 11))):   # forelocks: the short fur of the forehead grows into the mane, longer from row to row, no edge between the two
    for i in range(n_): x = (i + .5 * (r__ % 2)) * .138 / (n_ - .5); p, n = K.hit(h(x, .09, .03), V(0, 1, k), .5); lie(p, n, V(x * 4.5, 1., -.50), L_ * J(.14), w, 'head', 'f0', .20, .22, x < 1e-6, .09 * (-1) ** i, 9, 3)
for j, t in enumerate((.04, .20, .36, .52, .68)):
    for i in range(7):
        a = (i + .5 * (j % 2)) * PI / 6.5
        if a > 2.0: continue
        p, T, n = K.aim(K.nline, t, a, .8); lie(p, n, -T * .8 + V(np.sin(a) * .12, -.40 * np.sin(a), -.5), (.46 + .10 * t) * J(.10), .062, 'chest' if t < .3 else 'neck' if t < .6 else 'head', 'nape' if t < .5 else 'f2', .08, .10, a < .01, .06 * (-1) ** i)
# ------------------------------------------------------------------ the source: a small sun has risen in his breast, and the flames of the breast stream out of it
SY = 1.330; SR = .122; o_, n_s = K.hit(V(0, SY, L * .85), V(0, 0, 1), .8); SR = .108; SUN = o_ - n_s * .150; LAMP = o_ + n_s * .050; b.cut('chest', o_ - n_s * .026, [.112, .122, .108], .050, rot(np.degrees(np.arctan2(-n_s[1], n_s[2]))))   # a hollow in the breast, soft at its edge, the sun stands at its bottom
la, lo_ = np.linspace(0, PI, 22), np.arange(32) / 32 * 2 * PI; ax = unit(V(0, .04, 1)); a1 = X_; a2 = np.cross(ax, a1); sv_ = np.stack([np.outer(np.sin(la), np.cos(lo_)), np.outer(np.sin(la), np.sin(lo_)), np.outer(np.cos(la), np.ones(32))], 2).reshape(-1, 3); sv_ = sv_[:, :1] * a1 + sv_[:, 1:2] * a2 + sv_[:, 2:] * ax
sf = np.array([t for i in range(21) for j in range(32) for t in ([i * 32 + j, (i + 1) * 32 + j, i * 32 + (j + 1) % 32], [i * 32 + (j + 1) % 32, (i + 1) * 32 + j, (i + 1) * 32 + (j + 1) % 32])]); q_ = np.cross(sv_[sf[:, 1]] - sv_[sf[:, 0]], sv_[sf[:, 2]] - sv_[sf[:, 0]]); sf = sf if (q_ * sv_[sf[:, 0]]).sum() > 0 else sf[:, ::-1]
K.parts.append(((SUN + SR * sv_, sf, np.c_[np.clip(np.repeat(la, 32) / (PI * .36), 0, 1) * .9995 + 2 * K.T('sunc'), np.full(len(sv_), .5)]), 8, 'chest', False))
def out_of_sun(n_, rr, Ls, w, pl, off, low, m=11, nx=3):
    for i in range(n_ + 1):
        a = (i + off) * PI / n_
        if a > (2.25 if pl == 'heart' else PI + .01): continue   # straight below the light the coat stays quiet
        e_ = V(np.sin(a), np.cos(a), 0); mid = a < .01 or a > PI - .01; p, n = K.hit(V(e_[0] * rr, SY + e_[1] * rr, L * .80), V(0, 0, 1), .8); L_ = Ls[i % len(Ls)] * np.interp(a, [0, .8, 1.6, PI], [.55, .85, 1., 1.15]) * (1 if mid else J(.10))
        lie(p, n, e_ + V(e_[0] * .3, low, -.25), L_, w, 'chest' if p[1] < 1.52 else 'neck', 'f1' if pl == 'brst' and a < 1.25 else pl, .12, .14, mid, .07 * (-1) ** i, m, nx)
out_of_sun(13, .175, (.52, .66, .46), .044, 'brst', .5, -.80, 12); out_of_sun(14, .145, (.44, .58, .36, .50), .036, 'brst', 0., -.50, 12); out_of_sun(15, .152, (.34, .44, .30), .0200, 'heart', .5, -.30, 12)
for i, (a, dx, L_, w, up_, pl_) in enumerate(((.10, .10, .30, .0085, .20, 'f0'), (.32, -.22, .25, .0110, .16, 'f1'), (.55, -.10, .33, .0080, .22, 'f0'), (.80, -.42, .24, .0095, .15, 'f1'), (1.06, -.30, .30, .0075, .20, 'f0'), (1.34, -.62, .22, .0090, .14, 'f1'))):   # they hang over the light like grass over a lamp
    e_ = V(np.sin(a), np.cos(a), 0); p, n = K.hit(V(e_[0] * .136, SY + e_[1] * .140, L * .80), V(0, 0, 1), .8); lie(p, n, V(dx, -1. if a < 1.9 else -.45, 0), L_, w, 'chest', pl_, up_, .05, False, .10 * (-1) ** i, 12, 3)
for x_, y_, L_, w, pl_ in ((.018, .205, .30, .030, 'f1'), (.060, .185, .33, .032, 'f0'), (.100, .160, .30, .032, 'f1'), (.040, .150, .20, .022, 'f0'), (.128, .110, .30, .032, 'f1'), (.082, .120, .19, .022, 'f0')): p, n = K.hit(V(x_, SY + y_, L * .80), V(0, 0, 1), .8); lie(p, n, V(-.10 if x_ > .03 else .10, -1, .10), L_, w, 'chest', pl_, .17, .15, False, .08 if x_ > .05 else -.05, 10, 3)
AT_ = unit(f_[1] - f_[0]); A0 = unit(X_ - AT_ * AT_[0]); A1 = np.cross(AT_, A0); A1 = A1 * np.sign(A1[2])
for j, t in enumerate((-.20, -.08, .04)):   # they lie along the arm, so they stay on it when he lifts the paw
    for i in range(7):
        a = rad(-28 + 24 * i + 12 * (j % 2))
        if a > rad(128 - 10 * j): continue
        p, n = K.hit(lerp(f_[0], f_[1], t), A0 * np.cos(a) + A1 * np.sin(a), .6)
        if np.linalg.norm(p - lerp(f_[0], f_[1], t)) > .34: continue
        lie(p, n, AT_ + n * .03, (.25 - .012 * j) * J(.10), .033, 'chest', ('f1', 'brst', 'brst')[j], .030, .012, False, .10 * (-1) ** (i + j), 9, 3)
for i, (x, z, L_, w) in enumerate(((0, -.070, .085, .013), (.022, -.080, .090, .012), (.044, -.100, .100, .012), (.010, -.100, .120, .013), (.032, -.120, .130, .013), (.058, -.135, .125, .012), (0, -.130, .160, .014), (.022, -.155, .170, .014), (.046, -.165, .165, .013), (.072, -.175, .155, .012), (.010, -.185, .200, .015), (.036, -.200, .200, .014))):   # chin: short locks that lie back and run into the breast
    p, n = K.hit(h(x * .9, -.188, Z + z), V(x * .8, -.6, .10), .3); q = p - n * .012; L_ = L_ * 1.45; t = q + V(x * .35, -.60 * L_, -.76 * L_); ray([q, lerp(q, t, .34) + n * .016, lerp(q, t, .70) + n * .012, t + V(0, -.010, .012)], w * .85, unit(n + V(0, 0, .35)), 'f0', 'jaw', x > 0, 'slim', m=8, nx=3)
def tube(P, r, pl, bone, mirror=False, seg=8):
    P = np.asarray(P, float); m = len(P); T = unit3(np.gradient(P, axis=0)); R = np.broadcast_to(r, m); u = np.cross(T[0], V(.3, .5, .81)); F_ = []
    for t in T: u = unit(u - t * (u @ t)); F_.append((u, np.cross(t, u)))
    a = np.arange(seg) / seg * 2 * PI; v = np.concatenate([P[i] + R[i] * (np.outer(np.cos(a), F_[i][0]) + np.outer(np.sin(a), F_[i][1])) for i in range(m)]); f = np.array([t for i in range(m - 1) for j in range(seg) for t in ([i * seg + j, i * seg + (j + 1) % seg, (i + 1) * seg + j], [i * seg + (j + 1) % seg, (i + 1) * seg + (j + 1) % seg, (i + 1) * seg + j])])
    q = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (q * (v[f[:, 0]] - P[f[:, 0] // seg])).sum() > 0 else f[:, ::-1]; K.parts.append(((v, f, np.c_[np.repeat(np.linspace(0, 1, m), seg) * .9995 + 2 * K.T(pl), np.full(len(v), .5)]), 8, bone, mirror))
# ------------------------------------------------------------------ the face wears short fur that follows the form: from the nose outwards, longer and longer, until it is mane
pal('fg', ['#f58a2c', '#ffa93e', '#ffc65c', '#ffe09a'], rim='#ffe2a0', core='#ffc860', glow=(.05, .16), dim=.30, in_=.05, edge=.25); pal('fr', ['#d8503e', '#f27348', '#ff9c60', '#ffcb94'], rim='#ffc79a', core='#ff9a62', glow=(.03, .12), dim=.32, in_=.05, edge=.25); pal('fl', ['#ffb23e', '#ffd05c', '#ffe898', '#fffbe2'], rim='#fffbe6', core='#fff0b0', glow=(.22, .62), dim=.12, in_=.12, edge=.35)
pal('fc', ['#f2ae74', '#ffd2a0', '#ffe8c4', '#fff8e4'], rim='#fff6dc', core='#ffeccc', glow=(.04, .12), dim=.25, in_=.04, edge=.25); pal('fe', ['#2c0f48', '#45186a', '#7a2c86', '#c05a94'], rim='#8a3a90', core='#3a1458', glow=(.0, .06), dim=.0, in_=.0, edge=.2); pal('wh', ['#ffe08a', '#fff2c0', '#ffffff'], glow=(.55, .95), in_=.1, dim=0.)
FB = K.base; NO = h(0, -.015, Z)
def onto(Q, lift):
    for _ in range(2): g_ = grads(FB, Q); Q = Q - g_ * (field(FB, Q) - lift)[:, None]
    return Q, g_
pal('coat', ['#ffffff'], glow=(0., 0.)); K.pals['coat']['skin'] = 1
BN = [q[0] for q in b.bones]; BI = {q: i for i, q in enumerate(BN)}; _pr = lambda q, c_: BI[q[:-1] + c_] if q[-1] in 'LR' and q[:-1] + 'R' in BI else BI[q]; SIDE = np.array([[_pr(q, 'L'), _pr(q, 'R')] for q in BN])
def skinpoints(n, lo, hi, seed):
    g = np.random.default_rng(seed); P = g.uniform(lo, hi, (n, 3)); P = P[np.abs(field(FB, P)) < .045]
    for _ in range(4): P = P - grads(FB, P) * np.clip(field(FB, P), -.05, .05)[:, None]
    P = P[(np.abs(field(FB, P)) < .002) & (P[:, 0] > .003)]; return P, grads(FB, P), g
def down(n, lo, hi, keep, flow, size, pick, seed=11, gap=.30, w=.24, m=4):
    """Baby down: very many short flat blades with round tips that lie close along the form, each in the colour of the skin under it."""
    P, N, g = skinpoints(n, lo, hi, seed); k = keep(P, N); P, N = P[k], N[k]; L_ = size(P); got = []; Q = np.zeros((len(P), 3)); G = np.zeros(len(P)); c = 0
    for i in range(len(P)):
        if c == 0 or (((Q[:c] - P[i]) ** 2).sum(1) > (gap * .5 * (G[:c] + L_[i])) ** 2).all(): Q[c] = P[i]; G[c] = L_[i]; c += 1; got.append(i)
    P, N, L_ = P[got], N[got], L_[got] * g.uniform(.82, 1.2, c); d = flow(P, N); d = unit3(d - N * (d * N).sum(1, keepdims=True)); d = unit3(d + np.cross(N, d) * g.uniform(-.30, .30, c)[:, None]); bo = skin(FB, P, len(BN), SIDE).argmax(1); pl = np.array(pick(P, N, g)); B_ = np.cross(d, N); wd = L_ * w * g.uniform(.85, 1.15, c); t = np.array([0, .36, .74, 1.] if m == 4 else [0, .5, 1.]); W4 = np.array([.70, 1., .86, .30] if m == 4 else [.80, 1., .26]); LF = (-.05, .030, .055, .060) if m == 4 else (-.05, .060, .080); V_ = np.zeros((c, m, 3, 3)); C = P - N * .003
    for k in range(m):
        q = C + d * (L_ * t[k])[:, None]; q, gd = onto(q, L_ * LF[k])
        for x in range(3): V_[:, k, x] = q + B_ * (wd * W4[k] * (x - 1))[:, None] + gd * (wd * W4[k] * (.20 if x == 1 else -.04))[:, None]
    F0 = np.array([z for k in range(m - 1) for x in range(2) for z in ([k * 3 + x, k * 3 + x + 1, k * 3 + x + 3], [k * 3 + x + 1, k * 3 + x + 4, k * 3 + x + 3])]); v = V_[0].reshape(-1, 3); F0 = F0 if np.cross(v[F0[4, 1]] - v[F0[4, 0]], v[F0[4, 2]] - v[F0[4, 0]]) @ N[0] > 0 else F0[:, ::-1]; X3 = np.array([0, .5, 1.])
    for j in np.unique(bo):
        for p_ in np.unique(pl[bo == j]):
            z = (bo == j) & (pl == p_); k = int(z.sum()); K.parts.append(((V_[z].reshape(-1, 3), (F0[None] + np.arange(k)[:, None, None] * m * 3).reshape(-1, 3), np.c_[np.tile(np.repeat(t, 3), k) * .9995 + 2 * K.T(str(p_)), np.tile(X3, k * m)]), 8, BN[j], True))
    return c
def k_face(P, N):
    q = K.hp(P); x, y, z = q.T; ey = K.ball_; E = P - ey['c']; eu, ev = E @ ey['u'] / ey['z'], E @ ey['v'] / ey['z']; rr = np.hypot(eu / 1.10, ev / .86); fr = E @ ey['d'] > 0; u = lipu(x, z); wr = np.linalg.norm(q - V(0, -.03, Z), axis=1); hair = np.array([line0(k) for k in np.arctan2(x, y + .03)])
    nose = (z > Z - .075) & (x < .060) & (y > -.074) & (y < .004); lip = (np.abs(y - LIP(u)) < np.interp(u, [0, .10, .16, .24, .45], [.007, .012, .016, .010, .009])) & (z > .06); mid = (x < .006) & (y < -.06) & (y > -.16) & (z > Z - .14)
    return ((poly(eu, ev, ey['shape']) > np.where(ev > 0, .07, .10)) | ~fr) & (z > hair - .030) & ~nose & ~lip & ~mid & (np.linalg.norm(q, axis=1) < .56) & (y > -.25)
def f_face(P, N): q = K.hp(P); y, z = q[:, 1], q[:, 2]; return unit3(P - NO) + V(0, 1, 0) * (.55 * smooth(.03, .14, y))[:, None] - V(0, 1, 0) * (.35 * smooth(.02, -.08, y) * smooth(.36, .22, z))[:, None]
s_face = lambda P: np.interp(np.linalg.norm(K.hp(P) - V(0, -.03, Z), axis=1), [.04, .09, .16, .26, .36, .48], [.017, .021, .029, .043, .060, .080]) * H
def f_both(P, N): sg = np.where(P[:, 0] < 0, -1., 1.); A = P.copy(); A[:, 0] *= sg; d = f_face(A, N); d[:, 0] *= sg; return d
near_ = lambda P: np.linalg.norm(K.hp(P) - V(0, -.03, Z), axis=1) < .235
pal('fcoat', ['#ffffff'], glow=(0., 0.)); K.pals['fcoat'].update(skin=1, ct=(.70, 1.20))
print('fur of the face', down(90000, h(0, -.27, .20), h(.22, .20, Z + .04), lambda P, N: k_face(P, N) & near_(P), f_face, s_face, lambda P, N, g: ['fcoat'] * len(P), seed=5, gap=.44, w=.23, m=3), down(60000, h(0, -.27, -.12), h(.30, .27, Z + .04), lambda P, N: k_face(P, N) & ~near_(P), f_face, s_face, lambda P, N, g: ['fcoat'] * len(P), seed=6, gap=.36, w=.21, m=3), flush=True)
# the forelegs wear short fur too: down the arm, a little to the back, shorter towards the paw; and a tuft at the elbow
_leg = lambda P: np.clip((f_[0][1] - P[:, 1]) / (f_[0][1] - f_[2][1]), 0, 1.2)
def k_arm(P, N): return (skin(FB, P, len(BN), SIDE)[:, [BI['faR'], BI['fbR'], BI['fcR']]].sum(1) > .55) & (P[:, 1] > f_[2][1] - .07) & (P[:, 1] < f_[0][1] + .10)
print('fur of the forelegs', down(60000, np.minimum.reduce(f_) - V(.22, .0, .26), np.maximum.reduce(f_) + V(.26, .12, .26), k_arm, lambda P, N: np.tile(V(.04, -1., -.34), (len(P), 1)), lambda P: np.interp(_leg(P), [0, .45, 1.], [.085, .068, .046]), lambda P, N, g: ['fcoat'] * len(P), seed=12, gap=.56, w=.20, m=3), flush=True)
for i, (x_, y_, L_) in enumerate(((.55, .05, .15), (.05, .03, .19), (-.45, .04, .15), (.32, -.05, .15), (-.18, -.06, .16))): p, n = K.hit(f_[1] + V(0, y_, 0), V(x_, -.10, -1), .4); lie(p, n, V(.2 * x_, -.75, -.60), L_, .026, 'fbR', ('nape', 'f2')[i % 2], .10, .10, False, .08 * (-1) ** i, 8, 3)
# ears: thick round shells, furred behind, light glows through the skin; they stand IN the mane and strands of it lie in front of them
def ear():
    global EC_, EM_, FB
    p, r_ = root(EAR_A, .058); up = unit(V(.50, .85, -.12)); nn = V(.40, -.04, .92); nn = unit(nn - up * (nn @ up)); q = np.cross(up, nn); q = q * np.sign(q[0]); EM_ = np.stack([q, up, nn], 1); EC_ = p + up * .064
    b.ell('head', EC_, [.092, .100, .044], .030, EM_); b.ell('head', p - up * .010 - nn * .008, [.074, .060, .052], .05, EM_); b.cut('head', EC_ + nn * .040 + up * .004, [.064, .072, .048], .030, EM_)
    K.freeze(); keep_, FB = FB, K.base; e_ = lambda P: (P - EC_) @ EM_
    print('fur of the ears', down(26000, EC_ - .13, EC_ + .13, lambda P, N: (lambda Q: (np.linalg.norm(Q / V(.092, .100, .044), axis=1) < 1.25) & ((N @ EM_[:, 2] < .30) | (np.linalg.norm(Q[:, :2] / V(.092, .100), axis=1) > .86)) & (Q[:, 1] > -.070))(e_(P)), lambda P, N: unit3(P - (EC_ - EM_[:, 1] * .11)) - EM_[:, 2] * .15, lambda P: np.full(len(P), .036), lambda P, N, g: ['fcoat'] * len(P), seed=8, gap=.34, w=.25, m=3), flush=True)
    for i, (x_, k, w) in enumerate(((-.90, .110, .0070), (-.70, .150, .0075), (-.50, .128, .0068), (-.28, .165, .0074), (-.06, .135, .0068), (.18, .150, .0072), (.42, .112, .0066), (.66, .092, .0064))): b0 = EC_ - up * (.062 + .010 * (1 - abs(x_))) + q * (.062 * x_) + nn * .006; ray([b0, b0 + up * k * .36 + nn * .016 + q * .014, b0 + up * k * .72 + nn * .018 + q * .034, b0 + up * k + nn * .006 + q * .060], w, nn, 'fl' if i % 2 else 'f0', 'head', True, 'slim', m=8, nx=3, back=False)   # soft hair inside
    for i, (x_, y_, k, w, tx, pl_) in enumerate(((-1.25, -.02, .27, .0125, .02, 'f0'), (-.95, -.05, .20, .0100, .10, 'f0'), (-.62, -.062, .24, .0120, .03, 'f1'), (-.28, -.070, .17, .0095, .13, 'f0'), (.05, -.072, .23, .0120, .05, 'f0'), (.40, -.066, .16, .0095, .16, 'f1'), (.74, -.055, .22, .0115, .09, 'f0'), (1.05, -.030, .19, .0100, .12, 'f0'), (1.30, .00, .26, .0125, .06, 'f1'))):   # the mane in front of it
        b0 = EC_ + q * (.084 * x_) + up * y_ + nn * .012; g0, _n = K.hit(b0 - nn * .06, nn, .2); g0 = g0 - nn * .010; ray([g0, g0 + up * k * .30 + nn * .034 + q * (.10 * tx), g0 + up * k * .66 + nn * .030 + q * (.55 * tx * k * 2), g0 + up * k * .97 - nn * .012 + q * (tx * k * 2.4)], w, nn, pl_, 'head', True, 'slim', m=12, nx=3, back=False)
    FB = keep_
ear()
# whiskers: fine threads of light out of the pads; and the tip of a fang under each upper lip
WHP = []
for rw_, (yy, n_) in enumerate(((-.086, 3), (-.106, 4), (-.126, 3))):
    for i in range(n_):
        z_ = Z - .070 - .026 * i - .010 * (rw_ % 2); p, n = K.hit(h(0, yy, z_), V(1, 0, .25), .4); WHP.append((p, n))
        if (i + rw_) % 2 and i: continue
        d = unit(n + V(.4, .16 - .20 * rw_, -.10 - .22 * i)); k = (.30, .38, .33, .28)[i]; ray([p - n * .006, p + d * k * .36 + V(0, .012, 0), p + d * k * .72 + V(0, .004 - .010 * rw_, -.030), p + d * k + V(0, -.030 - .015 * rw_, -.085)], .0016, V(0, .8, .6), 'wh', 'head', True, 'slim', th=.9, m=10, nx=3)
q_, d_ = lippt(.150, lambda o, d: K.hit(o - d * .10, d, .5)[0]); fg_ = q_ - d_ * .008 + V(0, .008, 0); tube(catmull([fg_ + V(0, .020, 0), fg_ + V(0, .002, 0) + d_ * .001, fg_ + V(0, -.008, -.001) + d_ * .001, fg_ + V(0, -.016, -.004)], 9), np.array([.0082, .0084, .0080, .0073, .0062, .0050, .0036, .0020, .0004]), 'claw', 'head', True, 8)
# ------------------------------------------------------------------ dusk wisps trail from elbow, hock and wrist; the tail ends in the first light
for bone, J0, L_, sc in (('bbR', r_[2] + V(0, .07, -.030), .50, 1.),):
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
    u = u + .085 * smooth(.35, 1.0, Yy); paw = smooth(.40, .04, Yy); u = u * (1 - paw) + paw * (.34 + .46 * smooth(.30, .02, Yy))
    beh = smooth(.80, .60, Zz) * smooth(1.30, 1.55, Yy); u = u - (u - .34) * .85 * beh; c_ = sky(u)
    # short fur: strands that run down with the body, and lift a little
    s1_ = noise3(np.c_[P[:, 0] * 46, P[:, 1] * 7 + 1.3 * Zz, P[:, 2] * 46], 1., 3) - .5; s2_ = noise3(np.c_[P[:, 0] * 95, P[:, 1] * 15 + 2.6 * Zz, P[:, 2] * 95], 1., 2) - .5; strand = s1_ + .7 * s2_; legs = smooth(.10, .22, Yy); c_ = c_ * (1 + .95 * strand * legs)[:, None]; hm = hm + .0085 * strand * legs; ro = ro + .12
    # long clouds of dawn, lit from below
    f1 = noise3(np.c_[P[:, 0] * 2.0, (Yy + .10 * np.sin(Zz * 3)) * 9.5, Zz * 1.5] + 5, 1., 4); f2 = noise3(np.c_[P[:, 0] * 2.0, (Yy + .012 + .10 * np.sin(Zz * 3)) * 9.5, Zz * 1.5] + 5, 1., 4); zone = smooth(.17, .30, u) * smooth(.78, .62, u) * smooth(.45, .75, Yy) * smooth(.45, .05, Zz); cl = smooth(.50, .60, f1) * zone; ed = smooth(.0, .05, f2 - f1 + .02) * cl; c_ = mix(c_, sky(u + .17), .75 * cl); c_ = mix(c_, sky(u + .34), .55 * ed); em = em + sky(u + .30) * (.10 * ed)[:, None]
    hz_ = smooth(.42, .66, noise3(P * V(1, 1.6, 1) + 9, 3.2, 3)) * smooth(.34, .16, u); c_ = mix(c_, X('#3c2a96'), .55 * hz_)
    # muscles: the grooves between them are deeper in colour
    cav = np.clip((.034 - field(K.base, P + N * .034)) / .034, 0, 1) * smooth(.06, .16, Yy); c_ = c_ * (1 - .85 * np.clip(cav * 1.5, 0, .6))[:, None]
    # veins of light run down the legs like dawn over a ridge, and gather in the paws
    wx = noise3(P * V(5, 2.2, 5) + 3, 1., 3) - .5; v1 = np.abs(noise3(np.c_[P[:, 0] * 9 + 1.6 * wx, P[:, 1] * 2.1, P[:, 2] * 9 + 1.6 * wx], 1., 2) - .5); lz = smooth(1.02, .55, Yy) * (Zz > -1.0); vw = lerp(.010, .024, smooth(.8, .1, Yy)); vn = smooth(1.2, .55, v1 / vw) * lz; vh = np.exp(-(v1 / (vw * 3.2)) ** 2) * lz; pt = smooth(.9, .05, Yy); c_ = mix(c_, ramp(['#e0508e', '#ff8a56', '#ffc458'], pt), .60 * vh); c_ = mix(c_, ramp(['#ff9a6a', '#ffcf6a', '#fff2c0'], pt), .92 * vn); em = em + ramp(['#e8608a', '#ff9a4a', '#ffc85a'], pt) * (.20 * vh * (.4 + .6 * pt) + .75 * vn * (.45 + .55 * pt))[:, None]
    pg = smooth(.26, .02, Yy); c_ = mix(c_, X('#ffd070'), .42 * pg); em = em + X('#ffb04a') * (.34 * pg)[:, None]
    # the last stars
    ng = smooth(.33, .22, u); cell = .075; g = np.floor(P / cell); hs = lambda k: (np.sin(g @ V(12.9898, 78.233, 37.719) + k * 17.17) * 43758.5453) % 1; ce = (g + .5 + .32 * np.stack([hs(1), hs(2), hs(3)], 1) * 2 - .32) * cell; d = np.linalg.norm(P - ce, axis=1); st = smooth(1.2, .5, d / (.0022 + .0040 * hs(4) ** 3)) * (hs(5) > .42) * ng; c_ = mix(c_, X('#eef0ff'), st); em = em + X('#dfe4ff') * (st * .9)[:, None]
    fl = smooth(.05, -.30, Zz) * smooth(.66, 1.06, Yy) * smooth(-1.75, -1.15, Zz); w1 = noise3(np.c_[P[:, 0] * 2.2, (Yy + .16 * np.sin(Zz * 2.2)) * 7.5, Zz * 1.6] + 21, 1., 4); w2 = noise3(np.c_[P[:, 0] * 2.2, (Yy + .020 + .16 * np.sin(Zz * 2.2)) * 7.5, Zz * 1.6] + 21, 1., 4); cm = smooth(.47, .60, w1) * fl; ce_ = np.clip((w1 - w2) * 16 + .25, 0, 1) * cm; cc_ = ramp(['#3a2a9c', '#6a2fa8', '#b83a92', '#f0647a'], np.clip((Zz + 1.2) / 1.05, 0, 1)); c_ = mix(c_, cc_, .70 * cm); c_ = mix(c_, ramp(['#8a4ac8', '#e060a0', '#ff9a78'], np.clip((Zz + 1.2) / 1.05, 0, 1)), .75 * ce_); em = em + cc_ * (.16 * ce_)[:, None]
    for p_, n_, r in STARS: D = A - p_; t1 = unit(np.cross(V(0, 1, 0), n_)); t2 = np.cross(n_, t1); s1, s2 = D @ t1, D @ t2; rr_ = np.hypot(s1, s2) / r; on = np.abs(D @ n_) < .05; m = np.maximum(smooth(.30, .16, rr_), np.exp(-rr_ * 2.6) * np.cos(4 * np.arctan2(s2, s1)) ** 16) * on; hl = np.exp(-(rr_ / .62) ** 2) * .42 * on; c_ = mix(c_, X('#fff6da'), np.clip(m + .5 * hl, 0, 1)); em = em + X('#fff0c4') * (m + hl * (1 - m) * .6)[:, None]
    # light breaks through the seams
    bm = beams(A) * smooth(.86, .70, u); c_ = mix(c_, ramp(['#d9467e', '#ff6f52', '#ffa63e', '#ffcf62'], np.clip(bm * 1.1, 0, 1)), .95 * smooth(.02, .40, bm)); em = em + X('#ff9a3e') * (.26 * bm ** 1.5)[:, None]
    # the face
    hd = smooth(.60, .54, np.linalg.norm(q, axis=1)) * smooth(-.26, -.20, y) * smooth(-.20, -.08, z); X3 = np.c_[x, y, z]; bl = lambda c0, r0, a=1.25, b_=.6: smooth(a, b_, np.linalg.norm((X3 - V(*c0)) / V(*r0), axis=1))
    fc = mix(X('#ffb648'), X('#f0783c'), smooth(.13, .25, x + .3 * np.maximum(0, .08 - z))); fc = mix(fc, X('#ff9d44'), .7 * smooth(.09, .20, y)); fc = mix(fc, X('#ffdf86'), .85 * bl((0, .02, .30), (.050, .09, .16))); fc = mix(fc, X('#ffd394'), bl((.045, -.105, Z - .06), (.085, .052, .13))); fc = mix(fc, X('#ffbe7c'), .9 * bl((0, -.185, Z - .10), (.075, .055, .11))); fc = mix(fc, X('#e0503e'), .55 * bl((.150, -.112, .150), (.070, .034, .110))); fc = mix(fc, X('#ffd88c'), .60 * bl((.138, .006, .175), (.056, .022, .075))); fc = mix(fc, X('#ffe2a0'), .55 * bl((.108, .164, .165), (.080, .026, .080))); fc = mix(fc, X('#e8643a'), .40 * bl((.052, .040, .270), (.020, .060, .070)))
    ey = K.ball_; D = A - ey['c']; eu, ev, ew = D @ ey['u'] / ey['z'], D @ ey['v'] / ey['z'], D @ ey['d']; rr = np.hypot(eu, ev); fr_ = ew > 0; gp = (np.linalg.norm(D, axis=1) - ey['R']) / H
    wing = poly(eu, ev, WING); tear = poly(eu, ev, [(-1.02, -.26), (-1.30, -.52), (-1.42, -1.05), (-1.30, -1.75), (-1.12, -1.05), (-.86, -.60)]); shd = np.exp(-(rr / 1.75) ** 4) * fr_; fc = mix(fc, X('#f08a4c'), .30 * shd); fc = mix(fc, X('#6a2a62'), .30 * smooth(.10, -.10, wing) * smooth(.62, .95, eu) * fr_)
    lw = np.interp(y, [.070, .110, .160, .215, .275], [.0, .009, .0160, .0120, .0]); sm = smooth(.0025, -.0025, x - lw) * (z > .0) * (y > .07); fc = mix(fc, X('#fff6cc'), sm)
    for x0, x1, y0, y1, w0 in ((.038, .070, .152, .240, .0085), (.080, .126, .180, .240, .0065)): t = np.clip((y - y0) / (y1 - y0), 0, 1); m = smooth(.0025, -.0025, np.abs(x - lerp(x0, x1, t ** .8)) - w0 * np.sin(PI * t) ** .8) * (z > .0) * (y > y0) * (y < y1); fc = mix(fc, X('#fff0b4'), m); sm = np.maximum(sm, m * .7)
    nz_ = z > Z - .055; ns = poly(x, y, [(-.01, -.008), (.030, -.007), (.054, -.020), (.049, -.040), (.027, -.057), (.009, -.070), (-.01, -.074)]); fc = mix(fc, X('#b0563e'), .70 * smooth(.022, .004, ns) * nz_); fc = mix(fc, X('#2c0f3c'), smooth(.006, .001, ns) * nz_ * .85); peb = noise3(P, 150., 2) - .5; nm_ = smooth(.003, -.003, ns) * nz_; fc = mix(fc, mix(X('#3c1648'), X('#8a4078'), smooth(-.055, -.010, y)) * (1 + .5 * peb)[:, None], nm_); hm = hm + .0016 * peb * nm_; fc = mix(fc, X('#1c0826'), smooth(1.15, .75, np.linalg.norm((X3 - V(.026, -.046, Z + .012)) / V(.013, .0100, .022), axis=1)))
    u_ = lipu(x, z); ly = LIP(u_); fw_ = z > .06; fc = mix(fc, X('#3a1240'), smooth(.0045, .0020, x) * smooth(-.066, -.072, y) * (y > ly) * (z > Z - .11) * .9); op_ = np.exp(-((u_ - .15) / .060) ** 2); k = .0044 + .0020 * op_; fd = smooth(.448, .405, u_) * fw_; fc = mix(fc, X('#8a3a5c'), .60 * smooth(.022, .008, ly - y) * (y < ly) * fd); fc = mix(fc, X('#2c0c34'), smooth(1.35, .75, np.abs(y - ly + .003 * op_) / k) * fd)
    dw = np.min(np.stack([np.linalg.norm(A - w_[0], axis=1) for w_ in WHP]), 0); fc = mix(fc, X('#a24a34'), .85 * smooth(.0062, .0036, dw))
    wn = X3 - V(0, -.030, Z + .01); wr = np.linalg.norm(wn, axis=1) + 1e-6; fa = np.arctan2(wn[:, 1], wn[:, 0] + .004); fb = np.arccos(np.clip(-wn[:, 2] / wr, -1, 1)); fur = noise3(np.c_[fa * 30, fb * 24, wr * 9 + 3], 1., 3) - .5; fur = fur + .6 * (noise3(np.c_[fa * 62, fb * 50, wr * 17], 1., 2) - .5); fon = smooth(.040, .085, wr) * (1 - .8 * smooth(1.6, 1.3, rr) * fr_); fc = fc * (1 + .75 * fur * fon)[:, None]; hm = hm + .0040 * fur * fon * hd
    bz = smooth(1.9, 1.2, np.hypot(eu / 1.15, (ev - .75) / 1.0)) * (z > .02); fc = mix(fc, X('#ffcf70'), .55 * bz * smooth(.05, .22, poly(eu, ev, ey['shape'])))   # over the eye the coat is lighter, as on all big cats, not darker
    on_ = hd > .02
    if on_.any() and hasattr(K, 'mesh'):
        ds = lambda p: np.linalg.norm(K.hp(p) - V(0, -.03, Z), axis=1); hf, rf, sf_ = kit.fur(K, P[on_], N[on_], lambda p: np.where(np.linalg.norm(K.hp(p), axis=1) < .60, np.interp(ds(p), [.04, .14, .30, .50], [.0085, .012, .020, .030]) * H, .16), f_both, None, .060, 5, 3.0); k_ = (fon * hd)[on_]
        fc[on_] = fc[on_] * (1 + .26 * (rf - .5) * k_)[:, None]; fc[on_] = mix(fc[on_], fc[on_] * V(.84, .62, .50), .50 * sf_ * k_ * (1 - .85 * bz[on_])); hm[on_] = hm[on_] + hf * k_
    fh = np.exp(-((x / .062) ** 2 + ((y - .165) / .085) ** 2)) * (z > .0); fc = mix(fc, X('#ffe9a4'), .65 * fh); em = em + X('#ffa63e') * (.55 * fh * hd)[:, None]
    em = em + c_ * (.13 * (1 - hd))[:, None]; c_ = mix(c_, fc, hd); em = em * (1 - hd * (1 - fh))[:, None] + X('#ffce5a') * (sm * hd * .60)[:, None] + fc * (hd * (.05 + .34 * bz))[:, None]; up = smooth(-.7, .3, ev); lid = smooth(.085, .015, poly(eu, ev, ey['shape'])) * smooth(1.55, 1.30, rr) * fr_; c_ = mix(c_, X('#8a4538'), lid * lerp(.45, .75, up))
    eq = (A - EC_) @ EM_; ea = smooth(1.40, 1.20, np.linalg.norm(eq / V(.092, .100, .044), axis=1)) * smooth(-.085, -.060, eq[:, 1]); ei = smooth(1.10, .97, np.linalg.norm((eq - V(0, .004, .038)) / V(.066, .074, .050), axis=1)) * (np.c_[N[:, 0] * np.where(P[:, 0] < 0, -1., 1.), N[:, 1:]] @ EM_[:, 2] > .05); eu_ = np.clip((eq[:, 1] + .070) / .150, 0, 1); ev_ = smooth(.10, .03, np.abs(((np.arctan2(eq[:, 0], eq[:, 1] + .11) * 5.5 + .25 * np.sin(eq[:, 1] * 60)) % 1) - .5)) * smooth(.1, .4, eu_)
    ce = ramp(['#e8782c', '#f79a3c', '#ffc05c', '#ffd98a'], np.clip(eu_ + .5 * fur, 0, 1)) * (1 + .8 * fur)[:, None]; ci = mix(ramp(['#9c2c46', '#d85244', '#f58250', '#ffb878'], np.clip(eu_ * .85 + .30 * (np.abs(eq[:, 0]) / .07) ** 2, 0, 1)), X('#d8483e'), .45 * ev_); c_ = mix(c_, ce, ea); c_ = mix(c_, ci, ea * ei); em = em * (1 - ea)[:, None] + ea[:, None] * (ce * (.10 * (1 - ei))[:, None] + ci * (ei * (.10 + .26 * eu_))[:, None]); hm = hm * (1 - ea * ei)
    ld = LAMP - A; dl = np.linalg.norm(ld, axis=1); lit = np.clip((ld * N).sum(1) / (dl + 1e-6) + .15, 0, 1) * np.exp(-(dl / .98) ** 2); lh = np.clip((ld * N).sum(1) / (dl + 1e-6) + .45, 0, 1.2) * np.exp(-(dl / .85) ** 2) * hd * (1 - fr_ * smooth(.10, .0, poly(eu, ev, ey['shape'])) * smooth(1.55, 1.30, rr)); lit = (lit + .80 * np.exp(-(dl / .38) ** 2)) * (1 - hd); c_ = mix(c_, ramp(['#c93a86', '#ff7a52', '#ffb84a'], np.clip(lit * 1.5, 0, 1)), .88 * smooth(.02, .42, lit)); em = em + X('#ff9a48') * (.75 * lit ** 1.25)[:, None]
    c_ = mix(c_, X('#ffdc8c'), .55 * smooth(.05, .55, lh)); em = em + X('#ffb24e') * (.34 * lh)[:, None]; bw = np.exp(-(np.linalg.norm(A - SUN, axis=1) / .150) ** 4) * (1 - hd); c_ = mix(c_, ramp(['#ffd060', '#ff9a34', '#f8703a'], np.clip((np.linalg.norm(A - SUN, axis=1) - .10) / .07, 0, 1)), bw); em = em * (1 - bw)[:, None] + c_ * (.62 * bw)[:, None]
    return c_, hm, ro, em
K._skin = _skin
# ------------------------------------------------------------------ see-through light: twelve beams that bend round him like a wall
def clearpart(name, G, u, w_, out, bone, pic, rough, one):
    a, m = G.shape[:2]; f = np.array([t for i in range(a - 1) for j in range(m - 1) for t in ([i * m + j, (i + 1) * m + j, i * m + j + 1], [(i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1])]); v = G.reshape(-1, 3); out = np.broadcast_to(out, G.shape).reshape(-1, 3); nn = unit3(np.cross(np.gradient(G, axis=0), np.gradient(G, axis=1)) + 1e-12).reshape(-1, 3); nn = nn * np.sign((nn * out).sum()); q = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); f = f if (q * out[f[:, 0]]).sum() > 0 else f[:, ::-1]
    C, al, E = pic(); im = lambda a_, *k: Image.fromarray((a_ * 255 + .5).astype(np.uint8), *k); return dict(name=name, v=v, n=nn, uv=np.c_[np.tile(w_, a), np.repeat(u, m)] * .998 + .001, f=f, w=one(len(v), bone), color=im(np.dstack([srgb(C.clip(0, 1)), al.clip(0, 1)]), 'RGBA'), emit=im(srgb(E.clip(0, 1))), rough=rough, double=True)
def beampic(S=512):
    """One beam: a clear white-gold middle, edges that split into rose and violet, and it thins out into the air."""
    y, x = np.mgrid[0:S, 0:S] / (S - 1.); q = np.abs(1 - 2 * y); f = lambda a: a.reshape(S, S, 3); C = mix(f(ramp(['#fff4dc', '#ffe2b0', '#ffcf92', '#ffbd80', '#ffab78'], x.ravel())), f(ramp(['#ffc98a', '#ffb878', '#ffa670', '#ff966c'], x.ravel())), smooth(.30, .85, q)); C = mix(C, X('#fffaf0'), .9 * np.exp(-(q / .20) ** 2) * (1 - x) ** .6); core = np.exp(-(q / .16) ** 2)
    al = .72 * np.exp(-(q / .44) ** 2) * smooth(1., .55, q) * smooth(0., .16, x) * smooth(1., .20, x) ** 1.1; return C, al, C * (.62 - .22 * x)[..., None]
def wall():
    o = []
    for i in range(12):
        a = (i - 5.5) * PI / 6 * .50; e_ = V(np.sin(a), np.cos(a), 0); tn = V(np.cos(a), -np.sin(a), 0); k = (1., .86, .95)[i % 3] * np.interp(abs(a), [0, .8, 1.45], [1., 1.02, .84]); t = np.linspace(0, 1, 26); rho = lerp(.30, 2.05, t) * k; ze = lerp(-.14, -.62, t); P = D0 + e_ * rho[:, None] + V(0, 0, 1) * ze[:, None]
        T = unit3(np.gradient(P, axis=0)); n = unit3(np.cross(tn, T)); wv = unit3(tn * np.cos(.30) + n * np.sin(.30) * (1 if a > 0 else -1)); W_b = np.interp(t, [0, .3, .7, 1], [.080, .260, .480, .640]) * (1.15, .80, 1.)[i % 3]; Xs = np.linspace(-1, 1, 7); G = np.stack([P + wv * (W_b * x_)[:, None] for x_ in Xs]); o.append((G, t, Xs, np.cross(wv, T)))
    return o
def clears(bi, one):
    q0 = [clearpart('beam', G, (1 - Xs) / 2, t, o_, 'head', beampic if i == 0 else (lambda: (np.zeros((2, 2, 3)), np.zeros((2, 2)), np.zeros((2, 2, 3)))), .9, one) for i, (G, t, Xs, o_) in enumerate(wall())]; k = np.cumsum([0] + [len(q['v']) for q in q0]); bm = dict(q0[0]); bm.update({n: np.vstack([q[n] for q in q0]) for n in ('v', 'n', 'uv', 'w')}); bm['f'] = np.vstack([q['f'] + k[i] for i, q in enumerate(q0)])
    return [bm]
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
K.pose = dict(spine=[0, .03, 0], chest=[-.05, .05, .015], neck=[.02, .20, 0], head=[-.02, .34, .04], tail0=[0, .16, 0], tail1=[0, .16, 0], tail2=[0, .14, 0], tail3=[0, -.10, 0], tail4=[0, -.10, 0])
def step(leg, c_, z, y=0., heel=0., x=0.):
    """Put one paw down: z forward or back from where it stands, heel: how far it has rolled onto its toes (radians)."""
    B_ = [leg[0] + q + leg[1] for q in 'abc']; sg = 1 if leg[1] == 'R' else -1; j = (K.fr if leg[0] == 'f' else K.bk)[3]; sole = V(j[0] * sg, 0, j[2] + (.20 if heel > 0 else -.02)); goal = sole + V(x * sg, y, z)
    def err(a):
        p = dict(K.pose); p[B_[0]] = [a[0], 0, a[3]]; p[B_[1]] = [a[1], 0, 0]; p[B_[2]] = [a[2], 0, -a[3]]; G, o = fk(p)[B_[2]]; fw = G @ V(0, 0, 1); return np.r_[(G @ sole + o - goal) * 10, (np.arcsin(-fw[1]) - heel) * 3, a * .02]
    a = least_squares(err, [c_[0], c_[1], 0, 0]).x; K.pose[B_[0]] = [a[0], 0, a[3]]; K.pose[B_[1]] = [a[1], 0, 0]; K.pose[B_[2]] = [a[2], 0, -a[3]]
K.pose.update(faR=[-.35, 0, .06], fbR=[-.30, 0, 0], fcR=[1.05, 0, -.06]);   # in the middle of a step: elbow at the breast, forearm forward, the wrist bent, the paw hangs
step('fL', (.1, -.1), .02, .03); step('bR', (.3, .1), -.17, .03, .30); step('bL', (-.3, .1), .20, .03)
K.alive = .04
from wonder import wonder   # the great flames come apart into light, his steps leave light
wonder(K, shed=['great', 'torch'], into='light', flow=['f1', 'f2', 'great', 'nape', 'brst', 'torch'], trace='light', power='sunc', reach=.34)
from solid import solid; solid(K)   # the skin itself never dissolves
K.save(res=.0068, tris=23500, head_tex=2.0)
import json; _j = json.load(open(sys.argv[1] + '.json')); _j['lid'] = '#e2ad62'; json.dump(_j, open(sys.argv[1] + '.json', 'w'))   # closed lids are fur of his own coat, not brown skin
