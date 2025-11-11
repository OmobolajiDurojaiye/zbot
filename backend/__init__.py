from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from flask_migrate import Migrate

db = SQLAlchemy()
bcrypt = Bcrypt()
jwt = JWTManager()
migrate = Migrate()

def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'super-secret'


    app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+mysqlconnector://root:@127.0.0.1/zbot'


    app.config["JWT_SECRET_KEY"] = "super-secret"


    db.init_app(app)
    bcrypt.init_app(app)
    CORS(app)
    jwt.init_app(app)
    migrate.init_app(app, db)

    from .routes import api
    app.register_blueprint(api)

    return app