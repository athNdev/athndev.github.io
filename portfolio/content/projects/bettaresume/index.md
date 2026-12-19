+++
title = "BettaResume"
description = "Résumé editor with local Typst rendering and cloud sync."
stack = "TypeScript · Next.js"
order = 3
repository = "https://github.com/athNdev/bettaresume"
language = "TypeScript"

[diagrams."bettaresume-architecture.webp"]
title = "BettaResume data flow"
steps = [
  { title = "Edit and render locally", description = "React and Tiptap handle edits. Typst runs in the browser to render the document." },
  { title = "Sync the edit", description = "The browser queues changes and sends them to the tRPC API when connected." },
  { title = "Store the document", description = "The Cloudflare Worker uses Drizzle to persist résumés, sections and versions in D1." },
]
+++

I built and deployed BettaResume to keep a base résumé and adapt it for different applications. The editor shows the PDF as you work, so you can check the layout before exporting.

## Reusing sections across résumés

In the split-pane editor, users can edit rich text, reorder sections, change templates and adjust layout. A version for a particular role can inherit sections from the base résumé and use its own wording for others. The content library lets you reuse an item across résumés and shows when a copy differs from the original. Revision history lets you compare and restore snapshots.

![BettaResume product illustration showing one master résumé with variants for backend, research and startup roles.](/assets/portfolio/bettaresume-variants.webp "Product illustration for the public BettaResume site.")

The showcase uses two fictional documents. A one-page résumé uses the compact template, and an academic CV built from it uses a two-page target. Both reuse the Projects item from the content library. The longer CV customises its copy, so the editor marks it as different from the original. The showcase also includes named revisions to compare and restore, and a PDF export to check how those choices appear on the page. [Showcase documentation](https://github.com/athNdev/bettaresume/blob/main/docs/SHOWCASE.md)

## Editor, preview and storage

The Next.js and React frontend is exported as a static site. Tiptap powers rich-text editing. A shared TypeScript package defines Zod schemas used by the editor and its tRPC API. Cloudflare Workers run that API and Drizzle maps the persisted data to D1, a managed SQLite database. Clerk handles sign-in.

Typst runs through WebAssembly in the browser. The editor compiles the current document to SVG pages for the preview and uses the same compiler for PDF export. The DOCX exporter is a separate path. [Typst compiler](https://github.com/athNdev/bettaresume/blob/main/src/lib/typst/compiler.ts) · [DOCX exporter](https://github.com/athNdev/bettaresume/blob/main/src/lib/export/docx.ts)

![BettaResume architecture diagram showing the React and Tiptap editor feeding live PDF preview and sending queued changes to a tRPC Worker backed by D1.](/assets/portfolio/bettaresume-architecture.webp "The browser can update the preview before the Worker receives the queued edit.")

The queue sends pending edits when a connection is available. The project documents PDF and DOCX exports.

## Test the editor and ship the schema

CI builds the shared types, checks the frontend and API, runs their tests and checks for Drizzle migration drift. The responsive workflow seeds local D1, starts the Worker and Next.js development servers and runs browser checks at seven viewport sizes, from 360 × 640 to 1440 × 900. That stack lets the browser exercise the editor against a real local API and database fixture. [CI workflow](https://github.com/athNdev/bettaresume/blob/main/.github/workflows/ci.yml) · [Responsive workflow](https://github.com/athNdev/bettaresume/blob/main/.github/workflows/responsive.yml)

The deploy workflow sends the static frontend to GitHub Pages. Its Worker job applies D1 migrations before deploying the API, so the Worker starts against the schema it expects. The MIT-licensed repository documents the frontend, API, database and self-hosting setup. [Deploy workflow](https://github.com/athNdev/bettaresume/blob/main/.github/workflows/cd.yml)

[Open BettaResume](https://bettaresume.com/) · [Source and technical documentation](https://github.com/athNdev/bettaresume)
