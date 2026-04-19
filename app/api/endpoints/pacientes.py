from flask import Blueprint, request, jsonify
from sqlalchemy import func
from app.core.auth.auth import login_required
from app.core.database import db
from app.models.models import Paciente

pacientes_bp = Blueprint("pacientes", __name__)


@pacientes_bp.get("/")
@login_required
def get_pacientes():
    skip = request.args.get("skip", 0, type=int)
    limit = request.args.get("limit", 10, type=int)

    total = db.session.query(func.count(Paciente.id)).scalar()
    pacientes = Paciente.query.offset(skip).limit(limit).all()
    pages = (total + limit - 1) // limit

    return jsonify({"data": [p.to_dict() for p in pacientes], "total": total, "page": (skip // limit) + 1, "limit": limit, "pages": pages}), 200


@pacientes_bp.post("/")
@login_required
def create_paciente():
    data = request.get_json()
    if not data:
        return jsonify({"detail": "Dados inválidos"}), 400

    if data.get("cpf") and Paciente.query.filter_by(cpf=data["cpf"]).first():
        return jsonify({"detail": "CPF já cadastrado"}), 400

    paciente = Paciente(**data)
    db.session.add(paciente)
    db.session.commit()
    return jsonify(paciente.to_dict()), 201


@pacientes_bp.get("/<int:paciente_id>")
@login_required
def get_paciente(paciente_id):
    paciente = Paciente.query.get_or_404(paciente_id, description="Paciente não encontrado")
    return jsonify(paciente.to_dict()), 200


@pacientes_bp.put("/<int:paciente_id>")
@login_required
def update_paciente(paciente_id):
    paciente = Paciente.query.get_or_404(paciente_id, description="Paciente não encontrado")
    data = request.get_json()

    if data.get("cpf") and data["cpf"] != paciente.cpf:
        if Paciente.query.filter_by(cpf=data["cpf"]).first():
            return jsonify({"detail": "CPF já cadastrado"}), 400

    for field, value in data.items():
        if hasattr(paciente, field):
            setattr(paciente, field, value)

    db.session.commit()
    return jsonify(paciente.to_dict()), 200


@pacientes_bp.delete("/<int:paciente_id>")
@login_required
def delete_paciente(paciente_id):
    paciente = Paciente.query.get_or_404(paciente_id, description="Paciente não encontrado")
    db.session.delete(paciente)
    db.session.commit()
    return jsonify({"message": "Paciente deletado com sucesso"}), 200
