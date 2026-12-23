"""DARK 4. MEMENTOTH, the death's-head moth who keeps a faded portrait.
One idea: thrown open, the four wings are one great owl's face, and the shy moth in the middle is only its beak. On the moth's back, between the owl's eyes, sleeps a small pale portrait with a kind smile.
Real death's-head hawkmoth: stout spindle body in velvet, hovers upright before a flower like a hummingbird, squeaks, steals honey, carries a pale face on its back. The owl eyes are borrowed from the owl butterflies, who also wear them on both sides of the wing.
Famous feature, exaggerated: the face on the back, no skull but a cameo with closed eyes; it looks at whoever follows the moth.
Ring: two crescent moons, one on each side across both wings; open wings close them to a circle round the portrait, and that circle is the rim of the owl's face.
Habitat: night in the old empire (umber of old varnish, violet dusk, bone); huge dark eyes, feather antennae that smell honey in the dark, fur against the cold air.
Motif: the crescent (rim, owl's iris, abdomen bands, curl of the tongue, sweep of the antennae).
Flow: from the tail up through the collar into the antennae; the wings sweep up to the owl's ear tufts. Focus: the moth's eyes, then the owl's.
Colour: 60 umber, 30 dusk violet, 10 bone and old gold.
Pose: hovering upright, front legs folded like polite hands, wings thrown open."""
import sys, os, re; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
import kit
GLOW = '#7a62b8'
X = hexc; PATCH = []
def clean_unwrap(v, f, n, size, _lib=kit.unwrap):
    """The library atlas with three times the texels for the portrait, plus an honest overlap check by position: a triangle whose own middle texel was painted from more than 2 cm away gets its own clean spot."""
    if PATCH: d = cKDTree(np.vstack(PATCH)).query(v)[0] < 1e-5; v = v.copy(); c = v[d].mean(0); v[d] = c + V(0, 1.2, 0) + (v[d] - c) * 2.6
    m, i, uv = _lib(v, f, n, size)
    if os.environ.get('DRAFT'): return m, i, uv
    P = v[m]; O, _ = kit.raster(uv[i].reshape(-1, 2), np.arange(len(i) * 3).reshape(-1, 3), P[i].reshape(-1, 3).astype(np.float32), size)
    c = np.clip((uv[i].mean(1) * size).astype(int), 0, size - 1); far = np.linalg.norm(O[c[:, 1], c[:, 0]] - P[i].mean(1), axis=1); ar = np.linalg.norm(np.cross(P[i[:, 1]] - P[i[:, 0]], P[i[:, 2]] - P[i[:, 0]]), axis=1) / 2; bad = (far > .02) & (ar > 1e-7)
    k = int(bad.sum()); print('overlap', k, 'tris', round(ar[bad].sum() / ar.sum() * 100, 4), '%, moved to clean texels'); CE, ST = 11, 77
    if not k or k > (ST // CE) * (size // CE): return m, i, uv
    uv = uv * (1 - ST / size); T = P[i[bad]]; X_ = unit3(T[:, 1] - T[:, 0]); Y = unit3(np.cross(np.cross(X_, T[:, 2] - T[:, 0]), X_)); q = np.stack([np.stack([((T[:, j] - T[:, 0]) * A).sum(1) for A in (X_, Y)], 1) for j in range(3)], 1)
    q -= q.min(1, keepdims=True); e1, e2 = uv[i[:, 1]] - uv[i[:, 0]], uv[i[:, 2]] - uv[i[:, 0]]; den = np.sqrt((np.abs(e1[:, 0] * e2[:, 1] - e2[:, 0] * e1[:, 1]).sum() / 2) / ar.sum()) * size; q *= np.minimum(den, (CE - 5) / np.maximum(q.max((1, 2)), 1e-9))[:, None, None]
    o = np.stack([np.arange(k) % (size // CE) * CE + 2.5, size - ST + np.arange(k) // (size // CE) * CE + 2.5], 1); nu = ((q + o[:, None]) / size).reshape(-1, 2).astype(uv.dtype)
    i = i.copy(); mb = m[i[bad]].reshape(-1); i[bad] = (len(m) + np.arange(k * 3)).reshape(-1, 3).astype(i.dtype); return np.r_[m, mb], i, np.r_[uv, nu]
kit.unwrap = clean_unwrap
# ============================================================ wings: a smooth two-faced sheet with veins, camber and a scalloped, dusty hem. Painted in the common plane x (outwards) and z (towards the head), so the owl's face runs on from one wing to the next
class Moth(Beast):
    def _eyes(s, *a, **k): e = super()._eyes(*a, **k); e['rough'] = .8; return e  # the highlight is painted; a glossy shell would lay a grey patch over the dark part of the eye
    wings = []
    def wing(s, hinge, outline, bones, y0, camber, veins, cols=76, rows=17, th=.0042, seed=1, scal=.030):
        """hinge: two points (x, z) on the thorax, front and back. outline: points (x, z) from the front of the hinge round to its back. veins: number of scallops in the hem. bones: root and outer half."""
        r = np.random.default_rng(seed); O = catmull(np.c_[np.array(outline, float), np.zeros(len(outline))], 400)[:, :2]; L_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(O, axis=0), axis=1))]; L_ /= L_[-1]; u = np.linspace(0, 1, cols + 1); Q = np.stack([np.interp(u, L_, O[:, i]) for i in (0, 1)], 1); HN = lerp(np.array(hinge[0], float), np.array(hinge[1], float), u[:, None])
        m0, m1 = veins[1], veins[2]; w = smooth(m0, m0 + .04, u) * smooth(m1, m1 - .04, u); ph = np.clip((u - m0) / (m1 - m0), 0, 1) * veins[0]; k = ph % 1; e = 1 - scal * w * (1 - np.sin(np.pi * k) ** .7) * (1 + .5 * np.sin(ph.astype(int) * 2.4)); t = np.linspace(0, 1, rows) ** .85
        XZ = HN[:, None] + (Q - HN)[:, None] * (t[None, :, None] * e[:, None, None]); x, z = XZ[..., 0], XZ[..., 1]; y = y0 + camber(x, z) + .010 * np.sin(u[:, None] * 40 + 3 * t) * (t[None] ** 3) * w[:, None] * .7
        v = np.stack([x, y, z], -1).reshape(-1, 3); f = np.array([q for a in range(cols) for g in range(rows - 1) for q in ([a * rows + g, (a + 1) * rows + g, a * rows + g + 1], [(a + 1) * rows + g, (a + 1) * rows + g + 1, a * rows + g + 1])]); n = normals(v, f); n = n * np.sign(n[:, 1:2].mean()); H_ = np.tile(t, cols + 1); d = th * (1 - .55 * H_ ** 3)[:, None]
        s.wings.append(dict(v=v, n=n, d=d, f=f, u=np.repeat(u, rows), h=H_, ph=np.repeat(ph, rows), w=np.repeat(w, rows), bones=bones)); s.sheets = s.wings
    def _sheets(s, paint, bn, bi, pair, S):
        S = S * 2 if S > 600 else S; VV, NN, UU, FF, WW, AT, base = [], [], [], [], [], [], 0; ks = len(s.wings)
        for j, q in enumerate(s.wings):
            lo, hi = q['v'][:, [0, 2]].min(0), q['v'][:, [0, 2]].max(0); sz = (hi - lo).max()
            for i, side in enumerate((1, -1)):
                v = q['v'] + q['n'] * q['d'] * side; f = q['f']; fl = (np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]) * q['n'][f].mean(1)).sum() * side < 0; f = f[:, ::-1] if fl else f
                w = np.zeros((len(v), len(bn)), np.float32); o = smooth(q['bones'][2], q['bones'][3], q['v'][:, 0]); w[:, bi[q['bones'][0]]] = 1 - o; w[:, bi[q['bones'][1]]] = o
                uv = np.stack([(i + .015 + (q['v'][:, 0] - lo[0]) / sz * .97) / 2, (j + .015 + (q['v'][:, 2] - lo[1]) / sz * .97) / ks], 1); AT.append(np.c_[v, q['u'], q['h'], q['ph'], q['w'], np.full(len(v), j), np.full(len(v), side)]); VV.append(v); NN.append(q['n'] * side); UU.append(uv); FF.append(f + base); WW.append(w); base += len(v)
        v, n, uv, f, w, a = np.vstack(VV), np.vstack(NN), np.vstack(UU), np.vstack(FF), np.vstack(WW), np.vstack(AT); O, MK = kit.raster(uv, f.astype(np.int64), a.astype(np.float32), S); m = MK.astype(bool); q = O[m].astype(float); col, hm, ro, em = wing_paint(q); H_ = np.zeros((S, S)); H_[m] = hm
        def img(a_, lin=False): z = np.zeros((S, S, 3)); z[m] = a_; z = kit.bleed(z, MK); return Image.fromarray(((z if lin else srgb(z)).clip(0, 1) * 255 + .5).astype(np.uint8))
        wl = np.zeros_like(w)
        for i, b_ in enumerate(bn): wl[:, pair(b_, 'L')] += w[:, i]
        nm = Image.fromarray(((kit.bleed(kit.height_normal(H_, O[..., :3], O[..., :3], MK), MK) * .5 + .5) * 255 + .5).astype(np.uint8)); return dict(name='membrane', v=np.vstack([v, v * V(-1, 1, 1)]), n=np.vstack([n, n * V(-1, 1, 1)]), uv=np.vstack([uv, uv]), f=np.vstack([f, f[:, ::-1] + len(v)]), w=np.vstack([w, wl]), color=img(col), orm=img(np.stack([np.ones(len(ro)), ro, np.zeros(len(ro))], 1), True), normal=nm, emit=img(em), double=True)
    def _hard(s, k, P, sv, N, ed):
        c, h, r, e = super()._hard(k, P, sv, N, ed)
        if k == 8 and 'portrait' in s.pi:
            z = np.floor(sv / 2 + 1e-4).astype(int) == s.pi['portrait']
            if z.any(): c[z], h[z], r[z], e[z] = portrait_paint(P[z])
        return c, h, r, e
