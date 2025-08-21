import base64
import hashlib
import os
import time
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding
from cryptography.hazmat.backends import default_backend

# Color codes
GREEN = "\033[32m"
BLUE = "\033[34m"
YELLOW = "\033[33m"
CYAN = "\033[36m"
MAGENTA = "\033[35m"
RED = "\033[31m"
RESET = "\033[0m"

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def ascii_intro_animation():
    clear_screen()
    art_lines = [
        f"{CYAN}╔══════════════════════════════════════╗{RESET}",
        f"{CYAN}║                                      ║{RESET}",
        f"{GREEN}║   _____   ______  _____              ║{RESET}",
        f"{GREEN}║  /  _  \\ /  __  \\/  ___\\            ║{RESET}",
        f"{GREEN}║ /  /_\\  \\  /_/  /  ___\\             ║{RESET}",
        f"{GREEN}║/    |   \\____  /\\_____\\             ║{RESET}",
        f"{GREEN}║\\____|_  /     /                     ║{RESET}",
        f"{GREEN}║       \\/     /                      ║{RESET}",
        f"{YELLOW}║   AES Encryption/Decryption Tool    ║{RESET}",
        f"{CYAN}║                                      ║{RESET}",
        f"{CYAN}╚══════════════════════════════════════╝{RESET}",
        f"{MAGENTA}         Developed by: FurySec         {RESET}",
        f"{MAGENTA} GitHub: github.com/furysec/aes-tool{RESET}",
        f"{MAGENTA}      Telegram: @furysec           {RESET}",
    ]
    for line in art_lines:
        print(line.center(80))
        time.sleep(0.2)
    time.sleep(1)
    print(YELLOW + "Press Enter to continue...".center(80) + RESET)
    input()

def exit_animation():
    clear_screen()
    bye_lines = [
        f"{CYAN}╔══════════════════════════════════════╗{RESET}",
        f"{YELLOW}║   Thank you for using AES Tool!      ║{RESET}",
        f"{YELLOW}║            Exiting...                ║{RESET}",
        f"{CYAN}╚══════════════════════════════════════╝{RESET}",
    ]
    for line in bye_lines:
        print(line.center(80))
        time.sleep(0.5)
    time.sleep(1)
    clear_screen()

def derive_key(password, salt):
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=100000,
        backend=default_backend()
    )
    return kdf.derive(password.encode())

def encrypt(data, password):
    salt = os.urandom(16)
    key = derive_key(password, salt)
    iv = os.urandom(16)
    padder = padding.PKCS7(algorithms.AES.block_size).padder()
    padded_data = padder.update(data) + padder.finalize()
    cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
    encryptor = cipher.encryptor()
    ct = encryptor.update(padded_data) + encryptor.finalize()
    return salt + iv + ct

def decrypt(encrypted_data, password):
    salt = encrypted_data[:16]
    iv = encrypted_data[16:32]
    ct = encrypted_data[32:]
    key = derive_key(password, salt)
    cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
    decryptor = cipher.decryptor()
    padded_data = decryptor.update(ct) + decryptor.finalize()
    unpadder = padding.PKCS7(algorithms.AES.block_size).unpadder()
    return unpadder.update(padded_data) + unpadder.finalize()

def handle_text_encrypt():
    clear_screen()
    print(f"{CYAN}══════[ Text Encryption ]══════{RESET}".center(80))
    text = input(f"{GREEN}Enter text to encrypt: {RESET}")
    password = input(f"{GREEN}Enter password: {RESET}")
    try:
        encrypted = encrypt(text.encode(), password)
        encrypted_b64 = base64.b64encode(encrypted).decode()
        print(f"{BLUE}Encrypted (Base64):{RESET} {encrypted_b64}")
    except Exception as e:
        print(f"{RED}Error: {str(e)}{RESET}")
    input(f"{YELLOW}Press Enter to continue...{RESET}")

