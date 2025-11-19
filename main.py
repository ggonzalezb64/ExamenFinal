from flask import Flask, request
from flask import render_template

app = Flask(__name__)

@app.route('/', methods = ["GET","POST"])
def inicio():
    return render_template("index.html")

@app.route('/ejercicioUno', methods = ["GET","POST"])
def ejercicioUno():
    if request.method == "POST":
        sw=0
        #lectura campos de texto
        nombre = request.form["tNombre"].strip()
        edad = request.form["tEdad"]
        tarros = request.form["tTarros"]


        #declaración
        pTotal = 0
        pDescuento = 0
        pAPagar = 0
        pError = ""

        #validaciones
        if nombre == "" or edad == "" or tarros == "":
            sw=1
            pError = "Los 3 datos son obligatorios"

        elif int(edad) <= 0:
            sw=1
            pError = "Debe ingresar una edad válida"
        elif int(tarros) <= 0:
            sw=1
            pError = "Debe ingresar al menos un tarro"

        #reglas de negocio
        if sw == 0:
            pTotal = 9000 * int(tarros)
            if int(edad) >= 18 and int(edad) <= 30:
                pDescuento = pTotal * 0.15
            elif int(edad) > 30:
                pDescuento = pTotal * 0.25
            else:
                pDescuento = 0

            pAPagar = pTotal - pDescuento

        return render_template("ejercicioUno.html",cliente=nombre, total = pTotal, descuento = pDescuento, aPagar = pAPagar, error= pError )

    return render_template("ejercicioUno.html")

@app.route('/ejercicioDos', methods = ["GET","POST"])
def ejercicioDos():
    if request.method == "POST":
        sw=0
        #lectura campos de texto
        nombre = request.form["tNombre"].strip()
        passw = request.form["tPass"]


        pConclusion = ""
        #validaciones
        if nombre == "" or passw == "" :
            sw=1
            pConclusion = "Los datos son obligatorios"

        #reglas de negocio
        if sw ==0:
            if nombre.lower() == "juan" and passw == "admin":
                pConclusion = "Bienvenido administrador " + nombre.lower()
            elif nombre.lower() == "pepe" and passw == "user":
                pConclusion = "Bienvenido usuario " + nombre.lower()
            else:
                pConclusion = "Usuario o contraseña incorrectos"

        return render_template("ejercicioDos.html", conclusion=pConclusion)


    return render_template("ejercicioDos.html")

if __name__ == '__main__':
    app.run()