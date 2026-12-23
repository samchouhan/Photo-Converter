
import cv2

# Load original image file
image = cv2.imread("me.jpeg")

if image is None:
    print("Image not found!")
    exit()

# Convert image into grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Invert grayscale image
inverted = 255 - gray

# Apply Gaussian Blur
blur = cv2.GaussianBlur(inverted, (21, 21), 0)

# Invert blurred image
inverted_blur = 255 - blur

# Create pencil sketch
sketch = cv2.divide(gray, inverted_blur, scale=256.0)

# Display images
cv2.imshow("Original Image", image)
cv2.imshow("Pencil Sketch", sketch)

# Save sketch
cv2.imwrite("pencil_sketch.jpg", sketch)

cv2.waitKey(0)
cv2.destroyAllWindows()

print("Sketch created successfully!")
