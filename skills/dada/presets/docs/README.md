# DADA docs preset

A developer-documentation format that the owner graded **A** (Autheo Developer Docs, 2026-12-05). Use it when a brief asks for docs, a reference, a handbook, a guide set or a developer portal that must be comprehensive and still pleasant to read. It is a preset for the Full, Polish and Extend run types; the Landing run still owns the home page's first screen.

Reference build: https://github.com/autheo-os/autheo-dev-docs (live address `https://autheo-dev-docs.shadw.app/`; its pre-redesign state is the branch `legacy-2026-12-05`). The companion MCP marketing site, graded A in the same run, uses the same Next.js static-export shape: https://github.com/autheo-os/autheo-mcp-site.

## What the format is

- **Content is Markdown**, one file per page, listed in a manifest (`publication.json`: groups of pages with titles). Content is never rewritten by the redesign; a redesign changes templates, CSS and JS only.
- **Next.js app in `web/`, static export.** `output: 'export'`, a single optional catch-all route, `generateStaticParams` from the manifest, no server code. Output URLs keep their `.html` names (`platform/stack.html`), so old links survive.
- **Committed build output** in `dist/` (Shadw and Vercel serve it with no build step). The repo root stays plain static: `index.html` redirect, `vercel.json`, `fluid.json`, `.vercelignore`. **Never put `next` or any framework config at the repo root**; hosts pick a framework from marker files before they honour `"framework": null`.
- **Pipeline:** `scripts/prebuild-web.mjs` renders Markdown (markdown-it) into `web/data/docs.json` and a `search-index.json`; `next build`; `scripts/build.mjs` clears and refills `dist/` (it empties the folder rather than deleting it, so a running preview server does not block it); `scripts/check-dist.mjs` verifies.
- **No GitHub workflow.** Checks run locally; the owner turns workflows off.

## Look

- Dark by default, light by system preference or a header toggle that remembers the choice. A tiny inline script sets the theme before paint, so there is no flash.
- Developer reading surface: sticky top bar (brand, `DOCS` badge, search shortcut, theme, GitHub), sticky left sidebar with colour-coded section groups (a small square per group), reading column of about 820 px, sticky "On this page" outline with scrollspy.
- Terminal-style search box ("`>_ Search all N documents`", `/` or Ctrl+K to focus); the index is fetched on first focus, not in the page weight.
- Code blocks with a language label and a Copy button, added by script with no text inserted into the article (so text-parity checks stay true); headings get hover `#` anchors drawn by CSS.
- Home page: a "Start building" hero of six cards (Build, Reference, Agents, Platform, Run a node, Status), each a link to an existing page, above the first page's own content.
- Prev/next as cards. Tables scroll inside their own box. Warnings keep a labelled amber notice.
- Palette: derive from the topic per the DADA palette rule (Autheo uses teal for the brand/DevHub, periwinkle for chain, amber for marketplace, coral for agents). The hex values live in `:root` in `web/app/globals.css`; the axe WCAG A/AA run on the first build of this CSS (default colour scheme, desktop and mobile, all 44 pages) was clean; re-measure the other theme and any new palette with the contrast probe.

## Rules that earned the grade

1. Same real content: every document's text is equal to its Markdown. `check-dist.mjs` asserts it per page.
2. One `h1` per page, one `aria-current="page"` link, a favicon on every page, a skip link, focus rings, 44 px tap targets, no text under 12 px, no sideways scroll (Mobile Floor).
3. Everything works without JavaScript except search, theme, copy and scrollspy. The sidebar is real links.
4. Every local link and fragment resolves in the built `dist/`.
5. No remote runtime resources: fonts are system fonts, scripts are local.
6. The first screen at 1280 x 800 shows brand, search, the hero cards and the start of the first page.
7. The deploy files agree (`check-dist.mjs` fails on any disagreement): root `vercel.json` `outputDirectory: "dist"`, `dist/vercel.json` `outputDirectory: "."`, `fluid.json` `static_dir: "dist"` with the single `{pattern: "/", target: "static"}` route.
8. The old design is saved to a `legacy-<date>` branch before the redo is pushed to `main`.

## Steps for a run

1. R0: inventory the existing pages and the build (Markdown, generators, hosting). Push `legacy-<date>`.
2. Copy this folder's files into the repo (`web/`, `scripts/`, root files). Do not overwrite generators the repo already has (for example `gen-*.mjs` reference generators); they keep writing Markdown.
3. Swap the project-specific parts: brand text and `SITE_URL` (`web/lib/docs.js`, `layout.jsx`), the six hero cards (`Shell.jsx`), the palette (`globals.css`), the favicon, and the private-string regex and `noindex` rule in `check-dist.mjs`.
4. `npm install` in `web/` (keep caches off a small system drive), then `node scripts/build.mjs && node scripts/check-dist.mjs`.
5. Preview `dist/` with any static server, take 1440 x 900 and 375 x 812 screenshots, and run the usual one bounded critic panel.
6. Remove superseded generated HTML and old CI; update the README and the deployment page; commit `dist/` with the source; push to `main`.

## Known limits

- The two `tests/publication.test.mjs` tests in the reference repo fail on Windows (symlink and backslash paths) and pass on Linux; they are not part of the preset.
- Hosted live checks are the owner's: the preset never deploys.
