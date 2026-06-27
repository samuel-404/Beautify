import cv2
import numpy as np


# ──────────────────────────────────────────────
# Helper: pick color based on score value
# ──────────────────────────────────────────────

def get_color_by_score(score):
    """
    Returns a BGR color tuple based on the given score.
    
    Green  (0, 220, 90)  → score >= 80
    Yellow (0, 220, 220) → 60 <= score < 80
    Red    (0, 60, 220)  → score < 60
    
    Args:
        score (float): Score value 0-100.
        
    Returns:
        tuple: BGR color tuple.
    """
    if score >= 80:
        return (90, 220, 0)   # Green
    elif score >= 60:
        return (0, 220, 220)  # Yellow
    else:
        return (60, 60, 220)  # Red


# ──────────────────────────────────────────────
# Draw score box (Phase 3 + Phase 5 update)
# ──────────────────────────────────────────────

def draw_final_scores(frame, scores):
    """
    Renders the final beauty score, symmetry, and golden match scores
    inside a semi-transparent HUD box on the top-left corner.
    
    Args:
        frame: OpenCV image frame.
        scores (dict): Dictionary of final scores.
    """
    overlay = frame.copy()
    
    # Semi-transparent dark background box
    cv2.rectangle(overlay, (10, 10), (370, 130), (20, 20, 20), -1)
    cv2.addWeighted(overlay, 0.55, frame, 0.45, 0, frame)
    
    # Box border
    cv2.rectangle(frame, (10, 10), (370, 130), (80, 80, 80), 1)
    
    overall  = scores["overall_beauty_score"]
    symmetry = scores["symmetry_score"]
    golden   = scores["golden_match_score"]
    
    # Each line uses dynamic color based on score
    cv2.putText(frame, f"Beauty Score : {overall:.1f}%",
                (20, 42), cv2.FONT_HERSHEY_SIMPLEX, 0.78,
                get_color_by_score(overall), 2)
    
    cv2.putText(frame, f"Symmetry     : {symmetry:.1f}%",
                (20, 78), cv2.FONT_HERSHEY_SIMPLEX, 0.78,
                get_color_by_score(symmetry), 2)
    
    cv2.putText(frame, f"Golden Match : {golden:.1f}%",
                (20, 114), cv2.FONT_HERSHEY_SIMPLEX, 0.78,
                get_color_by_score(golden), 2)


# ──────────────────────────────────────────────
# Draw measurement text list (Phase 1)
# ──────────────────────────────────────────────

def draw_measurements(frame, measurements):
    """
    Renders facial measurements text onto the screen.
    
    Args:
        frame: OpenCV image frame.
        measurements (dict): Dictionary of calculated measurements.
    """
    y_offset = 150  # Start below the score box
    
    for key, val in measurements.items():
        label = key.replace("_", " ").title()
        text  = f"{label}: {val:.1f} px"
        
        cv2.putText(frame, text, (20, y_offset),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.55,
                    (200, 200, 200), 1)
        y_offset += 27


# ──────────────────────────────────────────────
# Draw Golden Ratio analysis list (Phase 2)
# ──────────────────────────────────────────────

def draw_ratio_analysis(frame, ratio_results):
    """
    Renders the golden ratio comparisons: actual ratio, difference, and score.
    
    Args:
        frame: OpenCV image frame.
        ratio_results (dict): Dictionary of ratio analysis results.
    """
    y_offset = 320
    
    cv2.putText(frame, "Golden Ratio Analysis:",
                (20, y_offset), cv2.FONT_HERSHEY_SIMPLEX,
                0.65, (0, 220, 220), 2)
    y_offset += 26
    
    for data in ratio_results.values():
        label = data["label"]
        ratio = data["ratio"]
        diff  = data["difference"]
        score = data["score"]
        
        text  = f"{label}: {ratio:.2f}  Diff:{diff:.2f}  Score:{score:.0f}%"
        color = get_color_by_score(score)
        
        cv2.putText(frame, text, (20, y_offset),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.52, color, 1)
        y_offset += 24


# ──────────────────────────────────────────────
# Draw FPS + Camera status HUD (Phase 5)
# ──────────────────────────────────────────────

