// Configure la construction de la console avec Vite et React.
import react from "@vitejs/plugin-react";
import { defineConfig, loadEnv } from "vite";

export default defineConfig(({ command, mode }) => {
  const settings = loadEnv(mode, ".");
  // Sans cette adresse, la page serait publiée mais incapable de joindre l'API.
  if (command === "build" && !settings.VITE_API_BASE_URL) {
    throw new Error("VITE_API_BASE_URL est absente : ajoutez l'adresse de l'API aux variables.");
  }
  return { plugins: [react()] };
});
