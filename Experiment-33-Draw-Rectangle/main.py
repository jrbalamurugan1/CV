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

# Experiment 33: Draw Rectangle\n# Aim: Draw rectangle on white image\n\ntry:\n    width=int(input("Enter image width: ")); height=int(input("Enter image height: "))
    img=np.full((height,width,3),255,np.uint8)
    cv2.rectangle(img,(width//4,height//4),(3*width//4,3*height//4),(0,0,255),3)
    show("Rectangle",img)\nexcept Exception as error:\n    print("Error:", error)\n