mensaje = "hola mi amor te quiero mucho"
clave = "perro"

print(clave * 3)
print("Longitud de la clave:", len(clave))
print("Longitud del mensaje:", len(mensaje))

clave_repetida = (clave * (len(mensaje) // len(clave) + 1))[:len(mensaje)]
print("Clave ajustada:", clave_repetida)
print("Longitud clave ajustada:", len(clave_repetida))