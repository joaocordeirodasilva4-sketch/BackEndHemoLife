from flask import Blueprint, jsonify
from sqlalchemy import func
from app.core.auth.auth import login_required
from app.core.database import db
from app.models.models import Doador, Doacao, Paciente, Solicitacao, Estoque

dashboard_bp = Blueprint("dashboard", __name__)


@dashboard_bp.get("/stats")
@login_required
def get_stats():
    total_doadores = db.session.query(func.count(Doador.id)).scalar()
    total_doacoes = db.session.query(func.count(Doacao.id)).scalar()
    total_pacientes = db.session.query(func.count(Paciente.id)).scalar()
    total_solicitacoes = db.session.query(func.count(Solicitacao.id)).scalar()

    estoque_query = Estoque.query.all()
    estoque_por_tipo = {e.tipo_sanguineo.value: e.quantidade_ml for e in estoque_query}

    return jsonify({
        "total_doadores": total_doadores,
        "total_doacoes": total_doacoes,
        "total_pacientes": total_pacientes,
        "total_solicitacoes": total_solicitacoes,
        "estoque_por_tipo": estoque_por_tipo
    }), 200
