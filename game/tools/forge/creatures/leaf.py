"""LEAF, stage 3. SYLVARN, the forest king. A great fawn stag with antlers that are living, blossoming branches
that draw one great ring above the head (his ring), and a mantle of big green leaves where the mane would be. Proud, calm, noble."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from hero import *
out, tex = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 2048
GLOW = '#cfe6ff'  # pale sky behind green and brown
S, L = 1.35, .50; K = Hero('leaf'); K.alive = .2
K.body(S=S, L=L, H=.94, hoof=True, paw=1.50, limb=1.36, wide=1.30, deep=1.26, waist=1.34,
       neck=[(0, 1.27, .52), (0, 1.52, .66), (0, 1.69, .72)], head=(0, 1.84, .82), nr=(.215, .158, .118),
       tail=[(0, 1.25, -.70), (0, 1.27, -.76), (0, 1.30, -.80), (0, 1.33, -.83), (0, 1.36, -.85), (0, 1.39, -.86)], tr=(.055, .050, .045, .040, .030, .012))
h, c_, e_ = K.h, K._c, K._e
# a stag's build on top of the runner: heavy shoulders, round haunches, a proud breast
K.b.ell('chest', [.140, 1.17, .50], [.105, .250, .175], .07, rot(-18, 0, 8)); K.b.ell('chest', [0, 1.10, .66], [.170, .220, .135], .09)
f, r_ = s_f, s_r = K.fr, K.bk
K.b.cap('faR', f[0], f[1], .104, .074, .05); K.b.cap('fbR', f[1], f[2], .088, .052, .045); K.b.cap('fcR', f[2], f[3], .048, .046, .03); K.b.cap('bbR', r_[1], r_[2], .090, .050, .05); K.b.cap('bcR', r_[2], r_[3], .046, .045, .03)
K.b.ell('baR', [.150, 1.09, -.47], [.115, .245, .200], .07, rot(-22, 0, 6)); K.b.ell('hips', [0, 1.25, -.53], [.170, .150, .230], .09)
# ---------------------------------------------------------------- the deer head: long wedge, slightly dished
e_('head', (0, .020, -.030), (.170, .175, .200), .06); e_('head', (0, .075, .085), (.135, .095, .140), .07)
c_('head', (0, .025, .14), (0, -.066, .540), .108, .054, .07); e_('head', (0, -.066, .560), (.055, .054, .058), .04)
e_('head', (.092, -.035, .050), (.080, .120, .135), .07)
c_('head', (.050, .120, .190), (.150, .112, .065), .028, .024, .045)
e_('jaw', (0, -.095, .080), (.105, .082, .135), .05); c_('jaw', (0, -.105, .14), (0, -.128, .520), .062, .031, .04)
K.b.cut('jaw', h(0, -.111, .46), np.array([.20, .0028, .15]) * K.H, .006 * K.H, rot(3)); K.my = lambda P: K.hc[1] - .111 * K.H - np.tan(np.radians(3)) * (P[:, 2] - K.hc[2] - .46 * K.H)
K.ear((.115, .085, -.075), (.440, .215, -.150), .098, face=(.05, .10, 1), flat=.34, inner=.66)
EYE = [(-1.0, -.14), (-.62, .24), (0, .42), (.62, .44), (1.10, .34), (.86, -.04), (.40, -.34), (-.20, -.43), (-.70, -.34)]
EAT = (.120, .026, .188)
K.decal(EAT, (.54, .05, .84), .075, EYE, tilt=5, lid=.012, paint=dict(top='#b4600a', low='#ffd76a', pupil='#1c0a02', lash='#1d0d05', slit=.46, tall=.54, iris=(.06, .0, .66), edge=.19, glow=.6))
K.freeze()

# ---------------------------------------------------------------- leaves and petals: crisp little solids of their own
VEIN = []
def blade(pts, width, nrm, bone, mat=4, mirror=True, th=.006, cup=.22, n=16, shape=(.55, .85), round_=False, vein=True):
    """A thick leaf along `pts`, its face towards nrm. Two skins that meet in a sharp rim."""
    C = catmull(pts, n); T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); t = np.linspace(0, 1, n)
    nn = np.asarray(nrm, float) - T * (T @ np.asarray(nrm, float))[:, None]; nn /= np.linalg.norm(nn, axis=1, keepdims=True) + 1e-9; side = np.cross(T, nn)
    a, b = shape; w = np.clip(t * .93 + .07, 0, 1) ** a * np.clip(1 - t, 0, 1) ** b
    if round_: w = np.sin(np.pi * np.clip(t * .80 + .06, 0, 1) ** 1.35) ** .75 * (1 - smooth(.93, 1., t) * .45)
    if not round_: w = np.interp(t, [0, .14, .36, .60, .80, 1.], [.16, .78, 1.0, .82, .50, .0])
    w = w / w.max() * width; w[-1] = max(w[-1] if round_ else 0., .0008)
    u = np.linspace(-1, 1, 9); m = len(u); skins = []
    for sg in (1, -1): skins.append(C[:, None] + side[:, None] * (u[None, :, None] * w[:, None, None]) + nn[:, None] * (cup * np.abs(u)[None, :, None] * w[:, None, None] + sg * th * ((1 - u * u)[None, :, None]) * (w / width)[:, None, None] ** .5 + sg * .0004))
    v = np.vstack([s_.reshape(-1, 3) for s_ in skins]); f = []
    for k, off in enumerate((0, n * m)):
        for i in range(n - 1):
            for j in range(m - 1):
                p = off + i * m + j; q = [[p, p + m, p + 1], [p + 1, p + m, p + m + 1]]; f += q if k == 0 else [x[::-1] for x in q]
    f = np.array(f); i = (n // 2) * (m - 1) * 2 + (m // 2) * 2; fc = f[i]
    if np.cross(v[fc[1]] - v[fc[0]], v[fc[2]] - v[fc[0]]) @ nn[n // 2] < 0: f = f[:, ::-1]
    for i, q in ((0, 0),):
        for i in range(n - 1):  # close the two edges
            for j in (0, m - 1): p, r = i * m + j, i * m + j + n * m; f = np.vstack([f, [[p, r, p + m], [p + m, r, r + m]] if j == 0 else [[p, p + m, r], [p + m, r + m, r]]])
    s_ = np.tile(np.repeat(t, m), 2); K.parts.append(((v, f, s_), mat, bone, mirror))
    if vein: VEIN.append(catmull(C + nn * th, 60))

def leaf(p, d, length, width, nrm, bone, lift=.10, droop=0., mirror=True, mat=4, **k):
    d = unit(d); n = unit(np.asarray(nrm, float) - d * np.dot(nrm, d))
    blade([p - d * length * .06, p + d * length * .35 + n * length * lift, p + d * length * .70 + n * length * lift, p + d * length + n * length * lift * .55 - V(0, droop * length, 0)], width, n, bone, mat, mirror, **k)

# ---------------------------------------------------------------- the mantle of leaves: collar, breast and shoulders
ax = catmull([V(0, 1.02, .46), V(0, 1.30, .55), V(0, 1.52, .66), V(0, 1.66, .71), V(0, 1.73, .74)], 60); AT = np.gradient(ax, axis=0)
def ring(t, angles, length, width, off, grav, lift, flare, bone, back=0.):
    j = int(t * 59); d = unit(AT[j]); u = unit(np.cross(d, V(1, 0, 0))); u = u if u[2] < 0 else -u  # angle 0 is the nape
    for a, k in angles:
        a = np.radians(a); n = u * np.cos(a) + V(1, 0, 0) * np.sin(a); mid = np.sin(a) < .06
        if mid: n[0] = 0
        p, sn = K.hit(ax[j], n)
        if mid: p[0] = 0; sn[0] = 0
        fl = unit(-d + V(0, -grav, -back)) + unit(sn) * flare
        if mid: fl[0] = 0
        L_ = length * k; leaf(p + unit(sn) * off, fl, L_, width * k ** .6, sn + V(0, .12, 0), bone, lift=lift, mirror=not mid, th=.010, shape=(.72, 1.30), cup=.26)
# lowest rows first: a long pointed bib, then ruffs that flare wider and wider towards the shoulders
ring(.17, [(180, 1.22), (148, .98), (116, .84), (84, .90), (54, .96)], .33, .116, .012, .30, .14, .45, 'chest', .35)
ring(.37, [(163, 1.05), (128, .90), (96, 1.14), (66, 1.10), (36, 1.0), (8, .85)], .33, .110, .040, .18, .16, .66, 'neck', .25)
ring(.57, [(180, 1.0), (147, .95), (114, 1.05), (82, 1.10), (50, .95), (18, 1.0)], .30, .090, .040, .22, .15, .46, 'neck', .15)
ring(.76, [(180, 1.05), (164, 1.1), (148, .85), (116, .95), (92, 1.12), (58, 1.0), (26, 1.05)], .23, .068, .024, .10, .14, .50, 'neck', .15)
ring(.92, [(180, .95), (163, 1.0), (145, .90), (110, .90), (75, .90), (40, .9), (8, .8)], .19, .062, .030, .12, .14, .42, 'neck', .10)
# long shoulder leaves sweeping back along the body
for y, z, L_, w, dy, dx in ((1.36, .50, .62, .135, .02, .24), (1.19, .52, .55, .125, -.28, .22), (1.46, .44, .54, .115, -.10, .12), (1.06, .56, .42, .105, -.55, .18)):
    p, sn = K.hit(V(0, y, z), V(1, .12, 0)); leaf(p + sn * .02, V(dx, dy, -1), L_, w, sn + V(0, .25, 0), 'chest', lift=.11, th=.010, shape=(.72, 1.30), cup=.24)
# ---- tail plume: the same leaves standing up
for ang, x, L_, w, z in ((10, 0., .46, .098, -.82), (-28, 0., .40, .090, -.84), (40, 0., .36, .082, -.78), (6, .050, .37, .080, -.80), (-40, .055, .32, .072, -.82)):
    a = np.radians(ang); d = V(x * 4.5, np.cos(a), -np.sin(a) - .35); leaf(V(x, 1.29, z + .03), d, L_, w, V(x * 6, .45, -1), 'tail1', lift=.08, mirror=x > 0, th=.008)

# ---------------------------------------------------------------- the antlers
def branch(pts, rad, mirror=True, n=30): K.hard(pts, np.array(rad, float), 1, 'head', mirror, n=n, seg=12, up=(0, 0, 1))
# His ring: two beams that rise from the skull and close into one circle, with a small gap at the top
B0 = h(.070, .135, -.035)
R = .63; CY = B0[1] + R + .10; CZ = B0[2] - .10
def ring_at(deg, r=R, dz=0.):
    a = np.radians(deg); return V(r * np.sin(a), CY - r * np.cos(a), CZ - .10 * (1 - np.cos(a)) / 2 + dz)
def radial(deg): a = np.radians(deg); return V(np.sin(a), -np.cos(a), 0)
def along(deg): a = np.radians(deg); return V(np.cos(a), np.sin(a), 0)  # tangent, climbing
beam = [B0 + V(0, -.03, 0), B0 + V(.040, .070, -.075)] + [ring_at(d) for d in (18, 34, 52, 72, 92, 112, 132, 150, 167)]
branch(beam, (.062, .064, .070, .068, .063, .056, .049, .042, .034, .025, .008), n=64)
# tapered points that stand out from the circle, longest low down
for d, ln, r in ((50, .40, .054), (76, .37, .049), (102, .32, .043), (127, .26, .036), (149, .18, .028)):
    a = ring_at(d); n = radial(d); t = along(d); branch([a - n * .01, a + n * ln * .50 + t * ln * .10, a + n * ln * .86 + t * ln * .50], (r, r * .66, .005), n=22)
branch([B0 + V(0, -.035, 0), B0 + V(.012, .030, -.004)], (.078, .066), n=6)  # burr on the skull
def blossom(p, r, face, spin=0.):
    f = unit(face); u = unit(np.cross(V(0, 1, 0), f)); v = np.cross(f, u)
    for i in range(5):
        a = spin + i * 2 * np.pi / 5; d = u * np.cos(a) + v * np.sin(a)
        blade([p + d * r * .05, p + d * r * .55 + f * r * .12, p + d * r + f * r * .27], r * .50, f, 'head', 5, True, th=.006, cup=.16, round_=True, vein=False, n=12)
    K.hard([p + f * r * .02, p + f * r * .14, p + f * r * .20, p + f * r * .235], np.array([.30, .27, .17, .02]) * r, 3, 'head', True, n=8, seg=16, up=(0, 1, 0))
# the wreath: big leaves lying along the circle, alternately outside and inside, shrinking towards the top
def wreath(deg, size, side, z):
    p = ring_at(deg, dz=z); d = unit(along(deg) + radial(deg) * .48 * side)
    blade([p, p + d * size * .5 + V(0, 0, .03), p + d * size + V(0, 0, .01)], size * .31, V(.05, .05, 1), 'head', 4, True, th=.007, cup=.20, shape=(.62, .90))
for i, d in enumerate((22, 30, 45, 55, 66, 76, 92, 100, 112, 120, 135, 143, 157)):
    size = np.interp(d, [22, 157], [.27, .13]); wreath(d, size, 1 if i % 2 == 0 else -1, .035 + .008 * (i % 2))
for d, r, spin in ((37, .120, 1.57), (86, .102, 2.3), (132, .080, 1.0)): blossom(ring_at(d, dz=.085), r, (.12, .06, 1), spin)

# ---------------------------------------------------------------- paint
X = hexc; FAWN, FAWND, CREAM, SOCK, DARK = X('#a8713f'), X('#8a5830'), X('#f4e4c4'), X('#5c3620'), X('#2a1608')
ROOT, MIDG, LIME, VEINC = X('#14602f'), X('#3f9b38'), X('#b7e04a'), X('#d6ee86')
eye_at = h(*EAT)
def skin_paint(P, N):
    q = K.hp(P); x, y, z = np.abs(q[:, 0]), q[:, 1], q[:, 2]; px, py, pz = np.abs(P[:, 0]), P[:, 1], P[:, 2]
    c = mix(FAWN, FAWND, smooth(.55, .95, N[:, 1]) * .65)
    head = (np.linalg.norm(q * V(1, 1, .70), axis=1) < .36) | ((z > .2) & (np.abs(y) < .3) & (x < .2))
    # cream belly, breast, throat and rump
    belly = smooth(-.50, -.68, N[:, 1] + .10 * smooth(.2, .6, pz)) * smooth(.80, .90, py) * (~head) * smooth(-.62, -.45, pz)
    breast = smooth(.42, .56, N[:, 2]) * smooth(.15, .12, px) * smooth(.78, .86, py) * smooth(.30, .40, pz) * (~head)
    rump = smooth(-.66, -.70, pz + .55 * (py - 1.2) ** 2 + 1.2 * px * px) * smooth(.98, 1.06, py)
    inner = smooth(-.55, -.75, P[:, 0] * 0 + np.sign(P[:, 0]) * N[:, 0]) * smooth(.62, .74, py) * smooth(1.08, .98, py) * 0
    c = mix(c, CREAM, np.clip(belly + breast + rump + inner, 0, 1))
    # darker lower legs with a clean slanting cuff
    sock = smooth(.055, -.055, py - (.47 + .10 * smooth(-.2, -.6, pz) + .9 * (px - .16) ** 2 - .05 * N[:, 2])); c = mix(c, SOCK, sock)
    c = mix(c, X('#3d2213'), sock * smooth(.16, .09, py))
    # ---- face
    hd = head.astype(float); front = z > .0
    bridge = smooth(.05, .00, x - .052 * smooth(.52, .2, z)) * smooth(.3, .7, N[:, 1]) * smooth(.04, .14, z) * smooth(.56, .50, z)
    c = mix(c, FAWND * .85, bridge * hd)
    muzzle = smooth(-.008, .008, z - (.485 + 6. * (y + .09) ** 2 - .02)) * smooth(-.028, -.045, y - .6 * x * x) * hd
    low = smooth(.008, -.008, y - (-.075 - .05 * smooth(.30, .0, z) + .02 * smooth(.3, .45, z))) * smooth(-.04, .02, z) * hd
    c = mix(c, CREAM, np.clip(muzzle + low, 0, 1))
    l_ = (np.c_[px, py, pz] - eye_at) / K.H; er = np.linalg.norm(l_ * V(1, 1.35, 1), axis=1)
    c = mix(c, mix(FAWN, CREAM, .75), smooth(.118, .104, er) * hd * front);
    w_ = np.c_[x, y, z]
    nose = smooth(.006, -.004, (np.linalg.norm((w_ - V(0, -.030, .620)) / V(1.20, .80, 1.45), axis=1) - .034)) * hd
    comma = np.minimum(np.linalg.norm((w_ - V(.028, -.042, .608)) / V(1., 1., 2.), axis=1) - .0110, seg_d(w_ * V(1, 1, 0), V(.030, -.042, 0), V(.044, -.022, 0))[1] + .5 * np.abs(z - .602) - .0065)
    nostril = smooth(.003, -.002, comma) * hd * (z > .56)
    c = mix(c, X('#4a2c20'), nose); c = mix(c, X('#160a06'), nostril)
    mouth = smooth(.007, .002, np.abs(P[:, 1] - K.my(P)) / K.H) * (z > .36) * (x < .09) * hd; c = mix(c, DARK, mouth * .9)
    # green leaf mark on the brow
    zz = np.clip((z - .035) / .265, 0, 1); wd = .060 * np.sin(np.pi * zz ** 1.15).clip(0) ** .9
    mark = smooth(.006, -.004, x - wd) * (z > .037) * (z < .298) * (N[:, 1] > .2) * (y > .02) * hd
    c = mix(c, mix(X('#1f7a3a'), X('#4cae3c'), smooth(.2, .05, z)), mark); c = mix(c, VEINC, smooth(.007, .003, x) * mark * smooth(.08, .11, z))
    # ears
    for C, R in K.earc:
        D = np.min([seg_d(np.c_[px, py, pz], C[i], C[i + 1])[1] - lerp(R[i], R[i + 1], .5) * .96 for i in range(len(C) - 1)], 0); inn = smooth(.006, -.006, D) * smooth(.05, .35, N[:, 2])
        c = mix(c, X('#e9b58c'), inn)
    eart = smooth(.305, .345, x) * (y > .05) * (z < .0) * (x > .2); c = mix(c, SOCK, eart * smooth(.2, -.1, N[:, 2]) )
    rough = np.where(nose > .5, .92, .80)
    return c, (noise3(P * V(1, .35, 1), 120., 2) - .5) * .0010, rough, c * 0
VT = cKDTree(np.vstack(VEIN))
def hard_paint(k, P, s, N, ed):
    z_ = c = np.zeros((len(P), 3)); rough = np.full(len(P), .70); hm = np.zeros(len(P))
    if k == 4:  # leaves: deep at the root, lime at the tip, one vein
        A = np.c_[P[:, 0], P[:, 1], P[:, 2]]; d = np.minimum(VT.query(A)[0], VT.query(A * V(-1, 1, 1))[0])
        c = mix(ROOT, MIDG, smooth(.18, .60, s)); c = mix(c, LIME, smooth(.55, .97, s))
        v = smooth(.0085, .0045, d * (1 + .7 * s)) * smooth(.93, .78, s); c = mix(c, mix(MIDG * 1.25, VEINC, smooth(.1, .8, s)), v * .9); hm = v * .0012; rough[:] = .62
    elif k == 5:  # coral petals, pale at the heart
        c = mix(X('#ffd9cc'), X('#ff7d74'), smooth(.12, .50, s)); c = mix(c, X('#f8586e'), smooth(.55, 1., s))
    elif k == 3:
        c = np.tile(X('#ffc61a'), (len(P), 1)) * (1 + .5 * (noise3(P, 90., 2) - .5))[:, None]; hm = (noise3(P, 90., 2) - .5) * .006
    elif k == 1:  # bark-brown wood fading to pale tips
        c = mix(X('#4a2a15'), X('#8b5a30'), smooth(.05, .55, s)); c = mix(c, X('#ecd5a8'), smooth(.68, .98, s))
        g = noise3(P * V(1.5, .45, 1.5), 34., 3); c = c * (.86 + .28 * smooth(.3, .7, g))[:, None]; hm = (g - .5) * .004
    else:  # hooves: polished dark green
        c = mix(X('#0e3320'), X('#2c6a3c'), smooth(.0, .16, .17 - P[:, 1])); rough[:] = .38
    return c, hm, rough, z_ * 0
K.done(out, tex, skin_paint, hard_paint, head_tex=1.7)
