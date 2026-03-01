import cv2, numpy as np, matplotlib.pyplot as plt
from tkinter import Tk, filedialog

Tk().withdraw(); p = filedialog.askopenfilename()
if not p: exit()

g = cv2.cvtColor(cv2.imread(p), 6).astype(np.float32)

K = np.array([[0,1,0],
              [1,-4,1],
              [0,1,0]], np.float32)

lap = cv2.normalize(np.abs(cv2.filter2D(g,-1,K)),None,0,255,32).astype(np.uint8)

plt.subplot(121); plt.imshow(g,cmap='gray'); plt.axis('off')
plt.subplot(122); plt.imshow(lap,cmap='gray'); plt.axis('off')
plt.show()

cv2.imwrite("laplacian_output.jpg", lap)