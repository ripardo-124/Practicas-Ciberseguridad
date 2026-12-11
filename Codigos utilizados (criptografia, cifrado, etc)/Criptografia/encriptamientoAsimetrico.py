import rsa
import hashlib

def llave_publica():
    with open("llave_publica.pem", "rb") as file:
        return rsa.PublicKey.load_pkcs1(file.read())

def llave_privada():
    with open("llave_privada.pem", "rb") as file:
        return rsa.PrivateKey.load_pkcs1(file.read())

def hash_documento(documento_path):
    sha = hashlib.sha256()

    with open(documento_path, "rb") as file:
        for bloque in iter(lambda: file.read(1024), b""):
            sha.update(bloque)

    return sha.digest()

def firma_documento(documento_path, llave_pub):
    try:
        hash_doc = hash_documento(documento_path)

        firma = rsa.encrypt(hash_doc, llave_pub)

        with open("firma.bin", "wb") as file:
            file.write(firma)

        print("Documento firmado correctamente.")
        print("Firma guardada en firma.bin")

        return firma

    except Exception as e:
        print(f"Error al firmar: {e}")

def verificar_firma(documento_path, llave_priv):
    try:
        hash_doc = hash_documento(documento_path)

        with open("firma.bin", "rb") as file:
            firma = file.read()

        hash_firma_verificada = rsa.decrypt(
            firma,
            llave_priv
        )

        if hash_doc == hash_firma_verificada:
            print("La firma es válida.")
            print("El documento NO ha sido alterado.")
        else:
            print("La firma NO es válida.")
            print("El documento fue modificado.")

    except FileNotFoundError:
        print("⚠️ No existe firma.bin para verificar.")

    except Exception as e:
        print(f"Error al verificar: {e}")

def mostrar_menu():
    try:
        pub_key = llave_publica()
        priv_key = llave_privada()
    except FileNotFoundError as e:
        print(f"Error al cargar las llaves: {e}")
        return
    except Exception as e:
        print(f"Error al parsear las llaves ({type(e).__name__}): {e}")
        return

    while True:
        print("MENU DE FIRMA DIGITAL")
        print("1. Verificar documento")
        print("2. Firmar documento")
        print("3. Salir")

        opcion = input("Selecciona una opción: ").strip()

        if opcion == "1":
            ruta = input("Ingresa la ruta o nombre del archivo a verificar: ").strip().strip('"')
            verificar_firma(ruta, priv_key)
        elif opcion == "2":
            ruta = input("Ingresa la ruta o nombre del archivo a firmar: ").strip().strip('"')
            firma_documento(ruta, pub_key)
        elif opcion == "3":
            print("Saliendo del programa...")
            break
        else:
            print("Opción invalida. Por favor ingresa 1, 2 o 3.\n")


if __name__ == "__main__":
    mostrar_menu()