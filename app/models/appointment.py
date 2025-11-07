from app import db
from datetime import datetime
import uuid

class Appointment(db.Model):
    __tablename__ = 'appointments'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    patient_id = db.Column(db.String(36), db.ForeignKey('patients.id'), nullable=False)
    professional_id = db.Column(db.String(36), db.ForeignKey('professionals.id'), nullable=False)
    status = db.Column(db.String(20), default='scheduled')
    scheduled_time = db.Column(db.DateTime, nullable=False)
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Use string references
    patient = db.relationship('Patient', backref='appointments')
    professional = db.relationship('Professional', backref='appointments')