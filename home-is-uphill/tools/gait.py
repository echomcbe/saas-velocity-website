# Turns recorded human movement into small loops the game can blend.
# Recordings: Open Motion Project by ACCAD / The Ohio State University, CC BY 3.0, https://accad.osu.edu/research/motion-lab/mocap-system-and-data (cut, averaged and re-fitted here)
# python gait.py bvhdir out.json
import sys, json, base64, numpy as np
from scipy.ndimage import gaussian_filter1d as gf
from scipy.signal import find_peaks
from scipy.interpolate import CubicSpline
from scipy.spatial.transform import Rotation as Ro
D_ = sys.argv[1] + '/'; nz = lambda a: a / (np.linalg.norm(a, axis=-1, keepdims=True) + 1e-9)
def R(ax, a): c, s = np.cos(a), np.sin(a); o = np.zeros_like(a); i = o + 1; return np.stack({ 0: [i, o, o, o, c, -s, o, s, c], 1: [c, o, s, o, i, o, -s, o, c], 2: [c, -s, o, s, c, o, o, o, i] }[ax], -1).reshape(*a.shape, 3, 3)
def load(f):
    L = open(D_ + f + '.bvh').read().split('\n'); names, off, par, st = [], [], [], []; ends = {}
    for n, l in enumerate(L):
        w = l.split()
        if not w: continue
        if w[0] in ('ROOT', 'JOINT'): par.append(st[-1] if st else -1); names.append(w[1]); st.append(len(names) - 1)
        elif w[0] == 'End': st.append(-9 - st[-1])
        elif w[0] == 'OFFSET':
            if st[-1] >= 0: off.append([float(v) for v in w[1:4]])
            else: ends[names[-9 - st[-1]]] = np.array([float(v) for v in w[1:4]]) / 100
        elif w[0] == '}': st.pop()
        elif w[0] == 'MOTION': m = n; break
    ft = float(L[m + 2].split()[-1]); D = np.array([[float(v) for v in l.split()] for l in L[m + 3:] if l.strip()]); off = np.array(off) / 100; P = np.zeros((len(D), len(names), 3)); G = np.zeros((len(D), len(names), 3, 3)); a = np.radians(D); c = 3
    for i, p in enumerate(par): Q = R(2, a[:, c]) @ R(0, a[:, c + 1]) @ R(1, a[:, c + 2]); c += 3; P[:, i] = D[:, :3] / 100 if p < 0 else P[:, p] + G[:, p] @ off[i]; G[:, i] = Q if p < 0 else G[:, p] @ Q
    ix = { n: i for i, n in enumerate(names) }; return { 'P': { n: P[:, i] for n, i in ix.items() }, 'G': { n: G[:, i] for n, i in ix.items() }, 'ft': ft, 'n': len(D), 'ends': ends }
Y = np.array([0, 1., 0]); mat = lambda s, u, f: np.stack([s, u, f], -1)
def pelvis(m): s = nz(m['P']['LeftUpLeg'] - m['P']['RightUpLeg']); u = nz(m['P']['Spine'] - m['P']['Hips']); f = nz(np.cross(s, u)); return mat(s, np.cross(f, s), f)
def chest(m): s = nz(m['P']['LeftArm'] - m['P']['RightArm']); u = nz(m['P']['Neck'] - m['P']['Spine1']); f = nz(np.cross(s, u)); return mat(np.cross(u, f), u, f)
def yawmat(d): f = np.stack([d[..., 0], np.zeros(d.shape[:-1]), d[..., 1]], -1); f = nz(f); s = np.cross(np.broadcast_to(Y, f.shape), f); return mat(s, np.broadcast_to(Y, f.shape), f)
T = lambda M: np.swapaxes(M, -1, -2)
class Man:      # how this person stands when standing straight: everything else is measured from that
    def __init__(s, stand):
        m = load(stand); a, b = int(m['n'] * .4), int(m['n'] * .6); pv, ch = pelvis(m), chest(m); d = pv[a:b, :, 2].mean(0)[[0, 2]]; H = yawmat(d[None])[0]; av = lambda M: Ro.from_matrix(M[a:b]).mean().as_matrix(); s.pv = T(av(pv)) @ H; s.ch = T(av(ch)) @ H; s.head = T(av(m['G']['Head'])) @ H; s.foot, s.palm, s.cl, s.toe = {}, {}, {}, {}
        for k, sg in (('Left', 1), ('Right', -1)):
            t = m['P'][k + 'ToeBase'][a:b].mean(0) - m['P'][k + 'Foot'][a:b].mean(0); s.foot[k] = T(av(m['G'][k + 'Foot'])) @ yawmat(t[[0, 2]][None])[0]; s.toe[k] = T(av(m['G'][k + 'Foot'])) @ av(m['G'][k + 'ToeBase']); G = av(m['G'][k + 'Hand']); dr = nz(G @ m['ends'][k + 'Hand']); inn = H[:, 0] * -sg; p = nz(inn - dr * (inn @ dr)); s.palm[k] = G.T @ p; s.cl[k] = T(av(ch) @ s.ch) @ nz(m['P'][k + 'Arm'][a:b].mean(0) - m['P'][k + 'Shoulder'][a:b].mean(0))
        P = { k: v[a:b].mean(0) for k, v in m['P'].items() }; s.ank = (P['LeftFoot'][1] + P['RightFoot'][1]) / 2; s.leg = np.mean([np.linalg.norm(P[k + 'UpLeg'] - P[k + 'Leg']) + np.linalg.norm(P[k + 'Leg'] - P[k + 'Foot']) for k in ('Left', 'Right')]); s.hip = P['Hips'][1]; s.drop = s.hip - (P['LeftUpLeg'][1] + P['RightUpLeg'][1]) / 2; print(stand, 'leg', s.leg.round(3), 'ankle', s.ank.round(3), 'hips', s.hip.round(3))
