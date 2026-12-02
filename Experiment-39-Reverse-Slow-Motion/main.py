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

# Experiment 39: Reverse Slow Motion\n# Aim: Play video in reverse slow motion\n\ntry:\n    path=choose_file("Video files","*.mp4 *.avi *.mov *.mkv")
    cap=cv2.VideoCapture(path); frames=[]
    while True:
        ok,frame=cap.read()
        if not ok: break
        frames.append(frame)
    cap.release()
    for frame in reversed(frames):
        cv2.imshow("Reverse Slow Motion",frame)
        if cv2.waitKey(100)&0xFF==ord('q'): break
    cv2.destroyAllWindows()\nexcept Exception as error:\n    print("Error:", error)\n