def handle_text_decrypt():
    clear_screen()
    print(f"{CYAN}══════[ Text Decryption ]══════{RESET}".center(80))
    encrypted_b64 = input(f"{GREEN}Enter Base64 encrypted text: {RESET}")
    password = input(f"{GREEN}Enter password: {RESET}")
    try:
        encrypted = base64.b64decode(encrypted_b64)
        decrypted = decrypt(encrypted, password).decode()
        print(f"{BLUE}Decrypted: {RESET}{decrypted}")
    except Exception as e:
        print(f"{RED}Error: {str(e)}{RESET}")
    input(f"{YELLOW}Press Enter to continue...{RESET}")

def handle_file_encrypt():
    clear_screen()
    print(f"{CYAN}══════[ File Encryption ]══════{RESET}".center(80))
    file_path = input(f"{GREEN}Enter file path to encrypt: {RESET}")
    password = input(f"{GREEN}Enter password: {RESET}")
    try:
        with open(file_path, 'rb') as f:
            data = f.read()
        encrypted = encrypt(data, password)
        output_path = file_path + '.enc'
        with open(output_path, 'wb') as f:
            f.write(encrypted)
        print(f"{BLUE}Encrypted file saved as: {output_path}{RESET}")
    except Exception as e:
        print(f"{RED}Error: {str(e)}{RESET}")
    input(f"{YELLOW}Press Enter to continue...{RESET}")

def handle_file_decrypt():
    clear_screen()
    print(f"{CYAN}══════[ File Decryption ]══════{RESET}".center(80))
    file_path = input(f"{GREEN}Enter encrypted file path: {RESET}")
    password = input(f"{GREEN}Enter password: {RESET}")
    try:
        with open(file_path, 'rb') as f:
            encrypted = f.read()
        decrypted = decrypt(encrypted, password)
        output_path = file_path.replace('.enc', '_decrypted')
        with open(output_path, 'wb') as f:
            f.write(decrypted)
        print(f"{BLUE}Decrypted file saved as: {output_path}{RESET}")
    except Exception as e:
        print(f"{RED}Error: {str(e)}{RESET}")
    input(f"{YELLOW}Press Enter to continue...{RESET}")

def main_menu():
    while True:
        clear_screen()
        print(f"{CYAN}╔══════════════════════════════════════╗{RESET}".center(80))
        print(f"{CYAN}║{RESET}{BLUE}  AES Encryption/Decryption Tool     {RESET}{CYAN}║{RESET}".center(80))
        print(f"{CYAN}╠══════════════════════════════════════╣{RESET}".center(80))
        print(f"{CYAN}║{RESET} {GREEN}1. Encrypt Text                    {RESET}{CYAN}║{RESET}".center(80))
        print(f"{CYAN}║{RESET} {GREEN}2. Decrypt Text                    {RESET}{CYAN}║{RESET}".center(80))
        print(f"{CYAN}║{RESET} {GREEN}3. Encrypt File                    {RESET}{CYAN}║{RESET}".center(80))
        print(f"{CYAN}║{RESET} {GREEN}4. Decrypt File                    {RESET}{CYAN}║{RESET}".center(80))
        print(f"{CYAN}║{RESET} {GREEN}5. Exit                            {RESET}{CYAN}║{RESET}".center(80))
        print(f"{CYAN}╚══════════════════════════════════════╝{RESET}".center(80))
        choice = input(f"{YELLOW}Select an option [1-5]: {RESET}")
        
        if choice == '1':
            handle_text_encrypt()
        elif choice == '2':
            handle_text_decrypt()
        elif choice == '3':
            handle_file_encrypt()
        elif choice == '4':
            handle_file_decrypt()
        elif choice == '5':
            exit_animation()
            break
        else:
            print(f"{RED}Invalid option! Please select 1-5.{RESET}".center(80))
            time.sleep(1)

if __name__ == "__main__":
    ascii_intro_animation()
    main_menu()


