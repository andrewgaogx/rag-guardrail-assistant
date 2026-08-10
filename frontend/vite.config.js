import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";
// Proxy /api to the FastAPI backend so the browser has no CORS/base-url pain.
export default defineConfig({
  plugins: [react()],
  server: { proxy: { "/api": { target: "http://localhost:8000", rewrite: p => p.replace(/^\/api/, "") } } },
});
