import cv2
import mediapipe as mp
from beauty_score import distance, calculate_score

mp_face_mesh = mp.solutions.face_mesh
mp_draw = mp.solutions.drawing_utils

face_mesh = mp_face_mesh.FaceMesh(
    max_num_faces=1,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

cap = cv2.VideoCapture(0)

while True:

    success, frame = cap.read()

    if not success:
        break

    h, w, _ = frame.shape

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    results = face_mesh.process(rgb)

    if results.multi_face_landmarks:

        for face in results.multi_face_landmarks:

            mp_draw.draw_landmarks(
                frame,
                face,
                mp_face_mesh.FACEMESH_TESSELATION
            )

            landmarks = face.landmark

            forehead = (
                int(landmarks[10].x * w),
                int(landmarks[10].y * h)
            )

            chin = (
                int(landmarks[152].x * w),
                int(landmarks[152].y * h)
            )

            left_face = (
                int(landmarks[234].x * w),
                int(landmarks[234].y * h)
            )

            right_face = (
                int(landmarks[454].x * w),
                int(landmarks[454].y * h)
            )

            face_length = distance(forehead, chin)
            face_width = distance(left_face, right_face)

            ratio, score = calculate_score(
                face_length,
                face_width
            )

            cv2.putText(
                frame,
                f"Ratio : {ratio:.2f}",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 0),
                2
            )

            cv2.putText(
                frame,
                f"Beauty Score : {score:.1f}%",
                (20, 80),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 255),
                2
            )

    cv2.imshow("Golden Ratio Beauty Analyzer", frame)

    key = cv2.waitKey(1) & 0xFF

    if key == 27 or key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()