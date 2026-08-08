import axios from "axios";

const API = axios.create({
  baseURL: "https://enviq-1.onrender.com",
});

export default API;
