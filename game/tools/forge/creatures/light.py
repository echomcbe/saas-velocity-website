"""LIGHT. THE DAWN GLASS. A celestial manta whale made of sunrise.
light.py out.glb [tex]"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import beastlib as L; from beastlib import *
name = 'light'; out, tex = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 2048
K = L.init(name); X = hexc
GLOW = '#2c4f9a'  # backdrop light: deep twilight blue
PEARL, DOVE, SHADE, CREAM = X('#bcc6e0'), X('#7c9ee0'), X('#5f7ccc'), X('#ffe6a6')
GOLD, AMBER, WARM = X('#e0a018'), X('#ffac16'), X('#ffc840')
WHITE, PALE, SUN, ROSE, SKY, DEEP = X('#fffdf6'), X('#ffe27c'), X('#ffb414'), X('#ff5a86'), X('#46a6ff'), X('#3a74f0')
EYE = dict(shape='bar', size=.46, tall=.17, iris=.99, glow=1.25, shine=.9, white='#160a06', ring='#4a2200', top='#f09000', low='#ffe870', pupil='#1c0c02')
Y0 = 1.75

# ================= trunk: a long smooth whale
SB = [V(0, Y0, .45), V(0, Y0, -.10), V(0, Y0 + .01, -.72), V(0, Y0 + .04, -1.45), V(0, Y0 + .03, -2.30), V(0, Y0, -3.25), V(0, Y0 + .04, -4.30)]
NC = [SB[0], V(0, Y0 + .02, .78), V(0, Y0 + .02, 1.02), V(0, Y0 + .03, 1.22)]
floaty(SB, NC, [.50, .42, .28, .15, .085, .052, .036], [.50, .46, .42, .37], .40)
b = K.b
b.ell('chest', [0, Y0 - .02, .42], [.56, .39, .74], .20)
b.ell('chest', [0, Y0 - .15, .82], [.39, .28, .60], .16)
b.ell('spine', [0, Y0 + .02, -.30], [.36, .28, .72], .20)
def wx(x): return np.where(np.asarray(x) < .6, x, .6 + (np.asarray(x) - .6) * 1.45)
def fy(x): x = np.abs(np.asarray(x, float)); return Y0 + .02 + .80 * np.clip((x - .4) / 3.6, 0, 1) ** 1.35
wingb(V(.40, Y0 + .02, .12), V(1.50, fy(1.5), .05), V(2.80, fy(2.8), -.35))
F = lambda x, z, dy=0.: V(x, fy(x) + dy, z)
# one flowing wing: the body swells outward into the fins with no joint
b.ell('waR', [.50, Y0 + .02, -.06], [.60, .095, 1.05], .34)
b.ell('chest', [.34, Y0 + .0, .50], [.50, .17, .72], .28, rot(0, 16, 0))
b.ell('spine', [.20, Y0, -.90], [.30, .085, .70], .24, rot(0, -12, 0))
for bn, a, c_, ra, rb in (('chest', (.30, 1.02), (.85, .86), .16, .095), ('waR', (.85, .86), (1.45, .64), .095, .050), ('wbR', (1.45, .64), (2.00, .34), .050, .022)):
    b.cap(bn, F(*a), F(*c_), ra, rb, .20)

# ================= head: gently domed, smooth, old and kind
K.H, K.hc = 1.0, V(0, Y0 + .05, 1.52); hc = K.hc; h = K.h
def E_(bn, c, r, k): b.ell(bn, hc + (c - hc) * HS, np.array(r) * HS, k * HS)
HS = 1.45
hs = lambda x, y, z: hc + V(x, y, z) * HS
b.bone('head', 'neck', hs(0, -.05, -.22)); b.bone('jaw', 'head', hs(0, -.10, -.10))
def lip(z): z = np.asarray(z) / HS; return HS * (-.075 + .075 * np.clip((.36 - z) / .48, 0, 1) ** 1.6 + .014 * np.clip((z - .45) / .3, 0, 1))   # the corners turn gently up
K.my = lambda P: hc[1] + lip(P[:, 2] - hc[2])
E_('head', h(0, .050, -.04), [.40, .27, .42], .14)
E_('head', h(0, .095, .12), [.31, .23, .32], .16)                          # the dome
E_('head', h(0, .020, .34), [.37, .165, .42], .14)
E_('head', h(0, -.005, .58), [.27, .105, .22], .10)
for a_, c_, ra, rb in (((.09, .195, .47), (.27, .200, .29), .028, .055), ((.27, .200, .29), (.39, .140, .03), .055, .045), ((.39, .140, .03), (.41, .075, -.22), .045, .025)):
    b.cap('head', hs(*a_), hs(*c_), ra * HS, rb * HS, .09)
E_('head', h(.25, .01, .02), [.17, .13, .27], .12)
E_('jaw', h(0, -.160, .10), [.355, .140, .47], .09); E_('jaw', h(0, -.145, .43), [.295, .100, .31], .09); E_('jaw', h(0, -.118, .65), [.13, .066, .12], .06)
for z in np.linspace(-.02, .80, 17):
    w_ = .48 * np.sqrt(max(.02, 1 - ((z - .05) / .80) ** 2))
    b.cut('jaw', hc + V(0, lip(z * HS), z * HS), [w_ * HS, .0065, .055], .010)
def side(z, y, o_=0.):
    p, n = K.on(V(0, hc[1] + y, hc[2] + z), V(1, 0, 0)); return p + n * o_
for dy, bn, r_ in ((.024, 'head', .020), (-.024, 'jaw', .018)):
    pts = [side(z * HS, lip(z * HS) + dy, -.012) for z in (.0, .12, .26, .40, .52, .62)]
    for i in range(5): b.cap(bn, pts[i], pts[i + 1], r_, r_, .034)
K.eye(at=(.34, .066, .32), look=(.60, .08, .79), size=.130, upper=33, lower=36, tilt=3, fwd=.25, bulge=.72)
ec, ER, er = K.ec, K.eR, K.er
def lidp(a, el, r_=1.04): d = ER[:, 2] * np.cos(el) + ER[:, 1] * np.sin(el); return ec + er * r_ * (d * np.cos(a) + ER[:, 0] * np.sin(a))
LIDS = []
for el, r_, rad, k_ in ((.42, 1.05, .024, .018), (.78, 1.20, .018, .016), (-.55, 1.10, .015, .016), (-.95, 1.32, .011, .012), (1.15, 1.38, .013, .014)):
    A_ = np.linspace(-1.15, 1.15, 9); P_ = [lidp(a, el * (1 - .35 * (a / 1.2) ** 2), r_) for a in A_]
    for i in range(8): b.cap('head', P_[i], P_[i + 1], rad, rad, k_)
    LIDS.append(np.array([lidp(a, el * (1 - .35 * (a / 1.2) ** 2), r_ + rad / er * .8) for a in np.linspace(-1.2, 1.2, 40)]))

# throat folds
def around(z, a, o=0.):
    p, n = K.on(V(0, Y0 - .03, z), V(np.sin(a), -np.cos(a), 0), 1.2); return p + n * o
PZ = np.linspace(2.15, -.55, 16)
for a in (.0, .34, .68):
    R_ = [around(z, a, -.013) for z in PZ]
    for i in range(len(R_) - 1):
        bn = 'jaw' if PZ[i] > 1.45 else 'neck' if PZ[i] > .9 else 'chest' if PZ[i] > .05 else 'spine'; tp = .3 + .7 * np.sin(np.pi * np.clip((i + 1) / 16, 0, 1))
        b.cap(bn, R_[i], R_[i + 1], .022 * tp, .022 * tp, .022)
GROOVE = [catmull([around(z, a, .002) for z in PZ[:-1]], 220) for a in (.17, .51)]

def blade(pts, wid, bone, mat=8, flat=.16, up=(0, 1, 0), mirror=True, n=36, seg=14): fin([V(*p) for p in pts], wid, bone, mat, flat, up, mirror, n, seg)

# ================= the wing: one sheet of sunlight
LE = [(float(wx(x)), z) for x, z in ((.30, 1.08), (.82, 1.02), (1.45, .82), (2.10, .42), (2.65, -.22), (3.00, -1.05))]
TE = [(float(wx(x)), z) for x, z in ((.20, -1.95), (.68, -1.62), (1.28, -1.52), (1.92, -1.44), (2.52, -1.34), (3.00, -1.05))]
def edge(E, s): C = catmull([V(x, 0, z) for x, z in E], 201); i = np.asarray(s) * 200; return np.stack([np.interp(i, np.arange(201), C[:, 0]), np.interp(i, np.arange(201), C[:, 2])], -1)
NS = 30; ST = np.linspace(0, 1, NS); LP = edge(LE, ST); TP = edge(TE, ST)
points = np.maximum(0, np.cos((ST * 6.5 - .5) * 2 * np.pi)) ** 2 * np.sin(np.pi * np.clip(ST * 1.04, 0, 1)) ** .5
TP = TP + np.c_[points * .02, -points * .13]
def bone_of(x): return 'wa' if x < 1.50 else 'wb' if x < 2.80 else 'wc'
curves = [[V(x, fy(x), z) for x, z in (lerp(l_, t_, k) for k in np.linspace(0, 1, 11))] for l_, t_ in zip(LP, TP)]
K.sheet(curves, [bone_of(c[0][0]) + 'R' for c in curves], 0, .0, 0, 40, 2, end=1.)
LEd = edge(LE, np.linspace(0, 1, 600)); TEd = np.array([np.interp(np.linspace(0, 1, 800), ST, TP[:, i]) for i in (0, 1)]).T
TREE_L, TREE_T = cKDTree(LEd), cKDTree(TEd)
FOC = V(.10, 1.00)
def ray_angle(x, z):
    dx, dz = x - FOC[0], FOC[1] - z; r = np.hypot(dx, dz); return r, np.arctan2(dz, dx) - .055 * r ** 1.5
def ray_xy(r, th): a = th + .055 * r ** 1.5; return FOC[0] + r * np.cos(a), FOC[1] - r * np.sin(a)

def tube(x, z, rad, mat, lift=0.):
    """A raised line on the wing, split where the wing bones change."""
    bn = [bone_of(v) for v in x]; i = 0; rad = np.broadcast_to(rad, np.shape(x))
    while i < len(x) - 1:
        j = i + 1
        while j < len(x) - 1 and bn[j] == bn[i]: j += 1
        m = max(4, (j - i) // 5); idx = np.linspace(i, j, m).round().astype(int)
        K.hard(np.c_[x[idx], fy(x[idx]) + lift, z[idx]], rad[idx] if m > 2 else [rad[i], rad[j]], mat, bn[i] + 'R', True, n=max(8, (j - i) // 4), seg=8, up=(0, 1, 0)); i = j
# fine gold veins: five beams fanning out from the shoulder
for th, a0, w in ((.16, .95, .010), (.40, .90, .011), (.66, .85, .010), (.98, .85, .009), (1.34, .80, .008)):
    r = np.linspace(a0, 5.0, 260); x, z = ray_xy(r, th); ins = poly(x, z, np.vstack([LP, TP[::-1]])) < -.03
    n_ = np.argmin(ins) if not ins.all() else len(ins)
    if n_ > 8: tube(x[:n_], z[:n_], np.linspace(w, .003, n_), 4)
# leading edge: a rounded bar of white light, ending in a fine curl; a gold thread on the trailing edge
S_ = np.linspace(.22, 1, 120); P_ = edge(LE, S_); tube(P_[:, 0], P_[:, 1], np.interp(S_, [.22, .5, .75, 1], [.030, .046, .036, .024]), 3, .0)
i0 = np.argmax(TEd[:, 0] > .70); tube(TEd[i0:, 0], TEd[i0:, 1], np.linspace(.011, .006, len(TEd) - i0), 4)
curl_ = [(x + float(wx(3.0)) - 3.0, z - .10) for x, z in ((3.00, -.95), (3.16, -1.30), (3.15, -1.66), (2.96, -1.86), (2.74, -1.80), (2.72, -1.60), (2.85, -1.55))]
fin([V(x, fy(wx(3.0)) + d_, z) for (x, z), d_ in zip(curl_, (0, .05, .11, .17, .21, .21, .19))], [.022, .034, .028, .019, .012, .006, .001], 'wcR', 3, .5, (0, 1, 0), True, 48, 10)

# ================= ribbons of light
def silk(pts, wid, bone, mirror=True): fin([V(*p) for p in pts], wid, bone, 9, .10, (0, 1, 0), mirror, 54, 10)
TX = float(wx(3.0))
silk([(TX, fy(TX), -1.08), (TX - .20, fy(TX) - .25, -2.20), (TX + .10, fy(TX) - .55, -3.20), (TX - .30, fy(TX) - .80, -4.20), (TX - .05, fy(TX) - .75, -5.30)], [.014, .070, .056, .034, .001], 'wcR')

# ================= tail ring
E = SB[-1]; CEN = E + V(0, .02, -.36)
def circle(C_, R_, rad, mat, bone, tilt_=0., n=96, a0=-np.pi / 2):
    a = np.linspace(a0, a0 + 2 * np.pi, 49); P_ = C_ + np.c_[np.cos(a) * R_, np.sin(a) * R_ * np.cos(tilt_), -np.sin(a) * R_ * np.sin(tilt_)]; K.hard(P_, [rad, rad], mat, bone, False, n=n, seg=8, up=(0, 0, 1))
def needle(C_, ang, r0, ln, w, mat, bone, tilt_=0.):
    d = V(np.cos(ang), np.sin(ang) * np.cos(tilt_), -np.sin(ang) * np.sin(tilt_)); K.hard([C_ + d * r0, C_ + d * (r0 + ln * .30), C_ + d * (r0 + ln)], [w * .5, w, .0008], mat, bone, False, n=9, seg=6, up=(0, 0, 1))
circle(CEN, .34, .050, 3, 'tail4', .30); circle(CEN, .25, .012, 4, 'tail4', .30)
for k_ in range(8): needle(CEN, -np.pi / 2 + (k_ + .5) / 12 * 2 * np.pi, .39, (.20, .09, .13)[k_ % 3], .022, 3, 'tail4', .30)
K.hard([E + V(0, 0, .30), E + V(0, -.10, .0), CEN + V(0, -.33, .08)], [.022, .024, .026], 3, 'tail4', False, n=16, seg=8, up=(1, 0, 0))

# ================= the sun halo, behind and above the head, touching nothing
HALO = V(0, Y0 + 1.80, -1.95); HR = 1.75
b.bone('halo', 'chest', HALO)
circle(HALO, HR, .045, 3, 'halo', n=180); circle(HALO, HR - .13, .012, 4, 'halo', n=160); circle(HALO, HR + .10, .010, 4, 'halo', n=160)
for k_ in range(48):
    a = np.pi / 2 + k_ / 48 * 2 * np.pi; ln = 1.05 if k_ % 8 == 0 else .60 if k_ % 4 == 0 else .30 if k_ % 2 == 0 else .16
    ln *= np.clip(.70 + .50 * np.sin(a), .25, 1)
    needle(HALO, a, HR + .13, ln, .040 if k_ % 8 == 0 else .028 if k_ % 4 == 0 else .019, 3, 'halo')

# ================= gold line markings
INLAY = []
def inlay(pts, w): INLAY.append((K.proj(catmull(pts, 180)), w))
def top_(x, z): return K.top(V(x, Y0, z), V(0, 1, 0))
def onside(z, a): p, n = K.on(V(0, Y0, z), V(np.sin(a), np.cos(a), 0), 1.2); return p
# brow: a fine sunburst above the calm eyes
inlay([top_(0, hc[2] + z) for z in (.80, .60, .36, .12, -.10)], .016)
inlay([top_(x, hc[2] + z) for x, z in ((.05, .64), (.17, .49), (.33, .37), (.45, .15), (.49, -.10), (.44, -.34))], .022)
inlay([top_(x, hc[2] + z) for x, z in ((.04, .42), (.11, .25), (.23, .07), (.29, -.17), (.27, -.42))], .014)
inlay([top_(x, hc[2] + z) for x, z in ((.02, .14), (.07, -.02), (.11, -.24), (.10, -.46))], .006)
inlay([onside(z, a) for z, a in ((1.02, 1.10), (.70, .80), (.20, .55), (-.40, .62), (-1.00, .95), (-1.80, 1.25), (-2.8, 1.40))], .008)
for pts in LIDS[:2]: INLAY.append((pts, .0001))
TR_I = [(cKDTree(c), w * np.sin(np.pi * np.linspace(.04, .96, len(c))) ** .5) for c, w in INLAY[:-2]]
TR_G = [(cKDTree(c), np.sin(np.pi * np.linspace(.03, .97, len(c))) ** .5) for c in GROOVE]
T_LID = cKDTree(np.vstack([LIDS[0], LIDS[1]]))

# ================= paint
def q_(P): return np.abs(P) * V(1, 0, 0) + P * V(0, 1, 1)
def ramp(v, stops):
    c = np.tile(stops[0][1], (len(v), 1))
    for (a, _), (b_, col) in zip(stops[:-1], stops[1:]): c = mix(c, col, smooth(a, b_, v))
    return c

def sunlight(x, z, P):
    """The wing's light in its own flat coordinates. Returns colour, brightness (emission), gold line mask."""
    r, th = ray_angle(x, z); dl, _ = TREE_L.query(np.c_[x, z], workers=-1); dt, _ = TREE_T.query(np.c_[x, z], workers=-1)
    cloud = noise3(P * V(1, 0, 1), 2.6, 4) - .5; n1 = noise3(P, 24., 3) - .5
    v = dl / (dl + dt + 1e-6) + cloud * .20
    col = ramp(v, ((0, WHITE), (.18, WHITE), (.32, PALE), (.47, SUN), (.58, SUN), (.74, ROSE), (.95, SKY), (1.15, DEEP)))
    one = np.c_[th * 7.5, r * .10, th * 0]; fine = np.c_[th * 26., r * .22, th * 0 + 3]
    a = noise3(one, 1., 2); b2 = noise3(fine, 1., 2)
    beam = np.clip(smooth(.50, .60, a) + .6 * smooth(.57, .68, b2), 0, 1) * smooth(.4, 1.0, r)     # sunbeams
    gap = smooth(.46, .30, a) * smooth(.45, .9, r)
    col = mix(col, mix(col, WHITE, .88), beam)
    hot = smooth(.17, .02, dl)                                   # white hot front edge
    core = np.exp(-(r / .95) ** 2)                               # light from within, at the shoulder
    col = mix(col, WHITE, np.clip(hot + core * .7, 0, 1))
    lum = lerp(1.12, .74, smooth(.14, .45, v)) + .36 * beam - .20 * gap + .40 * hot + .22 * core + cloud * .10 + smooth(.10, .0, dt) * .20
    # a few large clear panes near the back edge, set in thin gold
    ANGS = .155; f = (th / ANGS) % 1.; sec = np.floor(th / ANGS).astype(int)
    top = .30 + .22 * np.sin(np.pi * f) ** .55
    pane = (x > 1.0) & (dt < top) & (dt > .055) & (x < 3.9)
    pc = np.where((sec % 3 == 0)[:, None], PALE, np.where((sec % 3 == 1)[:, None], SKY, mix(WHITE, ROSE, .45)))
    heart = np.clip(np.minimum(np.minimum(f, 1 - f) * ANGS * r, np.minimum(top - dt, dt - .055)) / .075, 0, 1)
    col = np.where(pane[:, None], mix(pc, WHITE, heart ** 1.6 * .75), col); lum = np.where(pane, .72 + .55 * heart, lum)
    ln = lambda d, w: smooth(w * 1.3, w * .7, np.abs(d))
    lead = ln(dt - top, .010) * (x > 1.0) * (x < 3.9)
    lead = np.maximum(lead, ln(np.minimum(f, 1 - f) * ANGS * r, .008) * (dt < top) * (x > 1.0) * (x < 3.9))
    lead = np.maximum(lead, ln(dt - .055, .007) * (x > .7)); lead = np.maximum(lead, ln(dt - top - .055, .0045) * (x > 1.1) * (x < 3.7))
    motes = smooth(.76, .80, noise3(P, 34., 2)) * smooth(.45, .62, noise3(P + 4, 3., 2))
    lum = lum + motes * .5 + n1 * .10; col = mix(col, WHITE, motes)
    return col, np.clip(lum, .55, 1.55), lead

