from flask import Blueprint, request, jsonify
from .models import User
from . import db
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity

api = Blueprint('api', __name__)

# ... (Your existing /signup and /login routes are here) ...
@api.route('/signup', methods=['POST'])
def signup():
    data = request.get_json()
    email = data.get('email')
    password = data.get('password')
    question = data.get('security_question')
    answer = data.get('security_answer')

    if not all([email, password, question, answer]):
        return jsonify(message="Email, password, and security question/answer are required."), 400

    if User.query.filter_by(email=email).first():
        return jsonify(message="Email address already registered"), 409

    new_user = User(email=email, security_question=question)
    new_user.set_password(password)
    new_user.set_security_answer(answer)
    db.session.add(new_user)
    db.session.commit()
    return jsonify(message="User created successfully"), 201

@api.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    email = data.get('email')
    password = data.get('password')
    user = User.query.filter_by(email=email).first()

    if user and user.check_password(password):
        access_token = create_access_token(identity=email)
        return jsonify(access_token=access_token)

    return jsonify(message="Invalid credentials"), 401

@api.route('/profile', methods=['GET'])
@jwt_required()
def profile():
    current_user_email = get_jwt_identity()
    user = User.query.filter_by(email=current_user_email).first()

    if not user:
        return jsonify({"message": "User not found"}), 404

    user_data = {
        "email": user.email,
        "security_question": user.security_question
    }
    return jsonify(user_data), 200

@api.route('/dashboard', methods=['GET'])
@jwt_required()
def dashboard():
    current_user = get_jwt_identity()
    return jsonify(logged_in_as=current_user), 200