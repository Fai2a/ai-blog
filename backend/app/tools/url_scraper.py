import httpx
from bs4 import BeautifulSoup
from urllib.parse import urljoin

class URLScraper:
    @staticmethod
    async def scrape(url: str):
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(url, follow_redirects=True, timeout=10.0)
                if response.status_code != 200:
                    return {"error": "Failed to fetch URL"}
                
                soup = BeautifulSoup(response.text, 'html.parser')
                
                # Basic extraction
                title = soup.title.string if soup.title else ""
                
                # Try to get meta description
                description = ""
                meta_desc = soup.find("meta", attrs={"name": "description"})
                if meta_desc:
                    description = meta_desc.get("content", "")
                
                # Try to get an image (og:image)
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
                
                # Extract some text content
                # We remove script and style elements
                for script in soup(["script", "style"]):
                    script.decompose()
                
                text = soup.get_text(separator=' ', strip=True)
                # Take first 2000 chars for the LLM to process
                raw_summary = text[:2000]
                
                return {
                    "title": title,
                    "description": description,
                    "image": image,
                    "raw_html_summary": raw_summary
                }
        except Exception as e:
            print(f"Scraping error: {e}")
            return {"error": str(e)}
