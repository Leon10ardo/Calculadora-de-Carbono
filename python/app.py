from flask import Flask, render_template, request
import os, sys

# Garante que o Flask encontre o Aps.py dentro da pasta python
sys.path.append(os.path.dirname(__file__))
import Aps

# Caminhos absolutos das pastas HTML e CSS
base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
templates_dir = os.path.join(base_dir, "HTML")
static_dir = os.path.join(base_dir, "CSS")

# Cria o app Flask apontando para as pastas corretas
app = Flask(__name__, template_folder=templates_dir, static_folder=static_dir, static_url_path="/CSS")


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        try:
            distancia = float(request.form.get("distancia", 0))
            transporte = request.form.get("transporte")
            combustivel = request.form.get("combustivel")
            kwh = float(request.form.get("kwh", 0))
            botijoes = float(request.form.get("botijoes", 0))
            lixo = float(request.form.get("lixo", 0))
            projeto = request.form.get("projeto")

            emissao_transporte = Aps.calcular_transporte(transporte, distancia, combustivel)
            emissao_energia = Aps.calcular_energia(kwh)
            emissao_gas = Aps.calcular_gas(botijoes)
            emissao_residuos = Aps.calcular_residuos(lixo)

            emissao_total = emissao_transporte + emissao_energia + emissao_gas + emissao_residuos
            preco = Aps.preco_credito(projeto)

            ton, creditos, custo = Aps.calcular_creditos(emissao_total, preco)

            return render_template(
                "index.html",
                resultado=True,
                emissao=emissao_total,
                ton=ton,
                creditos=creditos,
                custo=custo
            )
        except Exception as e:
            return render_template("index.html", resultado=False, erro=str(e))

    return render_template("index.html", resultado=False)

if __name__ == "__main__":
    app.run(debug=True)