def hide(P):
    """Pearl whale skin: warm grey in the folds and along the back, freckles of light."""
    n1, n3 = noise3(P, 2.4, 4), noise3(P, 9., 3)
    c = mix(PEARL, X('#e8e4dc'), smooth(.50, .72, n1)); c = mix(c, X('#a4c0f0'), smooth(.52, .30, n1) * .8); c = mix(c, X('#e8c4e0'), smooth(.58, .78, noise3(P + 3, 4.5, 3)) * .4)
    fr = smooth(.74, .79, noise3(P, 17., 2)) * smooth(.52, .68, noise3(P + 5, 3.5, 3)); fr2 = fr * 0
    wr = (noise3(P * V(1, 1, 3.0) + noise3(P, 6., 2)[:, None] * .12, 13., 3) - .5) * .0036 + (noise3(P, 70., 2) - .5) * .0012
    return c * (.90 + .2 * n3)[:, None], wr, np.clip(fr + fr2 * .7, 0, 1)

def skin_paint(P, N):
    q = q_(P); hd = (q - K.hc); x, y, z = q[:, 0], hd[:, 1], hd[:, 2]; n3 = noise3(P, 11., 3)
    c, relief, fr = hide(P); ro = np.full(len(P), .50)
    top = smooth(.25, .95, N[:, 1] + (noise3(P, 3., 3) - .5) * .9); under = smooth(.15, -.70, N[:, 1])
    c = mix(c, DOVE, top * .50); c = mix(c, CREAM, under * .40)
    c = mix(c, DOVE * .8, smooth(.60, .80, noise3(P * V(1, 1, .45), 7., 3)) * top * .35)
    em = mix(WHITE, PALE, under) * (.20 + under * .14)[:, None] + PALE * (fr * .65)[:, None]
    em = em * (1 - top * .55)[:, None] + SKY * (top * .10)[:, None]
    c = mix(c, WHITE, fr * .8)
    g = np.zeros(len(P))
    for t_, w in TR_G:
        d, i = t_.query(q); fade = smooth(-.55, .25, q[:, 2]) * smooth(2.0, 1.5, q[:, 2]); core = smooth(.034, .006, d) * w[i] * fade; g = np.maximum(g, core)
        c = mix(c, SHADE, smooth(.066, .030, d) * smooth(.022, .036, d) * w[i] * .55)
    c = mix(c, AMBER, g); em = em * (1 - g)[:, None] + mix(AMBER, PALE, smooth(.6, 1., g)) * (g * .85)[:, None]
    gold = np.zeros(len(P))
    for t_, w in TR_I:
        d, i = t_.query(q); gold = np.maximum(gold, smooth(1.3, .75, d / (w[i] + 1e-4))); c = mix(c, SHADE, smooth(2.6, 1.4, d / (w[i] + 1e-4)) * .35)
    c = mix(c, X('#b86e00'), gold); em = mix(em, X('#e89400') * .42, gold)
    # face: soft shadowed sockets, a dark lash line under a gold one, a gentle mouth
    de = np.linalg.norm(q - K.ec, axis=1) / K.er; c = mix(c, X('#51508c'), smooth(2.5, 1.3, de) * .80); c = mix(c, X('#3a2024'), smooth(1.45, 1.10, de))
    em = em * (1 - smooth(2.4, 1.2, de))[:, None]
    dlid, _ = T_LID.query(q); lash = smooth(.022, .009, dlid); c = mix(c, X('#6a3408'), lash); em = em * (1 - lash)[:, None]
    relief = relief + smooth(2.8, 1.7, de) * smooth(1.2, 1.7, de) * np.sin(de * 13) * .0018
    ly = lip(z); dl = y - ly; on_ = (z > -.02) & (z < 1.1) & (x < .6)
    c = mix(c, X('#8c9cd8'), smooth(.050, .020, np.abs(dl)) * on_ * .7); seam = smooth(.014, .005, np.abs(dl)) * on_
    c = mix(c, X('#3c3c78'), seam); em = em * (1 - seam * .8)[:, None]
    # out along the shoulders the hide turns into the wing's own light, so there is no joint
    w = smooth(.34, 1.02, x + (noise3(P, 4., 3) - .5) * .3 - .10 * np.maximum(0, q[:, 2] - .4)) * (q[:, 2] < 1.25)
    wc, wl, lead = sunlight(x, q[:, 2], q)
    c = mix(c, wc * .18, w); em = em * (1 - w)[:, None] + wc * (wl ** 1.25 * .92 * w)[:, None]
    return c, relief * (1 - w * .6), ro, em

