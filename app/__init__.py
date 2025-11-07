from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_marshmallow import Marshmallow
from flask_jwt_extended import JWTManager
from flask_migrate import Migrate
from flask_cors import CORS

# Initialize extensions
db = SQLAlchemy()
ma = Marshmallow()
jwt = JWTManager()
migrate = Migrate()

def create_app():
    app = Flask(__name__)
    app.config.from_object('config.Config')
    
    # Initialize extensions with the app
    db.init_app(app)
    ma.init_app(app)
    jwt.init_app(app)
    migrate.init_app(app, db)

    CORS(app, origins=["http://localhost:5173", "http://127.0.0.1:5173"])
    
    # Import and register blueprints FIRST (before models)
    from app.routes.auth import auth_bp
    from app.routes.users import users_bp
    from app.routes.patients import patients_bp
    from app.routes.professionals import professionals_bp
    from app.routes.appointments import appointments_bp
    from app.routes.assessments import assessments_bp
    from app.routes.messages import messages_bp
    
    app.register_blueprint(auth_bp, url_prefix='/auth')
    app.register_blueprint(users_bp, url_prefix='/users')
    app.register_blueprint(patients_bp, url_prefix='/patients')
    app.register_blueprint(professionals_bp, url_prefix='/professionals')
    app.register_blueprint(appointments_bp, url_prefix='/appointments')
    app.register_blueprint(assessments_bp, url_prefix='/assessments')
    app.register_blueprint(messages_bp, url_prefix='/messages')
    
    return app