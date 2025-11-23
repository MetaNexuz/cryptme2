# setup.py
import setuptools

# Liest die Abhängigkeiten aus requirements.txt
with open("requirements.txt", "r") as f:
    install_requires = f.read().splitlines()

# Liest die README-Datei (optional, aber empfohlen)
try:
    with open("README.md", "r", encoding="utf-8") as fh:
        long_description = fh.read()
except FileNotFoundError:
    long_description = "A secure high-security password and key management tool."


setuptools.setup(
    name="cryptme",
    version="0.1.0",
    author="hexzhen3x7",
    author_email="ronksleycalvin0@gmail.com",
    description="A secure key encryption and decryption utility.",
    long_description=long_description,
    long_description_content_type="text/markdown",
    # Gibt den Pfad zu Ihrem Quellcode an (wichtig bei der src/-Struktur)
    packages=setuptools.find_packages(where="src"),
    package_dir={"": "src"},
    
    # Fügt nicht-Python-Dateien hinzu (YAML und Keys)
    include_package_data=True,
    package_data={
        # Fügen Sie alle Dateien in 'configs' und 'keys' hinzu
        "cryptme": ["configs/*.yaml", "keys/*"]
    },
    
    install_requires=install_requires,
    
    # Definiert den Eintragspunkt für das Kommandozeilen-Tool
    entry_points={
        "console_scripts": [
            "cryptme=cryptme.main:main", # Führt die Funktion main() in src/main.py aus, wenn 'cryptme' eingegeben wird
        ],
    },
    
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Development Status :: 3 - Alpha"
    ],
    python_requires='>=3.8',
)
