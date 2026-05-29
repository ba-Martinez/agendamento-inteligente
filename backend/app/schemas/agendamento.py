from datetime import datetime
from pydantic import BaseModel, field_validator

class AgendamentoBase(BaseModel):
    cliente_id: int
    prestador_id: int
    data_hora_inicio: datetime
    data_hora_fim: datetime

    @field_validator("data_hora_fim")
    @classmethod
    def verificar_horarios(cls, v: datetime, info):
        inicio = info.data.get("data_hora_inicio")
        if inicio and v <= inicio:
            raise ValueError("A data de término deve ser posterior à data de início.")
        return v

class AgendamentoCreate(AgendamentoBase):
    pass  # Usado para quando o dado está entrando (request)

class AgendamentoResponse(AgendamentoBase):
    id: int
    status: str

    class Config:
        from_attributes = True  # Permite ler dados do SQLAlchemy