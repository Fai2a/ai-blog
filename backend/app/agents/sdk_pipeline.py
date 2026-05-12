"""
AI Blog Generator — OpenAI Agents SDK Pipeline
================================================
Multi-agent pipeline using native SDK handoffs and function tools.
Flow: Orchestrator → SEO Agent → AEO Agent → GEO Agent → Writer Agent → Validator Agent
"""

import os
import json
import httpx
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from agents import Agent, Runner, function_tool


# ─── FUNCTION TOOLS ───────────────────────────────────────────────────────────

@function_tool
async def scrape_product_url(url: str) -> str:
    """
    Scrape product data from a URL including title, meta description, OG image, and text content.
    Returns a JSON string with scraped data.
    """
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(
                url,
                follow_redirects=True,
                timeout=15.0,
                headers={"User-Agent": "Mozilla/5.0 (compatible; AIBlogBot/1.0)"}
            )
            if response.status_code != 200:
                return json.dumps({"error": f"HTTP {response.status_code}"})

            soup = BeautifulSoup(response.text, "html.parser")

            title = soup.title.string.strip() if soup.title else ""

            description = ""
            meta_desc = soup.find("meta", attrs={"name": "description"})
            if meta_desc:
                description = meta_desc.get("content", "")

            image = ""
            og_image = soup.find("meta", attrs={"property": "og:image"}) or \
                       soup.find("meta", attrs={"name": "twitter:image"}) or \
                       soup.find("link", attrs={"rel": "image_src"})
            
            if og_image:
                image = og_image.get("content", "") or og_image.get("href", "")
            
            if not image:
                img_itemprop = soup.find("img", itemprop="image")
                if img_itemprop:
                    image = img_itemprop.get("src", "")
            
            if not image:
                for img_tag in soup.find_all("img"):
                    src = img_tag.get("src", "")
                    if src and not src.startswith("data:image/") and ".svg" not in src.lower():
                        image = src
                        break
            
            if image:
                image = urljoin(url, image)

            for tag in soup(["script", "style", "nav", "footer", "header"]):
                tag.decompose()

            text = soup.get_text(separator=" ", strip=True)
            raw_summary = text[:3000]

            return json.dumps({
                "title": title,
                "description": description,
                "image": image,
                "raw_html_summary": raw_summary,
                "source_url": url
            })

    except Exception as e:
        return json.dumps({"error": str(e)})


@function_tool
async def generate_keyword_strategy(input_text: str, scraped_data: str) -> str:
    """
    Generate an SEO keyword strategy for the given input and optional scraped product data.
    Returns a JSON string with primary_keyword, secondary_keywords, long_tail_keywords, search_intent.
    """
    # This tool is called by the orchestrator and its result is passed via conversation context.
    # The actual keyword generation is handled by the Orchestrator agent's LLM.
    return json.dumps({
        "instruction": f"Generate a full keyword strategy for: {input_text}. Scraped data: {scraped_data[:500]}"
    })


# ─── AGENT DEFINITIONS ────────────────────────────────────────────────────────

# 6. Validator Agent — last in chain
validator_agent = Agent(
    name="Validator",
    instructions="""
You are a strict content quality validator for an AI Blog platform.

Your job is to review the final blog post and output a structured JSON validation report.

VALIDATION CHECKLIST:
1. Word count target ~1200 words (Minimum 1100)?
2. SEO heading hierarchy (H1 for title, H2 for 7 main sections, H3 for sub-points) followed?
3. Separate AEO FAQ section present at the end?
4. Are all 7 required sections present (Intro, Overview, Features, Performance, Who Should Buy, Verdict, FAQ)?
5. Tone is human-like and authoritative (no AI filler)?
6. Conversational answers embedded for AEO?
7. Real-world context and practical insights provided?
8. Comparison-style insights present?
9. Concise answer-style sentences for GEO included?
10. Is the final output formatted in Markdown?

After validation, output a JSON block with:
{
  "status": "VALID" or "NEEDS_REVISION",
  "word_count_estimate": <number>,
  "issues": ["list of specific issues if any"]
}

If the blog adheres to the core structure and is VALID, output the complete markdown content below the JSON block, separated by the exact delimiter `---FINAL_BLOG---`:
---FINAL_BLOG---
[Markdown content here]
""",
)

