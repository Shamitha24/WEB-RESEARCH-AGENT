# Web Research Agent  
**AI-powered web researcher using Firecrawl + Claude (Anthropic)**

Searches the web → scrapes clean Markdown → summarizes the latest news instantly using **Claude Sonnet 4**.

Works perfectly — tested and fully functional on **November 24, 2025**

![Demo](WEB-RESEARCH-AGENT-SS.png)

### Features
- Real-time web search via **Firecrawl** (bypasses CAPTCHAs & JS rendering)
- Clean Markdown extraction from top results
- Intelligent summarization with **Claude Sonnet 4** (2025 model)
- Zero setup scraping — no Selenium, no browser headaches
- Safe & clean code (no API keys in repo)

### How to Run

```bash
# 1. Clone and enter
git clone https://github.com/Shamitha24/WEB-RESEARCH-AGENT.git
cd WEB-RESEARCH-AGENT

# 2. Set up virtual environment
python3 -m venv venv_py312
source venv_py312/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Add your API keys
cp .env.example .env
# → Edit .env and paste your real keys

# 5. Run the agent!
python web_researcher.py
