# Oyunun fon müzikleri: ezgiler kamu malı ya da özgün, düzenleme ve ses üretimi bu oyuna ait
import numpy as np, subprocess
from scipy.signal import lfilter, fftconvolve, butter, sosfilt
SR = 32000; rng = np.random.default_rng(7)
F = lambda p: 440 * 2 ** ((p - 305) / 53)
P = dict(D4=274, E4=283, Fs4=291, G4=296, A4=305, As4=309, Bb4=309, Bn4=313, C5=318, Cs5=322, D5=327, Eb5=331, E5=336, F5=340, Fs5=344, G5=349, A5=358, Bn5=366, r=0)
def oku(s, k): # "G4:3 r:2" -> [(perde, süre)]
    return [(P[a], float(b) * k) for a, b in (t.split(':') for t in s.replace('|', ' ').split())]
def bp(x, a, b): return sosfilt(butter(2, [a, min(b, SR * .45)], 'band', fs=SR, output='sos'), x)
def lp(x, a, n=2): return sosfilt(butter(n, a, 'low', fs=SR, output='sos'), x)
def tel(f, d, par, sus): # mızraplı tel
    n = int(SR * d); N = SR / f - .5; k = int(N); fr = N - k; e = np.zeros(n); m = min(n, k + 2); b = rng.uniform(-1, 1, m); b = lp(np.r_[b, np.zeros(200)], par, 1)[:m]; q = max(2, int(k * .13)); b2 = b.copy(); b2[q:] -= .8 * b[:-q]; e[:m] = b2
    g = .001 ** (1 / (f * sus)); a = np.zeros(k + 3); a[0] = 1; a[k] = -g * .5 * (1 - fr); a[k + 1] = -g * .5; a[k + 2] = -g * .5 * fr; y = lfilter([1], a, e); r = min(n, 900); y[-r:] *= np.linspace(1, 0, r); return y / (np.abs(y).max() + 1e-9)
class Iz:
    def __init__(s, sn): s.n = int(SR * sn); s.x = np.zeros((s.n + SR * 5, 2)); 
    def ek(s, t, y, v, pan=0): i = int(t * SR); j = min(len(s.x), i + len(y)); y = y[:j - i] * v; s.x[i:j, 0] += y * (1 - max(0, pan)); s.x[i:j, 1] += y * (1 + min(0, pan))
def kanun(iz, L, t0, v=.5, ok=0, pan=.25, tremolo=.75):
    t = t0
    for p, d in L:
        if p:
            f = F(p) * 2 ** ok; k = 1 if d < tremolo else int(d / .11)
            for i in range(k): iz.ek(t + i * d / k + rng.uniform(0, .006), tel(f * (1 + rng.uniform(-.0007, .0007)), 1.5, 5200, 1.5) + .8 * tel(f * 1.0016, 1.5, 5200, 1.4), v * (1 if k == 1 else .42 + .2 * (i == 0)) * rng.uniform(.85, 1), pan)
        t += d
    return t
def ud(iz, L, t0, v=.5, ok=-1, pan=-.25):
    t = t0
    for p, d in L:
        if p: iz.ek(t + rng.uniform(0, .006), lp(tel(F(p) * 2 ** ok, 1.9, 2100, 1.7), 3600), v * rng.uniform(.85, 1), pan)
        t += d
    return t
def ney(iz, L, t0, v=.4, ok=0, pan=0):
    T = sum(d for _, d in L); n = int(SR * (T + .4)); pf = np.zeros(n); am = np.zeros(n); vb = np.zeros(n); i = 0; son = next(p for p, _ in L if p)
    for q, (p, d) in enumerate(L):
        j = min(n, i + int(d * SR)); 
        if p:
            son = p; pf[i:j] = p; u = np.linspace(0, d, j - i); e = np.minimum(1, u / .07) * np.minimum(1, (d - u) / .05 + .55) * (1 - .18 * np.minimum(1, u / 1.5)); am[i:j] = e; vb[i:j] = np.clip((u - .22) / .5, 0, 1)
        else: pf[i:j] = son
        i = j
    pf[i:] = son; k = int(SR * .035); w = np.hanning(k); w /= w.sum(); pf = np.convolve(np.r_[np.full(k, pf[0]), pf, np.full(k, pf[-1])], w, 'same')[k:-k]; k = int(SR * .03); w = np.hanning(k); w /= w.sum(); am = np.convolve(am, w, 'same'); tt = np.arange(n) / SR
    pf = pf + vb * .42 * np.sin(2 * np.pi * 5.1 * tt) + .12 * lp(rng.normal(size=n), 6, 1) * 20; f = F(pf) * 2 ** ok; ph = 2 * np.pi * np.cumsum(f) / SR; am2 = am * (1 + .1 * vb * np.sin(2 * np.pi * 5.1 * tt + 1))
    y = sum(a * np.sin(h * ph + h) for h, a in zip(range(1, 8), (1, .62, .34, .13, .09, .04, .02))); soluk = bp(rng.normal(size=n), 900, 5200) * .34 + bp(rng.normal(size=n), 400, 1100) * .3; iz.ek(t0, (y * .5 + soluk * (.55 + .45 * np.sin(ph))) * am2, v, pan)
