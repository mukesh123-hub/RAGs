// frontend/src/api.js
import axios from "axios";

// 1) set base url to backend
const API = axios.create({
  baseURL: "http://localhost:8000",  // backend URL
});

export default API;
