---
title: "Why I built Spectra Insight"
summary: "Spectra often end up in folders, without a record of what was done to them. Spectra Insight keeps the file, the processing and the result together."
date: 2026-12-31
project: "spectra-in.site"
draft: false
---

A processed spectrum depends on choices. Someone picked a baseline method, a smoothing window and which spikes to remove. If those choices aren't written down, nobody can repeat the result, including the person who made it.

Spectra Insight is my attempt to fix that. It's a website where you upload the file your instrument wrote and work on it in the browser, without writing code.

## Keeping the record

The raw file is never overwritten. Each processing step is recorded and can be replayed, so any result can be traced back to the measurement it came from. Your data stays private until you decide to publish it, and a published dataset gets an accession number that others can cite.

## Identifying an unknown

You can match your bands against a reference library built from open datasets. In December 2026 it holds about 1,300 Raman spectra from six sources, covering minerals, plastics and pharmaceutical ingredients. Each entry links to the dataset or paper it came from.

A match depends on what the library contains. If your material isn't in it, the closest entry is still the wrong answer, so treat a match as a lead to check.

## Building it

I designed it, wrote it and run it myself, with FastAPI, PostgreSQL and Next.js. It's in early access and free to use. You can look around at [spectra-in.site](https://spectra-in.site) as a guest.

![The Spectra Insight home page](/images/spectra-insight.webp)

*The Spectra Insight home page.*
