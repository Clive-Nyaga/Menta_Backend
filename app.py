from flask import Flask, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity
import os

# Create app
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///mental_health.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['JWT_SECRET_KEY'] = 'your-secret-key'
app.config['SECRET_KEY'] = 'your-flask-secret'

db = SQLAlchemy(app)
jwt = JWTManager(app)

# Define models
class User(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(__import__('uuid').uuid4()))
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(255), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False)
    created_at = db.Column(db.DateTime, default=__import__('datetime').datetime.utcnow)

class Patient(db.Model):
    __tablename__ = 'patients'
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(__import__('uuid').uuid4()))
    user_id = db.Column(db.String(36), db.ForeignKey('users.id'), nullable=False)
    age = db.Column(db.Integer)
    gender = db.Column(db.String(50))
    location = db.Column(db.String(255))
    created_at = db.Column(db.DateTime, default=__import__('datetime').datetime.utcnow)
    user = db.relationship('User', backref=db.backref('patient', uselist=False))

# Simple routes without schemas
@app.route('/auth/register', methods=['POST'])
def register():
    data = __import__('flask').request.get_json()
    user = User(
        name=data['name'],
        email=data['email'],
        password_hash=data['password'],
        role=data['role']
    )
    db.session.add(user)
    db.session.commit()
    return jsonify({
        'id': user.id,
        'name': user.name,
        'email': user.email,
        'role': user.role
    }), 201

@app.route('/auth/login', methods=['POST'])
def login():
    data = __import__('flask').request.get_json()
    user = User.query.filter_by(email=data['email']).first()
    
    if user and user.password_hash == data['password']:
        token = create_access_token(identity=user.id)
        return jsonify(access_token=token)
    
    return jsonify({"error": "Invalid credentials"}), 401

@app.route('/auth/me', methods=['GET'])
@jwt_required()
def get_me():
    user_id = get_jwt_identity()
    user = User.query.get(user_id)
    return jsonify({
        'id': user.id,
        'name': user.name,
        'email': user.email,
        'role': user.role
    })

@app.route('/')
def home():
    return jsonify({"message": "Mental Health API is running!"})

# Create tables and run app
if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        print("✅ Database tables created!")
    
    print("🚀 Server running on http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)