import axios from "axios";

const api = axios.create({
  baseURL: process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000",
  timeout: 10000
});

api.interceptors.request.use((config) => {
  config.headers.set("X-KiranaAI-Client", "frontend-scaffold");
  return config;
});

api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      console.warn("Unauthorized request intercepted by API client.");
    }
    return Promise.reject(error);
  }
);

export default api;
