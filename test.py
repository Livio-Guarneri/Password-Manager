from cryptography.fernet import Fernet

# 1. Générer une clé (à conserver en sécurité)
cle = Fernet.generate_key()
f = Fernet(cle)

# 2. Chiffrer un message
message = "Bonjour depuis Mons !".encode("utf-8")
message_chiffre = f.encrypt(message)
print("Chiffré :", message_chiffre)

# 3. Déchiffrer le message
message_dechiffre = f.decrypt(message_chiffre).decode("utf-8")
print("Déchiffré :", message_dechiffre)
