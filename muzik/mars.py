# Mehter oyununun marş kayıtları: keskin zurna, kanun, boru ve hafif usul. Notalar js/marslar.js'ten okunur, vuruşlar aynı saate oturur.
# Dosya başında 0. saniyede bir işaret vuruşu var: oyun kaydı onunla hizalar (mp3 gecikmesi böyle sıfırlanır). Müzik 0.25. saniyede başlar.
from sefer import *
import json, subprocess, base64, sys
YENI = sys.argv[1] # oyunun js klasörü
M = json.loads(subprocess.run(['node', 'nota.js', YENI + '/marslar.js'], capture_output=True, text=True, check=True).stdout); BAS = .25
def keskin(iz, L, t0, v, pan, ok=0, kay=0):
    t = t0
    for p, d in L:
        if p:
            f0 = F(p) * 2 ** ok * (1 + kay); n = int(SR * (d * .9 + .03)); u = np.arange(n) / SR; f = f0 * (1 - .016 * np.exp(-u / .009)) * (1 + .006 * np.clip((u - .2) / .2, 0, 1) * np.sin(2 * np.pi * 5.8 * u)); y = saw(f, u, int(min(26, 12500 / f0)), .62)
            y = bp(y, 650, 5200) + .75 * bp(y, 2300, 4600) + .25 * bp(y, 5200, 9500); e = np.minimum(1, u / .004) * np.minimum(1, np.maximum(0, n / SR - u) / .028) * (.6 + .4 * np.exp(-u / .055)); y = y / 2.4 * e; y += .5 * bp(rng.normal(size=n), 2200, 8000) * np.exp(-u / .006); iz.ek(t, y, v, pan)
        t += d
def usul(iz, t, u, V, g):
    for j, s in V: (nak(iz, t + j * u, .2 * g, .25) if s else kos(iz, t + j * u, .42 * g))
O = []
for q in (M if '--calgi' not in sys.argv else []):
    u = q['u']; bar = q['n'] * u; L = [(p, d * u) for p, d in q['N']]; T = sum(d for _, d in L); iz = Iz(BAS + bar + T + 1.2); t0 = BAS + bar
    for j in range(q['n']): nak(iz, BAS + j * u, .2, .2)
    for j, s in q['V']: (nak(iz, BAS + j * u, .4) if s else kos(iz, BAS + j * u, .7))
    keskin(iz, L, t0, .27, .1); keskin(iz, L, t0 + .008, .11, -.35, 0, .004); keskin(iz, L, t0, .09, .3, -1); kanun(iz, L, t0, .2, 0, .2, 9)
    # vurgu: usulün her vuruşunda bütün saz, o an çalan perdeye birlikte basar. Oyuncunun davulu tam bu vurgunun üstüne oturur
    on, t = [], 0
    for p, d in L: on.append((t, p)); t += d
    vur_ = {j: (1., s) for j, s in q['V']}
    for j, s in q['D']: vur_.setdefault(j, (.5, s))
    R_ = round(T / bar)
    for m in range(R_):
        for j, (g, s) in sorted(vur_.items()):
            tt = m * bar + j * u; p = [x for a_, x in on if a_ <= tt + .01 and x]; p = p[-1] if p else [x for _, x in on if x][0]; d_ = u * (.95 if s else 1.5)
            kanun(iz, [(p, d_)], t0 + tt, .42 * g, 0, -.15, 9); kanun(iz, [(p, d_)], t0 + tt, .3 * g, -1, .2, 9); boru(iz, [(p, d_)], t0 + tt, (.3 if s else .46) * g)
        for j in range(q['n'] * 2): (j % 2 and nak(iz, t0 + m * bar + j * u / 2, .035, .3))
        (m % 4 == 0 and zil(iz, t0 + m * bar, .1))
    zil(iz, t0 + T, .2); kos(iz, t0 + T, .7)
    iz.x = np.stack([sosfilt(butter(2, 90, 'high', fs=SR, output='sos'), c) for c in iz.x.T], 1); iz.x += .35 * np.stack([sosfilt(butter(1, 2600, 'high', fs=SR, output='sos'), c) for c in iz.x.T], 1)
    y = iz.x.mean(1); y = np.tanh(y / np.quantile(np.abs(y), .999) * 1.15) * .82; y[:int(SR * .2)] = 0; y[:int(.0015 * SR)] = .95
    r = subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-b:a', '56k', '-map_metadata', '-1', '-f', 'mp3', '-'], input=y.astype('<f4').tobytes(), capture_output=True, check=True).stdout
    open('marslar/' + q['ad'] + '.mp3', 'wb').write(r); O.append(base64.b64encode(r).decode()); print(q['ad'], round(len(r) / 1024), 'KB', round(T, 1), 'sn', flush=True)
