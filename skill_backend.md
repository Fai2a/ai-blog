# skill-backend.md — FastAPI Full Implementation Guide
## AI Blog Generator SaaS Platform

---

# 1. PURPOSE OF THIS FILE

This file defines the **complete backend implementation blueprint** for the AI Blog Generator SaaS.

It converts system design into:
- exact FastAPI structure
- working APIs
- database models
- authentication logic
- agent pipeline integration
- LLM fallback system

This is a **build-ready engineering guide**, not a concept document.

---

# 2. BACKEND STACK

- Python 3.11+
- FastAPI
- SQLAlchemy (ORM)
- PostgreSQL
- JWT (auth)
- Pydantic (validation)
- httpx (API calls)

---

# 3. CORE BACKEND PRINCIPLES

## 3.1 Rules
- All AI calls must be server-side only
- No business logic in routes
- Routes only call services
- Agents must be isolated modules
- Every request must be brand-scoped

---

# 4. PROJECT STRUCTURE

backend/

```
app/
├── main.py
├── core/
│   ├── config.py
│   ├── security.py
│   ├── exceptions.py
│
├── db/
│   ├── session.py
│   ├── base.py
│   ├── models.py
│
├── api/
│   ├── routes/
│   │   ├── auth.py
│   │   ├── workspace.py
│   │   ├── blogs.py
│
├── services/
│   ├── auth_service.py
│   ├── blog_service.py
│   ├── agent_service.py
│   ├── scraper_service.py
│
├── agents/
│   ├── orchestrator.py
│   ├── seo_agent.py
│   ├── aeo_agent.py
│   ├── geo_agent.py
│   ├── writer_agent.py
│   ├── validator_agent.py
│
├── tools/
│   ├── url_scraper.py
│   ├── keyword_tool.py
│
└── llm/
    ├── gemini_client.py
    ├── groq_client.py
    ├── router.py
```

---

# 5. DATABASE MODELS (SQLAlchemy)

## 5.1 Brand Model

```python
class Brand(Base):
    __tablename__ = "brands"

    id = Column(UUID, primary_key=True, default=uuid.uuid4)
    email = Column(String, unique=True, nullable=False)
    password_hash = Column(String, nullable=False)
    brand_name = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
```

---

## 5.2 Blog Model

```python
class Blog(Base):
    __tablename__ = "blogs"

    id = Column(UUID, primary_key=True, default=uuid.uuid4)
    brand_id = Column(UUID, ForeignKey("brands.id"))

    title = Column(String)
    content = Column(Text)
    meta_description = Column(String)
    image_url = Column(String)

    keyword_targets = Column(JSON)
    source_url = Column(String, nullable=True)

    created_at = Column(DateTime, default=datetime.utcnow)
```

---

# 6. AUTH SYSTEM

## 6.1 Password Hashing

```python
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str):
    return pwd_context.hash(password)

def verify_password(password, hashed):
    return pwd_context.verify(password, hashed)
```

---

## 6.2 JWT Creation

```python
import jwt
from datetime import datetime, timedelta

SECRET_KEY = "SECRET"


def create_token(data: dict):
    payload = data.copy()
    payload["exp"] = datetime.utcnow() + timedelta(days=7)
    return jwt.encode(payload, SECRET_KEY, algorithm="HS256")
```

---

## 6.3 Auth Middleware

- Extract JWT from HTTP-only cookie
- Decode token
- Attach `brand_id` to request context

---

# 7. API ROUTES

---

## 7.1 Auth Routes

### POST /auth/signup

```python
@router.post("/signup")
def signup(data: SignupSchema):
    hashed = hash_password(data.password)
    brand = Brand(...)
    save(brand)
    return {"message": "created"}
```

---

### POST /auth/login

- verify password
- return JWT cookie

---

## 7.2 Workspace Route (MAIN)

### POST /workspace/generate

```python
@router.post("/generate")
def generate_blog(request: Request, data: InputSchema):
    brand_id = request.state.brand_id
    return AgentService.run_pipeline(data.input, brand_id)
```

---

## 7.3 Blog Routes

### GET /blogs
- return brand-specific blogs

### GET /blogs/{id}
- verify ownership

---

# 8. AGENT PIPELINE (CORE SYSTEM)

## 8.1 Orchestrator

```python
def run_pipeline(input_text, brand_id):

    context = {}

    if is_url(input_text):
        context["scraped"] = scrape_url(input_text)

    context["keywords"] = keyword_tool(input_text)

    seo = seo_agent(context)
    aeo = aeo_agent(context)
    geo = geo_agent(context)

    blog = writer_agent(seo, aeo, geo, context)

    validated = validator_agent(blog)

    if not validated:
        return run_pipeline(input_text, brand_id)

    save_blog(validated, brand_id)
    return validated
```

---

# 9. URL SCRAPER TOOL

```python
def scrape_url(url):
    try:
        html = httpx.get(url)
        return {
            "title": extract_title(html),
            "price": extract_price(html),
            "description": extract_desc(html),
            "image": extract_image(html)
        }
    except:
        return None
```

---

# 10. SEO AGENT

Outputs:
```json
{
  "title": "",
  "meta": "",
  "headings": [],
  "keywords": []
}
```

---

# 11. AEO AGENT

Adds:
- FAQ section
- Direct answers
- Featured snippet format paragraphs

---

# 12. GEO AGENT

Adds:
- entity-rich language
- citation-style phrasing
- authority signals

---

# 13. WRITER AGENT

- merges all outputs
- produces:
  - 1200–2000 word blog
  - structured markdown

---

# 14. VALIDATOR AGENT (CRITICAL)

Checks:

- word_count >= 1200
- no hallucinated product data
- SEO structure exists
- FAQ exists

```python
if invalid:
    return False
```

---

# 15. LLM ROUTER (GEMINI → GROQ)

```python
def call_llm(prompt):
    try:
        return gemini(prompt)
    except:
        return groq(prompt)
```

---

# 16. BLOG STORAGE

```python
def save_blog(blog, brand_id):
    db.add(Blog(
        brand_id=brand_id,
        title=blog["title"],
        content=blog["content"],
        meta_description=blog["meta"],
        image_url=blog["image"],
        keyword_targets=blog["keywords"]
    ))
```

---

# 17. ERROR HANDLING RULES

| Issue | Handling |
|------|--------|
| Scraper fails | continue without URL data |
| LLM fails | fallback |
| Agent fails | retry once |
| Validator fails | regenerate |

---

# 18. SECURITY RULES

- JWT required on all protected routes
- brand_id isolation enforced
- no API keys in frontend

---

# 19. PERFORMANCE RULES

- async FastAPI endpoints
- cached keyword results (future optimization)
- minimal LLM calls per request

---

# 20. COMPLETION CHECK

Backend is complete when:

- signup/login works
- JWT auth works
- blog generation pipeline works end-to-end
- blogs stored per brand
- fallback LLM works
- validator blocks bad outputs

