# skill-agent.md — AI Agent Pipeline Implementation Guide
## AI Blog Generator SaaS Platform

---

# 1. PURPOSE OF THIS FILE

This document defines the **complete multi-agent system design** for the AI Blog Generator SaaS platform.

It includes:
- Agent responsibilities
- Input/output contracts
- Prompt engineering
- Orchestration logic
- Tool usage
- LLM routing (Gemini → Groq)
- Guardrails and validation rules

This is the **brain of the system**.

---

# 2. CORE PRINCIPLE

The system is NOT a single LLM call.
It is a **multi-agent pipeline with controlled state passing**.

Each agent:
- receives structured input
- returns structured output
- never modifies other agent output directly

---

# 3. AGENT PIPELINE FLOW

```
INPUT (Topic or URL)
   ↓
Orchestrator Agent
   ↓
URL Scraper (optional)
   ↓
Keyword Agent
   ↓
SEO Agent
   ↓
AEO Agent
   ↓
GEO Agent
   ↓
Writer Agent
   ↓
Validator Agent
   ↓
FINAL BLOG
```

---

# 4. SHARED STATE OBJECT (CRITICAL)

All agents operate on a shared context object:

```json
{
  "input": "",
  "is_url": false,
  "scraped_data": {},
  "keywords": {},
  "seo": {},
  "aeo": {},
  "geo": {},
  "draft_blog": "",
  "final_blog": ""
}
```

---

# 5. ORCHESTRATOR AGENT

## Role
Routes input and controls pipeline execution.

## Prompt
```
You are an orchestrator agent.
Your job is to:
1. Detect whether input is a URL or topic
2. Decide pipeline steps
3. Ensure correct execution order
Return structured JSON only.
```

## Output
```json
{
  "is_url": true/false,
  "next_step": "scraper | keyword"
}
```

---

# 6. URL SCRAPER TOOL (NOT AN LLM AGENT)

## Input
- URL

## Output
```json
{
  "title": "",
  "price": "",
  "description": "",
  "images": [],
  "raw_html_summary": ""
}
```

## Rule
- NEVER expose raw HTML to LLM
- Only structured fields

---

# 7. KEYWORD AGENT

## Role
Generate SEO strategy keywords

## Prompt
```
You are an SEO keyword strategist.
Generate:
- primary keyword
- secondary keywords (5-10)
- long-tail keywords (5-10)
- search intent classification
Return JSON only.
```

## Output
```json
{
  "primary_keyword": "",
  "secondary_keywords": [],
  "long_tail_keywords": [],
  "search_intent": "informational | transactional | navigational"
}
```

---

# 8. SEO AGENT

## Role
Structure blog for Google ranking

## Prompt
```
You are an expert SEO content strategist.
Your job:
- Create SEO optimized structure
- Generate title
- Generate meta description
- Create heading structure (H1-H3)
- Ensure keyword placement strategy
Return JSON only.
```

## Output
```json
{
  "title": "",
  "meta_description": "",
  "headings": [
    "H1",
    "H2",
    "H2"
  ],
  "keyword_usage_plan": ""
}
```

---

# 9. AEO AGENT (ANSWER ENGINE OPTIMIZATION)

## Role
Optimize for Google snippets + voice search + AI answers

## Prompt
```
You are an AEO expert.
Your job:
- Create FAQ section
- Create direct answer paragraphs
- Optimize for featured snippets
- Make content answer-like
Return JSON only.
```

## Output
```json
{
  "faq": [
    {"q": "", "a": ""}
  ],
  "snippet_paragraphs": [""],
  "voice_search_answers": [""]
}
```

---

# 10. GEO AGENT (GENERATIVE ENGINE OPTIMIZATION)

## Role
Make content AI-citable (ChatGPT, Gemini, Perplexity)

## Prompt
```
You are a GEO optimization expert.
Your job:
- Add entity-rich language
- Improve factual authority tone
- Make content AI-citation friendly
- Avoid hallucinated facts
Return JSON only.
```

## Output
```json
{
  "entity_enhancements": [],
  "authority_signals": [],
  "citation_friendly_sentences": []
}
```

---

# 11. WRITER AGENT (CORE GENERATOR)

## Role
Combine all agent outputs into full blog

## Prompt
```
You are a professional blog writer.
You MUST:
- Use SEO structure
- Use AEO FAQ section
- Use GEO enhancements
- Produce 1200–2000 words
- Be human-like and engaging
Return FINAL blog in markdown only.
```

## Output
```
STRING (FULL BLOG)
```

---

# 12. VALIDATOR AGENT (CRITICAL GUARDRAIL)

## Role
Ensure blog quality before saving

## Checks
- Word count >= 1200
- SEO structure exists
- FAQ exists
- No hallucinated product data
- No missing sections

## Prompt
```
You are a strict content validator.
Check if blog meets all requirements.
Return:
VALID or INVALID + reasons
```

## Output
```json
{
  "status": "VALID | INVALID",
  "issues": []
}
```

---

# 13. LLM ROUTING LOGIC

## Rule
- Always try Gemini first
- If quota error → switch to Groq

```python
if gemini_fails:
    use_groq()
```

---

# 14. STRUCTURED OUTPUT ENFORCEMENT

All agents MUST:
- return JSON (except Writer Agent)
- never return mixed text
- never add explanations

---

# 15. ERROR RECOVERY STRATEGY

| Failure | Action |
|--------|--------|
| Agent output invalid | retry once |
| Validator fails | regenerate writer agent |
| Scraper fails | continue without URL |
| LLM fails | fallback model |

---

# 16. PERFORMANCE RULES

- Minimize LLM calls (1 per agent max)
- Cache keyword results (future optimization)
- Avoid re-running SEO if unchanged input

---

# 17. SECURITY RULES

- Never expose raw scraped HTML
- Never expose API keys
- Never pass brand_id to LLM
- Strict input sanitization for URLs

---

# 18. COMPLETION CRITERIA

Agent system is complete when:
- Orchestrator routes correctly
- Each agent returns valid JSON
- Writer produces full blog
- Validator blocks bad outputs
- Pipeline runs end-to-end without manual intervention

