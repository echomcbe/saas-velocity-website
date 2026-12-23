# Builds the instruments for js/score.js: short notes from two CC0 sample libraries plus a hummed voice and a choir made here,
# packed end to end into two small mp3 files with a table of where each note starts, loops and ends.
# python score.py <folder with clones of VSCO-2-CE as vsco and VCSL as vcsl> <game folder>
import sys, os, json, subprocess, re, warnings
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1') # many times faster when the machine is busy
import numpy as np
from scipy.io import wavfile
from scipy import signal
warnings.filterwarnings('ignore')
SRC, GAME = sys.argv[1], sys.argv[2]
R = 32000
rnd = np.random.default_rng(7)
NAMES = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']
m2f = lambda m: 440 * 2 ** ((np.asarray(m, float) - 69) / 12)
f2m = lambda f: 69 + 12 * np.log2(f / 440)

def load(f, side='mid'):
    sr, x = wavfile.read(os.path.join(SRC, f)); x = x / (32768. if x.dtype == np.int16 else 2147483648.) if x.dtype.kind == 'i' else np.asarray(x, float)
    if x.ndim > 1: x = x.mean(1) if side == 'mid' else x[:, 0 if side == 'left' else 1]
    g = np.gcd(sr, R); return signal.resample_poly(x, R // g, sr // g)

def env(x, w): k = max(1, int(R * w)); return np.sqrt(np.maximum(signal.fftconvolve(x ** 2, np.ones(k) / k, 'same'), 0))
def hp(x, f, n=2): return signal.sosfiltfilt(signal.butter(n, f, 'high', fs=R, output='sos'), x)
def lp(x, f, n=2): return signal.sosfiltfilt(signal.butter(n, f, 'low', fs=R, output='sos'), x)

# K-weighted loudness of the loudest 400 ms, as in BS.1770.
def kw(x):
    b, a = signal.bilinear(*signal.zpk2tf([-2 * np.pi * 0, 0], [-2 * np.pi * 38.1 * (.5 + .866j), -2 * np.pi * 38.1 * (.5 - .866j)], 1), R)
    y = signal.lfilter(b, a, x); f = np.fft.rfftfreq(len(y), 1 / R); s = 1 + .585 * f ** 2 / (f ** 2 + 1500 ** 2); return np.fft.irfft(np.fft.rfft(y) * s, len(y))
def loud(x, w=.4): y = kw(np.concatenate([x, np.zeros(int(R * .2))])); k = min(len(y), int(R * w)); c = np.concatenate([[0], np.cumsum(y ** 2)]); return -.691 + 10 * np.log10(np.max(c[k:] - c[:-k]) / int(R * w) + 1e-12)

# The pitch really played, in semitones (YIN), near the name in the file.
def pitch(x, want):
    W = int(R * .14); out = []; f0 = m2f(want)
    for t in np.linspace(.15, max(.2, min(1.6, len(x) / R * .6)), 9):
        s = x[int(t * R):int(t * R) + 2 * W]
        if len(s) < 2 * W: continue
        s = s - s.mean(); r = np.fft.irfft(np.fft.rfft(s, 4 * W) * np.conj(np.fft.rfft(s[:W], 4 * W)))[:W]; c = np.concatenate([[0], np.cumsum(s ** 2)]); d = c[W] + c[W:2 * W] - c[:W] - 2 * r
        a, b = int(R / f0 * .965), int(R / f0 * 1.036) + 2; mult = max(1, min(6, int(W * .8 / (R / f0)))); a, b = int(R / f0 * mult * (1 - .03 / 1)), int(R / f0 * mult * 1.03) + 2
        k = a + int(np.argmin(d[a:b])); p, q, z = d[k - 1], d[k], d[k + 1]; out.append(f2m(R / ((k + .5 * (p - z) / (p - 2 * q + z + 1e-12)) / mult)))
    return float(np.median(out)) if out else want

def start(x, db=-34, pre=.004): e = env(x, .004); return x[max(0, int(np.argmax(e > e.max() * 10 ** (db / 20))) - int(pre * R)):]
def flat(x, amt=.8, w=.45):   # even out slow swells so a loop does not pulse
    e = env(x, w); k = int(R * w / 2); e[:k] = e[k]; r = np.median(e); g = (r / np.maximum(e, r * .12)) ** amt; return x * g
def fade(x, a=.002, b=.05): n, m = int(a * R), int(b * R); x = x.copy(); x[:n] *= np.linspace(0, 1, n); x[-m:] *= .5 + .5 * np.cos(np.linspace(0, np.pi, m)); return x

# A long note that can go on for ever: attack, then a loop whose end melts into its own beginning.
def looped(x, a, l, xf=.35, one=False):
    n, A, X = int(l * R), int(a * R), int(xf * R); best = None
    for o in range(0, int(.5 * R), int(.013 * R)):
        for d in (range(0, int(.02 * R), 7) if one else range(0, int(.3 * R), int(.031 * R))):
            i, j = A + o, A + o + n + d
            if j + 64 > len(x) or i - X < 0: continue
            u, v = x[i - X:i], x[j - X:j]; c = float(np.dot(u, v) / np.sqrt(np.dot(u, u) * np.dot(v, v) + 1e-12)); s = c - .15 * abs(np.log(np.dot(v, v) / (np.dot(u, u) + 1e-12)))
            if best is None or s > best[0]: best = (s, c, i, j)
    _, c, i, j = best; t = np.linspace(0, 1, X); c = max(0, min(1, c)); u, v = np.sin(t * np.pi / 2), np.cos(t * np.pi / 2); k = 1 / np.sqrt(u * u + v * v + 2 * c * u * v)
    y = x[:j].copy(); y[j - X:j] = x[j - X:j] * v * k + x[i - X:i] * u * k; tail = x[i:i + int(.09 * R)]; return np.concatenate([y, tail]), i / R, j / R, c

# A little tone control, done once here so the game does not have to do it all the time: kind, frequency, decibels.
TONE = dict(vln=[('high', 3400, -2)], vc=[('low', 130, -2)], sol=[('bell', 700, -2), ('high', 2500, 3)], flt=[('high', 4000, -1.5)], fid=[('high', 3000, -4)], hrp=[('high', 2500, 3.5)], gtr=[('high', 3600, -3)], cho=[('high', 2400, 4)], gls=[('high', 1700, -5)], trv=[('high', 3000, -3.5)], spv=[('high', 3400, -1.5)], pno=[('high', 2500, 3)], hrn=[('high', 1800, 2)], vla=[('high', 2500, 2)], clr=[('high', 2500, 2)])
def tone(x, kind, f, db):
    A, w = 10 ** (db / 40), 2 * np.pi * f / R; c, s = np.cos(w), np.sin(w); q = s / 2 * np.sqrt(2) if kind != 'bell' else s / 1.6; k = 2 * np.sqrt(A) * q
    if kind == 'bell': b, a = [1 + q * A, -2 * c, 1 - q * A], [1 + q / A, -2 * c, 1 - q / A]
    else: h = 1 if kind == 'high' else -1; b, a = [A * (A + 1 + h * (A - 1) * c + k), -2 * h * A * (A - 1 + h * (A + 1) * c), A * (A + 1 + h * (A - 1) * c - k)], [A + 1 - h * (A - 1) * c + k, 2 * h * (A - 1 - h * (A + 1) * c), A + 1 - h * (A - 1) * c - k]
    return signal.lfilter(np.array(b) / a[0], np.array(a) / a[0], x)
ZONES = {'a': [], 'b': []}
def put(group, ins, x, root, loop=None, on=0, ref=-23, peak=False):
    if ins in TONE: # run the loop round once more first so the filter does not click where it joins
        n = len(x)
        if loop: i, j = int(loop[0] * R), int(loop[1] * R); y = np.concatenate([x[:j], x[i:j]]); X = x[j:]; 
        for t in TONE[ins]:
            if loop: y = tone(y, *t)
            else: x = tone(x, *t)
        if loop: x = np.concatenate([y[:i], y[j:2 * j - i], y[j:j + len(X)] if len(X) <= j - i else y[j:]]); x[-60:] *= np.linspace(1, 0, 60); k = 96; w = np.linspace(0, 1, k); x[i - k:i] = y[i - k:i] * (1 - w) + y[2 * j - i - k:2 * j - i] * w
    L = loud(x if not loop else x[int(loop[0] * R):int(loop[1] * R)]); pk = np.abs(x).max(); s = .72 / pk; g = 10 ** ((ref - L) / 20) / s
    ZONES[group].append(dict(ins=ins, x=x * s, root=root, loop=loop, on=on, g=g)); print(f'{ins} {root:6.2f} {len(x) / R:5.2f}s', 'loop %.2f to %.2f' % loop if loop else '', f'on {on:.3f} g {g:.3f}')

VS, VC = 'vsco/', 'vcsl/'
def bowed(group, ins, path, notes, a=.55, l=2.1, one=False, h=40, trim=-14, amt=.85, xf=.35, known=False):
    for f, m in notes:
        x = load(path % f); x = hp(x, max(h, m2f(m) * .55)); x = start(x, trim, .06); x = flat(x[:int((a + l + 1.6) * R)], amt)
        p = m if known else pitch(x[int(a * R):], m); y, i, j, c = looped(x, a, l, xf, one); y = fade(y, .012, .002); put(group, ins, y, p, (i, j))
def struck(group, ins, path, notes, secs, h=40, side='mid', low=None, tail=.35, ref=-23, tune=True, th=.4):
    for f, m, *r in notes:
        s = r[0] if r else secs; x = load(path % f, side); x = hp(x, max(h, (m2f(m) if m else 0) * .5)); x = start(x); e = env(x, .003); k = int(np.argmax(e > e.max() * th)); c = max(0, k - int(.03 * R)); x = x[c:]; k -= c
        if low: x = lp(x, low)
        x = fade(x[:int(s * R)], .0015, min(s * .6, tail * s * 1.4)); put(group, ins, x, pitch(x, m) if tune and m else (m or 60), None, k / R, ref)

# ---- voices made here: a sum of harmonics under vowel shapes, so vibrato moves through the vowel as it does in a throat
def shape(f, F, sc=1.):
    a = np.zeros_like(f)
    for q, bw, g in F: q = q * sc; a = a + g * (bw ** 2 / 4) / ((f - q) ** 2 + bw ** 2 / 4) ** 1. * 1.
    return np.sqrt(a)
def smooth(n, hzv, seed=None): k = max(4, int(n / R * hzv * 2) + 4); p = rnd.normal(0, 1, k); t = np.linspace(1, k - 3, n); i = t.astype(int); u = t - i; g = lambda o: p[i + o]; return g(0) + .5 * u * (g(1) - g(-1) + u * (2 * g(-1) - 5 * g(0) + 4 * g(1) - g(2) + u * (3 * (g(0) - g(1)) + g(2) - g(-1))))
def sing(f0, F, sc, tilt, top=6500, br=.02):
    ph = 2 * np.pi * np.cumsum(f0) / R; out = np.zeros(len(f0)); K = int(top / f0.min())
    for k in range(1, K + 1): f = f0 * k; out += np.sin(ph * k + rnd.uniform(0, 6.28)) * shape(f, F, sc) * k ** -tilt * (f < top)
    nz = rnd.normal(0, 1, len(f0)); S = np.fft.rfft(nz); fr = np.fft.rfftfreq(len(nz), 1 / R); nz = np.fft.irfft(S * shape(fr, F, sc) * (fr > 300), len(nz)); return out + nz * br * out.std() / nz.std()
AH = [(420, 110, 1.), (820, 150, .42), (2500, 260, .05), (3100, 300, .035)]
def choir(m, n=13):
    N = int(4.6 * R); o = np.zeros(N); w = m > 61
    for i in range(n):
        t = np.arange(N) / R; vib = rnd.uniform(.12, .3) * np.sin(2 * np.pi * np.cumsum(rnd.uniform(4.7, 5.9) * (1 + .05 * smooth(N, 1))) / R + rnd.uniform(0, 6.28)); c = rnd.normal(0, .07) + .07 * smooth(N, .8) + vib * (.6 + .4 * smooth(N, .7).clip(-1, 1))
        o += sing(m2f(m + c), AH, (1.16 if w else 1) * rnd.uniform(.94, 1.06), .55 if w else .4, 6000, .05) * (1 + .22 * smooth(N, 1.5))
    return o / n
MM = [(255, 95, 1.), (1050, 190, .018), (2150, 280, .006), (2900, 300, .002)]
def hum(notes, sec):   # notes: [midi, start, length, scoop in, how far off pitch]. A man humming to himself: slides between notes, leans on the first of each three, runs out of breath.
    N = int(sec * R); t = np.arange(N) / R; p = np.full(N, float(notes[0][0])); a = np.zeros(N); end = notes[-1][1] + notes[-1][2]; s0 = notes[0][1]; last = None
    for n, (m, s, l, scoop, off) in enumerate(notes):
        i, j = int(s * R), min(N, int((s + l) * R + (.03 * R if n < len(notes) - 1 else 0))); q = np.arange(j - i) / R; frm = m - scoop if last is None else last; w = .05 + .02 * min(4, abs(frm - m)) / 4 + rnd.uniform(0, .012)
        c = m + off + (frm - m - off) / (1 + np.exp((q - w * .9) / (w * .28))) + (.13 * np.exp(-((q - w * 2.6) / .06) ** 2) * np.sign(m - frm + 1e-9) if last is not None else 0); vb = np.clip((q - .3) / .6, 0, 1) * .16 * np.sin(2 * np.pi * np.cumsum(5 + .25 * smooth(len(q), 2)) / R + rnd.uniform(0, 6)); p[i:j] = c + vb; p[j:] = m + off; last = m + off
        lean = (.92 if n % 2 else 1) * (1 + .012 * (m - 52)) * (1.06 if l > .7 else .94); dip = 0 if n == 0 else rnd.uniform(.22, .42) if abs(frm - m) > .5 else .7; a[i:j] = lean * (1 - dip * np.exp(-((q - .012) / .042) ** 2)) * (1 - .22 * np.clip(q / 1.6, 0, 1)); a[j:] = a[j - 1]
    a *= np.clip((t - s0) / .12, 0, 1) ** 1.2 * np.clip((end - t) / .38, 0, 1) ** 1.3; a = signal.fftconvolve(a, np.hanning(int(.03 * R)) / np.hanning(int(.03 * R)).sum(), 'same').clip(0); a *= 1 + .05 * smooth(N, 7) + .05 * smooth(N, 1.4)
    f0 = m2f(p + .035 * smooth(N, 9) + .05 * smooth(N, 1.3)) * (1 + .0022 * smooth(N, 70)); ph = 2 * np.pi * np.cumsum(f0) / R; x = np.zeros(N); lo = np.maximum(a, 1e-3) / a.max()
    for k in range(1, int(4200 / f0.min()) + 1): f = f0 * k; x += np.sin(ph * k + .5 * k) * shape(f, MM) * k ** -.5 * (1 - .82 * np.exp(-((f - 860) / 170) ** 2)) * lo ** (1 + min(1.3, .13 * (k - 1))) * (f < 4200)   # softer is also darker
    nz = rnd.normal(0, 1, N); S = np.fft.rfft(nz); fr = np.fft.rfftfreq(N, 1 / R); nz = np.fft.irfft(S * (shape(fr, MM) * (fr > 150) + .05 * np.exp(-((fr - 2200) / 1400) ** 2)), N); x += nz / nz.std() * x.std() * .035 * lo * (1 + .6 * np.sin(ph)); x *= np.clip(a / a.max() / .02, 0, 1); x /= np.abs(x).max()
    i = int((s0 - .46) * R)
    if i > 0: n = int(.36 * R); b = signal.sosfilt(signal.butter(2, [600, 2400], 'band', fs=R, output='sos'), rnd.normal(0, 1, n)) * np.hanning(n) ** 1.2; x[i:i + n] += b * .011 / b.std()
    return x

def build():
    # ---- first file: what the quiet half of the game needs
    bowed('a', 'vln', VS + 'Strings/Violin Section/susVib/VlnEns_susVib_%s_v2.wav', [('A2', 57), ('D3', 62), ('F#3', 66), ('C4', 72), ('E4', 76), ('G4', 79), ('B4', 83), ('D5', 86)], .5, 2.1)
    bowed('a', 'vla', VS + 'Strings/Viola Section/susvib/ViolaEns_susvib_%s_v2_1.wav', [('G2', 55), ('D3', 62), ('A3', 69)], .5, 2.1)
    bowed('a', 'vc', VS + 'Strings/Cello Section/susvib/susvib_%s_v3_1.wav', [('C1', 36), ('G1', 43), ('D2', 50), ('A2', 57), ('E3', 64)], .5, 2.2)
    bowed('a', 'cb', VS + 'Strings/Solo Contrabass/SusVib/BKCtbss_SusVib_%s_v3_rr1.wav', [('G0', 31), ('D1', 38), ('G#1', 44)], .4, 1.8, True, 30)
    bowed('a', 'sol', VS + 'Strings/Solo Contrabass/SusVib/BKCtbss_SusVib_%s_v3_rr1.wav', [('E2', 52), ('B2', 59)], .4, 2.2, True, 60)
    bowed('a', 'flt', VS + 'Woodwinds/Flute/susvib/LDFlute_susvib_%s_v1_1.wav', [('C3', 60), ('E3', 64), ('A3', 69), ('C4', 72), ('E4', 76), ('A4', 81), ('C5', 84)], .45, 1.7, True, 150, -20, .6, .2)
    struck('a', 'hrp', VC + 'Chordophones/Composite Chordophones/Folk Harp/EWHarp_Normal_%s_v3_RR1.wav', [('C1', 36, 3), ('F#1', 42, 3), ('C2', 48, 2.8), ('F#2', 54, 2.6), ('C3', 60, 2.4), ('F#3', 66, 2.2), ('C4', 72, 1.8), ('F#4', 78, 1.5), ('C5', 84, 1.2)], 2)
    struck('a', 'gtr', VC + 'Chordophones/Composite Chordophones/Strumstick/Finger/Strumstick_Finger_%s_rr1.wav', [('Str1_Main_D2_vl2', 50, 2.6), ('Str2_Main_A2_vl2', 57, 2.4), ('Str2_Main_D3_vl2', 62, 2.3), ('Str3_Main_G3_vl2', 67, 2), ('Str3_Main_B3_vl2', 71, 1.9), ('Str3_Main_E4_vl2', 76, 1.6)], 2)
    struck('a', 'pno', VC + 'Chordophones/Zithers/Grand Piano, Steinway B/Sus/JHPiano_Sus_Close_%s_vl2_rr1.wav', [('E2', 40, 4), ('A#2', 46, 4), ('E3', 52, 4), ('A#3', 58, 4), ('E4', 64, 3.8), ('A#4', 70, 3.4), ('E5', 76, 3), ('A#5', 82, 2.6), ('E6', 88, 2)], 3.5, 30, tail=.5)
    bowed('a', 'gls', VC + '%s.wav', [('Idiophones/Struck Idiophones/Vibraphone/Bowed/Vibes_bowed_E3_rr1_Main', 64), ('Idiophones/Struck Idiophones/Vibraphone/Bowed/Vibes_bowed_D4_rr1_Main', 74), ('Idiophones/Friction Idiophones/Wine Glasses/Sustains/Fast/glass3_A#4_Fast_1_Main', 82.55), ('Idiophones/Struck Idiophones/Vibraphone/Bowed/Vibes_bowed_E5_rr1_Main', 88)], .5, 1.8, True, 200, -12, .9, .3)
    struck('a', 'chm', VC + 'Idiophones/Struck Idiophones/Hand Chimes/sus_%s_r01_main.wav', [('D3', 62, 2.6), ('G#3', 68, 2.6), ('D4', 74, 2.4), ('G#4', 80, 2.2), ('D5', 86, 1.8)], 2.2, 150)
    for m in (50, 57, 62, 69, 74): x = flat(choir(m), .7, .22); y, i, j, c = looped(x, .6, 2.3, .4); put('a', 'cho', fade(y, .02, .002), m, (i, j))
    e = 60 / 52 / 3; A = lambda s, *q: [(m, s + a * e, l * e * .97, sc, off) for m, a, l, sc, off in q]
    one = A(.6, (45, 0, 2, .6, 0), (50, 2, 1, 0, .04), (52, 3, 2, 0, 0), (50, 5, 1, 0, 0), (54, 6, 2, 0, -.06), (52, 8, 1, 0, 0), (57, 9, 1, 0, -.34), (54, 10, 1, 0, -.1), (52, 11, 1, 0, 0), (50, 12, 2, 0, 0), (52, 14, 1, 0, 0), (54, 15, 2, 0, -.08), (50, 17, 1, 0, 0), (52, 18, 4.6, 0, -.05))
    two = A(.6, (45, 0, 2, .6, 0), (50, 2, 1, 0, 0), (52, 3, 2, 0, 0), (50, 5, 1, 0, 0), (54, 6, 2, 0, -.05), (57, 8, 1, 0, -.12), (59, 9, 1, 0, -.3), (57, 10, 1, 0, -.12), (54, 11, 1, 0, 0), (52, 12, 2, 0, 0), (50, 14, 1, 0, 0), (47, 15, 2, 0, .05), (50, 17, 1, 0, 0), (52, 18, 4.4, 0, -.04))
    end = A(.6, (54, 0, 2, .8, 0), (57, 2, 1, 0, -.05), (59, 3, 1, 0, -.12), (57, 4, 1, 0, -.05), (54, 5, 1, 0, 0), (52, 6, 2, 0, 0), (50, 8, 1, 0, 0), (47, 9, 2, 0, 0), (45, 11, 1, 0, 0), (50, 12, 5.2, 0, 0))   # the last line, home at last and nearly in tune
    for k, n in (('hu1', one), ('hu2', two), ('hu3', end)): x = hum(n, 10.1 if k != 'hu3' else 7.6); put('a', k, fade(x, .01, .2), 60, None, .6)
    drum = lambda g, k, f, s, h=35, ref=-23, low=None: struck(g, k, f, [('', 0)], s, h, low=low, ref=ref, tune=False, th=.5) if '%s' in f else struck(g, k, f + '%s', [('', 0)], s, h, low=low, ref=ref, tune=False, th=.5)
    F = VC + 'Membranophones/Struck Membranophones/'
    for k, f, s in (('bo', 'Frame Drum/HDrumL_Hit_v3_rr1_Sum.wav', .9), ('bo', 'Frame Drum/HDrumL_Hit_v3_rr2_Sum.wav', .9), ('bt', 'Frame Drum/HDrumS_HitMuted_v3_rr1_Sum.wav', .3), ('bt', 'Frame Drum/HDrumS_HitMuted_v3_rr2_Sum.wav', .3), ('bm', 'Frame Drum/HDrumS_Hit_v3_rr1_Sum.wav', .5), ('bd', 'Bass Drum 1/BDrumNew_hit_v3_rr1_Sum.wav', .9)): drum('a', k, F + f, s)
    # ---- second file: the loud half
    bowed('b', 'fid', VS + 'Strings/Solo Violin/Arco Vib/LLVln_ArcoVib_%s_f.wav', [('A3', 57), ('E4', 64), ('A4', 69), ('C5', 72), ('G5', 79), ('A5', 81)], .4, 1.6, True, 100, -16, .7, .22)
    bowed('b', 'hrn', VS + 'Brass/F Horn/sus/MOHorn_sus_%s_1.wav', [('A#1_v3', 46), ('F2_v3', 53), ('A2_v3', 57), ('C3_v3', 60), ('D4_v1', 74)], .4, 1.5, True, 50, -20, .7, .22)
    bowed('b', 'lbr', VS + 'Brass/%s.wav', [('Tuba/sus/Tuba3_sus_A#0_v3_rr1_Mid', 34), ('Tenor Trombone/sus/tenortbn_sus_F1_v3_1', 41), ('Tenor Trombone/sus/tenortbn_sus_D2_v3_1', 50)], .3, 1.1, True, 30, -20, .7, .2)
    bowed('b', 'clr', VS + 'Woodwinds/Clarinet/susLong/DCClar_susLong_%s_v1_rr1_sum.wav', [('D2', 50), ('A#2', 58), ('F3', 65), ('A#3', 70), ('F4', 77)], .35, 1.3, True, 80, -22, .6, .2)
    bowed('b', 'trv', VS + 'Strings/Violin Section/Trem/VlnEns_Trem_%s_v2.wav', [('D3', 62), ('A3', 69), ('E4', 76)], .5, 1.7, False, 100, -22, .7, .35, True)
    bowed('b', 'trc', VS + 'Strings/Cello Section/trem/trem_%s_v2_1.wav', [('C1', 36), ('G1', 43), ('D2', 50), ('A2', 57)], .5, 1.7, False, 40, -22, .7, .35, True)
    for r in ('1', '2'):
        struck('b', 'spv', VS + 'Strings/Violin Section/Spic/VlnEns_Spic_%s_v2_rr' + r + '.wav', [('A2', 57), ('D3', 62), ('F#3', 66), ('C4', 72), ('G4', 79), ('B4', 83)], .42, 120, tail=.5)
        struck('b', 'spc', VS + 'Strings/Cello Section/spic/spic_%s_v2_RR' + r + '.wav', [('C1', 36), ('G1', 43), ('D2', 50), ('A2', 57), ('E3', 64)], .5, 40, tail=.5)
    struck('b', 'piz', VS + 'Strings/Cello Section/pizzT/pizzT_%s_v2_RR1.wav', [('C1', 36), ('G1', 43), ('D2', 50), ('A2', 57)], 1.1, 40)
    struck('b', 'piz', VS + 'Strings/Violin Section/Pizz/VlnEns_Pizz_%s_v2_rr1.wav', [('D3', 62), ('F#3', 66), ('C4', 72), ('G4', 79)], .7, 100)
    struck('b', 'bel', VC + 'Idiophones/Struck Idiophones/Tubular Bells 1/chimes_%s.wav', [('D3_pp_rr3', 61.97, 4)], 4, 100, tune=False)
    P = VS + 'VSCO 1 Percussion/'
    for k, f, s in (('tk', P + 'drums/other/ethnic/giant/mallet/EthnicLargeMallet_hit_ff_1.wav', .8), ('tk', P + 'drums/other/ethnic/giant/mallet/EthnicLargeMallet_hit_ff_2.wav', .8), ('ts', P + 'drums/other/ethnic/giant/mallet/EthnicLargeMallet_hit_mf_1.wav', .7), ('bg', F + 'Bass Drum 1/BDrumNew_hit_v7_rr1_Sum.wav', 1.8), ('tl', F + 'Tom 2/Mallet/TomL_HitM_v4_rr1_Mid.wav', .6), ('tl', F + 'Tom 2/Mallet/TomL_HitM_v4_rr2_Mid.wav', .6), ('th', F + 'Tom 1/Mallet/TomH_HitM_v4_rr1_Mid.wav', .55), ('th', F + 'Tom 1/Mallet/TomH_HitM_v4_rr2_Mid.wav', .55), ('tb', VC + 'Idiophones/Struck Idiophones/Tambourine 1/Tamb1_Hit_v2_rr1_Mid.wav', .35), ('ta', VC + 'Idiophones/Struck Idiophones/Tambourine 1/Tamb1_Hit_v1_rr1_Mid.wav', .35), ('sh', VC + 'Idiophones/Struck Idiophones/Shaker, Small/Mid_ShakerHighFaster_Up_rr1.wav', .17), ('sl', VC + 'Idiophones/Struck Idiophones/Shaker, Small/Mid_ShakerLowFaster_Up_rr1.wav', .14), ('cy', P + 'varMetal/Cymbals/susp/susp_hit_softmall_ff.wav', 3), ('gg', P + 'varMetal/Gong/gong_hit_mp.wav', 4), ('gf', P + 'varMetal/Gong/gong_hit_ff.wav', 3.5)): drum('b', k, f, s, 200 if k in ('tb', 'ta', 'sh', 'sl', 'cy') else 30, low=11000 if k in ('tb', 'ta', 'sh', 'sl', 'cy') else None)
    x = hp(load(P + 'varMetal/Cymbals/susp/susp_hit_softmall_roll3_ff.wav'), 120); x = lp(x, 11000); e = env(x, .3); k = int(np.argmax(e > .93 * e.max())); y = x[max(0, k - int(2.9 * R)):k + int(1.7 * R)]; put('b', 'sw', fade(y * np.linspace(0, 1, len(y)).clip(0, .4) / .4, .3, 1.4), 60, None, min(k / R, 2.9))
    bowed('b', 'rl', F + 'Tom 2/Mallet/TomL_RollM_v2_rr1_%s.wav', [('Mid', 42.2)], .5, 2, False, 30, -14, .9)

def pack(group):
    out = [np.zeros(int(.05 * R))]; click = np.exp(-.5 * ((np.arange(65) - 32) / 3.2) ** 2) * .9; mark = len(out[0]) + 32; out += [click, np.zeros(int(.2 * R))]; n = sum(map(len, out)); T = []
    for z in ZONES[group]:
        gap = np.zeros(int(.07 * R)); a = (n - mark) / R; q = [z['ins'], round(z['root'], 2), round(a, 5), round(a + len(z['x']) / R, 4), round(z['g'], 4), round(z['on'], 4)]
        if z['loop']: q += [round(a + z['loop'][0], 5), round(a + z['loop'][1], 5)]
        T.append(q); out += [z['x'], gap]; n += len(z['x']) + len(gap)
    return np.concatenate(out), T
if __name__ == '__main__':
    build(); D = os.path.join(GAME, 'assets/score'); os.makedirs(D, exist_ok=True); table = {}
    for g in 'ab':
        x, table[g] = pack(g); w = os.path.join('/tmp' if len(sys.argv) < 4 else sys.argv[3], g + '.wav'); wavfile.write(w, R, (x * 32767).clip(-32767, 32767).astype(np.int16)); f = os.path.join(D, g + '.mp3')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', w, '-map_metadata', '-1', '-c:a', 'libmp3lame', '-b:a', '56k', '-cutoff', '12500', '-ac', '1', f], check=True); print(g, round(len(x) / R, 1), 's', os.path.getsize(f))
    open(os.path.join(GAME, 'js/score-notes.js'), 'w').write('// Made by tools/score.py. Each note: instrument, pitch, start, end, gain, attack, loop start, loop end (seconds after the marker click).\nexport const RATE = ' + str(R) + ';\nexport const NOTES = {\n' + ',\n'.join(f'  {g}: [\n' + ',\n'.join('    ' + json.dumps(q) for q in table[g]) + '\n  ]' for g in 'ab') + '\n};\n')
