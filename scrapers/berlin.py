import requests
from bs4 import BeautifulSoup


def clean_text(text):
    return " ".join(text.split()) if text else ""


def scrape_berlin(term):
    url = f"https://berlinstartupjobs.com/skill-areas/{term}/"
    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(url, headers=headers, timeout=20)
    soup = BeautifulSoup(response.content, "html.parser")

    jobs = []
    cards = soup.find_all("li", class_="bjs-jlid")

    for card in cards:
        company_tag = card.find("a", class_="bjs-jlid__b")
        title_block = card.find("h4", class_="bjs-jlid__h")
        title_tag = title_block.find("a") if title_block else None
        description_tag = card.find("div", class_="bjs-jlid__description")

        if company_tag and title_tag:
            jobs.append({
                "company": clean_text(company_tag.get_text()),
                "title": clean_text(title_tag.get_text()),
                "description": clean_text(description_tag.get_text()) if description_tag else "",
                "url": title_tag.get("href", "")
            })

    return jobs