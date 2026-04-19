import bcrypt
from flask_jwt_extended import get_jwt_identity
from flask import jsonify
from functools import wraps
from flask_jwt_extended import verify_jwt_in_request
from app.core.database import db
from app.models.models import User


def get_password_hash(password: str) -> str:
    return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return bcrypt.checkpw(plain_password.encode("utf-8"), hashed_password.encode("utf-8"))


def authenticate_user(email: str, password: str):
    user = User.query.filter_by(email=email).first()
    if not user:
        return None
    if not verify_password(password, user.hashed_password):
        return None
    return user


def get_current_user():
    email = get_jwt_identity()
    return User.query.filter_by(email=email).first()


def login_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        verify_jwt_in_request()
        user = get_current_user()
        if not user or not user.is_active:
            return jsonify({"detail": "Usuário inativo ou não encontrado"}), 401
        return fn(*args, **kwargs)
    return wrapper
