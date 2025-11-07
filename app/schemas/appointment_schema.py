from app import ma
from marshmallow import fields

class AppointmentSchema(ma.Schema):
    id = fields.Str(dump_only=True)
    patient_id = fields.Str(required=True)
    professional_id = fields.Str(required=True)
    status = fields.Str()
    scheduled_time = fields.DateTime(required=True)
    notes = fields.Str()
    created_at = fields.DateTime(dump_only=True)

appointment_schema = AppointmentSchema()
appointments_schema = AppointmentSchema(many=True)