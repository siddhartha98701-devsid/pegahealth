# PEGAhealth — Website Draft

Multi-page static website draft for **PEGAhealth (Pre-emptive Group of Anaesthesiologists)** — Ahmedabad, Gujarat, India.

Built strictly from:
- PEGAhealth Brochure 2027
- PEGAhealth Claims Guide (December 2026)
- PEGAhealth Website Content and SEO/AEO Plan (13 December 2026)
- Master Brand Guidelines v1.0 (06 October 2026)
- HD Vector Logo Three Pages PDF (losslessly extracted to SVG)

## Key Features
- **27 static HTML pages** + `robots.txt`, `sitemap.xml`, and `llms.txt`
- **Lossless vector SVG logos** in `assets/logos/` (full lockup, wordmark, emblem, white-reverse variants, favicons)
- **Brand design tokens** (`#05402F` Pine, `#4C7766` Jade, `#F5F7F4` Paper, `#566A61` body, `#D8E2DB` rules)
- **Responsive header** with floating pill navigation on desktop, quick-nav pills on tablet, animated Pine menu pill on mobile, and a live reading progress hairline
- **Editorial visuals** in `assets/images/` labelled as AI-generated illustrative visuals (NMC cl. 7.2)
- **Scroll & typography animations**: masked baseline line-rise headings, optical tracking settle, scroll-scrubbed word-by-word pull quote, parallax image frames, scroll-linked marquee band, and ECG draw animation
- **Mobile horizontal scroll-snap carousels** with dot progress indicators
- **NMC 2026 compliance & DPDP Act 2023 consent lines** built into templates (see `/pre-launch/` for remaining `[ADD]` / `[confirm]` items before go-live)

## Preview Locally

```bash
python3 -m http.server 8123 --bind 127.0.0.1
```

Then open `http://127.0.0.1:8123/`.

## Rebuild All Pages

After editing `build_lib.py` or `build_pages.py`:

```bash
python3 build_pages.py
```

## Run Automated Verification Tests

```bash
python3 tests/verify_site.py
```

Checks all 27 pages for broken links/assets, single `<h1>`, SEO `<head>` tags, valid JSON-LD schema coverage, mandatory emergency/registration lines, brief copy fidelity, NMC 2026 prohibited promotional claims, AI image disclosures, and `robots.txt` / `sitemap.xml` / `llms.txt`.

## Pre-Launch Checklist
Open `/pre-launch/` (marked `noindex`) for the consolidated list of doctor registration details, legal entity info, service confirmations, and form backend wiring needed before public launch.
