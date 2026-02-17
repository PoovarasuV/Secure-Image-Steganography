from PIL import Image
from cryptography.fernet import Fernet
import base64

def generate_key(password: str) -> bytes:
    """
    Generate a Fernet key from a password.
    Pads/truncates password to 32 bytes and encodes in URL-safe base64.
    """
    return base64.urlsafe_b64encode(password.encode().ljust(32)[:32])

def encrypt_message(message: str, password: str) -> str:
    """Encrypt a message with a password"""
    key = generate_key(password)
    fernet = Fernet(key)
    encrypted = fernet.encrypt(message.encode())
    return encrypted.decode()

def decrypt_message(encrypted_message: str, password: str) -> str:
    """Decrypt a message with a password"""
    key = generate_key(password)
    fernet = Fernet(key)
    decrypted = fernet.decrypt(encrypted_message.encode())
    return decrypted.decode()

def to_bin(data):
    """Convert string to binary"""
    return ''.join([format(ord(i), '08b') for i in data])

def hide_data(image_path, secret_message, output_path):
    """Hide secret_message in image_path and save as output_path"""
    image = Image.open(image_path)
    binary_message = to_bin(secret_message) + '1111111111111110'  # EOF marker
    data_index = 0
    pixels = image.load()

    for i in range(image.size[0]):
        for j in range(image.size[1]):
            if data_index < len(binary_message):
                r, g, b = pixels[i, j]
                r = r & ~1 | int(binary_message[data_index])
                data_index += 1
                if data_index < len(binary_message):
                    g = g & ~1 | int(binary_message[data_index])
                    data_index += 1
                if data_index < len(binary_message):
                    b = b & ~1 | int(binary_message[data_index])
                    data_index += 1
                pixels[i, j] = (r, g, b)
            else:
                break
    image.save(output_path)
    print(f"[+] Data hidden successfully in {output_path}")

def extract_data(image_path):
    """Extract hidden message from image"""
    image = Image.open(image_path)
    binary_data = ""
    pixels = image.load()

    for i in range(image.size[0]):
        for j in range(image.size[1]):
            r, g, b = pixels[i, j]
            binary_data += str(r & 1)
            binary_data += str(g & 1)
            binary_data += str(b & 1)

    all_bytes = [binary_data[i:i+8] for i in range(0, len(binary_data), 8)]
    message = ""
    for byte in all_bytes:
        if byte == "11111111":  # EOF marker
            break
        message += chr(int(byte, 2))
    return message

if __name__ == "__main__":
    cover_image = "cover_image.png"
    stego_image = "stego_image.png"
    secret_message = "Confidential SSH Log: Unauthorized access detected!"  # Your message
    password = "cyber123"
    
    # 1️⃣ Encrypt the message
    encrypted_msg = encrypt_message(secret_message, password)
    print("[+] Encrypted Message:", encrypted_msg)

    # 2️⃣ Hide the encrypted message in the image
    hide_data(cover_image, encrypted_msg, stego_image)

    # 3️⃣ Extract the message from the stego image
    extracted_encrypted_msg = extract_data(stego_image)
    print("[+] Extracted Encrypted Message:", extracted_encrypted_msg)

    # 4️⃣ Decrypt the extracted message
    decrypted_msg = decrypt_message(extracted_encrypted_msg, password)
    print("[+] Decrypted Original Message:", decrypted_msg)
