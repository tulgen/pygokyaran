import numpy as np
import pytest

from src.filter.complementary import update_roll


def test_update_roll_gyroscope():
    result = update_roll(0.2, 1.0, 0.1, -0.5, np.sqrt(3) / 2, 0)
    assert result == pytest.approx(0.3)


def test_update_roll_accelerometer():
    result = update_roll(0.2, 1.0, 0.1, -0.5, np.sqrt(3) / 2, 1)
    assert result == pytest.approx(np.pi / 6)


def test_update_roll_half():
    result = update_roll(0.2, 1.0, 0.1, -0.5, np.sqrt(3) / 2, 0.5)
    assert result == pytest.approx((np.pi / 6 + 0.3) / 2)
