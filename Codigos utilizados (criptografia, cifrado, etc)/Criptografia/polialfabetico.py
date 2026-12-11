def encriptar(texto, clave):
    if not clave:
        raise ValueError("La clave no puede estar vacía.")
    
    resultado = ""
    clave_repetida = (clave * (len(texto) // len(clave) + 1))[:len(texto)]

    for i in range(len(texto)):
        if texto[i].isalpha():
            desplazamiento = ord(clave_repetida[i].lower()) - ord('a')
            if texto[i].isupper():
                resultado += chr((ord(texto[i]) - ord('A') + desplazamiento) % 26 + ord('A'))
            else:
                resultado += chr((ord(texto[i]) - ord('a') + desplazamiento) % 26 + ord('a'))
        else:
            resultado += texto[i]
    return resultado


def desencriptar(texto, clave):
    if not clave:
        raise ValueError("La clave no puede estar vacía.")
    
    resultado = ""
    clave_repetida = (clave * (len(texto) // len(clave) + 1))[:len(texto)]

    for i in range(len(texto)):
        if texto[i].isalpha():
            desplazamiento = ord(clave_repetida[i].lower()) - ord('a')
            if texto[i].isupper():
                resultado += chr((ord(texto[i]) - ord('A') - desplazamiento) % 26 + ord('A'))
            else:
                resultado += chr((ord(texto[i]) - ord('a') - desplazamiento) % 26 + ord('a'))
        else:
            resultado += texto[i]
    return resultado


if __name__ == "__main__":
    while True:
        print("\n---MENÚ---")
        print("1. Encriptar mensaje")
        print("2. Desencriptar mensaje")
        print("3. Salir")

        opcion = input("Elige una opción: ").strip()

        if opcion == "1":
            mensaje = input("Dame el mensaje a encriptar: ")
            clave = input("Dame la clave de encriptamiento: ").strip()
            if not clave.isalpha():
                print("Error: La clave debe contener solo letras.")
                continue
            mensaje_encriptado = encriptar(mensaje, clave)
            print("Mensaje encriptado:", mensaje_encriptado)

        elif opcion == "2":
            mensaje = input("Dame el mensaje a desencriptar: ")
            clave = input("Dame la clave de encriptamiento: ").strip()
            if not clave.isalpha():
                print("Error: La clave debe contener solo letras.")
                continue
            mensaje_desencriptado = desencriptar(mensaje, clave)
            print("Mensaje desencriptado:", mensaje_desencriptado)

        elif opcion == "3":
            print("adios")
            break

        else:
            print("Elige una opción")