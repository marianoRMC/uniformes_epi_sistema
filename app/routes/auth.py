from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user
from app.models import Usuario
from app import db

bp_auth = Blueprint('auth', __name__, url_prefix='/auth')

@bp_auth.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        senha = request.form['senha']
        usuario = Usuario.query.filter_by(email=email).first()

        if usuario and usuario.verificar_senha(senha):
            login_user(usuario)
            flash('Login realizado com sucesso!', 'success')
            # Alterado de 'main.dashboard' para 'main.home' (ou o nome real da rota inicial)
            return redirect(url_for('main.home'))
        else:
            flash('E-mail ou senha inválidos.', 'danger')

    return render_template('auth/login.html')

@bp_auth.route('/logout')
def logout():
    logout_user()
    flash('Logout realizado com sucesso.', 'info')
    return redirect(url_for('auth.login'))
