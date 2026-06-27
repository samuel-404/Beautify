def extract_landmarks(face_landmarks, width, height):
    """
    Extracts key facial landmark coordinates and scales them to pixel values.
    
    Args:
        face_landmarks: MediaPipe FaceMesh landmarks object.
        width (int): Frame width.
        height (int): Frame height.
        
    Returns:
        dict: A dictionary mapping landmark names to (x, y) pixel coordinates.
    """
    landmarks = face_landmarks.landmark
    
    # Mapping of required landmarks to their MediaPipe indices
    indices = {
        "forehead": 10,
        "chin": 152,
        "left_face": 234,
        "right_face": 454,
        "left_eye": 33,
        "right_eye": 263,
        "left_mouth": 61,
        "right_mouth": 291,
        "nose_tip": 1,
        "nose_bridge": 168,  # Top of the nose bridge (between the eyes)
        "left_cheek": 123,
        "right_cheek": 352
    }
    
    extracted_pts = {}
    for name, idx in indices.items():
        pt = landmarks[idx]
        extracted_pts[name] = (int(pt.x * width), int(pt.y * height))
        
    return extracted_pts
