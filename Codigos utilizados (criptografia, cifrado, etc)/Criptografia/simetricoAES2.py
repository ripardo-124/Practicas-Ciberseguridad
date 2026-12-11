import os
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding

key_aes = os.urandom(32)

data = "Mensaje a encriptar"
data2 = data.encode("UTF-8")

padder = padding.ANSIX923(128).padder()
datos_con_padding = padder.update(data2) + padder.finalize()

cipher = Cipher(algorithms.AES(key_aes), modes.CBC(os.urandom(16)))
cifrador = cipher.encryptor()
texto_cifrado = cifrador.update(datos_con_padding) + cifrador.finalize()

print("Mensaje a encriptar:", data)
print("Texto cifrado:", texto_cifrado)

descifrador = cipher.decryptor()
unpadder = padding.ANSIX923(128).unpadder()
datos_descifrados_padded = descifrador.update(texto_cifrado) + descifrador.finalize()
texto_descifrado = unpadder.update(datos_descifrados_padded) + unpadder.finalize()

print("Mensaje descifrado:", texto_descifrado.decode("UTF-8"))