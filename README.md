# Process Mapping Tool

A web-based tool to transform natural language descriptions into structured BPMN-like process diagrams using AI.

## Features
- **AI-Powered Generation**: Describe your process in plain text and get a visual diagram.
- **Swimlane Layout**: Automatically organizes activities into roles/sectors.
- **Interactive Editing**: Suggest changes and regenerate diagrams based on feedback.
- **Sticky UI**: Improved layout with sticky lane headers and robust connector lines.

## Tech Stack
- **Backend**: Python / Flask
- **AI**: OpenAI (GPT-4o Structured Outputs)
- **Frontend**: Vanilla HTML/JS/CSS (Tailwind for styling)
- **Database**: Supabase (PostgreSQL)

## Setup
1. Clone the repository.
2. Create a virtual environment: `python -m venv .venv`
3. Install dependencies: `pip install -r requirements.txt`
4. Set up `.env` with:
   - `OPENAI_API_KEY`
   - `SUPABASE_URL`
   - `SUPABASE_KEY`
   - `FLASK_SECRET_KEY`
5. Run the app: `python app.py`
