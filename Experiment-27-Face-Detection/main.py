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

# Experiment 27: Face Detection\n# Aim: Detect and locate human faces\n\ntry:\n    img=read_image()
    gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
    cascade=cv2.CascadeClassifier(cv2.data.haarcascades+"haarcascade_frontalface_default.xml")
    faces=cascade.detectMultiScale(gray,1.1,5)
    for (x,y,w,h) in faces: cv2.rectangle(img,(x,y),(x+w,y+h),(0,255,0),2)
    print("Faces detected:",len(faces)); show("Face Detection",img)\nexcept Exception as error:\n    print("Error:", error)\n