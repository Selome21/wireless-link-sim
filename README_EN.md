# Wireless Link Simulator

A Python simulator for wireless links, built step by step.

## Status
Step 1 (BPSK over AWGN): in progress.

## Run
    pip install -r requirements.txt
    python -m pytest
## Result

Simulated bit error rates closely follow theory.

## Roadmap
1. BPSK over AWGN, checked against theory
2. Rayleigh fading and a BER plot
3. Two-user NOMA with successive interference cancellation
4. HARQ retransmission
5. Reconfigurable intelligent surface (RIS) link
