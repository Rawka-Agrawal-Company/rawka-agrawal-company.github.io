"""Publish a daily CA/tax blog post from the latest TaxGuru RSS entry.

Transient failures (feed unavailable, both AI providers down) skip the day
with a warning instead of failing the workflow, so a bad day does not turn
into a failure email. The next scheduled run picks up the latest entry.
"""

import datetime
import glob
import os
import re
import sys
import time
from zoneinfo import ZoneInfo

import feedparser

FEED_URL = "https://taxguru.in/feed/"
IST = ZoneInfo("Asia/Kolkata")


def warn(message):
    # GitHub Actions annotation, visible on the run summary.
    print(f"::warning::{message}")


def fetch_latest_entry():
    for attempt in range(1, 4):
        feed = feedparser.parse(FEED_URL)
        entries = getattr(feed, "entries", None) or []
        if entries:
            return entries[0]
        print(f"TaxGuru feed returned no entries (attempt {attempt}/3).")
        if attempt < 3:
            time.sleep(10 * attempt)
    return None


def generate_with_gemini(prompt):
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not api_key:
        print("GEMINI_API_KEY is not set; skipping Gemini.")
        return ""
    from google import genai

    for attempt in range(1, 4):
        try:
            client = genai.Client(api_key=api_key)
            response = client.models.generate_content(
                model="gemini-3.8-flash",
                contents=prompt,
            )
            if response and response.text:
                return response.text
            print(f"Gemini returned an empty response (attempt {attempt}/3).")
        except Exception as exc:
            print(f"Gemini failed (attempt {attempt}/3): {exc}")
            if not any(code in str(exc) for code in ("429", "500", "502", "503", "504")):
                break
        if attempt < 3:
            time.sleep(15 * attempt)
    return ""


def generate_with_openai(prompt):
    api_key = os.environ.get("OPENAI_API_KEY", "").strip()
    if not api_key:
        print("OPENAI_API_KEY is not set; skipping OpenAI fallback.")
        return ""
    from openai import OpenAI

    try:
        client = OpenAI(api_key=api_key)
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
        )
        return response.choices[0].message.content or ""
    except Exception as exc:
        print(f"OpenAI fallback failed: {exc}")
        return ""


def main():
    latest_entry = fetch_latest_entry()
    if latest_entry is None:
        warn("TaxGuru feed unavailable; skipping today's post.")
        return 0

    title = getattr(latest_entry, "title", "").strip()
    link = getattr(latest_entry, "link", "").strip()
    if not title or not link:
        warn("Latest TaxGuru entry is missing a title or link; skipping.")
        return 0

    safe_title = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")[:50].strip("-")
    if not safe_title:
        safe_title = "tax-update"

    if glob.glob(f"_posts/*-{safe_title}.md"):
        print(f"Post already exists for '{title}'; nothing to do.")
        return 0

    prompt = (
        "Write a professional 2-paragraph summary of this Indian tax update "
        f"for a CA firm's blog. Do not use conversational filler. "
        f"Title: {title}. Link: {link}"
    )

    blog_content = generate_with_gemini(prompt) or generate_with_openai(prompt)
    if not blog_content.strip():
        warn("Both Gemini and OpenAI were unavailable; skipping today's post.")
        return 0

    now = datetime.datetime.now(IST)
    filename = f"_posts/{now.strftime('%Y-%m-%d')}-{safe_title}.md"
    os.makedirs("_posts", exist_ok=True)

    content = f"""---
title: "{title.replace('"', '')}"
date: {now.strftime('%Y-%m-%d %H:%M:%S')}
layout: single
---

{blog_content}

[Read full official update on TaxGuru]({link})
"""

    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Wrote {filename}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
