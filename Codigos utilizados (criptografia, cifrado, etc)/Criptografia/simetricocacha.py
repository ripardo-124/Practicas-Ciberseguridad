import os
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms

key_chacha = os.urandom(32)
nonce_chacha = os.urandom(16)

data = "Mensaje a encriptar"
data_bytes = data.encode("UTF-8")

cipher_chacha = Cipher(algorithms.ChaCha20(key_chacha, nonce_chacha), mode=None)
encriptador_chacha = cipher_chacha.encryptor()
cifrado_chacha = encriptador_chacha.update(data_bytes) + encriptador_chacha.finalize()

desencriptador_chacha = cipher_chacha.decryptor()
descifrado_chacha = desencriptador_chacha.update(cifrado_chacha) + desencriptador_chacha.finalize()

print("Mensaje original:", data)
print("Llave (hex):", key_chacha.hex())
print("Nonce (hex):", nonce_chacha.hex())
print("Cifrado (hex):", cifrado_chacha.hex())
print("Descifrado:", descifrado_chacha.decode("UTF-8"))