from flask import Blueprint, render_template, request, redirect, flash, url_for
from flask_login import login_required
from app.models import db, Funcionario
from app.decorators import admin_required
import pandas as pd
import os
from werkzeug.utils import secure_filename

bp_funcionarios = Blueprint('funcionarios', __name__, url_prefix='/funcionarios')

@bp_funcionarios.route('/')
@login_required
@admin_required
def listar_funcionarios():
    funcionarios = Funcionario.query.all()
    return render_template('funcionarios/listar.html', funcionarios=funcionarios)

@bp_funcionarios.route('/novo', methods=['GET', 'POST'])
@login_required
@admin_required
def novo_funcionario():
    if request.method == 'POST':
        nome = request.form['nome']
        cargo = request.form['cargo']
        matricula = request.form['matricula']
        funcionario = Funcionario(nome=nome, cargo=cargo, matricula=matricula)
        db.session.add(funcionario)
        db.session.commit()
        flash("Funcionário cadastrado com sucesso", "success")
        return redirect(url_for('funcionarios.listar_funcionarios'))
    return render_template('funcionarios/novo.html')

@bp_funcionarios.route('/importar', methods=['GET', 'POST'])
@login_required
@admin_required
def importar_funcionarios():
    if request.method == 'POST':
        arquivo = request.files['arquivo']
        if arquivo:
            filename = secure_filename(arquivo.filename)
            caminho = os.path.join('uploads', filename)
            arquivo.save(caminho)
            df = pd.read_excel(caminho)
            for _, linha in df.iterrows():
                funcionario = Funcionario(
                    nome=linha['nome'],
                    cargo=linha['cargo'],
                    matricula=linha['matricula']
                )
                db.session.add(funcionario)
            db.session.commit()
            os.remove(caminho)
            flash("Funcionários importados com sucesso", "success")
            return redirect(url_for('funcionarios.listar_funcionarios'))
    return render_template('funcionarios/importar.html')
