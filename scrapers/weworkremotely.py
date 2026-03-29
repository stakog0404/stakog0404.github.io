import requests
from bs4 import BeautifulSoup


def clean_text(text):
    return " ".join(text.split()) if text else ""


def scrape_weworkremotely(term):
    url = f"https://weworkremotely.com/remote-jobs/search?utf8=%E2%9C%93&term={term}"
    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(url, headers=headers, timeout=20)
    soup = BeautifulSoup(response.content, "html.parser")

    jobs = []
    sections = soup.find_all("section", class_="jobs")

    for section in sections:
        items = section.find_all("li")

        for item in items:
            link = item.find("a", href=True)
            title_tag = item.find("span", class_="title")
            company_tag = item.find("span", class_="company")
            region_tag = item.find("span", class_="region")

            if not link or not title_tag or not company_tag:
                continue

            href = link.get("href", "")
            if href.startswith("/"):
                href = "https://weworkremotely.com" + href

            jobs.append({
                "company": clean_text(company_tag.get_text()),
                "title": clean_text(title_tag.get_text()),
                "description": clean_text(region_tag.get_text()) if region_tag else "",
                "url": href
            })

    unique_jobs = []
    seen = set()

    for job in jobs:
        if job["url"] not in seen:
            seen.add(job["url"])
            unique_jobs.append(job)

    return unique_jobs