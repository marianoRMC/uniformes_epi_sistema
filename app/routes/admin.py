from flask import Blueprint, render_template, redirect, url_for, request, flash
from flask_login import login_required, current_user
from app.models import Usuario
from app import db
from werkzeug.security import generate_password_hash

bp_admin = Blueprint('admin', __name__, url_prefix='/admin')

@bp_admin.route('/usuarios')
@login_required
def listar_usuarios():
    if not current_user.is_admin:
        flash('Acesso negado.', 'danger')
        return redirect(url_for('auth.login'))

    usuarios = Usuario.query.all()
    return render_template('admin/usuarios.html', usuarios=usuarios)

@bp_admin.route('/usuarios/criar', methods=['GET', 'POST'])
@login_required
def criar_usuario():
    if not current_user.is_admin:
        flash('Acesso negado.', 'danger')
        return redirect(url_for('auth.login'))

    if request.method == 'POST':
        nome = request.form['nome']
        email = request.form['email']
        senha = generate_password_hash(request.form['senha'])
        is_admin = 'is_admin' in request.form

        novo_usuario = Usuario(nome=nome, email=email, senha=senha, is_admin=is_admin)
        db.session.add(novo_usuario)
        db.session.commit()
        flash('Usuário criado com sucesso!', 'success')
        return redirect(url_for('admin.listar_usuarios'))

    return render_template('admin/criar_usuario.html')
