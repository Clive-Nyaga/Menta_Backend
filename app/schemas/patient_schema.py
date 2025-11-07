from app import ma
from marshmallow import fields

class PatientSchema(ma.Schema):
    id = fields.Str(dump_only=True)
    user_id = fields.Str(required=True)
    age = fields.Int()
    gender = fields.Str()
    location = fields.Str()
    created_at = fields.DateTime(dump_only=True)
    
    # Nested user data
    user = fields.Nested('UserSchema', only=('id', 'name', 'email', 'role'), dump_only=True)
    # Remove appointments to avoid circular reference
    # appointments = fields.Nested('AppointmentSchema', many=True, exclude=('patient',), dump_only=True)
    # assessments = fields.Nested('AssessmentSchema', many=True, exclude=('patient',), dump_only=True)

patient_schema = PatientSchema()
patients_schema = PatientSchema(many=True)