# Computer Vision Practical – Python & OpenCV

Contains 40 separately organised Python practical programs based on the experiment list in the supplied Computer Vision Laboratory record.

## Setup (Windows / VS Code)

```bash
py -m pip install -r requirements.txt
```

Run an experiment from its folder:

```bash
py main.py
```

Most image experiments open a file picker, so select an image when prompted. Video experiments ask you to select a video. For video windows, press `q` to stop.

## Important notes
- These are organised, runnable study versions of the 40 experiment topics in the college record. Some topics in the record describe only an aim or procedure, so the corresponding code here is a practical implementation of that topic rather than a verbatim transcription.
- Experiment 25 (watch recognition) requires a separate template image of a watch; template matching is a basic recognition approach and works best when the watch appearance and scale match.
- Experiment 28 uses background subtraction to highlight moving regions; it is not a trained vehicle-classification model.
- Experiment 36–37 demonstrate background/foreground separation on video using MOG2.
- Experiment 40 requires the Tesseract OCR application in addition to the Python package `pytesseract`.
- Test every program on your own laptop and check your examination rules before using prepared code.

## Experiments
1. Grayscale\n2. Gaussian Blur\n3. Canny Edge Detection\n4. Histogram Equalization\n5. Color Histogram\n6. Erosion\n7. Video Processing\n8. Dilation\n9. Image Scaling\n10. Rotation 90\n11. Rotation 180\n12. Rotation 270\n13. Affine Transformation\n14. Perspective Transformation\n15. Harris Corner Detection\n16. Sobel Filter\n17. Watermarking\n18. Image Cropping ROI\n19. Morphological Erosion\n20. Morphological Dilation\n21. Morphological Opening\n22. Morphological Closing\n23. Morphological Top Hat\n24. Morphological Black Hat\n25. Watch Object Recognition\n26. Reverse Video\n27. Face Detection\n28. Vehicle Detection\n29. Eye Detection\n30. Smile Detection\n31. Image Segmentation\n32. Four Color Boxes\n33. Draw Rectangle\n34. Draw Circle\n35. Put Text On Image\n36. Background Subtraction\n37. Foreground Subtraction\n38. Face Count\n39. Reverse Slow Motion\n40. Video Text Extraction