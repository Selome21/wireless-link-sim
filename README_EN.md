# Vocabs 
ebn0 = energy perbit to noise power

# Wireless Link Simulator

A Python simulator for wireless links, built step by step.

## Status
Step 1 (BPSK over AWGN): Done.

## Run
    pip install -r requirements.txt
    python -m pytest
    python -m src.plot_ber
## Result

Simulated bit error rates closely follow theory.
modulate -> maps the bits to symbols
awgn -> noise with variance 1 / (2 * Eb/N0)
demodulate -> decides bit from the sign

## Roadmap
1. BPSK over AWGN, checked against theory
2. Rayleigh fading and a BER plot
3. Two-user NOMA with successive interference cancellation
4. HARQ retransmission
5. Reconfigurable intelligent surface (RIS) link
