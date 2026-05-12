# spec.md — AI Blog Generator SaaS Platform
## Technical Specification (Source of Truth)

---

# 1. SYSTEM ARCHITECTURE

## Frontend
- Framework: Next.js (App Router)
- Language: TypeScript
- Styling: Tailwind CSS
- State: React Query + Context API
- Auth: HTTP-only JWT cookies

## Backend
- Framework: FastAPI (Python)
- Language: Python 3.11+
- API Type: REST
- Auth: JWT (PyJWT)

## Database
- PostgreSQL
- ORM: SQLAlchemy

## AI Layer
- Primary LLM: Gemini API
- Fallback LLM: Groq API
- Agent Framework: OpenAI Agents SDK

---

# 2. HIGH-LEVEL FLOW

User Input → API → Orchestrator Agent
→ (Optional) URL Scraper Tool
→ Keyword Tool
→ SEO Agent
→ AEO Agent
→ GEO Agent
→ Blog Writer Agent
→ Guardrail Validator
→ Save to DB → Return Blog

---

# 3. DATABASE SCHEMA

## brands
- id (UUID, PK)
- email (unique)
- password_hash
- brand_name
- created_at

## blogs
- id (UUID, PK)
- brand_id (FK)
- title
- content
- meta_description
- image_url
- keyword_targets (JSONB)
- source_url
- created_at

---

# 4. BACKEND STRUCTURE

backend/
├── app/
│   ├── main.py
│   ├── core/
│   │   ├── config.py
│   │   ├── security.py
│   ├── db/
│   │   ├── session.py
│   │   ├── models.py
│   │   ├── base.py
│   ├── api/
│   │   ├── routes/
│   │   │   ├── auth.py
│   │   │   ├── blog.py
│   │   │   ├── workspace.py
│   ├── services/
│   │   ├── agent_pipeline.py
│   │   ├── scraper.py
│   │   ├── keyword_tool.py
│   ├── agents/
│       ├── orchestrator.py
│       ├── seo_agent.py
│       ├── aeo_agent.py
│       ├── geo_agent.py
│       ├── writer_agent.py
│       ├── validator.py

---

# 5. API ENDPOINTS

## AUTH

POST /auth/signup
{
  "email": "",
  "password": "",
  "brand_name": ""
}

POST /auth/login
- Sets JWT cookie

POST /auth/logout

---

## WORKSPACE

POST /workspace/generate
{
  "input": "URL or topic"
}

Response:
{
  "blog_id": "",
  "title": "",
  "content": "",
  "image_url": "",
  "meta_description": ""
}

---

## BLOGS

GET /blogs
GET /blogs/{id}

---

# 6. AGENT PIPELINE

## 1. Orchestrator
- Detect URL vs text
- Route pipeline

## 2. URL Scraper Tool
Returns:
{
  title,
  price,
  description,
  image
}

## 3. Keyword Tool
- Primary keyword
- Secondary keywords
- Long-tail keywords

## 4. SEO Agent
- Title structure
- Meta description
- Headings
- Keyword placement

## 5. AEO Agent
- FAQ section
- Direct answers
- Featured snippet formatting

## 6. GEO Agent
- Entity enrichment
- Authority signals
- Citation-friendly text

## 7. Blog Writer Agent
- Final blog assembly
- 1200–2000 words
- Structured formatting

## 8. Guardrail Validator
Checks:
- Word count >= 1200
- No hallucinations
- SEO structure valid

---

# 7. LLM ORCHESTRATION

if gemini fails:
    fallback to groq

---

# 8. FRONTEND STRUCTURE

app/
├── page.tsx
├── login/page.tsx
├── signup/page.tsx
├── workspace/page.tsx
├── blogs/page.tsx
├── blogs/[id]/page.tsx

---

# 9. CORE UI COMPONENTS

- Chat input (workspace)
- Blog cards (history)
- Blog detail page
- Loading state (single spinner)

---

# 10. SECURITY

- JWT HTTP-only cookies
- bcrypt password hashing
- Backend-only API keys
- CORS protection

---

# 11. ERROR HANDLING

Scraper fails → continue without URL data
Gemini fails → Groq fallback
Agent fails → retry once
Validator fails → regenerate

---

# 12. DEPLOYMENT

Frontend: Vercel
Backend: Railway / Render
DB: PostgreSQL (Supabase optional)

---

# 13. ENV VARIABLES

## Backend
DATABASE_URL=
JWT_SECRET=
GEMINI_API_KEY=
GROQ_API_KEY=

## Frontend
NEXT_PUBLIC_API_URL=

---

# 14. BUILD ORDER

1. Database
2. Auth system
3. Blog APIs
4. Agent pipeline
5. LLM fallback system
6. Frontend UI
7. Integration

---

# 15. DEFINITION OF DONE

- Auth working
- Blog generation works (topic + URL)
- Blogs stored and retrieved
- UI complete
- Fallback system working
- Guardrails enforced

