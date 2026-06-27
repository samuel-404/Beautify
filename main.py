import cv2
import time
import sys
import mediapipe as mp
from beauty_score import analyze_ratios, calculate_final_scores, get_suggestion
from landmarks import extract_landmarks
from measurements import calculate_measurements
from symmetry import calculate_symmetry
from ui import (
    draw_final_scores,
    draw_measurements,
    draw_ratio_analysis,
    draw_camera_hud,
    draw_facial_graphics,
    draw_suggestion
)

WIN_NAME = "Golden Ratio Beauty Analyzer"

# ──────────────────────────────────────────────
# 1. Open camera FIRST (before any heavy init)
# ──────────────────────────────────────────────
print("[INFO] Opening camera...")
cap = cv2.VideoCapture(0, cv2.CAP_MSMF)
if not cap.isOpened():
    cap = cv2.VideoCapture(0)          # fallback: let OpenCV pick backend

if not cap.isOpened():
    print("[ERROR] Cannot open camera. Is another app using it?")
    sys.exit(1)

cap.set(cv2.CAP_PROP_FRAME_WIDTH,  1280)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
print("[INFO] Camera ready.")

# ──────────────────────────────────────────────
# 2. Create window before the heavy MediaPipe init
# ──────────────────────────────────────────────
cv2.namedWindow(WIN_NAME, cv2.WINDOW_NORMAL)
cv2.resizeWindow(WIN_NAME, 1280, 720)

# Show a blank frame so the window appears immediately
blank = cv2.imread.__doc__ and None  # just a trick — use below
ret, warm = cap.read()
if ret:
    cv2.imshow(WIN_NAME, warm)
    cv2.waitKey(1)

# ──────────────────────────────────────────────
# 3. Now init MediaPipe (can be slow — window already visible)
# ──────────────────────────────────────────────
print("[INFO] Loading MediaPipe face mesh...")
mp_face_mesh = mp.solutions.face_mesh
mp_draw      = mp.solutions.drawing_utils

face_mesh = mp_face_mesh.FaceMesh(
    max_num_faces=1,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

tessellation_spec = mp_draw.DrawingSpec(
    color=(50, 50, 50), thickness=1, circle_radius=0
)
print("[INFO] MediaPipe ready. Starting analysis...")

# ──────────────────────────────────────────────
# 4. Main loop
# ──────────────────────────────────────────────
prev_time = time.time()

while True:
    success, frame = cap.read()

    if not success:
        print("[WARNING] Failed to grab frame — retrying...")
        cv2.waitKey(100)
        continue

    h, w, _ = frame.shape

    # ── FPS ──────────────────────────────────
    curr_time = time.time()
    fps = 1.0 / (curr_time - prev_time) if (curr_time - prev_time) > 0 else 0
    prev_time = curr_time

    # ── Face detection ───────────────────────
    rgb     = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = face_mesh.process(rgb)

    if results.multi_face_landmarks:
        for face in results.multi_face_landmarks:

            mp_draw.draw_landmarks(
                frame, face,
                mp_face_mesh.FACEMESH_TESSELATION,
                tessellation_spec,
                tessellation_spec
            )

            pts          = extract_landmarks(face, w, h)
            measurements = calculate_measurements(pts)

            if measurements:
                ratio_results    = analyze_ratios(measurements)
                symmetry_results = calculate_symmetry(pts)
                symmetry_score   = symmetry_results["overall_symmetry"]

                final_scores = calculate_final_scores(
                    ratio_results, symmetry_score=symmetry_score
                )

                draw_facial_graphics(frame, pts, ratio_results)
                draw_final_scores(frame, final_scores)
                draw_measurements(frame, measurements)
                draw_ratio_analysis(frame, ratio_results)

                suggestion_text, tier_label = get_suggestion(
                    final_scores["overall_beauty_score"]
                )
                draw_suggestion(
                    frame, suggestion_text, tier_label,
                    final_scores["overall_beauty_score"]
                )

    draw_camera_hud(frame, fps)
    cv2.imshow(WIN_NAME, frame)

    key = cv2.waitKey(1) & 0xFF
    if key == 27 or key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
print("[INFO] Done.")