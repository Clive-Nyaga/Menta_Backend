from flask_marshmallow import Marshmallow
from marshmallow import fields
from datetime import datetime

ma = Marshmallow()

class MessageSchema(ma.Schema):
    id = fields.Str(dump_only=True)
    sender_id = fields.Str(required=True)
    receiver_id = fields.Str(required=True)
    message_text = fields.Str(required=True)
    read_status = fields.Boolean(dump_only=True)
    created_at = fields.DateTime(dump_only=True)
    
    # Nested user data
    sender = fields.Nested('UserSchema', only=('id', 'name', 'email', 'role'), dump_only=True)
    receiver = fields.Nested('UserSchema', only=('id', 'name', 'email', 'role'), dump_only=True)

message_schema = MessageSchema()
messages_schema = MessageSchema(many=True)