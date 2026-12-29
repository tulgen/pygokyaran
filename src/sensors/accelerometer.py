import numpy as np


def estimate_roll(y: np.float64, z: np.float64) -> np.float64:
    """
    y: aracın y eksenine göre özgül kuvveti (m/s^2)
    z: aracın z eksenine göre özgül kuvveti (m/s^2)
    return: rad

    formül: atan2(-y, z)
    """
    return np.arctan2(-y, z)