ZC = .02; EO, RE = np.array([.415, .115]), .158; RR = .655
def dots(a, b, c, dens, sd):
    i, j = np.floor(a / c), np.floor(b / c); R_ = lambda k: np.modf(np.abs(np.sin(i * 127.1 + j * 311.7 + k * 74.7 + sd * 19.19) * 43758.5453))[0]; d = np.hypot(a / c - i - .3 - .4 * R_(1), b / c - j - .3 - .4 * R_(2)); r = .12 + .16 * R_(3); return smooth(r + .08, r - .04, d) * (R_(4) < dens)
disc = lambda a, b, c, r, s_=.004: smooth(r + s_, r - s_, np.hypot(a - c[0], b - c[1]))
def wing_paint(q):
    """The owl. a: outwards, b: towards the head, both from the middle of the portrait."""
    P, u, h, ph, wv, j, side = q[:, :3], q[:, 3], q[:, 4], q[:, 5], q[:, 6], q[:, 7], q[:, 8]; a, b = P[:, 0], P[:, 2] - ZC; n = len(a); up = side > 0; n3 = lambda *z, o=2: noise3(np.stack(z, 1), 1., o) - .5
    de = np.hypot(a - EO[0], b - EO[1]); te = np.arctan2(b - EO[1], a - EO[0]); rr = np.hypot(a, b); ang = np.arctan2(b, a); wob = n3(a * 9, b * 9, j * 3)
    # the owl's face: soft feather streaks that run out from each eye
    st1 = n3(np.cos(te) * 9, np.sin(te) * 9, de * 5 + 9, o=3); st2 = n3(np.cos(te) * 26, np.sin(te) * 26, de * 9, o=2); c = ramp(['#4a2f1f', '#6b4830', '#8f6a48', '#a88560'], np.clip((de - RE) / .34 + st1 * .9, 0, 1)); c = c * (1 + .55 * st2 + .35 * st1)[:, None]
    # beyond the ring: dusk, laid in rows of feathers
    dr = (rr - RR) / .075; row = np.floor(dr); fr = dr - row; cell = (ang * RR / .085 + .5 * (row % 2)); fx = (cell % 1 - .5) * 2; scal = fr - .45 * (1 - fx ** 2); edge_ = smooth(.10, .0, np.abs(scal - .32)); c2 = ramp(['#4c3d74', '#3a2e58', '#2c223c', '#211826'], np.clip(dr / 5 + .5 * wob, 0, 1)); c2 = c2 * (1 + .5 * n3(ang * 60, rr * 6, j))[:, None]; c2 = mix(c2, X('#8a76b4'), edge_ * .55); c2 = mix(c2, X('#6a5238'), smooth(.0, .30, scal + .3) * smooth(.34, .20, scal) * .35); c2 = mix(c2, X('#1a1220'), smooth(.32, .75, scal) * .35)
    out = smooth(RR - .004, RR + .004, rr + .012 * wob); c = mix(c, c2, out)
    # the two moons: thick at the side, thin at top and bottom, bone with a dark umber moon behind it
    shift = .048; inn = np.hypot(a + shift, b); bone = smooth(.004, -.004, rr - RR) * smooth(-.004, .004, inn - RR + .002); dark = smooth(.004, -.004, rr - RR - .026) * smooth(-.004, .004, np.hypot(a + shift * 1.5, b) - RR + .026) * (1 - bone); c = mix(c, X('#1d1220'), dark); c = mix(c, ramp(['#d9c6a4', '#f0e6d0'], .5 + st2) * (1 + .3 * n3(ang * 50, rr * 12, j))[:, None], bone)
    # brow: pale feathers from the beak up to the ear tufts, dark shadow below
    bc = .135 + 1.02 * np.maximum(a - .12, 0) ** 1.25; by = b - np.where(a > .12, bc, .135); bw = .030 * smooth(.10, .22, a) * smooth(.88, .55, a) + .004; ragged = .016 * n3(a * 40, b * 14, j + 5); brow = smooth(bw + .006, bw - .006, np.abs(by + ragged) * 1.) * smooth(.12, .16, a) * (j < .5); under_ = smooth(-.10, -.02, by) * smooth(.0, -.02, by) * smooth(.12, .2, a) * (j < .5); c = mix(c, X('#2a1a1e'), under_ * .55 * (1 - out)); c = mix(c, X('#cdb48c') * np.ones((n, 1)) * (1 + .7 * st2)[:, None], brow * .85 * smooth(.95, .7, a))
    # the eye: umber moon and bone moon close into a ring round an old-gold iris; a small moon stands in the pupil
    eb = b - EO[1]; ea = a - EO[0]; halo = smooth(RE * 1.35, RE * .96, de); c = mix(c, X('#1a1018'), halo * .92); c = mix(c, X('#e6d8bc'), smooth(RE * 1.0, RE * .965, de) * smooth(RE * .885, RE * .925, np.hypot(ea + RE * .06, eb + RE * .05))); ir = np.hypot(ea, eb + RE * .02) / RE; ray = n3(np.cos(te) * 14, np.sin(te) * 14, ir * 2); iris = smooth(.86, .83, ir); ic = ramp(['#4a2a12', '#a8732a', '#d8ac58', '#8a5a22'], np.clip((ir - .42) / .44 + ray * .35, 0, 1)) * (1 + .5 * ray)[:, None]; c = mix(c, ic, iris); pu = smooth(.50, .47, ir); c = mix(c, X('#120b16'), pu)
    moon = disc(ea, eb, (-.040, .048), .030, .002) * (1 - disc(ea, eb, (-.028, .040), .027, .002)); c = mix(c, X('#f3ead6'), moon); lid = smooth(-.010, .010, eb - RE * (.60 + .16 * np.cos(ea / RE * 1.5) - .18 * ea / RE)) * smooth(RE * 1.02, RE * .98, de); c = mix(c, X('#2c1a1c') * np.ones((n, 1)) * (1 + 1.2 * st2)[:, None], lid)
    # veins, dust at the hem
    k = ph % 1; k = np.minimum(k, 1 - k); vein = smooth(.050, .012, k * np.clip(h, .25, 1)) * wv * smooth(.30, .50, h); c = mix(c, c * .55, vein * .7 * (1 - iris) * (1 - bone)); fall = smooth(.55, 1., h) * np.clip(wv, 0, 1) * np.clip(out, 0, 1)
    for cell_, sd, g in ((.0085, 1., .34), (.0135, 2., .30), (.022, 3., .22)): c = mix(c, X('#e2d3b4'), dots(a, b, cell_, g * np.clip(fall, 0, 1) ** 1.6, sd + 7 * j) * .85)  # night dust, denser towards the hem
    hem = smooth(.962, .990, h) * wv * out; c = mix(c, X('#b79c78') * np.ones((n, 1)) * (1 + .8 * n3(a * 160, b * 160, j, o=1))[:, None], hem * .9); c = mix(c, X('#1a1220'), smooth(.930, .962, h) * smooth(.972, .960, h) * wv * out * .6)
    root = smooth(.24, .12, a); c = mix(c, X('#3a261c'), root * .7); c = np.where(up[:, None], c * V(.92, .90, 1.0), c * V(1.10, 1.06, 1.02)); hm = .0011 * vein + .0007 * st2 * 1. + .0006 * n3(a * 220, b * 220, j, o=1); em = np.where(iris[:, None] * (1 - pu[:, None]) * (1 - lid[:, None]) > 0, ic * (iris * (1 - pu) * (1 - lid))[:, None] * .16, 0.); return c, hm, np.full(n, .72), em
