import numpy as np
from src.bpsk import modulate, add_awgn, demodulate
def rayleigh_fade(n,rng):
    """Generate Rayleigh fading coefficients for n samples."""
    # Generate two independent Gaussian random variables with mean 0 and variance 1
    x = rng.normal(0, 1, n)
    y = rng.normal(0, 1, n)
    
    # Rayleigh fading no dominant line-of-sight path.
    rayleigh_coefficients = np.sqrt(x**2 + y**2)/np.sqrt(2)  # Normalize to have unit average power
    #rayleigh fading coefficients are used to model the amplitude variations of the received signal in a wireless communication system, where the signal experiences multipath propagation and no dominant line-of-sight path exists.
    return rayleigh_coefficients 

def bit_error_rate_rayleigh(ebn0_db: float, n_bits: int = 200_000, seed: int = 0)-> float:
    """Send random bits through the chain with Rayleigh fading and return the fraction received wrongly."""
    rng = np.random.default_rng(seed)
    bits = rng.integers(0, 2, n_bits) #bits are generated randomly using a uniform distribution between 0 and 1, where 0 represents a binary '0' and 1 represents a binary '1'.
    symbols = modulate(bits) #turn bits into symbols
    h = rayleigh_fade(n_bits, rng) #generate Rayleigh fading coefficients
    faded_symbols = symbols * h #apply Rayleigh fading to symbols
    noisy_symbols = add_awgn(faded_symbols, ebn0_db, rng) #add noise to faded symbols
    received_bits = demodulate(noisy_symbols)#turn the noisy values back into bits
    return np.mean(bits != received_bits)#return the fraction of bits that differ from the original bits

if __name__ == "__main__":
    rng = np.random.default_rng(0) #random number generator with a fixed seed for reproducibility
    n_samples = 1_000_000
    h = rayleigh_fade(n_samples, rng) #calculate Rayleigh fading coefficients for 1 million samples
    print("Rayleigh fading coefficients:", h)
    print("average power:", np.mean(h**2))  # Average power of the fading coefficients
    # Deep fades occur when the fading coefficient is very small, which can lead to a significant degradation in the received signal quality. 
    # The share of deep fades can be calculated by counting the number of fading coefficients that are below a certain threshold (e.g., 0.2) and dividing it by the total number of samples.
    print("share of deep fades (|h| < 0.2):", np.mean(h < 0.2))  # Share of deep fades 
    print("Sent:", modulate(np.array([0, 1, 1, 0]))) #sent bits
    print("Noise:", add_awgn(modulate(np.array([0, 1, 1, 0])), 10, rng))
    print("Received Bits:", demodulate(add_awgn(modulate(np.array([0, 1, 1, 0])), 10, rng)))
    print("BER with Rayleigh fading at 10 dB Eb/N0:", bit_error_rate_rayleigh(10, n_samples, seed=0))
# snr_db = 10  # Signal-to-noise ratio in dB