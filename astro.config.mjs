import { defineConfig } from "astro/config";
import sitemap from "@astrojs/sitemap";
import remarkMath from "remark-math";
import rehypeKatex from "rehype-katex";

// Set SITE_URL at build time, e.g. SITE_URL=https://example.com npm run build
export default defineConfig({
  site: process.env.SITE_URL ?? "http://localhost:4321",
  output: "static",
  build: { format: "directory" },
  integrations: [sitemap()],
  // Footnotes in the articles are the reference list: numbered in order of first citation.
  markdown: {
    // $...$ and $$...$$ in the articles are typeset with KaTeX when the site is built.
    remarkPlugins: [remarkMath],
    rehypePlugins: [rehypeKatex],
    remarkRehype: { footnoteLabel: "References", footnoteLabelTagName: "h2", footnoteLabelProperties: {} },
  },
});