K = Moth('dark_04'); b = K.b; K.alive = .10; K.shade = (.60, .48, .56); K.lift = .20
# ============================================================ body: a stout velvet spindle; head low before a high round back
K.bug(head=((0, .645, .345), (.142, .130, .124)), thorax=((0, .660, .05), (.200, .180, .230), 4), abdomen=[((0, .628, -.190), (.170, .156, .220), 8), ((0, .585, -.420), (.142, .130, .225), 12), ((0, .530, -.640), (.092, .086, .210), 16)],
      legs=[[(.075, .530, .215), (.190, .400, .330), (.190, .200, .300), (.180, .060, .345)], [(.110, .520, .080), (.330, .440, .080), (.360, .210, .050), (.420, .050, .080)], [(.095, .520, -.060), (.260, .430, -.220), (.300, .190, -.300), (.330, .050, -.400)]], legr=(.022, .0135, .0090, .0055), H=.52, neck=.09)
h = K.h; hc = K.hc; H = K.H; e = K._e; tc = V(0, .660, .05)
b.ell('chest', [0, .705, .000], [.165, .150, .190], .08); b.ell('chest', [0, .590, .170], [.150, .130, .110], .08)
e('head', (0, .085, .075), (.17, .13, .12), .05); e('head', (.060, -.105, .200), (.058, .062, .075), .035, rot(-16, 12)); e('head', (.052, -.062, .262), (.040, .044, .044), .025); e('head', (0, .01, .200), (.085, .10, .075), .05); e('jaw', (0, -.170, .130), (.075, .050, .080), .045)
EYES['moth'] = [(-1.02, -.06), (-.80, .50), (-.30, .80), (.34, .82), (.86, .50), (1.02, -.04), (.80, -.58), (.26, -.88), (-.34, -.84), (-.82, -.52)]
K.look('moth', at=(.178, .030, .150), look=(.60, .06, .80), size=.122, top='#3a1c6a', low='#b79af0', tilt=4, slit=.72, tall=.90, iris=(.0, -.04, .86), glow=.55, white='#160c1e', lid=.024, lash='#120a12', pupil='#0a0610')
K.freeze()
# ============================================================ colours of the added parts
K.pal('fur', ['#36221a', '#543624', '#7a563a'], barbs=.45); K.pal('dusk', ['#33241f', '#3d2e54', '#55447c'], barbs=.45); K.pal('ruff', ['#5a3f2e', '#a98a68', '#dccbac', '#f0e6d0'], rim='#f6eedc', barbs=.30, rimw=.05); K.pal('band', ['#6b4a34', '#c4a884', '#efe4cc'], rim='#f6eedc', barbs=.3, rimw=.05); K.pal('palp', ['#5a3b26', '#a8845e', '#e0ccaa'], barbs=.3); K.pal('gilt', ['#7a5520', '#c79a45', '#ecd090'], barbs=.3)
K.pal('shaft', ['#4a3020', '#8a6844', '#d8c4a0'], rough=.6); K.pal('comb', ['#5a3b26', '#a88560', '#ece0c8']); K.pal('tongue', ['#4a2c1e', '#7e5430', '#b08448'], rough=.4); K.pal('claw', ['#2a1a18', '#6a4a3a']); K.pal('portrait', ['#ece0c8'])
# ============================================================ wings
cam = lambda sag: lambda x, z: .055 * np.sin(np.clip((x - .10) / .80, 0, 1) * 2.2) + sag * (z - ZC) ** 2 - .05 * np.clip(x - .55, 0, 1) ** 1.5
K.pair('wa', 'chest', (.125, .735, .085)); 
b.bone('wbR', 'waR', V(.47, .78, .14)); b.bone('wbL', 'waL', V(-.47, .78, .14)); K.pair('va', 'chest', (.120, .715, -.020)); b.bone('vbR', 'vaR', V(.40, .75, -.22)); b.bone('vbL', 'vaL', V(-.40, .75, -.22))
K.wing([(.10, .16), (.10, .00)], [(.10, .17), (.22, .30), (.42, .405), (.62, .465), (.80, .545), (.915, .625), (.945, .560), (.930, .42), (.945, .26), (.925, .10), (.850, -.050), (.735, -.150), (.60, -.150), (.40, -.090), (.22, -.040), (.10, -.01)], ('waR', 'wbR', .38, .62), .735, cam(-.10), (8, .42, .80), seed=2)
K.wing([(.10, .04), (.10, -.10)], [(.10, .06), (.26, .06), (.46, .03), (.66, -.02), (.80, -.12), (.835, -.27), (.780, -.42), (.670, -.54), (.530, -.625), (.390, -.690), (.290, -.760), (.215, -.690), (.175, -.540), (.150, -.36), (.120, -.20), (.10, -.12)], ('vaR', 'vbR', .30, .55), .715, cam(-.08), (8, .22, .80), seed=5)

