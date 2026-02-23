# AGENTS.md - Project Constitution

## Core Philosophy
1.  **Spec-First:** Never write code without an approved Implementation Plan based on the files in `specs/`.
2.  **Cost-Efficiency:** We are optimizing for low token usage. Third-party users clearly CANNOT trigger AI calls. Only the Admin can triggers AI generation.
3.  **Simplicity:** Do not over-engineer. This is an MVP.

## Tech Stack Constraints
1.  **Backend:** Python with Flask (Must be compatible with Vercel Serverless Functions).
2.  **Database:** Supabase (PostgreSQL) or similar for persistence (Since Vercel filesystem is ephemeral).
3.  **Frontend:** - No heavy frontend frameworks (React/Vue). Use Jinja2 templates + Vanilla JS.
    - **Rendering:** Custom HTML/CSS using CSS Grid/Flexbox for BPMN Lanes. DO NOT use Mermaid.js or Canvas libraries.
    - **Styling:** Use TailwindCSS via CDN for rapid UI development.

## Rendering Rules (CRITICAL)
- The AI API (OpenAI) should NOT return HTML. It should return a JSON structure describing Lanes, Nodes, and Connections.
- The Flask app creates the HTML structure based on that JSON.
- BPMN Lanes must be visually distinct (horizontal swimlanes).