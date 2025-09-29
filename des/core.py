"""DES block encrypt/decrypt (single 64-bit block)."""

from .tables import IP_TABLE, IP_INV_TABLE
from .bitutils import hex_to_bits, bits_to_hex, permute, split_block
from .feistel import f_function
from .key_schedule import key_schedule_round_keys

def ip_permute(block64_hex: str) -> str:
    bits = hex_to_bits(block64_hex)
    pb   = permute(bits, IP_TABLE)
    return bits_to_hex(pb).zfill(16)

def ip_inv_permute(block64_hex: str) -> str:
    bits = hex_to_bits(block64_hex)
    pb   = permute(bits, IP_INV_TABLE)
    return bits_to_hex(pb).zfill(16)

def des_encrypt_block(block_hex: str, key_hex: str) -> str:
    if len(block_hex) != 16 or len(key_hex) != 16:
        raise ValueError("Block and key must be 16 hex chars each.")
    ip = ip_permute(block_hex)
    L, R = split_block(ip)
    round_keys = key_schedule_round_keys(key_hex)

    for i in range(16):
        f_out = f_function(R, round_keys[i])
        new_R = bits_to_hex(bin(int(hex_to_bits(L),2) ^ int(hex_to_bits(f_out),2))[2:].zfill(32)).zfill(8)  # keeps parity with xor_hex
        # simpler/readable: new_R = xor_hex(L, f_out)
        # using the helper:
        from .bitutils import xor_hex
        new_R = xor_hex(L, f_out)
        L, R = R, new_R

    preoutput = R + L
    return ip_inv_permute(preoutput)

def des_decrypt_block(block_hex: str, key_hex: str) -> str:
    if len(block_hex) != 16 or len(key_hex) != 16:
        raise ValueError("Block and key must be 16 hex chars each.")
    ip = ip_permute(block_hex)
    L, R = split_block(ip)
    round_keys = key_schedule_round_keys(key_hex)[::-1]

    for i in range(16):
        f_out = f_function(R, round_keys[i])
        from .bitutils import xor_hex
        new_R = xor_hex(L, f_out)
        L, R = R, new_R

    preoutput = R + L
    return ip_inv_permute(preoutput)
