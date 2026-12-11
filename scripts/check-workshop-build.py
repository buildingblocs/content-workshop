import csv
import json
from html.parser import HTMLParser
from pathlib import Path
import sys
from urllib.parse import unquote, urlsplit


class Links(HTMLParser):
    def __init__(self, page):
        super().__init__()
        self.hrefs = set()
        self.feed(page.read_text())

    def handle_starttag(self, tag, attrs):
        if tag == "a" and (href := dict(attrs).get("href")):
            self.hrefs.add(unquote(urlsplit(href).path))


def check_build(output):
    data = Path(__file__).resolve().parents[1] / "data"
    prefix = "2026/december-conference/"
    workshops = {
        "python-basics-for-data-analysis": 0,
        "data-transformation-with-numpy": 0,
        "data-manipulation-with-pandas": 1,
        "visualising-data-with-matplotlib-and-seaborn": 1,
        "frontend-development-with-streamlit": 1,
    }
    exercises = json.loads((data / "workshop_exercises.json").read_text())
    day_links = Links(output / "docs/december-conference/resources/index.html").hrefs
    published = set()
    count = 0
    for workshop, dataset_count in workshops.items():
        route = f"/docs/december-conference/{workshop}/"
        assert route in day_links, f"Missing day link for {workshop}"
        links = Links(output / route.lstrip("/") / "index.html").hrefs
        material = exercises[prefix + workshop]
        assert material.get("code"), f"Missing notebook for {workshop}"
        assert len(material.get("datasets", [])) == dataset_count, workshop
        for section in ("code", "datasets"):
            for item in material.get(section, []):
                route = f"/workshop-downloads/{prefix}{workshop}/{item['filename']}"
                file = output / route.lstrip("/")
                published.add(file)
                assert route in links, f"No download link for {item['filename']}"
                if section == "code":
                    notebook = json.loads(file.read_text())
                    assert notebook["nbformat"] == 4, file
                    assert any(cell["cell_type"] == "code" for cell in notebook["cells"]), file
                else:
                    with file.open(encoding="utf-8-sig", newline="") as stream:
                        rows = csv.reader(stream)
                        headers = next(rows, [])
                        assert len(headers) > 1 and next(rows, None), file
                count += 1

    slides = json.loads((data / "workshop_slides.json").read_text())
    for workshop, decks in slides.items():
        for deck in decks:
            file = output / "workshop-downloads" / workshop / deck["filename"]
            published.add(file)
            with file.open("rb") as stream:
                assert stream.read(5) == b"%PDF-", file

    actual = {file for file in (output / "workshop-downloads").rglob("*") if file.is_file()}
    assert actual == published, f"Unexpected workshop downloads: {len(actual - published)}"
    print(f"Verified {count} December exercise downloads and all published slide PDFs.")


if __name__ == "__main__":
    check_build(Path(sys.argv[1]))
