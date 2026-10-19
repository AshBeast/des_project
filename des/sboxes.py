"""DES S-box substitution step."""
from .tables import SBOXES
from .bitutils import hex_to_bits, bits_to_hex

def sbox_substitute(input48_hex: str) -> str:
    """
    48-bit hex (12 chars) -> 32-bit hex (8 chars) using S1..S8.
    """


    bits48 = hex_to_bits(input48_hex)
    bits32 = ""
    
    for i in range(8):
        chunk = bits48[i*6 : (i+1)*6]
        row = int(chunk[0] + chunk[5], 2)
        #middle 4 bits
        col = int(chunk[1:5], 2)
        val = SBOXES[i][row][col]
        #format in binary and Pad with leading zeros to 4 digits
        bits32 = bits32 + f"{val:04b}"

    return bits_to_hex(bits32).zfill(8)