def sheet_paint(r, u, t, n, P):
    x, z = np.abs(P[:, 0]), P[:, 2]; col, lum, lead = sunlight(x, z, P); n1 = noise3(P, 30., 3)
    c = col * .14; em = col * (lum ** 1.25 * .98)[:, None]
    # the roots of the wing are still pearl hide, dissolving into light
    skin = smooth(1.05, .45, x + (noise3(P, 4., 3) - .5) * .3 - .10 * np.maximum(0, z - .4))
    hc_, hr, fr = hide(P)
    c = mix(c, hc_ * .7, skin * .7); em = mix(em, mix(PALE, WHITE, .6) * .55, skin * .75)
    c = mix(c, GOLD * .7, lead); em = mix(em, GOLD * .8, lead)
    return c, lead * .004 + n1 * .001 + hr * skin, np.where(lead > .5, .45, .30), em

def hard_paint(k, P, s, N, ed):
    t = np.clip(s, 0, 1); n, n2 = noise3(P, 9., 3), noise3(P, 60., 3); q = q_(P); O = np.zeros((len(P), 3))
    if k == 3:   # solid light: halo, rays, leading edge, tail ring
        col = mix(WHITE, PALE, smooth(.35, .70, n)); return col * .4, n2 * 0, .4 + n * 0, col * (.82 + .34 * n)[:, None]
    if k == 4:   # thin gold
        c = mix(GOLD, PALE, smooth(.45, .75, n)); return c * .6, (n2 - .5) * .001, .35 + .2 * n, c * .55
    if k == 9:   # ribbons of light
        col = ramp(t + (n - .5) * .2, ((0, WHITE), (.05, WHITE), (.28, PALE), (.50, SUN), (.72, ROSE), (.95, SKY))); st = .65 + .7 * noise3(P * V(3, 3, 1), 7., 3)
        return col * .25, n * 0, .35 + n * 0, col * (st * (.90 - .35 * t))[:, None]
    if k == 8:   # soft lobes and small fins of light
        col = ramp(t + (n - .5) * .35, ((0, CREAM), (.20, WHITE), (.45, PALE), (.66, SUN), (.82, ROSE), (1.0, SKY))); ray = noise3(P * V(14, 14, 2), 1., 2)
        col = mix(col, WHITE, smooth(.55, .75, ray)); base = smooth(.0, .35, t)
        return mix(PEARL, col * .3, base), (n2 - .5) * .001, .4 + n * 0, col * (base * (.50 + .4 * smooth(.5, .75, ray)))[:, None]
    return np.tile(PEARL, (len(P), 1)), n * 0, .4 + n * 0, O
K.alive = .35
L.finish(out, skin_paint, hard_paint, sheet_paint, EYE, tex, res=.0105, tris=46000)
