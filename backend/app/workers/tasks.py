import time
from app.workers.celery_app import celery_instance
from app.database import SessionLocal
from app.models.agendamento import AgendamentoModel

@celery_instance.task(name="tasks.enviar_lembrete_agendamento")
def enviar_lembrete_agendamento(agendamento_id: int):
    """
    Tarefa assíncrona que simula o disparo de um alerta para o cliente.
    """
    print(f"[WORKER] Iniciando processamento do lembrete para o Agendamento ID: {agendamento_id}")
    
    # Abrimos uma sessão rápida com o banco para buscar os dados atuais do agendamento
    db = SessionLocal()
    try:
        agendamento = db.query(AgendamentoModel).filter(AgendamentoModel.id == agendamento_id).first()
        
        if not agendamento:
            print(f"[WORKER] Erro: Agendamento ID {agendamento_id} não foi encontrado.")
            return False
            
        if agendamento.status == "cancelado":
            print(f"[WORKER] Abortando: O agendamento ID {agendamento_id} foi cancelado pelo usuário.")
            return False

        # Simulando o tempo de envio de uma API externa (ex: Twilio/SendGrid)
        time.sleep(2) 
        
        print(f"=========================================================")
        print(f"📢 ALERTA ENVIADO COM SUCESSO!")
        print(f"Para o Cliente ID: {agendamento.cliente_id}")
        print(f"Compromisso com Prestador ID: {agendamento.prestador_id}")
        print(f"Horário: {agendamento.data_hora_inicio}")
        print(f"=========================================================")
        return True

    finally:
        db.close() # Sempre fechar a conexão do banco no Worker!