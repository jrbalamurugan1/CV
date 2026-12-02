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

# Experiment 26: Reverse Video\n# Aim: Create a video in reverse mode\n\ntry:\n    path=choose_file("Video files","*.mp4 *.avi *.mov *.mkv")
    cap=cv2.VideoCapture(path)
    frames=[]
    fps=cap.get(cv2.CAP_PROP_FPS) or 25
    while True:
        ok,frame=cap.read()
        if not ok: break
        frames.append(frame)
    cap.release()
    if not frames: raise SystemExit("No frames read")
    h,w=frames[0].shape[:2]
    writer=cv2.VideoWriter("reversed_video.avi",cv2.VideoWriter_fourcc(*"XVID"),fps,(w,h))
    for frame in reversed(frames): writer.write(frame)
    writer.release()
    print("Saved reversed_video.avi")\nexcept Exception as error:\n    print("Error:", error)\n