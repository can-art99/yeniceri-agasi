# Yeniçeri Ağası

Dikey, telefonda oynanan bir ocak simülasyonu. Neferini tasarlar, bıyığını uzatır, talim eder, geceleri ocak başında karar verir ve ağalığa yürürsün.

Derleme adımı yok, `index.html` bir web sunucusundan doğrudan açılır. İnternet gerekmez, kayıt telefonda durur (`yeniceri-agasi-minyatur-1`; bu ad değişirse eski kayıtlar açılmaz).

## Dosyalar (`js/`)

| Dosya | İçerik |
|---|---|
| `cizgi.js` | Kalem, renkler (`R`), desenler, ebru, yazı |
| `kisi.js` | Yüzler, başlıklar, canlı bıyık |
| `yigit.js` | Oyuncunun gövdesi, kolları, elleri. Duruş mizaçtan, kıyafet rütbeden gelir |
| `mekan.js` | Arka planlar ve yapılar |
| `kayitlar.js`, `ses.js` | Ses kayıtları (`ses-paket.py` yazar), zurna ve titreşim |
| `marslar.js` | Üç marşın perdeleri, usulleri |
| `oyun.js` | Durum, ekran motoru, açılış, ana ekran, rütbeler, ocak başı, ayarlar |
| `olay.js` | Karakter ekranı, tarihsel olaylar, sefer, çadır baskını |
| `oyunlar.js` | Tokat düellosu, mehter, gece kolu, kazan, berber |
| `mermer.js` | Tokadın ilk üç basamağı: mermer talimi |

`derle.py` oyunu tek dosyaya toplar (deneme sayfası için). `ios/` iPhone uygulama kabuğudur.

## TestFlight

Her değişiklikte uygulama derlenir ve simülatörde ekran ekran açılır. Yükleme burada değil, Apple anahtarlarının durduğu Rushpaca reposundaki **Yeniçeri TestFlight** akışındadır.

## Kaynaklar

- **Sesler:** Kenney, OpenGameArt, Freesound kayıtları, CC0 (github.com/ChrisWu132/game-sfx derlemesi).
- **Marşlar:** Ocak Marşı, Sefer Semaisi ve Zafer Nevbeti bu oyun için bestelendi (`js/marslar.js`). Usuller geleneksel mehter usulleridir.
- **Yazı tipleri:** Rakkas, Alegreya Sans (SIL OFL, `font/`).

Repodaki önceki sürüm `eski-surum` dalında durur.
