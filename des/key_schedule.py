"""DES key schedule: K -> K1..K16 (48-bit subkeys)."""

from .tables import PC1, PC2, SHIFTS
from .bitutils import hex_to_bits, bits_to_hex, permute

def left_rotate(bits: str, n: int) -> str:
    return bits[n:] + bits[:n]

def key_schedule_round_keys(key64_hex: str) -> list[str]:
    if len(key64_hex) != 16:
        raise ValueError("Key must be 16 hex chars (64 bits).")
    k_bits = hex_to_bits(key64_hex)         # 64b

    k56 = permute(k_bits, PC1)              # 56b
    C, D = k56[:28], k56[28:]

    round_keys = []
    for r in range(16):
        C = left_rotate(C, SHIFTS[r])
        D = left_rotate(D, SHIFTS[r])
        CD = C + D
        K_r_bits = permute(CD, PC2)         # 48b
        K_r_hex  = bits_to_hex(K_r_bits).zfill(12)
        round_keys.append(K_r_hex)
    return round_keys