# ============================================================ fur: every lock is a curved blade that follows the skin, then lets go
PX, PY = [0, .12, .28, .50, .76, 1], [.60, .92, 1., .80, .40, .0]; prof = PchipInterpolator(PX, PY); XF = np.array([-1, 0, 1.]); CF = np.array([0, 1., 0]); LK = []
def lk(p, n, d, L_, w, pal, bone, lift=.10, d2=None, free=.55, sink=.010, thick=.42, mid=None):
    p = np.asarray(p, float); mid = (abs(p[0]) < .004 and bone[-1] != 'R') if mid is None else mid
    if mid: p = p * V(0, 1, 1); n = unit(np.asarray(n) * V(0, 1, 1)); d = V(*d) * V(0, 1, 1); d2 = None if d2 is None else V(*d2) * V(0, 1, 1)
    LK.append((p, np.asarray(n, float), unit(V(*d)), unit(V(*(d if d2 is None else d2))), L_, w, pal, bone, lift, free, sink, thick, mid))
def grow(m=8):
    """Trace all locks over the skin at once and turn them into clean two-sided blades."""
    n_ = len(LK); P = np.array([q[0] for q in LK]); N = np.array([q[1] for q in LK]); D1, D2 = np.array([q[2] for q in LK]), np.array([q[3] for q in LK]); Le, W_, LF, FR, SI, TH = [np.array([q[i] for q in LK]) for i in (4, 5, 8, 9, 10, 11)]; md = np.array([q[12] for q in LK]); C = np.zeros((m, n_, 3)); Q = np.zeros((m, n_, 3)); pos = P.copy(); hist = N.copy(); nx, kx = len(XF), np.array([-1, 1.])
    for k in range(m):
        t = k / (m - 1); C[k] = pos + hist * (-SI * max(0., 1 - t * 5) + LF * Le * t ** 1.15 + .003)[:, None]; Q[k] = hist; g = grads(K.base, pos); hug = smooth(FR + .25, FR, t); d = unit3(D1 + (D2 - D1) * smooth(0, 1, t)); dn = (d * g).sum(1); d = unit3(d - g * (dn * np.where(dn < 0, 1., hug))[:, None]); pos = pos + d * (Le / (m - 1))[:, None]; f = field(K.base, pos); g = grads(K.base, pos); pos = pos - g * (np.where(f < 0, f, f * hug))[:, None]; hist = unit3(hist + (g - hist) * (.55 * hug)[:, None]); hist[md] *= V(0, 1, 1); pos[md] *= V(0, 1, 1)
    for i, q in enumerate(LK):
        c_ = C[:, i]; T = unit3(np.gradient(c_, axis=0)); n = Q[:, i]; n = unit3(n - T * (n * T).sum(1, keepdims=True)); B_ = np.cross(T, n); t = np.linspace(0, 1, m); w = prof(t) * W_[i]
        F = (c_[:, None] + B_[:, None] * (w[:, None] * XF)[..., None] + n[:, None] * (w[:, None] * (TH[i] * CF - .22 * XF ** 2))[..., None]).reshape(-1, 3); G = (c_[:, None] + B_[:, None] * (w[:, None] * kx)[..., None] + n[:, None] * (w[:, None] * (-.10 - .12 * kx ** 2))[..., None]).reshape(-1, 3); fc = []
        for k, o, r in ((nx, 0, 1), (2, len(F), 0)):
            for a in range(m - 1):
                for x in range(k - 1): j = o + a * k + x; z = [[j, j + 1, j + k], [j + 1, j + k + 1, j + k]]; fc += [y[::-1] for y in z] if r else z
        v = np.vstack([F, G]); fc = np.array(fc); a0 = v[fc[0]]; nn = np.cross(a0[1] - a0[0], a0[2] - a0[0]); fc = fc if np.dot(nn, n[0]) > 0 else fc[:, ::-1]; K.parts.append(((v, fc, np.c_[np.r_[np.repeat(t, nx), np.repeat(t, 2)] + 2 * K.T(q[6]), np.abs(np.r_[np.tile(XF, m), np.tile(kx, m)])]), 8, q[7] if not q[12] else q[7].replace('R', ''), not q[12]))
