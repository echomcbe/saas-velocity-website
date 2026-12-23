"""DARK 3. SNAGWRAITH, the stump that watches.
Power: the free full moon in its hollow breast; living night smoke streams from the branch wings, bends round the moon and pours over the ground; Both Eyes Open.
One idea: a hollow tree that chose the shape of a potoo. It has swallowed no heart but a quiet full moon, and the moths of the whole wood come to it.
Impossible body: trunk instead of a belly, open in front like a curtain; the moon hangs free inside. Its light runs through the bark and leaks out between the feathers.
Outline: crown of a broken tree, brows like an old man's, wings that are branches and end in smoke, roots that flow from the feet like the train of a cloak.
Face: the potoo's. Two heavy lids, two more full moons, a mouth as wide as the head, shut in one crooked line.
Its story: the woodcutter's hat still hangs on a splinter, kept dry for thirty years. One moth sits on it.
The world answers: its shadow is a whole tree with the moon hanging in it.
Habitat: old night forest; potoos stand on broken trunks all day and hunt moths by moonlight.
Colour: 60 midnight indigo, 25 moonlit lavender, 10 blue-violet light, 5 pale gold (three moons and the moths)."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from plans import *
import kit
import struct, json
GLOW = '#8f7cff'
X = hexc; GLO, GLO2, PALE = X('#8a76ff'), X('#cfc8ff'), X('#fff2cc')
def clean_unwrap(v, f, n, size, _lib=kit.unwrap):
    """The library atlas, plus an honest overlap check by position: a triangle whose own middle texel was painted from more than 2 cm away gets its own clean spot."""
    m, i, uv = _lib(v, f, n, size)
    if os.environ.get('DRAFT'): return m, i, uv
    P = v[m]; O, _ = kit.raster(uv[i].reshape(-1, 2), np.arange(len(i) * 3).reshape(-1, 3), P[i].reshape(-1, 3).astype(np.float32), size)
    c = np.clip((uv[i].mean(1) * size).astype(int), 0, size - 1); far = np.linalg.norm(O[c[:, 1], c[:, 0]] - P[i].mean(1), axis=1); ar = np.linalg.norm(np.cross(P[i[:, 1]] - P[i[:, 0]], P[i[:, 2]] - P[i[:, 0]]), axis=1) / 2; bad = (far > .02) & (ar > 1e-7)
    k = int(bad.sum()); print('overlap', k, 'tris', round(ar[bad].sum() / ar.sum() * 100, 4), '%, moved to clean texels'); CE, ST = 11, 77  # cell and strip in texels
    if not k or k > (ST // CE) * (size // CE): return m, i, uv
    uv = uv * (1 - ST / size); T = P[i[bad]]; X_ = unit3(T[:, 1] - T[:, 0]); Y = unit3(np.cross(np.cross(X_, T[:, 2] - T[:, 0]), X_)); q = np.stack([np.stack([((T[:, j] - T[:, 0]) * A).sum(1) for A in (X_, Y)], 1) for j in range(3)], 1)
    q -= q.min(1, keepdims=True); e1, e2 = uv[i[:, 1]] - uv[i[:, 0]], uv[i[:, 2]] - uv[i[:, 0]]; den = np.sqrt((np.abs(e1[:, 0] * e2[:, 1] - e2[:, 0] * e1[:, 1]).sum() / 2) / ar.sum()) * size; q *= np.minimum(den, (CE - 5) / np.maximum(q.max((1, 2)), 1e-9))[:, None, None]
    o = np.stack([np.arange(k) % (size // CE) * CE + 2.5, size - ST + np.arange(k) // (size // CE) * CE + 2.5], 1); nu = ((q + o[:, None]) / size).reshape(-1, 2).astype(uv.dtype)
    i = i.copy(); mb = m[i[bad]].reshape(-1); i[bad] = (len(m) + np.arange(k * 3)).reshape(-1, 3).astype(i.dtype); return np.r_[m, mb], i, np.r_[uv, nu]
kit.unwrap = clean_unwrap
class Potoo(Beast):
    def _eyes(s, iris, one, S=640):
        """Two real eyeballs, each a full moon with a new moon in front. The lids are built separately."""
        n, m = 22, 40; a = np.linspace(0, 1.75, n); q = np.linspace(0, 2 * np.pi, m + 1); A_, Q_ = np.meshgrid(a, q, indexing='ij'); d = np.stack([np.sin(A_) * np.cos(Q_), np.sin(A_) * np.sin(Q_), np.cos(A_)], 2).reshape(-1, 3); r = np.minimum(A_ / 1.75, 1).ravel(); uv0 = np.c_[.5 + .495 * r * np.cos(Q_.ravel()), .5 - .495 * r * np.sin(Q_.ravel())]; f = np.array([t for i in range(n - 1) for j in range(m) for t in ([i * (m + 1) + j, (i + 1) * (m + 1) + j, i * (m + 1) + j + 1], [i * (m + 1) + j + 1, (i + 1) * (m + 1) + j, (i + 1) * (m + 1) + j + 1])]); v, nn, uv, F = [], [], [], []
        for k, sg in enumerate((1, -1)): l = unit(GAZE * V(sg, 1, 1)); x = unit(np.cross(V(0, 1, 0), l)); R = np.stack([x, np.cross(l, x), l], 1); p = d @ R.T; v.append(p * ER + EC * V(sg, 1, 1)); nn.append(p); uv.append(uv0); F.append(f + k * len(d))
        y, x = np.mgrid[0:S, 0:S] / (S - 1) * 2 - 1; r = np.hypot(x, y) * 1.75 / 1.0; th = np.arctan2(y, x); st_ = noise3(np.stack([np.cos(th) * 9, np.sin(th) * 9, r * .7], -1).reshape(-1, 3), 1.6, 3).reshape(S, S); st2 = noise3(np.stack([np.cos(th) * 26, np.sin(th) * 26, r * .5], -1).reshape(-1, 3), 1.6, 2).reshape(S, S)
        d3 = np.stack([x * 1.1, -y * 1.1, r * 0], -1).reshape(-1, 3); mar = smooth(.50, .60, noise3(d3 + 4.2, 2.1, 3)).reshape(S, S); moon = mix(X('#fff3d0'), X('#e6c987'), mar * .75); moon = moon * (.94 + .10 * st_ + .06 * st2)[..., None]; moon = mix(moon, X('#c08f3e'), smooth(.70, .93, r) * .75); moon = mix(moon, X('#3a2350'), smooth(.88, .98, r))
        for cx, cy, cr in ((.40, -.30, .075), (-.46, .18, .09), (.22, .44, .07), (-.30, -.42, .06), (.55, .16, .05)): q_ = np.hypot(x * 1.75 - cx * 1.35, y * 1.75 - cy * 1.35) / cr; moon = mix(moon, X('#d2ad68'), smooth(1., .7, q_) * .6); moon = mix(moon, X('#fffbea'), smooth(.25, .0, np.abs(q_ - 1.05)) * .5)
        c = mix(np.broadcast_to(X('#07061a'), moon.shape), moon, smooth(.44, .465, r + .008 * (st2 - .5))); g = smooth(.44, .47, r) * (.50 - .34 * smooth(.62, .92, r)); c = mix(c, X('#0a0820'), smooth(.965, .985, r)); g = g * (1 - smooth(.965, .985, r)); em = c * g[..., None]
        top = smooth(.02, -.30, y) * .62; c = c * (1 - top)[..., None]; em = em * (1 - top * .8)[..., None]; h = .95 * smooth(.052, .018, np.hypot(x + .105, y + .060)); c = mix(c, V(1, 1, 1), h); em = mix(em, V(1, 1, 1), h * .6); f_ = lambda z: Image.fromarray((srgb(z.clip(0, 1)) * 255 + .5).astype(np.uint8))
        return dict(name='eye', v=np.vstack(v), n=np.vstack(nn), uv=np.vstack(uv), f=np.vstack(F), w=one(2 * len(d), 'head'), color=f_(c), emit=f_(em), rough=.8)
K = Potoo('dark_03'); b = K.b; K.alive = .10; K.shade = (.40, .38, .70); rg = np.random.default_rng(5)
# ============================================================ the trunk
H = .66; K.H = H; K.S = 1.3; K.L = .2; hc = V(0, 1.385, .055); K.hc = hc; B = b.bone; OC, MR = V(0, .800, .130), .082  # the moon and its radius
B('root', None, [0, 0, 0]); B('hips', 'root', [0, .50, -.05]); B('spine', 'hips', [0, .64, -.02]); B('chest', 'spine', [0, .98, 0]); B('neck', 'chest', [0, 1.18, .01]); B('head', 'neck', hc + V(0, -.16, -.05) * H); B('jaw', 'head', hc + V(0, -.09, .0) * H); B('orb', 'spine', OC); B('ring0', 'spine', OC)
K.nk = [V(0, 1.12, .01), V(0, 1.24, .02)]; K.nb = K.nk[0]
b.ell('hips', [0, .52, -.03], [.205, .18, .185], .10); b.ell('spine', [0, .77, -.005], [.250, .25, .222], .10); b.ell('chest', [0, 1.02, 0], [.236, .19, .200], .10); b.ell('neck', [0, 1.20, .010], [.192, .15, .172], .10); K.freeze(); BODY = K.base
b.cap('hips', [0, .46, -.05], [0, .17, -.10], .180, .215, .08); b.cut('hips', [0, .10, .17], [.170, .290, .230], .03)
b.cut('spine', V(0, .80, .06), V(.178, .270, .165), .02); b.cut('spine', V(0, .80, .25), V(.166, .262, .13), .02); b.cut('spine', V(0, 1.065, .215), V(.045, .085, .075), .03); b.cut('spine', V(0, .545, .205), V(.050, .085, .06), .03)
for (x0, y0), (x1, y1) in zip([(.012, 1.03), (-.014, .94), (.016, .85), (-.012, .755), (.014, .67)], [(-.014, .94), (.016, .85), (-.012, .755), (.014, .67), (0, .60)]): b.cut('spine', V((x0 + x1) / 2, (y0 + y1) / 2, -.185), V(.0135, .058, .13), .006, rot(0, 0, np.degrees(np.arctan2(-(x1 - x0), y1 - y0))))  # the crack down the back lets the moon out
# ============================================================ roots: the lips of the hollow run down as a parted curtain, then lie on the ground like a train
def onbody(p, lift):
    p = V(*p).astype(float); p2 = p.copy()
    for _ in range(12): p2 = p2 - grads(BODY, p2[None])[0] * (field(BODY, p2[None])[0] - lift)
    return p2
WEB = .060; RC, RT, RR_ = [], [], []  # samples of all root lines, their direction and radius
def root(pts, rad, bone, n=30, free=.44, lift=.30, strands=2, seed=0., k=.030):
    """bone: [(y limit, bone), ...] from the top; the two last are for the part on the ground."""
    C = catmull([V(*p) for p in pts], n); r = np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(rad)), rad); r = r * lerp(.72, 1, smooth(.04, .20, C[:, 1])); q0 = C[0, 0] == 0 and C[-1, 0] == 0
    for i in range(n): w = smooth(free - .02, free + .10, C[i, 1]); C[i] = lerp(C[i], onbody(C[i], r[i] * lift), w) if w > 0 else C[i]
    if q0: C[:, 0] = 0
    else: gw = smooth(.16, .03, C[:, 1]) * np.linspace(1, .5, n); TT = unit3(np.gradient(C, axis=0)); C = C + np.stack([TT[:, 2], 0 * gw, -TT[:, 0]], 1) * (gw * .020 * np.sin(np.arange(n) * 24. / n + seed * 2))[:, None]
    T = unit3(np.gradient(C, axis=0)); s_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; A1 = unit3(np.cross(T, V(.3, .2, 1))); A2 = np.cross(T, A1)
    def bn(i): p = (C[i] + C[i + 1]) / 2; return next(q for y, q in bone if p[1] > y or y < 0)
    lines = [(C, r * (.86 if strands else 1.))]
    for z in range(strands): ph = seed + z * 3.4 + s_ * 7.5; o = (A1 * np.cos(ph)[:, None] + A2 * np.sin(ph)[:, None]) * (r * .58)[:, None]; lines.append(((C + o * (V(0, 1, 1) if q0 else V(1, 1, 1))), r * .52 * (.8 + .3 * np.sin(s_ * 23 + seed + z))))
    for j, (c_, r_) in enumerate(lines):
        for i in range(n - 1): b.cap(bn(i), c_[i], c_[i + 1], r_[i], r_[i + 1], (k if C[i, 1] > .16 else max(.006, min(k, r[i] * .8))) if j == 0 else min(.009, r_[i] * .6))
    RC.append(C); RT.append(T); RR_.append(r); return C
for q, y0, y1 in (('ska', (.105, .40, .20), (.250, .10, .345)), ('skb', (.255, .40, .09), (.385, .10, .145)), ('skc', (.250, .40, -.12), (.400, .10, -.250)), ('skd', (.160, .40, -.22), (.285, .10, -.500))): K.pair(q + '0', 'hips', y0); K.pair(q + '1', q + '0', y1)
B('tail0', 'hips', [0, .40, -.25]); B('tail1', 'tail0', [0, .10, -.52]); up = lambda q: [(1.09, 'neck'), (.93, 'chest'), (.60, 'spine'), (.43, 'hips'), (.11, q + '0R'), (-1, q + '1R')]
R0 = root([(.004, 1.165, .17), (.058, 1.095, .19), (.140, .975, .20), (.184, .850, .20), (.182, .715, .20), (.128, .585, .20), (.052, .500, .20), (.082, .400, .195), (.152, .270, .235), (.232, .135, .325), (.330, .045, .425), (.460, .024, .455), (.575, .022, .395), (.625, .060, .315), (.590, .085, .270)], [.016, .024, .031, .034, .035, .037, .040, .042, .043, .040, .035, .028, .020, .012, .004], up('ska'), 44, .42, .42, 2, .4, .036)
R1 = root([(.200, 1.080, .06), (.240, .920, .08), (.250, .740, .09), (.245, .560, .09), (.262, .390, .10), (.318, .220, .125), (.430, .075, .155), (.590, .026, .150), (.730, .020, .070), (.790, .050, -.030), (.760, .085, -.075)], [.012, .026, .032, .036, .040, .042, .038, .028, .019, .011, .004], up('skb'), 36, .44, .35, 2, 1.9, WEB)
R2 = root([(.215, 1.020, -.08), (.245, .820, -.09), (.245, .600, -.11), (.255, .400, -.135), (.310, .220, -.190), (.415, .075, -.280), (.560, .026, -.400), (.660, .020, -.560), (.650, .045, -.700), (.590, .075, -.740)], [.012, .026, .033, .040, .042, .037, .028, .019, .011, .004], up('skc'), 34, .44, .35, 2, 3.1, WEB)
R3 = root([(.120, 1.060, -.16), (.140, .860, -.20), (.145, .620, -.21), (.160, .400, -.235), (.200, .210, -.330), (.285, .075, -.490), (.375, .024, -.700), (.380, .020, -.900), (.290, .040, -1.030), (.220, .070, -1.020)], [.012, .024, .032, .040, .042, .036, .028, .019, .011, .004], up('skd'), 34, .44, .35, 2, 4.4, WEB)
root([(.215, .640, .15), (.225, .500, .15), (.225, .380, .165), (.270, .240, .205), (.370, .095, .270), (.500, .022, .340), (.630, .014, .340), (.740, .010, .270)], [.010, .024, .036, .038, .032, .023, .014, .004], up('skb'), 24, .44, .2, 1, 5.1, WEB)
root([(.262, .620, -.01), (.262, .480, -.01), (.275, .350, -.01), (.340, .200, -.030), (.460, .070, -.070), (.600, .022, -.130), (.730, .014, -.230), (.850, .010, -.260)], [.010, .024, .037, .038, .032, .022, .013, .004], up('skc'), 24, .44, .2, 1, .7, WEB)
root([(.215, .620, -.16), (.215, .480, -.17), (.220, .350, -.200), (.275, .190, -.290), (.380, .065, -.430), (.490, .022, -.590), (.590, .014, -.730), (.600, .010, -.890)], [.010, .024, .037, .038, .032, .022, .013, .004], up('skd'), 24, .44, .2, 1, 2.7, WEB)
root([(.080, .620, -.21), (.085, .480, -.225), (.090, .350, -.265), (.120, .180, -.380), (.165, .060, -.570), (.190, .022, -.770), (.160, .014, -.950), (.200, .010, -1.110)], [.010, .024, .037, .038, .032, .022, .013, .004], up('skd'), 24, .44, .2, 1, 1.3, WEB)
R4 = root([(0, .520, -.20), (0, .380, -.255), (0, .200, -.360), (0, .075, -.540), (0, .024, -.800), (0, .020, -1.040), (0, .050, -1.200)], [.020, .038, .044, .040, .031, .020, .005], [(.43, 'hips'), (.11, 'tail0'), (-1, 'tail1')], 26, .44, .3, 2, .9)
def rootlet(C, i, d, L_, r, bone, bend=.3, z=.0):
    """a thin side root leaves a big one and lies down"""
    p = C[i]; d = unit(V(d[0], 0, d[1])); s_ = V(d[2], 0, -d[0]); q = [p, p + d * L_ * .35 + s_ * L_ * .05, p + d * L_ * .7 + s_ * bend * L_ * .4, p + d * L_ + s_ * bend * L_ * 1.1]; g = [p[1], .016, .013, .012]; q = [V(a[0], y, a[2]) for a, y in zip(q, g)]; b.chain(bone, [catmull(q, 10)[j] for j in range(10)], np.linspace(r, .0035, 10), .02)
rootlet(R0, 31, (-.35, .95), .22, .022, 'ska1R', .5); rootlet(R0, 36, (.95, .35), .17, .016, 'ska1R', -.6); rootlet(R1, 24, (.8, .75), .24, .022, 'skb1R', -.4); rootlet(R1, 28, (.9, -.5), .17, .016, 'skb1R', .6); rootlet(R2, 23, (.98, -.1), .24, .022, 'skc1R', .5); rootlet(R2, 27, (.2, -1), .20, .016, 'skc1R', .6); rootlet(R3, 23, (.9, -.6), .22, .020, 'skd1R', .5); rootlet(R3, 25, (-.5, -.9), .22, .018, 'skd1R', -.4)
# ---- short legs in the dark of the curtain, long toes like roots
P_ = [V(.085, .44, .02), V(.105, .275, .105), V(.090, .135, .050), V(.105, .034, .135)]
for n_, q, j in (('ba', 'hips', 0), ('bb', 'ba', 1), ('bc', 'bb', 2)): K.pair(n_, q, P_[j])
b.cap('baR', P_[0], P_[1], .066, .046, .04); b.cap('bbR', P_[1], P_[2], .036, .026, .02); b.cap('bcR', P_[2], P_[3], .024, .027, .02)
for a, L_ in ((-.46, .118), (.04, .140), (.54, .118), (2.8, .080)): d = V(np.sin(a), 0, np.cos(a)); p = P_[3] - V(0, .008, 0); q = p + d * L_ * .55 + V(0, .012, 0); z = p + d * L_ + V(0, -.010, 0); b.cap('bcR', p, q, .020, .017, .012); b.cap('bcR', q, z, .017, .0125, .008); K.claws.append(('bcR', z, unit(d + V(0, -.45, 0)), 1.0))
# ============================================================ head: flat, wide, almost all eyes and mouth
c, e = K._c, K._e; h = K.h; LOOK = V(.46, .0, .89); GAZE = V(.25, -.02, .965)
e('head', (0, .030, -.030), (.275, .195, .240), .07); e('head', (.135, -.045, .060), (.125, .110, .150), .06); e('head', (0, -.010, .175), (.105, .080, .080), .06); e('jaw', (0, -.150, .035), (.272, .088, .222), .06); e('head', (0, .110, .10), (.15, .085, .12), .06)
EC = h(.160, .046, .128); ER = .137 * H; b.cut('head', EC + unit(LOOK) * .022, V(1, 1, 1) * ER * 1.03, .012); b.ell('head', EC - unit(LOOK) * ER * .55, V(1, 1, 1) * ER * 1.12, .05)
YZ = lambda x: np.interp(np.abs(x), [0, .045, .10, .155, .205, .26, .32], [-.100, -.105, -.101, -.107, -.103, -.107, -.106])
for i in range(8): x0, x1 = i * .035, (i + 1) * .035; b.cut('jaw', h((x0 + x1) / 2, (YZ(x0) + YZ(x1)) / 2, .175), V(.0195, .0034, .200) * H, .005 * H, rot(0, 0, np.degrees(np.arctan2(YZ(x1) - YZ(x0), .035))))
K.my = lambda P: hc[1] + YZ(P[:, 0] / H) * H
K.dec = [dict(o=EC, z=ER * .9)]
# ============================================================ the wings: two branches. Arm, elbow, wrist, six long twigs, and the last joints are smoke
A, E, W = V(.185, 1.095, -.030), V(.405, 1.270, -.085), V(.600, 1.205, -.060); K.pair('wa', 'chest', A); K.pair('wb', 'wa', E); K.pair('wc', 'wb', W)
for q, P0, r in (('waR', [A - V(.05, .05, 0), A + V(.06, .085, -.02), E - V(.09, .035, .0), E], [.066, .054, .044, .046]), ('wbR', [E, E + V(.065, .012, .012), W - V(.055, -.005, .0), W], [.046, .036, .035, .040])):
    C = catmull(P0, 10); rr = np.interp(np.linspace(0, 1, 10), np.linspace(0, 1, 4), r); b.chain(q, C, rr * .9, .03); T = unit3(np.gradient(C, axis=0)); A1 = unit3(np.cross(T, V(.1, .2, 1))); A2 = np.cross(T, A1); t = np.linspace(0, 1, 10); [b.chain(q, C + (A1 * np.cos(z + t * 2.6)[:, None] + A2 * np.sin(z + t * 2.6)[:, None]) * (rr * .55)[:, None], rr * .55, .010) for z in (.4, 2.5, 4.6)]; RC.append(C); RT.append(T); RR_.append(rr)
b.cap('waR', E, E + V(.015, .085, -.045), .030, .006, .02); b.ell('wcR', W, V(.044, .040, .040), .03)  # a dead twig on the elbow
K.freeze(); _f = lambda q: np.stack([np.interp(np.linspace(0, 1, 400), np.linspace(0, 1, len(q)), q[:, a]) for a in range(3)], 1); RR_ = [np.interp(np.linspace(0, 1, 400), np.linspace(0, 1, len(q)), q) for q in RR_]; RC = [_f(q) for q in RC]; RT = [unit3(_f(q)) for q in RT]; RCa, RTa, RRa = np.vstack(RC), np.vstack(RT), np.concatenate(RR_); RID = np.concatenate([np.full(len(q), i) for i, q in enumerate(RC)]); RSa = np.concatenate([np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))] for q in RC]); KR = cKDTree(RCa)
# ============================================================ colours
bark = dict(rough=.8)
K.pal('claw', ['#4a4a86', '#a9b2ea', '#eef1ff'], rough=.4); K.pal('beak', ['#2a2758', '#0f0d28'], rough=.35)
K.pal('ash', ['#1d1b42', '#34346c', '#6469ab'], **bark); K.pal('pale', ['#23214c', '#4a4c8e', '#8f97d8'], **bark); K.pal('dusk', ['#141230', '#25244f', '#464784'], **bark); K.pal('night', ['#0e0c24', '#1a1838', '#33336a'], **bark)
K.pal('face', ['#3a3a78', '#7d86c8', '#c9d1fa'], **bark); K.pal('halo2', ['#0d0b22', '#15133a', '#25245a'], **bark); K.pal('lid', ['#7a80c4', '#5a5ca4', '#33326c'], **bark)
K.pal('snag', ['#23214c', '#474987', '#99a1e2'], **bark); K.pal('snagd', ['#15132f', '#2c2b5c', '#6a70b4'], **bark); K.pal('heartw', ['#5a45e0', '#5a55b0', '#aab0ee'], glow=(1., .0), **bark)
K.pal('branch', ['#23214c', '#2c2b5e', '#4d4f92'], **bark); K.pal('moth', ['#fff7e0', '#f6e3ae', '#8f6fd0'], glow=(.45, .30), **bark); K.pal('moth2', ['#ffffff', '#d9ccff', '#6a52c8'], glow=(.45, .25), **bark); K.pal('mbody', ['#4a3a78', '#8a76c8'], glow=.05, **bark)
K.pal('felt', ['#5a4a5e', '#6b566a', '#4a3a52'], rough=.95); K.pal('feltin', ['#1a1226', '#2a1d34'], rough=.95); K.pal('band', ['#c9a866', '#e6c987', '#c9a866'], glow=.03, rough=.7)
WOODY = {K.pi[q] for q in ('ash', 'pale', 'dusk', 'night', 'face')}
# ============================================================ splinter feathers: flat blades whose vanes end at different lengths, like torn wood
XF = np.array([-1, -.62, -.25, .25, .62, 1.]); PROF = PchipInterpolator([0, .15, .45, .80, 1], [.55, .88, 1., .92, .62]); LK = []
def ends(k=1.): u = rg.uniform(0, 1, 6); e_ = np.array([.62, .84, .97, 1., .86, .64]) + (u - .5) * np.array([.26, .22, .10, .10, .22, .26]) * k; return e_
def blade_(C, N, W_, pal, bone, mirror, two, fold=.10, th=.0025, E_=None):
    """C: centre line (m, 3), N: its normals. Vanes end at E_."""
    m = len(C); t = np.linspace(0, 1, m); E_ = ends() if E_ is None else E_; tt = np.outer(E_, t); T = unit3(np.gradient(C, axis=0)); N = unit3(N - T * (N * T).sum(1, keepdims=True)); B_ = np.cross(T, N); at_ = lambda A, q: np.stack([np.interp(q, t, A[:, a]) for a in range(3)], -1); V_ = []
    for j, x in enumerate(XF): q = tt[j]; w = PROF(q) * W_ * np.interp(q, [0, .72, 1.], [1, 1, .45]); V_.append(at_(C, q) + at_(B_, q) * (w * x)[:, None] + at_(N, q) * (-fold * W_ * abs(x) ** 1.5 + th * (1 - abs(x))))
    v = np.concatenate(V_); f = np.array([z for j in range(5) for i in range(m - 1) for z in ([j * m + i, (j + 1) * m + i, j * m + i + 1], [(j + 1) * m + i, (j + 1) * m + i + 1, j * m + i + 1])]); a0 = v[f[2 * (m - 1) * 2]]; g = np.dot(np.cross(a0[1] - a0[0], a0[2] - a0[0]), N[0]); f = f if g > 0 else f[:, ::-1]; sl = np.concatenate([t] * 6); sd = np.repeat(np.abs(XF), m)
    if two: v = np.vstack([v, v - np.tile(at_(N, t), (6, 1)) * .003]); f = np.vstack([f, f[:, ::-1] + 6 * m]); sl = np.r_[sl, sl]; sd = np.r_[sd, sd]
    K.parts.append(((v, f, np.c_[sl + 2 * K.T(pal), sd]), 8, bone, mirror))
def lk(p, n, d, L_, w, pal, bone, lift=.05, d2=None, free=.8, sink=.008):
    p = np.asarray(p, float); mid = abs(p[0]) < .004 and bone[-1] != 'R'
    if mid: p = p * V(0, 1, 1); n = unit(np.asarray(n) * V(0, 1, 1)); d = V(*d) * V(0, 1, 1); d2 = None if d2 is None else V(*d2) * V(0, 1, 1)
    LK.append((p, np.asarray(n, float), unit(V(*d)), unit(V(*(d if d2 is None else d2))), L_, w, pal, bone, lift, free, sink, mid))
def grow(m=6):
    n_ = len(LK); P = np.array([q[0] for q in LK]); N = np.array([q[1] for q in LK]); D1, D2 = np.array([q[2] for q in LK]), np.array([q[3] for q in LK]); Le, LF, FR, SI = [np.array([q[i] for q in LK]) for i in (4, 8, 9, 10)]; md = np.array([q[11] for q in LK]); C, Q = np.zeros((m, n_, 3)), np.zeros((m, n_, 3)); pos = P.copy(); hist = N.copy()
    for k in range(m):
        t = k / (m - 1); C[k] = pos + hist * (-SI * max(0., 1 - t * 4) + LF * Le * t ** 1.15 + .003)[:, None]; Q[k] = hist; g = grads(K.base, pos); hug = smooth(FR + .25, FR, t); d = unit3(D1 + (D2 - D1) * smooth(0, 1, t)); dn = (d * g).sum(1); d = unit3(d - g * (dn * np.where(dn < 0, 1., hug))[:, None]); pos = pos + d * (Le / (m - 1))[:, None]; f = field(K.base, pos); g = grads(K.base, pos); pos = pos - g * (np.where(f < 0, f, f * hug))[:, None]; hist = unit3(hist + (g - hist) * (.55 * hug)[:, None]); hist[md] *= V(0, 1, 1); pos[md] *= V(0, 1, 1)
    for i, q in enumerate(LK): blade_(C[:, i], Q[:, i], q[5], q[6], q[7] if not q[11] else q[7].replace('R', ''), not q[11], False)
def quill(p, d, n, L_, w, pal, bone, bend=0., side=0., mirror=True, m=8, fold=.10, E_=None, two=True):
    """A long free feather or splinter. bend: tip towards n, side: sideways."""
    p, d, n = np.asarray(p, float), unit(V(*d)), V(*n); n = unit(n - d * (n @ d)); q = np.cross(d, n); t = np.linspace(0, 1, m); C = p + d * (t * L_)[:, None] + n * (bend * L_ * t ** 2)[:, None] + q * (side * L_ * t ** 2)[:, None]; blade_(C, np.tile(n, (m, 1)), w, pal, bone, mirror, two, fold, E_=E_)
# ---- bark feathers: long torn strips. They part round the hollow like a curtain and leave gaps where the light comes through
def part(p):
    """how the strips flow: down, but round the hollow"""
    dx, dy = p[0], p[1] - .80; r = np.hypot(dx / .20, dy / .33); w = smooth(1.9, 1.0, r) * smooth(-.05, .08, p[2]); t = unit(V(dx, dy * .35, 0) + V(1e-6, 0, 0)); d = V(0, -1, 0) + t * w * (.9 if dy > -.02 else -.55); return unit(d)
hole = lambda p, k=1.: p[2] > .02 and (p[0] / (.196 * k)) ** 2 + ((p[1] - .815) / (.318 * k)) ** 2 < 1
for i, y in enumerate(np.linspace(.50, 1.235, 11)):
    n_ = 13; w = lerp(.038, .029, i / 10); L_ = lerp(.230, .135, i / 10)
    for j in range(n_ + 1):
        a = np.pi * (j + (.5 if i % 2 else 0)) / n_ + rg.uniform(-.05, .05) * (0 < j < n_)
        if a > np.pi + .01: continue
        p, n = K.hit(V(0, y + rg.uniform(-.012, .012), 0), V(np.sin(a), 0, np.cos(a)), .5) if False else (None, None); q = V(0, y, 0) + V(np.sin(a), 0, np.cos(a)) * .40; p = q
        for _ in range(8): p = p - grads(BODY, p[None])[0] * field(BODY, p[None])[0]
        n = grads(BODY, p[None])[0]
        if a < .02 or a > np.pi - .02: p[0] = 0
        if hole(p) or (p[2] < 0 and p[0] < .036 and .60 < p[1] < 1.06): continue
        f_ = np.cos(a); pal = ('pale' if (i + j) % 3 else 'ash') if f_ > .30 else ('ash' if (i * 2 + j) % 3 else 'dusk') if f_ > -.35 else ('dusk' if (i + j) % 2 else 'night'); bn = 'hips' if y < .58 else 'spine' if y < .88 else 'chest' if y < 1.10 else 'neck'; d = part(p)
        lk(p, n, d, L_ * rg.uniform(.8, 1.25), w * rg.uniform(.8, 1.15), pal, bn, .06, V(d[0] * .4 + rg.uniform(-.08, .08), -1, 0), .75)
# ---- head: small feathers sweep back from the mouth and brow
for i, y in enumerate(np.linspace(-.17, .12, 6)):
    for j in range(8):
        a = .30 + (j + .5 * (i % 2)) * .36; p, n = K.hit(h(0, y, -.02), V(np.sin(a), 0, np.cos(a)), .4); q = K.hp(p[None])[0]
        if np.linalg.norm(p - EC) < ER * 1.38 or (-.022 < q[1] - YZ(q[0]) < .040 and q[2] > -.08): continue
        lk(p, n, V(np.sin(a) * .5, (-1. if q[1] < YZ(q[0]) else -.12) if y < 0 else .10, -1. + .2 * np.cos(a)), .085, .0185, 'face' if a < 1.6 else 'dusk', 'head' if q[1] > YZ(q[0]) else 'jaw', .05, V(0, -.7, -.8))
for r_, y in enumerate((-.205, -.180, -.155, -.132)):  # the chin: short bristly rows right under the lip
    for j in range(8): a = (j + .5 * (r_ % 2)) * .27; p, n = K.hit(h(0, y, .0), V(np.sin(a), 0, np.cos(a)), .4); lk(p, n, V(np.sin(a) * .2, -1, .1), .055 - .006 * r_, .0155 - .0012 * r_, 'face' if (j + r_) % 3 else 'ash', 'jaw', .06, V(0, -1, -.3), .6, .005)
for x, z, L_ in ((0, .235, .075), (.045, .215, .075), (.088, .215, .070), (.022, .175, .085), (.068, .165, .085), (.115, .165, .080), (0, .12, .09), (.045, .11, .09), (.092, .10, .09)): p, n = K.hit(h(x, 0, z * .6), V(x * 2.0, 1, z * 2.6), .4); lk(p, n, V(x * .8, .5, -1), L_, .018, 'face', 'head', .06, V(x, .7, -1))
for i, y in enumerate((.150, .115, .080, .045, .010, -.022)):
    for x in ((0, .042) if i % 2 else (.021, .062)): p, n = K.hit(h(x, y, .02), V(x * .5, .10, 1), .4); lk(p, n, V(x * 3, 1, -.4), .050, .0125, 'face' if (i + int(x > .03)) % 3 else 'ash', 'head', .05, V(x * 3, 1, -.8), .6, .005)
# ---- the wreath of the eclipse: small feathers stand round each eye like a corona
lk_, uk = unit(LOOK), unit(np.cross(V(0, 1, 0), LOOK)); vk = np.cross(lk_, uk)
for r, (pal, R0, L_, w, n_, tl) in enumerate((('ash', 1.06, .046, .0135, 26, -.15), ('halo2', .99, .024, .0110, 26, .30))):
    for i in range(n_):
        a = 6.283 * (i + .5 * r) / n_; d = uk * np.cos(a) + vk * np.sin(a); p = EC + lk_ * ER * (.10 + .10 * r) + d * ER * R0; k_ = 1 + .30 * max(0, np.cos(a)) + .15 * np.sin(a)
        if p[0] < (.040, .058)[r] or np.sin(a) > .30: continue
        quill(p, unit(d + lk_ * tl), lk_, L_ * k_ * rg.uniform(.9, 1.12), w, pal, 'head', -.18, 0, m=5, fold=.2)
# ---- heavy bark lids: half shut, cut off in one straight line
def lid(h0, tilt, up=1):
    l, u = lk_, uk; n, m = 12, 28; v_ = unit(vk + u * tilt); u_ = unit(u - v_ * (u @ v_)); l_ = np.cross(u_, v_); l_ = l_ * np.sign(l_ @ l); lat = np.arcsin(h0) + (up * 1.5 - np.arcsin(h0)) * np.linspace(0, 1, n); lon = np.linspace(-1.7, 1.7, m); LO, LA = np.meshgrid(lon, lat); R_ = ER * (1.075 + .030 * np.exp(-((np.arange(n) - 1.2) / 1.1) ** 2))[:, None]
    q = EC + ((np.cos(LA) * np.cos(LO))[..., None] * l_ + (np.cos(LA) * np.sin(LO))[..., None] * u_ + np.sin(LA)[..., None] * v_) * R_[..., None]; q0 = EC + v_ * ER * h0 + (q[0] - EC - v_ * ((q[0] - EC) @ v_)[:, None]) * .90; vv = np.concatenate([q0[None], q]).reshape(-1, 3); N_ = n + 1
    f = np.array([t for i in range(N_ - 1) for j in range(m - 1) for t in ([i * m + j, i * m + j + 1, (i + 1) * m + j], [i * m + j + 1, (i + 1) * m + j + 1, (i + 1) * m + j])]); a0 = vv[f[len(f) // 2]]; f = f if np.dot(np.cross(a0[1] - a0[0], a0[2] - a0[0]), a0.mean(0) - EC) > 0 else f[:, ::-1]; tt = np.r_[np.zeros(m), np.repeat(np.linspace(.03, 1, n), m)]; K.parts.append(((vv, f, np.c_[1 - tt * .999 + 2 * K.T('lid'), np.tile((lon + 1.7) / 3.4, N_)]), 8, 'head', True))
lid(.30, .07); lid(-.66, .0, -1)
# ---- planks: thick splinters of real wood with a ridge, long grain and one torn end
def plank(C, N, W_, th, pal, bone, mirror, prof=None, torn=.25, m=10):
    C = catmull([V(*q) for q in C], m) if len(C) != m else np.array(C); t = np.linspace(0, 1, m); T = unit3(np.gradient(C, axis=0)); N = np.tile(unit(V(*N)), (m, 1)) if np.ndim(N) == 1 else np.array(N); N = unit3(N - T * (N * T).sum(1, keepdims=True)); B_ = np.cross(T, N); XR = np.array([-1, -.74, -.38, -.05, .30, .70, 1, .5, -.5]); ZR = np.array([0, .55, .80, 1.05, .72, .60, 0, -.5, -.5]) * np.r_[rg.uniform(.75, 1.25, 7), 1, 1]; XR = XR + np.r_[0, rg.uniform(-.08, .08, 5), 0, 0, 0]; E_ = 1 - torn * rg.uniform(0, 1, 9) * np.r_[1, .8, .3, .1, .5, .9, 1.2, .6, .6]; at_ = lambda A, q: np.stack([np.interp(q, t, A[:, a]) for a in range(3)], -1); w = prof or PchipInterpolator([0, .3, .75, 1], [.9, 1, .72, .34]); k = 9; V_ = []
    for j in range(k): q = t * E_[j]; V_.append(at_(C, q) + at_(B_, q) * (w(q) * W_ * XR[j])[:, None] + at_(N, q) * (th * ZR[j] * np.minimum(1, w(q) + .15))[:, None])
    v = np.concatenate(V_ + [(C[-1] * .4 + at_(C, np.array([E_.min() * .92]))[0] * .6)[None]]); f = [z for j in range(k) for i in range(m - 1) for z in ([j * m + i, (j + 1) % k * m + i, j * m + i + 1], [(j + 1) % k * m + i, (j + 1) % k * m + i + 1, j * m + i + 1])] + [[j * m + m - 1, (j + 1) % k * m + m - 1, k * m] for j in range(k)]; f = np.array(f); a0 = v[f[2 * (m - 1) * 3 + 6]]; f = f if np.dot(np.cross(a0[1] - a0[0], a0[2] - a0[0]), N[3]) > 0 else f[:, ::-1]
    K.parts.append(((v, f, np.c_[np.r_[np.tile(t * .999, k), .999] + 2 * K.T(pal), np.r_[np.repeat(np.clip((XR + 1) / 2, 0, 1), m), .5]]), 8, bone, mirror))
# ---- the brow of an old man: two broad splinters lean over the eyes, run out far beyond the face and hang there
plank([h(.004, .050, .276), h(.070, .092, .300), h(.160, .132, .295), h(.255, .160, .228), h(.350, .172, .110), h(.450, .150, -.020), h(.535, .085, -.120)], (.18, .62, .78), .054 * H, .021 * H, 'snag', 'head', True, PchipInterpolator([0, .08, .24, .50, .78, 1], [.10, .52, .95, 1., .72, .22]), .16, 15)
plank([h(.085, .158, .268), h(.180, .196, .232), h(.285, .218, .135), h(.385, .232, .010), h(.470, .215, -.110)], (.35, .75, .58), .042 * H, .015 * H, 'snagd', 'head', True, PchipInterpolator([0, .2, .55, 1], [.4, .9, 1., .28]), .26, 11)
plank([h(.275, .120, .175), h(.360, .110, .070), h(.450, .060, -.030), h(.500, -.020, -.090)], (.65, .35, .60), .026 * H, .011 * H, 'snagd', 'head', True, PchipInterpolator([0, .2, .6, 1], [.5, 1., .8, .2]), .20, 9)
# ---- a small sharp hook over a very wide closed mouth
K.hard2([h(0, -.038, .215), h(0, -.046, .285), h(0, -.072, .318), h(0, -.108, .320), h(0, -.138, .304)], np.array([.030, .027, .019, .010, .0008]) * H, 'beak', 'head', mirror=False, up=(1, 0, 0), n=18, seg=12)
K.claw(1.0)
# ============================================================ the snapped crown: splinters round a hollow that glows from the moon far below
for a, R0_, L_, w, pal, lean in ((262, .165, .30, .036, 'snagd', .34), (208, .150, .40, .036, 'snag', .20), (180, .165, .25, .044, 'snagd', .16), (304, .150, .165, .036, 'snag', .34), (150, .165, .20, .040, 'snag', .20), (120, .165, .24, .030, 'snagd', .36), (88, .160, .135, .040, 'snag', .40), (52, .125, .080, .036, 'snagd', .24), (336, .115, .100, .034, 'snagd', .14), (12, .105, .062, .036, 'snag', .06), (220, .070, .24, .026, 'heartw', .10), (100, .070, .130, .026, 'heartw', .12), (320, .060, .10, .024, 'heartw', .10)):
    a = np.radians(a); d = V(np.sin(a), 0, np.cos(a)); p = h(d[0] * R0_ * 1.12, .115 if R0_ > .1 else .12, d[2] * R0_ - .050); q = p + V(d[0] * lean, 1, d[2] * lean - .10) * L_; plank([p - V(0, .045, 0), lerp(p, q, .35) - d * .010 * lean, lerp(p, q, .7) - d * .004, q + d * lean * L_ * .3], d, w, .013, pal, 'head', False, None, .36 if L_ < .2 else .24, 9)
# ---- one branch of the old crown is left. The hat hangs on it
def branch(pts, rad, bone, mirror=True, n=22, seg=8, pal='branch'): K.hard2([V(*p) for p in pts], rad, pal, bone, mirror=mirror, n=n, seg=seg, ridge=.10, rn=7)
BR = [h(-.120, .110, -.060), h(-.150, .300, -.090), h(-.215, .460, -.110), h(-.330, .590, -.090), h(-.470, .670, -.030), h(-.560, .760, .020), h(-.575, .850, .035)]; branch(BR, [.036, .029, .023, .019, .016, .012, .006], 'head', False, 34, 10)
branch([BR[2], BR[2] + V(-.02, .10, -.03), BR[2] + V(.01, .20, -.06), BR[2] + V(.05, .27, -.07)], [.016, .011, .008, .002], 'head', False, 16, 7); branch([BR[3], BR[3] + V(-.03, .08, -.02), BR[3] + V(-.03, .17, -.06)], [.012, .008, .002], 'head', False, 12, 7); branch([BR[4], BR[4] + V(-.06, -.03, .04), BR[4] + V(-.12, -.02, .09)], [.010, .006, .0015], 'head', False, 10, 7)
HP = BR[-1] + V(0, -.030, 0); HU = unit(V(-.42, .86, .30)); HX = unit(np.cross(HU, V(0, 0, 1))); HZ = np.cross(HX, HU); B('hat', 'head', HP)
def hat():
    na = 44; a = np.arange(na) / na * 6.283; pr = [(.126, -.034), (.131, -.041), (.114, -.022), (.092, -.004), (.071, .004), (.068, .016), (.068, .036), (.066, .058), (.059, .080), (.043, .093), (.022, .088), (.0, .078)]; v, sl = [], []
    for i, (r, y) in enumerate(pr): f = smooth(.066, .13, r); k = float(np.clip((y - .02) / .073, 0, 1)); rr = r * (1 + .05 * f * np.sin(2 * a + .6) + .03 * f * np.sin(3 * a)); yy = y + f * (.012 * np.sin(2 * a + 1.1) - .010 + .012 * np.sin(3 * a + 2)) - k * .022 * np.exp(-(np.cos(a) * r / .020) ** 2) + k * .010 * np.sin(a); v.append(HP[None] + HX * (np.cos(a) * rr * (1 - .16 * k * smooth(-.2, 1, np.sin(a))) - .010 * k)[:, None] + HZ * (np.sin(a) * rr)[:, None] * .98 + HU * yy[:, None]); sl.append(np.full(na, i / (len(pr) - 1) * .999))
    v = np.vstack(v); f = np.array([t for i in range(len(pr) - 1) for j in range(na) for t in ([i * na + j, i * na + (j + 1) % na, (i + 1) * na + j], [i * na + (j + 1) % na, (i + 1) * na + (j + 1) % na, (i + 1) * na + j])]); ar = np.linalg.norm(np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]), axis=1); g = f[ar > 1e-10]; m_ = [q for q in g if q[0] // na == 6][0]; o = np.cross(v[m_[1]] - v[m_[0]], v[m_[2]] - v[m_[0]]) @ (v[m_].mean(0) - HP - HU * .05); g = g if o > 0 else g[:, ::-1]; sl = np.concatenate(sl)
    K.parts.append(((v, g, np.c_[sl + 2 * K.T('felt'), np.zeros(len(v))]), 8, 'hat', False)); n = np.zeros_like(v); fn = np.cross(v[g[:, 1]] - v[g[:, 0]], v[g[:, 2]] - v[g[:, 0]]); [np.add.at(n, g[:, i], fn) for i in range(3)]; K.parts.append(((v - unit3(n) * .0045, g[:, ::-1], np.c_[sl + 2 * K.T('feltin'), np.zeros(len(v))]), 8, 'hat', False))
    bd = [HP + HX * np.cos(t) * .0685 + HZ * np.sin(t) * .0635 + HU * (.018 + .004 * np.sin(t)) for t in np.linspace(0, 6.283, 30)]; K.hard2(bd, [.0085, .0085], 'band', 'hat', mirror=False, n=60, seg=7, up=tuple(HU))
hat()
# ============================================================ twigs of the wing, bark feathers on them, smoke at the end
SM = []; NC = 8  # columns 0..5: thin wing smoke, 6 and 7: the dense living shadow
def wisp(p, d, n, L_, w, bone, turn, seed, mirror=True, m=18, tilt=0., wave=.35, col=None):
    """a ribbon of shadow that thins out into smoke; `turn`: how far it curls in the plane whose normal is n"""
    d = unit(V(*d)); n = unit(V(*n) - d * (V(*n) @ d)); s_ = np.cross(n, d); t = np.linspace(0, 1, m); an = turn * t ** 1.8 + wave * np.sin(t * 5.5 + seed) * t; T = d * np.cos(an)[:, None] + s_ * np.sin(an)[:, None]; C = V(*p) + np.r_[np.zeros((1, 3)), np.cumsum(T[:-1], 0)] * L_ / (m - 1) + n * (.05 * L_ * np.sin(4.2 * t + seed * 1.7) * t)[:, None]; S_ = np.cross(n, T); S_ = S_ * np.cos(tilt) + n * np.sin(tilt); w_ = w * np.interp(t, [0, .25, .6, 1], [.55, .95, 1.15, .55]); M_ = np.cross(T, S_); v = np.stack([C - S_ * w_[:, None], C + M_ * (w_ * .28)[:, None], C + S_ * w_[:, None]], 1).reshape(-1, 3); nn = unit3(np.stack([M_ - S_ * .5, M_, M_ + S_ * .5], 1).reshape(-1, 3)); j = len(SM) % 6 if col is None else col; uv = np.stack([np.tile((j + np.array([.03, .5, .97])) / NC, m), np.repeat(t * .996 + .002, 3)], 1); f = np.array([z for r in range(m - 1) for k in range(2) for a in [r * 3 + k] for z in ([a, a + 1, a + 3], [a + 1, a + 4, a + 3])]); SM.append((v, nn, uv, f, bone, mirror))
def stream(pts, wid, b0, b1, t0, t1, col, seed=0., m=46, cen=V(0, .80, -.05)):
    """a long band of living shadow along a curve: two crossed ribbons and two thin strands that wind round them. It leaves bone b0 and hands over to b1 between t0 and t1."""
    C = catmull([V(*q) for q in pts], m); t = np.linspace(0, 1, m); T = unit3(np.gradient(C, axis=0)); N_ = C - cen; N_ = unit3(N_ - T * (N_ * T).sum(1, keepdims=True)); S_ = np.cross(N_, T); w = np.interp(t, np.linspace(0, 1, len(wid)), wid)
    for a, k, c_, off in ((.10, 1.55, col, 0.), (1.15, 1.15, 13 - col, .35), (-.95, 1.20, col, -.35), (.4, .62, 13 - col, 1.25)):
        q = a + .5 * np.sin(t * 7 + seed); D = S_ * np.cos(q)[:, None] + N_ * np.sin(q)[:, None]; o = (S_ * np.cos(t * 9 + seed + a)[:, None] + N_ * np.sin(t * 9 + seed + a)[:, None]) * (w * .85 * abs(off))[:, None]; M_ = np.cross(D, T); W_ = w * k; v = np.stack([C + o - D * W_[:, None], C + o + M_ * (W_ * .25)[:, None], C + o + D * W_[:, None]], 1).reshape(-1, 3); nn = unit3(np.stack([M_ - D * .6, M_, M_ + D * .6], 1).reshape(-1, 3)); uv = np.stack([np.tile((c_ + np.array([.03, .5, .97])) / NC, m), np.repeat(t * .996 + .002, 3)], 1); f = np.array([z for r in range(m - 1) for j in range(2) for z_ in [r * 3 + j] for z in ([z_, z_ + 1, z_ + 3], [z_ + 1, z_ + 4, z_ + 3])]); SM.append((v, nn, uv, f, (b0, b1, t0, t1), False))
FN = V(-.10, .10, 1.)  # the wing looks forward, a little closed like an embrace
def twig(P0, ang0, ang1, L_, r, bone, z0=.0, z1=.0, vane=.040, seed=0., side=1):
    n = 9; t = np.linspace(0, 1, n); an = np.radians(ang0 + (ang1 - ang0) * t ** 1.2) + .10 * np.sin(t * 9 + seed); D_ = np.stack([np.cos(an), np.sin(an), z0 + (z1 - z0) * t], 1); C = V(*P0) + np.r_[np.zeros((1, 3)), np.cumsum(unit3(D_)[:-1], 0)] * L_ / (n - 1); branch(C, np.interp(np.linspace(0, 1, 5), t, r * (1 - .80 * t)), bone, True, 20, 8); T = unit3(np.gradient(C, axis=0))
    for i, s_, k in ((3, 1, .26), (5, -1, .22)): d = T[i] * .8 + np.cross(FN, T[i]) * s_ * .7; branch([C[i], C[i] + unit(d) * L_ * k * .5, C[i] + unit(d) * L_ * k + V(0, .012, 0)], [r * .42, r * .28, .0012], bone, True, 9, 6)
    q = np.cross(unit(FN), T[2]) * side
    quill(C[0] - V(0, 0, .022), T[1] - V(0, .06, 0), FN, L_ * .74, vane, 'dusk', bone, -.02, .03, fold=.14, m=8); quill(C[2] - V(0, .004, .026), T[3] - V(0, .10, 0), FN, L_ * .70, vane * .92, 'ash', bone, -.03, .05, fold=.14, m=8)
    e_ = T[-1]; wisp(C[4] - V(0, 0, .012), T[5], FN, L_ * 1.15, vane * 1.15, bone, -.7 + .5 * np.sin(seed * 3), seed); wisp(C[6], T[7], FN + V(.5, 0, 0), L_ * 1.05, vane * .85, bone, 1.5 + .4 * np.sin(seed * 5), seed + 2, tilt=.5); wisp(C[7], T[8] + V(0, -.1, .1), FN, L_ * .70, vane * .55, bone, -1.9, seed + 4, tilt=-.4); return C
for i, (a0, a1, L_, z0, z1) in enumerate(((66, 30, .30, .10, .25), (38, -4, .37, .10, .35), (10, -34, .39, .08, .35), (-18, -58, .39, .05, .30), (-46, -78, .37, .02, .22), (-72, -94, .34, .0, .12))): twig(W + V(.012, .012 - .010 * i, -.006 * i), a0, a1, L_, .029 - .0014 * i, 'wcR', z0, z1, .044, 1.3 * i)
for i, u in enumerate((.86, .52, .18)): p = lerp(E, W, u); twig(p + V(0, -.020, -.022), -80 - 3 * i, -97 - 2 * i, .33 + .01 * i, .015, 'wbR', .0, .06, .046, 7 + 1.7 * i)
for i, u in enumerate((.80, .46)): p = lerp(A, E, u); twig(p + V(0, -.020, -.040), -84 - 3 * i, -96, .32 - .03 * i, .014, 'waR', -.05, .0, .046, 13 + 1.9 * i)
for r, (o, L_, w, pl) in enumerate(((.012, .200, .034, ('ash', 'dusk')), (.028, .140, .029, ('pale', 'ash')))):  # coverts
    for i in range(11): u = (i + .5 * r) / 10.5; p = lerp(A + V(.03, .02, 0), E, u / .55) if u < .55 else lerp(E, W + V(.03, 0, 0), (u - .55) / .45); bn = 'waR' if u < .55 else 'wbR'; quill(p + V(0, -.004 + .010 * r, .020 + o * .6), V(.12 + .35 * u, -1, .10), V(-.1, .25, 1), L_ * rg.uniform(.85, 1.15), w, pl[i % 2], bn, -.08, .04, fold=.16, m=7)
for i in range(10): u = i / 9.5; p = lerp(A + V(.03, .02, 0), E, u / .55) if u < .55 else lerp(E, W + V(.03, 0, 0), (u - .55) / .45); quill(p + V(0, -.002, -.030), V(.12 + .35 * u, -1, -.10), V(-.1, .25, -1), .20 * rg.uniform(.85, 1.15), .036, ('dusk', 'night')[i % 2], 'waR' if u < .55 else 'wbR', -.08, .04, fold=.16, m=7)
grow()
# ============================================================ the power: one stream of shadow bends round the moon, the other pours down over the roots
B('veil0', 'chest', (0, .70, .42)); B('veil1', 'root', (0, .12, .55))
stream([(.70, 1.10, .02), (.86, .92, .14), (.80, .68, .36), (.52, .535, .52), (.14, .515, .50), (-.185, .625, .44), (-.262, .815, .40), (-.165, .985, .37), (.010, 1.015, .355), (.120, .945, .345)], [.050, .080, .092, .088, .072, .056, .044, .034, .022, .008], 'wcR', 'veil0', .08, .34, 6, .4)
stream([(-.70, 1.08, .0), (-.92, .86, .06), (-.88, .56, .18), (-.70, .28, .40), (-.34, .125, .66), (.10, .085, .76), (.52, .095, .66), (.82, .16, .42), (.90, .30, .22)], [.050, .085, .098, .100, .090, .080, .068, .048, .012], 'wcL', 'veil1', .08, .40, 7, 2.1)
for i, (x, z, a) in enumerate(((.62, .30, 60), (.74, -.10, 95), (.55, -.52, 140), (.34, .58, 25), (.88, .10, 80), (.30, -.80, 165))): a = np.radians(a); wisp(V(x, .035, z), V(np.sin(a), .10, np.cos(a)), V(0, 1, .2), .46, .085, 'root', (1.1, -.9)[i % 2], i * 1.7, True, tilt=.9, wave=.6, col=6 + i % 2)
# tongues of smoke that peel off the two streams
for pts, bn_, k_, sd in (([(.84, .80, .24), (.66, .60, .44), (.33, .52, .52), (-.02, .55, .48), (-.225, .70, .42), (-.24, .90, .39)], 'veil0', 11, 0.), ([(-.91, .72, .11), (-.80, .42, .28), (-.52, .20, .55), (-.12, .10, .72), (.32, .09, .72), (.68, .125, .56)], 'veil1', 13, 5.)):
    Q_ = catmull([V(*q) for q in pts], 40); T_ = unit3(np.gradient(Q_, axis=0))
    for i in range(k_): j = int((i + .5) / k_ * 39); o_ = unit(Q_[j] - V(0, .8, -.05)); sg = (-1) ** i; sd_ = np.cross(o_, T_[j]) * sg; wisp(Q_[j] + sd_ * .02, T_[j] + sd_ * .55 + V(0, .10, 0), o_, .30 + .10 * np.sin(i * 2.7 + sd), .050, bn_, sg * (.9 + .5 * np.sin(i * 1.3)), i * 1.7 + sd, False, col=6 + i % 2, tilt=.3 * sg)
# ============================================================ the moths, round the moon and on the hat
def moth(p, u, n, s_, bone, op=.35):
    """s_: length of a fore wing. Broad triangular fore wings, round hind wings, a furry body, two combs."""
    p, n = V(*p), unit(V(*n)); u = unit(V(*u) - n * (V(*u) @ n)); S_ = np.cross(u, n)
    def wing(root_, pts, sg, pal):  # outline as a fan: root, then the edge; lifted along n with the distance
        P2 = [root_] + [p + S_ * sg * a * s_ + u * b_ * s_ + n * (op * abs(a) * s_) for a, b_ in pts]; m = len(pts); cen = (P2[0] * .45 + np.mean(P2[1:], 0) * .55) + n * .02 * s_; v = np.array([P2[0], cen] + P2[1:]); f = np.array([[1, 2 + i, 3 + i] for i in range(m - 1)] + [[1, 0, 2], [1, m + 1, 0]]); g = np.cross(v[f[0, 1]] - v[f[0, 0]], v[f[0, 2]] - v[f[0, 0]]) @ n; f = f if g > 0 else f[:, ::-1]; v2 = np.vstack([v, v - n * .0015]); f2 = np.vstack([f, f[:, ::-1] + len(v)]); sl = np.tile(np.r_[0, .5, np.full(m, .999)], 2); K.parts.append(((v2, f2, np.c_[sl + 2 * K.T(pal), sl * 0]), 8, bone, False))
    for sg in (1, -1):
        wing(p - u * .05 * s_ - n * .02 * s_, [(.20, .05), (.55, -.12), (.72, -.40), (.62, -.68), (.40, -.78), (.16, -.62), (.03, -.30)], sg, 'moth2'); wing(p + u * .12 * s_, [(.04, .30), (.35, .50), (.75, .66), (1.06, .66), (1.02, .40), (.86, .14), (.55, .0), (.20, -.06)], sg, 'moth')
        K.hard2([p + u * .46 * s_, p + u * .74 * s_ + S_ * sg * .16 * s_, p + u * .90 * s_ + S_ * sg * .42 * s_], [.03 * s_, .04 * s_, .008 * s_], 'mbody', bone, mirror=False, n=7, seg=5)
    K.hard2([p - u * .62 * s_, p - u * .2 * s_, p + u * .16 * s_, p + u * .50 * s_], [.03 * s_, .13 * s_, .16 * s_, .09 * s_], 'mbody', bone, mirror=False, n=10, seg=8)
for i in range(4): a = 6.283 * i / 4 + .75; r = .116 + .008 * np.sin(i * 2.6); d = V(np.cos(a), np.sin(a) * 1.12, 0); moth(OC + d * r + V(0, 0, .055 + .012 * np.cos(i * 1.9)), V(-np.sin(a), np.cos(a), 0) + d * .25, V(0, 0, 1) + d * .25, (.040, .033, .043, .035)[i], 'ring0', .55)
moth(HP + HU * .056 + HX * -.006 + HZ * .064, HU + HX * .5, HZ + HU * .35, .042, 'hat', .20)
# ============================================================ painting
def woodmap(P):
    """grain that runs along the roots and arms, and down the trunk"""
    A_ = np.c_[np.abs(P[:, 0]), P[:, 1:]]; d, j = KR.query(A_, workers=2); w = smooth(2.1, 1.3, d / RRa[j]); T = RTa[j]; A1 = unit3(np.cross(T, V(.3, .2, 1))); A2 = np.cross(T, A1); o = A_ - RCa[j]; ph = np.arctan2((o * A2).sum(1), (o * A1).sum(1)); u = RSa[j] + (o * T).sum(1); k = RID[j] * 3.7; q = np.c_[np.cos(ph) * 1.5 + k, np.sin(ph) * 1.5, u * 3.0]; q2 = np.c_[np.cos(ph) * 3.6 + k, np.sin(ph) * 3.6, u * 6.0]
    g1 = np.abs(noise3(np.where(w[:, None] > .5, q, P * V(1, .16, 1) * 13 + 3), 1., 3) - .5) * 2; g2 = np.abs(noise3(np.where(w[:, None] > .5, q2, P * V(1, .22, 1) * 30 + 9), 1., 2) - .5) * 2; bl = noise3(P * V(1, .5, 1) + 1, 3.4, 3); return smooth(.17, .03, g1), smooth(.16, .03, g2), bl, w
def flowlight(P):
    """how much of the moon is in the bark here: strong at the lips of the hollow, running down the roots, gone at their ends"""
    A_ = np.c_[np.abs(P[:, 0]), P[:, 1:]]; r = np.hypot(A_[:, 0] / .20, (P[:, 1] - .80) / .34); fr = np.exp(-(np.maximum(r - .85, 0) / .60) ** 1.5) * smooth(-.30, .05, P[:, 2]); bk = np.exp(-(P[:, 0] / .10) ** 2) * smooth(.45, .62, P[:, 1]) * smooth(1.15, 1.0, P[:, 1]) * smooth(-.05, -.15, P[:, 2]); dn = smooth(.62, .40, P[:, 1]) * np.exp(-np.maximum(np.hypot(P[:, 0], P[:, 2]) - .22, 0) / .16) * .62; return np.clip(np.maximum(np.maximum(fr, bk), dn), 0, 1) * (1 - inarch(P))
def inarch(P): return smooth(.46, .40, P[:, 1]) * smooth(.21, .15, np.abs(P[:, 0])) * smooth(-.22, -.10, P[:, 2])
def lit(P, N):
    d = OC - P; r = np.linalg.norm(d, axis=1); return np.clip((N * d).sum(1) / (r + 1e-9) * .75 + .25, 0, 1) * np.clip(.0105 / (r * r), 0, 1.2) * (r < .45)
def barkmap(P): a, a2, bl, _ = woodmap(P); return a, a2, bl
def hard(k, P, sv, N, ed):
    c, hm, r, e_ = Beast._hard(K, k, P, sv, N, ed); i = np.floor(sv / 2 + 1e-4).astype(int); t = sv - 2 * i; x = K.sidev; z = np.isin(i, list(WOODY))
    if z.any():
        P_, t_, x_ = P[z], t[z], x[z]; a, a2, bl = barkmap(P_); q = c[z] * (.80 + .45 * bl)[:, None]; shaft = np.exp(-(x_ / .16) ** 2) * smooth(.95, .55, t_) * smooth(.0, .2, t_); barb = np.sin(t_ * 66 - x_ * 26 + 2.2 * bl) * smooth(.05, .25, x_) * smooth(.0, .15, t_); q = q * (1 + .12 * barb)[:, None]; fc = i[z] == K.pi['face']; F_ = flowlight(P_) * ~fc
        q = mix(q, X('#0b0920'), a * .75); q = mix(q, X('#15133a'), a2 * .45); q = q * (.36 + .72 * smooth(.18, .72, t_))[:, None]; rim_ = np.maximum(smooth(.90, .99, t_), .8 * smooth(.84, .98, x_) * smooth(.40, .8, t_)); q = mix(q, X('#c3ccff'), rim_ * np.where(fc, .35, .60)); s_ = shaft * smooth(.30, .75, F_) * .6; q = mix(q, GLO, s_); ll = np.maximum(a * smooth(.45, .95, F_) * .8, s_); q = mix(q, GLO, a * smooth(.45, .95, F_) * .8); c[z] = q; e_[z] = GLO * (ll * .9)[:, None]; hm[z] = hm[z] + .0008 * barb - .0030 * a - .0014 * a2
    z = np.isin(i, [K.pi[q] for q in ('snag', 'snagd', 'heartw', 'branch')])
    if z.any():
        P_, t_, x_ = P[z], t[z], x[z]; k_ = P_[:, 0] * 5 + P_[:, 2] * 5; q = c[z]; br = i[z] == K.pi['branch']; hw = i[z] == K.pi['heartw']; u_ = np.where(br, N[z][:, 0] * .8 + N[z][:, 1] * .6 + k_, x_ * 5); g1 = np.abs(noise3(np.c_[u_, t_ * 1.5, k_ * ~br], 1.3, 2) - .5) * 2; g2 = np.abs(noise3(np.c_[u_ * 3, t_ * 2.4, k_ * 2], 1.3, 2) - .5) * 2; pl = noise3(np.c_[u_ * 1.4, t_ * 6, k_], 1.2, 2); q = q * (.72 + .62 * pl)[:, None]; dk = np.where(hw, .4, 1.); q = mix(q, X('#0a081c'), smooth(.20, .04, g1) * .88 * dk); q = mix(q, X('#17143a'), smooth(.18, .04, g2) * .55 * dk); e2 = np.where(br, smooth(.35, .95, N[z][:, 1]) * .55, np.maximum(smooth(.90, 1., x_), smooth(.10, .0, x_)) * .75); q = mix(q, X('#c3ccff'), e2 * .62); q = mix(q, X('#e4e8ff'), smooth(.88, .99, t_) * .45); c[z] = q; hm[z] = -.0035 * smooth(.22, .04, g1) - .0014 * smooth(.2, .04, g2)
    z = i == K.pi['lid']
    if z.any(): a, a2, bl = barkmap(P[z]); L2 = .5 + .5 * np.sin(t[z] * 46 + 2.5 * bl + 2 * np.sin(x[z] * 9)); q = mix(X('#3d3e80'), X('#7f87cf'), bl) * (.74 + .34 * L2)[:, None]; q = mix(q, X('#15133a'), a * .7); q = mix(q, X('#0a0820'), smooth(.80, .97, t[z]) * .9); c[z] = q; hm[z] += .0010 * L2 - .0025 * a
    z = np.isin(i, [K.pi[q] for q in ('felt', 'feltin')])
    if z.any(): n1, n2 = noise3(P[z], 9., 3), noise3(P[z], 90., 2); c[z] = c[z] * (.62 + .50 * n1 + .28 * n2)[:, None]; c[z] = mix(c[z], X('#b9aac8'), smooth(.02, .0, np.abs(t[z] - .06)) * .30)
    z = ~np.isin(i, [K.pi['moth'], K.pi['moth2'], K.pi['mbody']]); l = lit(P[z], N[z]); e_[z] += PALE * (l * .10)[:, None] + c[z] * PALE * (l * .8)[:, None]; return c, hm, r, e_
K._hard = hard
def m_wood(A_, N, q, P):
    a, a2, bl, w = woodmap(P); c = ramp(['#141230', '#232150', '#3d3e7c'], np.clip(.10 + .75 * bl + .30 * w * smooth(-.1, .8, N[:, 1]), 0, 1)); c = mix(c, X('#0c0a22'), a * .85); c = mix(c, X('#17153a'), a2 * .5); c = mix(c, X('#aab4f4'), smooth(.35, 1., N[:, 1]) * .28 * w * (1 - a)); return np.ones(len(P)), c, 0.
def m_leak(A_, N, q, P): a, a2, bl, w = woodmap(P); F_ = flowlight(P); io = smooth(-.25, .55, ((OC - P) * N).sum(1) / np.linalg.norm(OC - P, axis=1)); fw = smooth(.02, .08, P[:, 2]) * w * smooth(.36, .56, P[:, 1]); m = np.maximum(a * smooth(.10, .55, F_) * lerp(1, io, fw), .55 * smooth(.30, .95, F_) * (1 - w) * smooth(-.02, .02, field(BODY, P) + .012)); return m, mix(np.tile(X('#6a52f0'), (len(P), 1)), GLO2, smooth(.6, 1., F_) * a * .55), .8
def m_hollow(A_, N, q, P):
    f = field(BODY, P); m = smooth(-.016, -.040, f) * (P[:, 1] > .42) * (P[:, 1] < 1.2); r = np.hypot(P[:, 0], P[:, 1] - OC[1]); an = np.arctan2(P[:, 0], P[:, 1] - OC[1]); rg_ = .5 + .5 * np.cos(r * 210 + 3 * noise3(P, 9., 2) + 1.2 * np.sin(an * 3)); k = np.exp(-(np.maximum(r - .05, 0) / .125) ** 2); return m, ramp(['#141038', '#3b2fa6', '#7a68f0', '#b9aeff'], np.clip(k * (.72 + .28 * rg_) * (.55 + .45 * smooth(.10, -.08, P[:, 2])), 0, 1)), .55
def m_moonlit(A_, N, q, P): l = lit(P, N) * (field(BODY, P) > -.03); return np.clip(l, 0, .75), '#d9d2ff', .28
lipline = lambda A_, N, q, P: (smooth(.0100, .0055, np.abs(P[:, 1] - K.my(P) - .003 * H * np.sin(P[:, 0] * 31 + .8) * smooth(.10, .30, np.abs(q[:, 0]))) / H) * smooth(-.10, -.04, q[:, 2]) * smooth(-.4, .0, N[:, 2] + .5 * np.abs(N[:, 0])), '#08061a', 0.)
socket = lambda A_, N, q, P: (smooth(ER * 1.42, ER * 1.05, np.linalg.norm(A_ - EC, axis=1)) * .9, '#0d0b26', 0.)
shade_ = lambda A_, N, q, P: (smooth(.40, .20, P[:, 1]) * smooth(.24, .10, A_[:, 0]) * smooth(-.25, .0, P[:, 2]) * smooth(.12, .04, P[:, 2]) * .8, '#0a081c', 0.)
feet = lambda A_, N, q, P: (smooth(.15, .07, P[:, 1]) * smooth(.20, .17, A_[:, 0]) * (P[:, 2] > .02) * .75, '#7d86c8', 0.)
K.coat('#1b193f', '#1b193f', '#1b193f', 'fur', .030, .8, tone=.25, gap=.45, mouthc='#0a081c', rough=.8, marks=[m_wood, m_leak, m_hollow, m_moonlit, shade_, feet, socket, lipline], sizef=lambda q: np.where(np.linalg.norm((q - K.hc) / H, axis=1) < .40, .012, .028))
# ============================================================ parts with their own material: the moon (light) and the smoke (see-through)
def moon(bn, bi, one, S):
    n_, m = 26, 44; la, lo = np.linspace(-np.pi / 2, np.pi / 2, n_), np.linspace(0, 2 * np.pi, m + 1); d = np.stack([np.outer(np.cos(la), np.sin(lo)), np.outer(np.sin(la), np.ones(m + 1)), np.outer(np.cos(la), np.cos(lo))], 2).reshape(-1, 3); uv = np.stack([np.tile((lo / 6.2832 + .5) % 1.0000001, n_), np.repeat(1 - (la / np.pi + .5), m + 1)], 1); uv[:, 0] = np.tile(np.linspace(0, 1, m + 1), n_); f = np.array([z for i in range(n_ - 1) for j in range(m) for z in ([i * (m + 1) + j, i * (m + 1) + j + 1, (i + 1) * (m + 1) + j], [i * (m + 1) + j + 1, (i + 1) * (m + 1) + j + 1, (i + 1) * (m + 1) + j])])
    y, x = np.mgrid[0:256, 0:512]; la_, lo_ = (.5 - (y + .5) / 256) * np.pi, (x + .5) / 512 * 2 * np.pi; D_ = np.stack([np.cos(la_) * np.sin(lo_), np.sin(la_), np.cos(la_) * np.cos(lo_)], -1).reshape(-1, 3); mar = smooth(.48, .60, noise3(D_ + 5.3, 1.5, 3)); fine = noise3(D_ + 9, 7., 3) - .5; c = mix(np.tile(PALE, (len(D_), 1)), X('#cda55e'), mar * .85)
    for (a, b_, z), r_ in (((.45, .35, .82), .20), ((-.35, -.45, .82), .16), ((.75, -.25, .60), .15), ((-.62, .42, .66), .13), ((.10, -.80, .58), .12), ((.92, .30, .1), .17), ((-.9, -.1, .3), .14), ((.05, .12, .98), .09), ((.2, .7, -.6), .2), ((-.5, -.2, -.8), .22)): q = np.linalg.norm(D_ - unit(V(a, b_, z)), axis=1) / r_; c = mix(c, X('#cfa964'), smooth(.95, .70, q) * .5); c = mix(c, X('#fffdf4'), smooth(.16, .0, np.abs(q - 1.02)) * .6)
    c = (c * (1 + .25 * fine)[:, None]).reshape(256, 512, 3); im = lambda a: Image.fromarray((srgb(a.clip(0, 1)) * 255 + .5).astype(np.uint8)); return dict(name='moon', v=d * MR + OC, n=d, uv=uv, f=f, w=one(len(d), 'orb'), color=im(c), emit=im(c * .40), rough=.9)
def smoke(bn, bi, one, S):
    pr = lambda q: q[:-1] + 'L' if q[-1] == 'R' and q[:-1] + 'L' in bi else q; v, n, uv, f, w, gr, o = [], [], [], [], [], [], 0
    for a, b_, c_, d, q, m in SM:
        for k in range(2 if m else 1): e_ = V(-1, 1, 1) if k else 1.; gr.append((sum(len(z) for z in f), sum(len(z) for z in f) + len(d))); v.append(a * e_); n.append(b_ * e_); uv.append(c_); f.append((d[:, ::-1] if k else d) + o); w.append(one(len(a), pr(q) if k else q) if isinstance(q, str) else (lambda g: one(len(a), q[0]) * (1 - g) + one(len(a), q[1]) * g)(smooth(q[2], q[3], c_[:, 1])[:, None].astype(np.float32))); o += len(a)
    cw = S // 4; Wd = cw * NC; y, x = np.mgrid[0:S, 0:Wd]; j = x // cw; u = (x % cw + .5) / cw * 2 - 1; t = (y + .5) / S; P3 = np.stack([u * 1.4 + j * 7.1 + .5 * np.sin(t * 6 + j), t * 3.2, j * 3.3 + t * .6], -1).reshape(-1, 3); n1 = noise3(P3, 1.3, 4).reshape(S, Wd); n2 = noise3(np.stack([u * 5 + j * 5.3 + .9 * np.sin(t * 7 + j * 2), t * 2.4, j * 1.7 + 0 * t], -1).reshape(-1, 3), 1., 3).reshape(S, Wd)
    ed = smooth(1.0, .45, np.abs(u + .35 * (n1 - .5))); a = ed * smooth(.0, .10, t) * smooth(1.02, .45, t + .30 * (n1 - .5)); a = a * (1 - smooth(.25, .85, t) * smooth(.62, .38, n2) * .95); a = np.clip(a * .92, 0, 1); a[:, :] *= (np.abs(u) < .97); c = ramp(['#15123a', '#2a2566', '#5548b4', '#9a8cf5', '#cfc8ff'], np.clip(t * 1.05 + .5 * (n2 - .5), 0, 1).ravel()).reshape(S, Wd, 3); em = c * (.06 + .42 * smooth(.3, 1., t))[..., None]
    dk = j >= 6; P4 = np.stack([u * 1.1 + j * 7.1 + .7 * np.sin(t * 13 + j), t * 8., j * 3.3 + 0 * t], -1).reshape(-1, 3); n3_ = noise3(P4, 1., 4).reshape(S, Wd); n4 = noise3(np.stack([u * 4 + j * 5.3 + 1.2 * np.sin(t * 15 + j * 2), t * 7., j * 1.7 + 0 * t], -1).reshape(-1, 3), 1., 3).reshape(S, Wd); e2 = smooth(.98, .22, np.abs(u) + 1.05 * (n3_ - .5)); a2 = e2 * smooth(.0, .05, t) * smooth(1.0, .80, t) * (1 - .80 * smooth(.60, .40, n4) * smooth(.10, .7, np.abs(u) + .3 * t)) * (np.abs(u) < .97); a = np.where(dk, np.clip(a2 * .97, 0, 1), a); lt = np.clip(.60 * smooth(.30, 1.1, np.abs(u) + 1.1 * (n4 - .5)) + .55 * smooth(.62, .95, t) * (j == 6), 0, 1); c2 = ramp(['#04030c', '#0a0822', '#221a62', '#6e5ce0', '#c3b8ff'], lt.ravel()).reshape(S, Wd, 3); c = np.where(dk[..., None], c2, c); em = np.where(dk[..., None], c2 * (.45 * smooth(.35, 1., lt))[..., None], em)
    im = lambda q: Image.fromarray((srgb(q.clip(0, 1)) * 255 + .5).astype(np.uint8)); return dict(name='smoke', v=np.vstack(v), n=np.vstack(n), uv=np.vstack(uv), f=np.vstack(f), w=np.vstack(w), color=Image.fromarray(np.dstack([np.asarray(im(c)), (a * 255 + .5).astype(np.uint8)]), 'RGBA'), emit=im(em), rough=.95, double=True, blend=True, groups=gr)
def treeshade(bn, bi, one, S):
    """its shadow on the ground, for the picture (bone perch): a whole old tree, and the moon hangs in its branches"""
    r = np.random.default_rng(5); seg = []
    def grow_(x, y, a, L_, w, d):
        n = 5; ps = [(x, y)]
        for i in range(n): a += r.normal(0, .13); x, y = x + np.sin(a) * L_ / n, y + np.cos(a) * L_ / n; ps.append((x, y))
        for i in range(n): seg.append((*ps[i], *ps[i + 1], w * (1 - .38 * i / n), w * (1 - .38 * (i + 1) / n)))
        if d < 6:
            for q in ((-1, 1) if d else (-1, 1, .15)): grow_(*ps[-1], a + q * r.uniform(.30, .62), L_ * r.uniform(.66, .84), w * .60, d + 1)
            if d in (1, 2, 3): k = r.integers(2, 4); grow_(*ps[k], a + r.choice([-1, 1]) * r.uniform(.7, 1.0), L_ * .55, w * .42, d + 2)
    grow_(0., .02, .0, .34, .085, 0); Z = 512; gy, gx = np.mgrid[0:Z, 0:Z]; X_, Y_ = (gx + .5) / Z * 2.4 - 1.2, (gy + .5) / Z * 1.55 - .10; a = np.zeros((Z, Z))
    for x0, y0, x1, y1, w0, w1 in seg:
        pad = .06 + w0; i0, i1 = np.searchsorted(X_[0], [min(x0, x1) - pad, max(x0, x1) + pad]); j0, j1 = np.searchsorted(Y_[:, 0], [min(y0, y1) - pad, max(y0, y1) + pad])
        if i1 - i0 < 2 or j1 - j0 < 2: continue
        A_, B_ = X_[j0:j1, i0:i1], Y_[j0:j1, i0:i1]; dx, dy = x1 - x0, y1 - y0; t = np.clip(((A_ - x0) * dx + (B_ - y0) * dy) / (dx * dx + dy * dy), 0, 1); d_ = np.hypot(A_ - x0 - t * dx, B_ - y0 - t * dy) - (w0 + (w1 - w0) * t); so = .006 + .016 * np.clip(B_, 0, 1.4); a[j0:j1, i0:i1] = np.maximum(a[j0:j1, i0:i1], smooth(so, -so * .6, d_))
    a = np.maximum(a, smooth(.30, .10, np.hypot(X_, (Y_ - .02) * 1.3))); a *= smooth(1.45, 1.05, Y_) * smooth(1.2, 1.0, np.abs(X_)); dm = np.hypot(X_ + .60, Y_ - .60); mo = smooth(.150, .135, dm); hl = np.exp(-(np.maximum(dm - .11, 0) / .10) ** 2) * .55; c = np.ones((Z, Z, 3)) * X('#0a0824'); c = mix(c, X('#8f86ff'), hl * (1 - a)); c = mix(c, X('#fff0c4'), mo); al = np.maximum(np.maximum(a * .90, hl * .60), mo * .92); em = X('#fff0c4') * (mo * .55)[..., None] + X('#8f86ff') * (hl * .15 * (1 - a))[..., None]
    u_ = unit(V(-.42, 0, -1.)); s_ = V(-u_[2], 0, u_[0]); nx, ny = 5, 5; v, uv = [], []
    for i in range(ny):
        for k in range(nx): p, q = k / (nx - 1), i / (ny - 1); v.append(V(.0, .006, -.02) + s_ * (p * 2.4 - 1.2) * 1.18 + u_ * (q * 1.55 - .10) * 1.55); uv.append((p, q))
    f = np.array([z for i in range(ny - 1) for k in range(nx - 1) for z in ([i * nx + k, (i + 1) * nx + k, i * nx + k + 1], [i * nx + k + 1, (i + 1) * nx + k, (i + 1) * nx + k + 1])]); v = np.array(v); f = f if np.cross(v[f[0, 1]] - v[f[0, 0]], v[f[0, 2]] - v[f[0, 0]])[1] > 0 else f[:, ::-1]
    im = lambda q: Image.fromarray((srgb(q.clip(0, 1)) * 255 + .5).astype(np.uint8)); return dict(name='treeshade', v=v, n=np.tile(V(0, 1., 0), (len(v), 1)), uv=np.array(uv), f=f, w=one(len(v), 'perch'), color=Image.fromarray(np.dstack([np.asarray(im(c)), (al.clip(0, 1) * 255 + .5).astype(np.uint8)]), 'RGBA'), emit=im(em), rough=1., double=True, blend=True, groups=[(0, len(f))])
B('perch', 'root', (0, 0, -.02))
K.extra = [treeshade, moon, smoke]; _wg = kit.write_glb
def write_glb(path, bones, parts, quality=90):
    bn = [q[0] for q in bones]; bi = {q: i for i, q in enumerate(bn)}; one = lambda m, q: np.tile(np.eye(len(bn), dtype=np.float32)[bi[q]], (m, 1)); _wg(path, bones, parts + [g(bn, bi, one, 512) for g in K.extra], quality); d = open(path, 'rb').read(); l = struct.unpack('<I', d[12:16])[0]; j = json.loads(d[20:20 + l])
    for m in j['materials']:
        if m['name'] in ('smoke', 'treeshade'): m['alphaMode'] = 'BLEND'; m.pop('alphaCutoff', None)
    j = json.dumps(j).encode(); j += b' ' * (-len(j) % 4); r = d[20 + l:]; open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 20 + len(j) + len(r)) + struct.pack('<II', len(j), 0x4E4F534A) + j + r)
kit.write_glb = write_glb
# ============================================================ pose: very still, one wing a little more open than the other, as if it were a branch and the wind had moved it
K.pose = dict(hips=[-.01, 0, .02], spine=[0, .02, .01], chest=[0, .04, -.02], neck=[0, .10, -.02], head=[.05, .24, -.02], waR=[0, -.14, .10], wbR=[0, -.10, .02], waL=[0, .20, .06], wbL=[0, .12, -.02], hat=[0, 0, .05], skb0L=[0, .12, 0], skc0R=[0, -.10, 0], tail1=[0, .30, 0], tail0=[0, .10, 0])
# ============================================================ magic for the game: the smoke of the wings flows and lets go of small wisps; its steps leave moonlight
from wonder import wonder
_sm = cKDTree(np.abs(np.vstack([q[0] for q in SM])) * V(1, 0, 0) + np.vstack([q[0] for q in SM]) * V(0, 1, 1)); _st = np.concatenate([q[2][:, 1] for q in SM])
def smk_(a, b_, k=1.):
    def f(A_, N, q, P): d, i = _sm.query(A_); return k * (d < .004) * smooth(a, b_, _st[i]), '#000000', 0.
    return f
wonder(K, shed=[smk_(.45, .8)], into='smoke', flow=[smk_(.1, .9, .8)], trace='light')
if __name__ == '__main__': K.save(tris=46000)
