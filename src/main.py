import os
import sys
import argparse
import yaml
import modules
import readline

from .modules import generate_key_and_encrypt, generate_secure_password, decrypt_key




def gencrypt(args):
    
    INITIAL_PINS = []
    
    YOUR_SECRET_KEY = args.generate
    
    print("Encrypting your Key: " + YOUR_SECRET_KEY)
    print("Time to Setup your 2FA Pins!!!")
    
    
    for i in range(3):
        pin = input(f"Gib PIN {i+1} ein: ")
        INITIAL_PINS.append(pin)
        
    print("Your PIN's :>> " + INITIAL_PINS)


    # Führen Sie dieses Skript nur einmal aus, um den Tresor zu initialisieren.
    generate_key_and_encrypt(INITIAL_PINS, YOUR_SECRET_KEY)
    
    
def main():
    parser = argparse.ArgumentParser(description="cryptme: Secure Key Management Tool")
    subparsers = parser.add_subparsers(dest="command")
    
    # COMMAND: cryptme generate
    parser_generate = subparsers.add_parser("generate", help="Generate and encrypt a new key.")
    parser_generate.add_argument("length", type=int, help="Length of the new secure key.")
    
    # COMMAND: cryptme encrypt
    parser_encrypt = subparsers.add_parser("encrypt", help="Encrypt a given key string.")
    parser_encrypt.add_argument("key_string", type=str, help="The key string to encrypt.")

    # COMMAND: cryptme decrypt
    parser_decrypt = subparsers.add_parser("decrypt", help="Decrypts the stored key.")


    args = parser.parse_args()

    if args.command == "generate":
        # Schlüssel generieren und dann gencrypt(args) aufrufen
        key = generate_secure_password(length=args.length)
        print(f"Generated Key: {key}")
        # Hier müsste der gencrypt-Prozess mit den PINs folgen
        # gencrypt_process(key) 

    elif args.command == "encrypt":
        # gencrypt(args.key_string)
        pass

    elif args.command == "decrypt":
        decrypt_key() # Ruft die Entschlüsselungsfunktion auf
    
    # Wenn kein Argument angegeben wird, wird Hilfe angezeigt
    else:
        parser.print_help()

if __name__ == "__main__":
    main()