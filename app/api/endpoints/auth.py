from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token, get_jwt_identity
from datetime import timedelta
from app.core.auth.auth import authenticate_user, get_current_user, login_required
from app.core.config import settings

auth_bp = Blueprint("auth", __name__)


@auth_bp.post("/login")
def login():
    data = request.get_json()
    if not data:
        return jsonify({"detail": "Dados inválidos"}), 400

    email = data.get("email") or data.get("username")
    password = data.get("password")

    if not email or not password:
        return jsonify({"detail": "Email e senha são obrigatórios"}), 400

    user = authenticate_user(email, password)
    if not user:
        return jsonify({"detail": "E-mail ou senha incorretos"}), 401

    expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(identity=user.email, expires_delta=expires)

    return jsonify({
        "access_token": access_token,
        "token_type": "bearer",
        "user": user.to_dict()
    }), 200


@auth_bp.get("/me")
@login_required
def me():
    user = get_current_user()
    return jsonify(user.to_dict()), 200
