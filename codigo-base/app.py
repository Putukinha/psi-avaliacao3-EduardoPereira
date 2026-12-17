from flask import Flask, render_template, request

from dados import oficinas
from processamento import validar_grupo, filtrar_oficinas
# 3. Importe aqui as duas funções de processamento.py.

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def consultar():
    if request.method == "GET":
        return render_template("oficinas.html")

    texto = request.form.get("pessoas", "")

    tamanho, erro = validar_grupo(texto)

    if erro:
        return render_template(
            "oficinas.html",
            resultado=None,
            erro=erro
        )

    Oficinas = filtrar_oficinas(oficinas, tamanho)

    return render_template(
        "oficinas.html",
        resultado=resultado,
        erro=None
    )
    # 3. Substitua a resposta provisória abaixo pela integração da consulta.
    # O template oficinas.html espera as variáveis resultado e erro.
if __name__ == "__main__":
    app.run()
