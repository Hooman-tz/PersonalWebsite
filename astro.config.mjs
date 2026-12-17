import { defineConfig } from "astro/config";

// Set SITE_URL at build time, e.g. SITE_URL=https://example.com npm run build
export default defineConfig({
  site: process.env.SITE_URL ?? "http://localhost:4321",
  output: "static",
  build: { format: "directory" },
});
