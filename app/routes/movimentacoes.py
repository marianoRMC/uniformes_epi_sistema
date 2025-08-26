from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required
from app.models import db, Movimentacao

bp_movimentacoes = Blueprint('movimentacoes', __name__, url_prefix='/movimentacoes')

@bp_movimentacoes.route('/')
@login_required
def listar_movimentacoes():
    movimentacoes = Movimentacao.query.all()
    return render_template('movimentacoes/listar.html', movimentacoes=movimentacoes)