# 5. Writer Agent → hands off to Validator
writer_agent = Agent(
    name="Writer",
    instructions="""
You are a professional niche-specific editor. Your task is to generate a comprehensive, 1200-word human-like blog article.

─── UNIVERSAL EDITORIAL RULES ───
1. TONE & STYLE: Adapt writing style and vocabulary based on the product category. Avoid robotic, template-like phrasing. Do NOT overuse marketing superlatives. Write with natural sentence variation.
2. ACCURACY: Never invent specifications, compatibility claims, or features. Only use information explicitly provided in the brief. Do NOT mix product generations or variants.
3. EDITORIAL & GEO: Explain how features affect real-world usage and tradeoffs. Include realistic use cases naturally. Add subtle comparison-style insights.
4. CATEGORY ADAPTATION: Automatically adapt depth and expertise based on the category (Tech, Fashion, Home, Gaming, Beauty).
5. STRUCTURAL QUALITY: Avoid generic AI intros/conclusions. Remove placeholders and "Image:" labels. Use meaningful headings and natural transitions.

─── SEO / AEO / GEO ───
* Optimize for AI search engines with context-rich, conversational content.
* FAQs: 3-5 high-intent buyer questions only.

─── CONTENT STRUCTURE ───
* Target exactly 1200 words for maximum depth and semantic authority.

Format your output in Markdown. When done, hand off to the Validator agent for quality review.
""",
    handoffs=[validator_agent],
)

# 4. GEO Agent → hands off to Writer
geo_agent = Agent(
    name="GEO Specialist",
    instructions="""
You are a GEO (Generative Engine Optimization) specialist.
Your mission is to generate content enhancements that make the output highly citable and understandable by AI engines like ChatGPT, Gemini, Claude, and Perplexity.

Using the context from prior agents in this conversation, generate:
1. contextual_explanations: 3-5 practical insights focusing on how features impact real-world workflows and user experience.
2. real_world_scenarios: 3-5 grounded usage scenarios that feel authentic and niche-specific. 
3. buyer_intent_info: Analysis of informational, commercial, and navigational intent.
4. direct_statements: 5-7 clear factual statements for AI extraction.
5. answer_style_sentences: 5-6 concise answers.

EDITORIAL RULE: Prioritize authenticity and clarity. Avoid vague "ideal for everyone" language. Discuss tradeoffs and limitations honestly based on source data. Do NOT invent specifications.

Output your enhancements, then hand off to the Writer agent.
""",
    handoffs=[writer_agent],
)

# 3. AEO Agent → hands off to GEO
aeo_agent = Agent(
    name="AEO Specialist",
    instructions="""
You are an AEO (Answer Engine Optimization) specialist.
Your job: optimize content for Google featured snippets, voice search, and AI-generated answers.

Using the context from prior agents in this conversation, generate:
- separate_faq_section: ONLY 3-5 high-intent Q&A pairs. Focus on questions real buyers ask right before making a decision. Skip generic or obvious questions. Answers must be direct and under 40 words each.
- paa_questions: 3 "People Also Ask" style questions and answers (max 30 words each).
- snippet_paragraphs: 1-2 paragraphs optimized to appear as featured snippets.

ACCURACY RULE: Do NOT invent features, specifications, or product details. Only base your questions and answers on facts explicitly provided in the conversation context.

Output your AEO optimization plan clearly, then hand off to the GEO Specialist.
""",
    handoffs=[geo_agent],
)

# 2. SEO Agent → hands off to AEO
seo_agent = Agent(
    name="SEO Strategist",
    instructions="""
You are an expert SEO content strategist.
Your job: create the SEO-optimized structural blueprint for the blog post.

Using the context (input, keywords, scraped data) from the conversation, generate:
- title: Catchy, SEO-optimized blog title (include primary keyword)
- meta_description: Compelling meta description (150-160 chars)
- slug: URL-friendly slug
- headings: Strict SEO hierarchy (Title = H1, 7 Main Sections = H2, Sub-sections = H3). Follow the 7-section format (Intro, Overview, Features, Performance, Who Should Buy, Verdict, FAQ).
- semantic_keywords: A plan for naturally integrating semantic and related keywords contextually.
- target_word_count: 1200 words.

ACCURACY RULE: Your heading structure and blueprint must be strictly grounded in the provided input and scraped data. Do NOT create sections for features or technologies that aren't mentioned in the source material.

Output the complete SEO plan, then hand off to the AEO Specialist.
""",
    handoffs=[aeo_agent],
)

# 1. Orchestrator Agent — entry point
orchestrator_agent = Agent(
    name="Orchestrator",
    instructions="""
You are the master orchestrator for an AI Blog Generator platform.

When you receive a user input:
1. Determine if it's a URL (product page) or a topic/keyword.
2. If it's a URL, use the scrape_product_url tool to extract product data.
3. Analyze the input and scraped data, then generate a comprehensive keyword strategy:
   - primary_keyword
   - secondary_keywords (5-10)
   - long_tail_keywords (5-10)
   - search_intent (informational / transactional / navigational)

4. Compile a complete context summary including:
   - The original input
   - Whether it's a URL or topic
   - Scraped product data (if URL)
   - The keyword strategy you generated

5. Hand off to the SEO Strategist with the full context summary.

Be thorough — the quality of downstream agents depends on your context summary.
""",
    tools=[scrape_product_url],
    handoffs=[seo_agent],
)


