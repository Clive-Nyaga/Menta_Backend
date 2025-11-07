from app import create_app, db
from app.models import User, Patient, Professional, Appointment, Assessment, Message

app = create_app()

@app.shell_context_processor
def make_shell_context():
    """Make database models available in Flask shell"""
    return {
        'db': db,
        'User': User,
        'Patient': Patient,
        'Professional': Professional,
        'Appointment': Appointment,
        'Assessment': Assessment,
        'Message': Message
    }

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

# from app import create_app

# app = create_app()

# if __name__ == '__main__':
#     app.run(debug=True)