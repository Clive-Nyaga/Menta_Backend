# Import schemas without causing circular imports
def init_schemas():
    from .appointment_schema import appointment_schema, appointments_schema
    from .user_schema import user_schema
    from .patient_schema import patient_schema, patients_schema
    from .professional_schema import professional_schema, professionals_schema
    from .assessment_schema import assessment_schema, assessments_schema
    from .message_schema import message_schema, messages_schema
    
    return {
        'user_schema': user_schema,
        'patient_schema': patient_schema,
        'patients_schema': patients_schema,
        'professional_schema': professional_schema,
        'professionals_schema': professionals_schema,
        'appointment_schema': appointment_schema,
        'appointments_schema': appointments_schema,
        'assessment_schema': assessment_schema,
        'assessments_schema': assessments_schema,
        'message_schema': message_schema,
        'messages_schema': messages_schema
    }

schemas = init_schemas()