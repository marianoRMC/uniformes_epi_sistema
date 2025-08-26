from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from functools import wraps
from app import db
from app.models import Funcionario
import openpyxl

bp_funcionarios = Blueprint('funcionarios', __name__)

# Middleware para restringir a admins
def admin_required(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        if not getattr(current_user, 'is_admin', False):
            flash("Acesso restrito ao administrador", "warning")
            return redirect(url_for("main.home"))
        return f(*args, **kwargs)
    return wrapper

# Listar funcionários
@bp_funcionarios.route('/listar')
@login_required
def listar_funcionarios():
    funcionarios = Funcionario.query.all()
    return render_template('funcionarios/listar.html', funcionarios=funcionarios)

# Adicionar / novo funcionário (endpoint usado no template)
@bp_funcionarios.route('/novo', methods=['GET', 'POST'])
@login_required
@admin_required
def adicionar_funcionario():
    if request.method == 'POST':
        nome = request.form.get('nome')
        cargo = request.form.get('cargo')
        matricula = request.form.get('matricula')

        if not nome or not cargo or not matricula:
            flash("Preencha todos os campos.", "danger")
            return redirect(request.url)

        novo = Funcionario(nome=nome, cargo=cargo, matricula=matricula)
        db.session.add(novo)
        db.session.commit()
        flash("Funcionário cadastrado com sucesso!", "success")
        return redirect(url_for('funcionarios.listar_funcionarios'))

    return render_template('funcionarios/novo.html')

# Importar via Excel
@bp_funcionarios.route('/importar', methods=['GET', 'POST'])
@login_required
@admin_required
def importar_funcionarios():
    if request.method == 'POST':
        arquivo = request.files.get('arquivo')

        if not arquivo or not arquivo.filename.endswith('.xlsx'):
            flash("Envie um arquivo .xlsx válido.", "warning")
            return redirect(request.url)

        try:
            wb = openpyxl.load_workbook(arquivo)
            ws = wb.active

            for row in ws.iter_rows(min_row=2, values_only=True):
                if not row[0] or not row[1] or not row[2]:
                    continue
                nome, cargo, matricula = row
                funcionario = Funcionario(nome=nome, cargo=cargo, matricula=matricula)
                db.session.add(funcionario)

            db.session.commit()
            flash("Funcionários importados com sucesso!", "success")
        except Exception as e:
            flash(f"Erro ao processar o arquivo: {str(e)}", "danger")

        return redirect(url_for('funcionarios.listar_funcionarios'))

    return render_template('funcionarios/importar.html')
