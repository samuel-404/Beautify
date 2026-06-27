import math

def distance(p1, p2):
    """
    Calculates the Euclidean distance between two 2D points.
    
    Args:
        p1 (tuple): (x, y) coordinates of the first point.
        p2 (tuple): (x, y) coordinates of the second point.
        
    Returns:
        float: Euclidean distance.
    """
    return math.sqrt(
        (p1[0] - p2[0]) ** 2 +
        (p1[1] - p2[1]) ** 2
    )
