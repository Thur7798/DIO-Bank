from flask import Flask, request, url_for

app = Flask(__name__)

@app.route("/<usuario>/<int:idade>")
def hello_world(usuario, idade):
    return {
        'nome': usuario,
        'idade': idade
    }

@app.route("/bemvindo")
def bem_vindo():
    return {
        "message": "Olá mundo"
    }

@app.route("/about", methods=["GET", "POST"])
def about():
    if request.method == "POST":
        return "<p>Você enviou um POST para a página About!</p>"
    else:
        return "<p>Você acessou a página About via GET!</p>"

with app.test_request_context():
    print(url_for('hello_world', usuario='João', idade=30))
    print(url_for('bem_vindo'))
    print(url_for('about'))