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

# Experiment 40: Video Text Extraction\n# Aim: Extract text from video using OCR\n\ntry:\n    try:
        import pytesseract
    except ImportError:
        raise SystemExit("Install OCR dependency: py -m pip install pytesseract; also install Tesseract OCR.")
    path=choose_file("Video files","*.mp4 *.avi *.mov *.mkv")
    cap=cv2.VideoCapture(path); frame_no=0
    while True:
        ok,frame=cap.read()
        if not ok: break
        if frame_no%15==0:
            text=pytesseract.image_to_string(frame)
            if text.strip(): print(f"Frame {frame_no}:\\n{text}")
        frame_no+=1
    cap.release()\nexcept Exception as error:\n    print("Error:", error)\n