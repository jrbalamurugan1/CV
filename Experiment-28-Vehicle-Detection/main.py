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

# Experiment 28: Vehicle Detection\n# Aim: Detect vehicles in video using background subtraction\n\ntry:\n    path=choose_file("Video files","*.mp4 *.avi *.mov *.mkv")
    cap=cv2.VideoCapture(path); bg=cv2.createBackgroundSubtractorMOG2()
    while True:
        ok,frame=cap.read()
        if not ok: break
        mask=bg.apply(frame)
        contours,_=cv2.findContours(mask,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
        for c in contours:
            if cv2.contourArea(c)>500:
                x,y,w,h=cv2.boundingRect(c); cv2.rectangle(frame,(x,y),(x+w,y+h),(0,255,0),2)
        cv2.imshow("Vehicle/Moving Object Detection",frame)
        if cv2.waitKey(30)&0xFF==ord('q'): break
    cap.release(); cv2.destroyAllWindows()\nexcept Exception as error:\n    print("Error:", error)\n