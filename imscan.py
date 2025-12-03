import cv2
import numpy as np

img = cv2.imread("./src.jpg", cv2.IMREAD_GRAYSCALE)
print(np.max(img))
print(np.min(img))
print(img)
min = np.min(img)
max = np.max(img)
img = (img - min) * (255/(max-min))
cv2.imwrite('./dst.jpg', img)
