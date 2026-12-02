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

# Experiment 32: Four Color Boxes\n# Aim: Create white image with four colored corner boxes\n\ntry:\n    width=int(input("Enter image width: "))
    height=int(input("Enter image height: "))
    img=np.full((height,width,3),255,np.uint8)
    bh,bw=max(1,height//10),max(1,width//10)
    img[0:bh,0:bw]=(0,0,0)                 # Black
    img[0:bh,width-bw:width]=(255,0,0)     # Blue (BGR)
    img[height-bh:height,0:bw]=(0,255,0)  # Green
    img[height-bh:height,width-bw:width]=(0,0,255) # Red
    show("Four Color Boxes",img)\nexcept Exception as error:\n    print("Error:", error)\n