from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from app.config import Config

db = SQLAlchemy()

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)
    CORS(app, supports_credentials=True)
    db.init_app(app)

    from app.routes.auth import auth_bp
    from app.routes.thesis import thesis_bp
    from app.routes.evaluation import evaluation_bp
    from app.routes.system import system_bp

    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(thesis_bp, url_prefix='/api/thesis')
    app.register_blueprint(evaluation_bp, url_prefix='/api/evaluation')
    app.register_blueprint(system_bp, url_prefix='/api/system')

    return app