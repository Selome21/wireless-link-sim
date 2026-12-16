"""Step 1: BPSK over an AWGN channel."""
import numpy as np


def modulate(bits: np.ndarray) -> np.ndarray:
    """Map bit 0 -> -1.0 and bit 1 -> +1.0."""
    if not np.isin(bits, (0, 1)).all():
        raise ValueError("bits must contain only 0 and 1")
    return 2.0 * bits - 1.0


def add_awgn(symbols: np.ndarray, ebn0_db: float, rng: np.random.Generator) -> np.ndarray:
    """Add real Gaussian noise. With Eb = 1, noise variance = 1 / (2 * Eb/N0), Eb/N0 linear."""
    ebn0_linear = 10.0 ** (ebn0_db / 10.0)
    noise_variance = 1.0 / (2.0 * ebn0_linear)
    noise = rng.normal(0.0, np.sqrt(noise_variance), size=symbols.shape)
    return symbols + noise


def demodulate(received: np.ndarray) -> np.ndarray:
    """Decide 1 if the sample is positive, else 0."""
    return (received > 0).astype(np.int8)


def bit_error_rate(ebn0_db: float, n_bits: int = 200_000, seed: int = 0) -> float:
    """Send random bits through the chain and return the fraction received wrongly."""
    if n_bits <= 0:
        raise ValueError("n_bits must be positive")

    rng = np.random.default_rng(seed)
    bits = rng.integers(0, 2, size=n_bits, dtype=np.int8)
    symbols = modulate(bits)
    received = add_awgn(symbols, ebn0_db, rng)
    detected = demodulate(received)
    return float(np.mean(bits != detected))
