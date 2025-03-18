# save this as app.py
from flask import Flask

app = Flask(__name__)

""" requerimientos:
-formulario que se pida los siguientes datos:

cedula/nit numerico max 50 digitos obligatorios
nombre y apellidos (razon social) texto max 100 obligatorios
telefono numerico max 50 digitos obligatorios
correo texto max 254 digitos (puede ser obligatario)
direccion texto max 180 digitos (opcional)
tipo: una lista que puede ser
                -   persona natural 0
                -   persona juridica 1 """

@app.route("/")
def hello():
    return "Hello, World!"


if __name__ == "__main__":
    app.run(debug=True)