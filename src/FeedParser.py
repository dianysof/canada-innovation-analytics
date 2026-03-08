import feedparser
from newspaper import Article
import requests
from bs4 import BeautifulSoup
import time
import os

""" Ensure required libraries are installed """
try:
    import lxml_html_clean
except ImportError:
    print("lxml_html_clean is not installed. Run: pip install lxml_html_clean")


def fetch_rss_entries(rss_url):
    """Fetches and parses RSS feed entries."""
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"}

    try:
        response = requests.get(rss_url, headers=headers, timeout=10)
        response.raise_for_status()

        feed = feedparser.parse(response.text)
        entries = []

        for entry in feed.entries:
            entries.append({
                "title": entry.get("title", "").replace("/", "-"),
                "link": entry.get("link", ""),
                "description": entry.get("summary", ""),
                "publication_date": entry.get("published", ""),
                "entry_id": entry.get("id", "")
            })

        return entries

    except requests.RequestException as e:
        print(f"Error fetching RSS feed {rss_url}: {e}")
        return []


def scrape_article_content(url):
    """Scrapes full article text using newspaper3k and BeautifulSoup as fallback."""
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    }

    try:
        article = Article(url)
        article.download()
        article.parse()

        if len(article.text) > 500:
            return article.text.strip()

        print(f"Warning: Short article extracted from {url}. Trying fallback scraping...")

        response = requests.get(url, headers=headers, timeout=10)
        if response.status_code != 200:
            print(f"Error {response.status_code} when accessing {url}.")
            return ""

        soup = BeautifulSoup(response.text, "html.parser")
        paragraphs = soup.find_all("p")
        article_text = " ".join([p.get_text() for p in paragraphs]).strip()

        if len(article_text) > 500:
            return article_text

        print(f"Failed to extract full article from {url}.")
        return ""

    except Exception as e:
        print(f"Error scraping {url}: {e}")
        return ""


def fetch_and_process_rss(rss_urls, output_folder="innovation_articles", limit=5):
    """Fetches RSS data, scrapes article content, and saves results to text files."""

    # Ensure output folder exists
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    metadata_entries = []  # Store metadata for summary

    for rss_url in rss_urls:
        print(f"Processing RSS Feed: {rss_url}")
        entries = fetch_rss_entries(rss_url)

        for i, entry in enumerate(entries[:limit]):
            print(f"Fetching article {i + 1}/{limit}: {entry['title']}")
            full_text = scrape_article_content(entry["link"])

            if full_text:
                file_name = f"{output_folder}/{entry['title'][:50]}.txt".replace(" ", "_").replace(":", "-")

                with open(file_name, "w", encoding="utf-8") as file:
                    file.write(full_text)

                metadata_entries.append(
                    f"Title: {entry['title']}\n"
                    f"Link: {entry['link']}\n"
                    f"Description: {entry['description']}\n"
                    f"Publication Date: {entry['publication_date']}\n"
                    f"Saved As: {file_name}\n"
                    "-----------------------------------------\n"
                )

            time.sleep(2)

    # Save metadata summary
    metadata_file = f"{output_folder}/metadata_summary.txt"
    with open(metadata_file, "w", encoding="utf-8") as meta_file:
        meta_file.writelines(metadata_entries)

    print(f"Saved articles in '{output_folder}' with metadata summary in '{metadata_file}'")


if __name__ == "__main__":
    rss_sources = [
        "https://www.technologyreview.com/feed/",  # MIT Technology Review - Innovation & Tech
        "https://techcrunch.com/feed/",            # TechCrunch - Startups & Innovation
        "https://www.weforum.org/agenda/feed",     # World Economic Forum - Innovation
        "https://www.innovation.ca/news/rss",      # Canada Foundation for Innovation - News
        "https://www.canada.ca/en/news/advanced-news-search/news.rss?mcat=innovation",  # Canada.ca Innovation News
        "https://www150.statcan.gc.ca/n1/dai-quo/rss/rss-eng.xml",  # Statistics Canada - Innovation & Economy
        "https://www.oecd.org/newsroom/oecdnewsrss.xml",  # OECD News (includes innovation policy)
        "https://www.wipo.int/export/sites/www/pressroom/en/rss.xml",  # WIPO - IP & Innovation
        "https://sciencebusiness.net/rss.xml",     # Science|Business - EU and global innovation
        "https://www.innovationpolicyplatform.org/rss.xml"  # Innovation Policy Platform (World Bank, OECD)
    ]

    fetch_and_process_rss(rss_sources)

