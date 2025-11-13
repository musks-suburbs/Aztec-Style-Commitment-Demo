# app.py
from web3 import Web3
import sys
import hashlib

# Simple Aztec-style note commitment generator (concept demo, not real Aztec SDK)
# Demonstrates ZK-friendly hashing similar to Pedersen-style commitments

def pseudo_pedersen_commitment(value: str, blinding: str) -> str:
    combined = (value + blinding).encode()
    return hashlib.sha256(combined).hexdigest()

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python3 app.py <value> <blinding_factor>")
        sys.exit(1)

    value = sys.argv[1]
    blinding = sys.argv[2]

    commitment = pseudo_pedersen_commitment(value, blinding)

    print("🔐 Aztec-style Note Commitment Generator")
    print(f"Value: {value}")
    print(f"Blinding factor: {blinding}")
    print(f"Commitment: {commitment}")
    print("✅ Commitment generated successfully")
if len(value) > 32:
    print("Value too long, must be <= 32 chars")
    sys.exit(1)