def turn(a, b): v = np.cross(a, b); c = (a * b).sum(-1); K = np.zeros(v.shape[:-1] + (3, 3)); K[..., 0, 1], K[..., 0, 2], K[..., 1, 0], K[..., 1, 2], K[..., 2, 0], K[..., 2, 1] = -v[..., 2], v[..., 1], v[..., 2], -v[..., 0], -v[..., 1], v[..., 0]; return np.eye(3) + K + K @ K / (1 + c)[..., None, None]
rv = lambda M: Ro.from_matrix(M).as_rotvec()
# One row for each moment. Everything is seen from a point on the ground under him that moves at an even speed, facing the way he goes. Lengths in leg lengths.
#  0 hips across, up, along; 3 pelvis turn; 6 chest turn; 9 head turn; then left and right: 12 collarbone turn, upper arm, forearm, hand, palm (15); then left and right: 42 ankle across, up, along, foot turn, knee way (3), toe bend, on the ground (11)
def rows(m, w, dirs, root):
    H = yawmat(dirs); HT = T(H); l = w.leg; p = m['P']; loc = lambda v: (HT @ v[..., None])[..., 0]; base = np.stack([root[:, 0], np.zeros(len(root)), root[:, 1]], -1); hip = (loc(p['Hips'] - base) - np.array([0, w.ank + w.drop, 0])) / l; pv = HT @ pelvis(m) @ w.pv; ch = HT @ chest(m) @ w.ch; cT = T(ch) @ HT; o = [hip, rv(pv), rv(ch), rv(HT @ m['G']['Head'] @ w.head)]
    for k in ('Left', 'Right'): q = lambda v: (cT @ v[..., None])[..., 0]; cl = nz(q(p[k + 'Arm'] - p[k + 'Shoulder'])); G = m['G'][k + 'Hand']; o += [rv(turn(np.broadcast_to(w.cl[k], cl.shape), cl)), nz(q(p[k + 'ForeArm'] - p[k + 'Arm'])), nz(q(p[k + 'Hand'] - p[k + 'ForeArm'])), nz(q(G @ m['ends'][k + 'Hand'])), nz(q(G @ w.palm[k]))]
    for k in ('Left', 'Right'):
        an = loc(p[k + 'Foot'] - base); up = loc(p[k + 'UpLeg'] - base); kn = loc(p[k + 'Leg'] - base); ax = nz(an - up); po = kn - up; po = nz(po - ax * (po * ax).sum(-1, keepdims=True) + np.array([0, 0, .015])); F = HT @ m['G'][k + 'Foot'] @ w.foot[k]; an = an - np.array([0, w.ank, 0]); tb = T(m['G'][k + 'Foot'] @ w.toe[k]) @ m['G'][k + 'ToeBase']; bend = (Ro.from_matrix(T(F) @ (HT @ m['G'][k + 'ToeBase'] @ T(w.toe[k]) @ w.foot[k])).as_rotvec())[:, 0]; toe = p[k + 'ToeBase']; h = np.minimum(toe[:, 1], p[k + 'Foot'][:, 1] - w.ank + .04); sp = np.linalg.norm(np.gradient(gf(toe, .02 / m['ft'], axis=0), axis=0), axis=1) / m['ft']; o += [an / l, rv(F), po, bend[:, None], (sp < .55 + .12 * np.median(np.linalg.norm(np.gradient(root, axis=0), axis=1)) / m['ft'])[:, None].astype(float)]
    return np.concatenate(o, 1)
