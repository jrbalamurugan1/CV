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

# Experiment 16: Sobel Filter\n# Aim: Apply Sobel filter\n\ntry:\n    img=read_image()
    gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
    sx=cv2.Sobel(gray,cv2.CV_64F,1,0,ksize=3)
    sy=cv2.Sobel(gray,cv2.CV_64F,0,1,ksize=3)
    x=cv2.convertScaleAbs(sx); y=cv2.convertScaleAbs(sy)
    combined=cv2.addWeighted(x,.5,y,.5,0)
    show("Original",img); show("Sobel X",x); show("Sobel Y",y); show("Combined",combined)\nexcept Exception as error:\n    print("Error:", error)\n