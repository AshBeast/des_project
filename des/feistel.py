"""Feistel round pieces: E, P, f-function, and a one-round helper."""

from .tables import E_TABLE, P_TABLE
from .bitutils import hex_to_bits, bits_to_hex, permute, xor_hex
from .sboxes import sbox_substitute

def expand_right_half(right32_hex: str) -> str:
    r_bits = hex_to_bits(right32_hex)
    r48_bits = permute(r_bits, E_TABLE)
    return bits_to_hex(r48_bits)

def f_function(R32_hex: str, K48_hex: str) -> str:
    r48 = expand_right_half(R32_hex)
    mixed = xor_hex(r48, K48_hex)
    s_out = sbox_substitute(mixed)
    b32p = permute(hex_to_bits(s_out), P_TABLE)
    return bits_to_hex(b32p).zfill(8)

def one_round(L0: str, R0: str, K: str) -> tuple[str, str]:
    f_out = f_function(R0, K)
    R1 = xor_hex(L0, f_out)
    L1 = R0
    return L1, R1
