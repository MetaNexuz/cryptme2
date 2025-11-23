# ecryptme.py
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
import base64
import sys
import os


def decrypt_key():
    """
    Fragt die 3x3-stelligen PINs ab, entschlüsselt den geheimen Schlüssel und zeigt ihn an.
    """
    
    
    
    PINS_TO_ENTER = 3
    MAX_TRIES = 5  # Begrenzung der Versuche zur Brute-Force-Abwehr

    # Die gleichen KDF-Parameter wie in key_vault.py MÜSSEN hier verwendet werden!
    salt = b'a_sicherer_salt_den_du_speichern_musst_!'
    iterations = 480000
    filename = "encrypted_secret.bin"
    
    if not os.path.exists(filename):
        print(f"❌ Fehler: Verschlüsselte Schlüsseldatei '{filename}' nicht gefunden. Führen Sie zuerst key_vault.py aus.")
        return

    # 1. Abfragen der PINs mit Versuchsbegrenzung
    for attempt in range(MAX_TRIES):
        pins = []
        is_valid = True
        
        print(f"\n🔑 Bitte geben Sie die {PINS_TO_ENTER} dreistelligen PINs ein. (Versuch {attempt + 1}/{MAX_TRIES})")
        
        for i in range(PINS_TO_ENTER):
            pin_input = input(f"   PIN {i + 1} (3 Stellen): ").strip()
            
            if len(pin_input) != 3 or not pin_input.isdigit():
                print("🚨 Ungültige Eingabe: Alle PINs müssen genau 3 Ziffern sein.")
                is_valid = False
                break
            pins.append(pin_input)
            
        if not is_valid:
            continue
            
        # 2. Ableiten des Master Keys aus den eingegebenen PINs
        try:
            raw_key = "".join(pins).encode()
            kdf = PBKDF2HMAC(
                algorithm=hashes.SHA256(),
                length=32,
                salt=salt,
                iterations=iterations,
            )
            master_key = base64.urlsafe_b64encode(kdf.derive(raw_key))
            
            # 3. Entschlüsseln
            fernet = Fernet(master_key)
            with open(filename, "rb") as f:
                encrypted_secret_key = f.read()
            
            # Entschlüsselung versuchen
            secret_key = fernet.decrypt(encrypted_secret_key)
            
            print("\n🎉 ENTSCHLÜSSELUNG ERFOLGREICH!")
            print("--- GEHEIMSCHLÜSSEL ---")
            print(secret_key.decode())
            print("-----------------------")
            return # Erfolgreicher Abschluss
            
        except Exception as e:
            # Fehler tritt bei falschem Master Key auf (meist Fernet InvalidToken)
            print("🚫 Entschlüsselung fehlgeschlagen. Falsche PIN-Kombination.")
            if attempt == MAX_TRIES - 1:
                print("🚨 Maximale Anzahl von Versuchen erreicht. Das Programm wird beendet.")
                sys.exit(1)

# # --- Führen Sie diese Funktion aus, wenn das Skript direkt gestartet wird ---
# if __name__ == "__main__":
#     # Um das Terminal-Kommando zu emulieren:
#     # 1. Speichern Sie dieses Skript als 'ecryptme.py'
#     # 2. Machen Sie es ausführbar: chmod +x ecryptme.py
#     # 3. Verschieben Sie es in einen PATH-Ordner (z.B. /usr/local/bin) ODER rufen Sie es direkt auf: python ecryptme.py
#     decrypt_key()
