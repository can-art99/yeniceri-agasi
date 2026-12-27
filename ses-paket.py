# Gerçek kayıtlar (CC0: Kenney, OpenGameArt, Freesound). Kullanım: python3 ses-paket.py <game-sfx klasörü>
import subprocess, sys, base64, json, os
D = os.path.join(sys.argv[1], 'public/sounds')
S = {  # ad: [(dosya, süre, ek süzgeç)]
 'dokun': [('impact-sounds/impactWood_light_00%d' % i, .15, 'lowpass=3600') for i in (0, 1, 3)],
 'tokat': [('opengameart/slap-1', .6, ''), ('opengameart/clap-1', .4, ''), ('opengameart/clap-2', .4, '')],
 'savur': [('opengameart/whoosh-%d' % i, .5, '') for i in (1, 2, 4)],
 'blok': [('impact-sounds/impactPunch_medium_00%d' % i, .35, '') for i in (0, 2)],
 'dum': [('impact-sounds/impactSoft_heavy_00%d' % i, .6, 'lowpass=1400,bass=g=9:f=85') for i in (0, 1)] ,
 'davul': [('opengameart/drum-%d' % i, .7, '') for i in (1, 2, 3, 4, 5)],
 'zil': [('freesound/tambourine-%d' % i, .5, '') for i in (1, 3)],
 'para': [('rpg-audio/handleCoins', .8, ''), ('rpg-audio/handleCoins2', .8, '')],
 'kilic': [('rpg-audio/drawKnife%d' % i, .5, '') for i in (1, 2, 3)],
 'kapi': [('rpg-audio/doorOpen_1', .8, ''), ('rpg-audio/doorClose_1', .7, '')],
 'adim': [('rpg-audio/footstep0%d' % i, .25, '') for i in (0, 2, 4, 6)],
 'sap': [('opengameart/splash-%d' % i, .6, '') for i in (4, 5)],
 'metal': [('impact-sounds/impactMetal_medium_001', .4, ''), ('impact-sounds/impactPlate_heavy_001', .6, '')],
 'makas': [('opengameart/scissors-%d' % i, .5, '') for i in (1, 2)],
 'kopek': [('opengameart/dog-%d' % i, .8, '') for i in (1, 2)],
 'horoz': [('freesound/rooster-1', 2.6, '')],
 'alkis': [('opengameart/applause-1', 3, '')],
 'saskin': [('freesound/gasp-1', .9, '')],
 'can': [('opengameart/ding-1', 1.2, '')],
 'deri': [('rpg-audio/handleSmallLeather', .4, '')],
 'kus': [('opengameart/bird-1', 6, ''), ('opengameart/bird-3', 5, '')],
 'marti': [('opengameart/seagull-1', 3, '')],
 'cekirge': [('opengameart/crickets-1', 8, '')], 'ates': [('opengameart/campfire-1', 8, '')], 'kalabalik': [('opengameart/crowd-1', 9, 'lowpass=2600')],
}
KIS = {'kalabalik': -20, 'cekirge': -20, 'ates': -12, 'kus': -14, 'marti': -14, 'horoz': -10, 'alkis': -8}  # kayıt kaynağında kısılır
o = {}
for ad, L in S.items():
    for f, sn, ek in L:
        y = os.path.join(D, f + '.mp3')
        if not os.path.exists(y): print('YOK', f); continue
        st = 'silenceremove=start_periods=1:start_threshold=-45dB,' if ad not in ('cekirge', 'ates', 'kalabalik') else ''
        r = subprocess.run(['ffmpeg', '-v', 'error', '-i', y, '-t', str(sn), '-ac', '1', '-ar', '32000', '-af', st + (ek + ',' if ek else '') + 'alimiter=limit=0.9' + (',volume=%sdB' % KIS[ad] if ad in KIS else ''), '-b:a', '56k', '-map_metadata', '-1', '-f', 'mp3', '-'], capture_output=True); o.setdefault(ad, []).append(base64.b64encode(r.stdout).decode())
open('js/kayitlar.js', 'w').write('// CC0 kayıtlar: Kenney, OpenGameArt, Freesound (github.com/ChrisWu132/game-sfx derlemesi). ses-paket.py yazar.\nconst KAYIT = ' + json.dumps(o) + ';\n'); print(os.path.getsize('js/kayitlar.js') // 1024, 'KB', {k: len(v) for k, v in o.items()})
