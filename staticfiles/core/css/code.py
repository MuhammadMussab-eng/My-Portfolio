import cv2
import numpy as np
from google.colab.patches import cv2_imshow


def mirror_image(image):
    height, width, channels = image.shape
    mirrored = np.zeros_like(image)
    for y in range(height):
        for x in range(width):
            mirrored[y][x] = image[y][width - 1 - x]
            return mirrored


img = cv2.imread("note.webp")
mirrored_img = mirror_image(img)
print("Original Image:")
cv2_imshow(img)
print("Mirrored Image:")
cv2_imshow(mirrored_img)
cv2.imwrite("note.webp", mirrored_img)