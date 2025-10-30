import cv2
import easyocr

reader = easyocr.Reader(['en'])

cap = cv2.VideoCapture(0)

while True:
    # Read a frame from the camera
    ret, frame = cap.read()
    if not ret:
        break
        
    # Perform OCR on the frame
    results = reader.readtext(frame)

    # Draw bounding boxes and text for each detected text
    known_plates= ["AB12345","9AYE877"]
    # Create outline bounding box for the known plate
    detect_license_plate = False
    for (bbox, text, prob) in results:
        if text in known_plates:
            detect_license_plate = True
            (top_left, top_right, bottom_right, bottom_left) = bbox
            # Maps and converts the coordinates to integers
            top_left = tuple(map(int, top_left))
            bottom_right = tuple(map(int, bottom_right))

            # Highlight the matched plate with a different color
            cv2.rectangle(frame, top_left, bottom_right, (0, 255, 0), 2)
            cv2.putText(frame, f"Match: {text}", (top_left[0], top_left[1] - 20), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
        if(detect_license_plate):
            print(f"Match: {text} Open the garage door")
            detect_license_plate = False
        else:
            (top_left, top_right, bottom_right, bottom_left) = bbox
            top_left = tuple(map(int, top_left))
            bottom_right = tuple(map(int, bottom_right))

    cv2.imshow('Frame', frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
cap.release()
cv2.destroyAllWindows()
