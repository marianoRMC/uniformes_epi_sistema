from flask import Blueprint, render_template, redirect, url_for, request, flash
from flask_login import login_required
from app.models import db, Peca

bp_pecas = Blueprint('pecas', __name__, url_prefix='/pecas')

@bp_pecas.route('/')
@login_required
def listar_pecas():
    pecas = Peca.query.all()
    return render_template('pecas/listar.html', pecas=pecas)
