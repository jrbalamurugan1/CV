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

# Experiment 1: Grayscale\n# Aim: Read an image and convert it to grayscale\n\ntry:\n    img=read_image()
    gray=cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    show("Original", img); show("Grayscale", gray)\nexcept Exception as error:\n    print("Error:", error)\n