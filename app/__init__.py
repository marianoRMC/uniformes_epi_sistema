from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager, current_user
from datetime import datetime
import os

# extensões
db = SQLAlchemy()
migrate = Migrate()
login_manager = LoginManager()
login_manager.login_view = 'auth.login'

def create_app():
    app = Flask(__name__, static_folder="static", template_folder="templates")

    # Configuração: ambiente ou fallback
    app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'sqlite:///uniformes.db')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'chave-secreta-local')

    # inicializa extensões
    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)

    # registra blueprints (função init_app em app/routes/__init__.py)
    from app.routes import init_app as init_routes
    init_routes(app)

    # importa modelos apenas depois de inicializar (evita circular import)
    from app.models import Usuario  # assume que existe

    @login_manager.user_loader
    def load_user(user_id):
        try:
            return Usuario.query.get(int(user_id))
        except Exception:
            return None

    @app.context_processor
    def inject_globals():
        return {
            'current_year': datetime.utcnow().year,
            'usuario_logado': current_user if current_user.is_authenticated else None,
            'is_admin': getattr(current_user, 'is_admin', False),
            'versao_app': '1.0.0'
        }

    return app     