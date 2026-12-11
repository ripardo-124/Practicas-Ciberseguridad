import rsa

def generar_llaves():

    public_key, private_key = rsa.newkeys(1024)

    with open("llave_publica.pem", "wb") as archivo:
        archivo.write(public_key.save_pkcs1("PEM"))

    with open("llave_privada.pem", "wb") as archivo:
        archivo.write(private_key.save_pkcs1("PEM"))

    print("Llave pública generada.")
    print("Llave privada generada.")
    

if __name__ == "__main__":
    generar_llaves()