from des.core import des_encrypt_block, des_decrypt_block

def main():
    print("=== DES Demo ===")
    block = input("Enter 64-bit block (16 hex chars): ").strip().lower()
    key   = input("Enter 64-bit key   (16 hex chars): ").strip().lower()

    # --- Task 2 hex values---
    # # no bit flipping
    # block = "0f4289c313d924ac"
    # key   = "07326aec32f8273a"

    # # # plaintext 1 bit flip
    # block = "1f4289c313d924ac"
    # key   = "07326aec32f8273a"

    # # key 1 bit flip
    # block = "0f4289c313d924ac"
    # key   = "17326aec32f8273a"

    if len(block) != 16:
        raise ValueError("Block must be exactly 16 hex characters (64 bits).")
    if len(key) != 16:
        raise ValueError("Key must be exactly 16 hex characters (64 bits).")

    ct = des_encrypt_block(block, key)
    pt = des_decrypt_block(ct, key)

    print("\n--- Results ---")
    print("Plain :", block)
    print("Cipher:", ct)
    print("Dec   :", pt)

if __name__ == "__main__":
    main()
