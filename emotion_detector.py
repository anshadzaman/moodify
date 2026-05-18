import cv2
from fer import FER

# Open webcam
cam = cv2.VideoCapture(0)

# Initialize emotion detector
detector = FER(mtcnn=True)

while True:

    # Read frame from webcam
    ret, frame = cam.read()

    # Detect emotions
    result = detector.detect_emotions(frame)

    # If face detected
    if result:

        # Get face box coordinates
        x, y, w, h = result[0]["box"]

        # Get highest emotion
        emotion = max(
            result[0]["emotions"],
            key=result[0]["emotions"].get
        )

        # Draw rectangle around face
        cv2.rectangle(
            frame,
            (x, y),
            (x + w, y + h),
            (0, 255, 0),
            2
        )

        # Display emotion text
        cv2.putText(
            frame,
            f"Emotion: {emotion}",
            (x, y - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )

        # Print emotion in terminal
        print(emotion)

        # Save emotion for music player
        with open("emotion.txt", "w") as f:
            f.write(emotion)

    # Show webcam window
    cv2.imshow("Moodify AI - Emotion Detector", frame)

    # Press ESC to exit
    if cv2.waitKey(1) == 27:
        break

# Release resources
cam.release()
cv2.destroyAllWindows()