from flask import Flask, render_template, request

app = Flask(__name__)


def calculadora():
    expresion = request.form.get("expresion", "")
    accion = request.form.get("accion", "")

    if request.method == "POST":
        if accion == "C":
            expresion = ""
        elif accion == "=":
            if expresion != "":
                try:
                    expresion = str(eval(expresion.replace("%", "/100")))
                except Exception:
                    expresion = "Error"
        else:
            expresion = expresion + accion

    return render_template("index.html", expresion=expresion)


app.add_url_rule("/", "inicio", calculadora, methods=["GET", "POST"])

if __name__ == "__main__":
    app.run(debug=True)