def vur(iz, t, tip, v=.5): # bendir: d düm, t tek, k ke
    n = int(SR * .6); u = np.arange(n) / SR
    if tip == 'd': y = np.sin(2 * np.pi * (72 * u + 26 * .05 * (1 - np.exp(-u / .05)))) * np.exp(-u / .17) + .12 * bp(rng.normal(size=n), 200, 900) * np.exp(-u / .05)
    else: y = .4 * np.sin(2 * np.pi * 235 * u) * np.exp(-u / .045) + .34 * bp(rng.normal(size=n), 500, 3200) * np.exp(-u / (.05 if tip == 't' else .025))
    iz.ek(t, y, v * (1 if tip == 'd' else .7) * rng.uniform(.88, 1), .08)
def dem(iz, t0, d, ps, v=.1): # yaylı dem
    n = int(SR * d); u = np.arange(n) / SR; y = np.zeros(n)
    for p in ps:
        for dt in (-.0016, .0013): f = F(p) * (1 + dt); y += sum(np.sin(2 * np.pi * f * h * u + rng.uniform(0, 6)) / h ** 1.25 for h in range(1, 12))
    y = lp(y, 900) * np.minimum(1, u / 1.4) * np.minimum(1, (d - u) / 1.4); iz.ek(t0, y, v / len(ps), 0)
def bitir(iz, ad, oda=.24):
    n = iz.n; x = iz.x; m = int(SR * 1.9); u = np.arange(m) / SR; y = x.copy()
    for c in (0, 1): ir = lp(rng.normal(size=m), 4200, 1) * np.exp(-u / .42); ir[:int(SR * .012)] = 0; ir /= np.sqrt((ir ** 2).sum()); y[:, c] += oda * fftconvolve(x.mean(1) * .6 + x[:, c] * .4, ir)[:len(x)]
    y[:len(y) - n] += y[n:]; y = y[:n]; y = np.tanh(y / np.abs(y).max() * 1.5); s = (y * 26000).astype('<i2').tobytes()  # kuyruk başa eklenir, döngü dikişsiz
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 's16le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', 'loudnorm=I=-17:TP=-1.5:LRA=11', '-ar', '44100', '-b:a', '112k', '-metadata', 'title=' + ad, ad + '.mp3'], input=s, check=True); print(ad, round(n / SR, 1), 'sn')

