from flask import Blueprint, request, jsonify
from app import db
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from app.schemas.user_schema import user_schema

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['POST'])
def register():
    from app.models.user import User
    
    data = request.get_json()
    
    # Check if user already exists
    existing_user = User.query.filter_by(email=data['email']).first()
    if existing_user:
        return jsonify({"error": "User already exists"}), 400
    
    # Create new user with hashed password
    user = User(
        name=data['name'],
        email=data['email'],
        role=data['role']
    )
    user.set_password(data['password'])  # Hash the password
    
    db.session.add(user)
    db.session.commit()
    return user_schema.jsonify(user), 201

@auth_bp.route('/login', methods=['POST'])
def login():
    from app.models.user import User
    
    data = request.get_json()
    user = User.query.filter_by(email=data['email']).first()
    
    # Check if user exists and password is correct
    if user and user.check_password(data['password']):
        token = create_access_token(identity=user.id)
        return jsonify({
            "access_token": token,
            "user": user.to_dict()
        })
    
    return jsonify({"error": "Invalid credentials"}), 401

@auth_bp.route('/me', methods=['GET'])
@jwt_required()
def get_me():
    from app.models.user import User
    
    user_id = get_jwt_identity()
    user = User.query.get(user_id)
    return user_schema.jsonify(user)

@auth_bp.route('/change-password', methods=['POST'])
@jwt_required()
def change_password():
    from app.models.user import User
    
    user_id = get_jwt_identity()
    data = request.get_json()
    
    user = User.query.get(user_id)
    
    # Verify current password
    if not user.check_password(data['current_password']):
        return jsonify({"error": "Current password is incorrect"}), 400
    
    # Set new password
    user.set_password(data['new_password'])
    db.session.commit()
    
    return jsonify({"message": "Password updated successfully"})