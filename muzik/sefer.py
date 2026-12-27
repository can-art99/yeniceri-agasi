# "Ocak Sabahı"nın hareketli hâli: ney ezgisi + mehter usulü ve zurna + savaş davulları. Bütün ezgiler bu oyun için bestelendi.
from uret import *
def saw(f, u, hm, us=1.0): return sum(np.sin(2 * np.pi * h * np.cumsum(f) / SR + h * .7) / h ** us for h in range(1, hm))
def zurna(iz, L, t0, v=.2, pan=.12):
    t = t0
    for p, d in L:
        if p:
            n = int(SR * (d * .96 + .05)); u = np.arange(n) / SR; f = F(p) * (1 - .022 * np.exp(-u / .02)) * (1 + .0065 * np.clip((u - .18) / .2, 0, 1) * np.sin(2 * np.pi * 5.6 * u)); hm = int(min(18, 9000 / F(p))); y = saw(f, u, hm, .75); y = bp(y, 700, 4200) + .5 * bp(y, 1900, 3300); e = np.minimum(1, u / .015) * np.minimum(1, np.maximum(0, (n / SR - u)) / .045) * (.72 + .28 * np.exp(-u / .1)); iz.ek(t, y / 2.2 * e, v, pan)
        t += d
def boru(iz, L, t0, v=.3, ok=-1, pan=-.1): # boru ve yaylı kalabalığı
    t = t0
    for p, d in L:
        if p:
            n = int(SR * (d + .1)); u = np.arange(n) / SR; y = np.zeros(n)
            for dt in (-.004, 0, .0035): y += saw(np.full(n, F(p) * 2 ** ok * (1 + dt)), u, 16, 1.05)
            a, b = lp(y, 520), lp(y, 1700); w = np.minimum(1, u / .13) * np.exp(-np.maximum(0, u - .3) / 2.5); e = np.minimum(1, u / .05) * np.minimum(1, np.maximum(0, n / SR - u) / .12); iz.ek(t, (a * (1 - w) + b * w) / 3.4 * e, v, pan)
        t += d
def viyol(iz, p, t, d, v, pan=-.2): # kısa, sert pes yay
    n = int(SR * (d + .06)); u = np.arange(n) / SR; y = sum(saw(np.full(n, F(p) * (1 + x)), u, 20, .95) for x in (-.003, .003)); y = lp(y, 1100) * np.minimum(1, u / .012) * (.35 + .65 * np.exp(-u / .07)) * np.minimum(1, (n / SR - u) / .05) + .1 * bp(rng.normal(size=n), 600, 2500) * np.exp(-u / .02); iz.ek(t, y / 2.4, v, pan)
