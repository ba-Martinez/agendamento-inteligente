from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware  # <-- IMPORTANTE: Nova importação
from app.database import Base, engine
from app.routers import agendamento

# Cria as tabelas do banco de dados em tempo de execução
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Sistema de Agendamento Inteligente",
    description="API para gerenciamento de horários e disparo de notificações automáticas.",
    version="1.0.0"
)

# ─── CONFIGURAÇÃO DO CORS ───
# Permite que o seu frontend em React (porta 5173) converse com esta API
origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],  # Permite GET, POST, PUT, DELETE, etc.
    allow_headers=["*"],  # Permite qualquer cabeçalho HTTP
)

# Inclui as rotas modulares criadas na pasta routers
app.include_router(agendamento.router)

@app.get("/")
def read_root():
    return {"status": "API Operacional", "docs": "/docs"}