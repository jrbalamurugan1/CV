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

# Experiment 14: Perspective Transformation\n# Aim: Perform perspective transformation\n\ntry:\n    img=read_image()
    h,w=img.shape[:2]
    src=np.float32([[0,0],[w-1,0],[0,h-1],[w-1,h-1]])
    dst=np.float32([[w*.1,h*.1],[w*.9,0],[0,h*.9],[w*.85,h*.85]])
    matrix=cv2.getPerspectiveTransform(src,dst)
    result=cv2.warpPerspective(img,matrix,(w,h))
    show("Original",img); show("Perspective",result)\nexcept Exception as error:\n    print("Error:", error)\n