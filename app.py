from flask import Flask, render_template, request, redirect, session
from model.cadastro import cadastrar_requisitos
from model.requisitos import resgatar_req, deletar_req, status

app = Flask(__name__)

app.secret_key = "Megamats"

@app.route("/")

def pagina_index():
    return render_template("index.html")

@app.route("/requisitos")

def pagina_requisitos():
    req = resgatar_req()
    session.clear()
    return render_template("requisitos.html", req = req)

@app.route("/requisitos/post", methods=["POST"])
def pagina_cadastrar():
    req = resgatar_req()
    desc = request.form.get("desc")
    nivel = request.form.get("nivel")
    valor = request.form.get("valor")
    if cadastrar_requisitos(desc, nivel, valor):
        return redirect("/requisitos")
    else:
        return render_template("requisitos.html", req = req)
    
@app.route("/requisitos/delete/<cod>")

def api_deletar_musica(cod):
    if deletar_req(cod):
        return redirect("/requisitos")
    else:
        return "erro"
    
@app.route("/requisitos/alterar/<cod>/<situacao>")

def api_alterar_status(cod, situacao):
    if status(cod, situacao):
        return redirect("/requisitos")
    else:
        return "erro"
    
app.run(debug=True)
