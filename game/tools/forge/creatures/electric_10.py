"""ELECTRIC 10. ARACHNODE, the weaver at the exchange (DRAFT of the redesign).
A velvet midnight jumping spider with two large kind eyes and short strong furred legs. The wonder lies on it: its abdomen lifts behind it into a round shield of dark velvet
woven with threads of golden light, a sun that every call of the city runs into."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from electric_09_kit import *
K = Beast('electric_10'); GLOW = '#ffd24a'; F = Volt(K, ('#ffc21e', '#fff6c8')); g = np.random.default_rng(10)
H = .62; DC = V(0, 1.06, -.34); DR = .50
lg = lambda a, r1, r2, r3, up, mid: [(.17 * np.sin(np.radians(a)) + .04, .46, .08 + .19 * np.cos(np.radians(a))), (r1 * np.sin(np.radians(a)), up, .08 + r1 * np.cos(np.radians(a))), (r2 * np.sin(np.radians(a)), mid, .08 + r2 * np.cos(np.radians(a))), (r3 * np.sin(np.radians(a)), .030, .08 + r3 * np.cos(np.radians(a)))]
K.bug(head=((0, .640, .300), (.270, .235, .230), 0), thorax=((0, .540, .030), (.235, .190, .270), 0), abdomen=[((0, .620, -.270), (.135, .135, .160), 30)],
      legs=[lg(32, .44, .52, .58, .40, .17), lg(76, .54, .70, .80, .66, .27), lg(112, .52, .68, .78, .64, .27), lg(150, .52, .70, .82, .60, .26)], legr=(.082, .070, .052, .032), H=H, neck=.17, k=.03)
b, B = K.b, K.b.bone; h = K.h; K.hc = V(0, .640, .300)
b.ell('tail0', DC + V(0, 0, .0), V(DR, DR * .98, .105), .06); b.ell('tail0', DC + V(0, -.06, -.05), V(.30, .34, .17), .10); b.cap('tail0', V(0, .62, -.27), DC + V(0, -.28, -.03), .12, .11, .10)
for x in (.075,): b.ell('jaw', V(x - .026, .514, .506), V(.046, .034, .040), .050)
b.ell('head', V(.10, .80, .34), V(.10, .09, .09), .09)
PAWS = []
for i, (a, r3) in enumerate(((24, .58), (76, .80), (112, .78), (150, .82))):
    c = V(r3 * np.sin(np.radians(a)), .035, .08 + r3 * np.cos(np.radians(a))); d = unit(V(np.sin(np.radians(a)) * .6, 0, np.cos(np.radians(a)) * .6 + .7)); d = unit(V(np.sin(np.radians(a)), 0, np.cos(np.radians(a)))) if i == 0 else d; s_ = unit(np.cross(V(0, 1, 0), d)); PAWS.append((c, d, s_)); b.ell(f'l{i}cR', c, V(.040, .035, .039), .034)
    for q in (1, -1): b.ell(f'l{i}cR', c + d * .026 + s_ * q * .0165 - V(0, .011, 0), V(.021, .020, .021), .008)
K.freeze()
EG = unit(V(.24, .04, .97)); ER = .136
EC, _ = kind_eye(K, F, V(.136, .668, .36), EG, ER, ('#050c34', '#104a90', '#3fb4e4'), lid=('#0b1038', '#1c2670', '#3c4cac'), hi=50, lo=50, tilt=6, sink=.66, pupil=.60, look=(.14, .04, .99), iris_=.90, glow=.18)
e2 = unit(V(.82, .22, .52)); c2 = seat(K, V(.16, .72, .30), e2, .050, .9); ball_eye(F, 'eye2_', c2, e2, .050, ('#050c34', '#104a90', '#3fb4e4'), rim='#060a20', white='#0c1238', pupil=(.7, .7), size=1.1, glow=.35)
for n_ in ('eye_', 'eye2_'):      # one painted glint only: no second one from the studio lamps
    F.fns[n_] = (lambda f0: lambda p, t, x, P, N: (lambda c, h_, ro, em: (c, h_, 0 * ro + .62, em))(*f0(p, t, x, P, N)))(F.fns[n_])
# ---- a plasma globe in the woven web: a small white-violet core, fine forking discharges running out to the silk, left and right mirrored
gp = np.random.default_rng(12); SEG = []
def jag(a, b, n, amp, w0, w1):
    t = np.linspace(0, 1, n)[:, None]; d = b - a; q = np.array([-d[1], d[0]]) / (np.linalg.norm(d) + 1e-9); P_ = a + d * t + q * (gp.uniform(-1, 1, n) * amp * np.sin(np.pi * t[:, 0]) ** .5)[:, None]
    for k_ in range(n - 1): SEG.append((P_[k_], P_[k_ + 1], lerp(w0, w1, k_ / (n - 1)), lerp(w0, w1, (k_ + 1) / (n - 1))))
    return P_
at = lambda th, r: np.array([np.sin(th), np.cos(th)]) * r
for th in np.radians([14, 46, 79, 112, 146]):
    m_ = jag(at(th, .10), at(th + gp.uniform(-.09, .09), .90), 9, .075, .021, .007)
    for k_, sd in ((3, 1), (5, -1)): jag(m_[k_], at(th + sd * gp.uniform(.18, .28), gp.uniform(.66, .90)), 6, .050, .010, .0035)
    for sd in (-1, 0, 1): jag(m_[-1], at(th + sd * .11 + gp.uniform(-.03, .03), .915 + .02 * (sd == 0)), 3, .020, .009, .003)      # crackle where it meets the silk
def sun(P):
    d = P[:, :2] - DC[:2]; A = np.c_[np.abs(d[:, 0]), d[:, 1]] / DR; r = np.linalg.norm(A, axis=1); th = np.arctan2(A[:, 0], A[:, 1])
    core = np.full(len(A), 9.); halo_ = np.full(len(A), 9.)
    for a, b_, w0, w1 in SEG:
        ab = b_ - a; t = np.clip((A - a) @ ab / (ab @ ab + 1e-12), 0, 1); dd = np.linalg.norm(A - a - ab * t[:, None], axis=1) / (w0 + (w1 - w0) * t); core = np.minimum(core, dd)
    bolt = smooth(1.25, .55, core); glow_ = np.exp(-(core / 3.2) ** 2)
    step = np.pi / 8; u = th / step - np.floor(th / step + .5); web = smooth(.010, .003, np.abs(u) * step * r)
    for c in (.38, .58, .76): web = np.maximum(web, smooth(.013, .004, np.abs(r - c * (1 - .055 * (1 - (2 * u) ** 2)))))
    rim = smooth(.028, .010, np.abs(r - .935 + .03 * (1 - (2 * u) ** 2))); heart = smooth(.17, .08, r)
    on = (P[:, 2] < DC[2] + .24) * smooth(1.06, .96, r); return bolt * on, glow_ * on, np.maximum(web * .55, rim) * on, heart * on, np.exp(-(r / .26) ** 2) * on
velvet0 = lambda P: ramp(['#0d1140', '#1a2270', '#2c3aa0', '#4d62c8'], np.clip(.34 + .55 * (P[:, 1] - .5) + .5 * (noise3(P, 14., 3) - .5), 0, 1))
def velvet(P):      # fine fur painted stroke by stroke, short on the face
    A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; st_ = noise3(np.stack([(A[:, 0] - .12 * A[:, 1]) * 95, A[:, 1] * 17, A[:, 2] * 95], 1), 1., 2) - .5; fi = noise3(P, 150., 2) - .5; return np.clip(velvet0(P) * (1 + 1.15 * st_ + .55 * fi)[:, None], 0, 1)
def shield(P):
    bolt, glow_, web, heart, hal = sun(P); c = ramp(['#090a28', '#10134a', '#1c1a5e'], np.clip(.5 + noise3(P, 11., 3) - .5, 0, 1)); c = mix(c, hexc('#6a74d8'), web); c = mix(c, hexc('#8a5cff'), np.clip(glow_ * .75 + hal, 0, 1)); c = mix(c, hexc('#ece4ff'), bolt); c = mix(c, hexc('#ffffff'), heart); return c, np.clip(np.maximum.reduce([bolt, heart, glow_ * .55, hal * .7, web * .18]), 0, 1)
ond = lambda P: (np.linalg.norm(P[:, :2] - DC[:2], axis=1) < DR * 1.1) & (P[:, 2] < DC[2] + .22) & (P[:, 1] > .70)
F.fn('rim_', living(lambda P: mix(velvet(P), hexc('#4a38b0'), .4), .05, .10, lambda P, t, a: hexc('#a88cf4')[None] * (smooth(.45, 1., t) * .5)[:, None]))
def paw(A, P, c):      # the leg's own indigo runs down into the paw; only the two toes are violet velvet
    st_ = noise3(P * V(120, 30, 120), 1., 2) - .5; p_ = ramp(['#6a58b8', '#8a76cc', '#a692de', '#bcaaea'], np.clip(.55 + .5 * (noise3(P, 22., 3) - .5) + .9 * st_, 0, 1))
    for q, d, s_ in PAWS:
        r = A - q; f = r @ d + .012 * st_ + .006 * (noise3(P, 60., 2) - .5); near = smooth(.085, .060, np.linalg.norm(r, axis=1)); on = near * smooth(-.004, .040, f) * smooth(.090, .030, A[:, 1]); c = mix(c, p_, on); c = mix(c, hexc('#2c2468'), near * smooth(.0055, .0012, np.abs(r @ s_)) * smooth(.018, .034, r @ d) * smooth(.070, .042, A[:, 1]) * .9)
    return c
def legc(P): A = np.c_[np.abs(P[:, 0]), P[:, 1:]]; far = smooth(.34, .50, np.hypot(A[:, 0], A[:, 2] - .08)) * smooth(.80, .62, A[:, 1]); c = velvet(P); c = mix(c, hexc('#2fa8d0'), far * smooth(.55, .85, np.cos(A[:, 1] * 38) * .5 + .5) * smooth(.40, .20, A[:, 1]) * smooth(.075, .135, A[:, 1]) * .8); c = paw(A, P, c); face_ = smooth(1.7, .25, np.linalg.norm((A - V(.0, .508, .53)) / V(.084, .048, .085), axis=1)); c = mix(c, hexc('#7288cc'), face_ * .75); smile = smooth(.011, .004, np.abs(A[:, 1] - (.474 + 2.6 * (A[:, 0] - .028) ** 2))) * (A[:, 0] < .075) * (A[:, 2] > .49); c = mix(c, hexc('#141a4c'), smile); palp = smooth(1.3, .5, np.linalg.norm((A - V(.085, .45, .53)) / V(.070, .11, .09), axis=1)); return mix(c, hexc('#5868b0'), palp * .7)
F.fn('coat_', living(legc, .09, .12))
def two(v, f, pal, t, bone, mirror):
    for q, f_ in ((v, f), (v + unit(np.cross(v[f[0, 1]] - v[f[0, 0]], v[f[0, 2]] - v[f[0, 0]])) * -.0012, f[:, ::-1])): F.mesh(q, f_, pal, t, np.zeros(len(t)), bone, mirror)
F.fn('bolt_', lambda p, t, x, P, N: (np.tile(hexc('#6f66f0'), (len(t), 1)), 0 * t, 0 * t + .6, np.tile(hexc('#5c4ce0'), (len(t), 1))))
F.fn('core_', lambda p, t, x, P, N: (np.tile(hexc('#f4f0ff'), (len(t), 1)), 0 * t, 0 * t + .6, np.tile(hexc('#d8d0ff'), (len(t), 1))))
JP = [lg(32, .44, .52, .58, .40, .17), lg(76, .54, .70, .80, .66, .27), lg(112, .52, .68, .78, .64, .27), lg(150, .52, .70, .82, .60, .26)]
for i, pts in enumerate(JP):
    Q = [V(*q) for q in pts]
    for k_, name in ((1, 'a'), (2, 'b')):      # a soft ruff at knee and ankle
        T_ = unit(Q[k_ + 1] - Q[k_ - 1]); e1 = unit(np.cross(T_, V(0, 0, 1) if abs(T_[2]) < .9 else V(1, 0, 0))); e2 = np.cross(T_, e1)
        for m in range(22):
            a_ = 2 * np.pi * m / 22 + g.uniform(-.1, .1); o = e1 * np.cos(a_) + e2 * np.sin(a_); c_ = Q[k_] + T_ * g.uniform(-.05, .02); p_, n_ = K.hit(c_, o, .3); d = unit(T_ * 1. + n_ * .55 + g.normal(0, .12, 3)); w = unit(np.cross(d, n_)) * .012; L_ = g.uniform(.055, .095)
            two(np.array([p_ - n_ * .006 - w, p_ - n_ * .006 + w, p_ + d * L_ * .55 + w * .55, p_ + d * L_ * .55 - w * .55, p_ + d * L_]), np.array([[0, 1, 2], [0, 2, 3], [3, 2, 4]]), 'coat_', np.r_[.3, .3, .7, .7, 1.], f'l{i}{name}R', True)
    T_ = unit(Q[3] - Q[2]); o_ = V(Q[2][0], 0, Q[2][2] - .08); e1 = unit(o_ - T_ * (o_ @ T_)); e2 = np.cross(T_, e1)
    for y_, ph0, span in ((.178, -1.5, 1.7), (.140, -.2, 1.8)):      # static: fine arcs that creep round the leg in its band, never away from it
        fr = np.clip((Q[2][1] - y_) / (Q[2][1] - Q[3][1]), .16, .62); c_ = lerp(Q[2], Q[3], fr); P_, N_ = [], []
        for m, ph in enumerate(np.linspace(ph0, ph0 + span, 9)):
            p_, n_ = K.hit(c_ + T_ * (((-1) ** m) * .0075 + g.normal(0, .0035)), e1 * np.cos(ph) + e2 * np.sin(ph), .3); P_.append(p_); N_.append(n_)
        P_, N_ = np.array(P_), np.array(N_); ends_ = np.sin(np.linspace(0, np.pi, 9)) ** .7
        F.tube(P_ + N_ * .0022, .0026 * ends_ + .00005, 'bolt_', f'l{i}cR', seg=4, mirror=True, raw=True, cap=False)
        F.tube(P_ + N_ * .0046, .0010 * ends_ + .00002, 'core_', f'l{i}cR', seg=3, mirror=True, raw=True, cap=False)
# the hairs round the edge of the shield: many fine ones of uneven length, combed gently upward
for t in np.linspace(0, 2 * np.pi, 231)[:-1]:
    if np.sin(t) < -.80: continue
    for dz, ln, out_ in ((.040, .052, .965), (0., .070, .975), (-.040, .052, .965)):
        t_ = t + g.uniform(-.014, .014); d = V(np.cos(t_), np.sin(t_), 0); sw = V(-np.sin(t_), np.cos(t_), 0) * (1 if np.cos(t_) > 0 else -1); l = ln * g.uniform(.65, 1.3)
        p = DC + d * DR * out_ + V(0, 0, dz + g.uniform(-.008, .008)); e = unit(d + V(0, 0, dz * 3) + sw * .38 + g.normal(0, .09, 3)); q = unit(np.cross(e, V(0, 0, 1))) * .0085; m_ = p + e * l * .55 + sw * l * .03
        two(np.array([p - q, p + q, m_ + q * .55, m_ - q * .55, p + e * l + sw * l * .16]), np.array([[0, 1, 2], [0, 2, 3], [3, 2, 4]]), 'rim_', np.r_[0, 0, .5, .5, 1.], 'tail0', False)
K.coat('#2a3592', '#1d2672', '#171d5c', 'fur', .022, .5, marks=[lambda A, N, q, P: (np.ones(len(P)), legc(P), 0.), lambda A, N, q, P: (ond(P) * 1., shield(P)[0], shield(P)[1] * .8)], tone=.14, gap=.3, mouthc='#0a0c24')
K.pose = {'chest': [-.06, .05, 0], 'head': [-.04, .16, .06], 'tail0': [.06, 0, 0], 'l0aR': [-.04, 0, 0], 'l0aL': [-.02, 0, 0]}
wonder(K, trace='sparks', power=(0, 1.06, -.22), reach=.4)
from solid import solid; solid(K)
print('tris parts', sum(len(q_[0][1]) * (2 if q_[3] else 1) for q_ in K.parts))
F.save(res=.0062, tris=15000)
