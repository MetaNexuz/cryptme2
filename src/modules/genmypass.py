import secrets
import string
import random

def generate_secure_password(length=16):
    """
    Generiert ein sicheres, zufälliges Passwort.

    Ein sicheres Passwort sollte folgende Zeichen enthalten:
    - Großbuchstaben (A-Z)
    - Kleinbuchstaben (a-z)
    - Ziffern (0-9)
    - Sonderzeichen (!@#$%^&*)

    Args:
        length (int): Die gewünschte Länge des Passworts. Standard ist 16.

    Returns:
        str: Das generierte sichere Passwort.
    """

    # 1. Definieren des gesamten Zeichenpools
    # string.ascii_letters: A-Z und a-z
    # string.digits: 0-9
    # string.punctuation: Sonderzeichen (inkl. solcher, die eventuell Probleme
    # in Shells oder URLs verursachen könnten, daher wähle ich eine sichere Teilmenge)
    
    
    
    secure_chars = string.ascii_letters + string.digits + "!@#$%^&*"

    # Überprüfen, ob die gewünschte Länge mindestens 12 beträgt, was empfohlen wird
    if length < 12:
        print("⚠️ Warnung: Passwörter sollten mindestens 12 Zeichen lang sein.")
        length = 12
    
    # Sicherstellen, dass das Passwort mindestens ein Zeichen aus jeder Kategorie enthält
    
    # Initialisierung mit einem Zeichen aus jeder Kategorie
    password = [
        secrets.choice(string.ascii_uppercase), # Mindestens ein Großbuchstabe
        secrets.choice(string.ascii_lowercase), # Mindestens ein Kleinbuchstabe
        secrets.choice(string.digits),          # Mindestens eine Ziffer
        secrets.choice("!@#$%^&*")              # Mindestens ein Sonderzeichen (sichere Auswahl)
    ]

    # 2. Füllen des Rests des Passworts mit zufälligen Zeichen aus dem gesamten Pool
    # Der Rest ist die gewünschte Länge minus die bereits hinzugefügten 4 Zeichen
    remaining_length = length - len(password)
    
    # secrets.choice wird anstelle von random.choice verwendet, um kryptografische Sicherheit zu gewährleisten
    password += [secrets.choice(secure_chars) for _ in range(remaining_length)]

    # 3. Mischen der Liste, um die Reihenfolge der Zeichen zufällig zu machen
    # Das Mischen wird mit random.shuffle durchgeführt, da die Reihenfolge
    # selbst keine kryptografisch kritische Information ist und secrets kein .shuffle hat.
    random.shuffle(password)

    # 4. Zusammenfügen der Liste zu einem String
    return "".join(password)

# --- Anwendung ---
# Generiert ein 16-stelliges Passwort (Standard)
# password_1 = generate_secure_password()
# print(f"Generiertes Standard-Passwort (16 Zeichen): {password_1}")

# # Generiert ein 20-stelliges Passwort
# password_2 = generate_secure_password(length=20)
# print(f"Generiertes langes Passwort (20 Zeichen):    {password_2}")
