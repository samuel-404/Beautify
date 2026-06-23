import math

GOLDEN_RATIO = 1.618


def distance(p1, p2):
    return math.sqrt(
        (p1[0] - p2[0]) ** 2 +
        (p1[1] - p2[1]) ** 2
    )


def calculate_score(face_length, face_width):
    ratio = face_length / face_width

    score = max(
        0,
        100 - (abs(ratio - GOLDEN_RATIO) / GOLDEN_RATIO) * 100
    )

    return ratio, round(score, 2)