import { defineConfig } from "vite";
import { resolve } from "node:path";
import tailwindcss from "@tailwindcss/vite";

const rootDir = import.meta.dirname;

export default defineConfig({
  plugins: [tailwindcss()],

  base: "/static/vite/",

  server: {
    host: "127.0.0.1",
    port: 5173,
    strictPort: true,
  },

  build: {
    manifest: "manifest.json",
    outDir: resolve(rootDir, "../backend/static/vite"),
    emptyOutDir: true,

    rollupOptions: {
      input: {
        css: resolve(rootDir, "src/style.css"),
        js: resolve(rootDir, "src/main.js"),
      },
    },
  },
});
