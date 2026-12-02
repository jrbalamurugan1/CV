import cv2
import numpy as np
import matplotlib.pyplot as plt
from tkinter import Tk, filedialog

def choose_file(label, pattern):
    root = Tk()
    root.withdraw()
    path = filedialog.askopenfilename(title="Select " + label,
        filetypes=[(label, pattern), ("All files", "*.*")])
    root.destroy()
    if not path:
        raise SystemExit("No file selected.")
    return path

def read_image():
    path = choose_file("Image", "*.jpg *.jpeg *.png *.bmp")
    image = cv2.imread(path)
    if image is None:
        raise SystemExit("Could not read the selected image.")
    return image

def show(title, image):
    cv2.imshow(title, image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

# Experiment 5: Color Histogram\n# Aim: Analyze histogram based on color levels\n\ntry:\n    img=read_image()
    plt.figure("Color Histogram")
    for i, color in enumerate(("b","g","r")):
        hist=cv2.calcHist([img],[i],None,[256],[0,256])
        plt.plot(hist, color=color)
    plt.xlim([0,256]); plt.xlabel("Pixel Intensity"); plt.ylabel("Number of Pixels")
    plt.title("Color Histogram"); plt.show()
    show("Original", img)\nexcept Exception as error:\n    print("Error:", error)\n