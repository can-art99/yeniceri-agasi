# Oyunu tek dosyaya toplar (deneme sayfası için). Asıl oyun index.html + js/ + font/.
import base64, glob
F = 'font/%s.woff2'; b = lambda p: base64.b64encode(open(p, 'rb').read()).decode(); css = ''
UL = 'U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD'; UE = 'U+0100-0130,U+0132-0151,U+0154-02BA,U+1E00-1E9F,U+20A0-20AB,U+20AD-20C0'
for ad, pk, dos, w in [('Rakkas', 'rakkas-6.0.0', 'rakkas-%s-400-normal', 400)] + [('AlegreyaS', 'alegreya-sans-6.0.1', 'alegreya-sans-%%s-%d-normal' % k, k) for k in (500, 700, 800)]:
    for s, u in (('latin', UL), ('latin-ext', UE)): css += "@font-face{font-family:%s;font-weight:%d;src:url(data:font/woff2;base64,%s) format('woff2');unicode-range:%s}\n" % (ad, w, b(F % (dos % s)), u)
kod = '\n'.join(open('js/%s.js' % a).read() for a in ['cizgi', 'kisi', 'mekan', 'kayitlar', 'ses', 'marslar', 'yigit', 'oyun', 'olay', 'oyunlar', 'mermer', 'baslat'])
h = open('sablon.html').read().replace('/*FONT*/', css).replace('/*KOD*/', kod.replace('</script', '<\\/script')); open('tek-dosya.html', 'w').write(h); print(len(h) // 1024, 'KB')
