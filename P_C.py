
import cv2
import numpy as np

# 7. Ghibli-inspired Painting Effect
def make_ghibli(image):

    # Create a smooth painterly effect
    smooth = cv2.stylization(
        image,
        sigma_s=60,
        sigma_r=0.35
    )

    # Convert to HSV for color enhancement
    hsv = cv2.cvtColor(smooth, cv2.COLOR_BGR2HSV)

    h, s, v = cv2.split(hsv)

    # Increase color saturation
    s = cv2.convertScaleAbs(s, alpha=1.25, beta=10)

    # Slightly brighten the image
    v = cv2.convertScaleAbs(v, alpha=1.08, beta=8)

    # Combine channels
    enhanced = cv2.merge((h, s, v))

    # Convert back to BGR
    result = cv2.cvtColor(enhanced, cv2.COLOR_HSV2BGR)

    return result




def make_blurry(image):
    # Scale kernel gently with image size so high-res photos aren't under-blurred
    h, w = image.shape[:2]
    k = max(15, (min(h, w) // 45) | 1)  # odd kernel
    return cv2.GaussianBlur(image, (k, k), 0)


def make_black_white(image):
    # Warm-neutral studio B&W with subtle S-curve contrast instead of flat luma
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255.0
    # Gentle S-curve (gamma + contrast lift)
    curve = 1.0 / (1.0 + np.exp(-8.0 * (gray - 0.5)))
    curve = (curve - curve.min()) / (curve.max() - curve.min() + 1e-6)
    bw = (curve * 255.0).clip(0, 255).astype(np.uint8)
    return cv2.cvtColor(bw, cv2.COLOR_GRAY2BGR)


def make_pencil(image):
    # Dodge-and-burn graphite sketch (much cleaner than raw pencilSketch)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    inv = 255 - gray
    blur = cv2.GaussianBlur(inv, (21, 21), 0)
    denom = np.maximum(255 - blur.astype(np.float32), 1.0)
    sketch = np.clip((gray.astype(np.float32) * 255.0) / denom, 0, 255).astype(np.uint8)
    # Soft grain/contrast polish
    sketch = cv2.convertScaleAbs(sketch, alpha=1.08, beta=-6)
    return cv2.cvtColor(sketch, cv2.COLOR_GRAY2BGR)


def make_texture(image):
    # Crisp relief/emboss using luminance + subtle color retention
    lab = cv2.cvtColor(image, cv2.COLOR_BGR2LAB).astype(np.float32)
    l_chan = lab[:, :, 0]
    kernel = np.array([
        [-2.0, -1.0, 0.0],
        [-1.0,  1.0, 1.0],
        [ 0.0,  1.0, 2.0],
    ], dtype=np.float32)
    embossed_l = cv2.filter2D(l_chan, -1, kernel) + 128.0
    lab[:, :, 0] = np.clip(embossed_l, 0, 255)
    # Mute chroma slightly so relief reads cleanly instead of neon-clipping
    lab[:, :, 1:] = 128.0 + (lab[:, :, 1:] - 128.0) * 0.35
    return cv2.cvtColor(lab.astype(np.uint8), cv2.COLOR_LAB2BGR)


def make_anime(image):
    # Quantized cel-shading + clean ink lines (avoids muddy 5x bilateral loops)
    h, w = image.shape[:2]
    work = cv2.resize(image, (min(w, 1280), int(h * min(w, 1280) / w)), interpolation=cv2.INTER_AREA)

    # Edge-preserving color smoothing
    smooth = work.copy()
    for _ in range(2):
        smooth = cv2.bilateralFilter(smooth, d=9, sigmaColor=55, sigmaSpace=55)

    # Subtle palette quantization for cel look
    levels = 8
    quantized = np.floor(smooth.astype(np.float32) / (256.0 / levels)) * (256.0 / levels)
    quantized = quantized.clip(0, 255).astype(np.uint8)

    # Clean ink outline
    gray = cv2.cvtColor(work, cv2.COLOR_BGR2GRAY)
    gray_blur = cv2.medianBlur(gray, 5)
    edges = cv2.adaptiveThreshold(
        gray_blur, 255,
        cv2.ADAPTIVE_THRESH_MEAN_C,
        cv2.THRESH_BINARY,
        blockSize=9, C=4
    )
    edges_bgr = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)

    anime = cv2.bitwise_and(quantized, edges_bgr)
    if (w, h) != (work.shape[1], work.shape[0]):
        anime = cv2.resize(anime, (w, h), interpolation=cv2.INTER_CUBIC)
    return anime



    # Combine smooth colors with edges
    edges = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)

    anime = cv2.bitwise_and(smooth, edges)

    return anime


# 6. Original Image Function
def original_image(image):
    return image

# Main Function
def image_editor():

    # Load image
    image = cv2.imread("US.jpeg")

    if image is None:
        print("Image not found!")
        return

    while True:

        print("\n====== IMAGE EDITOR ======")
        print("1. Blur")
        print("2. Black and White")
        print("3. Pencil Sketch")
        print("4. Texture")
        print("5. Anime Style")
        print("6. Original Image")
        print("0. Exit")

        choice = input("\nWhat would you like to do? ")

        if choice == "1":
            result = make_blurry(image)
            name = "blur"

        elif choice == "2":
            result = make_black_white(image)
            name = "black_white"

        elif choice == "3":
            result = make_pencil(image)
            name = "pencil"

        elif choice == "4":
            result = make_texture(image)
            name = "texture"

        elif choice == "5":
            result = make_anime(image)
            name = "anime"

        elif choice == "6":
            result = original_image(image)
            name = "original"

        elif choice == "0":
            print("Exiting Image Editor...")
            break

        else:
            print("Invalid choice! Try again.")
            continue

        # Display result
        cv2.imshow("Edited Image", result)

        # Save result
        cv2.imwrite(name + "_image.jpg", result)

        print("Image saved successfully!")

        cv2.waitKey(0)
        cv2.destroyAllWindows()


# Run program
image_editor()