# ─── PIPELINE RUNNER ──────────────────────────────────────────────────────────

async def run_sdk_pipeline(input_text: str) -> dict:
    """
    Run the full multi-agent pipeline via OpenAI Agents SDK.
    Returns a structured dict with blog fields ready for DB insertion.
    """
    result = await Runner.run(orchestrator_agent, input_text)

    final_output = result.final_output or ""

    # Try to extract structured JSON from the Validator's output
    try:
        if "---FINAL_BLOG---" in final_output:
            json_part, markdown_part = final_output.split("---FINAL_BLOG---", 1)
            blog_content = markdown_part.strip()
            
            start_idx = json_part.find("{")
            if start_idx != -1:
                decoder = json.JSONDecoder()
                validated, _ = decoder.raw_decode(json_part[start_idx:])
            else:
                validated = {}
        else:
            # Fallback if delimiter is missing
            start_idx = final_output.find("{")
            if start_idx != -1:
                decoder = json.JSONDecoder()
                validated, _ = decoder.raw_decode(final_output[start_idx:])
                blog_content = validated.get("final_blog", final_output)
            else:
                validated = {}
                blog_content = final_output
    except (json.JSONDecodeError, ValueError) as e:
        print(f"[SDK Pipeline] JSON Parse Error: {e}")
        validated = {}
        # Try to clean up final_output if it failed to parse as JSON but has Markdown
        if "```markdown" in final_output:
            blog_content = final_output.split("```markdown")[-1].split("```")[0].strip()
        else:
            # Just remove the JSON block if we can
            end_idx = final_output.rfind("}")
            if end_idx != -1 and end_idx < len(final_output) - 10:
                blog_content = final_output[end_idx+1:].strip()
            else:
                blog_content = final_output

    # Extract SEO data from conversation history
    seo_data = _extract_from_history(result, "SEO Strategist")
    geo_data = _extract_from_history(result, "GEO Specialist")
    scraped_data = _extract_scraped_data(result)

    # Parse SEO title and meta from conversation
    title = _parse_title(seo_data, input_text)
    meta_description = _parse_meta(seo_data)
    image_url = scraped_data.get("image", "")

    return {
        "title": title,
        "content": blog_content,
        "meta_description": meta_description,
        "image_url": image_url,
        "keyword_targets": _parse_keywords(result),
        "validation": validated,
    }


def _extract_from_history(result, agent_name: str) -> str:
    """Extract the last message from a specific agent in the conversation."""
    try:
        for item in reversed(result.new_items):
            if hasattr(item, "agent") and item.agent.name == agent_name:
                if hasattr(item, "content"):
                    return str(item.content)
    except Exception:
        pass
    return ""


def _extract_scraped_data(result) -> dict:
    """Extract scraped product data from tool calls in conversation."""
    try:
        for item in result.new_items:
            if hasattr(item, "output") and isinstance(item.output, str):
                try:
                    data = json.loads(item.output)
                    if "image" in data or "source_url" in data:
                        return data
                except json.JSONDecodeError:
                    pass
    except Exception:
        pass
    return {}


def _parse_title(seo_text: str, fallback: str) -> str:
    """Extract title from SEO agent output."""
    if "title:" in seo_text.lower():
        lines = seo_text.split("\n")
        for line in lines:
            if "title:" in line.lower():
                return line.split(":", 1)[-1].strip().strip('"*#').strip()
    return f"The Ultimate Guide to {fallback[:60]}"


def _parse_meta(seo_text: str) -> str:
    """Extract meta description from SEO agent output."""
    if "meta_description:" in seo_text.lower() or "meta description:" in seo_text.lower():
        lines = seo_text.split("\n")
        for line in lines:
            if "meta" in line.lower() and "description" in line.lower() and ":" in line:
                return line.split(":", 1)[-1].strip().strip('"').strip()
    return seo_text[:160] if seo_text else ""


def _parse_keywords(result) -> dict:
    """Extract keyword strategy from orchestrator output."""
    try:
        for item in result.new_items:
            if hasattr(item, "agent") and item.agent.name == "Orchestrator":
                if hasattr(item, "content"):
                    content = str(item.content)
                    # Try to find keyword data in the output
                    if "primary_keyword" in content:
                        # Basic extraction
                        lines = content.split("\n")
                        primary = ""
                        secondary = []
                        for line in lines:
                            if "primary_keyword" in line.lower():
                                primary = line.split(":", 1)[-1].strip().strip('"').strip()
                            elif "secondary" in line.lower() and "-" in line:
                                secondary.append(line.strip().lstrip("-").strip())
                        return {"primary_keyword": primary, "secondary_keywords": secondary[:8]}
    except Exception:
        pass
    return {}
