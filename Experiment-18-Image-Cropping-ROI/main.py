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

# Experiment 18: Image Cropping ROI\n# Aim: Crop and display a region of interest\n\ntry:\n    img=read_image()
    h,w=img.shape[:2]
    x1,y1,x2,y2= w//4,h//4,3*w//4,3*h//4
    roi=img[y1:y2,x1:x2].copy()
    show("Original",img); show("Cropped ROI",roi)\nexcept Exception as error:\n    print("Error:", error)\n