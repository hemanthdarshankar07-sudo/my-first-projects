 
import cv2 
img = cv2.imread(r"C:\Users\HEMANTH KUMAR\Pictures\Screenshots\Screenshot 2026-11-29 001952.png")
if img is None:
    print("Image not found")
else:
    print("Image loaded successfully!")
    if cv2.imwrite("output1.png", img):
        print("Image saved successfully!")
        output1 = cv2.imread("output1.png")
        if output1 is not None and img.shape == output1.shape and (img == output1).all():
            print("The images are the same.")
        else:
            print("The images are different.")
    else:
        print("Failed to save image.")