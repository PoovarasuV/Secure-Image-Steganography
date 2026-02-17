# Advanced Secure Image Steganography Lab

## 🔹 Project Overview
This project demonstrates **secure image-based steganography** using Python, replicating the functionality of OpenStego.  
It allows you to **hide secret messages inside images** using **Least Significant Bit (LSB) steganography** combined with **AES password-based encryption**.  
Even if someone extracts the hidden data, it cannot be read without the correct password.

**Use Cases:**
- Secure communication in cybersecurity environments
- Digital forensics exercises
- Educational and portfolio projects
- Demonstration of encryption and data hiding techniques

---

## 🔹 Tools & Libraries
- **Python 3.x** – programming language  
- **Pillow** – image handling (`pip install pillow`)  
- **Cryptography (Fernet)** – AES encryption (`pip install cryptography`)  
- **Kali Linux** – development and testing environment  

---

## 🔹 Features
1. **AES password-protected message encryption**  
   - Ensures that hidden messages are secure even if extracted.
2. **LSB-based steganography for images**  
   - Hides messages in the least significant bits of pixels.  
   - Image looks visually unchanged.
3. **Message extraction and decryption**  
   - Extracts encrypted message from stego image.  
   - Decrypts using the correct password to recover original message.
4. **Cross-platform Python implementation**  
   - Fully Python-based, no Java or external GUI required.
5. **Portfolio-ready structure**  
   - Includes clear README, code, example images, and outputs.