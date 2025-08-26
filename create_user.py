# create_user.py
from app import create_app, db
from app.models import Usuario
from werkzeug.security import generate_password_hash

app = create_app()
app.app_context().push()

nome = input("Nome: ")
email = input("Email: ")
senha = input("Senha: ")
is_admin = input("É admin? (s/n): ").lower() == 's'

usuario = Usuario(
    nome=nome,
    email=email,
    senha=generate_password_hash(senha),
    is_admin=is_admin
)

db.session.add(usuario)
db.session.commit()
print(f"Usuário '{nome}' criado com sucesso.")
