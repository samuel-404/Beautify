import cv2
import mediapipe as mp
from beauty_score import calculate_score

mp_face_mesh = mp.solutions.face_mesh

face_mesh = mp_face_mesh.FaceMesh(
    max_num_faces=1,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

mp_draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)

while True:
    success, frame = cap.read()

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = face_mesh.process(rgb)

    if results.multi_face_landmarks:
        for face_landmarks in results.multi_face_landmarks:
            h, w, _ = frame.shape

            forehead = face_landmarks.landmark[10]
            chin = face_landmarks.landmark[152]

            left_face = face_landmarks.landmark[234]
            right_face = face_landmarks.landmark[454]

            face_length = abs((chin.y - forehead.y) * h)
            face_width = abs((right_face.x - left_face.x) * w)

            ratio, score = calculate_score(face_length, face_width)

            cv2.putText(
                frame,
                f"Beauty Score: {score}",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2
            )

            mp_draw.draw_landmarks(
                frame,
                face_landmarks,
                mp_face_mesh.FACEMESH_TESSELATION
            )

    cv2.imshow("Beauty Analyzer", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()