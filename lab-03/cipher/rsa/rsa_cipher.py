import os
import rsa

class RSACipher:
    def __init__(self):
        self.key_dir = os.path.join(os.path.dirname(__file__), 'keys')
        os.makedirs(self.key_dir, exist_ok=True)

    
    def generate_keys(self):
        public_key, private_key = rsa.newkeys(1024)

        with open(os.path.join(self.key_dir, 'public.pem'), 'wb') as f:
            f.write(public_key.save_pkcs1('PEM'))
        with open(os.path.join(self.key_dir, 'private.pem'), 'wb') as f:
            f.write(private_key.save_pkcs1('PEM'))

    def load_keys(self):
        with open(os.path.join(self.key_dir, 'public.pem'), 'rb') as f:
            public_key = rsa.PublicKey.load_pkcs1(f.read())
        with open(os.path.join(self.key_dir, 'private.pem'), 'rb') as f:
            private_key = rsa.PrivateKey.load_pkcs1(f.read())
        return private_key, public_key

    def encrypt(self, message, key):
        return rsa.encrypt(message.encode('utf-8'), key)

    def decrypt(self, encrypted_message, key):
        return rsa.decrypt(encrypted_message, key).decode('utf-8')

    def sign(self, message, key):
        return rsa.sign(message.encode('utf-8'), key, 'SHA-256')

    def verify(self, message, signature, key):
        try:
            return rsa.verify(message.encode('utf-8'), signature, key) == 'SHA-256'
        except (rsa.VerificationError, ValueError, TypeError):
            return False
