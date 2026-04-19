from flask import Blueprint, request, jsonify
from sqlalchemy import func
from app.core.auth.auth import login_required
from app.core.database import db
from app.models.models import Doador, Doacao

doadores_bp = Blueprint("doadores", __name__)


@doadores_bp.get("/")
@login_required
def get_doadores():
    skip = request.args.get("skip", 0, type=int)
    limit = request.args.get("limit", 10, type=int)

    total = db.session.query(func.count(Doador.id)).scalar()
    rows = (
        db.session.query(Doador, func.count(Doacao.id).label("total_doacoes"))
        .outerjoin(Doacao)
        .group_by(Doador.id)
        .offset(skip)
        .limit(limit)
        .all()
    )

    data = [doador.to_dict(total_doacoes=td) for doador, td in rows]
    pages = (total + limit - 1) // limit

    return jsonify({"data": data, "total": total, "page": (skip // limit) + 1, "limit": limit, "pages": pages}), 200


@doadores_bp.post("/")
@login_required
def create_doador():
    data = request.get_json()
    if not data:
        return jsonify({"detail": "Dados inválidos"}), 400

    if data.get("cpf") and Doador.query.filter_by(cpf=data["cpf"]).first():
        return jsonify({"detail": "CPF já cadastrado"}), 400

    doador = Doador(**data)
    db.session.add(doador)
    db.session.commit()
    return jsonify(doador.to_dict()), 201


@doadores_bp.get("/<int:doador_id>")
@login_required
def get_doador(doador_id):
    doador = Doador.query.get_or_404(doador_id, description="Doador não encontrado")
    total_doacoes = db.session.query(func.count(Doacao.id)).filter(Doacao.doador_id == doador_id).scalar()
    return jsonify(doador.to_dict(total_doacoes=total_doacoes)), 200


@doadores_bp.put("/<int:doador_id>")
@login_required
def update_doador(doador_id):
    doador = Doador.query.get_or_404(doador_id, description="Doador não encontrado")
    data = request.get_json()

    if data.get("cpf") and data["cpf"] != doador.cpf:
        if Doador.query.filter_by(cpf=data["cpf"]).first():
            return jsonify({"detail": "CPF já cadastrado"}), 400

    for field, value in data.items():
        if hasattr(doador, field):
            setattr(doador, field, value)

    db.session.commit()
    return jsonify(doador.to_dict()), 200


@doadores_bp.delete("/<int:doador_id>")
@login_required
def delete_doador(doador_id):
    doador = Doador.query.get_or_404(doador_id, description="Doador não encontrado")
    db.session.delete(doador)
    db.session.commit()
    return jsonify({"message": "Doador deletado com sucesso"}), 200
