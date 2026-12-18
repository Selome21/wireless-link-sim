import math

import numpy as np
import pytest

from src.bpsk import bit_error_rate, demodulate, modulate


def test_modulate():
    assert np.array_equal(modulate(np.array([0, 1, 1, 0])), [-1.0, 1.0, 1.0, -1.0])


def test_demodulate():
    assert np.array_equal(demodulate(np.array([-0.2, 0.7])), [0, 1])


@pytest.mark.parametrize("ebn0_db", [0, 4, 6])
def test_ber_matches_theory(ebn0_db):
    theory = 0.5 * math.erfc(math.sqrt(10 ** (ebn0_db / 10)))
    assert bit_error_rate(ebn0_db) == pytest.approx(theory, rel=0.15)
