from flask import Blueprint, request, jsonify
from app import db
from app.schemas.user_schema import user_schema, users_schema
from flask_jwt_extended import jwt_required

users_bp = Blueprint('users', __name__)

@users_bp.route('/', methods=['GET'])
@jwt_required()
def get_users():
    from app.models.user import User
    
    users = User.query.all()
    return users_schema.jsonify(users)

@users_bp.route('/<user_id>', methods=['GET'])
@jwt_required()
def get_user(user_id):
    from app.models.user import User
    
    user = User.query.get_or_404(user_id)
    return user_schema.jsonify(user)

@users_bp.route('/<user_id>', methods=['PUT'])
@jwt_required()
def update_user(user_id):
    from app.models.user import User
    
    user = User.query.get_or_404(user_id)
    data = request.get_json()
    
    for key, value in data.items():
        setattr(user, key, value)
    
    db.session.commit()
    return user_schema.jsonify(user)

@users_bp.route('/<user_id>', methods=['DELETE'])
@jwt_required()
def delete_user(user_id):
    from app.models.user import User
    
    user = User.query.get_or_404(user_id)
    db.session.delete(user)
    db.session.commit()
    return jsonify({"message": "User deleted"})