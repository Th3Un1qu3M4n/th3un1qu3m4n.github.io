# Portfolio

My portfolio, live at **https://th3un1qu3m4n.github.io**.

It's a single static page with no framework. Most of my recent work is client work under NDA, so instead of screenshots each project is shown as a system diagram: the components I built, the main data path, and any security boundary such as an air-gapped network.

## How it's built

- `build/build.py` holds the page content and styles and writes everything to `site/`.
- `build/diagrams.py` defines the diagrams as nodes, edges and zones and renders them as inline SVG. Each diagram is also generated in a vertical layout for phones.
- On every push to `main`, a GitHub Actions workflow runs the build and publishes `site/` to GitHub Pages.

## Run locally

```bash
python build/build.py
python -m http.server -d site 8000
```

Then open http://localhost:8000. Python 3.9 or newer, no dependencies.
