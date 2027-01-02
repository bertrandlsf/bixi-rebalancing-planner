// Configures the console build with Vite and React.
import react from "@vitejs/plugin-react";
import { defineConfig, loadEnv } from "vite";

export default defineConfig(({ command, mode }) => {
  const settings = loadEnv(mode, ".");
  // Without this address, the page would be published but unable to reach the API.
  if (command === "build" && !settings.VITE_API_BASE_URL) {
    throw new Error("VITE_API_BASE_URL is missing: add the API address to the variables.");
  }
  return { plugins: [react()] };
});