def katibim():
    k = .2; a = 'D5:1 Eb5:1 D5:1 C5:1 Bb4:1 A4:1 Bb4:1 C5:1 | D5:1 Eb5:1 D5:1 C5:1 Bb4:1 A4:1 G4:2 | A4:1 C5:1 Bb4:1 A4:1 A4:1 G4:1 G4:1 Fs4:1 | G4:6 r:2'
    b = 'G4:3 D5:1 D5:2 D5:2 | Eb5:1 D5:1 Eb5:1 F5:1 D5:2 D5:2 | C5:2 C5:2 Bb4:2 C5:2 | D5:1 Eb5:1 D5:1 C5:1 Bb4:1 A4:1 G4:2'; b2 = b[:b.rindex('|')] + '| D5:1 Eb5:1 D5:1 C5:1 Bb4:1 C5:1 D5:2'
    c = 'G4:3 A4:1 Bb4:2 C5:2 | D5:1 Eb5:1 D5:1 C5:1 Bb4:1 A4:1 G4:2 | A4:1 C5:1 Bb4:1 A4:1 A4:1 G4:1 Fs4:1 G4:1 | A4:6 r:2'; c2 = 'G4:3 A4:1 Bb4:2 C5:2 | D5:1 Eb5:1 D5:1 C5:1 Bb4:1 A4:1 G4:2 | A4:1 C5:1 Bb4:1 A4:1 A4:1 G4:1 G4:1 Fs4:1 | G4:6 r:2'
    S = [a, b, b2, c, c2, a, b, b2, c, c2]; O = 4 * 8 * k; iz = Iz(len(S) * O); G, D, C, A, Bb = 296, 327 - 53, 318 - 53, 305, 309
    for i, s in enumerate(S):
        L = oku(s, k); t = i * O
        if i in (0, 5): kanun(iz, L, t, .42); ud(iz, L, t, .34)
        elif i < 5: ney(iz, L, t, .3); (i > 2 and kanun(iz, L, t, .2, 1))
        else: kanun(iz, L, t, .34); ney(iz, L, t, .22 if i > 7 else .0001); ud(iz, L, t, .2)
        B = [(G, D + 53, Bb), (G, D + 53, Bb), (C + 53, G, 331), (D + 53, 305, G)] if s in (b, b2) else [(G, 327, Bb), (G, 327, Bb), (C + 53, 331, G), (D + 53, 344 - 53, A)] if s != c else [(G, 327, Bb), (G, 327, Bb), (C + 53, 331, G), (D + 53, 291, A)]
        if s in (a, c2): B[3] = (G, 327, Bb)
        for m, q in enumerate(B):
            for j, x in enumerate((0, 1, 2, 1)): ud(iz, [(q[x], .01)], t + (m * 8 + j * 2) * k, .3 if j else .42, -2 if not j else -1, -.3)
            for h, (tt, tip) in enumerate(((0, 'd'), (3, 't'), (4, 'd'), (6, 't'))): vur(iz, t + (m * 8 + tt) * k, tip, .5 if i else .3)
    dem(iz, 0, iz.n / SR, (296 - 106, 327 - 106), .05); bitir(iz, '1 Katibim')
def gulnihal():
    k = .4; g = 'D4:1 G4:1 G4:1 | D4:1 G4:1 G4:1 | Fs4:1 G4:1 A4:1 | G4:2 r:1 | G4:1 Bn4:1 Bn4:1 | G4:1 Bn4:1 Bn4:1 | As4:1 Bn4:1 C5:1 | Bn4:2 r:1 | Bn4:1 D5:1 D5:1 | Bn4:1 D5:1 D5:1 | Cs5:1 D5:1 E5:1 | D5:2 r:1 | A5:.5 G5:.5 F5:.5 E5:.5 D5:.5 E5:.5 | Fs5:.5 E5:.5 D5:.5 C5:.5 Bn4:.5 A4:.5 | Bn4:1 C5:1 D5:1 | G4:2 r:1'
    v = 'G4:2 Bn4:1 | A4:3 | D4:1 E4:1 Fs4:1 | G4:2 r:1'; w = 'G4:2 Bn4:1 | A4:3 | A4:1 Bn4:1 C5:1 | Bn4:2 r:1 | C5:2 E5:1 | D5:1 C5:1 Bn4:1 | A4:1 Bn4:1 C5:1 | Bn4:2 r:1 | ' + v
    S = [(g, 'k'), (v + '|' + v, 'n'), (w, 'n'), (v + '|' + v, 'h'), (w, 'h')]; T = sum(sum(d for _, d in oku(s, k)) for s, _ in S); iz = Iz(T); t = 0; ak = {'G': (243, 327 - 53, 313), 'D': (221, 291, 305), 'C': (265 - 53 + 53, 283, 296)}
    uyum = {g: 'GGDGGGGGGGDGDDGG', v + '|' + v: 'GDDGGDDG', w: 'GDDGCGDGGDDG'}
    for s, tur in S:
        L = oku(s, k)
        if tur == 'k': kanun(iz, L, t, .42, 0, .2); 
        if tur == 'n': ney(iz, L, t, .34); 
        if tur == 'h': ney(iz, L, t, .26); kanun(iz, L, t, .26, 1)
        for m, h in enumerate(uyum[s]):
            q = ak[h]; tm = t + m * 3 * k; ud(iz, [(q[0], .01)], tm, .42, 0, -.3)
            for j in (1, 2): ud(iz, [(q[1], .01)], tm + j * k, .2, 0, -.3); ud(iz, [(q[2], .01)], tm + j * k + .012, .2, 0, -.3)
            vur(iz, tm, 'd', .36); vur(iz, tm + k * 2, 't', .22)
        t += sum(d for _, d in L)
    dem(iz, 0, T, (296 - 106, 327 - 106), .05); bitir(iz, '2 Yine Bir Gulnihal')
