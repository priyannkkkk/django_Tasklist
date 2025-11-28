import random
import string
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives import hashes, serialization

# 1. Normal OTP
def generate_numeric_otp():
    return str(random.randint(100000, 999999))


# 2. Custom OTP
def generate_custom_otp():
    uppers = ''.join(random.choices(string.ascii_uppercase, k=2))
    specials = ''.join(random.choices("!@#$%^&*()", k=2))
    digits = ''.join(random.choices(string.digits, k=2))

    otp_list = list(uppers + specials + digits)
    random.shuffle(otp_list)

    return ''.join(otp_list)

def encrypt_otp(otp):
    public_key = serialization.load_pem_public_key(
        open("public_key.pem", "rb").read()
    )

    encrypted = public_key.encrypt(
        otp.encode(),
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )
    return encrypted


# Decrypt using private key
def decrypt_otp(encrypted_data):
    private_key = serialization.load_pem_private_key(
        open("private_key.pem", "rb").read(),
        password=None
    )

    decrypted = private_key.decrypt(
        encrypted_data,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )
    return decrypted.decode()