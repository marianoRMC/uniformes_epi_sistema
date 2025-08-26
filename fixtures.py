from app import create_app, db
from app.models import Funcionario, Peca

app = create_app()

with app.app_context():
    db.drop_all()
    db.create_all()

    funcionarios = [
        Funcionario(nome="João da Silva", setor="Vendas", departamento="Loja", genero="masculino"),
        Funcionario(nome="Maria Oliveira", setor="RH", departamento="Escritório", genero="feminino")
    ]

    pecas = [
        Peca(tipo="Camisa", modelo="Multimarcas", tamanho="M", genero="masculino", categoria="Uniforme", quantidade=20),
        Peca(tipo="Calça", modelo="Skin", tamanho="G", genero="feminino", categoria="Uniforme", quantidade=10),
        Peca(tipo="Bota", modelo="Segurança", tamanho="40", genero="unissex", categoria="EPI", quantidade=5)
    ]

    db.session.add_all(funcionarios + pecas)
    db.session.commit()
    print("Dados de exemplo inseridos com sucesso.")