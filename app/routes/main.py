from flask import Blueprint, render_template
from flask_login import login_required
from app.models import Funcionario

bp_main = Blueprint('main', __name__)

@bp_main.route('/')
@login_required
def home():
    total = Funcionario.query.count()
    return render_template('home.html', total_funcionarios=total)
