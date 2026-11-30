
from flask import Blueprint, request, jsonify
from marshmallow import ValidationError
from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity

from app.extensions import db
from app.models import User
from app.auth.schemas import RegisterSchema, LoginSchema


auth_bp = Blueprint(
    "auth",
    __name__,
    url_prefix="/api/v1/auth"
)

register_schema = RegisterSchema()
login_schema = LoginSchema()


@auth_bp.route("/register", methods=["POST"])
def register():

    try:
        data = register_schema.load(request.get_json())

    except ValidationError as error:
        return jsonify({
            "success": False,
            "errors": error.messages
        }), 400

    existing_user = User.query.filter_by(
        email=data["email"]
    ).first()

    if existing_user:
        return jsonify({
            "success": False,
            "message": "Email already registered"
        }), 409

    hashed_password = generate_password_hash(
        data["password"]
    )

    new_user = User(
        full_name=data["full_name"],
        email=data["email"],
        password_hash=hashed_password
    )

    try:
        db.session.add(new_user)
        db.session.commit()

    except Exception:
        db.session.rollback()
        return jsonify({
            "success": False,
            "message": "Unable to register user"
        }), 500

    return jsonify({
        "success": True,
        "message": "User registered successfully",
        "user": {
            "id": new_user.id,
            "full_name": new_user.full_name,
            "email": new_user.email
        }
    }), 201


@auth_bp.route("/login", methods=["POST"])
def login():

    try:
        data = login_schema.load(request.get_json())

    except ValidationError as error:
        return jsonify({
            "success": False,
            "errors": error.messages
        }), 400

    user = User.query.filter_by(
        email=data["email"]
    ).first()

    if not user or not check_password_hash(
        user.password_hash,
        data["password"]
    ):
        return jsonify({
            "success": False,
            "message": "Invalid email or password"
        }), 401

    access_token = create_access_token(
        identity=str(user.id)
    )

    return jsonify({
        "success": True,
        "message": "Login successful",
        "access_token": access_token,
        "user": {
            "id": user.id,
            "full_name": user.full_name,
            "email": user.email
        }
    }), 200


@auth_bp.route("/me", methods=["GET"])
@jwt_required()
def get_current_user():

    user_id = get_jwt_identity()

    user = db.session.get(User, int(user_id))

    if not user:
        return jsonify({
            "success": False,
            "message": "User not found"
        }), 404

    return jsonify({
        "success": True,
        "user": {
            "id": user.id,
            "full_name": user.full_name,
            "email": user.email
        }
    }), 200
