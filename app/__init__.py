from flask import Flask 
from config import Config 
from app.extensions import db,login_manager,migrate 
from app.routes.user import auth_bp


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    
    db.init_app(app)
    login_manager.init_app(app)
    migrate.init_app(app,db)
    app.register_blueprint(auth_bp)

    # with app.app_context():
    return app 
        