#!/usr/bin/env python3
"""Automated QA, SEO/AEO, and NMC 2026 compliance verification for PEGAhealth.

Usage:
    python3 tests/verify_site.py
Exits with code 0 when all checks pass, or 1 if any check fails.
"""

import html as html_lib
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

REQUIRED_SCHEMA_TYPES = {
    ("MedicalOrganization", "LocalBusiness"),
    "Physician",
    "MedicalWebPage",
    "FAQPage",
    "BreadcrumbList",
    "Service",
    "ItemList",
}

REQUIRED_BRIEF_PHRASES = [
    ("index.html", "Expert doctors."),
    ("index.html", "Care at home."),
    ("index.html", "Home when it's safe. Hospital when it's needed."),
    ("index.html", "One partner across the care continuum."),
    ("index.html", "Check. Team. Plan. Care."),
    ("index.html", "One team. One plan. One doctor in charge."),
    ("index.html", "The watchfulness of the operating theatre, now at home."),
    ("index.html", "Clinical care should be precise in the operating room, coordinated in the ward and thoughtfully continued at home."),
    ("index.html", "Going home from hospital? We'll take it from here."),
    ("index.html", "+91 9099097585"),
    ("index.html", "info@pegahealth.in"),
    ("index.html", "B1401, The Capital, Science City Road, Sola, Ahmedabad, Gujarat"),
    ("home-care/index.html", "Home care in Ahmedabad, led by expert doctors"),
    ("home-care/index.html", "Medically reviewed by"),
    ("anaesthesia-services/index.html", "Anaesthesia, delivered with clarity"),
    ("critical-care/index.html", "When complexity rises, expertise matters"),
    ("about/index.html", "Pre-emptive Group of Anaesthesiologists"),
    ("about/clinical-leadership/index.html", "Expertise is the start. Trust is the standard."),
    ("about/clinical-leadership/index.html", "Dr. Mrugesh Prajapati"),
    ("for-hospitals/index.html", "Built to work with your team"),
    ("contact/index.html", "Talk to us about care"),
    ("contact/index.html", "We use these details only to respond to your request and plan care."),
    ("questions/index.html", "Home care and anaesthesia questions answered"),
]

# Promotional claims disallowed by NMC Guidelines (6 Oct 2026)
NMC_FORBIDDEN = [
    r"\bbest\b",
    r"\bno\.\s*1\b",
    r"\btop\b",
    r"\bguaranteed\b",
    r"\b100%\s*safe\b",
    r"\bcheaper than\b",
    r"\btrusted by thousands\b",
    r"\b24/7\s*emergency\b",
    r"\b24/7\s*doctor\b",
    r"\bpatient stories\b",
    r"\btestimonials?\b",
]

# Allow-listed contextual mentions (policy explanation pages only)
NMC_ALLOWED_PAGES = {"editorial-policy/index.html"}


