import httpx
from bs4 import BeautifulSoup
import json

url = "https://www.haierappliances.com/appliance/9-8-Cu-Ft-Top-Freezer-Refrigerator-HA10TG21SW"
with httpx.Client() as client:
    response = client.get(url, follow_redirects=True, timeout=10.0, headers={"User-Agent": "Mozilla/5.0"})
    soup = BeautifulSoup(response.text, 'html.parser')
    
    og_image = soup.find("meta", attrs={"property": "og:image"})
    print("og:image:", og_image.get("content") if og_image else "Not found")
    
    # Check for other meta images
    twitter_img = soup.find("meta", attrs={"name": "twitter:image"})
    print("twitter:image:", twitter_img.get("content") if twitter_img else "Not found")
    
    # Check for product image schemas
    schemas = soup.find_all("script", type="application/ld+json")
    for s in schemas:
        if "ImageObject" in s.text or "Product" in s.text or "image" in s.text:
            print("Schema found:")
            # Just print first 100 chars to not clutter
            print(s.text[:200])

    # Check for main img tags
    imgs = soup.find_all("img")
    for img in imgs[:5]:
        print("img:", img.get("src"))
