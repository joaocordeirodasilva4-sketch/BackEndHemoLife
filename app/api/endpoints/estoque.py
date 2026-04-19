from flask import Blueprint, request, jsonify
from app.core.auth.auth import login_required
from app.core.database import db
from app.models.models import Estoque, TipoSanguineo

estoque_bp = Blueprint("estoque", __name__)


@estoque_bp.get("/")
@login_required
def get_estoque():
    estoque = Estoque.query.all()
    return jsonify([e.to_dict() for e in estoque]), 200


@estoque_bp.post("/")
@login_required
def create_estoque():
    data = request.get_json()
    if not data:
        return jsonify({"detail": "Dados inválidos"}), 400

    if Estoque.query.filter_by(tipo_sanguineo=data.get("tipo_sanguineo")).first():
        return jsonify({"detail": "Tipo sanguíneo já existe no estoque"}), 400

    estoque = Estoque(**data)
    db.session.add(estoque)
    db.session.commit()
    return jsonify(estoque.to_dict()), 201


@estoque_bp.get("/<string:tipo_sanguineo>")
@login_required
def get_estoque_by_tipo(tipo_sanguineo):
    estoque = Estoque.query.filter_by(tipo_sanguineo=tipo_sanguineo).first()
    if not estoque:
        return jsonify({"detail": "Tipo sanguíneo não encontrado no estoque"}), 404
    return jsonify(estoque.to_dict()), 200


@estoque_bp.put("/<string:tipo_sanguineo>")
@login_required
def update_estoque(tipo_sanguineo):
    estoque = Estoque.query.filter_by(tipo_sanguineo=tipo_sanguineo).first()
    if not estoque:
        return jsonify({"detail": "Tipo sanguíneo não encontrado no estoque"}), 404

    data = request.get_json()
    for field, value in data.items():
        if hasattr(estoque, field):
            setattr(estoque, field, value)

    db.session.commit()
    return jsonify(estoque.to_dict()), 200


@estoque_bp.delete("/<string:tipo_sanguineo>")
@login_required
def delete_estoque(tipo_sanguineo):
    estoque = Estoque.query.filter_by(tipo_sanguineo=tipo_sanguineo).first()
    if not estoque:
        return jsonify({"detail": "Tipo sanguíneo não encontrado no estoque"}), 404

    db.session.delete(estoque)
    db.session.commit()
    return jsonify({"message": "Estoque deletado com sucesso"}), 200
