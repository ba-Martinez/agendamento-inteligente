import axios from "axios";

const api = axios.create({
  baseURL: "http://127.0.0.1:8000", // URL padrão do seu FastAPI
});

export default api;
