from sqlalchemy import Column, Integer, DateTime, String
from app.database import Base

class AgendamentoModel(Base):
    __tablename__ = "agendamentos"

    id = Column(Integer, primary_key=True, index=True)
    cliente_id = Column(Integer, nullable=False)
    prestador_id = Column(Integer, nullable=False, index=True)
    data_hora_inicio = Column(DateTime, nullable=False)
    data_hora_fim = Column(DateTime, nullable=False)
    status = Column(String, default="confirmado")  # confirmado, cancelado, concluido