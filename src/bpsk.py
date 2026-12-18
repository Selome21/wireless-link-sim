"""Step 1: BPSK over an AWGN channel. Fill in each TODO, then run the tests."""
import numpy as np


def modulate(bits: np.ndarray) -> np.ndarray:
    """Map bit 0 -> -1.0 and bit 1 -> +1.0."""
    return bits * 2 - 1


def add_awgn(symbols: np.ndarray, ebn0_db: float, rng: np.random.Generator) -> np.ndarray:
    """Add real Gaussian noise. With Eb = 1, noise variance = 1 / (2 * Eb/N0), Eb/N0 linear."""
    ebn0 = 10 ** (ebn0_db / 10) #snr in linear scale
    variance = 1 / (2 * ebn0)
    noise = rng.normal(0, np.sqrt(variance), symbols.shape)
    return symbols + noise


def demodulate(received: np.ndarray) -> np.ndarray:
    """Decide 1 if the sample is positive, else 0."""
    return (received > 0).astype(int) #return 1(True) if received > 0 else 0(false)


def bit_error_rate(ebn0_db: float, n_bits: int = 200_000, seed: int = 0) -> float:
    """Send random bits through the chain and return the fraction received wrongly."""
    rng = np.random.default_rng(seed)
    bits = rng.integers(0, 2, n_bits)
    symbols = modulate(bits) #turn bits into symbols
    noisy_symbols = add_awgn(symbols, ebn0_db, rng) #add noise to symbols
    received_bits = demodulate(noisy_symbols)#turn the noisy values back into bits
    return np.mean(bits != received_bits)#return the fraction of bits that differ from the original bits

if __name__ == "__main__":
    rng = np.random.default_rng(0)
    sent = np.array([-1.0, 1.0, 1.0, -1.0]) #sent symbols for bits [0, 1, 1, 0]
    print(add_awgn(sent, 0, rng)) #ebn0_db at 0 dB
    print(add_awgn(sent, 10, rng))  #ebn0_db at 10 dB
    #turn bits into symbols
    print("Sent:", modulate(np.array([0, 1, 1, 0]))) #sent bits
    #add noise to symbols
    print("Noise:", add_awgn(modulate(np.array([0, 1, 1, 0])), 10, rng))
    #turn the noisy values back into bits
    print("Received:", demodulate(add_awgn(modulate(np.array([0, 1, 1, 0])), 10, rng)))
    #return the fraction of bits that differ from the original bits
    print("BER:",bit_error_rate(10))