"""
Website summarizer using the OpenAI Python library with the Gemini API.
"""

import os

from dotenv import load_dotenv
from openai import OpenAI
from scraper import fetch_website_contents

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL = os.getenv("GEMINI_MODEL")
GEMINI_BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai/"

system_prompt = """
You are a snarky assistant that analyzes the contents of a website,
and provides a short, snarky, humorous summary, ignoring text that might be navigation related.
Respond in markdown. Do not wrap the markdown in a code block - respond just with the markdown.
"""

user_prompt_prefix = """
Here are the contents of a website.
Provide a short summary of this website.
If it includes news or announcements, then summarize these too.

"""


def get_client():
    """Create an OpenAI client configured for Gemini."""
    if not GEMINI_API_KEY:
        raise ValueError(
            "GEMINI_API_KEY is not set. Add your key to the .env file."
        )
    return OpenAI(api_key=GEMINI_API_KEY, base_url=GEMINI_BASE_URL)


def messages_for(website):
    """Create message list for the LLM."""
    return [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt_prefix + website},
    ]


def summarize(url):
    """Fetch and summarize a website using Gemini via the OpenAI library."""
    client = get_client()
    website = fetch_website_contents(url)
    response = client.chat.completions.create(
        model=GEMINI_MODEL,
        messages=messages_for(website),
    )
    return response.choices[0].message.content


def main():
    """Main entry point for testing."""
    url = input("Enter a URL to summarize: ")
    print("\nFetching and summarizing...\n")
    summary = summarize(url)
    print(summary)


if __name__ == "__main__":
    main()
