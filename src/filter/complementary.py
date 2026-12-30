import numpy as np

from src.sensors.accelerometer import *
from src.sensors.gyroscope import *


def update_roll(
    prev_angle: np.float64,
    omega: np.float64,
    dt: np.float64,
    y: np.float64,
    z: np.float64,
    alpha: np.float64,
) -> np.float64:
    """
    prev_angle: önceki açı (rad)
    omega: açısal hız (rad/s)
    dt: geçen zaman (s)
    y: y eksenide uygulanan özgül kuvvet(m/s^2)
    z: z ekseninde uygulanan özgül kuvvet(m/s^2)
    alpha: ivmeölçer ve jiroskobun arasındaki oran. 0-1 arasında olmalı
    return: rad

    formül: (1-alpha) *(theta + omega * delta_t) +  alpha*arctan2(-y, z)
    """
    angle = update_angle(prev_angle, omega, dt)
    roll = estimate_roll(y, z)

    res = (1 - alpha) * angle + alpha * roll

    return res
