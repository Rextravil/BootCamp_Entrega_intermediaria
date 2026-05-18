"""
Sistema de Gastos Pessoais
Aplicação Flask que exibe indicadores econômicos em tempo real
e permite o controle de despesas pessoais.
"""

from flask import Flask, render_template, request, redirect, url_for, flash
from indicadores_service import obter_indicadores
from gastos_service import (
    carregar_gastos,
    adicionar_gasto,
    remover_gasto,
    calcular_total,
    calcular_por_categoria,
)

app = Flask(__name__, template_folder=".")
app.secret_key = "gastos-pessoais-secret-key"

CATEGORIAS = [
    "Alimentação",
    "Transporte",
    "Saúde",
    "Educação",
    "Lazer",
    "Moradia",
    "Roupas",
    "Outros",
]


@app.route("/")
def index():
    """Página principal: busca indicadores via API e lista gastos."""
    indicadores = obter_indicadores()   # ← integração com API pública
    gastos = carregar_gastos()
    total = calcular_total(gastos)
    por_categoria = calcular_por_categoria(gastos)

    return render_template(
        "index.html",
        indicadores=indicadores,
        gastos=gastos,
        total=total,
        por_categoria=por_categoria,
        categorias=CATEGORIAS,
    )


@app.route("/adicionar", methods=["POST"])
def adicionar():
    """Recebe formulário e adiciona um novo gasto."""
    descricao = request.form.get("descricao", "").strip()
    categoria = request.form.get("categoria", "Outros").strip()
    valor_raw = request.form.get("valor", "").strip()
    data = request.form.get("data", "").strip()

    if not descricao:
        flash("Descrição não pode ser vazia.", "erro")
        return redirect(url_for("index"))

    try:
        valor = float(valor_raw.replace(",", "."))
        if valor <= 0:
            raise ValueError
    except ValueError:
        flash("Valor inválido. Use um número positivo.", "erro")
        return redirect(url_for("index"))

    if not data:
        from datetime import date
        data = str(date.today())

    adicionar_gasto(descricao, categoria, valor, data)
    flash(f'Gasto "{descricao}" adicionado!', "ok")
    return redirect(url_for("index"))


@app.route("/remover/<int:gasto_id>", methods=["POST"])
def remover(gasto_id):
    """Remove um gasto pelo ID."""
    removido = remover_gasto(gasto_id)
    if removido:
        flash("Gasto removido.", "ok")
    else:
        flash("Gasto não encontrado.", "erro")
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
