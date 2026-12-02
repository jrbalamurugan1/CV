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

# Experiment 13: Affine Transformation\n# Aim: Perform affine transformation\n\ntry:\n    img=read_image()
    h,w=img.shape[:2]
    src=np.float32([[0,0],[w-1,0],[0,h-1]])
    dst=np.float32([[0,h*0.1],[w*0.9,h*0.2],[w*0.1,h*0.9]])
    matrix=cv2.getAffineTransform(src,dst)
    result=cv2.warpAffine(img,matrix,(w,h))
    show("Original",img); show("Affine Transformation",result)\nexcept Exception as error:\n    print("Error:", error)\n