# Teng Hu — academic homepage

Static academic homepage with a profile sidebar, news, publications, experience and honors. Existing project pages remain under `projects/`.

## Local preview

Run `python3 -m http.server 8947 --bind 127.0.0.1` from this directory and open <http://127.0.0.1:8947/>.

## Editing

- Update publications, news, experience and honors in `data/homepage.json`.
- Update the biography and page structure in `scripts/build_home.py`.
- Run `python3 scripts/build_home.py` to regenerate `index.html`.
- Edit appearance in `assets/home/academic.css` and interactions in `assets/home/academic.js`.
- Run `python3 scripts/check_home.py` to check content and local references.

The full publication list is available without JavaScript. JavaScript adds search and filters by topic and publication status. Figure sources are recorded in `data/publication-assets.json`.

The homepage includes 40 papers, with 33 published or accepted papers and seven arXiv preprints. Individual publication entries link to available project pages and papers.

## Publishing

GitHub Pages serves the repository root from `master`. Commit the generated `index.html` together with its data, scripts and assets.

The original website was based on [Jon Barron's academic website](https://jonbarron.info/).
