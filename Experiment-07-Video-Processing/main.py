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

# Experiment 7: Video Processing\n# Aim: Play video in normal, slow and fast motion\n\ntry:\n    path=choose_file("Video files", "*.mp4 *.avi *.mov *.mkv")
    cap=cv2.VideoCapture(path)
    if not cap.isOpened(): raise SystemExit("Cannot open video")
    for mode, delay in (("Normal", int(1000/max(cap.get(cv2.CAP_PROP_FPS),1))), ("Slow",  int(1000/max(cap.get(cv2.CAP_PROP_FPS),1)*2)), ("Fast", max(1,int(1000/max(cap.get(cv2.CAP_PROP_FPS),1)//2)))):
        cap.set(cv2.CAP_PROP_POS_FRAMES,0)
        while True:
            ok, frame=cap.read()
            if not ok: break
            cv2.imshow(mode, frame)
            if cv2.waitKey(delay)&0xFF==ord('q'): break
        cv2.destroyAllWindows()
    cap.release()\nexcept Exception as error:\n    print("Error:", error)\n