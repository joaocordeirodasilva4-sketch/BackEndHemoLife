import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from main import app
from app.core.database import db
from app.models.models import User, Estoque, TipoSanguineo
from app.core.auth.auth import get_password_hash


def init_db():
    with app.app_context():
        db.create_all()

        # Criar usuário admin padrão
        admin_email = "admin@hemolife.com"
        admin_password = "admin123"

        existing_user = User.query.filter_by(email=admin_email).first()
        if not existing_user:
            admin_user = User(
                email=admin_email,
                hashed_password=get_password_hash(admin_password),
                is_active=1
            )
            db.session.add(admin_user)
            print(f"Usuário admin criado: {admin_email} (senha: {admin_password})")

        # Inicializar estoque para todos os tipos sanguíneos
        for tipo in TipoSanguineo:
            existing = Estoque.query.filter_by(tipo_sanguineo=tipo).first()
            if not existing:
                estoque = Estoque(tipo_sanguineo=tipo, quantidade_ml=0.0)
                db.session.add(estoque)
                print(f"Estoque inicializado para: {tipo.value}")

        db.session.commit()
        print("Banco de dados inicializado com sucesso!")


if __name__ == "__main__":
    init_db()
