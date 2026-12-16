"""Step 1: BPSK over an AWGN channel. Fill in each TODO, then run the tests."""
import numpy as np


def modulate(bits: np.ndarray) -> np.ndarray:
    """Map bit 0 -> -1.0 and bit 1 -> +1.0."""
    raise NotImplementedError("TODO 1")


def add_awgn(symbols: np.ndarray, ebn0_db: float, rng: np.random.Generator) -> np.ndarray:
    """Add real Gaussian noise. With Eb = 1, noise variance = 1 / (2 * Eb/N0), Eb/N0 linear."""
    raise NotImplementedError("TODO 2")


def demodulate(received: np.ndarray) -> np.ndarray:
    """Decide 1 if the sample is positive, else 0."""
    raise NotImplementedError("TODO 3")


def bit_error_rate(ebn0_db: float, n_bits: int = 200_000, seed: int = 0) -> float:
    """Send random bits through the chain and return the fraction received wrongly."""
    raise NotImplementedError("TODO 4")
