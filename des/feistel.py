"""Feistel round pieces: E, P, f-function, and a one-round helper."""

from .tables import E_TABLE, P_TABLE
from .bitutils import hex_to_bits, bits_to_hex, permute, xor_hex
from .sboxes import sbox_substitute

def expand_right_half(right32_hex: str) -> str:
    if len(right32_hex) != 8:
        raise ValueError("Right half must be 8 hex chars (32 bits).")
    r_bits = hex_to_bits(right32_hex)
    r48_bits = permute(r_bits, E_TABLE)
    return bits_to_hex(r48_bits)

def p_permute(bits32_hex: str) -> str:
    if len(bits32_hex) != 8:
        raise ValueError("P-box input must be 8 hex chars (32 bits).")
    b32 = hex_to_bits(bits32_hex)
    b32p = permute(b32, P_TABLE)
    return bits_to_hex(b32p).zfill(8)

def f_function(R32_hex: str, K48_hex: str) -> str:
    r48 = expand_right_half(R32_hex)
    mixed = xor_hex(r48, K48_hex)
    s_out = sbox_substitute(mixed)
    return p_permute(s_out)

def one_round(L0: str, R0: str, K: str) -> tuple[str, str]:
    f_out = f_function(R0, K)
    R1 = xor_hex(L0, f_out)
    L1 = R0
    return L1, R1