def draw_camera_hud(frame, fps):
    """
    Draws the FPS counter and camera status indicator on the top-right corner.
    
    Args:
        frame: OpenCV image frame.
        fps (float): Current frames-per-second value.
    """
    h, w = frame.shape[:2]
    
    # Semi-transparent overlay box top-right
    overlay = frame.copy()
    cv2.rectangle(overlay, (w - 200, 10), (w - 10, 70), (20, 20, 20), -1)
    cv2.addWeighted(overlay, 0.55, frame, 0.45, 0, frame)
    cv2.rectangle(frame, (w - 200, 10), (w - 10, 70), (80, 80, 80), 1)
    
    # FPS label
    cv2.putText(frame, f"FPS : {fps:.1f}",
                (w - 190, 38), cv2.FONT_HERSHEY_SIMPLEX,
                0.65, (200, 200, 200), 2)
    
    # Camera status dot + label
    cv2.circle(frame, (w - 190, 58), 6, (90, 220, 0), -1)  # Green dot
    cv2.putText(frame, "Camera: Active",
                (w - 178, 63), cv2.FONT_HERSHEY_SIMPLEX,
                0.52, (90, 220, 0), 1)


# ──────────────────────────────────────────────
# Draw landmark dots + colored measurement lines (Phase 5)
# ──────────────────────────────────────────────

def draw_facial_graphics(frame, landmarks, ratio_results):
    """
    Draws colored dots on key facial landmarks and draws measurement lines
    between them, color-coded by how close the ratio is to the Golden Ratio.
    
    Args:
        frame: OpenCV image frame.
        landmarks (dict): Extracted facial landmark pixel coordinates.
        ratio_results (dict): Ratio analysis results for color coding.
    """
    # Map measurement line definitions to ratio keys for color lookup
    line_defs = [
        ("forehead",    "chin",       "face_length_width"),       # Face length
        ("left_face",   "right_face", "face_length_width"),       # Face width
        ("left_eye",    "right_eye",  "face_width_eye_distance"), # Eye distance
        ("left_mouth",  "right_mouth","mouth_width_nose_length"), # Mouth width
        ("nose_bridge", "nose_tip",   "face_length_nose_length"), # Nose length (corrected)
    ]
    
    # Draw measurement lines
    for pt1_key, pt2_key, ratio_key in line_defs:
        pt1 = landmarks.get(pt1_key)
        pt2 = landmarks.get(pt2_key)
        if not pt1 or not pt2:
            continue
        
        # Retrieve score for this ratio to determine line color
        score = ratio_results.get(ratio_key, {}).get("score", 70)
        color = get_color_by_score(score)
        
        cv2.line(frame, pt1, pt2, color, 2)
    
    # Draw landmark dots on all extracted points
    for name, pt in landmarks.items():
        if pt:
            # Cheek and face-edge points slightly larger
            radius = 4 if name in ("left_cheek", "right_cheek", "left_face", "right_face") else 3
            cv2.circle(frame, pt, radius, (255, 255, 255), -1)
            cv2.circle(frame, pt, radius + 1, (60, 60, 60), 1)  # Dark border


# ──────────────────────────────────────────────
# Draw beauty suggestion banner (Phase 6)
# ──────────────────────────────────────────────

def draw_suggestion(frame, suggestion_text, tier_label, overall_score):
    """
    Renders a styled suggestion banner at the bottom of the frame.
    
    Args:
        frame: OpenCV image frame.
        suggestion_text (str): The suggestion message to display.
        tier_label (str): The tier label (e.g. 'Excellent', 'Good', ...).
        overall_score (float): Used to determine banner color.
    """
    h, w = frame.shape[:2]
    
    # Banner background overlay at the bottom
    overlay = frame.copy()
    cv2.rectangle(overlay, (0, h - 55), (w, h), (15, 15, 15), -1)
    cv2.addWeighted(overlay, 0.65, frame, 0.35, 0, frame)
    
    # Thin accent line on top of the banner
    accent_color = get_color_by_score(overall_score)
    cv2.line(frame, (0, h - 55), (w, h - 55), accent_color, 2)
    
    # Tier label on left side of banner
    cv2.putText(frame, f"[ {tier_label} ]",
                (15, h - 28), cv2.FONT_HERSHEY_SIMPLEX,
                0.65, accent_color, 2)
    
    # Suggestion text next to the tier label
    text_x = 15 + cv2.getTextSize(f"[ {tier_label} ]",
                                   cv2.FONT_HERSHEY_SIMPLEX, 0.65, 2)[0][0] + 20
    cv2.putText(frame, suggestion_text,
                (text_x, h - 28), cv2.FONT_HERSHEY_SIMPLEX,
                0.62, (210, 210, 210), 1)
