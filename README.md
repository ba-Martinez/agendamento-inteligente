# 📅 Sistema de Agendamento Inteligente com Mensageria Assíncrona

Uma aplicação Full-Stack moderna para gerenciamento de compromissos comerciais, mitigação de conflitos de horários em tempo real e processamento distribuído de notificações em segundo plano utilizando arquitetura de microtarefas.

## 🚀 Tecnologias Utilizadas

### Backend (Engenharia de Dados e API)

- **FastAPI:** Framework Python de alta performance para construção de APIs assíncronas.
- **Celery:** Sistema de fila de tarefas distribuídas focado em processamento em tempo real.
- **SQLAlchemy & Pydantic:** ORM para abstração do banco de dados e validação estrita de tipos/payloads.
- **SQLite (com Kombu Transport):** Armazenamento relacional de dados e suporte ao broker em banco para simulação de mensageria em ambientes de desenvolvimento/CI-CD.

### Frontend (Interface do Usuário)

- **React (Vite):** Biblioteca SPA focada em renderização reativa ultra-rápida.
- **Tailwind CSS v4:** Framework utilitário util-forward para estilização robusta e responsiva.
- **Axios:** Cliente HTTP para comunicação e consumo assíncrono da API Restful.
- **Lucide React:** Pacote de ícones vetoriais modernos.

---

## ⚙️ Arquitetura e Diferenciais Técnicos

O projeto destaca-se pela aplicação de boas práticas de engenharia de software demandadas pelo mercado:

1. **Desacoplamento de Processos (Asynchronous Workers):** O envio de notificações (SMS/E-mail) não bloqueia a requisição HTTP do usuário. A API responde `201 Created` imediatamente e delega a computação pesada ao Worker do Celery.
2. **Mitigação de Conflitos no Banco:** Algoritmo implementado na camada de serviço impede que um prestador receba dois agendamentos que colidam no mesmo intervalo de tempo através de checagem de intersecção de datas (`data_hora_inicio < payload.data_hora_fim AND data_hora_fim > payload.data_hora_inicio`).
3. **Resiliência a Cancelamentos:** Caso um agendamento seja cancelado pelo painel antes da execução da tarefa em background, o Worker realiza uma checagem de estado transacional e aborta o disparo de forma segura.

---

## 🛠️Executando o Projeto Localmente

### Pré-requisitos

- Python 3.10+
- Node.js v20+

### 1. Configurando o Backend & Celery

Abra um terminal, navegue até a pasta do backend e instale as dependências:

```bash
cd backend
pip install -r requirements.txt
# Instale também os drivers do broker em banco:
pip install kombu-sqlalchemy
```

### 2. Inicie o servidor da API FastAPI:

```
uvicorn main:app --reload
```

Em um segundo terminal dentro da pasta backend, inicie o Worker do Celery:

```
celery -A app.workers.celery_app.celery_instance worker --loglevel=info -P solo
```

### 3. Configurando o Frontend

Em um terceiro terminal, navegue até a pasta do frontend, instale as dependências do Node e inicie o Vite:

```bash
cd frontend
npm install
npm run dev
```

Abra http://localhost:5173 no seu navegador para interagir com o ecossistema. 🚀
