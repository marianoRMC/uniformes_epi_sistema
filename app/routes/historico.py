from flask import Blueprint, render_template, request
from flask_login import login_required
from app.models import Movimentacao
from app import db
from datetime import datetime

bp_historico = Blueprint("historico", __name__)

@bp_historico.route("/historico", methods=["GET", "POST"])
@login_required
def historico():
    query = Movimentacao.query

    # Filtros
    funcionario = request.args.get("funcionario")
    data_inicio = request.args.get("data_inicio")
    data_fim = request.args.get("data_fim")

    if funcionario:
        query = query.filter(Movimentacao.funcionario.ilike(f"%{funcionario}%"))

    if data_inicio:
        try:
            inicio = datetime.strptime(data_inicio, "%Y-%m-%d")
            query = query.filter(Movimentacao.data >= inicio)
        except ValueError:
            pass

    if data_fim:
        try:
            fim = datetime.strptime(data_fim, "%Y-%m-%d")
            query = query.filter(Movimentacao.data <= fim)
        except ValueError:
            pass

    movimentacoes = query.order_by(Movimentacao.data.desc()).all()
    return render_template("historico/historico.html", movimentacoes=movimentacoes)

