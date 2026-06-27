from utils import distance

GOLDEN_RATIO = 1.618


def calculate_score(face_length, face_width):
    ratio = face_length / face_width

    score = max(
        0,
        100 - (abs(ratio - GOLDEN_RATIO) / GOLDEN_RATIO) * 100
    )

    return ratio, round(score, 2)


def analyze_ratios(measurements):
    """
    Calculates the four required golden ratios, absolute differences,
    and individual score for each.
    
    Args:
        measurements (dict): A dictionary of calculated distance measurements.
        
    Returns:
        dict: A dictionary of analysis results for each ratio.
    """
    if not measurements:
        return {}

    fl = measurements.get("face_length", 0)
    fw = measurements.get("face_width", 0)
    mw = measurements.get("mouth_width", 0)
    nl = measurements.get("nose_length", 0)
    ed = measurements.get("eye_distance", 0)

    # Ratio definitions: (Label, Numerator, Denominator)
    ratios_def = {
        "face_length_width": ("Length / Width", fl, fw),
        "mouth_width_nose_length": ("Mouth W / Nose L", mw, nl),
        "face_width_eye_distance": ("Width / Eye Dist", fw, ed),
        "face_length_nose_length": ("Length / Nose L", fl, nl)
    }

    results = {}
    for key, (label, num, denom) in ratios_def.items():
        actual_ratio = num / denom if denom != 0 else 0.0
        diff = abs(actual_ratio - GOLDEN_RATIO)
        # Score: 100 when ratio == 1.618, drops linearly, clamped to 0
        score = max(0.0, 100.0 - (diff / GOLDEN_RATIO) * 100.0)
        
        # Store per-ratio result
        results[key] = {
            "label": label,
            "ratio": round(actual_ratio, 4),
            "difference": round(diff, 4),
            "score": round(score, 2)
        }
        
    return results


def calculate_final_scores(ratio_results, symmetry_score=None):
    """
    Generates the Ratio Score (Golden Match), Symmetry Score, and Overall Beauty Score.
    
    Args:
        ratio_results (dict): Dictionary containing results of ratio analysis.
        symmetry_score (float, optional): Facial symmetry percentage. Defaults to None.
        
    Returns:
        dict: A dictionary containing overall_beauty_score, symmetry_score, and golden_match_score.
    """
    # Average of valid individual ratios scores
    individual_scores = [data["score"] for data in ratio_results.values() if "score" in data]
    golden_match = sum(individual_scores) / len(individual_scores) if individual_scores else 0.0
    
    # Use 100.0% default if symmetry score is not provided
    sym_score = symmetry_score if symmetry_score is not None else 100.0
    
    valid_scores = [golden_match, sym_score]
    overall_score = sum(valid_scores) / len(valid_scores) if valid_scores else 0.0
    
    return {
        "overall_beauty_score": round(overall_score, 2),
        "symmetry_score": round(sym_score, 2),
        "golden_match_score": round(golden_match, 2)
    }


def get_suggestion(overall_score):
    """
    Returns a text suggestion based on the overall beauty score.
    
    Score ranges:
        90 - 100  → Excellent facial proportions
        75 - 89   → Good facial proportions
        60 - 74   → Average facial proportions
        Below 60  → Improve lighting or camera angle
    
    Args:
        overall_score (float): Overall beauty score (0-100).
        
    Returns:
        tuple: (suggestion_text, tier_label)
    """
    if overall_score >= 90:
        return ("Excellent facial proportions!", "Excellent")
    elif overall_score >= 75:
        return ("Good facial proportions.", "Good")
    elif overall_score >= 60:
        return ("Average facial proportions.", "Average")
    else:
        return ("Try improving lighting or camera angle.", "Below Average")