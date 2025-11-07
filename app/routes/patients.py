from flask import Blueprint, request, jsonify
from app import db
from app.schemas.patient_schema import patient_schema, patients_schema
from flask_jwt_extended import jwt_required

patients_bp = Blueprint('patients', __name__)

@patients_bp.route('/', methods=['GET'])
@jwt_required()
def get_patients():
    from app.models.patient import Patient
    
    patients = Patient.query.all()
    return patients_schema.jsonify(patients)

@patients_bp.route('/<patient_id>', methods=['GET'])
@jwt_required()
def get_patient(patient_id):
    from app.models.patient import Patient
    
    patient = Patient.query.get_or_404(patient_id)
    return patient_schema.jsonify(patient)

@patients_bp.route('/', methods=['POST'])
@jwt_required()
def create_patient():
    from app.models.patient import Patient
    
    data = request.get_json()
    patient = Patient(**data)
    db.session.add(patient)
    db.session.commit()
    return patient_schema.jsonify(patient), 201

@patients_bp.route('/<patient_id>', methods=['PUT'])
@jwt_required()
def update_patient(patient_id):
    from app.models.patient import Patient
    
    patient = Patient.query.get_or_404(patient_id)
    data = request.get_json()
    
    for key, value in data.items():
        setattr(patient, key, value)
    
    db.session.commit()
    return patient_schema.jsonify(patient)

@patients_bp.route('/<patient_id>', methods=['DELETE'])
@jwt_required()
def delete_patient(patient_id):
    from app.models.patient import Patient
    
    patient = Patient.query.get_or_404(patient_id)
    db.session.delete(patient)
    db.session.commit()
    return jsonify({"message": "Patient deleted"})