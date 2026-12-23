# PAUSED (a preview only, never passed, not tested in the game). DONE: skeleton on four paws, kite pose, the skin between the paws as one dawn sky (Cloth, drawn in the pose), seven stars on bones veil0 to veil6, fur, ears, face with the morning in the eyes; second round of changes (wider kite, clearer face stripes, pointed plume) is written in.
# NEXT: look at hero, face and side of the second round (wide enough? mint at the feet? muzzle clean?), then W/try.sh (skin in the walk, tail as the string of the kite), then report. Last draft: W/sky_08_new/now.png.
"""SKY 08. SKITTERKITE, the night acrobat that holds the last hour before dawn between its paws. Size 0.8 m.
Power: the morning star on its breast, the brightest of the seven; when it drops, the other six hurry after it, Star Map / The Night Itself, Falling.

One idea: a small glider spread out as a square kite, and the skin between its four paws IS the sky before sunrise: plum night at the hands, rose and peach at the belly, a line of mint at the feet, where the sun is about to come up.
Real animal, still readable at once: sugar glider and colugo, by the skin from wrist to ankle, the flat wide head with the eyes at its corners, the black stripes, the plume of a tail.
What cannot be: seven stars hang a finger's width in front of the skin. They have bones of their own and always arrive a moment late.
Motif: the square kite. Big: the skin. Medium: the head, a flat kite as well. Small: the blaze on the brow.
Colour: 60 plum and smoke, 30 rose, peach and lemon, 10 mint; only the stars and the edge of the morning shine. No blue and no white."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from skykit2 import *
from magickit2 import Cloth, posed, follow, face, unpose, coatof, p_locks, nz, R3, disc, catmull, gauss
from fairykit2 import lid_line
K = Sky('sky_08'); b = K.b; B = b.bone; K.alive = .05; K.shade = (.66, .50, .70); K.headtex = K.bodytex = 'fur'; K.headr = .22; RG = np.random.default_rng(8); hx = hexc
# ============================================================ skeleton: crouched on four paws, as it runs
H = .66; HC = V(0, .425, .270); K.H, K.hc, K.S, K.L = H, HC, .33, .2; h = K.h; e, c = K._e, K._c
AR = [V(.070, .325, .095), V(.252, .250, .030), V(.262, .040, .175)]; LG = [V(.066, .300, -.150), V(.245, .245, -.070), V(.240, .042, -.255)]
TAIL = [V(0, .305, -.245), V(0, .315, -.430), V(0, .385, -.600), V(0, .520, -.690), V(0, .680, -.700), V(0, .820, -.620), V(0, .900, -.490)]; K.tail = TAIL
B('root', None, [0, 0, 0]); B('hips', 'root', V(0, .300, -.160)); B('spine', 'hips', V(0, .310, -.070)); B('chest', 'spine', V(0, .322, .025)); B('neck', 'chest', V(0, .345, .125)); B('head', 'neck', V(0, .385, .190)); B('jaw', 'head', h(0, -.06, .06)); K.nk = [V(0, .345, .125), HC]; K.nb = K.nk[0]
for i in range(6): B(f'tail{i}', f'tail{i - 1}' if i else 'hips', TAIL[i])
for n, par, J in (('f', 'chest', AR), ('b', 'hips', LG)):
    q = par
    for k, j in zip('abc', J): K.pair(n + k, q, j); q = n + k
b.ell('hips', V(0, .298, -.165), [.094, .090, .100], .06); b.ell('spine', V(0, .305, -.060), [.092, .086, .110], .06); b.ell('chest', V(0, .322, .050), [.092, .088, .105], .06); b.cap('neck', V(0, .335, .090), V(0, .400, .215), .084, .098, .06)
for (n, J, r) in (('f', AR, (.046, .031, .020)), ('b', LG, (.062, .034, .021))):
    b.cap(n + 'aR', J[0], J[1], r[0], r[1], .04); b.cap(n + 'bR', J[1], J[2], r[1], r[2], .016)
FING = []
for n, J, L_, w0 in (('f', AR, .078, 1.), ('b', LG, .092, 1.1)):      # small hands with round pads, spread like stars
    o = J[2]; m = o + V(0, -.012, .030); b.slab(n + 'cR', o, m, .021, .025 * w0, V(0, 1, 0), .62, .014)
    for i, a in enumerate((-58, -22, 4, 30, 62)):
        d = V(np.sin(rad(a)), 0, np.cos(rad(a))); l = L_ * (.70, .94, 1., .90, .66)[i]; p = m + d * .012; q = m + d * l * .55 + V(0, .010, 0); t = V(*(m + d * l)); t[1] = .012; b.cap(n + 'cR', p, q, .0115, .0098, .008); b.cap(n + 'cR', q, t, .0098, .0088, .005); b.ell(n + 'cR', t, [.0125, .0092, .0125], .004); FING.append(t); K.claws.append((n + 'cR', t + d * .008 + V(0, .004, 0), d, .62))
TV = catmull(TAIL, 31)
for i in range(30): b.cap(f'tail{min(5, i // 5)}', TV[i], TV[i + 1], lerp(.046, .016, (i / 30) ** .8), lerp(.046, .016, ((i + 1) / 30) ** .8), .02)
# ============================================================ head: a flat wide kite, an eye at either corner, a short pointed nose
e('head', (0, .030, -.030), (.245, .165, .215), .07); e('head', (0, .085, .060), (.150, .085, .130), .07); e('head', (.165, .020, .065), (.112, .118, .110), .07); e('head', (.115, -.075, .060), (.095, .070, .115), .06)
c('head', (0, .015, .150), (0, -.045, .315), .088, .040, .07); e('head', (.026, -.068, .285), (.038, .032, .050), .022); e('head', (0, -.030, .338), (.021, .015, .017), .012); e('jaw', (0, -.112, .185), (.060, .034, .110), .035)
def eyepaint(x, y):
    """Night in the eye, and low in it the first line of morning."""
    S = x.shape; dx, dy = x, y; r = np.hypot(dx, dy) / .97; an = np.arctan2(dy, dx); st = noise3(np.stack([np.cos(an) * 3, np.sin(an) * 3, r * .4], 2).reshape(-1, 3), 5., 3).reshape(S) - .5
    q = np.clip((-dy - .10 + .16 * dx * dx) / .74 + .10 * st, 0, 1); C = ramp(['#1a0a26', '#2c1038', '#74285a', '#d8586a', '#ff9f62', '#ffdf8a'], q.ravel()).reshape(*S, 3); C = C * (1 + .5 * st)[..., None]; C = mix(C, hx('#0b0412'), smooth(.62, .46, np.hypot(dx, dy - .06))); C = mix(C, hx('#12061a'), smooth(.86, 1.0, r)); E = C * (.42 * q * smooth(1., .8, r) * smooth(.46, .62, np.hypot(dx, dy - .06)))[..., None]
    o, g = alive(C, C * .03 + E, x, y, iris=(0., 0., .97), pupil=(.50, .50), calm=.3, glow=.4, top=.55, light=(-.28, .30), shadow=1., glint=0.)
    for px, py, pr, a in ((-.30, .36, .150, .95), (.26, -.10, .050, .45)): k = a * smooth(pr * 1.2, pr * .55, np.hypot(x - px, y - py)); o[..., :3] = mix(o[..., :3], hx('#fff3e2'), k); g[..., :3] = g[..., :3] + k[..., None] * .5
    return o, g
K.eyerim = -.05; K.eyeball((.200, .030, .110), (.70, .10, .70), -8, .122, 1.18, [(-.98, -.06), (-.82, .44), (-.42, .80), (.10, .90), (.62, .70), (.94, .26), (.96, -.24), (.66, -.70), (.12, -.92), (-.46, -.80), (-.84, -.48)], sink=-.030, hollow=(1.20, 1.15, .55), lift=.36, rim=(.0095, .0150), paint=eyepaint); K.freeze(); eye = K.ball_
# ============================================================ the pose: a kite that stands in the wind, belly to you, held to the ground by its own tail
YAW = rad(14); FH = V(np.sin(YAW), 0, np.cos(YAW)); CAM = unit(V(.5, .16, .87)); ax0 = unit(Y_ * .945 + FH * .33); dn0 = -unit(FH * .945 - Y_ * .33); sd0 = np.cross(dn0, ax0)
def turned(a): a = rad(a); return ax0 * np.cos(a) + sd0 * np.sin(a)
A1, A2, A3 = turned(-26), turned(-17), turned(-6)      # hips swing one way, breast the other
face(K, 'hips', A1, dn0); face(K, 'spine', A2, dn0); face(K, 'chest', A3, dn0); HF = unit(CAM * V(.86, 0, 1) - Y_ * .10); hs = unit(np.cross(Y_, HF)); face(K, 'neck', unit(A3 * .62 + HF * .55), unit(dn0 * .6 + Y_ * .5)); face(K, 'head', HF, Y_ * np.cos(rad(13)) + hs * np.sin(rad(13)))
bel = -dn0; sdc = np.cross(dn0, A3); sdh = np.cross(dn0, A1); out = lambda s_, sd, ax, a, f=0.: unit(sd * s_ * np.cos(rad(a)) + ax * np.sin(rad(a)) + bel * f)
for s_, S_, a1, a2, l1, l2 in ((1, 'R', 24, 44, -20, -42), (-1, 'L', 14, 34, -26, -48)):
    m = V(s_, 1, 1); J = [p * m for p in AR]; J2 = [p * m for p in LG]
    for nm, Q, d1, d2, sd, ax in (('f', J, a1, a2, sdc, A3), ('b', J2, l1, l2, sdh, A1)):
        u1, u2 = out(s_, sd, ax, d1, .16), out(s_, sd, ax, d2, .02); follow(K, [nm + 'a' + S_, nm + 'b' + S_], Q, [V(0, 0, 0), u1, u1 + u2]); face(K, nm + 'c' + S_, out(s_, sd, ax, d2 + (8 if nm == 'f' else -4), .10), dn0)
TW = [V(0, 0, 0), V(-.08, -.16, -.03), V(-.10, -.32, .00), V(-.02, -.46, .06), V(.12, -.55, .13), V(.27, -.54, .19), V(.35, -.42, .22)]; follow(K, [f'tail{i}' for i in range(6)], TAIL, TW); K.lift = 0.
M = posed(K); at = lambda n, p: M[n][:3, :3] @ np.asarray(p, float) + M[n][:3, 3]
# ============================================================ the skin between the paws, drawn as it hangs in the picture
C = Cloth(K); O0 = (at('hips', V(0, .3, -.2)) + at('chest', V(0, .322, .05))) / 2; KS = .62      # middle of the kite and half its size
kx, ky = np.cross(dn0, ax0), ax0; plan = lambda P: (((P - O0) @ kx) / KS, ((P - O0) @ ky) / KS)
line = lambda Q, n: catmull(Q, 60)[np.linspace(0, 59, n).round().astype(int)]
def weights(own):
    """own: list of (bone, weights array)"""
    return [(q, w.ravel()) for q, w in own]
EDGE = []
def sail(s_):
    S_ = 'R' if s_ > 0 else 'L'; m = V(s_, 1, 1); nu, nv = 15, 21; u = np.linspace(0, 1, nu)[:, None]; v = np.linspace(0, 1, nv)[None]
    sh, el, wr = at('fa' + S_, AR[0] * m), at('fb' + S_, AR[1] * m), at('fc' + S_, (AR[2] + V(0, 0, .012)) * m); hi, kn, an = at('ba' + S_, LG[0] * m), at('bb' + S_, LG[1] * m), at('bc' + S_, (LG[2] + V(0, 0, .012)) * m)
    top, bot = catmull([sh, el, wr], nu), catmull([hi, kn, an], nu); f1, f2 = at('chest', V(.050 * s_, .315, .10)), at('hips', V(.050 * s_, .29, -.21)); fl = catmull([f1, at('spine', V(.062 * s_, .30, -.07)), f2], nv); mid = lerp(wr, an, .5); inn = unit(O0 - mid); eg = np.array([lerp(wr, an, q) + inn * .085 * (4 * q * (1 - q)) ** .8 for q in np.linspace(0, 1, nv)])
    tp, bt, fl, eg = top[:, None], bot[:, None], fl[None], eg[None]; U, W_ = u[..., None], v[..., None]; P = (1 - W_) * tp + W_ * bt + (1 - U) * fl + U * eg - ((1 - U) * (1 - W_) * top[0] + U * (1 - W_) * top[-1] + (1 - U) * W_ * bot[0] + U * W_ * bot[-1])
    bul = np.sin(PI * v) ** .8 * np.sin(PI * np.clip(u * .80 + .10, 0, 1)); P = P + dn0 * (.080 * bul)[..., None] + dn0 * (.010 * np.sin(v * PI * 5 + u * 2) * smooth(.3, 1, u))[..., None]      # the wind stands in it
    arm = [('fa' + S_, 1 - smooth(.28, .62, u)), ('fb' + S_, smooth(.28, .62, u) * (1 - .5 * smooth(.90, 1., u))), ('fc' + S_, .5 * smooth(.90, 1., u))]; leg = [('ba' + S_, 1 - smooth(.28, .62, u)), ('bb' + S_, smooth(.28, .62, u) * (1 - .5 * smooth(.90, 1., u))), ('bc' + S_, .5 * smooth(.90, 1., u))]
    kv = smooth(.06, .94, v); bd = np.clip((1 - u) ** 1.6 * np.maximum(np.sin(PI * v) ** .5, 1 - 3 * u), 0, 1); w = [(n, q * (1 - kv) * (1 - bd)) for n, q in arm] + [(n, q * kv * (1 - bd)) for n, q in leg] + [('chest', bd * (1 - smooth(.15, .5, v))), ('spine', bd * smooth(.15, .5, v) * (1 - smooth(.5, .9, v))), ('hips', bd * smooth(.5, .9, v))]
    EDGE.append((P[-1], P[-1] - P[-3], [(n, np.broadcast_to(q, (nu, nv))[-1]) for n, q in w], 'e')); return P, [(n, np.broadcast_to(q, (nu, nv))) for n, q in w]
def apron(s_):      # and between ankle and tail
    S_ = 'R' if s_ > 0 else 'L'; m = V(s_, 1, 1); nu, nv = 13, 9; u = np.linspace(0, 1, nu)[:, None]; v = np.linspace(0, 1, nv)[None]; hi, kn, an = at('ba' + S_, LG[0] * m), at('bb' + S_, LG[1] * m), at('bc' + S_, LG[2] * m); leg_ = catmull([hi, kn, an], nu); t0, t1 = at('hips', V(0, .30, -.24)), at('tail0', V(0, .315, -.44)); tl = catmull([t0, lerp(t0, t1, .5), t1], nu); inn = unit(t0 - lerp(an, t1, .5)); P = leg_[:, None] * (1 - v[..., None]) + tl[:, None] * v[..., None] + inn * (.055 * np.sin(PI * v) * u ** 2)[..., None] + dn0 * (.035 * np.sin(PI * v) * np.sin(PI * u * .8))[..., None]
    k = smooth(0, 1, v); w = [('ba' + S_, (1 - smooth(.28, .62, u)) * (1 - k)), ('bb' + S_, smooth(.28, .62, u) * (1 - k)), ('hips', k * (1 - smooth(.3, .9, u))), ('tail0', k * smooth(.3, .9, u))]; EDGE.append((P[-1], P[-1] - P[-3], [(n, np.broadcast_to(q, (nu, nv))[-1]) for n, q in w], 'a')); return P, [(n, np.broadcast_to(q, (nu, nv))) for n, q in w]
STARS = [(0, 0, 0, 1.6), (-1, .80, .16, 1.05), (-1, .42, .46, .80), (-1, .82, .78, .95), (1, .50, .74, .85), (1, .84, .46, 1.1), (1, .56, .20, .80)]; WAY = [1, 2, 3, None, 2, 0, 5, 6, None, 0, 4]
def sky(u, v):
    """The hour before sunrise. u, v: -1 .. 1 over the whole kite, v up."""
    y = v + .10 * u + .05 * (nz(v, u, 1.2, 1.6, 3) - .5); q = (y + .80) / 1.55; cl = nz(v, u + .8 * v, 9, 1.7, 5) - .5; c_ = R3(['#a6f0cc', '#f4f3a0', '#ffd47e', '#ffa873', '#f47d86', '#c65a94', '#8a4296', '#592c7a', '#3a1c58', '#2a1344'], (q - .03) * 1.0); k = smooth(.04, .26, cl) * smooth(.98, .60, q) * smooth(.05, .2, q); c_ = mix(c_, R3(['#fff4b8', '#ffd09a', '#ff9a90', '#d870a4', '#7a4090'], q * 1.15), .72 * k); k2 = smooth(.02, .22, nz(v + .03, u + .8 * v, 9, 1.7, 5) - .5) * (1 - k) * smooth(.95, .5, q); c_ = c_ * (1 - .16 * k2)[..., None]; return c_, q
def dots(u, v, c_, g, big=1.):
    r = np.random.default_rng(4)
    for _ in range(70):
        a, z = r.uniform(-1, 1), r.uniform(-.1, 1.); s_ = r.uniform(.004, .009); k = np.exp(-((u - a) ** 2 + (v - z) ** 2) / s_ ** 2) * smooth(-.1, .5, z); c_ = mix(c_, hx('#ffe9c0'), .9 * k); g = g + (k * .5)[..., None] * hx('#ffe9c0')
    return c_, g
def paint_sky(t, x):
    u, v = 2 * x - 1, 1 - 2 * t; c_, q = sky(u, v); g = c_ * (.10 + .34 * smooth(.42, .05, q))[..., None]; c_, g = dots(u, v, c_, g); last = None
    for i in WAY:      # the map it has learnt by heart: fine dotted lines from star to star
        if i is None: last = None; continue
        p = np.array(STARS[i][:2])
        if last is not None: d = p - last; l = np.hypot(*d); s_ = ((u - last[0]) * d[0] + (v - last[1]) * d[1]) / l; o = np.abs((u - last[0]) * d[1] - (v - last[1]) * d[0]) / l; k = smooth(.0052, .0026, o) * smooth(.07, .09, s_) * smooth(l - .07, l - .09, s_) * smooth(.30, .20, np.abs((s_ / .030) % 1 - .5)); c_ = mix(c_, hx('#fff2c4'), .85 * k); g = g + (k * .35)[..., None] * hx('#fff2c4')
        last = p
    for X, Y, z in STARS: k = np.exp(-((u - X) ** 2 + (v - Y) ** 2) / (.085 * z) ** 2); c_ = mix(c_, hx('#ffdf9a'), .45 * k); g = g + (.22 * k)[..., None] * hx('#ffd890')      # each star lights the skin behind it
    a = np.arctan2(v, u); f = nz(np.hypot(u, v), a, 1.2, 7, 9) - .5; c_ = c_ * (1 + .22 * f)[..., None]; return c_, 1, g, .8 * f
def paint_back(t, x):
    u, v = 2 * x - 1, 1 - 2 * t; c_, q = sky(u, v); a = np.arctan2(v, np.abs(u)); r = np.hypot(u, v); st = nz(r, a, 5, 46, 11, 3) - .5; k = R3(['#c98a72', '#9a5a72', '#6a3a68', '#472654', '#2f1840'], (q - .05) * 1.1) * (1 + .9 * st)[..., None]; g = c_ * .03
    for X, Y, z in STARS: s_ = np.exp(-((u - X) ** 2 + (v - Y) ** 2) / (.045 * z) ** 2); k = mix(k, hx('#ffcf86'), .55 * s_); g = g + (.18 * s_)[..., None] * hx('#ffcf86')      # they shine through from the other side
    return k, 1, g, 2.5 * st
C.pic('dawn', 1024, 1024, paint_sky, blend=False, double=False, rough=.8, bump=.7); C.pic('dusk', 1024, 1024, paint_back, blend=False, double=False, rough=.85, bump=.6)
SK = {q: sail(q) for q in (1, -1)}; SK2 = {q: apron(q) for q in (1, -1)}; ON = [O0 + ky * .03 + bel * .02 if q == 0 else SK[q][0][int(round(u * 14)), int(round(v * 20))] for q, u, v, z in STARS]; STARS = [(float(plan(p[None])[0][0]), float(plan(p[None])[1][0]), z[3]) for p, z in zip(ON, STARS)]; print('stars', np.round(STARS, 2).tolist(), 'kite', [np.round([q.min(), q.max()], 2) for q in plan(np.vstack([SK[1][0].reshape(-1, 3), SK[-1][0].reshape(-1, 3), SK2[1][0].reshape(-1, 3), SK2[-1][0].reshape(-1, 3)]))])
for fn in (SK, SK2):
    for s_ in (1, -1):
        P, w = fn[s_]; X, Y = plan(P); n_ = np.cross(P[6, 5] - P[6, 4], P[7, 4] - P[6, 4]) @ bel; fl_ = n_ < 0; C.sheet('dawn', P + bel * .0025, .5 - Y / 2, .5 + X / 2, w, posed=True, flip=fl_); C.sheet('dusk', P - bel * .0025, .5 - Y / 2, .5 + X / 2, w, posed=True, flip=not fl_)
# ============================================================ seven stars, each on a bone of its own
def p_star(t, x):
    u, v = 2 * x - 1, 1 - 2 * t; a, d = np.abs(u), np.abs(v); r = np.hypot(u, v); ray = np.exp(-a * 4.4 - (d * 20 / (1.05 - a).clip(.1)) ** 1.3) + np.exp(-d * 4.4 - (a * 20 / (1.05 - d).clip(.1)) ** 1.3); co = np.exp(-(r / .135) ** 2.6); ha = .34 * np.exp(-(r / .34) ** 2); al = np.clip(1.2 * co + .95 * ray + ha, 0, 1) * smooth(1., .82, r); c_ = mix(R3(['#ffe07a', '#ffb95a', '#ff9a6a'], r * 1.3), hx('#fff8dc'), np.clip(co * 1.1 + .5 * ray, 0, 1)); return c_, al, c_ * np.clip(.35 + .75 * co, 0, 1)[..., None]
C.pic('star', 256, 256, p_star, blend=True, double=True, rough=.9)
SPOT = {}
for i, (X, Y, z) in enumerate(STARS):
    par = 'chest' if i == 0 else ('fb' if Y > .0 else 'bb') + ('R' if X > 0 else 'L'); p = ON[i] + bel * (.110 if i == 0 else .035); nm = f'veil{i}'; B(nm, par, unpose(K, par, p, M)); P, t, x = disc(p, bel, .082 * z, seg=8, k=2, u=ky); C.sheet('star', P, t, x, nm, posed=True); SPOT[i] = p
PW = unpose(K, 'chest', SPOT[0], M)
# ============================================================ ears: large, thin, never both at work on the same sound
def p_ear(t, x):
    u = 2 * x - 1; c_ = R3(['#6a2848', '#c0586a', '#f2927a', '#ffc48e'], 1.1 * np.exp(-((u / .75) ** 2 + ((t - .55) / .40) ** 2)) + .16 * (nz(t, x, 5, 5, 71) - .5)); ve = np.zeros(t.shape)
    for k_ in (-.72, -.42, -.12, .18, .50, .78): m_ = k_ * smooth(0, .9, t) ** .8 + .05 * np.sin(t * 7 + k_ * 9); ve = np.maximum(ve, np.exp(-((u - m_) / (.026 * (1.15 - .8 * t))) ** 2) * smooth(.04, .15, t) * smooth(.95, .7, t))
    c_ = mix(c_, hx('#9a3458'), .50 * ve); ed = np.maximum(np.abs(u), 2 * t - 1); c_ = mix(c_, hx('#34183e'), .9 * smooth(.76, .97, ed)); c_ = c_ * (1 - .55 * smooth(.22, .0, t))[..., None]; return c_, 1, c_ * (.26 * np.exp(-((u / .7) ** 2 + ((t - .58) / .36) ** 2)))[..., None], 2 * ve
def p_earb(t, x): u = 2 * x - 1; st = nz(t, x, 6, 34, 5, 3) - .5; c_ = R3(['#2f183c', '#5a3158', '#8a4e68'], np.exp(-((u / .8) ** 2 + ((t - .5) / .45) ** 2))) * (1 + .6 * st)[..., None]; return c_, 1, c_ * .06, 1.5 * st
C.atlas('ear', 768, 512, dict(earin=(0, 0, .6, 1, p_ear), earout=(.6, 0, 1, 1, p_earb)), blend=False, double=False, rough=.75, bump=.6)
def ear(s_, D, Fw, L_, fold):
    nm = 'ear' + ('R' if s_ > 0 else 'L'); A_ = h(.150 * s_, .130, -.075); D = unit(V(*D) * V(s_, 1, 1)); Fw = V(*Fw) * V(s_, 1, 1); Fw = unit(Fw - D * (Fw @ D)); S1 = np.cross(D, Fw); B(nm, 'head', A_); m_, n_ = 23, 13; te, xe = np.linspace(0, 1, m_), np.linspace(-1, 1, n_); wd = pch([0, .12, .32, .58, .80, .93, 1], [.42, .70, .96, 1., .76, .42, .05])(te) * .140 * H; ce = A_ + D * ((te - .12) * L_ * H)[:, None] - Fw * (.16 * L_ * H * np.sin(te * PI * .5) ** 2 * fold)[:, None]
    def g(off): x = xe[None]; dep = .50 * wd[:, None] * np.abs(x) ** 2.2; rag = .004 * np.sin(te[:, None] * 17 + x * 3) * np.abs(x) ** 6; return ce[:, None] + S1 * (wd[:, None] * x * (1 - .1 * np.abs(x)) + rag)[..., None] + Fw * (dep + off * (1 - np.abs(x) ** 6))[..., None]
    G1, G2 = g(0.), g(-.006); fl_ = np.cross(G1[11, 7] - G1[11, 6], G1[12, 6] - G1[11, 6]) @ Fw < 0; C.sheet('earin', G1, te[:, None], (xe[None] + 1) / 2, nm, flip=fl_); C.sheet('earout', G2, te[:, None], (xe[None] + 1) / 2, nm, flip=not fl_)
ear(1, (.62, .80, -.10), (.25, .0, 1), .50, .5); ear(-1, (.95, .34, -.25), (.35, .35, .9), .50, 1.1)
# ============================================================ fur
BR = dict(back=('#2a1538', '#5a3260', '#94607e'), side=('#4a2650', '#8a4e78', '#c88a94'), belA=('#7a3a68', '#b8688a', '#eaa0a0'), belB=('#c0626e', '#f2947e', '#ffc79a'), belC=('#d88a62', '#ffc27e', '#fff0ae'), face=('#c07a66', '#f0b488', '#ffe0b0'), dark=('#140920', '#241030', '#3c1e48'), limb=('#34183e', '#5c3058', '#8c5670'), tlA=('#2a1538', '#5a3260', '#a06a86'), tlB=('#4a2650', '#a05a80', '#f0a08e'), tlC=('#a85a74', '#ffb482', '#fff2b0'), edge=('#4a2650', '#a8607e', '#ffc692'))
cells = {}
for i, (k_, q_) in enumerate(BR.items()):
    for j in range(2): cells[f'{k_}{j}'] = (i / 12, j / 2, (i + 1) / 12, (j + 1) / 2, p_locks(*q_, seed=3 + i * 5 + j, n=19 if k_ in ('face', 'dark') else 17, var=.16, broad=.95, cut=.62 if k_[:2] in ('fa', 'da', 'tl', 'ed') else .34))
C.atlas('fur', 2048, 768, cells, rough=.9, bump=.5); FL = np.random.default_rng(11)
def seg(P, a, z): d = z - a; t = np.clip((P - a) @ d / (d @ d), 0, 1); return t, np.linalg.norm(P - a - d * t[:, None], axis=1)
e0 = lambda P: poly((P - eye['c']) @ eye['u'] / eye['z'], (P - eye['c']) @ eye['v'] / eye['z'], eye['shape'])
def stripe(q):      # two black bands from the nose through the eyes to the ears, one over the crown
    x, y, z = np.abs(q[:, 0]), q[:, 1], q[:, 2]; cx = np.interp(z, [-.25, -.05, .10, .24, .34], [.19, .215, .195, .078, .030]); wd = np.interp(z, [-.25, -.05, .10, .24, .34], [.045, .070, .105, .026, .008]); a = smooth(1.15, .85, np.abs(x - cx) / wd) * np.where(z > .16, smooth(-.055, -.035, y), smooth(-.12, -.08, y)); m = smooth(1.2, .8, x / np.interp(z, [-.25, .02, .15], [.040, .026, .003])) * smooth(.06, .10, y) * smooth(.15, .11, z); return np.maximum(a, m)
def ishead(P): return (P - V(0, .375, .200)) @ unit(V(0, .55, .83)) > 0
def fsize(P): q = (P - HC) / H; hd = ishead(P); tl = P[:, 2] < -.33; return np.where(hd, np.where(q[:, 2] > .04, .0125, .0175), np.where(tl, .024, np.where(P[:, 0] > .115, .017, .021)))
def rule(P, n):
    q = (P - HC) / H; hd = ishead(P); N_ = len(P); vs = FL.random(N_); d = np.tile(V(0, -.25, -1.), (N_, 1)); L = np.full(N_, .066); w = np.full(N_, .021); lift = np.full(N_, .16); z = P[:, 2]; und = -n[:, 1]; key = np.where(und < -.35 + .3 * vs, 'back', np.where(und < .25 + .3 * vs, 'side', np.where(z > .03 + .06 * vs, 'belA', np.where(z > -.13 + .08 * vs, 'belB', 'belC')))).astype('<U8')
    for J, nb in ((AR, 'f'), (LG, 'b')):
        t1, d1 = seg(P, J[0], J[1]); t2, d2 = seg(P, J[1], J[2]); on = (np.minimum(d1, d2) < .058) & (P[:, 0] > .095) & ~hd; up = d1 < d2; dl = np.where(up[:, None], unit(J[1] - J[0]), unit(J[2] - J[1])); d = np.where(on[:, None], dl, d); L = np.where(on, np.where(up, .050, .040 * (1.1 - .5 * t2)), L); w = np.where(on, .014, w); key = np.where(on, np.where(up & (vs > .5), 'side', 'limb'), key); L = np.where(on & ~up & (t2 > .90), 0, L)
    L = np.where((P[:, 1] < .062) & ~hd, 0, L); hz = np.c_[np.sign(q[:, 0] + 1e-6) * .35, np.full(N_, -.10), np.full(N_, -1.)]; ed = e0(P) * ((P - eye['c']) @ eye['d'] > 0) + 9. * ((P - eye['c']) @ eye['d'] <= 0); rd = unit3(P - eye['c'] - eye['d'] * .02); near = smooth(.7, .1, ed)[:, None]; hz = hz * (1 - near) + (rd * .8 + V(0, 0, -.5)) * near; LH = np.interp(q[:, 2], [-.25, -.05, .12, .24, .34], [.078, .060, .034, .022, .014]); ck = smooth(-.02, -.10, q[:, 1]) * smooth(.12, .0, q[:, 2]); LH = LH * (1 + .5 * ck); LH = np.where(ed < .75, np.minimum(LH, .026), LH); LH = np.where((ed < .06) | (q[:, 2] > .335) | ((np.abs(q[:, 1] + .030) < .020) & (np.abs(q[:, 0]) < .028) & (q[:, 2] > .29)), 0, LH); sk = np.where(ed < .30, 1., stripe(q)); kh = np.where(sk > .35 + .3 * vs, 'dark', np.where((q[:, 2] < -.10) & (q[:, 1] > .0), 'back', 'face'))
    L = np.where(hd, LH, L); d = np.where(hd[:, None], hz, d); key = np.where(hd, kh, key); w = np.where(hd, np.clip(LH * .36, .0062, .020), w); lift = np.where(hd, .07 + .10 * ck, lift); ti, dt = cKDTree(TV).query(P)[::-1]; tl = (z < -.300) & (dt < .07); TT = unit3(np.gradient(TV, axis=0)); L = np.where(tl, np.interp(ti, [0, 5, 14, 24, 30], [.07, .130, .200, .190, .130]), L); w = np.where(tl, np.interp(ti, [0, 8, 30], [.024, .036, .036]), w); d = np.where(tl[:, None], TT[ti], d); lift = np.where(tl, np.interp(ti, [0, 6, 20, 30], [.18, .60, .70, .18]), lift); g_ = ti / 30 + .18 * (vs - .5); key = np.where(tl, np.where(g_ < .45, 'tlA', np.where(g_ < .78, 'tlB', 'tlC')), key)
    return dict(L=L, w=w, d=d, lift=lift, key=np.array([k_.strip() + str(int(r_ > .5)) for k_, r_ in zip(key, FL.random(N_))]))
coatof(K, C, K.base, fsize, rule, res=.0085, order=lambda P: np.where(ishead(P), 10 + P[:, 2], np.where(P[:, 2] < -.3, -P[:, 2] - 5, P[:, 1])))
for i in range(26):      # the plume runs out in a point
    a = i * 2.4; o = V(np.cos(a), np.sin(a) * .8, 0); T_ = unit(TV[30] - TV[27]); o = unit(o - T_ * (o @ T_)); p = TV[30 - i % 5] + o * .012; d_ = unit(T_ + o * (.10 + .10 * (i % 3))); sd = unit(np.cross(d_, o)); L_ = .15 + .05 * (i % 4) / 3; g = np.array([[p + d_ * L_ * q + sd * .030 * x_ - o * (.25 * L_ * q * q * .3) for x_ in (-1, 0, 1)] for q in (0, .33, .66, 1.)]); C.sheet('tlC' + str(i % 2), g, np.linspace(0, 1, 4)[:, None], np.array([[0., .5, 1.]]), 'tail5', flip=False)
# ---- a soft fringe round the kite
for P0, D0, W0, kd in EDGE:
    l = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P0, axis=0), axis=1))]; m_ = int(l[-1] / .0135); I = lambda A, s: np.stack([np.interp(s, l, A[:, k]) for k in range(3)], -1)
    for i in range(m_):
        s = (i + .5) / m_ * l[-1]; p = I(P0, s); o = unit(I(D0, s)); t_ = unit(I(P0, min(l[-1], s + .01)) - I(P0, max(0, s - .01))); f = unit(o - t_ * (o @ t_) + t_ * RG.uniform(-.35, .35) + ky * -.25); L_ = RG.uniform(.032, .052); sd = unit(np.cross(f, bel)); g = np.array([[p + f * (L_ * a - .012) + sd * .0115 * x_ + dn0 * .006 * a * a for x_ in (-1, 0, 1)] for a in (0, .5, 1.)]); C.sheet('edge' + str(i % 2), g, np.array([[0.], [.5], [1.]]), np.array([[0., .5, 1.]]), [(n, float(np.interp(s, l, q))) for n, q in W0], posed=True)
K.pal('claw', ['#4a2444', '#24102c'], rough=.6); K.claw(.62); K.pal('whisk', ['#24102c', '#5a3458', '#caa090'], rough=.8)
for i, (y, z, a, up_, l) in enumerate(((-.050, .275, 1.10, .30, .26), (-.062, .285, 1.0, .06, .30), (-.075, .270, 1.10, -.16, .28), (-.085, .255, 1.25, -.38, .22), (.115, .135, .55, .95, .16))): p, n = K.hit(h(.0, y, z), V(1, .0, .10) if i < 4 else V(.5, 1, .1), .3); d = unit(V(np.sin(a), up_, np.cos(a) * .7)); K.hard2([p - n * .003, p + d * l * H * .5, p + d * l * H + V(0, -.10 * l * H, -.12 * l * H)], [.0016, .0012, .0004], 'whisk', 'head', n=9, seg=5)
# ============================================================ skin under the fur
K.ball = eye
def m_rim(A, N, q, P): D = A - eye['c']; return .95 * smooth(.26, .06, e0(A)) * (D @ eye['d'] > 0) * (np.linalg.norm(D, axis=1) < 2.2 * eye['z']), '#1a0c26', 0.
nose = lambda A, N, q, P: (smooth(1.15, .85, np.linalg.norm((np.c_[np.abs(q[:, 0]), q[:, 1:]] - V(0, -.030, .346)) / V(.026, .018, .030), axis=1)), '#c04a66', .0)
mouth = lambda A, N, q, P: (np.maximum(smooth(.0060, .0025, np.abs(q[:, 1] + .082 + .16 * np.abs(q[:, 0]))) * smooth(.075, .055, np.abs(q[:, 0])), smooth(.0045, .002, np.abs(q[:, 0])) * smooth(-.085, -.080, q[:, 1]) * smooth(-.050, -.056, q[:, 1])) * smooth(.20, .25, q[:, 2]), '#3a1630', 0.)
strp = lambda A, N, q, P: (stripe(q) * ishead(P), '#1e0d2a', 0.)
fc = lambda A, N, q, P: (ishead(P) * smooth(-.18, -.05, q[:, 2]) * 1., '#eab088', 0.)
paws = lambda A, N, q, P: (smooth(.066, .040, P[:, 1]), '#a85670', 0.); TFG = cKDTree(np.array(FING)); pads = lambda A, N, q, P: (smooth(.018, .010, TFG.query(A)[0]), '#f09a84', .04)
belly = lambda A, N, q, P: (smooth(.1, .6, -N[:, 1]) * (A[:, 0] < .10) * (P[:, 1] > .15) * .95, ramp(['#e8a068', '#ee8c78', '#b0608a'], np.clip((P[:, 2] + .24) / .36, 0, 1)), 0.)
K.coat('#4a2850', '#5c3058', '#8a4e78', 'fur', .018, .8, marks=[belly, fc, strp, nose, mouth, paws, pads, m_rim], tone=.18, gap=.30, rough=.78)
from wonder import wonder
wonder(K, trace='stars', colors=['#4a2050', '#ff9f7a', '#fff2b0'], power=tuple(float(q) for q in PW), reach=.24)
if __name__ == '__main__': K.save(res=.0050, tris=30000, head_tex=1.8)
