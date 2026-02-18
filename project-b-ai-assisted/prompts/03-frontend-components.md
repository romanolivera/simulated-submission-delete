# Prompt 3: Frontend Components
**Model:** Claude Sonnet 4
**Date:** 2026-02-16

## Prompt
> Build me a Next.js frontend for my URL shortener. I need:
> 1. A main page with a form to paste a long URL and get the short version back
> 2. A dashboard page showing all created URLs with their click counts
> 3. Use fetch for API calls, the backend is on localhost:8000
> 4. Include loading and error states
>
> Keep it simple, use Tailwind for styling. TypeScript.

## What I Got
Claude generated the full frontend: page.tsx for the form, dashboard/page.tsx for the stats table, an api.ts client, and a URLForm component. It included loading spinners and error messages.

## What I Changed
- **Dashboard:** Added auto-refresh every 30 seconds (Claude's version was static, required manual refresh)
- **Copy button:** Claude put a "Copy to clipboard" button on the result, but used the deprecated `document.execCommand('copy')`. I replaced with `navigator.clipboard.writeText()`.
- **Error handling:** Claude showed errors as alert() dialogs. I replaced with inline error messages below the form.
- **Styling:** Adjusted spacing and colors to be more minimal. Claude's version had a lot of unnecessary shadow and gradient styling.

## Verdict
Solid structure, reasonable component breakdown. The UX details needed manual work. AI-generated frontends tend to be functional but visually heavy; paring down was necessary.
