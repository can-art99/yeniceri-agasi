// MARŞLAR: üçü de bu oyun için bestelendi. Usuller gelenekseldir (sofyan, yürük semai, düyek), ezgiler özgündür.
// Perdeler 53 koma sistemiyle (La4 = 305). Harf perde, sayı süre (birim: sekizlik). V: usul vuruşları [birim, 0 düm / 1 tek], D: velvele
const PERDE = { g: 296, A: 305, x: 310, S: 312, B: 313, C: 318, y: 322, D: 327, E: 336, F: 340, f: 345, G: 349, H: 358, b: 366 };
const ezgi = (bolum, sira) => sira.split('').flatMap(k => bolum[k].join(' ').split(/\s+/).map(t => [PERDE[t[0]], +t.slice(1) * 12]));
const MARS = [
  { ad: 'Ocak Marşı', kim: 'Hüseyni, ağır yürüyüş', usul: 'Sofyan', n: 8, u: .31, b: 12, V: [[0, 0], [4, 1], [6, 1]], D: [[0, 0], [2, 1], [4, 0], [6, 1], [7, 1]],
    N: ezgi({ a: ['A1 D1 D2 E1 D1 C2', 'D1 E1 G2 E1 D1 E2', 'G1 F1 E2 D1 C1 D2', 'C1 S1 A2 g1 S1 A2'], b: ['H2 G1 E1 G2 E2', 'D1 E1 F1 E1 D2 A2', 'H1 H1 G1 E1 F1 E1 D2', 'E1 D1 C1 S1 A4'], c: ['D3 E1 C2 A2', 'C3 D1 S2 g2', 'A1 S1 C1 D1 E2 D2', 'G1 E1 D1 S1 A4'] }, 'aabcab') },
  { ad: 'Sefer Semaisi', kim: 'Hicaz, yola çıkış havası', usul: 'Yürük', n: 6, u: .33, b: 12, V: [[0, 0], [2, 1], [3, 0], [4, 1]], D: [[0, 0], [1, 1], [2, 1], [3, 0], [4, 1]],
    N: ezgi({ a: ['D1 y1 x1 A1 x1 y1', 'D2 E1 D1 y1 D1', 'E1 F1 E1 D1 y1 x1', 'y1 x1 A1 A2 g1'], b: ['H2 G1 F1 E1 D1', 'G2 F1 E1 D1 y1', 'F1 E1 D1 y1 D1 E1', 'D3 D2 E1'], c: ['D1 E1 F1 G2 F1', 'E1 D1 y1 x2 y1', 'D1 y1 x1 y1 x1 A1', 'A3 A3'] }, 'aabcabc') },
  { ad: 'Zafer Nevbeti', kim: 'Rast, alay havası', usul: 'Düyek', n: 8, u: .31, b: 12, V: [[0, 0], [1, 1], [3, 1], [4, 0], [6, 1]], D: [[0, 0], [1, 1], [3, 1], [4, 0], [6, 1], [7, 1]],
    N: ezgi({ a: ['g1 B1 D2 D1 E1 D2', 'E1 f1 G2 D1 B1 D2', 'C1 E1 D1 C1 B2 A2', 'B1 D1 C1 A1 g4'], b: ['G2 f1 G1 H2 G2', 'b1 H1 G1 f1 E2 D2', 'E1 G1 f1 E1 D1 C1 B2', 'A1 C1 B1 A1 g4'], c: ['D1 D1 B1 D1 G3 f1', 'E1 E1 C1 E1 H3 G1', 'f1 E1 D1 f1 G1 E1 C1 A1', 'B1 A1 B1 C1 D4'] }, 'abacba') }];