def kos(iz, t, v): n = int(SR * 1.1); u = np.arange(n) / SR; y = .55 * np.sin(2 * np.pi * (58 * u + 55 * .04 * (1 - np.exp(-u / .04)))) * np.exp(-u / .24) + .7 * np.sin(2 * np.pi * (118 * u + 60 * .03 * (1 - np.exp(-u / .03)))) * np.exp(-u / .13) + .3 * np.sin(2 * np.pi * 205 * u) * np.exp(-u / .06) + .5 * bp(rng.normal(size=n), 180, 1800) * np.exp(-u / .022); iz.ek(t, np.tanh(1.7 * y) * .75, v * rng.uniform(.93, 1), 0)
def nak(iz, t, v, pan=.3): n = int(SR * .16); u = np.arange(n) / SR; iz.ek(t + rng.uniform(0, .005), .5 * np.sin(2 * np.pi * 330 * u) * np.exp(-u / .03) + .4 * bp(rng.normal(size=n), 800, 4800) * np.exp(-u / .022), v * rng.uniform(.75, 1), pan)
def zil(iz, t, v): n = int(SR * 1.6); u = np.arange(n) / SR; y = sum(np.sin(2 * np.pi * f * u + f) for f in (2130, 2977, 3541, 4387, 5210, 6033)) / 6 + bp(rng.normal(size=n), 3500, 11000); iz.ek(t, y * np.exp(-u / .38) * np.minimum(1, u / .004), v, -.3)
A = 'A4:2 Bn4:1 C5:1 D5:4 | E5:6 D5:2 | E5:1 G5:1 A5:3 G5:1 F5:1 E5:1 | D5:6 r:2 | E5:2 D5:1 C5:1 D5:2 E5:2 | C5:3 Bn4:1 A4:4 | G4:2 A4:1 Bn4:1 C5:2 Bn4:1 G4:1 | A4:6 r:2'
B = 'E5:3 E5:1 E5:2 D5:2 | C5:1 D5:1 E5:2 A4:4 | D5:3 E5:1 F5:2 E5:2 | D5:2 C5:2 D5:4 | A5:3 G5:1 F5:2 E5:2 | D5:3 E5:1 C5:2 Bn4:2 | A4:1 Bn4:1 C5:1 D5:1 C5:2 Bn4:1 G4:1 | A4:4 A4:2 r:2'
C = 'A4:6 G4:2 | C5:4 Bn4:4 | A4:3 C5:1 D5:4 | E5:8 | F5:4 E5:4 | D5:3 C5:1 D5:4 | C5:2 Bn4:2 A4:2 G4:2 | A4:8'
KOK = {'g': 'AAAA', 'a': 'AADDAAGA', 'b': 'AADDADGA', 'c': 'AGDAFDGA'}; PES = dict(A=305 - 106, G=296 - 106, D=327 - 106, F=340 - 106)
def yap(ad, k, plan, W): # W: usul, savaş, zurna ağırlığı
    us, sv, zr = W; O = 8 * k; bol = {'g': 4, 'a': 8, 'b': 8, 'c': 8}; T = sum(bol[x[0]] for x in plan) * O; iz = Iz(T); t = 0
    for q, (s, g) in enumerate(plan): # g: 0 sakin .. 3 coşkun
        n = bol[s]
        if s == 'a': L = oku(A, k); ney(iz, L, t, .4 if g < 3 else .44); (g > 1 and kanun(iz, L, t, .2, 0, .3, 9)); (g > 2 and zurna(iz, L, t, .1 * zr))
        if s == 'b': L = oku(B, k); zurna(iz, L, t, .27 * zr); ney(iz, L, t, .2); boru(iz, [(p - 0, d) for p, d in L], t, .13 * sv)
        if s == 'c': L = oku(C, k); boru(iz, L, t, .5 * sv); boru(iz, L, t, .2 * sv, -2, .15); ney(iz, [(0, 4 * O)] + oku('A5:4 G5:4 | F5:3 E5:1 D5:4 | E5:2 D5:2 C5:2 Bn4:2 | A4:8', k), t, .2)
        for m in range(n):
            tm = t + m * O; r = PES[KOK[s][m]]; b5 = r + 31; son = m == n - 1
            for j, p in enumerate((r, r + 53, b5, r + 53, r, r + 53, b5, r + 53)): ud(iz, [(p + (53 if g < 1 else 0), .01)], tm + j * k, (.36 if j % 4 == 0 else .22) * (1 if g < 3 else .8), 0, -.3)
            if g > 1 or s == 'c':
                for j in (0, 3, 4, 6, 7) if s != 'c' else (0, 1, 2, 3, 4, 5, 6, 7): viyol(iz, r + 53 if s == 'c' and j % 4 in (1, 3) else r + (0 if r > 210 else 53), tm + j * k, k * .7, (.24 if s == 'c' else .13) * sv * (1.25 if j in (0, 4) else .85))
            # mehter usulü: düm . . tek düm . tek tek
            for tt, tip, v in ((0, 'd', .55), (3, 't', .4), (4, 'd', .5), (6, 't', .42), (7, 't', .3)): g > 0 and vur(iz, tm + tt * k, tip, v * us)
            if g < 1 and s == 'g': vur(iz, tm, 'd', .4); vur(iz, tm + 6 * k, 't', .25)
            if g: kos(iz, tm, (.3 + .14 * g) * us); (g > 1 and kos(iz, tm + 4 * k, (.2 + .1 * g) * us)); (s == 'c' and kos(iz, tm + 3 * k, .3 * us))
            if g > 1:
                for j in range(16): (j % 4 != 0) and nak(iz, tm + j * k / 2, (.07 + .035 * g) * us * (1.4 if j % 4 == 2 else .8))
                zil(iz, tm, .05 * g * us); (g > 2 and zil(iz, tm + 4 * k, .06 * us))
            if son and g and q + 1 < len(plan):
                for j in range(8): nak(iz, tm + 4 * k + j * k / 2, (.06 + .03 * j) * us, .1); kos(iz, tm + 4 * k + j * k / 2, (.08 + .035 * j) * us)
        t += n * O
    dem(iz, 0, T, (305 - 106, 336 - 106), .06); iz.x = np.stack([sosfilt(butter(2, 62, 'high', fs=SR, output='sos'), c) for c in iz.x.T], 1); iz.x -= .42 * np.stack([lp(c, 135, 1) for c in iz.x.T], 1); bitir(iz, ad, .24)
if __name__ == '__main__':
    yap('5 Ocak Yolu', .3, [('g', 0), ('a', 1), ('b', 2), ('a', 2), ('c', 2)], (.85, .8, .9))
    yap('6 Sefer Yolu', .262, [('g', 1), ('b', 2), ('c', 3), ('a', 2), ('b', 3)], (1.1, 1.15, 1.1))
