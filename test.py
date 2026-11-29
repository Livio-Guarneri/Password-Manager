import hashlib

texte = "bonjour".encode("utf-8")
empreinte = hashlib.sha256(texte).hexdigest()
print(empreinte)
