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

# Experiment 15: Harris Corner Detection\n# Aim: Detect corners using Harris method\n\ntry:\n    img=read_image()
    gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
    gray=np.float32(gray)
    corners=cv2.cornerHarris(gray,2,3,0.04)
    corners=cv2.dilate(corners,None)
    out=img.copy(); out[corners>0.01*corners.max()]=[0,0,255]
    show("Original",img); show("Harris Corners",out)\nexcept Exception as error:\n    print("Error:", error)\n