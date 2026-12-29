# Limitless Plumbing and Sewer: website concepts

Three clickable website concepts for Limitless Plumbing and Sewer (Snohomish, WA). Open `index.html` to see the cover page, then pick a concept.

| Folder | Concept |
| --- | --- |
| `c1/` | Concept 1, dark: Editorial |
| `c2/` | Concept 2, light: Plain and local |
| `c3/` | Concept 3, dark: Pipeline |

Each concept has the same pages: home, services, five service pages, the Limitless Underground Solutions section (overview, excavation, drainage, hydro vac, land clearing and debris removal, projects), service areas, four city pages, about, contact, financing, the blog and three posts. The desktop menu has dropdowns for Services, Underground and Service areas; on phones they open as groups in the menu. The bar in the bottom corner switches concepts on any page.

## Files

- `css/base.css` holds the shared layout. `css/c1.css` to `css/c3.css` hold each concept's look.
- `js/site.js` runs the scroll effects, the symptom picker, the form message, the Concept 3 hero pipe, the project photo lightbox and the forwarding of old Underground `#section` links.
- `redirect-map.md` lists every old URL from the three old sites and the new page it 301-redirects to.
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
- Underground pages use the main number (425) 870-2946. Each one has a TODO comment to confirm with Brandon whether they should use 425-559-8886 instead.
