from app import db
from flask_login import UserMixin
from datetime import datetime
import enum
from werkzeug.security import generate_password_hash, check_password_hash

class TipoMovimentacao(enum.Enum):
    ENTREGA   = "entrega"
    DEVOLUCAO = "devolucao"

class Funcionario(db.Model):
    __tablename__ = 'funcionarios'

    id            = db.Column(db.Integer, primary_key=True)
    nome          = db.Column(db.String(100), nullable=False)
    cargo         = db.Column(db.String(50))
    movimentacoes = db.relationship("Movimentacao", backref="funcionario", lazy=True)

class Usuario(UserMixin, db.Model):
    __tablename__ = 'usuarios'

    id         = db.Column(db.Integer, primary_key=True)
    nome       = db.Column(db.String(100))
    email      = db.Column(db.String(100), unique=True)
    senha_hash = db.Column(db.String(128), nullable=False)
    is_admin   = db.Column(db.Boolean, default=False)

    def set_senha(self, senha):
        self.senha_hash = generate_password_hash(senha)

    def verificar_senha(self, senha):
        return check_password_hash(self.senha_hash, senha)

class Peca(db.Model):
    __tablename__ = 'pecas'

    id            = db.Column(db.Integer, primary_key=True)
    nome          = db.Column(db.String(100), nullable=False)
    tipo          = db.Column(db.String(50))
    modelo        = db.Column(db.String(50))
    tamanho       = db.Column(db.String(10))
    genero        = db.Column(db.String(20))
    categoria     = db.Column(db.String(50))
    movimentacoes = db.relationship("Movimentacao", backref="peca", lazy=True)

class Movimentacao(db.Model):
    __tablename__ = 'movimentacoes'

    id              = db.Column(db.Integer, primary_key=True)
    funcionario_id  = db.Column(db.Integer, db.ForeignKey("funcionarios.id"), nullable=False)
    peca_id         = db.Column(db.Integer, db.ForeignKey("pecas.id"), nullable=False)
    data            = db.Column(db.DateTime, default=datetime.utcnow)
    quantidade      = db.Column(db.Integer, nullable=False)
    tipo            = db.Column(db.String(10), nullable=False)
    devolvido       = db.Column(db.Boolean, default=False)
    data_devolucao  = db.Column(db.DateTime, nullable=True)

    def tipo_label(self):
        return "Entrega" if self.tipo == "entrega" else "Devolução"

class Historico(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuarios.id'), nullable=False)
    acao = db.Column(db.String(255), nullable=False)
    data = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<Historico {self.id} - {self.acao}>'
