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

# Experiment 17: Watermarking\n# Aim: Insert a text watermark into an image\n\ntry:\n    img=read_image()
    text=input("Enter watermark text: ")
    out=img.copy()
    cv2.putText(out,text,(20,img.shape[0]-25),cv2.FONT_HERSHEY_SIMPLEX,1,(255,255,255),2)
    show("Watermarked Image",out)
    cv2.imwrite("watermarked_output.jpg",out)\nexcept Exception as error:\n    print("Error:", error)\n