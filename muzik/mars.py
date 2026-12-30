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
    # oyuncunun vuracağı notalarda saz hafifçe belli eder. Asıl vurguyu oyuncu çalar: doğru vurunca aynı perdeden 'mvurgu' da ses verir
    on, t = [], 0
    for p, d in L: on.append((t, p, d)); t += d
    for j, g, s in q['K']:
        tt = j * u; p, d_ = [(x, d) for a_, x, d in on if abs(a_ - tt) < .004][0]; d_ = min(d_, .55)
        kanun(iz, [(p, d_)], t0 + tt, .2 * g, 0, -.15, 9); kanun(iz, [(p, d_)], t0 + tt, .12 * g, -1, .2, 9); boru(iz, [(p, d_)], t0 + tt, (.12 if s else .17) * g)
    # arkada çok hafif usul: ölçünün yeri duyulsun ama oyuncunun davulunun önüne geçmesin
    for m in range(round(T / bar)):
        for j in range(q['n']): nak(iz, t0 + m * bar + j * u, .05 if j else .09, .3)
        (m % 4 == 0 and zil(iz, t0 + m * bar, .1))
    zil(iz, t0 + T, .2); kos(iz, t0 + T, .7)
    iz.x = np.stack([sosfilt(butter(2, 90, 'high', fs=SR, output='sos'), c) for c in iz.x.T], 1); iz.x += .35 * np.stack([sosfilt(butter(1, 2600, 'high', fs=SR, output='sos'), c) for c in iz.x.T], 1)
    y = iz.x.mean(1); y = np.tanh(y / np.quantile(np.abs(y), .999) * 1.15) * .82; y[:int(SR * .2)] = 0; y[:int(.0015 * SR)] = .95
    r = subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-b:a', '56k', '-map_metadata', '-1', '-f', 'mp3', '-'], input=y.astype('<f4').tobytes(), capture_output=True, check=True).stdout
    open('marslar/' + q['ad'] + '.mp3', 'wb').write(r); O.append(base64.b64encode(r).decode()); print(q['ad'], round(len(r) / 1024), 'KB', round(T, 1), 'sn', flush=True)
O and open(YENI + '/marskayit.js', 'w').write('// Marş kayıtları (muzik/mars.py üretir, ezgiler kamu malı ya da bu oyunun). İşaret vuruşu 0. saniyede, müzik ' + str(BAS) + '. saniyede.\nconst MARSKAYIT = ' + json.dumps(O) + ';\n')
# oyuncunun çalgıları
def tek(f, sn): iz = Iz(sn); f(iz); y = iz.x.mean(1); y = np.tanh(y / np.abs(y).max() * 1.5); k = int(np.argmax(np.abs(y) > .06)); y = y[k:k + int(sn * SR)]; y[-1500:] *= np.linspace(1, 0, 1500); return base64.b64encode(subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-c:a', 'pcm_s16le', '-ar', '32000', '-map_metadata', '-1', '-f', 'wav', '-'], input=(y * .8).astype('<f4').tobytes(), capture_output=True, check=True).stdout).decode()
def gov(iz, sn, L): # L: (Hz, kayma, güç, sönüm) gövde sesleri
    n = int(SR * sn); u = np.arange(n) / SR; iz.ek(0, sum(a * np.sin(2 * np.pi * (f * u + f * k * .02 * (1 - np.exp(-u / .02)))) * np.exp(-u / d) for f, k, a, d in L) * np.minimum(1, u / .001), 1, 0)
def cat(iz, a, b, v, d, t=0): n = int(SR * d * 7); u = np.arange(n) / SR; x = bp(rng.normal(size=n), a, b); iz.ek(t, x / np.abs(x).max() * np.exp(-u / d), v, 0)
def meydan(iz, v, sn=.3): n = int(SR * sn); u = np.arange(n) / SR; x = bp(rng.normal(size=n), 180, 1800); iz.ek(.018, x / np.abs(x).max() * np.exp(-u / .08), v, 0); # açık meydanda kısa yankı
def davul(iz): gov(iz, .9, [(56, 3, 1, .26), (92, 2.4, .8, .15), (163, 1.6, .4, .07)]); cat(iz, 900, 5200, .75, .008); cat(iz, 250, 900, .5, .03); meydan(iz, .16)
def nakk(iz): gov(iz, .34, [(196, 1.2, .7, .07), (312, .8, .8, .055), (498, .4, .45, .035)]); cat(iz, 1600, 7500, .85, .007); meydan(iz, .13, .25)
def tef(iz): gov(iz, .3, [(188, 1, .7, .06), (300, .5, .35, .04)]); cat(iz, 700, 4500, .7, .011); n = int(SR * .5); u = np.arange(n) / SR; x = sum(np.sin(2 * np.pi * f * u + f) for f in (5230, 6110, 7340, 8420, 9550)) / 5 + .8 * bp(rng.normal(size=n), 5500, 14000); iz.ek(0, x * (np.exp(-u / .085) + .7 * np.exp(-np.abs(u - .06) / .03) * (u > .03)), .42, 0); meydan(iz, .1, .25)
def zill(iz): n = int(SR * 1.2); u = np.arange(n) / SR; y = sum(a * np.sin(2 * np.pi * f * u + f) * np.exp(-u / d) for f, a, d in ((940, .35, .45), (1870, .6, .42), (2630, .65, .36), (3541, .6, .3), (4790, .5, .24), (6033, .5, .18), (7920, .4, .12))) / 2.2 + .9 * bp(rng.normal(size=n), 3500, 13000) * np.exp(-u / .18); iz.ek(0, y * np.minimum(1, u / .001), .8, 0); cat(iz, 500, 2500, .4, .012)
# doğru vuruşun perdesi: kanun, boru ve zurna ucu birlikte, kısa ve sert. Oyun en yakın kaydı seçip perdeye çeker
VB = [305, 332, 359]
def vurgu(p): return lambda iz: (kanun(iz, [(p, .5)], 0, .5, 0, 0, 9), kanun(iz, [(p, .5)], 0, .4, -1, 0, 9), boru(iz, [(p, .42)], 0, .62), keskin(iz, [(p, .16)], 0, .16, 0))
C = {'mdavul': [tek(davul, .85)], 'mnak': [tek(nakk, .34)], 'mtef': [tek(tef, .5)], 'mzil': [tek(zill, 1.1)], 'mvurgu': [tek(vurgu(p), .62) for p in VB]}
open(YENI + '/calgi.js', 'w').write('// Mehter oyununda vurulan çalgılar (muzik/mars.py üretir)\nObject.assign(KAYIT, ' + json.dumps(C) + ');\n'); print({k: len(v[0]) // 1024 for k, v in C.items()})
