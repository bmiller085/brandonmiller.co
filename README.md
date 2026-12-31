# brandonmiller.co

Author website for Brandon Miller, hosted on GitHub Pages. Plain HTML/CSS with no build step:
edit a page's `.html` file, commit, and GitHub Pages republishes it.

The domain and Google Workspace stay registered with Squarespace; only DNS points here.

## Structure

| Path | Purpose |
|---|---|
| `index.html`, `about.html`, `book.html`, `contact.html` | Main pages (served at `/`, `/about`, `/book`, `/contact`) |
| `hr-compliance-checklist.html` | Free checklist landing page (for search and ads) |
| `checklist-thanks.html` | Page visitors land on after joining the email list (hidden from search engines) |
| `privacy-policy.html`, `terms.html` | Legal pages |
| `404.html` | "Page not found" page |
| `s/HR-Compliance-Self-Audit-Checklist.pdf` | Free checklist (same URL as on Squarespace, so old email links keep working) |
| `assets/css/site.css` | All styles; colors are defined at the top |
| `assets/js/site.js` | Mobile menu and form handling |
| `assets/fonts/` | Self-hosted Figtree font (SIL Open Font License) |
| `assets/img/share.png` | Picture shown when a page is shared on LinkedIn and elsewhere |
| `CNAME` | Custom domain for GitHub Pages |

The header and footer are repeated in every page, so a change to either needs to be made in each file.

## Pre-order

- Kindle ebook: https://www.amazon.com/dp/B0HRQZYQR8 ($12.99, releases January 12, 2027)
- Paperback: https://www.amazon.com/dp/B0HQG6NXTF ($24.99, ships January 4, 2027)
- When each goes on sale, change "Pre-order" to "Buy" in `index.html`, `book.html`, `checklist-thanks.html` and `assets/js/site.js`, and `PreOrder` to `InStock` in the search data at the top of `index.html` and `book.html`.
- The buttons that follow you down the page are set once, in the `FOLLOW` line of `assets/js/site.js`.
- After changing `site.css` or `site.js`, raise the `?v=` number in every page so browsers fetch the new file.

## Contact form

- Formspree form `moedvnze` (free plan, 50 submissions/month), delivering to hello@brandonmiller.co.

## Kit setup notes

- Form: "Website – Self-Audit Checklist", ID `10182836`, used by the signup forms in `index.html`, `book.html` and `hr-compliance-checklist.html`.
- Form setting "After subscribing": redirect to `https://www.brandonmiller.co/checklist-thanks`.
- Confirmation email (double opt-in): "After confirming" redirects to `https://www.brandonmiller.co/s/HR-Compliance-Self-Audit-Checklist.pdf`.
- Add Kit's sending-domain DNS records in Squarespace's DNS settings so emails come from `brandonmiller.co`.

## DNS (in Squarespace → Domains → brandonmiller.co → DNS)

- `A` records for `@`: `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`
- `CNAME` for `www`: `<github-username>.github.io`
- Remove the Squarespace website records only. Leave the Google Workspace `MX`, `TXT` and verification records untouched.
