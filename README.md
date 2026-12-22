# jsoone24.github.io

Personal résumé site published at [jsoone24.github.io](https://jsoone24.github.io).

## Updating the résumé

Edit `_data/resume.yml`. Each section is a YAML list, so adding an entry only requires copying one existing item and changing its fields. Descriptions under `education` and award names support Markdown links and emphasis.

GitHub Pages builds and publishes the site from `main` automatically.

## Resume PDF

The browser print view and the one-page A4 download use the same data.
Tag research positions with `research: true`, selected projects and awards with
`selected: true`, and short education details with `inline_details: true`.
Coursework, teaching roles and the portrait stay on the web page.

After changing the data or layout, regenerate the PDF from the repository root
with Jekyll, uv and the native WeasyPrint dependencies (Pango) installed.

```sh
uv run _scripts/resume.py
```

On Apple Silicon, if the dynamic loader cannot find Homebrew's libraries,
set `DYLD_FALLBACK_LIBRARY_PATH="$(brew --prefix)/lib:/usr/lib"` first.

Review `assets/Jongsoo-Han-Resume.pdf` and include it with your changes.
The GitHub Pages build serves the checked-in PDF.

## Link preview

The Open Graph tags use the profile data and the public URL in `_config.yml`.
After changing the photo, name or role, check `_scripts/social-card.html`
and regenerate the 1200 × 630 image using WeasyPrint and Poppler.

```sh
uv run --with weasyprint==70.0 python -m weasyprint _scripts/social-card.html - | pdftoppm -r 96 -singlefile -png - assets/social-card
```

## Rights

The site template and stylesheet are available under the MIT License. Résumé text and `assets/profile.jpg` are © 2026 Jongsoo Han and are not covered by the MIT License. The bundled fonts remain under the SIL Open Font License 1.1; see `NOTICE.md` and `licenses/OFL-1.1.txt`.
