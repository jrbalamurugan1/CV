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

# Experiment 9: Image Scaling\n# Aim: Resize image bigger and smaller\n\ntry:\n    img=read_image()
    bigger=cv2.resize(img,None,fx=1.5,fy=1.5,interpolation=cv2.INTER_LINEAR)
    smaller=cv2.resize(img,None,fx=0.5,fy=0.5,interpolation=cv2.INTER_AREA)
    show("Original",img); show("Bigger",bigger); show("Smaller",smaller)\nexcept Exception as error:\n    print("Error:", error)\n