# Limitless Plumbing and Sewer: website concepts

Four clickable website concepts for Limitless Plumbing and Sewer (Snohomish, WA). Open `index.html` to see the cover page, then pick a concept.

| Folder | Concept |
| --- | --- |
| `c1/` | Concept 1, dark: Night crew |
| `c2/` | Concept 2, dark: Editorial |
| `c3/` | Concept 3, light: Plain and local |
| `c4/` | Concept 4, dark: Pipeline |

Each concept has the same pages: home, services, six service pages, service areas, four city pages, about, contact, financing, the blog and three posts. The bar in the bottom corner switches concepts on any page.

## Files

- `css/base.css` holds the shared layout. `css/c1.css` to `css/c4.css` hold each concept's look.
- `js/site.js` runs the scroll effects, the symptom picker, the form message and the Concept 4 hero pipe.
- `img/` holds the photos and logo.
- `tools/content.py` holds all the page copy. `tools/gen.py` builds the HTML pages from it.

## Changing the copy

Edit `tools/content.py` (or the page templates in `tools/gen.py`), then rebuild:

```bash
python3 tools/gen.py
```

## Publishing

The site is plain HTML, so any static host works. To turn on GitHub Pages: Settings → Pages → Deploy from a branch → `main`, folder `/ (root)`.

## Not done yet

- The contact form doesn't send anything. It needs a form service that delivers to info@go-limitless.net.
- The financing button needs Brandon's Housecall Pro link.
