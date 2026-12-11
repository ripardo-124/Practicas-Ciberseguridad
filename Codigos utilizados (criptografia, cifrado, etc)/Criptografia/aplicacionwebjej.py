from flask import Flask, request, render_template_string
import io
import os
from contextlib import redirect_stdout

from encriptamientoAsimetrico import (
    llave_publica,
    llave_privada,
    firma_documento,
    verificar_firma
)

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="es">

<head>
<meta charset="UTF-8">
<title>Firma Digital RSA</title>

<style>

body{
    font-family: Arial, sans-serif;
    background: linear-gradient(135deg,#0f172a,#1e293b);
    display:flex;
    justify-content:center;
    align-items:center;
    height:100vh;
    margin:0;
}

.contenedor{
    width:500px;
    background:#1e293b;
    padding:30px;
    border-radius:20px;
    box-shadow:0px 0px 25px rgba(0,0,0,0.5);
    color:white;
}

h1{
    text-align:center;
    color:#38bdf8;
}

input[type=file]{
    width:100%;
    padding:10px;
    margin-top:10px;
    margin-bottom:20px;
    background:#334155;
    color:white;
    border:none;
    border-radius:10px;
}

.botones{
    display:flex;
    gap:10px;
}

button{
    flex:1;
    padding:12px;
    border:none;
    border-radius:10px;
    font-weight:bold;
    cursor:pointer;
    transition:0.3s;
}

.firmar{
    background:#22c55e;
    color:white;
}

.firmar:hover{
    background:#16a34a;
}

.verificar{
    background:#3b82f6;
    color:white;
}

.verificar:hover{
    background:#2563eb;
}

pre{
    margin-top:20px;
    background:#0f172a;
    padding:15px;
    border-radius:10px;
    color:#facc15;
    white-space:pre-wrap;
}

</style>
</head>

<body>

<div class="contenedor">

<h1>🔐 Firma Digital RSA</h1>

<form method="post" enctype="multipart/form-data">

<input type="file" name="documento" required>

<div class="botones">

<button class="firmar"
        name="accion"
        value="firmar">
        Firmar Documento
</button>

<button class="verificar"
        name="accion"
        value="verificar">
        Verificar Firma
</button>

</div>

</form>

<pre>{{ salida }}</pre>

</div>

</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def inicio():

    salida = ""

    if request.method == "POST":

        archivo = request.files.get("documento")

        if not archivo or archivo.filename == "":
            salida = "Debes seleccionar un archivo."
            return render_template_string(HTML, salida=salida)

        ruta = "documento_subido"
        archivo.save(ruta)

        buffer = io.StringIO()

        with redirect_stdout(buffer):

            if request.form["accion"] == "firmar":
                firma_documento(ruta, llave_publica())

            elif request.form["accion"] == "verificar":
                verificar_firma(ruta, llave_privada())

        salida = buffer.getvalue()

    return render_template_string(HTML, salida=salida)

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=8800,
        debug=True
    )