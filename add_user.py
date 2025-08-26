from app import db, create_app
from app.models import Usuario

app = create_app()

with app.app_context():
    nome = input("Nome do usuário: ").strip()
    email = input("E-mail: ").strip().lower()
    senha = input("Senha: ").strip()
    is_admin = input("É admin? (s/n): ").strip().lower() == 's'

    if Usuario.query.filter_by(email=email).first():
        print("❌ Já existe um usuário com esse e-mail.")
    else:
        novo_usuario = Usuario(
            nome=nome,
            email=email,
            is_admin=is_admin
        )
        novo_usuario.set_senha(senha)

        db.session.add(novo_usuario)
        db.session.commit()
        print("✅ Usuário criado com sucesso!")
