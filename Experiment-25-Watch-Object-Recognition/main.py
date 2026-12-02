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

# Experiment 25: Watch Object Recognition\n# Aim: Recognize a watch using template matching\n\ntry:\n    img=read_image()
    template_path=choose_file("Template image","*.jpg *.jpeg *.png *.bmp")
    template=cv2.imread(template_path)
    if template is None: raise SystemExit("Cannot read template image")
    gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
    tgray=cv2.cvtColor(template,cv2.COLOR_BGR2GRAY)
    th,tw=tgray.shape
    if th>gray.shape[0] or tw>gray.shape[1]: raise SystemExit("Template must be smaller than input image")
    res=cv2.matchTemplate(gray,tgray,cv2.TM_CCOEFF_NORMED)
    _,score,_,loc=cv2.minMaxLoc(res)
    cv2.rectangle(img,loc,(loc[0]+tw,loc[1]+th),(0,255,0),2)
    print("Match score:",round(score,3))
    show("Object Recognition",img)\nexcept Exception as error:\n    print("Error:", error)\n