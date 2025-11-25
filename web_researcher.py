# web_researcher.py
import os
import time
from firecrawl import Firecrawl           # Latest SDK (2025)
from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()

# === Load API Keys ===
FIRECRAWL_API_KEY = os.getenv("FIRECRAWL_API_KEY")
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")

if not FIRECRAWL_API_KEY:
    raise ValueError("Please add FIRECRAWL_API_KEY=fc-... to your .env file")
if not ANTHROPIC_API_KEY:
    raise ValueError("Please add ANTHROPIC_API_KEY=sk-ant-... to your .env file")

# === Initialize Clients ===
firecrawl = Firecrawl(api_key=FIRECRAWL_API_KEY)
anthropic = Anthropic(api_key=ANTHROPIC_API_KEY)


def research(query: str):
    print(f"\n🔍 Searching the web for: {query}\n")

    # Step 1: Search top results
    try:
        search_results = firecrawl.search(query)
        urls = [item.url for item in search_results.web][:6]  # top 6 URLs
    except Exception as e:
        print(f"Search failed: {e}")
        return

    if not urls:
        print("No URLs found.")
        return

    print("Found URLs:")
    for url in urls:
        print(f" → {url}")

    # Step 2: Scrape each URL as Markdown
    print("\n🌐 Scraping pages...\n")
    documents = []

    for i, url in enumerate(urls, 1):
        try:
            print(f"   [{i}/{len(urls)}] Scraping {url}")
            doc = firecrawl.scrape(url=url, formats=["markdown"])  # returns Document object
            markdown = getattr(doc, "markdown", "")  # use attribute, not .get()
            if markdown and len(markdown) > 500:
                documents.append(f"\n--- From: {url} ---\n{markdown[:14000]}")
                print(f"       Success: {len(markdown)} chars")
            else:
                print(f"       Warning: Empty or short content")
        except Exception as e:
            print(f"       Error scraping {url}: {e}")
        time.sleep(1)  # polite crawling

    if not documents:
        print("No content scraped from supported sites.")
        return

    combined_text = "\n\n".join(documents)[:42_000]  # limit tokens

    # Step 3: Summarize with Claude
    print("\n🧠 Summarizing with Claude...\n")
    prompt = f"""
Today's date: November 24, 2025

You are an expert researcher. Summarize the absolute latest news about: "{query}"

Here is fresh web content:

<content>
{combined_text}
</content>

Return ONLY this format — no intro, no extra text:

**Latest News: {query} – November 24, 2025**

• Key point 1 (source.com)
• Key point 2 (source.com)
• ...
"""

    try:
        response = anthropic.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=1000,
            temperature=0.2,
            messages=[{"role": "user", "content": prompt}]
        )
        print("\n" + "="*70)
        print("FINAL SUMMARY")
        print("="*70)
        print(response.content[0].text.strip())
        print("="*70 + "\n")

    except Exception as e:
        print(f"Claude failed: {e}")


# === Run Agent ===
if __name__ == "__main__":
    topic = input("Enter a topic to research: ").strip()
    if topic:
        research(topic)
    else:
        print("No topic entered.")
