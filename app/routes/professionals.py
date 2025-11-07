from flask import Blueprint, request, jsonify
from app import db
from app.schemas.professional_schema import professional_schema, professionals_schema
from flask_jwt_extended import jwt_required

professionals_bp = Blueprint('professionals', __name__)

@professionals_bp.route('/', methods=['GET'])
@jwt_required()
def get_professionals():
    from app.models.professional import Professional
    
    professionals = Professional.query.all()
    return professionals_schema.jsonify(professionals)

@professionals_bp.route('/<professional_id>', methods=['GET'])
@jwt_required()
def get_professional(professional_id):
    from app.models.professional import Professional
    
    professional = Professional.query.get_or_404(professional_id)
    return professional_schema.jsonify(professional)

@professionals_bp.route('/', methods=['POST'])
@jwt_required()
def create_professional():
    from app.models.professional import Professional
    
    data = request.get_json()
    professional = Professional(**data)
    db.session.add(professional)
    db.session.commit()
    return professional_schema.jsonify(professional), 201

@professionals_bp.route('/<professional_id>', methods=['PUT'])
@jwt_required()
def update_professional(professional_id):
    from app.models.professional import Professional
    
    professional = Professional.query.get_or_404(professional_id)
    data = request.get_json()
    
    for key, value in data.items():
        setattr(professional, key, value)
    
    db.session.commit()
    return professional_schema.jsonify(professional)

@professionals_bp.route('/<professional_id>', methods=['DELETE'])
@jwt_required()
def delete_professional(professional_id):
    from app.models.professional import Professional
    
    professional = Professional.query.get_or_404(professional_id)
    db.session.delete(professional)
    db.session.commit()
    return jsonify({"message": "Professional deleted"})