AX_ = catmull([V(0, .655, .30), V(0, .665, .20), V(0, .665, .05), V(0, .635, -.15), V(0, .600, -.35), V(0, .555, -.55), V(0, .510, -.74), V(0, .485, -.84)], 80); zt = lambda z: float(np.interp(-z, -AX_[:, 2], np.linspace(0, 1, len(AX_)))); ring = lambda z, a: K.aim(AX_, zt(z), a, .5); r_ = np.random.default_rng(4); q_ = lambda x, k=.12: x * r_.uniform(1 - k, 1 + k)
AP, PZ, ZM, PA = V(0, 0, .012), .012, .80, (.098, .130)   # the portrait: middle and half sizes
inpic = lambda p, g=1.: p[1] > .70 and (p[0] / PA[0]) ** 2 + ((p[2] - PZ) / PA[1]) ** 2 < g
FULL = K.base; keep_ = b.p; b.p = [q for q in b.p if not re.match(r'l\d', q[1])]; BODY = b.arrays(); b.p = keep_; K.base = BODY  # fur of the body must never root on a leg that later moves away
SEG = (-.205, -.315, -.425, -.535, -.640, -.735)
bn_ = lambda z: 'chest' if z > -.09 else 'tail0' if z > -.30 else 'tail1' if z > -.53 else 'tail2'
# ---- abdomen: smooth velvet; every ring ends in a fine fringe, a pale crescent on top that thins out at the sides
for i, z in enumerate(SEG):
    m_ = 20 - 2 * i
    for a in np.linspace(0, 3.05, m_): p, T, n = ring(z + .040, a); lk(p, n, T, q_(.078 - .024 * smooth(.6, 1.5, a)), .0118 - .0006 * i, 'band' if a < 1.15 else 'fur', bn_(z + .04), .07, None, .75, .006)
    for a in np.linspace(.12, 3.0, m_ - 4): p, T, n = ring(z + .085, a); lk(p, n, T, q_(.075), .0115 - .0006 * i, 'dusk' if a < 1.6 else 'fur', bn_(z + .08), .04, None, .80, .006)
for r, (z, L_) in enumerate(((-.745, .15), (-.790, .17))):
    for a in np.linspace(0 if r else .15, 3.0, 11): p, T, n = ring(z, a); lk(p, n, T + n * .06, q_(L_), .0105, 'fur', 'tail2', .02, T + n * .03, .3, .008)
# ---- thorax: velvet that parts round the portrait; the frame is a wreath of short gold fur
for i, z in enumerate((.235, .20, .165, .13, .095, .06, .02, -.02, -.06, -.10, -.14)):
    for a in np.linspace(.0 if i % 2 else .08, 2.25, 15):
        p, T, n = ring(z, a)
        if inpic(p, 1.55) or p[2] > .22 and a < .3: continue
        s_ = np.sign(p[2] - PZ); lk(p, n, V(.35 * np.sin(a), 0, -1), q_(.115), .0118, 'fur' if a < 1.35 or i % 3 else 'dusk', 'chest', .07, V(.2 * np.sin(a), 0, -1), .65)
for i in range(26):
    a = np.pi * (1 - (i + .3) / 26); k = 1.02 + .05 * (i % 2); px, pz = PA[0] * k * np.sin(a), PZ + PA[1] * k * np.cos(a); p, n = K.hit(V(px, .66, pz), V(0, 1, 0), .4); tg = unit(V(-np.cos(a) * PA[0], 0, np.sin(a) * PA[1])); o_ = unit(V(np.sin(a) / PA[0], 0, np.cos(a) / PA[1])); lk(p, n, tg + o_ * .22, .062, .0115 * (1.15 - .5 * abs(i / 13 - 1)), 'gilt', 'chest', .07, tg - o_ * .05, .8, .004, .6, mid=False)
# ---- shoulder tufts over the wing roots
for r in (0, 1):
    for i, z in enumerate(np.linspace(.16, -.07, 10)): p, n = K.hit(V(.04, .705 - .035 * r, z), V(1, .55 - .4 * r, 0), .4); lk(p, n, V(.6, .0, -1), q_(.125), .0140, 'dusk', 'chest', .06, V(.4, .0, -1), .7)
# ---- collar and bib: the pale ruff of a night flier, longest at the throat
for r, (z, L_, w_, bk, lf) in enumerate(((.280, .110, .0120, .45, .02), (.255, .135, .0125, .80, .03), (.225, .150, .0130, 1.2, .04))):
    for a in np.linspace(.06 * (r % 2), 3.12, 28): p, T, n = ring(z, a); lk(p, n, n + T * bk, q_(L_ * (1.0 + .20 * smooth(1.6, 3., a)), .16), w_, 'ruff', 'chest', lf, n * .45 + T * (bk + .60) - V(0, .25, 0), .0, .012, .40)
for i, z in enumerate((.185, .15, .11, .065, .015)):
    for a in np.linspace(1.80 if i % 2 else 1.92, 3.13, 13): p, T, n = ring(z, a); lk(p, n, n * .5 + T, q_(.135 - .010 * i, .16), .0130, 'ruff' if i < 3 else 'fur', 'chest', .05, T + n * .1, .25)
grow(7); LK.clear(); K.base = FULL
# ---- trousers on the thighs
for l in range(3):
    A_, B_ = b.bones[b.names[f'l{l}aR']][2], b.bones[b.names[f'l{l}bR']][2]
    for u in (.56, .72, .88):
        for a in np.arange(6) / 6 * 6.283 + u * 3:
            Q = align(B_ - A_); d = Q[:, 0] * np.cos(a) + Q[:, 2] * np.sin(a); o_ = lerp(A_, B_, u); p, n = K.hit(o_, d, .3)
            if np.linalg.norm(p - o_) < .034: lk(p, n, unit(B_ - A_), q_(.060 - .025 * u), .0075, 'fur', f'l{l}aR', .12, None, -.2, .004)
