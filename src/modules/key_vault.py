# key_vault.py (Angepasste Version für Ihren Schlüssel)
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
import os
import base64

def generate_key_and_encrypt(pins, secret_key_string):
    """
    Nimmt den bereitgestellten Schlüssel, leitet einen Verschlüsselungsschlüssel
    aus den PINs ab und speichert den verschlüsselten Schlüssel.
    """
    
    # Der Schlüssel muss als Base64-URL-sicherer String vorliegen, um mit Fernet verwendet zu werden.
    # Base64-Kodierung wandelt den Schlüssel in ein standardisiertes Format um.
    # Wichtig: Der Fernet-Standard verwendet einen 32-Byte langen Schlüssel,
    # daher wird der bereitgestellte String zunächst in das Fernet-Format umgewandelt.
    
    # 1. Konvertierung des Schlüssels
    # Da Ihr Schlüssel 16 Zeichen lang ist, könnte er direkt kodiert werden:
    # Wir nehmen an, dass dieser String der eigentliche geheime Wert ist,
    # und Fernet benötigt einen Base64-kodierten 32-Byte-Schlüssel.
    # Daher verwenden wir eine sichere Hash-Funktion, um aus Ihrem Schlüssel
    # den benötigten 32-Byte-Schlüssel abzuleiten.
    
    key_derivation = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=b'static_salt_for_key_conversion_789', # Ein fester Salt für diesen Schritt
        iterations=100000,
    )
    # Ableiten des 32-Byte-Fernet-Schlüssels aus Ihrem String
    fernet_key_bytes = base64.urlsafe_b64encode(key_derivation.derive(secret_key_string.encode()))
    
    print(f"🔑 Aus Ihrem String wurde ein Fernet-kompatibler Schlüssel abgeleitet.")
    
    # Wir speichern NICHT diesen Fernet-Schlüssel, sondern einen beliebigen Text (z.B. den Original-String)
    # Wir verschlüsseln den ORIGINAL-Schlüssel, damit der Empfänger den tatsächlichen String erhält.
    secret_key_to_store = secret_key_string.encode()

    # 2. Kombiniere die drei PINs und leite daraus einen starken Master Key ab (KDF)
    raw_key = "".join(pins).encode()
    salt = b'a_sicherer_salt_den_du_speichern_musst_!' # Muss mit ecryptme.py übereinstimmen!
    iterations = 480000 

    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=iterations,
    )
    master_key = base64.urlsafe_b64encode(kdf.derive(raw_key))
    
    # 3. Verschlüssle den GEHEIMEN WERT mit dem abgeleiteten Master Key
    fernet_master = Fernet(master_key)
    encrypted_secret = fernet_master.encrypt(secret_key_to_store)
    
    # 4. Speichern des verschlüsselten Inhalts
    filename = "encrypted_secret.bin"
    with open(filename, "wb") as f:
        f.write(encrypted_secret)

    print(f"\n✅ Erfolgreich Ihr Schlüssel '{secret_key_string}' verschlüsselt und gespeichert in: {filename}")
    print(f"🚨 PIN-Salt: {salt.decode()}")

# --- ANWENDUNG ---
# ACHTUNG: Dies sind die geheimen PINs, die Sie sich merken MÜSSEN!
# INITIAL_PINS = ["123", "456", "789"] # Beispiel-PINs
# YOUR_SECRET_KEY = "tfe^GrVR4cl7RddY" # Ihr Schlüssel

# # Führen Sie dieses Skript nur einmal aus, um den Tresor zu initialisieren.
# generate_key_and_encrypt(INITIAL_PINS, YOUR_SECRET_KEY)
