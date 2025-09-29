"""DES S-box substitution step."""
from .tables import SBOXES
from .bitutils import hex_to_bits, bits_to_hex

def sbox_substitute(input48_hex: str) -> str:
    """
    48-bit hex (12 chars) -> 32-bit hex (8 chars) using S1..S8.
    """
    if len(input48_hex) != 12:
        raise ValueError("S-box input must be 12 hex chars (48 bits).")

    bits48 = hex_to_bits(input48_hex)
    out_bits = []

    for box_index in range(8):
        chunk = bits48[box_index*6 : (box_index+1)*6]
        row = int(chunk[0] + chunk[5], 2)
        col = int(chunk[1:5], 2)
        val = SBOXES[box_index][row][col]
        out_bits.append(f"{val:04b}")

    bits32 = "".join(out_bits)
    return bits_to_hex(bits32).zfill(8)
