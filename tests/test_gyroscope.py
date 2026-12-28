import pytest

from src.sensors.gyroscope import *


def test_update_angle_positive():
    result = update_angle(1.0, 2.0, 0.1)
    assert result == pytest.approx(1.2)


def test_update_angle_negative():
    result = update_angle(1.0, -2.0, 0.1)
    assert result == pytest.approx(0.8)


def test_update_angle_zero_omega():
    result = update_angle(1.0, 0.0, 0.1)
    assert result == pytest.approx(1.0)


def test_update_angle_zero_dt():
    result = update_angle(1.0, 2.0, 0.0)
    assert result == pytest.approx(1.0)
