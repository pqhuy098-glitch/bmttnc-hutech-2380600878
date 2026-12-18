import hashlib

def blake2(message):
    blake2_hash = hashlib.blake2b(digest_size=64)
    blake2_hash.update(message)
    return blake2_hash.digest()

def main():
    text = input("Enter a string to hash: ").encode('utf-8')
    hased_text = blake2(text)

    print("String entered: ", text.decode('utf-8'))
    print("BLAKE2 Hash of the string is: ", hased_text.hex())

if __name__ == "__main__":
    main()
