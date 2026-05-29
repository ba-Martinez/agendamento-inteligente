from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import and_
from datetime import timedelta  # <-- IMPORTANTE: adicione esta importação

from app.database import get_db
from app.models.agendamento import AgendamentoModel
from app.schemas.agendamento import AgendamentoCreate, AgendamentoResponse
from app.workers.tasks import enviar_lembrete_agendamento  # <-- IMPORTANTE: adicione esta importação

router = APIRouter(prefix="/api/v1/agendamentos", tags=["Agendamentos"])

@router.post("/", response_model=AgendamentoResponse, status_code=status.HTTP_201_CREATED)
def criar_agendamento(payload: AgendamentoCreate, db: Session = Depends(get_db)):
    
    # ... (Mantenha a validação de conflito exatamente como você já fez) ...
    conflito = db.query(AgendamentoModel).filter(
        and_(
            AgendamentoModel.prestador_id == payload.prestador_id,
            AgendamentoModel.status != "cancelado",
            AgendamentoModel.data_hora_inicio < payload.data_hora_fim,
            AgendamentoModel.data_hora_fim > payload.data_hora_inicio
        )
    ).first()

    if conflito:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"O prestador {payload.prestador_id} já possui um compromisso neste período."
        )

    novo_agendamento = AgendamentoModel(
        cliente_id=payload.cliente_id,
        prestador_id=payload.prestador_id,
        data_hora_inicio=payload.data_hora_inicio,
        data_hora_fim=payload.data_hora_fim
    )
    
    db.add(novo_agendamento)
    db.commit()
    db.refresh(novo_agendamento)
    
    # ─── AGENDANDO A NOTIFICAÇÃO NO CELERY ───
    # Em produção, você calcularia: payload.data_hora_inicio - timedelta(hours=2)
    # Para testarmos AGORA e vermos funcionando na hora, vamos mandar disparar 10 segundos após a criação:
    momento_do_alerta = payload.data_hora_inicio - timedelta(hours=2) # Padrão de negócio
    
    # Para teste rápido no Swagger, vamos disparar de forma imediata em background:
    enviar_lembrete_agendamento.apply_async(
        args=[novo_agendamento.id],
        # eta=momento_do_alerta # Se quiser agendar para o futuro, descomente essa linha
    )
    
    return novo_agendamento

@router.get("/", response_model=List[AgendamentoResponse])
def listar_agendamentos(db: Session = Depends(get_db)):
    return db.query(AgendamentoModel).all()

@router.patch("/{agendamento_id}/cancelar", response_model=AgendamentoResponse)
def cancelar_agendamento(agendamento_id: int, db: Session = Depends(get_db)):
    agendamento = db.query(AgendamentoModel).filter(AgendamentoModel.id == agendamento_id).first()
    
    if not agendamento:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Agendamento não encontrado."
        )
        
    if agendamento.status == "cancelado":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Este agendamento já está cancelado."
        )
        
    agendamento.status = "cancelado"
    db.commit()
    db.refresh(agendamento)
    
    print(f"[API] Agendamento {agendamento_id} foi marcado como CANCELADO.")
    return agendamento