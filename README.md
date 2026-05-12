# AI Blog Generator SaaS Platform

A multi-tenant B2B SaaS that generates fully SEO, AEO, and GEO optimized blog posts using a multi-agent AI pipeline.

## Tech Stack
- **Frontend**: Next.js 14+ (App Router), TypeScript, Tailwind CSS, Framer Motion, React Query.
- **Backend**: FastAPI (Python), SQLAlchemy, PostgreSQL, JWT.
- **AI**: Gemini (Primary), Groq (Fallback), Multi-Agent Pipeline.

## Getting Started

### Prerequisites
- Python 3.11+
- Node.js 18+
- PostgreSQL database

### Backend Setup
1. `cd backend`
2. Create a virtual environment: `python -m venv venv`
3. Activate it: `source venv/bin/activate` (Mac) or `venv\Scripts\activate` (Windows)
4. Install dependencies: `pip install -r requirements.txt`
5. Configure `.env` with your API keys.
6. Run the server: `uvicorn app.main:app --reload`

### Frontend Setup
1. `cd frontend`
2. Install dependencies: `npm install`
3. Configure `.env.local`.
4. Run the development server: `npm run dev`

## Agent Pipeline
The system uses a sequential agent pipeline:
1. **Orchestrator**: Routes input (URL vs Topic).
2. **URL Scraper**: Extracts structured data from URLs.
3. **Keyword Agent**: Generates SEO strategy.
4. **SEO Agent**: Structures the blog for ranking.
5. **AEO Agent**: Optimizes for Answer Engines (Snippets, Voice).
6. **GEO Agent**: Makes content AI-citable.
7. **Writer Agent**: Produces 1200-2000 words in markdown.
8. **Validator Agent**: Quality control guardrail.