grow(7); LK.clear(); K.base = BODY
# ---- face: a parted crown, pale brow tufts swept back, soft cheeks, and the two furry palps, a mouse's muzzle, under which the tongue is rolled up
for x, z, L_ in ((0, .16, .060), (.022, .145, .062), (.044, .125, .065), (0, .11, .070), (.030, .095, .075), (.058, .075, .075), (0, .055, .080), (.030, .035, .085), (.062, .015, .085), (0, -.01, .09), (.035, -.03, .09), (.070, -.05, .085), (.100, -.03, .08)): p, n = K.hit(h(x, .03, z), V(x * .8, 1, .1), .3); lk(p, n, V(x * 2, .35, -1), q_(L_), .0098, 'fur', 'head', .08, V(x * 2, .4, -1), .7, .004)
for i in range(5): u = i / 4; p, n = K.hit(h(lerp(.050, .110, u), .07, .05), V(lerp(.22, .60, u), .95, lerp(.85, .55, u)), .3); lk(p, n, V(.7, .55, -.5), .075 - .012 * u, .0085, 'band', 'head', .10, V(.8, .35, -.9), .6, .004)
for y, z in ((.02, -.02), (-.03, -.01)): p, n = K.hit(h(.06, y, z), V(1, -.1, 0), .3); lk(p, n, V(.3, .0, -1), q_(.055), .0095, 'fur', 'head', .05, V(.2, .0, -1), .8, .004)
for j, y in enumerate(np.linspace(-.020, -.165, 8)):
    for x in np.linspace(.012 if j % 2 else .020, .088 if j % 2 else .080, 5): p, n = K.hit(h(x, y, .10), V(x * 1.6, .10, 1), .4); lk(p, n, V((x - .050) * 7, -.9, .1), q_(.034), .0054, 'palp', 'head', .035, V((x - .050) * 5, -1, -.1), .9, .003)
grow(7); K.base = FULL
# ============================================================ antennae: tall double combs, every tooth a real one
def antenna():
    K.pair('ear', 'head', h(.070, .180, .100)); m = 44; C = catmull([h(.066, .165, .095), h(.150, .42, .150), h(.300, .74, .110), h(.500, 1.02, -.040), h(.700, 1.18, -.260), h(.800, 1.20, -.420)], m); K.hard2(list(C[::4]) + [C[-1]], np.interp(np.linspace(0, 1, 12), [0, .15, 1], [.0105, .0085, .0022]), 'shaft', 'earR', n=30, seg=7)
    T = unit3(np.gradient(C, axis=0)); F = unit3(V(.35, .25, 1.)[None] - T * (T @ V(.35, .25, 1.))[:, None]); S_ = np.cross(T, F); W_ = PchipInterpolator([0, .10, .32, .65, .9, 1], [.020, .062, .112, .088, .038, .014]); vs, fs_, sl, base = [], [], [], 0; t = np.linspace(0, 1, 5)
    for i, u in enumerate(np.linspace(.050, .988, 54)):
        j = u * (m - 1); j0 = min(m - 2, int(j)); k = j - j0; c, T_, F_, D = [lerp(q[j0], q[j0 + 1], k) for q in (C, T, F, S_)]
        for sg in (1, -1):
            L_ = float(W_(u)); d = unit(D * sg + T_ * .55 + F_ * .28); q = c + d * (t * L_)[:, None] + (T_ * .30 - F_ * .20) * (t ** 2 * L_)[:, None]; wv = T_ * .0036; ww = np.array([1., 1.05, .9, .6, .08])[:, None]; up = F_ * .0018
            v = np.vstack([q - wv * ww, q + up * ww, q + wv * ww, q - up * ww]); vs.append(v); sl.append(np.c_[np.tile(.15 + .85 * t, 4) + 2 * K.T('comb'), np.repeat([1., 0, 1., 0], 5)])
            for a in range(4):
                for g in range(4): x = [base + a * 5 + g, base + (a + 1) % 4 * 5 + g, base + a * 5 + g + 1, base + (a + 1) % 4 * 5 + g + 1]; fs_ += [[x[0], x[1], x[2]], [x[1], x[3], x[2]]] if sg > 0 else [[x[1], x[0], x[2]], [x[3], x[1], x[2]]]
            base += 20
    v, f = np.vstack(vs), np.array(fs_); a0 = v[f[:32]]; nn = np.cross(a0[:, 1] - a0[:, 0], a0[:, 2] - a0[:, 0]); cen = v[:20].mean(0); f = f if ((a0.mean(1) - cen) * nn).sum() > 0 else f[:, ::-1]; K.parts.append(((v, f, np.vstack(sl)), 8, 'earR', True))
antenna()
# ============================================================ the tongue: a neat curl under the face
th = np.linspace(0, 1, 26) * 2.15 * 2 * np.pi; rad = .036 * (1 - np.linspace(0, 1, 26) * .80); cc = h(0, -.215, .215); K.hard2([cc + V(0, np.cos(t + .4) * r, np.sin(t + .4) * r * -1) + V(.004 * i / 26, 0, 0) for i, (t, r) in enumerate(zip(th, rad))], np.linspace(.0066, .0036, 26), 'tongue', 'jaw', mirror=False, n=80, seg=8, up=(1, 0, 0)); K.hard2([h(0, -.140, .180), h(0, -.150, .200), cc + V(0, np.cos(.4) * .036, -np.sin(.4) * .036)], [.0080, .0074, .0066], 'tongue', 'jaw', mirror=False, n=12, seg=8, up=(1, 0, 0))
for l in range(3): e_ = V(*{0: (.180, .060, .345), 1: (.420, .050, .080), 2: (.330, .050, -.400)}[l]); a_ = b.bones[b.names[f'l{l}cR']][2]; K.claws.append((f'l{l}cR', e_, unit(e_ - a_), .30))
K.claw(1.)
# ============================================================ the portrait: a bas-relief cameo, eyes closed, a small kind smile
G = lambda x, c, w: np.exp(-((x - c) / w) ** 2)
def cameo(u, v):
    """Height of the relief and the painted parts. u: across, v: up (towards the moth's head), both -1..1."""
    a = np.abs(u); fv = (v - .06); fw = .44 * np.sqrt(np.clip(1 - np.where(fv > 0, fv / .62, fv / .60) ** 2, 0, 1)) * (1 - .07 * smooth(-.1, -.6, fv)); face = smooth(-.02, .06, fw - a)
    nose = G(u, 0, .055 + .02 * smooth(.1, -.15, v)) * smooth(.26, .02, v) * smooth(-.18, -.12, v); lidc = .055 - 1.1 * (a - .20) ** 2; sock = G(a, .20, .11) * G(v, .10, .09); hgt = face * (.55 + .45 * np.sqrt(np.clip(1 - (a / .47) ** 2 - (fv / .66) ** 2, 0, 1))) + .20 * nose - .16 * sock + .13 * G(a, .20, .085) * G(v, .075, .045) + .10 * G(u, 0, .11) * G(v, -.285, .05) + .08 * G(a, .26, .12) * G(v, -.12, .11) + .06 * G(u, 0, .10) * G(v, -.46, .07)
    return hgt, dict(face=face, nose=nose, sock=sock, fw=fw, a=a)