def main():
    errors = []
    html_files = []
    for dp, _, fs in os.walk(ROOT):
        if ".git" in dp.split(os.sep):
            continue
        for f in fs:
            if f.endswith(".html"):
                html_files.append(os.path.relpath(os.path.join(dp, f), ROOT))
    html_files.sort()

    if len(html_files) < 27:
        errors.append(f"Expected >= 27 HTML pages, found {len(html_files)}")

    seen_schema_types = set()
    word_counts = {}
    ai_img_checked = 0

    for rel in html_files:
        full = os.path.join(ROOT, rel)
        raw = open(full, encoding="utf-8").read()

        # 1. Exactly one <h1>
        h1s = re.findall(r"<h1\b[^>]*>.*?</h1>", raw, re.S)
        if len(h1s) != 1:
            errors.append(f"{rel}: expected 1 <h1>, found {len(h1s)}")

        # 2. Core SEO <head> tags
        if not re.search(r"<title>.+?</title>", raw, re.S):
            errors.append(f"{rel}: missing <title>")
        if not re.search(r'<meta name="description" content="[^"]+"', raw):
            errors.append(f"{rel}: missing meta description")
        if not re.search(r'<link rel="canonical" href="https://www\.pegahealth\.in/[^"]*"', raw):
            errors.append(f"{rel}: missing canonical URL")

        # 3. Valid JSON-LD structured data
        blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', raw, re.S)
        if not blocks:
            errors.append(f"{rel}: missing JSON-LD")
        for blk in blocks:
            try:
                parsed = json.loads(blk)
                t = parsed.get("@type")
                seen_schema_types.add(tuple(t) if isinstance(t, list) else t)
            except Exception as exc:
                errors.append(f"{rel}: invalid JSON-LD ({exc})")

        # 4. Mandatory compliance footer lines
        if "In an emergency, call 108" not in raw:
            errors.append(f"{rel}: missing mandatory 108 emergency notice")
        if "380060" not in raw:
            errors.append(f"{rel}: missing confirmed PIN code 380060")

        # 5. Internal link and asset integrity
        base_dir = os.path.dirname(full)
        for attr, val in re.findall(r'\b(href|src)="([^"]+)"', raw):
            if val.startswith(("http://", "https://", "mailto:", "tel:", "#", "data:")):
                continue
            clean = val.split("#")[0].split("?")[0]
            if clean == "":
                target = full
            elif clean.endswith("/"):
                target = os.path.normpath(os.path.join(base_dir, clean, "index.html"))
            else:
                target = os.path.normpath(os.path.join(base_dir, clean))
                if os.path.isdir(target):
                    target = os.path.join(target, "index.html")
            if not os.path.exists(target):
                errors.append(f"{rel}: broken {attr}='{val}'")

        # 6. NMC prohibited words in visible <main> copy
        main_m = re.search(r"<main[^>]*>(.*?)</main>", raw, re.S)
        if main_m:
            main_text = html_lib.unescape(re.sub(r"<[^>]+>", " ", main_m.group(1)))
            words = re.findall(r"\b\w+\b", main_text)
            word_counts[rel] = len(words)
            if rel not in NMC_ALLOWED_PAGES:
                for pat in NMC_FORBIDDEN:
                    for hit in re.finditer(pat, main_text, re.I):
                        snippet = main_text[max(0, hit.start() - 25):hit.end() + 25].replace("\n", " ").strip()
                        errors.append(f"{rel}: NMC check hit [{hit.group(0)}]: '{snippet}'")

        # 7. Editorial image alt text (skip purely decorative hero background) + ensure AI label badge is absent
        for img_tag in re.findall(r"<img\b[^>]*>", raw):
            if "assets/images/" in img_tag and "hero-bg-img" not in img_tag:
                ai_img_checked += 1
                alt_m = re.search(r'alt="([^"]+)"', img_tag)
                if not alt_m or not alt_m.group(1).strip():
                    errors.append(f"{rel}: editorial image missing alt text")
        if "AI-generated illustrative visual" in raw:
            errors.append(f"{rel}: unexpected AI-generated label badge still present")
        if rel != "pre-launch/index.html":
            for removed_pat in (r"Reg\.\s*No\.", r"Last reviewed", r'"lastReviewed"'):
                if re.search(removed_pat, raw, re.I):
                    errors.append(f"{rel}: unexpected removed label matching {removed_pat}")

    # 8. Required schema types coverage
    missing_schemas = REQUIRED_SCHEMA_TYPES - seen_schema_types
    if missing_schemas:
        errors.append(f"Missing JSON-LD schema types: {missing_schemas}")

    # 9. Exact brief phrase checks
    for rel, phrase in REQUIRED_BRIEF_PHRASES:
        raw = open(os.path.join(ROOT, rel), encoding="utf-8").read()
        text = re.sub(r"\s+", " ", html_lib.unescape(re.sub(r"<[^>]+>", " ", raw)))
        if phrase not in text:
            errors.append(f"{rel}: missing brief phrase '{phrase}'")

    # 10. Root SEO/AEO files
    for fname in ("robots.txt", "sitemap.xml", "llms.txt"):
        p = os.path.join(ROOT, fname)
        if not os.path.exists(p) or os.path.getsize(p) == 0:
            errors.append(f"Missing or empty {fname}")

    robots = open(os.path.join(ROOT, "robots.txt"), encoding="utf-8").read()
    for bot in ("Googlebot", "OAI-SearchBot", "PerplexityBot"):
        if bot not in robots:
            errors.append(f"robots.txt missing {bot}")

    sitemap = open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read()
    if "/pre-launch/" in sitemap:
        errors.append("sitemap.xml must not include noindex /pre-launch/ page")

    # Summary
    print(f"PEGAhealth Site Verification Summary")
    print(f"  HTML pages checked:     {len(html_files)}")
    print(f"  Brief phrases verified: {len(REQUIRED_BRIEF_PHRASES)}")
    print(f"  Schema types present:   {len(seen_schema_types)}")
    print(f"  Editorial images OK:    {ai_img_checked}")
    print("\nKey page word counts (<main> visible words):")
    for key in [
        "index.html",
        "home-care/index.html",
        "home-care/nurse-at-home/index.html",
        "home-care/care-after-icu/index.html",
        "home-care/care-after-surgery/index.html",
        "anaesthesia-services/index.html",
        "critical-care/index.html",
        "learn/what-does-an-anaesthesiologist-do/index.html",
        "learn/bringing-someone-home-after-icu/index.html",
        "learn/general-vs-spinal-anaesthesia/index.html",
    ]:
        print(f"  {key:<52} {word_counts.get(key, 0):>4} words")

    if errors:
        print(f"\nFAIL ({len(errors)} issue(s)):")
        for err in errors:
            print(f"  - {err}")
        sys.exit(1)

    print("\nPASS — all SEO, link, schema, brief-copy, and NMC compliance checks passed.")


if __name__ == "__main__":
    main()
