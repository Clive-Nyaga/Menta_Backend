from flask import Blueprint, request, jsonify
from app import db
from app.schemas.appointment_schema import appointment_schema, appointments_schema
from flask_jwt_extended import jwt_required
from marshmallow import ValidationError
from datetime import datetime

appointments_bp = Blueprint('appointments', __name__)

@appointments_bp.route('/', methods=['GET'])
@jwt_required()
def get_appointments():
    from app.models.appointment import Appointment
    
    appointments = Appointment.query.all()
    return appointments_schema.jsonify(appointments)

@appointments_bp.route('/<appointment_id>', methods=['GET'])
@jwt_required()
def get_appointment(appointment_id):
    from app.models.appointment import Appointment
    
    appointment = Appointment.query.get_or_404(appointment_id)
    return appointment_schema.jsonify(appointment)

@appointments_bp.route('/', methods=['POST'])
@jwt_required()
def create_appointment():
    try:
        data = request.get_json()
        
        # Convert scheduled_time string to datetime object
        if 'scheduled_time' in data and isinstance(data['scheduled_time'], str):
            try:
                # Parse ISO format string to datetime
                data['scheduled_time'] = datetime.fromisoformat(data['scheduled_time'].replace('Z', '+00:00'))
            except (ValueError, AttributeError):
                return jsonify({'error': 'Invalid scheduled_time format. Use ISO format (e.g., 2024-11-20T14:30:00)'}), 400
        
        # Create appointment using the model directly (not schema.load)
        from app.models.appointment import Appointment
        appointment = Appointment(
            patient_id=data['patient_id'],
            professional_id=data['professional_id'],
            scheduled_time=data['scheduled_time'],
            notes=data.get('notes', ''),
            status=data.get('status', 'scheduled')
        )
        
        db.session.add(appointment)
        db.session.commit()
        
        return appointment_schema.jsonify(appointment), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@appointments_bp.route('/<appointment_id>', methods=['PUT'])
@jwt_required()
def update_appointment(appointment_id):
    from app.models.appointment import Appointment
    
    appointment = Appointment.query.get_or_404(appointment_id)
    data = request.get_json()
    
    # Convert scheduled_time if provided as string
    if 'scheduled_time' in data and isinstance(data['scheduled_time'], str):
        try:
            data['scheduled_time'] = datetime.fromisoformat(data['scheduled_time'].replace('Z', '+00:00'))
        except (ValueError, AttributeError):
            return jsonify({'error': 'Invalid scheduled_time format'}), 400
    
    for key, value in data.items():
        setattr(appointment, key, value)
    
    db.session.commit()
    return appointment_schema.jsonify(appointment)

@appointments_bp.route('/<appointment_id>', methods=['DELETE'])
@jwt_required()
def delete_appointment(appointment_id):
    from app.models.appointment import Appointment
    
    appointment = Appointment.query.get_or_404(appointment_id)
    db.session.delete(appointment)
    db.session.commit()
    return jsonify({"message": "Appointment deleted"})