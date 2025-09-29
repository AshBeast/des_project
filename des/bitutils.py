"""Bit/hex helpers and generic permutation."""

from typing import List

def hex_to_bits(h: str) -> str:
    number = int(h, 16)
    binary = bin(number)[2:]
    return binary.zfill(4 * len(h))

def bits_to_hex(b: str) -> str:
    number = int(b, 2)
    hex_str = hex(number)[2:]
    hex_len = (len(b) + 3) // 4
    return hex_str.zfill(hex_len)

def permute(bits: str, table: List[int]) -> str:
    out = []
    for pos in table:
        out.append(bits[pos - 1])  # 1-based
    return "".join(out)

def split_block(block_hex: str) -> tuple[str, str]:
    if len(block_hex) != 16:
        raise ValueError("Block must be 16 hex chars (64 bits).")
    return block_hex[:8], block_hex[8:]

def xor_hex(a: str, b: str) -> str:
    """Manual bitwise XOR on hex strings (pedagogical)."""
    a_bits = hex_to_bits(a)
    b_bits = hex_to_bits(b)
    out_bits = []
    for i in range(len(a_bits)):
        out_bits.append("0" if a_bits[i] == b_bits[i] else "1")
    return bits_to_hex("".join(out_bits))
