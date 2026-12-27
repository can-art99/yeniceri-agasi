"""Ekran görüntüsü netlik ölçümü: 402 piksel çizilip büyütülen görüntüde ince ayrıntı kalmaz."""
import sys
import numpy as np
from PIL import Image
im = Image.open(sys.argv[1]).convert('L'); W, H = im.size
A = np.asarray(im.crop((0, int(H * .07), W, int(H * .18)))).astype(float)
f = np.abs(np.fft.rfft(A - A.mean(1, keepdims=True), axis=1)).mean(0)
oran = f[W // 3 - 20:W // 3 + 20].mean() / f[W // 12:W // 6].mean()
print('NETLIK', im.size, round(oran, 3)); sys.exit(0 if len(sys.argv) > 2 or oran > .12 else 'bulanık')
