from Crypto.Hash import SHA3_256

def sha3(message):
    sha3_hash = SHA3_256.new()
    sha3_hash.update(message)
    return sha3_hash.digest()

def main():
    text = input("Enter a string to hash: ").encode('utf-8')
    hased_text = sha3(text)

    print("String entered: ", text.decode('utf-8'))
    print("SHA3 Hash of the string is: ", hased_text.hex())

if __name__ == "__main__":
    main()