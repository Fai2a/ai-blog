# intent.md — AI Blog Generator SaaS Platform
## Master Project Intent Document

---

## 1. PROJECT OVERVIEW

**Project Name:** AI Blog Generator SaaS Platform  
**Type:** Multi-tenant B2B SaaS web application  
**Purpose:** Allow brands to sign up, log in, and generate fully SEO, AEO, and GEO optimised blog posts using a multi-agent AI pipeline.

When a brand pastes a product/website URL, the system silently scrapes it and generates a professional blog tailored to rank on Google and appear in AI-generated answers.

---

## 2. THE PROBLEM THIS SOLVES

Brands struggle to produce blog content that:

- Ranks on Google (SEO — Search Engine Optimisation)
- Gets featured in direct answer boxes and voice search (AEO — Answer Engine Optimisation)
- Gets cited by AI tools like ChatGPT, Gemini, and Perplexity (GEO — Generative Engine Optimisation)

Existing tools like Jasper, Copy.ai, and Surfer SEO address one or two of these dimensions. None addresses all three simultaneously with a structured agent pipeline.

This platform solves all three in one generation run.

---

## 3. WHO WILL USE THIS

**Primary users:**
- Brand marketing teams
- Content managers
- E-commerce businesses
- Digital agencies

**Usage pattern:**
- User signs up
- Inputs topic or URL
- Receives publish-ready blog

**Scale:**
- Dozens of clients initially
- Scaling to hundreds

**Access model:**
- Web-based SaaS
- Authentication required

---

## 4. CORE USER JOURNEY

### Step 1 — Discovery
User lands on marketing page and understands:
- platform value
- SEO/AEO/GEO concepts
- agent pipeline advantage

### Step 2 — Signup
- Email + password + brand name
- JWT token issued

### Step 3 — Login
- JWT stored in HTTP-only cookie
- Redirect to workspace

### Step 4 — Workspace

User experience:
- Gemini-style chat interface
- Input topic or URL

System behavior:
- Detect URL automatically
- Silent scraping (no UI exposure)
- Run agent pipeline:

Orchestrator → Scraper → Keyword → SEO → AEO → GEO → Writer → Validator

Output:
- Blog generated
- Saved in database
- Appears instantly in history

### Step 5 — Blog History

- Grid of blog cards
- Each card shows:
  - Image
  - Title
  - Date
  - Excerpt

### Step 6 — Blog Detail Page

- Full blog display
- Includes:
  - H1 title
  - Intro
  - H2/H3 sections
  - FAQ (AEO)
  - GEO-rich conclusion
  - Meta description

---

## 5. FEATURE LIST

### Authentication
- Signup
- Login
- JWT session
- Protected routes
- Logout

### Marketing Page
- Hero section
- SEO/AEO/GEO explanation
- Pipeline visualization
- Competitor comparison
- CTA section

### Workspace
- Chat-style UI
- Input field + send button
- URL auto-detection
- Silent scraping
- Single loading indicator
- Blog history access

### AI Blog Generation
- Orchestrator agent
- URL scraper tool
- Keyword research tool
- SEO agent
- AEO agent
- GEO agent
- Blog writer agent
- Guardrail validator
- Gemini primary LLM
- Groq fallback LLM

### Blog Storage
- PostgreSQL database
- Fields:
  - id
  - brand_id
  - title
  - content
  - meta_description
  - image_url
  - created_at
  - keyword_targets
  - source_url

### Blog UI
- Blog cards
- Blog detail page
- Brand-scoped data

---

## 6. NON-NEGOTIABLE RULES

- No raw scraped data shown
- No blogs under 1200 words
- Strict brand data isolation
- No API keys in frontend
- Gemini → Groq fallback mandatory
- No placeholder UI content
- No hallucinated product data

---

## 7. DIFFERENTIATION

- Full SEO + AEO + GEO coverage
- Multi-agent pipeline
- URL-to-blog automation
- Silent scraping
- LLM fallback system
- Brand-scoped history

---

## 8. SUCCESS CRITERIA

System is complete when:

- User can sign up and log in
- Blog generation works (topic + URL)
- Blogs are 1200+ words
- Blogs saved and retrievable
- Blog UI fully functional
- Fallback system works
- No cross-brand data access

---

## 9. CONSTRAINTS

- Server-side LLM calls only
- Gemini primary, Groq fallback
- OpenAI Agents SDK required
- PostgreSQL only
- Next.js App Router only
- FastAPI backend only
- JWT authentication only
- Guardrails mandatory

---

## 10. BUILD INSTRUCTIONS (FOR ANTIGRAVITY)

- Read spec.md for architecture
- Read skill-backend.md for backend
- Read skill-agent.md for AI system
- Read skill-frontend.md for UI

**Build Order:**
1. Backend
2. Agent Pipeline
3. Frontend

Do not skip validation layer.
Every defined component must be implemented.

