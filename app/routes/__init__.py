from .auth import bp_auth
from .main import bp_main
from .admin import bp_admin
from .funcionarios import bp_funcionarios
from .historico import bp_historico
from .movimentacoes import bp_movimentacoes
from .pecas import bp_pecas

def init_app(app):
    app.register_blueprint(bp_auth, url_prefix="/auth")
    app.register_blueprint(bp_main, url_prefix="/")
    app.register_blueprint(bp_admin, url_prefix="/admin")
    app.register_blueprint(bp_funcionarios, url_prefix="/funcionarios")
    app.register_blueprint(bp_historico, url_prefix="/historico")
    app.register_blueprint(bp_movimentacoes, url_prefix="/movimentacoes")
    app.register_blueprint(bp_pecas, url_prefix="/pecas")
