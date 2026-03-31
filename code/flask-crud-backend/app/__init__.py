from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_cors import CORS
from app.config import Config

db = SQLAlchemy()
migrate = Migrate()

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)
    migrate.init_app(app, db, render_as_batch=True)
    CORS(app, resources={r"/*": {"origins": "*"}})


    from app.routes import main as main_blueprint
    app.register_blueprint(main_blueprint)

    return app


from app import models

