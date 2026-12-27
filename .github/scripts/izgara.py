"""Ekran 402 pikselden mi büyütülmüş: üçlü ızgarada ikinci fark oranı. 1'e yakın net, 3 ve üstü bulanık."""
import sys
import numpy as np
from PIL import Image
A = np.asarray(Image.open(sys.argv[1]).convert('L')).astype(float); m = A.shape[1] // 402 or 3
B = A[int(A.shape[0]*.1):int(A.shape[0]*.9)]; d = np.abs(B[:, :-2] - 2*B[:, 1:-1] + B[:, 2:]).mean(0); q = [float(d[i::m].mean()) for i in range(m)]
print('IZGARA', sys.argv[1], A.shape[::-1], [round(x, 3) for x in q], 'BULANIK' if max(q) > 2.5*min(q) else 'NET')
sys.exit('görüntü bulanık' if max(q) > 2.5*min(q) and len(sys.argv) < 3 else 0)
