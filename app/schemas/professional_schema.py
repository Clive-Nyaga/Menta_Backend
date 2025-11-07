from app import ma
from marshmallow import fields

class ProfessionalSchema(ma.Schema):
    id = fields.Str(dump_only=True)
    user_id = fields.Str(required=True)
    specialty = fields.Str()
    bio = fields.Str()
    verified = fields.Boolean()
    location = fields.Str()
    created_at = fields.DateTime(dump_only=True)
    
    # Nested user data
    user = fields.Nested('UserSchema', only=('id', 'name', 'email', 'role'), dump_only=True)
    # Remove appointments to avoid circular reference
    # appointments = fields.Nested('AppointmentSchema', many=True, exclude=('professional',), dump_only=True)

professional_schema = ProfessionalSchema()
professionals_schema = ProfessionalSchema(many=True)