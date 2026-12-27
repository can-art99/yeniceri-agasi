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
| `carsi.js` | Kapalıçarşı, kuşam, erzak ve günlük giriş hakkı |
| `marslar.js` | Yedi marşın perdeleri, usulleri |
| `oyun.js` | Durum, ekran motoru, açılış, ana ekran, rütbeler, ocak başı, ayarlar |
| `olay.js` | Karakter ekranı, tarihsel olaylar, sefer, çadır baskını |
| `oyunlar.js` | Tokat düellosu, mehter, gece kolu, kazan, berber |
| `mermer.js` | Tokadın ilk üç basamağı: mermer talimi |

`derle.py` oyunu tek dosyaya toplar (deneme sayfası için). `ios/` iPhone uygulama kabuğudur.

## TestFlight

Her değişiklikte uygulama derlenir ve simülatörde ekran ekran açılır. Yükleme burada değil, Apple anahtarlarının durduğu Rushpaca reposundaki **Yeniçeri TestFlight** akışındadır.

## Kaynaklar

- **Sesler:** Kenney, OpenGameArt, Freesound kayıtları, CC0 (github.com/ChrisWu132/game-sfx derlemesi).
- **Müzikler:** Ocak Yolu (giriş), Sefer Yolu (oyun) ve Cenk Havası (çadır baskını) bu oyun için bestelendi, `muzik/` klasöründeki kodla üretilir.
- **Marşlar:** Ceddin Deden (İsmail Hakkı Bey ö. 1927, Ali Rıza Bey ö. 1934), Gafil Ne Bilir (İsmail Hakkı Bey) ve Yürük Semai (Zurnazen İbrahim Ağa, 17. yy). Ezgiler kamu malıdır. Düzenleme ve seslendirme bu oyuna aittir (`js/marslar.js`), ses kaydı kullanılmaz. Ezgiler SymbTr arşivindeki notalarla karşılaştırıldı, dosyaları oyunda yer almaz.
- **Yazı tipleri:** Rakkas, Alegreya Sans (SIL OFL, `font/`).

Repodaki önceki sürüm `eski-surum` dalında durur.