MI = np.arange(64); SG = np.ones(64)      # swapping left and right
def flip():
    s = np.ones(64); i = np.arange(64); s[0] = -1
    for b in (3, 6, 9): s[[b + 1, b + 2]] = -1
    for a, b, n in ((12, 27, 15), (42, 53, 11)): i[a:a + n], i[b:b + n] = np.arange(b, b + n), np.arange(a, a + n)
    for b in (12, 27): s[[b + 1, b + 2]] = -1; s[[b + 3, b + 6, b + 9, b + 12]] = -1
    for b in (42, 53): s[b] = -1; s[[b + 4, b + 5]] = -1; s[b + 6] = -1
    return i, s
MI, SG = flip(); mirror = lambda a: (a * SG)[:, MI]
def cycle(f, w, N=40, pick=None, even=.7):
    m = load(f); t = .1 / m['ft']; h = m['P']['Hips'][:, [0, 2]]; n = m['n']; pts = np.arange(n); fit = np.stack([np.polyval(np.polyfit(pts, h[:, k], 3), pts) for k in (0, 1)], 1); v = np.gradient(fit, axis=0); d = nz(v); rel = ((m['P']['LeftFoot'][:, [0, 2]] - fit) * d).sum(1); pk, _ = find_peaks(gf(rel, .015 / m['ft']), distance=max(4, .4 / m['ft']), prominence=.15); A = rows(m, w, d, fit); C, LN, SP = [], [], []
    for a, b in zip(pk[:-1], pk[1:]):
        x = np.linspace(a, b, N + 1); s = CubicSpline(np.arange(n), A)(x); s[:, [52, 63]] = np.stack([np.interp(x, np.arange(n), A[:, c]) for c in (52, 63)], 1); e = s[-1] - s[0]; s = s[:-1] - e * (np.arange(N) / N - .5)[:, None]; C.append(s); LN.append(np.linalg.norm(fit[b] - fit[a])); SP.append(LN[-1] / ((b - a) * m['ft']))
    C = np.array(C)[pick] if pick else np.array(C); c = C.mean(0); mir = np.roll(mirror(c), N // 2, 0); c = c * (1 - even / 2) + mir * even / 2; c[:, 0] -= c[:, 0].mean(); print(f, 'cycles', len(C), 'stride', np.mean(LN).round(2), 'speed', np.mean(SP).round(2), 'hips', c[:, 1].min().round(3), c[:, 1].max().round(3), 'on ground', c[:, [52, 63]].mean(0).round(2)); return c, float(np.mean(LN)) / w.leg, float(np.mean(SP))
def still(f, w, fps=12, trim=.3, fade=1.2):
    m = load(f); n = m['n']; d = np.broadcast_to(nz(pelvis(m)[:, :, 2].mean(0)[[0, 2]][None]), (n, 2)); mid = (m['P']['LeftFoot'] + m['P']['RightFoot'])[:, [0, 2]].mean(0) / 2; A = rows(m, w, d, np.broadcast_to(mid, (n, 2))); A = gf(A, .06 / m['ft'], axis=0); a = trim / m['ft']; N = int((n * m['ft'] - 2 * trim) * fps); s = CubicSpline(np.arange(n), A)(a + np.arange(N) / fps / m['ft']); k = int(fade * fps); u = np.linspace(0, 1, k)[:, None]; u = u * u * (3 - 2 * u); s[:k] = s[:k] * u + s[N - k:] * (1 - u); s = s[:N - k]; print(f, len(s) / fps, 's'); return s
def leap(f, w, N=30):      # from the last foot leaving the ground to the first one landing, and a little after
    m = load(f); h = m['P']['Hips']; n = m['n']; top = int(np.argmax(h[:, 1])); low = np.minimum(m['P']['LeftToeBase'][:, 1], m['P']['RightToeBase'][:, 1]); g = np.percentile(low, 10); a = top
    while low[a] > g + .05: a -= 1
    b = top
    while low[b] > g + .05: b += 1
    v = nz((h[b] - h[a])[[0, 2]][None]); d = np.broadcast_to(v, (n, 2)); ln = b - a; e = min(n - 1, b + int(ln * .9)); A = rows(m, w, d, h[:, [0, 2]]); x = np.r_[np.linspace(a, b, N), np.linspace(b, e, N // 2 + 1)[1:]]; s = CubicSpline(np.arange(n), A)(x); L = (m['P']['LeftFoot'] - m['P']['RightFoot'])[top][[0, 2]] @ v[0]; s = mirror(s) if L < 0 else s; u = np.r_[np.linspace(0, 1, N), np.ones(N // 2)]; T_ = ln * m['ft']; arc = 4 * u * (1 - u) * 9.81 * T_ ** 2 / 8 / w.leg; s[:, [1, 43, 54]] -= arc[:, None]; s[:, [52, 63]] = np.where(u < 1, 0, s[:, [52, 63]].T).T; print(f, 'in the air', round(ln * m['ft'], 2), 's, left foot first', L > 0, 'hips', s[0, 1].round(2), s[:, 1].max().round(2)); return s
M1, M2 = Man('Male1_A1_Stand'), Man('Male2_A1_Stand'); out = { 'n': 64, 'clips': {} }
def keep(name, a, **k): sc = 8000; out['clips'][name] = { 'f': len(a), 'd': base64.b64encode(np.int16(np.clip(np.round(a * sc), -32767, 32767)).tobytes()).decode(), **k }
for nm, f, w in (('walk', 'Male2_B3_Walk', M2), ('jog', 'Male2_C3_Run', M2), ('run', 'Male1_C03_Run', M1)): c, L, v = cycle(f, w); keep(nm, c, stride=round(L, 4), v=round(v, 3))
keep('sway', still('Male2_A2_Sway', M2), fps=12); keep('look', still('Male2_A4_LookAround', M2), fps=12); keep('leap', leap('Male1_C20_Run2Jump2Walk', M1), air=30)
json.dump(out, open(sys.argv[2], 'w'), separators=(',', ':')); import os; print(os.path.getsize(sys.argv[2]) // 1000, 'KB')
if len(sys.argv) > 3:      # stick figures to look at
    from PIL import Image, ImageDraw
    im = Image.new('RGB', (1600, 1200), 'white'); dr = ImageDraw.Draw(im)
    def fig(r, ox, oy, sc, side):
        E = lambda p: (ox + (p[2] if side else p[0]) * sc, oy - p[1] * sc); H = r[0:3]; pv, ch, hd = [Ro.from_rotvec(r[b:b + 3]).as_matrix() for b in (3, 6, 9)]; sp = H + pv @ [0, .3, 0]; nk = sp + ch @ [0, .42, 0]; dr.line([E(H), E(sp), E(nk), E(nk + hd @ [0, .25, 0])], fill='black', width=3); dr.line([E(nk + hd @ [0, .2, 0]), E(nk + hd @ [0, .2, .15])], fill='red', width=3)
        for a, c, s in ((12, 'blue', 1), (27, 'orange', -1)): S = nk + ch @ np.array([.21 * s, -.06, 0]); e = S + ch @ r[a + 3:a + 6] * .33; q = e + ch @ r[a + 6:a + 9] * .31; dr.line([E(S), E(e), E(q), E(q + ch @ r[a + 9:a + 12] * .18)], fill=c, width=3); dr.line([E(q), E(q + ch @ r[a + 12:a + 15] * .1)], fill='green', width=2)
        for a, c, s in ((42, 'blue', 1), (53, 'orange', -1)): h = H + pv @ np.array([.11 * s, -.04, 0]); k = r[a:a + 3] + [0, .11, 0]; F = Ro.from_rotvec(r[a + 3:a + 6]).as_matrix(); d = k - h; L = min(np.linalg.norm(d), .999); mid = (h + k) / 2 + r[a + 6:a + 9] * np.sqrt(max(0, .25 - L * L / 4)); dr.line([E(h), E(mid), E(k)], fill=c, width=3); b = k + F @ [0, -.09, .2]; dr.line([E(k), E(b), E(b + F @ Ro.from_rotvec([r[a + 9], 0, 0]).as_matrix() @ [0, 0, .08])], fill='black' if r[a + 10] > .5 else 'grey', width=4)
    for j, k in enumerate(('walk', 'jog', 'run', 'leap', 'look')):
        c = out['clips'][k]; a = np.frombuffer(base64.b64decode(c['d']), np.int16).reshape(-1, 64) / 8000; n = 10
        for i in range(n): fig(a[int(i * len(a) / n)], 90 + i * 100, 220 + j * 235, 100, True)
        for i in range(5): fig(a[int(i * len(a) / 5)], 1130 + i * 100, 220 + j * 235, 100, False)
        dr.line([(0, 220 + j * 235), (1600, 220 + j * 235)], fill='grey'); dr.text((5, 20 + j * 235), k, fill='black')
    im.save(sys.argv[3])