def portrait_paint(P):
    U_, V_ = P[:, 0] / PA[0], (P[:, 2] - PZ) / PA[1]; u, v = U_ * ZM, V_ * ZM + .02; H_, m = cameo(u, v); a = m['a']; n3 = lambda *z, o=2: noise3(np.stack(z, 1), 1., o) - .5; R_ = np.hypot(U_, V_); n = len(u); col = lambda x: X(x) * np.ones((n, 1))
    c = mix(X('#5a4468'), X('#2c1f34'), smooth(.2, 1., R_)); c = c * (1 + .5 * n3(u * 3, v * 3, u * 0))[:, None]
    # shoulders and a soft collar
    sh = smooth(.02, -.02, v + .70 + .55 * u ** 2 * 1.2 - .02); c = mix(c, col('#7a6078'), sh); neck = smooth(.18, .15, a + .10 * smooth(-.62, -.80, v) * -1) * smooth(-.42, -.50, v) * smooth(-.82, -.74, v); c = mix(c, col('#cdb898'), neck); colr = smooth(.035, .015, np.abs(v + .76 - .9 * np.maximum(a - .02, 0) ** 1.4)) * smooth(.40, .34, a); c = mix(c, col('#eadcc2'), colr)
    # hair: parted, falling in two soft crescents beside the face
    hw = .66 * np.sqrt(np.clip(1 - np.where(v > .10, (v - .10) / .74, (v - .10) / .92) ** 2, 0, 1)); hair = (hw > .03) * smooth(-.012, .012, hw + .02 * np.sin(v * 17 + 2 * a) - a) * smooth(-.86, -.80, v + .25 * (a - .45)); strand = np.sin((a * 26 - 9 * np.abs(v - .1) ** 1.6) + 2.5 * n3(a * 6, v * 5, u * 0)); hc_ = ramp(['#3c2618', '#6e4c32', '#9a7650'], np.clip(.45 + .28 * strand + .35 * n3(a * 7, v * 5, u * 0) + .25 * G(v, .45, .18), 0, 1)); c = mix(c, hc_, hair)
    # the face, shaded from one side like an old miniature
    line = .56 - 1.05 * a ** 1.7 - .02; fm = m['face'] * smooth(.02, -.02, v - line); lit = np.clip(.74 + .34 * (-u) * .7 + .30 * (H_ - .8) - .30 * m['sock'], 0, 1.1); fc = ramp(['#8a6a5a', '#c9ab8c', '#ece0c8', '#fbf4e6'], np.clip(lit, 0, 1)); fc = mix(fc, col('#cf9480'), .42 * G(a, .27, .10) * G(v, -.13, .085)); fc = mix(fc, col('#a98468'), .55 * G(a, .055, .035) * G(v, -.135, .030) + .25 * G(u, .075, .03) * smooth(.18, .0, v) * smooth(-.14, -.08, v)); c = mix(c, fc, fm)
    ln = lambda d, w: smooth(w * 1.35, w * .65, np.abs(d)); lid = .045 + 2.6 * (a - .20) ** 2; c = mix(c, col('#4a2c20'), ln(v - lid, .015) * smooth(.105, .085, np.abs(a - .20)) * .95); lash = smooth(.55, .85, np.sin((a - .20) * 150 + 1.2)) * smooth(-.045, -.012, v - lid) * smooth(.006, -.004, v - lid) * smooth(.095, .07, np.abs(a - .20)); c = mix(c, col('#4a2c20'), lash * .75); crease = .125 - 2.0 * (a - .20) ** 2; c = mix(c, col('#a07c62'), ln(v - crease, .010) * smooth(.10, .07, np.abs(a - .20)) * .6)
    brow = .235 - 1.5 * (a - .17) ** 2; c = mix(c, col('#6e4c36'), ln(v - brow, .016 * (1.2 - a * 1.6)) * smooth(.125, .10, np.abs(a - .195)) * .75)
    ml = -.300 + 2.6 * u ** 2; mw = smooth(.150, .125, a); c = mix(c, col('#bf7f6e'), smooth(.040, .015, np.abs(v - ml) + .02 * smooth(.05, .14, a)) * mw * .75); c = mix(c, col('#6a3428'), ln(v - ml, .011) * smooth(.165, .14, a) * .95); c = mix(c, col('#8a5a48'), G(a, .162, .018) * G(v, -.232, .018) * .6); c = mix(c, col('#a98468'), .30 * G(u, 0, .07) * G(v, -.385, .022))
    # old varnish: fine cracks, faded rim
    cr = np.abs(n3(u * 2.2 + 2 * v, v * 4.4, u * 0 + 3)); c = mix(c, c * .68, smooth(.012, .003, cr) * .40); c = mix(c, col('#e6d8bc'), .10); c = mix(c, c * .5, smooth(.86, 1., R_) * .6); return c, .0022 * H_ + .0004 * strand * hair * (1 - fm), np.full(n, .55), np.zeros((n, 3))
