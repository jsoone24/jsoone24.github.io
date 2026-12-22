# /// script
# requires-python = ">=3.10"
# dependencies = ["weasyprint==70.0"]
# ///
"""Build the one-page download from the same Jekyll data and print CSS."""

from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

from weasyprint import HTML

root = Path(__file__).resolve().parents[1]
output = root / "assets/Jongsoo-Han-Resume.pdf"

with TemporaryDirectory() as site:
    run(["jekyll", "build", "--disable-disk-cache", "--destination", site],
        cwd=root, check=True)
    html = (Path(site) / "index.html").read_text(encoding="utf-8")
    # Resolve site-root assets locally. The print view uses absolute web links.
    html = html.replace('"/assets/', '"assets/')
    document = HTML(string=html, base_url=Path(site).as_uri() + "/").render()
    if len(document.pages) != 1:
        raise SystemExit("Expected one A4 page. Check the print layout before publishing.")
    output.write_bytes(document.write_pdf(pdf_tags=True))
    print(output)
