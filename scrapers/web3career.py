import requests
from bs4 import BeautifulSoup


def clean_text(text):
    return " ".join(text.split()) if text else ""


def scrape_web3career(term):
    url = f"https://web3.career/{term}-jobs"
    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(url, headers=headers, timeout=20)
    soup = BeautifulSoup(response.content, "html.parser")

    jobs = []
    cards = soup.find_all("tr")

    for card in cards:
        links = card.find_all("a", href=True)
        if not links:
            continue

        title = ""
        company = ""
        job_url = ""

        for link in links:
            href = link.get("href", "")
            text = clean_text(link.get_text())

            if not href or not text:
                continue

            if "/job/" in href or "-jobs/" in href:
                title = text
                job_url = href if href.startswith("http") else "https://web3.career" + href
                break

        if not title or not job_url:
            continue

        texts = card.get_text(" ", strip=True)
        description = clean_text(texts)

        jobs.append({
            "company": company,
            "title": title,
            "description": description,
            "url": job_url
        })

    unique_jobs = []
    seen = set()

    for job in jobs:
        if job["url"] not in seen:
            seen.add(job["url"])
            unique_jobs.append(job)

    return unique_jobs