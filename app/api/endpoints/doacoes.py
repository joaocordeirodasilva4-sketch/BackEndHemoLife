from flask import Blueprint, request, jsonify
from sqlalchemy import func
from app.core.auth.auth import login_required
from app.core.database import db
from app.models.models import Doacao, Doador

doacoes_bp = Blueprint("doacoes", __name__)


@doacoes_bp.get("/")
@login_required
def get_doacoes():
    skip = request.args.get("skip", 0, type=int)
    limit = request.args.get("limit", 10, type=int)

    total = db.session.query(func.count(Doacao.id)).scalar()
    doacoes = Doacao.query.offset(skip).limit(limit).all()
    pages = (total + limit - 1) // limit

    return jsonify({"data": [d.to_dict() for d in doacoes], "total": total, "page": (skip // limit) + 1, "limit": limit, "pages": pages}), 200


@doacoes_bp.post("/")
@login_required
def create_doacao():
    data = request.get_json()
    if not data:
        return jsonify({"detail": "Dados inválidos"}), 400

    if not Doador.query.get(data.get("doador_id")):
        return jsonify({"detail": "Doador não encontrado"}), 404

    doacao = Doacao(**data)
    db.session.add(doacao)
    db.session.commit()
    return jsonify(doacao.to_dict()), 201


@doacoes_bp.get("/<int:doacao_id>")
@login_required
def get_doacao(doacao_id):
    doacao = Doacao.query.get_or_404(doacao_id, description="Doação não encontrada")
    return jsonify(doacao.to_dict()), 200


@doacoes_bp.put("/<int:doacao_id>")
@login_required
def update_doacao(doacao_id):
    doacao = Doacao.query.get_or_404(doacao_id, description="Doação não encontrada")
    data = request.get_json()

    for field, value in data.items():
        if hasattr(doacao, field):
            setattr(doacao, field, value)

    db.session.commit()
    return jsonify(doacao.to_dict()), 200


@doacoes_bp.delete("/<int:doacao_id>")
@login_required
def delete_doacao(doacao_id):
    doacao = Doacao.query.get_or_404(doacao_id, description="Doação não encontrada")
    db.session.delete(doacao)
    db.session.commit()
    return jsonify({"message": "Doação deletada com sucesso"}), 200
