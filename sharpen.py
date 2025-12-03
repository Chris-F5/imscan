#!/usr/bin/env python3

import cv2
import numpy as np
import scipy
import sys

def otsus_threshold(img):
    bins = np.bincount(img.flatten(), minlength=255)
    lower_expectation        = np.nan_to_num(np.cumsum(bins * np.arange(0, len(bins)))/np.cumsum(bins))
    lower_square_expectation = np.nan_to_num(np.cumsum(bins * np.arange(0, len(bins))**2)/np.cumsum(bins))
    lower_var                = lower_square_expectation - lower_expectation**2
    upper_expectation        = np.nan_to_num(np.cumsum(bins[::-1] * np.arange(0, len(bins))[::-1])[::-1]/np.cumsum(bins[::-1])[::-1])
    upper_square_expectation = np.nan_to_num(np.cumsum(bins[::-1] * np.arange(0, len(bins))[::-1]**2)[::-1]/np.cumsum(bins[::-1])[::-1])
    upper_var                = upper_square_expectation - upper_expectation**2
    otsus_var = np.cumsum(bins) * lower_var + np.cumsum(bins[::-1])[::-1] * upper_var
    threshold = np.argmin(otsus_var)
    return threshold

if len(sys.argv) != 3:
    print("invalid arg count")
    exit(1)

src = sys.argv[1]
dst = sys.argv[2]

img = cv2.imread(src, cv2.IMREAD_GRAYSCALE)
#t,img = cv2.threshold(img, 120, 255, cv2.THRESH_BINARY)
#
img = 255 - img
threshold = cv2.adaptiveThreshold(img, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 31, -3)
img[np.where(threshold == 0)] = 0

#img[np.where(threshold > 0)] = 0
#img = t

kernel = np.ones((3,3))
#img[np.where(img > 0)] = 255
for i in range(5):
    img[np.where(scipy.ndimage.convolve((img > 0)*1, kernel) < 5)] = 0

img = (np.power(img/255,1/3)*255).astype(int)

#img = cv2.morphologyEx(img, cv2.MORPH_CLOSE, kernel, iterations=1)
#img = cv2.morphologyEx(img, cv2.MORPH_OPEN, kernel, iterations=1)
#img = cv2.morphologyEx(img, cv2.MORPH_CLOSE, kernel, iterations=2)
#img = cv2.morphologyEx(img, cv2.MORPH_OPEN, kernel, iterations=2)

#img = (scipy.ndimage.convolve(img//255, kernel) >= 5)*255
#img = (scipy.ndimage.convolve(img//255, kernel) >= 5)*255
#img = (scipy.ndimage.convolve(img//255, kernel) >= 4)*255
#img = (scipy.ndimage.convolve(img//255, kernel) >= 4)*255

#img = np.where(img == 0, neighbours >= 4, neighbours > 4)*255
#b = img > 0
#img = scipy.ndimage.convolve((img > 4)*1, kernel)*255/9


#threshold = otsus_threshold(img)
#img[img > threshold] = 255
#img[img <= threshold] -= np.min(img)

#img = img * (255.0/np.min(img))
#cv2.rectangle(img, (10, 10), (10, 50), (50, 50))
alpha_img = np.zeros((img.shape[0], img.shape[1], 4))
alpha_img[:,:,0] = img
alpha_img[:,:,1] = img
alpha_img[:,:,2] = img
alpha_img[:,:,3] = (img > 0)*255
cv2.imwrite(dst, alpha_img)
