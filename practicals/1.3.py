# ============================================
# Face Detection using OpenCV
# AI Semester 5 Practical
# ============================================
# Import OpenCV Library
import cv2
# --------------------------------------------
# Load Face Detection Model
# --------------------------------------------
face_detector = cv2.CascadeClassifier(
    cv2.data.haarcascades +
    "haarcascade_frontalface_default.xml"
)
# --------------------------------------------
# Start Webcam
# 0 = Default Webcam
# --------------------------------------------
camera = cv2.VideoCapture(0)
print("Camera Started...")
print("Press Q to Exit")
# --------------------------------------------
# Infinite Loop
# --------------------------------------------
while True:
# Capture Image
    success, frame = camera.read()
# If camera fails
    if not success:
        print("Cannot access Camera")
        break
# Convert Image into Gray Scale
gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
# Detect Faces
faces = face_detector.detectMultiScale(
    gray,
    scaleFactor=1.3,
    minNeighbors=5,
    minSize=(30,30)
)
# Draw Rectangle
for (x, y, w, h) in faces:
    cv2.rectangle(
        frame,
        (x, y),
        (x+w, y+h),
        (0,255,0),
        2
    )
    cv2.putText(
        frame,
        "Face Detected",
        (x, y-10),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (0,255,0),
        2
    )
    # Show Image
    cv2.imshow("Face Detection System", frame)
    # Press Q to Exit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
# Release Camera
camera.release()
# Close Windows
cv2.destroyAllWindows()