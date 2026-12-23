"""ICE 12. CLIORIEL, the Lantern Heart.
ONE IDEA: a drop of living glass with a lamp for a heart. The light of the heart colours everything it reaches: the inside of the drop, the roots of the wings, the chin, the eyes.
CANNOT BE: you look right through it, and the only thing inside is a heart that glows; a circle of frost turns round it and never touches.
Power: the coral heart, its light runs up into the six arms that lie folded over the head like a flower, Sudden Arms and Light Under the Ice.
ANIMAL: sea angel (Clione). Two rowing wings, a clear pointed body, two small feelers, six hidden arms.
ITS RING: a circle of frost with a bead of coral.
MOTIF: the petal (wings, skirt, arms, lids). FLOW: from the heart outward.
COLOUR: crystal aqua and white, violet at the edges, and one strong coral.
DIFFERS: the smallest of the class; the only clear one; hangs upright like a held breath; huge eyes, no claws, no teeth, no fur."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from ice_a_kit import *
K = Frost('ice_12'); S = K.film; b = K.b; B = b.bone; tn = K.tint; K.alive = .02; K.shade = (.80, .66, .90)
tn('arm', ['#ffd9d2', '#ff9c8c', '#ff6b5e', '#f2456a', '#ffd0c4'], rib='#ffe6de', edgec='#ff8fa8', glow=(.06, .30), rough=.6); tn('heart', ['#d81f48', '#f43a4c', '#ff6b5e', '#ff9c80'], glow=.16, rough=.5)
tn('lid', ['#7a5fd0', '#c3b6f8', '#e6f2ff', '#e9f6ff']); tn('seam', ['#ffffff', '#ffffff', '#c9d8ff', '#a58cf0', '#8b6fe8'], glow=(.30, .30)); tn('feel', ['#e9fbff', '#bfe6fb', '#a58cf0', '#ff8f84'], glow=(.02, .35)); tn('frost', ['#d8f2ff', '#ffffff', '#cbbcff'], glow=(.15, .30), rib='#ffffff', edgec='#b9a6f8'); tn('bead', ['#e8324e', '#ff6b5e', '#ffd0c4'], glow=.5)
H = 1.22; hc = V(0, 1.600, .060); K.H, K.hc, K.S, K.L = H, hc, 1.2, .3; h = K.h
L = line([(0, 1.400, .020), (0, 1.17, .045), (0, .92, .030), (0, .68, -.045), (0, .46, -.140), (0, .28, -.150), (0, .165, -.030), (0, .185, .115), (0, .305, .155), (0, .360, .070), (0, .300, .030)], 81); q_ = np.linspace(0, 1, 81); MR = pch([0, .07, .17, .28, .42, .58, .74, .90, 1], [.165, .185, .248, .272, .200, .108, .058, .028, .005])(q_)
HC = V(0, 1.115, .060); K.nk = [L[0], hc]; K.nb = L[0]; K.tail = [L[40], L[60]]
B('root', None, [0, 0, 0]); B('chest', 'root', HC); B('neck', 'chest', L[2]); B('head', 'neck', h(0, -.13, -.03)); B('jaw', 'head', h(0, -.10, .08)); B('heart', 'chest', HC); pr = 'chest'
for i in range(6): B(f'tail{i}', pr, L[[22, 32, 42, 52, 62, 71][i]]); pr = f'tail{i}'
tb = lambda j: 'neck' if j < 4 else 'chest' if j < 22 else f'tail{int(np.searchsorted([32, 42, 52, 62, 71], j, side="right"))}'
# ================================================================ the solid part: the head, and one thin thread of life through the drop
e, cc = K._e, K._c; K.nz = .27
e('head', (0, .045, -.035), (.222, .225, .220), .06); e('head', (.105, -.045, .030), (.112, .105, .125), .09); e('head', (0, -.085, .080), (.090, .080, .095), .09); e('head', (0, -.036, .196), (.022, .018, .020), .05); b.cap('neck', h(0, -.12, -.03), L[3], .115, .085, .12)
for j in [*range(3, 6), *range(20, 80)]: b.cap(tb(j), L[j], L[j + 1], float(np.interp(j, [3, 6.5, 22, 60, 80], [.075, .010, .022, .012, .004])), float(np.interp(j + 1, [3, 6.5, 22, 60, 80], [.075, .010, .022, .012, .004])), .004)
LID = [(-1.0, -.12), (-.80, .34), (-.36, .66), (.16, .74), (.68, .58), (1.04, .22), (.96, -.26), (.60, -.68), (.04, -.86), (-.52, -.72), (-.90, -.42)]
def lamp_eye(x, y):
    """Deep violet water, and at its bottom the light of its own heart."""
    dx, dy = x - .0, y + .02; r = np.hypot(dx, dy) / .90; th = nz(y * .5 + .5, x, 3, 3, 2) - .5; g = np.clip(.52 - .62 * dy + .14 * th, 0, 1)
    c = R3(['#1c1248', '#2f1f7a', '#5a3cc0', '#b85ad0', '#ff7f86', '#ffc09a'], g ** 1.05); c = mix(c, hexc('#8fe4f5'), .45 * bump(r - .80, .10) * smooth(-.1, .5, dy)); fl = np.arctan2(dy + .02, dx); pet = .47 + .035 * np.cos(fl * 6); c = mix(c, hexc('#ffd9c4'), .55 * bump(r - pet - .05, .028) * smooth(.35, -.35, dy)); c = mix(c, hexc('#0e0826'), smooth(pet + .02, pet - .05, r)); e_ = c * (.05 + .36 * smooth(.2, -.8, dy) * smooth(pet, pet + .1, r))[..., None]
    return alive(c, e_, x, y, iris=(.0, -.02, .90), pupil=(.46, .46), calm=.7, shadow=.8, top=.74, light=(-.30, .30))
K.eyeball((.116, .004, .110), (.42, .0, .91), 4, .0900, 1.26, LID, sink=-.004, hollow=(1.2, 1.2, .42), lift=.28, rim=(.0040, .0050), paint=lamp_eye); K.dec[-1]['z'] *= .7
K.freeze(); K.lids(LID, 'lid')
# ================================================================ the heart
Beast.ball(K, HC, .125, 'heart', 'heart', mirror=False); (v, f, sx), *w_ = K.parts[-1]; q = (v - HC) / .125; q = np.stack([q[:, 0] * .98, q[:, 1] * 1.02 + .95 * np.abs(q[:, 0]) ** .9 * smooth(-.9, .3, q[:, 1]) - .32, q[:, 2] * .66], 1); K.parts[-1] = ((HC + q * .125, f, sx), *w_)
# ================================================================ glass: the drop, drawn as a skin of light round the thread
def glass(t, x):
    a = x * PI; th = nz(t, np.cos(a), 2.4, 1.2, 3, 3) - .5; c = R3(['#f4fdff', '#cdeffc', '#a9dcf8', '#a99cf4', '#8b6fe8', '#c9b8ff'], np.clip(t * 1.05 + .12 * th, 0, 1)); ln = np.abs(((x * 11) % 1) - .5) * 2; ln = smooth(.86, .99, ln) * smooth(.04, .12, t) * smooth(.62, .40, t); hp = np.exp(-((t - .175) / .10) ** 2) * (.45 + .55 * np.exp(-(np.abs(x) / .30) ** 2)); c = mix(c, hexc('#ff9c8c'), .45 * hp); sh = bump(x + .30, .035) * smooth(.05, .10, t) * smooth(.34, .20, t) + .5 * bump(x - .38, .02) * smooth(.08, .14, t) * smooth(.30, .2, t); c = mix(c, V(1, 1, 1), np.clip(.75 * sh + .30 * ln, 0, 1)); al = np.clip(.12 + .26 * smooth(.38, .80, t) + .40 * smooth(.07, .0, t) + .60 * sh + .08 * th, 0, .92); return c, al, c * (.06 + .34 * hp + .12 * ln)[..., None]
S.tex('glass', 1024, 512, glass, rough=.55); m = 57; jj = np.linspace(1, 80, m); C = np.stack([np.interp(jj, np.arange(81), L[:, k]) for k in range(3)], 1); R_ = np.interp(jj, np.arange(81), MR); T = unit3(np.gradient(C, axis=0)); F_ = unit3(np.cross(T, X_)); F_ = F_ * np.sign(F_[4] @ V(0, 0, 1)); a = np.linspace(-PI, PI, 33); tt, xx = np.meshgrid(np.linspace(0, 1, m), a / TAU + .5, indexing='ij'); N = F_[:, None] * np.cos(a)[None, :, None] + X_ * np.sin(a)[None, :, None]; bn = [tb(int(j)) for j in jj]
def soft(names):
    out = []
    for n_ in dict.fromkeys(names): w = gaussian_filter(np.array([float(q == n_) for q in names]), 1.6, mode='nearest'); out.append((n_, np.tile(w[:, None], (1, 33))))
    return out
S.grid('glass', C[:, None] + N * R_[:, None, None], N, tt, xx, soft(bn)); S.grid('glass', C[:, None] + N * (R_ * .86)[:, None, None], N, tt, xx, soft(bn))
for i in range(10):      # ten fine seams of light run down the drop, as on the comb jellies it lives with
    g = TAU * (i + .5) / 10; Pm = C + (F_ * np.cos(g) + X_ * np.sin(g)) * (R_ + .001)[:, None]
    for s0, s1 in ((0, 14), (13, 22), (21, 29), (28, 36), (35, 43), (42, 50), (49, 57)): K.rope(Pm[s0:s1], np.interp(np.linspace(0, 1, 57), [0, .2, .6, 1], [.0010, .0030, .0032, .0018])[s0:s1], 'seam', bn[(s0 + s1) // 2], seg=5, mirror=False, t=np.linspace(0, 1, 57)[s0:s1])
S.tex('glow', 128, 128, halo('#ff9c88', '#ff6b5e', .45, .46)); S.card('glow', HC + V(0, 0, -.03), .360, 'heart')
# ================================================================ petals
def petalpaint(cs, prof, rim='#a58cf0', veins=9, a0=.42, base='#ff7f72', gl=.10, soft=0):
    pf = pch(*prof)
    def paint(t, x):
        w = pf(np.clip(t, 0, 1)); d = w - np.abs(x); ax = np.abs(x) / np.maximum(w, .05); th = nz(t, x, 3, 4, 5, 3) - .5; c = R3(cs, t + .10 * th + .10 * (1 - ax)); vt = np.abs(((t * veins - ax ** .8 * 2.4) % 1) - .5) * 2; v = smooth(.88, 1., vt) * smooth(.04, .2, ax) * smooth(1., .7, ax) * smooth(1., .75, t); v = np.maximum(v, bump(x, .022 * (1.2 - t)));
        if soft: v = np.max([bump(x / np.maximum(w, .05) - q0 * smooth(0, .5, t), .050) for q0 in (-.68, -.36, 0, .36, .68)], 0) * smooth(.92, .45, t) * .55; fr = np.abs(nz(t, x, 9, 9, 21, 4) - .5) * 2; v = np.maximum(v, .8 * smooth(.10, .0, fr) * smooth(.30, .04, d))
        hot = smooth(.48, .0, t + .22 * ax); c = mix(c, hexc(base), hot * .85); c = mix(c, V(1, 1, 1), .62 * v); e_ = smooth(.115, .030, d) * smooth(.02, .2, t); c = mix(c, hexc(rim), .80 * e_); fin = smooth(.030, .008, d); c = mix(c, V(1, 1, 1), .65 * fin)
        al = smooth(-.004, .014, d) * np.clip(a0 + .25 * hot + .30 * v + .36 * e_ + .14 * th, 0, .97); return c, al, c * (gl + .32 * hot + .16 * v + .10 * fin)[..., None]
    return paint
S.tex('wing', 1024, 768, petalpaint(['#ffd9d2', '#e9f8ff', '#bfeafc', '#b9d2fb', '#c3b2fb'], ([0, .06, .22, .42, .62, .82, .94, 1], [.24, .36, .66, .94, .96, .66, .30, .0]), a0=.52, soft=1), rough=.6)
S.tex('petal', 512, 320, petalpaint(['#fff2ee', '#e4f8ff', '#b4e4fb', '#a99cf4'], ([0, .10, .40, .70, .88, .96, 1], [.02, .30, .80, .98, .72, .40, .0]), veins=6, a0=.46, base='#cfefff', gl=.08), rough=.6)
K.pair('wa', 'chest', V(.150, 1.270, -.030)); K.pair('wb', 'wa', V(.560, 1.540, -.150)); K.pair('wc', 'wb', V(.920, 1.880, -.130))
WC = line([(.090, 1.215, -.010), (.40, 1.330, -.100), (.78, 1.520, -.150), (1.12, 1.800, -.070), (1.36, 2.130, .140)], 22); u = np.tile(np.linspace(0, 1, 22)[:, None], (1, 9)); WW = [('waR', smooth(.52, .22, u)), ('wbR', smooth(.22, .52, u) * smooth(.88, .58, u)), ('wcR', smooth(.58, .88, u))]
S.ribbon('wing', WC, V(-.62, .70, .22), [.27, .30, .31, .30, .28], WW, True, n=9, cup=.34, wave=.05)
for i, (y0, n_, l, w, fl, zt) in enumerate(((.90, 5, .44, .150, .62, 0.), (.96, 5, .26, .100, .85, .5))):      # the skirt: two rounds of ice petals under the heart
    for j in range(n_):
        g = TAU * (j + zt) / n_; d = V(np.sin(g), 0, np.cos(g)); k = int(np.argmin(np.abs(L[:40, 1] - y0))); p = L[k] + d * (MR[k] * .98); up_ = np.cross(d, Y_); C = catmull([p, p + d * l * .24 * fl - Y_ * l * .30, p + d * l * .52 * fl - Y_ * l * .68, p + d * l * 1.0 * fl - Y_ * l * .86], 10); S.ribbon('petal', C, up_, w, 'chest' if i else 'tail0', n=5, cup=-.30)
# ================================================================ six arms, folded back over the head like a closed flower, and two feelers
K.pair('ar', 'head', h(.06, .20, -.03))
for i, (x0, z0, sx, L_, hi) in enumerate(((.035, .100, .16, .40, 1.0), (.100, .040, .52, .43, .86), (.135, -.045, .82, .36, .55))):
    p, n = K.rays(h(0, .03, -.04), V(x0, .20, z0 + .02), .5); p, n = p[0], n[0]; d1 = unit(V(sx * .55, .72 * hi, -.55)); d2 = unit(V(sx * .9, .10 * hi, -1.)); C = catmull([p - n * .03, p + n * .040 + d1 * L_ * .16, p + d1 * L_ * .50 + d2 * L_ * .10, p + d1 * L_ * .62 + d2 * L_ * .48, p + d1 * L_ * .60 + d2 * L_ * .85 + V(sx * .08, .10, 0)], 22); K.rope(C, [.040, .058, .064, .050, .030, .004], 'arm', 'arR', seg=12, up=n, mirror=True, flat=.80)
C = line([h(.150, .165, .080), h(.205, .270, .125), h(.275, .345, .120), h(.345, .365, .070), h(.375, .335, .020)], 20); K.pair('fe', 'head', C[0]); K.rope(C, [.024, .017, .012, .010, .010, .016, .004], 'feel', 'feR', seg=9, mirror=True)
# ================================================================ the circle of frost, with its bead
RC = HC + V(0, -.02, -.01); ax = unit(V(.20, .94, .30)); B('ring0', 'chest', RC); Q = align(ax); rr = .560; a = np.linspace(0, TAU, 73); circ = lambda g, r=rr, y=0.: RC + (Q[:, 0] * np.cos(g) + Q[:, 2] * np.sin(g)) * r + ax * y
K.rope(np.stack([circ(g) for g in a]), .0085, 'frost', 'ring0', seg=7, up=ax, t=.5 + .4 * np.sin(a))
def rime(t, x):
    u = x * .5 + .5; g = np.zeros(t.shape)
    for n_, k, sd in ((46, 1., 1), (92, .62, 2), (138, .40, 3)):
        q = t * n_; i = np.floor(q).astype(int) % n_; f = (q % 1) - .5; L_ = np.random.default_rng(sd).uniform(.45, 1., n_)[i] * k; g = np.maximum(g, smooth(1.2, .6, np.abs(f) / (.30 * np.clip(1 - u / L_, 0, 1) + .02)) * (u < L_)); br = np.abs(((u * 9 - np.abs(f) * 3.2) % 1) - .5) * 2; g = np.maximum(g, .8 * smooth(.72, .92, br) * smooth(.46, .30, np.abs(f) / np.clip(1 - u / L_, .02, 1)) * (u < L_ * .92))
    c = R3(['#ffffff', '#dff2ff', '#b9a6f8'], u * 1.1); return c, g * .95, c * (.30 * g)[..., None]
S.tex('rime', 2048, 128, rime); g_, r2 = np.meshgrid(np.linspace(0, TAU, 97), np.linspace(0, 1, 4), indexing='ij'); Pr = np.array([[circ(g, rr + .165 * q, .035 * q) for q in r2[0]] for g in g_[:, 0]]); S.grid('rime', Pr, np.broadcast_to(ax, Pr.shape), g_ / TAU, r2, 'ring0')
Beast.ball(K, circ(1.35), .034, 'bead', 'ring0', mirror=False)
# ================================================================ coat and pose
def m_glowup(A, N, q, P): d = HC - P; r = np.linalg.norm(d, axis=1); return smooth(.62, .16, r) * np.clip((N * d).sum(1) / r + .45, 0, 1) * .85, '#ff8f7e', .34
def m_thread(A, N, q, P): return smooth(1.365, 1.32, P[:, 1]) * (np.linalg.norm(P - hc, axis=1) > .3), mix(np.broadcast_to(hexc('#ff8f84'), (len(P), 3)), hexc('#a58cf0'), smooth(1.0, .4, P[:, 1])), .45
MO = [tuple((K.rays(h(0, y, 0), V(x, 0, .22), .5)[0][0] - hc) / H) for x, y in ((0, -.092), (.010, -.0912), (.020, -.088), (.029, -.082))]
K.coat('#dff4ff', '#eefaff', '#fff1f0', 'slick', .05, .3, tone=.05, gap=.05, mouthc='#c2355a', marks=[K.m_head('#b8a8f6', (0, .26, -.12), (.26, .20, .26), .55), K.m_head('#a9e2fa', (.25, .02, -.08), (.10, .22, .20), .6), m_glowup, K.m_head('#ff9c98', (.185, -.080, .150), (.052, .034, .07), .6, .05), K.m_line('#c04a78', MO, .0040, head=True), m_thread])
K.lift = .42; K.pose = dict(root=[0, .16, -.06], head=[-.02, .16, .10], waR=[0, .10, .16], waL=[.10, .10, .42], wcR=[-.10, 0, .12], wcL=[.20, 0, .20], tail1=[-.05, 0, .06], tail3=[0, .3, .05], feL=[0, 0, .10])
from wonder import wonder
wonder(K, trace='frost', power=tuple(HC), reach=.30)
K.save(tris=22000)
