import { defineCollection, z } from "astro:content";
import { glob } from "astro/loaders";

const writing = defineCollection({
  loader: glob({ pattern: "**/*.md", base: "./src/content/writing" }),
  schema: z.object({
    title: z.string(),
    summary: z.string(),
    date: z.coerce.date(),
    // Where the work appeared. Posts with this are listed under Projects.
    project: z.string().optional(),
    // Part number in the "Raman explained" series. Posts with this are listed in reading order.
    series: z.number().int().positive().optional(),
    // Set when a post is rewritten; shown beside the date.
    updated: z.coerce.date().optional(),
    // Drafts show in `npm run dev` only, never in a build.
    draft: z.boolean().default(false),
  }),
});

export const collections = { writing };
