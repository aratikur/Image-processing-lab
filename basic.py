import cv2
import matplotlib.pyplot as plt

# 1. Read an image from disk
# Replace 'image.jpg' with your image file path
image = cv2.imread('images2.jpg')

# Check if image loaded successfully
if image is None:
    raise FileNotFoundError("Image not found. Check the file path.")

# Convert BGR (OpenCV default) to RGB for correct display
image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

# 2. Display the original image
plt.figure(figsize=(6, 3))
plt.imshow(image_rgb)
plt.title("Original Image")
plt.axis("off")
plt.show()

# 3. Convert the image to grayscale
gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# 5. Display processed (grayscale) image
plt.figure(figsize=(6, 6))
plt.imshow(gray_image, cmap='gray')
plt.title("Grayscale Image")
plt.axis("off")
plt.show()