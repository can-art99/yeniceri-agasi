# "Cenk Havası": ceng-i harbî tarzında (neva, düyek) bu oyun için bestelendi. Çadır baskınında çalar.
from sefer import *
k = .222; O = 8 * k
P1 = 'D5:1 D5:1 D5:2 E5:1 D5:1 C5:2 | D5:1 D5:1 D5:2 E5:1 F5:1 E5:2 | D5:1 E5:1 D5:1 C5:1 D5:2 D5:2 | C5:1 Bn4:1 C5:1 D5:1 D5:4'
P2 = 'G5:2 G5:1 F5:1 E5:2 D5:2 | E5:2 E5:1 D5:1 C5:2 Bn4:2 | D5:2 D5:1 C5:1 Bn4:2 A4:2 | Bn4:1 C5:1 D5:1 Bn4:1 A4:4'
P3 = 'A5:4 G5:2 F5:2 | E5:3 F5:1 D5:4 | G5:3 F5:1 E5:2 D5:2 | C5:2 E5:2 D5:4'
P4 = 'A4:1 A4:1 C5:1 A4:1 D5:2 A4:2 | A4:1 A4:1 C5:1 D5:1 E5:2 D5:2 | A4:1 A4:1 C5:1 A4:1 D5:2 A4:2 | G4:1 A4:1 C5:1 Bn4:1 A4:4'
KK = {P1: 'DDDA', P2: 'GCGA', P3: 'DDGA', P4: 'AAAA'}; PS = dict(D=327 - 106, A=305 - 106, G=296 - 106, C=318 - 106)
plan = [(None, 1), (P1, 2), (P1, 3), (P2, 3), (P4, 2), (P3, 3), (P1, 3), (P2, 3)]; T = len(plan) * 4 * O; iz = Iz(T); t = 0
for q, (s, g) in enumerate(plan):
    if s:
        L = oku(s, k); (s != P4 and zurna(iz, L, t, .27)); (s != P4 and zurna(iz, L, t + .012, .12, -.3)); boru(iz, L, t, .42 if s in (P3, P4) else .2); boru(iz, L, t, .2 if s in (P3, P4) else .08, -2, .15); (s == P4 and ney(iz, oku('A5:8 | A5:4 G5:4 | A5:8 | F5:2 E5:2 D5:4', k), t, .16))
    for m in range(4):
        tm = t + m * O; r = PS[KK[s][m]] if s else PS['A']
        for j in range(8): viyol(iz, r + (0 if r > 210 else 53) + (31 if j in (3, 6) and s else 0), tm + j * k, k * .62, (.24 if j in (0, 3, 6) else .15) * (1 if s else .8))
        for j in (0, 3, 4, 6): kos(iz, tm + j * k, (.62 if j in (0, 4) else .36))
        for tt, tip, v in ((0, 'd', .5), (1, 't', .34), (3, 't', .42), (4, 'd', .5), (6, 't', .46), (7, 't', .26)): vur(iz, tm + tt * k, tip, v)
        for j in range(16): nak(iz, tm + j * k / 2, .1 * (1.6 if j % 4 == 2 else .8) * (1.1 if g > 2 else .8), .3 if j % 2 else -.1)
        zil(iz, tm, .12); (g > 2 and zil(iz, tm + 4 * k, .08))
        if m == 3:
            for j in range(8): nak(iz, tm + 4 * k + j * k / 2, .06 + .03 * j, .1); kos(iz, tm + 4 * k + j * k / 2, .1 + .04 * j)
    t += 4 * O
iz.x = np.stack([sosfilt(butter(2, 62, 'high', fs=SR, output='sos'), c) for c in iz.x.T], 1); iz.x -= .42 * np.stack([lp(c, 135, 1) for c in iz.x.T], 1); bitir(iz, '7 Cenk Havasi', .2); print(T)
