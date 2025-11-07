from app import db
from datetime import datetime
import uuid

class Assessment(db.Model):
    __tablename__ = 'assessments'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    patient_id = db.Column(db.String(36), db.ForeignKey('patients.id'), nullable=False)
    score = db.Column(db.Float)
    answers = db.Column(db.JSON)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Use string reference
    patient = db.relationship('Patient', backref='assessments')