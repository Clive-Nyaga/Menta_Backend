from app import db
from datetime import datetime
import uuid

class Patient(db.Model):
    __tablename__ = 'patients'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = db.Column(db.String(36), db.ForeignKey('users.id'), nullable=False)
    
    # Personal Information
    first_name = db.Column(db.String(100), nullable=False)
    last_name = db.Column(db.String(100), nullable=False)
    phone = db.Column(db.String(20))
    date_of_birth = db.Column(db.Date)
    
    # Address Information (Kenyan format)
    address = db.Column(db.String(255))
    city = db.Column(db.String(100))
    county = db.Column(db.String(100))
    
    # Emergency Contact
    emergency_contact = db.Column(db.String(100))
    emergency_phone = db.Column(db.String(20))
    
    # Insurance and Health
    insurance = db.Column(db.String(100))
    concerns = db.Column(db.Text)
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Use string reference to avoid circular imports
    user = db.relationship('User', backref=db.backref('patient', uselist=False))
    
    def to_dict(self):
        """Convert patient object to dictionary."""
        return {
            'id': self.id,
            'user_id': self.user_id,
            'first_name': self.first_name,
            'last_name': self.last_name,
            'phone': self.phone,
            'date_of_birth': self.date_of_birth.isoformat() if self.date_of_birth else None,
            'address': self.address,
            'city': self.city,
            'county': self.county,
            'emergency_contact': self.emergency_contact,
            'emergency_phone': self.emergency_phone,
            'insurance': self.insurance,
            'concerns': self.concerns,
            'created_at': self.created_at.isoformat()
        }