# init_db.py
from app import create_app, db
from app.models import Usuario
from werkzeug.security import generate_password_hash

# Configura o app
app = create_app()

with app.app_context():
    print("⚠️  Apagando e recriando o banco de dados...")
    db.drop_all()
    db.create_all()
    print("✅ Banco de dados recriado com sucesso!")

    # Dados do admin padrão
    nome_admin = "RH@mariano"
    email_admin = "rh@rmcmariano.com"
    senha_admin = "@RHsimplicio2520"
    is_admin = True

    # Cria usuário admin
    if not Usuario.query.filter_by(email=email_admin).first():
        admin_user = Usuario(
            nome=nome_admin,
            email=email_admin,
            senha=generate_password_hash(senha_admin),
            is_admin=is_admin
        )
        db.session.add(admin_user)
        db.session.commit()
        print(f"✅ Usuário admin '{email_admin}' criado com sucesso!")
    else:
        print("ℹ️ Usuário admin já existe.")
