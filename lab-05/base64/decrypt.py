import base64

def main():
    input_string = input("Enter the encrypted information to decrypt: ")
    decoded_bytes = base64.b64decode(input_string.encode('utf-8'))
    decoded_string = decoded_bytes.decode('utf-8')

    with open("data.txt", "w") as file:
        file.write(decoded_string)

    print("Decrypted text has been saved to data.txt")

if __name__ == "__main__":
    main()
