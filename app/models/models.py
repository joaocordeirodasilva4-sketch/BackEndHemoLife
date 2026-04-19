from datetime import datetime
import enum
from app.core.database import db


class TipoSanguineo(str, enum.Enum):
    A_POSITIVO = "A+"
    A_NEGATIVO = "A-"
    B_POSITIVO = "B+"
    B_NEGATIVO = "B-"
    AB_POSITIVO = "AB+"
    AB_NEGATIVO = "AB-"
    O_POSITIVO = "O+"
    O_NEGATIVO = "O-"


class StatusDoador(str, enum.Enum):
    ATIVO = "ativo"
    INATIVO = "inativo"
    INAPTO_TEMPORARIO = "inapto_temporario"


class StatusDoacao(str, enum.Enum):
    COLETADA = "coletada"
    EM_ANALISE = "em_analise"
    APROVADA = "aprovada"
    REJEITADA = "rejeitada"
    UTILIZADA = "utilizada"


class StatusSolicitacao(str, enum.Enum):
    PENDENTE = "pendente"
    APROVADA = "aprovada"
    REJEITADA = "rejeitada"
    ENTREGUE = "entregue"


class StatusEstoque(str, enum.Enum):
    NORMAL = "normal"
    BAIXO = "baixo"
    CRITICO = "critico"


class Urgencia(str, enum.Enum):
    NORMAL = "normal"
    URGENTE = "urgente"
    EMERGENCIA = "emergencia"


class Genero(str, enum.Enum):
    MASCULINO = "masculino"
    FEMININO = "feminino"
    OUTRO = "outro"


class User(db.Model):
    __tablename__ = "users"
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String, unique=True, index=True)
    hashed_password = db.Column(db.String)
    is_active = db.Column(db.Integer, default=1)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {"id": self.id, "email": self.email, "is_active": bool(self.is_active)}


class Doador(db.Model):
    __tablename__ = "doadores"
    id = db.Column(db.Integer, primary_key=True)
    nome_completo = db.Column(db.String, nullable=False)
    cpf = db.Column(db.String, unique=True)
    tipo_sanguineo = db.Column(db.Enum(TipoSanguineo), nullable=False)
    telefone = db.Column(db.String, nullable=False)
    email = db.Column(db.String)
    data_nascimento = db.Column(db.DateTime)
    genero = db.Column(db.Enum(Genero), nullable=False)
    endereco = db.Column(db.Text)
    status = db.Column(db.Enum(StatusDoador), default=StatusDoador.ATIVO)
    observacoes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def to_dict(self, total_doacoes=None):
        return {
            "id": self.id,
            "nome_completo": self.nome_completo,
            "cpf": self.cpf,
            "tipo_sanguineo": self.tipo_sanguineo.value if self.tipo_sanguineo else None,
            "telefone": self.telefone,
            "email": self.email,
            "data_nascimento": self.data_nascimento.isoformat() if self.data_nascimento else None,
            "genero": self.genero.value if self.genero else None,
            "endereco": self.endereco,
            "status": self.status.value if self.status else None,
            "observacoes": self.observacoes,
            "total_doacoes": total_doacoes,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
        }


class Doacao(db.Model):
    __tablename__ = "doacoes"
    id = db.Column(db.Integer, primary_key=True)
    doador_id = db.Column(db.Integer, db.ForeignKey("doadores.id"))
    data_doacao = db.Column(db.DateTime, default=datetime.utcnow)
    quantidade_ml = db.Column(db.Float, nullable=False)
    status = db.Column(db.Enum(StatusDoacao), default=StatusDoacao.COLETADA)
    observacoes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    doador = db.relationship("Doador")

    def to_dict(self):
        return {
            "id": self.id,
            "doador_id": self.doador_id,
            "data_doacao": self.data_doacao.isoformat() if self.data_doacao else None,
            "quantidade_ml": self.quantidade_ml,
            "status": self.status.value if self.status else None,
            "observacoes": self.observacoes,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
        }


class Paciente(db.Model):
    __tablename__ = "pacientes"
    id = db.Column(db.Integer, primary_key=True)
    nome_completo = db.Column(db.String, nullable=False)
    cpf = db.Column(db.String, unique=True)
    tipo_sanguineo = db.Column(db.Enum(TipoSanguineo), nullable=False)
    telefone = db.Column(db.String)
    email = db.Column(db.String)
    data_nascimento = db.Column(db.DateTime)
    genero = db.Column(db.Enum(Genero))
    endereco = db.Column(db.Text)
    prioridade = db.Column(db.Enum(Urgencia), default=Urgencia.NORMAL)
    observacoes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def to_dict(self):
        return {
            "id": self.id,
            "nome_completo": self.nome_completo,
            "cpf": self.cpf,
            "tipo_sanguineo": self.tipo_sanguineo.value if self.tipo_sanguineo else None,
            "telefone": self.telefone,
            "email": self.email,
            "data_nascimento": self.data_nascimento.isoformat() if self.data_nascimento else None,
            "genero": self.genero.value if self.genero else None,
            "endereco": self.endereco,
            "prioridade": self.prioridade.value if self.prioridade else None,
            "observacoes": self.observacoes,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
        }


class Solicitacao(db.Model):
    __tablename__ = "solicitacoes"
    id = db.Column(db.Integer, primary_key=True)
    paciente_id = db.Column(db.Integer, db.ForeignKey("pacientes.id"))
    tipo_sanguineo = db.Column(db.Enum(TipoSanguineo), nullable=False)
    quantidade_ml = db.Column(db.Float, nullable=False)
    urgencia = db.Column(db.Enum(Urgencia), default=Urgencia.NORMAL)
    status = db.Column(db.Enum(StatusSolicitacao), default=StatusSolicitacao.PENDENTE)
    observacoes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    paciente = db.relationship("Paciente")

    def to_dict(self):
        return {
            "id": self.id,
            "paciente_id": self.paciente_id,
            "tipo_sanguineo": self.tipo_sanguineo.value if self.tipo_sanguineo else None,
            "quantidade_ml": self.quantidade_ml,
            "urgencia": self.urgencia.value if self.urgencia else None,
            "status": self.status.value if self.status else None,
            "observacoes": self.observacoes,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
        }


class Estoque(db.Model):
    __tablename__ = "estoque"
    id = db.Column(db.Integer, primary_key=True)
    tipo_sanguineo = db.Column(db.Enum(TipoSanguineo), nullable=False, unique=True)
    quantidade_ml = db.Column(db.Float, default=0)
    status = db.Column(db.Enum(StatusEstoque), default=StatusEstoque.NORMAL)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def to_dict(self):
        return {
            "id": self.id,
            "tipo_sanguineo": self.tipo_sanguineo.value if self.tipo_sanguineo else None,
            "quantidade_ml": self.quantidade_ml,
            "status": self.status.value if self.status else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
        }
