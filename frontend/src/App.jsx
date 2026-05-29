import { useState, useEffect } from 'react';
import { Calendar, Clock, User, CheckCircle2, AlertCircle, Trash2 } from 'lucide-react';
import api from './services/api';

export default function App() {
  const [clienteId, setClienteId] = useState('');
  const [prestadorId, setPrestadorId] = useState('');
  const [dataInicio, setDataInicio] = useState('');
  const [dataFim, setDataFim] = useState('');
  const [agendamentos, setAgendamentos] = useState([]);
  const [mensagem, setMensagem] = useState(null);

  const buscarAgendamentos = async () => {
    try {
      const response = await api.get('/api/v1/agendamentos/');
      setAgendamentos(response.data);
    } catch (error) {
      console.error("Erro ao buscar agendamentos", error);
    }
  };

  useEffect(() => {
    buscarAgendamentos();
  }, []);

  const handleAgendar = async (e) => {
    e.preventDefault();
    setMensagem(null);

    const payload = {
      cliente_id: parseInt(clienteId),
      prestador_id: parseInt(prestadorId),
      data_hora_inicio: new Date(dataInicio).toISOString(),
      data_hora_fim: new Date(dataFim).toISOString(),
    };

    try {
      await api.post('/api/v1/agendamentos/', payload);
      setMensagem({
        tipo: 'sucesso',
        texto: 'Agendamento realizado! A notificação foi enviada para a fila de segundo plano.',
      });
      setClienteId(''); setPrestadorId(''); setDataInicio(''); setDataFim('');
      buscarAgendamentos();
    } catch (error) {
      const erroMsg = error.response?.data?.detail || 'Erro ao processar agendamento.';
      setMensagem({ tipo: 'erro', texto: erroMsg });
    }
  };

  // ─── NOVA FUNÇÃO: CANCELAR AGENDAMENTO ───
  const handleCancelar = async (id) => {
    try {
      await api.patch(`/api/v1/agendamentos/${id}/cancelar`);
      setMensagem({
        tipo: 'sucesso',
        texto: `Agendamento #${id} cancelado com sucesso. O Worker não enviará o alerta.`,
      });
      buscarAgendamentos(); // Atualiza a listagem
    } catch (error) {
      const erroMsg = error.response?.data?.detail || 'Erro ao cancelar agendamento.';
      setMensagem({ tipo: 'erro', texto: erroMsg });
    }
  };

  return (
    <div className="min-h-screen bg-slate-900 text-slate-100 p-6 md:p-12 font-sans">
      <div className="max-w-6xl mx-auto">
        <header className="mb-10 text-center md:text-left">
          <h1 className="text-3xl font-extrabold tracking-tight text-emerald-400">
            Agendamento Inteligente
          </h1>
          <p className="text-slate-400 mt-2">
            Interface conectada ao FastAPI, SQLAlchemy e filas assíncronas do Celery.
          </p>
        </header>

        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
          <div className="lg:col-span-1 bg-slate-800 p-6 rounded-2xl shadow-xl border border-slate-700 h-fit">
            <h2 className="text-xl font-bold mb-6 flex items-center gap-2 text-slate-200">
              <Calendar className="text-emerald-400" size={20} /> Novo Compromisso
            </h2>

            <form onSubmit={handleAgendar} className="space-y-4">
              <div>
                <label className="block text-xs font-semibold text-slate-400 uppercase tracking-wider mb-2">ID do Cliente</label>
                <div className="relative">
                  <User className="absolute left-3 top-3 text-slate-500" size={18} />
                  <input type="number" required placeholder="Ex: 1" value={clienteId} onChange={(e) => setClienteId(e.target.value)} className="w-full bg-slate-900 border border-slate-700 rounded-lg pl-10 pr-4 py-2 text-slate-200 focus:outline-none focus:border-emerald-500" />
                </div>
              </div>

              <div>
                <label className="block text-xs font-semibold text-slate-400 uppercase tracking-wider mb-2">ID do Prestador</label>
                <div className="relative">
                  <User className="absolute left-3 top-3 text-slate-500" size={18} />
                  <input type="number" required placeholder="Ex: 99" value={prestadorId} onChange={(e) => setPrestadorId(e.target.value)} className="w-full bg-slate-900 border border-slate-700 rounded-lg pl-10 pr-4 py-2 text-slate-200 focus:outline-none focus:border-emerald-500" />
                </div>
              </div>

              <div>
                <label className="block text-xs font-semibold text-slate-400 uppercase tracking-wider mb-2">Data/Hora de Início</label>
                <input type="datetime-local" required value={dataInicio} onChange={(e) => setDataInicio(e.target.value)} className="w-full bg-slate-900 border border-slate-700 rounded-lg px-4 py-2 text-slate-200 focus:outline-none focus:border-emerald-500" />
              </div>

              <div>
                <label className="block text-xs font-semibold text-slate-400 uppercase tracking-wider mb-2">Data/Hora de Término</label>
                <input type="datetime-local" required value={dataFim} onChange={(e) => setDataFim(e.target.value)} className="w-full bg-slate-900 border border-slate-700 rounded-lg px-4 py-2 text-slate-200 focus:outline-none focus:border-emerald-500" />
              </div>

              <button type="submit" className="w-full mt-6 bg-emerald-500 hover:bg-emerald-600 text-slate-950 font-bold py-2.5 px-4 rounded-lg transition-colors cursor-pointer">
                Confirmar Horário
              </button>
            </form>

            {mensagem && (
              <div className={`mt-6 p-4 rounded-lg flex items-start gap-3 border ${mensagem.tipo === 'sucesso' ? 'bg-emerald-950/40 border-emerald-800 text-emerald-300' : 'bg-rose-950/40 border-rose-800 text-rose-300'}`}>
                {mensagem.tipo === 'sucesso' ? <CheckCircle2 size={18} className="shrink-0 mt-0.5" /> : <AlertCircle size={18} className="shrink-0 mt-0.5" />}
                <p className="text-sm">{mensagem.texto}</p>
              </div>
            )}
          </div>

          <div className="lg:col-span-2 bg-slate-800 p-6 rounded-2xl shadow-xl border border-slate-700">
            <h2 className="text-xl font-bold mb-6 flex items-center gap-2 text-slate-200">
              <Clock className="text-emerald-400" size={20} /> Painel de Agendamentos Ocupados
            </h2>

            {agendamentos.length === 0 ? (
              <p className="text-slate-500 text-center py-12">Nenhum horário registrado até o momento.</p>
            ) : (
              <div className="space-y-3 max-h-[500px] overflow-y-auto pr-2">
                {agendamentos.map((item) => (
                  <div key={item.id} className="bg-slate-900 border border-slate-700/60 p-4 rounded-xl flex flex-col sm:flex-row sm:items-center justify-between gap-4 hover:border-slate-600 transition-colors">
                    <div>
                      <div className="flex items-center gap-3">
                        <span className="text-xs font-bold bg-slate-800 text-emerald-400 px-2.5 py-1 rounded-md border border-slate-700">
                          Prestador #{item.prestador_id}
                        </span>
                        <span className="text-sm text-slate-400">Cliente: {item.cliente_id}</span>
                      </div>
                      <div className="text-xs text-slate-400 mt-2 space-y-0.5">
                        <p>Início: {new Date(item.data_hora_inicio).toLocaleString('pt-BR')}</p>
                        <p>Fim: {new Date(item.data_hora_fim).toLocaleString('pt-BR')}</p>
                      </div>
                    </div>
                    
                    <div className="flex items-center gap-4 justify-between sm:justify-end">
                      <span className={`text-xs font-semibold px-2.5 py-1 rounded-full border ${
                        item.status === 'confirmado' 
                          ? 'bg-emerald-500/10 text-emerald-400 border-emerald-500/20' 
                          : 'bg-slate-800 text-slate-500 border-slate-700'
                      }`}>
                        {item.status.toUpperCase()}
                      </span>
                      
                      {/* BOTÃO DE CANCELAR REATIVO */}
                      {item.status === 'confirmado' && (
                        <button
                          onClick={() => handleCancelar(item.id)}
                          title="Cancelar Agendamento"
                          className="text-slate-500 hover:text-rose-400 p-1.5 rounded-lg hover:bg-slate-800 transition-colors cursor-pointer"
                        >
                          <Trash2 size={16} />
                        </button>
                      )}
                    </div>
                  </div>
                ))}
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}