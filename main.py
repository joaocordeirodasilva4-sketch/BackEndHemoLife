from flask import Flask
from flask_cors import CORS
from flask_jwt_extended import JWTManager

from app.core.database import db
from app.core.config import settings
from app.api.endpoints.auth import auth_bp
from app.api.endpoints.dashboard import dashboard_bp
from app.api.endpoints.doadores import doadores_bp
from app.api.endpoints.doacoes import doacoes_bp
from app.api.endpoints.pacientes import pacientes_bp
from app.api.endpoints.solicitacoes import solicitacoes_bp
from app.api.endpoints.estoque import estoque_bp

app = Flask(__name__)

# Configurações
app.config["SQLALCHEMY_DATABASE_URI"] = settings.SQLALCHEMY_DATABASE_URL
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["JWT_SECRET_KEY"] = settings.SECRET_KEY
app.config["JWT_ACCESS_TOKEN_EXPIRES"] = False  # Controlado manualmente

# Extensões
db.init_app(app)
JWTManager(app)
CORS(app, origins=["http://localhost:4200", "http://localhost:4201", "http://localhost:8080"],
     supports_credentials=True)

# Rotas
PREFIX = settings.API_V1_STR
app.register_blueprint(auth_bp,        url_prefix=f"{PREFIX}/auth")
app.register_blueprint(dashboard_bp,   url_prefix=f"{PREFIX}/dashboard")
app.register_blueprint(doadores_bp,    url_prefix=f"{PREFIX}/doadores")
app.register_blueprint(doacoes_bp,     url_prefix=f"{PREFIX}/doacoes")
app.register_blueprint(pacientes_bp,   url_prefix=f"{PREFIX}/pacientes")
app.register_blueprint(solicitacoes_bp, url_prefix=f"{PREFIX}/solicitacoes")
app.register_blueprint(estoque_bp,     url_prefix=f"{PREFIX}/estoque")


@app.get("/")
def root():
    return {"message": "Bem-vindo à API HemoLife"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)
