import numpy as np
import pytest

from src.sensors.accelerometer import *


def test_estimate_roll_level():
    result = estimate_roll(0, 1)
    assert result == pytest.approx(0)


def test_estimate_roll_positive():
    result = estimate_roll(-0.5, np.sqrt(3) / 2)
    assert result == pytest.approx(np.pi / 6)


def test_estimate_roll_negative():
    result = estimate_roll(0.5, np.sqrt(3) / 2)
    assert result == pytest.approx(-np.pi / 6)


def test_estimate_roll_inverted():
    result = estimate_roll(np.sqrt(3), -1)
    assert result == pytest.approx(-2 * np.pi / 3)
