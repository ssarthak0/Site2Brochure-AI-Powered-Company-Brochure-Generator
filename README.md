# Site2Brochure — AI-Powered Company Brochure Generator

Turn any company website into a short, snarky markdown summary using AI.

This project scrapes a URL, extracts the main page text, and sends it to **Google Gemini** through the **OpenAI Python library** (Gemini's OpenAI-compatible API).

## Features

- Fetches and parses website content with BeautifulSoup
- Strips scripts, styles, and other non-content elements
- Generates a humorous markdown summary via Gemini
- Simple CLI — enter a URL and get a summary

## Prerequisites

- [Python 3.10+](https://www.python.org/downloads/)
- [uv](https://docs.astral.sh/uv/) (recommended) or pip
- A [Gemini API key](https://aistudio.google.com/apikey)

## Setup

1. **Clone the repository**

   ```bash
   git clone https://github.com/YOUR_USERNAME/Site2Brochure-AI-Powered-Company-Brochure-Generator.git
   cd Site2Brochure-AI-Powered-Company-Brochure-Generator
   ```

2. **Install dependencies**

   ```bash
   uv sync
   ```

3. **Configure environment variables**

   Copy the example env file and add your API key:

   ```bash
   cp .env.example .env
   ```

   Edit `.env`:

   ```env
   GEMINI_API_KEY=your_gemini_api_key_here
   GEMINI_MODEL=gemini-2.0-flash
   ```

## Usage

Run the summarizer:

```bash
uv run python solution.py
```

Enter a URL when prompted. The app will fetch the page and print a markdown summary.

Example:

```text
Enter a URL to summarize: https://example.com

Fetching and summarizing...

# Example.com — Where Dreams Go to Load
...
```

## Project structure

```text
.
├── solution.py      # Main app — Gemini summarization via OpenAI library
├── scraper.py       # Website fetching and HTML parsing
├── pyproject.toml   # Project metadata and dependencies
├── .env.example     # Environment variable template
└── README.md
```

## Environment variables

| Variable         | Required | Description                                      |
|------------------|----------|--------------------------------------------------|
| `GEMINI_API_KEY` | Yes      | Your Google Gemini API key                       |
| `GEMINI_MODEL`   | Yes      | Gemini model name (e.g. `gemini-2.0-flash`)      |

## Dependencies

- [openai](https://github.com/openai/openai-python) — OpenAI-compatible client for Gemini
- [python-dotenv](https://github.com/theskumar/python-dotenv) — Load `.env` variables
- [beautifulsoup4](https://www.crummy.com/software/BeautifulSoup/) — HTML parsing
- [requests](https://requests.readthedocs.io/) — HTTP requests

## License

MIT
