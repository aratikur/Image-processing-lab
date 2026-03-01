import cv2, numpy as np, matplotlib.pyplot as plt
from tkinter import Tk, filedialog

Tk().withdraw()
p = filedialog.askopenfilename()
if not p: exit()

g = cv2.cvtColor(cv2.imread(p), cv2.COLOR_BGR2GRAY).astype(np.float32)

kx = np.array([[-1,0,1],[-2,0,2],[-1,0,1]], np.float32)
ky = np.array([[-1,-2,-1],[0,0,0],[1,2,1]], np.float32)

gx = cv2.filter2D(g, -1, kx)
gy = cv2.filter2D(g, -1, ky)

sobel = np.sqrt(gx**2 + gy**2)
sobel = cv2.normalize(sobel, None, 0, 255, cv2.NORM_MINMAX).astype(np.uint8)

plt.subplot(121); plt.imshow(g, cmap='gray'); plt.axis('off'); plt.title("Gray")
plt.subplot(122); plt.imshow(sobel, cmap='gray'); plt.axis('off'); plt.title("Sobel")
plt.show()

cv2.imwrite("sobel_output.jpg", sobel)
print("Saved: sobel_output.jpg")