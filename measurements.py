from utils import distance

def calculate_measurements(landmarks_dict):
    """
    Calculates distance-based measurements between key facial landmarks.
    
    Args:
        landmarks_dict (dict): Dictionary of (x, y) coordinates for key facial landmarks.
        
    Returns:
        dict: A dictionary containing key measurements (in pixels).
    """
    # Verify all required landmarks are present
    required_keys = [
        "forehead", "chin", "left_face", "right_face",
        "left_eye", "right_eye", "left_mouth", "right_mouth",
        "nose_tip", "nose_bridge"
    ]
    if not all(key in landmarks_dict for key in required_keys):
        return {}
        
    measurements = {
        "face_length":   distance(landmarks_dict["forehead"],    landmarks_dict["chin"]),
        "face_width":    distance(landmarks_dict["left_face"],   landmarks_dict["right_face"]),
        "eye_distance":  distance(landmarks_dict["left_eye"],    landmarks_dict["right_eye"]),
        "mouth_width":   distance(landmarks_dict["left_mouth"],  landmarks_dict["right_mouth"]),
        # nose_length: nose bridge (top) → nose tip (bottom) — anatomically correct
        "nose_length":   distance(landmarks_dict["nose_bridge"], landmarks_dict["nose_tip"])
    }
    return measurements

