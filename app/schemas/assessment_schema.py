from flask_marshmallow import Marshmallow
from marshmallow import fields
from datetime import datetime

ma = Marshmallow()

class AssessmentSchema(ma.Schema):
    id = fields.Str(dump_only=True)
    patient_id = fields.Str(required=True)
    score = fields.Float()
    answers = fields.Dict()
    created_at = fields.DateTime(dump_only=True)
    
    # Nested patient data
    patient = fields.Nested('PatientSchema', only=('id', 'user', 'age', 'gender'), dump_only=True)

assessment_schema = AssessmentSchema()
assessments_schema = AssessmentSchema(many=True)