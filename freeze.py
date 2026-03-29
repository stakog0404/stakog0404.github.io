from flask_frozen import Freezer
from app import app, SEARCH_TERMS

freezer = Freezer(app)

@freezer.register_generator
def results():
    for term in SEARCH_TERMS:
        yield {"term": term}

if __name__ == "__main__":
    freezer.freeze()