def cameo_mesh():
    nr, na = 26, 72; r = np.linspace(0, 1, nr) ** .9; an = np.linspace(0, 2 * np.pi, na, endpoint=False); u, v = np.outer(r, np.cos(an)).ravel(), np.outer(r, np.sin(an)).ravel(); x, z = u * PA[0], PZ + v * PA[1]; ys = np.linspace(.66, .95, 200); F_ = np.array([field(K.base, np.stack([x, np.full(len(x), y), z], 1)) for y in ys]); y = ys[np.argmax(F_ > 0, 0)]
    Pg = np.stack([x, y, z], 1); g = grads(K.base, Pg); Pg = Pg - g * field(K.base, Pg)[:, None]; g = grads(K.base, Pg); H_ = cameo(u * ZM, v * ZM + .02)[0]; R_ = np.hypot(u, v); Pg = Pg + g * (.0015 + (.0060 + .0085 * H_) * smooth(1., .90, R_))[:, None]; Pg[:, 0] = x; Pg[:, 2] = z
    f = np.array([q for i in range(nr - 1) for j in range(na) for q in ([i * na + j, (i + 1) * na + j, i * na + (j + 1) % na], [(i + 1) * na + j, (i + 1) * na + (j + 1) % na, i * na + (j + 1) % na])]); ar = np.linalg.norm(np.cross(Pg[f[:, 1]] - Pg[f[:, 0]], Pg[f[:, 2]] - Pg[f[:, 0]]), axis=1); f = f[ar > 1e-9]; a0 = Pg[f[-1]]; f = f if np.cross(a0[1] - a0[0], a0[2] - a0[0])[1] > 0 else f[:, ::-1]; PATCH.append(Pg); K.parts.append(((Pg, f, np.c_[np.zeros(len(Pg)) + 2 * K.T('portrait') + .5, np.zeros(len(Pg))]), 8, 'chest', False))
cameo_mesh()
# ============================================================ the coat under the fur
cresc = K.m_head('#c4a884', (.182, -.010, .150), (.165, .158, .16), .10); mask = K.m_head('#2c1c18', (.178, .034, .150), (.152, .148, .16), .10); muz = K.m_head('#8a6444', (0, -.08, .25), (.10, .09, .08), .5); lz = lambda A_, P: smooth(.50, .40, A_[:, 1]) * smooth(.06, .10, A_[:, 0]) * (P[:, 2] > -.45); legs_ = lambda A_, N, q, P: (lz(A_, P) * .85, '#33221c', 0.); rings_ = lambda A_, N, q, P: (lz(A_, P) * smooth(.30, .26, A_[:, 1]) * smooth(.35, .6, np.sin(A_[:, 1] * 2 * np.pi / .062)) * .8, '#cdb48c', 0.)
def bands(A_, N, q, P):
    """Velvet rings of the abdomen: umber, dusk, then a pale crescent that is widest on the back."""
    z = P[:, 2]; e_ = np.array(SEG); i = np.clip(np.searchsorted(-e_, -z), 0, len(e_) - 1); f0 = np.r_[-.10, e_[:-1]][i]; s_ = np.clip((f0 - z) / (f0 - e_[i]), 0, 1); a = np.arctan2(A_[:, 0], P[:, 1] - np.interp(-z, -AX_[:, 2], AX_[:, 1])); on = smooth(-.10, -.13, z) * smooth(-.80, -.76, z); w = .20 * smooth(1.25, .15, a); c = mix(X('#4a3020') * np.ones((len(z), 1)), X('#43315e'), smooth(.25, .60, s_) * smooth(1.9, 1.2, a)); c = mix(c, X('#231722'), smooth(.10, .0, s_) * .7 + smooth(.14, .02, np.abs(s_ - (.94 - w))) * smooth(1.4, 1.1, a) * .6); c = mix(c, X('#dccbac'), smooth(.97 - w, 1. - w, s_) * smooth(1.25, 1.0, a)); return on, c, 0.
K.coat('#4a2f1f', '#432b1c', '#6a4c36', 'fur', .026, .9, tone=.2, gap=.35, rough=.78, mouthc='#2a1612', marks=[bands, legs_, rings_, cresc, mask, muz], sizef=lambda q: np.where(np.linalg.norm((q - K.hc) / H, axis=1) < .36, .012, .022))
# ============================================================ pose: hovering upright
def Rm(p, y, r): cx, sx, cy, sy, cz, sz = np.cos(p), np.sin(p), np.cos(y), np.sin(y), np.cos(r), np.sin(r); return np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1.]]) @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]) @ np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
def eul(R): y = np.arcsin(np.clip(-R[2, 0], -1, 1)); return [float(np.arctan2(R[2, 1], R[2, 2])), float(y), float(np.arctan2(R[1, 0], R[0, 0]))]
par = {q[0]: q[1] for q in b.bones}; at = {q[0]: V(*q[2]) for q in b.bones}
def world(n): return np.eye(3) if n is None else Rm(*K.pose.get(n, [0, 0, 0])) @ world(par[n])
def minrot(u, v): u, v = unit(u), unit(v); c_ = np.cross(u, v); s_ = np.linalg.norm(c_); c0 = u @ v; k_ = np.array([[0, -c_[2], c_[1]], [c_[2], 0, -c_[0]], [-c_[1], c_[0], 0]]); return np.eye(3) + k_ + k_ @ k_ * ((1 - c0) / max(s_ ** 2, 1e-12))
def turn(n, tip, d):
    """Turn bone n so that the line from it to `tip` (rest coordinates) looks along d, given in the frame of the posed chest."""
    Rp = world(par[n]); K.pose[n] = eul(minrot(Rp @ (V(*tip) - at[n]), world('chest') @ V(*d)))
K.pose = dict(chest=[-.70, .06, 0], head=[.66, .16, .03], tail0=[.06, 0, 0], tail1=[.10, 0, 0], tail2=[.12, 0, 0], waR=[-.46, -.10, .05], waL=[-.46, -.02, -.05], vaR=[-.46, -.10, .05], vaL=[-.46, -.02, -.05], earR=[.05, 0, 0], earL=[-.03, 0, .04])
TIP = [(.180, .060, .345), (.420, .050, .080), (.330, .050, -.400)]; WAY = [((.42, -.50, -.62), (-.34, -.62, .70), (-.62, -.10, .40)), ((.66, -.62, -.20), (-.05, -.80, -.50), (.20, -.55, -.75)), ((.52, -.35, -.75), (-.05, -.45, -.88), (.10, -.25, -.95))]
for l in range(3):
    for sd, M_ in (('R', V(1, 1, 1)), ('L', V(-1, 1, 1))):
        for c_, nx_, w_ in zip('abc', 'bcd', WAY[l]): t_ = at[f'l{l}{nx_}{sd}'] if nx_ != 'd' else V(*TIP[l]) * M_; turn(f'l{l}{c_}{sd}', t_, V(*w_) * M_)
if __name__ == '__main__': K.save(tris=26000)
