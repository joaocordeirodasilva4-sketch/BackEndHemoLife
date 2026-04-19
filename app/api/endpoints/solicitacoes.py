from flask import Blueprint, request, jsonify
from sqlalchemy import func
from app.core.auth.auth import login_required
from app.core.database import db
from app.models.models import Solicitacao, Paciente

solicitacoes_bp = Blueprint("solicitacoes", __name__)


@solicitacoes_bp.get("/")
@login_required
def get_solicitacoes():
    skip = request.args.get("skip", 0, type=int)
    limit = request.args.get("limit", 10, type=int)

    total = db.session.query(func.count(Solicitacao.id)).scalar()
    solicitacoes = Solicitacao.query.offset(skip).limit(limit).all()
    pages = (total + limit - 1) // limit

    return jsonify({"data": [s.to_dict() for s in solicitacoes], "total": total, "page": (skip // limit) + 1, "limit": limit, "pages": pages}), 200


@solicitacoes_bp.post("/")
@login_required
def create_solicitacao():
    data = request.get_json()
    if not data:
        return jsonify({"detail": "Dados inválidos"}), 400

    if not Paciente.query.get(data.get("paciente_id")):
        return jsonify({"detail": "Paciente não encontrado"}), 404

    solicitacao = Solicitacao(**data)
    db.session.add(solicitacao)
    db.session.commit()
    return jsonify(solicitacao.to_dict()), 201


@solicitacoes_bp.get("/<int:solicitacao_id>")
@login_required
def get_solicitacao(solicitacao_id):
    solicitacao = Solicitacao.query.get_or_404(solicitacao_id, description="Solicitação não encontrada")
    return jsonify(solicitacao.to_dict()), 200


@solicitacoes_bp.put("/<int:solicitacao_id>")
@login_required
def update_solicitacao(solicitacao_id):
    solicitacao = Solicitacao.query.get_or_404(solicitacao_id, description="Solicitação não encontrada")
    data = request.get_json()

    for field, value in data.items():
        if hasattr(solicitacao, field):
            setattr(solicitacao, field, value)

    db.session.commit()
    return jsonify(solicitacao.to_dict()), 200


@solicitacoes_bp.delete("/<int:solicitacao_id>")
@login_required
def delete_solicitacao(solicitacao_id):
    solicitacao = Solicitacao.query.get_or_404(solicitacao_id, description="Solicitação não encontrada")
    db.session.delete(solicitacao)
    db.session.commit()
    return jsonify({"message": "Solicitação deletada com sucesso"}), 200
