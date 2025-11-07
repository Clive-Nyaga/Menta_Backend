from flask import Blueprint, request, jsonify
from app import db
from app.schemas.assessment_schema import assessment_schema, assessments_schema
from flask_jwt_extended import jwt_required

assessments_bp = Blueprint('assessments', __name__)

@assessments_bp.route('/', methods=['GET'])
@jwt_required()
def get_assessments():
    from app.models.assessment import Assessment
    
    assessments = Assessment.query.all()
    return assessments_schema.jsonify(assessments)

@assessments_bp.route('/<assessment_id>', methods=['GET'])
@jwt_required()
def get_assessment(assessment_id):
    from app.models.assessment import Assessment
    
    assessment = Assessment.query.get_or_404(assessment_id)
    return assessment_schema.jsonify(assessment)

@assessments_bp.route('/', methods=['POST'])
@jwt_required()
def create_assessment():
    from app.models.assessment import Assessment
    
    data = request.get_json()
    assessment = Assessment(**data)
    db.session.add(assessment)
    db.session.commit()
    return assessment_schema.jsonify(assessment), 201

@assessments_bp.route('/<assessment_id>', methods=['PUT'])
@jwt_required()
def update_assessment(assessment_id):
    from app.models.assessment import Assessment
    
    assessment = Assessment.query.get_or_404(assessment_id)
    data = request.get_json()
    
    for key, value in data.items():
        setattr(assessment, key, value)
    
    db.session.commit()
    return assessment_schema.jsonify(assessment)

@assessments_bp.route('/<assessment_id>', methods=['DELETE'])
@jwt_required()
def delete_assessment(assessment_id):
    from app.models.assessment import Assessment
    
    assessment = Assessment.query.get_or_404(assessment_id)
    db.session.delete(assessment)
    db.session.commit()
    return jsonify({"message": "Assessment deleted"})