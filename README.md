# 🧠 Multi-Agent Researcher

A modular, command-line research assistant built with **LangChain**, **Mistral AI**, and **Tavily Search**. It uses a pipeline of autonomous agents to search the web, scrape relevant sources, write a structured research report, and critique it — all from a single topic.

---

## 🚀 Features

- **Search Agent** — Searches the web for recent, reliable information using the Tavily Search API.
- **Reader Agent** — Scrapes the most relevant URL from search results for deeper content using BeautifulSoup.
- **Writer Chain** — Generates a detailed, structured research report (Introduction, Key Findings, Conclusion, Sources).
- **Critic Chain** — Reviews and scores the report (X/10), lists strengths, areas to improve, and a verdict.
- **CLI Interface** — Run with a topic via `--topic` or enter it interactively.
- **Environment-based configuration** — API keys loaded from a `.env` file (never committed).

---

## 📁 Project Structure

```
Multi-Agent-Researcher/
├── agents.py          # Agent definitions (search, reader) + writer & critic chains
├── pipeline.py        # Orchestrates the 4-step research pipeline; CLI entry point
├── tools.py           # LangChain tools: web_search (Tavily) and scrape_url (BeautifulSoup)
├── requirements.txt   # Python dependencies
├── .env.example       # Example environment variables template
├── .gitignore         # Ignores .env, __pycache__, .venv
└── README.md          # This file
```

---

## 🛠 Prerequisites

- **Python 3.9+** (recommended 3.10 or newer)
- **Tavily API Key** — Sign up at [tavily.com](https://tavily.com) and create an API key
- **Mistral AI API Key** — Sign up at [console.mistral.ai](https://console.mistral.ai) and create an API key

---

## 📦 Installation & Setup

Follow these steps to run the project on any machine.

### 1. Clone the repository

```bash
git clone https://github.com/SumerManer-17/Multi-Agent-Researcher.git
cd Multi-Agent-Researcher
```

### 2. Create a virtual environment (recommended)

```bash
# Using venv (built-in)
python -m venv .venv

# Activate it
# Windows (PowerShell):
.\.venv\Scripts\Activate.ps1

# Windows (Command Prompt):
.venv\Scripts\activate.bat

# macOS / Linux:
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Configure environment variables

The project requires two API keys that must **not** be committed to git.

Create a `.env` file in the project root:

```bash
# Windows (PowerShell):
type nul > .env

# macOS / Linux:
touch .env
```

Add your keys:

```env
TAVILY_API_KEY=your_tavily_api_key_here
MISTRAL_API_KEY=your_mistral_api_key_here
```

> 🔒 The `.env` file is listed in `.gitignore` and will never be uploaded. Never share your real API keys.

A sample template is provided as `.env.example` (copy it to `.env` and fill in your keys).

---

## ▶️ Running the Project

### Option A: Pass a topic directly

```bash
python pipeline.py --topic "The impact of artificial intelligence on healthcare"
```

### Option B: Interactive mode

```bash
python pipeline.py
```

You will be prompted to enter a research topic.

### Example output

```
==================================================
Step1 - Searching for information...
==================================================

 search result  ...

==================================================
Step2 - Reading and scraping URLs...
==================================================

 scraped content  ...

==================================================
Step3 - Writing the research report...
==================================================

 Final report  ...

==================================================
Step4 - Critiquing the research report...
==================================================

 critic report  ...
```

The pipeline prints each step's output to the console.

---

## 🧪 Example Usage

```bash
python pipeline.py --topic "Renewable energy trends in 2024"
python pipeline.py --topic "Quantum computing applications in cryptography"
```

---

## ⚙️ How It Works

| Step | Component | Responsibility |
|------|-----------|----------------|
| 1 | **Search Agent** | Queries Tavily for recent info on the topic; returns titles, URLs, and snippets |
| 2 | **Reader Agent** | Selects the most relevant URL and scrapes clean text content from it |
| 3 | **Writer Chain** | Combines search + scraped content into a structured research report |
| 4 | **Critic Chain** | Scores the report (X/10), lists strengths, weaknesses, and a verdict |

All components are powered by the **Mistral Large** model via `langchain-mistralai`.

---

## 🔐 Security Notes

- API keys are stored in `.env`, which is **gitignored** and excluded from commits.
- Do **not** commit `.env`, `.venv/`, or `__pycache__/`.
- If you accidentally commit a real API key, revoke/rotate it immediately.

---

## 📄 License

This project is open-source and available under the MIT License.

---

## 🙋‍♂️ Author

**SumerManer-17** — [GitHub](https://github.com/SumerManer-17)
