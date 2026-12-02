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

# Experiment 35: Put Text On Image\n# Aim: Display user-entered text on image\n\ntry:\n    img=read_image()
    message=input("Enter text to display: ")
    cv2.putText(img,message,(20,50),cv2.FONT_HERSHEY_SIMPLEX,1,(0,0,255),2)
    show("Text on Image",img)\nexcept Exception as error:\n    print("Error:", error)\n