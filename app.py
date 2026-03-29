
from flask import Flask, render_template, request, redirect, url_for
from scrapers.berlin import scrape_berlin
from scrapers.weworkremotely import scrape_weworkremotely
from scrapers.web3career import scrape_web3career

app = Flask(__name__)

SEARCH_TERMS = ["python", "javascript", "java"]

@app.route("/")
def home():
    return render_template("index.html", terms=SEARCH_TERMS)

@app.route("/go")
def go():
    term = request.args.get("term", "").strip().lower()
    if not term:
        return redirect(url_for("home"))
    if term not in SEARCH_TERMS:
        return redirect(url_for("home"))
    return redirect(url_for("results", term=term))

@app.route("/search/<term>/")
def results(term):
    term = term.strip().lower()

    berlin_jobs = scrape_berlin(term)
    wwr_jobs = scrape_weworkremotely(term)
    web3_jobs = scrape_web3career(term)

    return render_template(
        "results.html",
        term=term,
        berlin_jobs=berlin_jobs,
        wwr_jobs=wwr_jobs,
        web3_jobs=web3_jobs
    )

if __name__ == "__main__":
    app.run(debug=True)