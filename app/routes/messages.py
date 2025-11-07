from flask import Blueprint, request, jsonify
from app import db
from app.schemas.message_schema import message_schema, messages_schema
from flask_jwt_extended import jwt_required, get_jwt_identity

messages_bp = Blueprint('messages', __name__)

@messages_bp.route('/', methods=['GET'])
@jwt_required()
def get_messages():
    from app.models.message import Message
    
    messages = Message.query.all()
    return messages_schema.jsonify(messages)

@messages_bp.route('/<message_id>', methods=['GET'])
@jwt_required()
def get_message(message_id):
    from app.models.message import Message
    
    message = Message.query.get_or_404(message_id)
    return message_schema.jsonify(message)

@messages_bp.route('/', methods=['POST'])
@jwt_required()
def create_message():
    from app.models.message import Message
    
    data = request.get_json()
    current_user_id = get_jwt_identity()
    
    message = Message(
        sender_id=current_user_id,
        receiver_id=data['receiver_id'],
        message_text=data['message_text']
    )
    db.session.add(message)
    db.session.commit()
    return message_schema.jsonify(message), 201

@messages_bp.route('/<message_id>', methods=['PUT'])
@jwt_required()
def update_message(message_id):
    from app.models.message import Message
    
    message = Message.query.get_or_404(message_id)
    data = request.get_json()
    
    for key, value in data.items():
        setattr(message, key, value)
    
    db.session.commit()
    return message_schema.jsonify(message)

@messages_bp.route('/<message_id>', methods=['DELETE'])
@jwt_required()
def delete_message(message_id):
    from app.models.message import Message
    
    message = Message.query.get_or_404(message_id)
    db.session.delete(message)
    db.session.commit()
    return jsonify({"message": "Message deleted"})

@messages_bp.route('/conversation/<user_id>', methods=['GET'])
@jwt_required()
def get_conversation(user_id):
    from app.models.message import Message
    
    current_user_id = get_jwt_identity()
    
    messages = Message.query.filter(
        ((Message.sender_id == current_user_id) & (Message.receiver_id == user_id)) |
        ((Message.sender_id == user_id) & (Message.receiver_id == current_user_id))
    ).order_by(Message.created_at).all()
    
    return messages_schema.jsonify(messages)