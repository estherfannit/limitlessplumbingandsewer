# Redirect map: old URLs → new site

For Keelan. Every redirect is a **301**. Each old page goes to the new page with the closest matching content, and nothing is sent to the homepage unless the homepage is the match.

New paths are the live paths, which are the `c1/` file names without the folder (for example `c1/sewer-repair.html` goes live as `/sewer-repair.html`).

## limitlessplumbingandsewer.com (same domain, page to page)

| Old URL | New page | Reason |
|---|---|---|
| `/index.html` | `/` | Homepage to homepage. |
| `/aboutus.html` | `/about.html` | Same content: Brandon's story, family-owned, since 2017. |
| `/plumbing.html` | `/main-line-drains.html` | The old general "plumbing" page is reframed around main line clogs and backups. The new site doesn't do indoor plumbing, and this is the closest outdoor/sewer match. |
| `/draincleaning.html` | `/drain-clearing.html` | Same service: drain clearing and hydro jetting. |
| `/sewerrepairs.html` | `/sewer-repair.html` | Same service: sewer line repair and replacement. |
| `/Water-Line-Repairs.html` | `/water-line-repair.html` | Same service. Also redirect the lowercase `/water-line-repairs.html`, since some hosts treat paths as case-sensitive. |
| `/contactus.html` | `/contact.html` | Same page. |
| `/contactus.php` | `/contact.html` | The old contact page before it moved to `.html`. |
| `/faucetreplacement.html` | `/services.html` | No new page: indoor plumbing is off-brand and isn't offered on the new site. The services page is the closest match, because it lists everything the company does. Sending it to an unrelated single service would mislead the visitor, and sending it to the homepage is what Keelan asked us not to do. |
| `/waterheaters.html` | `/services.html` | Same reason as faucet replacement. |

## limitlessundergroundsolutions.com (whole domain merges in)

| Old URL | New page | Reason |
|---|---|---|
| `limitlessundergroundsolutions.com/` | `/underground.html` | The old one-page site becomes the Underground hub. |
| `limitlessundergroundsolutions.com/index.php` | `/underground.html` | Same page as the domain root. |
| Any other path on the domain | `/underground.html` | Catch-all, so old links and images that are still indexed don't 404. |
| `/#service1` Drain Clearing (hidden in the old menu) | `/drain-clearing.html` | Same service on the main site. |
| `/#service2` Drainage | `/underground-drainage.html` | Same service. |
| `/#service3` Sewers | `/sewer-repair.html` | Sewer work stays on the main service page. |
| `/#service4` Water Lines | `/water-line-repair.html` | Water line work stays on the main service page. |
| `/#service6` Debris Removal | `/underground-land-clearing.html` | Land clearing and debris removal. |
| `/#service7` Excavation | `/underground-excavation.html` | Same service. |
| `/#gallery` | `/underground-projects.html` | Photo gallery of real jobs. |
| `/#contactus` | `/contact.html` | Same purpose. |

**How the section links work:** browsers never send the `#section` part of a URL to the server, so a server redirect can't tell `/#service2` from `/`. The domain 301 sends both to `/underground.html`, and browsers keep the `#service2` through the redirect. A short script on `underground.html` (in `js/site.js`) then forwards each old section to its page in the table above. If a visitor arrives without a section, they stay on the Underground hub, which links to every Underground page.

## limitlesssewersolutions.com (whole domain merges in)

The old site is one page. We don't have its files, so the section anchors below are listed by heading. Confirm the actual `#ids` with the old site. If they exist, add them to the same forwarding script on the page the domain redirects to.

| Old URL | New page | Reason |
|---|---|---|
| `limitlesssewersolutions.com/` | `/sewer-repair.html` | The site and the domain name were about sewer repair, so the sewer service page is the closest match. The name "Limitless Sewer Solutions" isn't used anywhere on the new site. |
| Any other path on the domain | `/sewer-repair.html` | Catch-all. |
| About Us section | `/about.html` | Same content. |
| Sewer Repairs & Installation section | `/sewer-repair.html` | Same service. |
| Clogged Pipes section | `/main-line-drains.html` | Main line clogs and backups. |
| Water Lines section | `/water-line-repair.html` | Same service. |
| Contact section | `/contact.html` | Same purpose. |

## New pages with no old equivalent

These are new and need no redirect:
- `/services.html`
- `/septic-repair.html`
- `/underground-hydro-vac.html`
- `/underground-projects.html`
- `/areas.html` and the city pages (`/snohomish.html`, `/monroe.html`, `/everett.html`, `/lynnwood.html`)
- `/financing.html`
- `/blog.html` and the posts (`/sewer-camera-signs.html`, `/hydro-jetting-drain-clearing.html`, `/water-line-leak-check.html`)

The old site's blog posts aren't in the files we were given. List their URLs here once Keelan exports them from Search Console.

## Notes

- `excavation-drainage.html` only existed on the concept site and was never live, so it needs no redirect. It's been replaced by `/underground.html`.
- Keep both old domains registered and pointing at the redirects for at least a year, so search engines and saved bookmarks pick up the move.
- Once the redirects are live, submit the new sitemap in Search Console and use the Change of Address tool for each old domain.
