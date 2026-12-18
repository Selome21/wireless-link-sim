import math
import matplotlib.pyplot as plt

from src.bpsk import bit_error_rate

ebno_db_range = range(0, 11) 
#one BER for each value
ber_values = [bit_error_rate(ebno_db, n_bits=1_000_000) for ebno_db in ebno_db_range]
#textbook theory
theory_values = [0.5 * math.erfc(math.sqrt(10 ** (ebno_db / 10))) for ebno_db in ebno_db_range] #0.5 * erfc(sqrt(Eb/N0)) is the variance of the noise in the BPSK system, which is used to calculate the theoretical BER. 
#erfc stands for the complementary error function, which is used to calculate the probability of bit error in a Gaussian noise environment.

plt.semilogy(ebno_db_range, ber_values, 'o', label='Simulated') 
plt.semilogy(ebno_db_range, theory_values, '-', label='Theoretical')
plt.xlabel('Eb/N0 (dB)')
plt.ylabel('BER')
plt.legend()
plt.grid(True)
plt.show()
