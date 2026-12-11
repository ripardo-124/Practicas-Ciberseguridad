import hashlib

texto = "prueba de hash"
hash_fijo = hashlib.sha1(texto.encode("UTF-8")).hexdigest()
print("Texto original:", texto)
print("Hash SHA1:", hash_fijo)
hash_fijo2= hashlib.sha256(texto.encode("UTF-8")).hexdigest()
print("Hash SHA256:", hash_fijo2)

with open("ghoul.jpg", "rb") as file:
    ghoul = file.read()
    hash_ghoul= hashlib.sha256(ghoul).hexdigest()
    file.close()
print("Hash SHA256 de ghoul.jpg:", hash_ghoul)