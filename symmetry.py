import math

def perpendicular_distance(pt, line_pt1, line_pt2):
    """
    Calculates the perpendicular distance of a point pt from a line 
    passing through line_pt1 and line_pt2.
    
    Args:
        pt (tuple): (x, y) coordinates of the query point.
        line_pt1 (tuple): (x, y) coordinates of the first line definition point.
        line_pt2 (tuple): (x, y) coordinates of the second line definition point.
        
    Returns:
        float: Perpendicular distance.
    """
    x0, y0 = pt
    x1, y1 = line_pt1
    x2, y2 = line_pt2
    
    # Distance formula: |Ax0 + By0 + C| / sqrt(A^2 + B^2)
    # where A = (y2 - y1), B = -(x2 - x1), C = x2*y1 - y2*x1
    numerator = abs((y2 - y1) * x0 - (x2 - x1) * y0 + x2 * y1 - y2 * x1)
    denominator = math.sqrt((y2 - y1) ** 2 + (x2 - x1) ** 2)
    
    if denominator == 0:
        return 0.0
    return numerator / denominator


def calculate_symmetry(landmarks_dict):
    """
    Compares left vs right facial features relative to the midline (forehead to chin)
    to calculate facial symmetry scores.
    
    Args:
        landmarks_dict (dict): Scale pixel coordinates of facial landmarks.
        
    Returns:
        dict: A dictionary containing eye, cheek, mouth symmetry scores and 
              the overall averaged symmetry score.
    """
    forehead = landmarks_dict.get("forehead")
    chin = landmarks_dict.get("chin")
    
    if not forehead or not chin:
        return {
            "overall_symmetry": 100.0,
            "eye_symmetry": 100.0,
            "cheek_symmetry": 100.0,
            "mouth_symmetry": 100.0
        }
        
    # Map features for comparison
    features = {
        "eye": (landmarks_dict.get("left_eye"), landmarks_dict.get("right_eye")),
        "cheek": (landmarks_dict.get("left_cheek"), landmarks_dict.get("right_cheek")),
        "mouth": (landmarks_dict.get("left_mouth"), landmarks_dict.get("right_mouth"))
    }
    
    symmetries = {}
    for name, (left, right) in features.items():
        if not left or not right:
            symmetries[name] = 100.0
            continue
            
        d_left = perpendicular_distance(left, forehead, chin)
        d_right = perpendicular_distance(right, forehead, chin)
        
        total_d = d_left + d_right
        if total_d == 0:
            sym = 100.0
        else:
            diff = abs(d_left - d_right)
            # Normalise against total distance: perfect symmetry = 0 diff → 100%
            sym = max(0.0, 100.0 - (diff / total_d) * 200.0)
            
        symmetries[name] = sym
        
    # Overall score is the average of valid symmetries
    overall_sym = sum(symmetries.values()) / len(symmetries)
    
    return {
        "overall_symmetry": overall_sym,
        "eye_symmetry": symmetries["eye"],
        "cheek_symmetry": symmetries["cheek"],
        "mouth_symmetry": symmetries["mouth"]
    }
