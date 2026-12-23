
import cv2
import numpy as np



# 1. Blur Function
def make_blurry(image):
    return cv2.GaussianBlur(image, (25, 25), 0)


# 2. Black and White Function
def make_black_white(image):
    return cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)


# 3. Pencil Sketch Function
def make_pencil(image):
    gray, color = cv2.pencilSketch(
        image,
        sigma_s=60,
        sigma_r=0.07,
        shade_factor=0.05
    )
    return gray


# 4. Texture Function (Emboss effect)
def make_texture(image):
    kernel = np.array([
        [-2, -1, 0],
        [-1,  1, 1],
        [ 0,  1, 2]
    ])

    textured = cv2.filter2D(image, -1, kernel)
    return textured


# 5. Anime / Cartoon Function
def make_anime(image):

    # Smooth image while preserving edges
    smooth = image.copy()

    for i in range(5):
        smooth = cv2.bilateralFilter(
            smooth, 9, 75, 75
        )

    # Detect edges
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    edges = cv2.adaptiveThreshold(
        gray,
        255,
        cv2.ADAPTIVE_THRESH_MEAN_C,
        cv2.THRESH_BINARY,
        9,
        9
    )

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
