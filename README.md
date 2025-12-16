# Real-Time OCR and Face Recognition System

This project combines **computer vision**, **optical character recognition (OCR)**, and **face verification** to demonstrate real-time recognition tasks using a webcam. It consists of two independent components:

1. License plate text recognition using EasyOCR
2. Face verification using DeepFace

Both components operate on live webcam input and display results directly on the video stream.

---

## Features

### License Plate OCR

* Real-time text detection from a webcam feed
* OCR powered by EasyOCR
* Comparison against a predefined list of known license plates
* Visual highlighting of matched plates
* Console output indicating a successful match

### Face Recognition

* Real-time face verification using DeepFace
* Comparison against a reference image
* Multithreaded verification to maintain smooth video playback
* Live on-screen feedback indicating match or no match

---

## How It Works

### OCR Pipeline

1. Frames are captured from the webcam
2. EasyOCR extracts text regions and confidence scores
3. Detected text is compared against a list of known license plates
4. If a match is found:

   * A bounding box is drawn
   * The match is labeled on screen
   * A console message is printed

### Face Verification Pipeline

1. Frames are captured from the webcam
2. Every N frames, face verification is triggered in a separate thread
3. DeepFace compares the current frame against a reference image
4. The result is displayed as MATCH or NO MATCH on the video feed

---

## Project Structure

```
project-root/
│
├── ocr_plate.py          # License plate OCR script
├── face_verify.py        # Face recognition script
├── faces/
│   └── reference.jpg    # Reference face image
```

---

## How to Run

### 1. Install dependencies

```bash
pip install opencv-python easyocr deepface
```

Note: DeepFace may install additional backend dependencies such as TensorFlow or PyTorch.

### 2. Run license plate OCR

```bash
python ocr_plate.py
```

### 3. Run face recognition

```bash
python face_verify.py
```

Press Q to exit either application.

---

## Configuration

### Known license plates

Edit the list in `ocr_plate.py`:

```python
known_plates = ["AB12345", "9AYE877"]
```

### Reference face image

Replace the image at:

```
faces/reference.jpg
```

Use a clear, front-facing image for best results.

---

## Limitations

* OCR accuracy depends on lighting and camera quality
* License plate formats are not normalized or validated
* Face verification is sensitive to pose and lighting changes
* No face detection filtering prior to verification

---

## Possible Improvements

* Add license plate format validation
* Track OCR confidence scores
* Integrate face detection before verification
* Support multiple reference faces
* Add logging or access-control actions

---

## Author

Built as a personal computer vision project exploring OCR and face recognition techniques.

---

## Notes

This project is intended for educational and experimental purposes and is not designed for production or security-critical use cases.
