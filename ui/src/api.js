import axios from "axios";

const API = "http://127.0.0.1:8000";

export const askQuestion = (query, user_id) =>
  axios.post(`${API}/ask`, { query, user_id });

export const getMemories = () =>
  axios.get(`${API}/memories`);

export const getStats = () =>
  axios.get(`${API}/stats`);

export const getAnalytics = () =>
  axios.get(`${API}/analytics`);