def cecen():
    k = .148; s1 = 'A4:1 Bn4:1 C5:1 D5:1 E5:2 E5:2 | E5:6 r:2 | E5:1 D5:1 E5:1 A5:1 E5:4 | E5:1 D5:1 E5:1 A5:1 E5:4 | E5:1 D5:1 E5:1 A5:1 E5:1 D5:1 E5:1 A5:1 | E5:1 D5:1 E5:1 A5:1 E5:4 | D5:2 C5:1 E5:1 D5:2 r:2 | D5:2 C5:1 E5:1 D5:2 r:2 | D5:2 G5:1 F5:1 F5:1 E5:1 E5:1 D5:1 | D5:1 C5:1 C5:1 Bn4:1 Bn4:1 A4:1 Bn4:1 G4:1 | A4:1 G4:1 A4:1 Bn4:1 C5:1 D5:1 Bn4:1 G4:1 | A4:6 r:2'
    s2 = 'G4:1 A4:1 Bn4:1 C5:1 D5:1 E5:1 Fs5:1 G5:1 | A5:8 | A5:4 A5:4 | A5:4 A5:4 | G5:1 A5:1 A5:1 G5:1 G5:1 F5:1 F5:1 E5:1 | E5:1 D5:1 D5:1 C5:1 C5:1 Bn4:1 Bn4:1 A4:1 | A4:1 G4:1 A4:1 Bn4:1 C5:1 D5:1 Bn4:1 G4:1 | A4:6 r:2'
    S = [(s1, 0), (s1, 1), (s2, 1), (s2, 2), (s1, 2)]; T = sum(sum(d for _, d in oku(s, k)) for s, _ in S); iz = Iz(T); t = 0
    for s, y in S:
        L = oku(s, k); ud(iz, L, t, .5, 0, -.15); (y and kanun(iz, L, t, .3, 0, .3)); (y > 1 and ney(iz, L, t, .2))
        for m in range(int(round(sum(d for _, d in L) / (8 * k)))):
            tm = t + m * 8 * k; ud(iz, [(305 - 53, .01)], tm, .4, -1, -.35); ud(iz, [(336 - 53, .01)], tm + 4 * k, .26, -1, -.35)
            for tt, tip, v in ((0, 'd', .6), (2, 'k', .3), (3, 't', .4), (4, 'd', .5), (6, 't', .45), (7, 'k', .25)): (y or tt in (0, 4)) and vur(iz, tm + tt * k, tip, v)
        t += sum(d for _, d in L)
    dem(iz, 0, T, (305 - 106, 336 - 106), .05); bitir(iz, '3 Cecen Kizi', .18)
def sabah(): # özgün: hüseyni seyir, ağır
    k = .5; L = 'r:4 A4:1 Bn4:.5 C5:.5 D5:2 E5:4 r:1 D5:.5 E5:.5 F5:1 E5:1 D5:1 C5:1 D5:3 r:2 | E5:1 G5:1 A5:4 G5:.5 F5:.5 E5:3 r:1 D5:.5 C5:.5 D5:1 E5:1 C5:.5 Bn4:.5 A4:4 r:3 | A4:1 C5:1 Bn4:.5 A4:.5 G4:2 A4:1 Bn4:1 C5:3 r:1 D5:1 C5:.5 D5:.5 E5:3 D5:.5 C5:.5 Bn4:1 C5:1 r:2 | E5:2 F5:.5 E5:.5 D5:1 C5:1 D5:.5 C5:.5 Bn4:2 A4:.5 G4:.5 A4:6 r:5.5'
    N = oku(L, k); T = np.ceil(sum(d for _, d in N) / 4) * 4; iz = Iz(T); ney(iz, N, 0, .36); dem(iz, 0, T, (305 - 106, 336 - 106, 305 - 53), .13); des = (305 - 106, 305 - 53, 336 - 53, 305, 318, 305, 336 - 53, 305 - 53)
    for m in range(int(T / 4)):
        d2 = des if m % 4 != 2 else (296 - 106, 296 - 53, 327 - 53, 296, 313, 296, 327 - 53, 296 - 53)
        for j, p in enumerate(d2): ud(iz, [(p, .01)], m * 4 + j * .5, .3 if j else .42, 0, -.25)
        vur(iz, m * 4, 'd', .34); vur(iz, m * 4 + 2.5, 't', .14); vur(iz, m * 4 + 3, 'd', .2)
        if m % 2: kanun(iz, [(P['A4'], .12), (P['C5'], .12), (P['E5'], .12), (P['A5'], .3)], m * 4 + 3.2, .16, 0, .35, 9)
    bitir(iz, '4 Ocak Sabahi', .34)
if __name__ == "__main__":
    for f in (katibim, gulnihal, cecen, sabah): f()