O and open(YENI + '/marskayit.js', 'w').write('// Marş kayıtları (muzik/mars.py üretir, ezgiler kamu malı ya da bu oyunun). İşaret vuruşu 0. saniyede, müzik ' + str(BAS) + '. saniyede.\nconst MARSKAYIT = ' + json.dumps(O) + ';\n')
# oyuncunun çalgıları
def tek(f, sn): iz = Iz(sn); f(iz); y = iz.x.mean(1); y = np.tanh(y / np.abs(y).max() * 1.5); k = int(np.argmax(np.abs(y) > .06)); y = y[k:k + int(sn * SR)]; y[-1500:] *= np.linspace(1, 0, 1500); return base64.b64encode(subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-c:a', 'pcm_s16le', '-ar', '32000', '-f', 'wav', '-'], input=(y * .8).astype('<f4').tobytes(), capture_output=True, check=True).stdout).decode()
def davul(iz): kos(iz, 0, .9); n = int(SR * .1); u = np.arange(n) / SR; iz.ek(0, bp(rng.normal(size=n), 1200, 6500) * np.exp(-u / .007), .5, 0)
def nakk(iz): n = int(SR * .2); u = np.arange(n) / SR; iz.ek(0, .7 * np.sin(2 * np.pi * (300 * u + 1.2 * (1 - np.exp(-u / .02)))) * np.exp(-u / .05) + .4 * np.sin(2 * np.pi * 517 * u) * np.exp(-u / .03) + .6 * bp(rng.normal(size=n), 1500, 7500) * np.exp(-u / .008), .8, 0)
def tef(iz): n = int(SR * .42); u = np.arange(n) / SR; z = sum(np.sin(2 * np.pi * f * u + f) for f in (5230, 6110, 7340, 8420, 9550)) / 5 + .8 * bp(rng.normal(size=n), 5500, 14000); e = np.exp(-u / .07) + .6 * np.exp(-np.abs(u - .055) / .03) * (u > .03); iz.ek(0, .5 * bp(rng.normal(size=n), 700, 4500) * np.exp(-u / .012) + .35 * np.sin(2 * np.pi * 235 * u) * np.exp(-u / .05) + .45 * z * e, .8, 0)
def zill(iz): n = int(SR * .95); u = np.arange(n) / SR; y = sum(a * np.sin(2 * np.pi * f * u + f) * np.exp(-u / d) for f, a, d in ((1870, .5, .35), (2630, .6, .3), (3541, .6, .26), (4790, .5, .2), (6033, .5, .16), (7920, .4, .1))) / 2.2 + .9 * bp(rng.normal(size=n), 4000, 13000) * np.exp(-u / .16); iz.ek(0, y * np.minimum(1, u / .0015), .8, 0)
C = {'mdavul': [tek(davul, .55)], 'mnak': [tek(nakk, .25)], 'mtef': [tek(tef, .45)], 'mzil': [tek(zill, 1)]}
open(YENI + '/calgi.js', 'w').write('// Mehter oyununda vurulan çalgılar (muzik/mars.py üretir)\nObject.assign(KAYIT, ' + json.dumps(C) + ');\n'); print({k: len(v[0]) // 1024 for k, v in C.items()})
