from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, DateField
from wtforms.validators import DataRequired
from wtforms import (
    StringField, SelectField, DateField,
    IntegerField, TextAreaField, SubmitField
)
from wtforms.validators import DataRequired, Optional

class HistoricoForm(FlaskForm):
    funcionario = StringField("Funcionário")
    data_inicio = DateField("Data início")
    data_fim = DateField("Data fim")
    submit = SubmitField("Filtrar")


class FuncionarioForm(FlaskForm):
    nome         = StringField("Nome", validators=[DataRequired()])
    setor        = StringField("Setor", validators=[DataRequired()])
    departamento = StringField("Departamento", validators=[Optional()])
    genero       = SelectField(
        "Gênero",
        choices=[
            ('', 'Não especificado'),
            ('masculino', 'Masculino'),
            ('feminino', 'Feminino'),
            ('outro', 'Outro')
        ],
        validators=[Optional()]
    )
    submit = SubmitField("Salvar")


class PecaForm(FlaskForm):
    tipo     = StringField("Tipo", validators=[DataRequired()])
    modelo   = StringField("Modelo", validators=[Optional()])
    tamanho  = StringField("Tamanho", validators=[Optional()])
    genero   = SelectField(
        "Gênero",
        choices=[
            ('', 'Não especificado'),
            ('masculino', 'Masculino'),
            ('feminino', 'Feminino'),
            ('unissex', 'Unissex')
        ],
        validators=[Optional()]
    )
    categoria = StringField("Categoria", validators=[Optional()])
    submit    = SubmitField("Salvar")


class MovimentacaoForm(FlaskForm):
    funcionario_id  = SelectField("Funcionário", coerce=int, validators=[DataRequired()])
    peca_id         = SelectField("Peça", coerce=int, validators=[DataRequired()])
    tipo_aquisicao  = SelectField(
        "Tipo de Aquisição",
        choices=[("Ganho", "Ganho"), ("Compra", "Compra")],
        validators=[DataRequired()]
    )
    quantidade = IntegerField("Quantidade", validators=[DataRequired()])
    observacao = TextAreaField("Observação", validators=[Optional()])
    submit     = SubmitField("Salvar")


class MovimentoFiltroForm(FlaskForm):
    funcionario_id = SelectField("Funcionário", coerce=int, validators=[Optional()])
    tipo           = SelectField(
        "Tipo",
        choices=[('', 'Todos'), ('ENTREGA', 'Entrega'), ('DEVOLUCAO', 'Devolução')],
        validators=[Optional()]
    )
    data_inicial = DateField("De", validators=[Optional()])
    data_final   = DateField("Até", validators=[Optional()])
    filtrar      = SubmitField("Filtrar")
    exportar     = SubmitField("Exportar CSV")
