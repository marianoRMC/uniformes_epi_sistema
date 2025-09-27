from flask_wtf import FlaskForm
from wtforms import StringField, SelectField, DateField, IntegerField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Optional


class HistoricoForm(FlaskForm):
    funcionario = StringField("Funcionário", validators=[Optional()])
    data_inicio = DateField("Data início", validators=[Optional()])
    data_fim = DateField("Data fim", validators=[Optional()])
    submit = SubmitField("Filtrar")


class FuncionarioForm(FlaskForm):
    nome = StringField("Nome", validators=[DataRequired()])
    cargo = StringField("Cargo", validators=[Optional()])
    submit = SubmitField("Salvar")


class PecaForm(FlaskForm):
    nome = StringField("Nome", validators=[DataRequired()])
    tipo = StringField("Tipo", validators=[Optional()])
    modelo = StringField("Modelo", validators=[Optional()])
    tamanho = StringField("Tamanho", validators=[Optional()])
    genero = SelectField(
        "Gênero",
        choices=[
            ("", "Não especificado"),
            ("masculino", "Masculino"),
            ("feminino", "Feminino"),
            ("unissex", "Unissex"),
        ],
        validators=[Optional()],
    )
    categoria = StringField("Categoria", validators=[Optional()])
    submit = SubmitField("Salvar")


class MovimentacaoForm(FlaskForm):
    funcionario_id = SelectField("Funcionário", coerce=int, validators=[DataRequired()])
    peca_id = SelectField("Peça", coerce=int, validators=[DataRequired()])
    tipo = SelectField(
        "Tipo",
        choices=[("entrega", "Entrega"), ("devolucao", "Devolução")],
        validators=[DataRequired()],
    )
    quantidade = IntegerField("Quantidade", validators=[DataRequired()])
    observacao = TextAreaField("Observação", validators=[Optional()])
    submit = SubmitField("Salvar")


class MovimentoFiltroForm(FlaskForm):
    funcionario_id = SelectField("Funcionário", coerce=int, validators=[Optional()])
    tipo = SelectField(
        "Tipo",
        choices=[("", "Todos"), ("entrega", "Entrega"), ("devolucao", "Devolução")],
        validators=[Optional()],
    )
    data_inicial = DateField("De", validators=[Optional()])
    data_final = DateField("Até", validators=[Optional()])
    filtrar = SubmitField("Filtrar")
    exportar = SubmitField("Exportar CSV")
