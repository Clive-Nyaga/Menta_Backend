from app import db
from datetime import datetime
import uuid

class Professional(db.Model):
    __tablename__ = 'professionals'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = db.Column(db.String(36), db.ForeignKey('users.id'), nullable=False)
    specialty = db.Column(db.String(100))
    bio = db.Column(db.Text)
    verified = db.Column(db.Boolean, default=False)
    location = db.Column(db.String(255))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Fixed relationship
    user = db.relationship('User', backref=db.backref('professional', uselist=False))