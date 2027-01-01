import { defineConfig } from "astro/config";

// Set SITE_URL at build time, e.g. SITE_URL=https://example.com npm run build
export default defineConfig({
  site: process.env.SITE_URL ?? "http://localhost:4321",
  output: "static",
  build: { format: "directory" },
  // Footnotes in the articles are the reference list: numbered in order of first citation.
  markdown: {
    remarkRehype: { footnoteLabel: "References", footnoteLabelTagName: "h2", footnoteLabelProperties: {} },
  },
});
