import numpy as np


def update_angle(
    prev_angle: np.float64, omega: np.float64, dt: np.float64
) -> np.float64:
    """
    prev_angle: önceki açı (rad)
    omega: açısal hız (rad/s)
    dt: geçen zaman (s)
    return: rad

    formül:sonraki açı = önceki açı + açısal hız * geçen zaman
    """
    return prev_angle + omega * dt
