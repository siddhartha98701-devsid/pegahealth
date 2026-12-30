"""Shared layout, icon family, compliance components, and JSON-LD builders for PEGAhealth."""

import json
import os
from html import escape

BASE_URL = "https://www.pegahealth.in"
PHONE_DISPLAY = "+91 9099097585"
PHONE_HREF = "tel:+919099097585"
EMAIL = "info@pegahealth.in"
ADDRESS_SHORT = "B1401, The Capital, Science City Road, Sola, Ahmedabad, Gujarat"

CANONICAL_DESC = (
    "PEGAhealth (Pre-emptive Group of Anaesthesiologists) is an anaesthesiologist-led "
    "healthcare organisation in Ahmedabad, Gujarat, providing anaesthesia services, "
    "critical care and pain support, and anaesthesiologist-led home care."
)

# Draft token helper — visually calm, honest markers for [ADD] / [confirm] facts
def tok(label):
    return f'<span class="draft-token">[{escape(label)}]</span>'

REVIEW_LINE_HTML = (
    'Medically reviewed by <a href="{root}about/clinical-leadership/">'
    'Dr. Mrugesh Prajapati, MD Anaesthesiology</a>'
)

# Single consistent line-icon family (stroke-width 1.6, round caps/joins, mildly rounded corners)
ICONS = {
    "theatre": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v5"/><path d="M6 13a6 6 0 0 1 12 0H6Z"/><path d="M9 17l-1.5 3"/><path d="M12 17v3"/><path d="M15 17l1.5 3"/></svg>',
    "monitor": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8"/><path d="M12 16v4"/><path d="M6.5 10h2l1.5-3 2 6 1.5-3h4"/></svg>',
    "home": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 10.5 12 3l9 7.5"/><path d="M5 9.5V20a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V9.5"/><path d="M9.5 21v-6a2.5 2.5 0 0 1 5 0v6"/></svg>',
    "clipboard": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="5" y="4" width="14" height="17" rx="2"/><path d="M9 4V3a1 1 0 0 1 1-1h4a1 1 0 0 1 1 1v1"/><path d="m9 12 2 2 4-4"/><path d="M9 17h6"/></svg>',
    "lungs": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4v8"/><path d="M12 10c-2-1-4-2-5-2-2.5 0-4 3-4 6.5S4.5 20 7 20c2 0 3.5-1 3.5-3v-4"/><path d="M12 10c2-1 4-2 5-2 2.5 0 4 3 4 6.5S19.5 20 17 20c-2 0-3.5-1-3.5-3v-4"/></svg>',
    "target": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="7"/><circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3"/></svg>',
    "bed": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 18V7"/><path d="M3 14h18v4"/><path d="M21 14v-2a3 3 0 0 0-3-3h-7v5"/><circle cx="7" cy="10.5" r="1.5"/></svg>',
    "clock": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="13" r="8"/><path d="M12 9v4l2.5 1.5"/><path d="M10 2h4"/></svg>',
    "stethoscope": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4v5a5 5 0 0 0 10 0V4"/><path d="M4 4h2M14 4h2"/><path d="M10 14v3a4 4 0 0 0 8 0v-2"/><circle cx="18" cy="13" r="2"/></svg>',
    "users": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="9" cy="8" r="3"/><path d="M3 19a6 6 0 0 1 12 0"/><circle cx="17" cy="9" r="2.2"/><path d="M16 14.5a4.5 4.5 0 0 1 5 4.5"/></svg>',
    "user": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="8" r="3.5"/><path d="M5 20a7 7 0 0 1 14 0"/></svg>',
    "shield": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3 5 6v6c0 4.5 3 7.8 7 9 4-1.2 7-4.5 7-9V6l-7-3Z"/><path d="m9 12 2 2 4-4"/></svg>',
    "heart": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 20s-7-4.6-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.4-7 10-7 10Z"/></svg>',
    "briefcase": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"/><path d="M12 11v5M9.5 13.5h5"/></svg>',
    "hospital": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="4" y="3" width="16" height="18" rx="1.5"/><path d="M12 7v6M9 10h6"/><path d="M9 21v-4h6v4"/></svg>',
    "activity": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12h4l2.5-6 5 12 2.5-6h4"/></svg>',
    "route": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="6" cy="18" r="2.5"/><circle cx="18" cy="6" r="2.5"/><path d="M8.5 18H12a3 3 0 0 0 0-6h0a3 3 0 0 1 0-6h3.5"/></svg>',
    "check": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m5 12 5 5L20 7"/></svg>',
    "phone": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92Z"/></svg>',
    "mail": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>',
    "map-pin": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 21s7-6 7-11a7 7 0 0 0-14 0c0 5 7 11 7 11Z"/><circle cx="12" cy="10" r="2.5"/></svg>',
    "file": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8Z"/><path d="M14 2v6h6"/><path d="M8 13h8M8 17h6"/></svg>',
    "lock": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/></svg>',
    "award": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="9" r="5"/><path d="M8.5 13.5 7 21l5-2.5L17 21l-1.5-7.5"/></svg>',
    "printer": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 9V3h12v6"/><rect x="3" y="9" width="18" height="8" rx="2"/><path d="M6 15h12v6H6Z"/></svg>',
}

def ecg_divider():
    return (
        '<div class="ecg-divider" aria-hidden="true">'
        '<svg class="ecg-svg" viewBox="0 0 1200 28" preserveAspectRatio="none">'
        '<path class="ecg-path" d="M0 14 H160 L170 14 L176 7 L184 23 L192 14 H480 '
        'L492 14 L498 6 L506 24 L514 14 H800 L810 14 L816 5 L824 24 L832 14 H1040 '
        'L1048 14 L1054 8 L1062 21 L1070 14 H1200"/>'
        '<circle class="ecg-node" cx="400" cy="14" r="3"/>'
        '<circle class="ecg-node" cx="760" cy="14" r="3"/>'
        '<circle class="ecg-node" cx="1196" cy="14" r="2.5"/>'
        '</svg></div>'
    )

def org_schema():
    return {
        "@context": "https://schema.org",
        "@type": ["MedicalOrganization", "LocalBusiness"],
        "@id": f"{BASE_URL}/#org",
        "name": "PEGAhealth",
        "alternateName": "Pre-emptive Group of Anaesthesiologists",
        "url": f"{BASE_URL}/",
        "logo": f"{BASE_URL}/assets/logos/pegahealth-logo-full.svg",
        "description": CANONICAL_DESC,
        "telephone": "+91-9099097585",
        "email": EMAIL,
        "address": {
            "@type": "PostalAddress",
            "streetAddress": "B1401, The Capital, Science City Road, Sola",
            "addressLocality": "Ahmedabad",
            "addressRegion": "Gujarat",
            "postalCode": "380060",
            "addressCountry": "IN",
        },
        "geo": {
            "@type": "GeoCoordinates",
            "latitude": "[ADD]",
            "longitude": "[ADD]",
        },
        "areaServed": [
            {"@type": "City", "name": "Ahmedabad"},
            {"@type": "State", "name": "Gujarat"},
        ],
        "medicalSpecialty": ["Anesthesia", "PainMedicine"],
        "founder": {"@id": f"{BASE_URL}/about/clinical-leadership/#mrugesh-prajapati"},
        "sameAs": ["[ADD Google Business Profile URL]", "[ADD LinkedIn URL]"],
    }

def breadcrumb_schema(crumbs, canonical_path):
    items = []
    for idx, (label, path) in enumerate(crumbs, start=1):
        url = f"{BASE_URL}{path}" if path else f"{BASE_URL}{canonical_path}"
        items.append({"@type": "ListItem", "position": idx, "name": label, "item": url})
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": items,
    }

def medical_webpage_schema(name, canonical_path, about_name):
    return {
        "@context": "https://schema.org",
        "@type": "MedicalWebPage",
        "name": name,
        "url": f"{BASE_URL}{canonical_path}",
        "about": {"@type": "MedicalTherapy", "name": about_name},
        "reviewedBy": {"@id": f"{BASE_URL}/about/clinical-leadership/#mrugesh-prajapati"},
        "publisher": {"@id": f"{BASE_URL}/#org"},
    }

def faq_schema(faqs):
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {"@type": "Answer", "text": a},
            }
            for q, a in faqs
        ],
    }

def service_schema(name, canonical_path, desc):
    return {
        "@context": "https://schema.org",
        "@type": "Service",
        "name": name,
        "serviceType": "Anaesthesiologist-led home care",
        "provider": {"@id": f"{BASE_URL}/#org"},
        "areaServed": {"@type": "City", "name": "Ahmedabad"},
        "url": f"{BASE_URL}{canonical_path}",
        "description": desc,
    }

def rel_root(rel_path):
    # rel_path like "index.html" -> "" ; "home-care/index.html" -> "../"
    depth = rel_path.count("/")
    return "../" * depth

def render_breadcrumbs(crumbs, root):
    if not crumbs:
        return ""
    parts = []
    for i, (label, path) in enumerate(crumbs):
        if i == len(crumbs) - 1:
            parts.append(f'<span aria-current="page">{escape(label)}</span>')
        else:
            href = root + path.lstrip("/")
            parts.append(f'<a href="{href}">{escape(label)}</a>')
            parts.append('<span class="breadcrumbs-sep" aria-hidden="true">&#8250;</span>')
    return f'<nav class="breadcrumbs" aria-label="Breadcrumb">{"".join(parts)}</nav>'

def render_faq_block(faqs, prefix="faq", include_toolbar=False):
    toolbar = ""
    if include_toolbar:
        toolbar = (
            '<div class="faq-toolbar">'
            '<input type="search" class="faq-search" data-faq-search '
            'placeholder="Search questions (e.g. ICU, nurse, cost, surgery)..." '
            'aria-label="Search frequently asked questions">'
            '<div class="btn-group" role="tablist" aria-label="Filter questions">'
            '<button class="tab-btn" type="button" role="tab" data-faq-filter="all" aria-selected="true">All</button>'
            '<button class="tab-btn" type="button" role="tab" data-faq-filter="home" aria-selected="false">Home care</button>'
            '<button class="tab-btn" type="button" role="tab" data-faq-filter="anaesthesia" aria-selected="false">Anaesthesia</button>'
            '<button class="tab-btn" type="button" role="tab" data-faq-filter="hospitals" aria-selected="false">For hospitals</button>'
            '</div></div>'
        )
    items = []
    for idx, entry in enumerate(faqs):
        if len(entry) == 3:
            q, a, cat = entry
        else:
            q, a = entry
            cat = "general"
        pid = f"{prefix}-panel-{idx}"
        tid = f"{prefix}-btn-{idx}"
        items.append(
            f'<div class="faq-item" data-faq-item data-faq-cat="{escape(cat)}">'
            f'<button class="faq-trigger" id="{tid}" type="button" aria-expanded="false" aria-controls="{pid}">'
            f'<span>{escape(q)}</span>'
            f'<span class="faq-plus" aria-hidden="true">+</span>'
            f'</button>'
            f'<div class="faq-panel" id="{pid}" role="region" aria-labelledby="{tid}" hidden>'
            f'<p>{a}</p>'
            f'</div></div>'
        )
    empty = '<p class="mt-3" data-faq-empty hidden>No questions matched that search. Try another word, or call <a class="prose-link" href="tel:+919099097585">+91 9099097585</a>.</p>'
    return f'{toolbar}<div class="faq-list">{"".join(items)}</div>{empty}'

def render_siblings(links, root):
    cards = []
    for kicker, title, href in links:
        cards.append(
            f'<a class="sibling-card" href="{root}{href.lstrip("/")}">'
            f'<span>{escape(kicker)}</span>'
            f'<strong>{escape(title)} &#8594;</strong>'
            f'</a>'
        )
    return f'<div class="sibling-links">{"".join(cards)}</div>'

def render_page_hero(eyebrow, h1, answer_html, root, crumbs=None, clinical=True,
                     also_called=None, show_ctas=True, ctas_note="Home when it's safe. Hospital when it's needed."):
    crumb_html = render_breadcrumbs(crumbs, root) if crumbs else ""
    review_html = (
        f'<div class="review-meta">{ICONS["shield"]}<span>{REVIEW_LINE_HTML.format(root=root)}</span></div>'
        if clinical else ""
    )
    also_html = f'<p class="also-called"><strong>Also searched as:</strong> {escape(also_called)}</p>' if also_called else ""
    cta_html = ""
    if show_ctas:
        cta_html = (
            '<div class="mt-4">'
            '<div class="btn-group">'
            f'<a class="btn btn-primary" href="{root}contact/#assessment">Request an assessment</a>'
            f'<a class="btn btn-secondary" href="{PHONE_HREF}">{ICONS["phone"]} Call {PHONE_DISPLAY}</a>'
            '</div>'
            f'<p class="cta-note">{escape(ctas_note)}</p>'
            '</div>'
        )
    return f"""
<section class="page-hero">
  <div class="container">
    {crumb_html}
    <p class="eyebrow" data-type="track">{eyebrow}</p>
    <h1>{escape(h1)}</h1>
    {review_html}
    <div class="answer-box">{answer_html}</div>
    {also_html}
    {cta_html}
  </div>
</section>"""

def render_team_arch():
    return f"""
<div class="team-arch" data-team-arch>
  <div class="team-diagram" role="group" aria-label="PEGAhealth care team structure. Select a role to inspect responsibilities.">
    <button type="button" class="team-node-pill" data-team-node="patient" aria-pressed="false">
      {ICONS["user"]} Patient &amp; family
    </button>
    <div class="team-connector-v" aria-hidden="true"></div>
    <button type="button" class="team-node-lead is-active" data-team-node="lead" aria-pressed="true">
      {ICONS["clipboard"]}
      <div>
        <strong>Lead anaesthesiologist &amp; care coordinator</strong>
        <span>Builds the team and owns one shared care plan</span>
      </div>
    </button>
    <div class="team-connector-v" aria-hidden="true"></div>
    <div class="team-branches">
      <button type="button" class="team-node-card" data-team-node="experts" aria-pressed="false">
        <span class="check-mark">{ICONS["award"]}</span>
        <div>
          <strong>Experts</strong>
          <span>Anaesthesia, critical care and pain</span>
        </div>
      </button>
      <button type="button" class="team-node-card" data-team-node="specialists" aria-pressed="false">
        <span class="check-mark">{ICONS["stethoscope"]}</span>
        <div>
          <strong>Specialists</strong>
          <span>e.g. medicine, surgery, orthopaedics</span>
        </div>
      </button>
      <button type="button" class="team-node-card" data-team-node="super" aria-pressed="false">
        <span class="check-mark">{ICONS["heart"]}</span>
        <div>
          <strong>Super-specialists</strong>
          <span>e.g. cardiology, neurology, nephrology</span>
        </div>
      </button>
      <button type="button" class="team-node-card" data-team-node="allied" aria-pressed="false">
        <span class="check-mark">{ICONS["briefcase"]}</span>
        <div>
          <strong>Allied care</strong>
          <span>Nurses, physiotherapists, caregivers</span>
        </div>
      </button>
    </div>
  </div>
  <div class="team-detail-panel" aria-live="polite">
    <span class="team-detail-eyebrow" data-team-eyebrow>Accountable clinical lead</span>
    <h3 data-team-title>Lead anaesthesiologist &amp; care coordinator</h3>
    <p data-team-body>An anaesthesiologist is trained to watch breathing, heartbeat, oxygen and pain closely. At PEGAhealth, this doctor checks if home is safe first, builds the team, and owns one shared care plan.</p>
    <ul data-team-bullets>
      <li>Conducts the initial clinical assessment before any placement.</li>
      <li>Writes the escalation plan stating when to go to hospital.</li>
      <li>Reviews progress regularly and coordinates all team members.</li>
    </ul>
  </div>
</div>"""

def render_pine_cta(root, heading="Going home from hospital? We'll take it from here.",
                    sub="Talk to our care coordinator about an anaesthesiologist assessment before discharge.",
                    primary_label="Request an assessment", primary_href="contact/#assessment"):
    return f"""
<section class="section surface-pine">
  <div class="container">
    <div class="split-2" style="align-items:center;">
      <div class="reveal">
        <p class="eyebrow">Next step</p>
        <h2>{escape(heading)}</h2>
        <div class="short-rule"></div>
        <p class="lead">{escape(sub)}</p>
      </div>
      <div class="reveal">
        <div class="btn-group">
          <a class="btn btn-primary" href="{root}{primary_href.lstrip('/')}">{escape(primary_label)}</a>
          <a class="btn btn-secondary" href="{PHONE_HREF}">{ICONS["phone"]} Call {PHONE_DISPLAY}</a>
        </div>
        <p class="cta-note">Home when it's safe. Hospital when it's needed.</p>
        <p class="cta-note" style="margin-top:6px;">In an emergency, call 108 or go to the nearest hospital.</p>
      </div>
    </div>
  </div>
</section>"""

NAV_ITEMS = [
    ("home-care", "Home care", "home-care/"),
    ("anaesthesia", "Anaesthesia", "anaesthesia-services/"),
    ("critical-care", "Critical care & pain", "critical-care/"),
    ("hospitals", "For hospitals", "for-hospitals/"),
    ("about", "About", "about/"),
    ("learn", "Learn", "learn/"),
    ("contact", "Contact", "contact/"),
]

def media_figure(root, filename, alt, caption, aspect="16x10", eager=False):
    cls = "media-frame media-frame-4x3" if aspect == "4x3" else "media-frame"
    load_attr = 'loading="eager" fetchpriority="high"' if eager else 'loading="lazy"'
    return (
        f'<figure style="margin:0;" class="reveal-scale">'
        f'<div class="{cls}">'
        f'<img src="{root}assets/images/{filename}" alt="{escape(alt)}" {load_attr} decoding="async" data-parallax>'
        f'</div>'
        f'<figcaption class="media-caption">'
        f'<span>{escape(caption)}</span>'
        f'</figcaption>'
        f'</figure>'
    )

def marquee_band():
    words = [
        "In theatre", "In hospital", "At home",
        "Check", "Team", "Plan", "Care",
        "Precision", "Continuity", "Trust",
    ]
    seq = "".join(f'<span class="marquee-item">{w}</span>' for w in words * 3)
    return f'<div class="continuum-marquee" aria-hidden="true"><div class="marquee-track" data-marquee-track>{seq}</div></div>'

def render_document(
    rel_path,
    canonical_path,
    title,
    meta_desc,
    active_nav,
    body_html,
    extra_schemas=None,
    noindex=False,
):
    root = rel_root(rel_path)
    schemas = [org_schema()]
    if extra_schemas:
        schemas.extend(extra_schemas)
    schema_tags = "\n".join(
        f'  <script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>'
        for s in schemas
    )
    robots_meta = '<meta name="robots" content="noindex, nofollow">' if noindex else '<meta name="robots" content="index, follow">'

    nav_links = []
    for key, label, href in NAV_ITEMS:
        cur = ' aria-current="page"' if active_nav == key else ""
        nav_links.append(f'<li><a class="nav-link" href="{root}{href}"{cur}>{escape(label)}</a></li>')

    html = f"""<!DOCTYPE html>
<html lang="en-IN" class="no-js">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(title)}</title>
  <meta name="description" content="{escape(meta_desc)}">
  {robots_meta}
  <link rel="canonical" href="{BASE_URL}{canonical_path}">
  <meta property="og:site_name" content="PEGAhealth">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{escape(title)}">
  <meta property="og:description" content="{escape(meta_desc)}">
  <meta property="og:url" content="{BASE_URL}{canonical_path}">
  <meta name="theme-color" content="#05402F">
  <link rel="icon" type="image/svg+xml" href="{root}assets/logos/favicon.svg">
  <link rel="apple-touch-icon" href="{root}assets/logos/apple-touch-icon.png">
  <link rel="stylesheet" href="{root}assets/css/styles.css">
{schema_tags}
</head>
<body class="has-mobile-bar">
  <div class="page-loader" id="page-loader" aria-hidden="true">
    <img class="loader-emblem" src="{root}assets/logos/pegahealth-emblem-white.svg" alt="" width="72" height="72">
    <img class="loader-wordmark" src="{root}assets/logos/pegahealth-wordmark-white.svg" alt="PEGAhealth" width="176" height="30">
    <svg class="loader-ecg" viewBox="0 0 260 24" aria-hidden="true">
      <path d="M0 12 H72 L84 12 L92 3 L102 21 L112 12 H152 L162 12 L170 5 L178 19 L186 12 H260"/>
    </svg>
    <p class="loader-caption">Pre-emptive Group of Anaesthesiologists</p>
  </div>

  <a class="skip-link" href="#main">Skip to main content</a>

  <div class="emergency-strip" role="note">
    <div class="emergency-strip-inner">
      <span class="emergency-strip-msg">
        <span class="emergency-dot" aria-hidden="true"></span>
        <span><strong>Emergency:</strong> Call <strong>108</strong><span class="emergency-strip-extra"> or go to the nearest hospital &middot; Home care is not an emergency service</span></span>
      </span>
      <a href="{PHONE_HREF}">{PHONE_DISPLAY}</a>
    </div>
  </div>

  <header class="site-header">
    <div class="header-inner">
      <a class="brand-link" href="{root}" aria-label="PEGAhealth — Pre-emptive Group of Anaesthesiologists home">
        <img class="brand-emblem-mini" src="{root}assets/logos/pegahealth-emblem.svg" alt="" width="30" height="30" aria-hidden="true">
        <img class="brand-wordmark" src="{root}assets/logos/pegahealth-wordmark.svg" alt="PEGAhealth" width="128" height="22">
        <span class="brand-divider" aria-hidden="true"></span>
        <span class="brand-city">Ahmedabad</span>
      </a>

      <nav class="nav-desktop" aria-label="Primary navigation">
        <ul class="nav-list">
          {"".join(nav_links)}
        </ul>
      </nav>

      <nav class="header-tablet-links" aria-label="Quick navigation">
        <a href="{root}home-care/"{' aria-current="page"' if active_nav == 'home-care' else ''}>Home care</a>
        <a href="{root}anaesthesia-services/"{' aria-current="page"' if active_nav == 'anaesthesia' else ''}>Anaesthesia</a>
        <a href="{root}contact/"{' aria-current="page"' if active_nav == 'contact' else ''}>Contact</a>
      </nav>

      <div class="header-right">
        <a class="header-phone-pill" href="{PHONE_HREF}">{ICONS["phone"]} <span>{PHONE_DISPLAY}</span></a>
        <a class="header-call-icon" href="{PHONE_HREF}" aria-label="Call {PHONE_DISPLAY}">{ICONS["phone"]}</a>
        <a class="header-cta" href="{root}contact/#assessment">Request assessment</a>
        <button class="menu-toggle" type="button" data-menu-open aria-expanded="false" aria-controls="mobile-drawer" aria-label="Open menu">
          <span class="hamburger-lines" aria-hidden="true"><span></span><span></span></span>
          <span>Menu</span>
        </button>
      </div>
    </div>
    <div class="scroll-progress" aria-hidden="true"></div>
  </header>

  <div class="mobile-drawer" id="mobile-drawer" aria-hidden="true" role="dialog" aria-modal="true" aria-label="Site navigation">
    <div class="drawer-header">
      <a class="brand-link" href="{root}" aria-label="PEGAhealth home">
        <img class="brand-emblem-mini" src="{root}assets/logos/pegahealth-emblem.svg" alt="" width="28" height="28" aria-hidden="true">
        <img class="brand-wordmark" src="{root}assets/logos/pegahealth-wordmark.svg" alt="PEGAhealth" width="122" height="20">
      </a>
      <button class="menu-toggle menu-toggle-close" type="button" data-menu-close aria-label="Close navigation menu">Close &#10005;</button>
    </div>
    <div class="drawer-body">
      <ul class="drawer-nav">
        <li><a href="{root}">Home <span aria-hidden="true">&#8594;</span></a></li>
        <li><a href="{root}home-care/">Home care <span aria-hidden="true">&#8594;</span></a></li>
        <li><a class="is-sub" href="{root}home-care/nurse-at-home/">Nurse at home</a></li>
        <li><a class="is-sub" href="{root}home-care/care-after-icu/">Care after ICU</a></li>
        <li><a class="is-sub" href="{root}home-care/care-after-surgery/">Care after surgery</a></li>
        <li><a class="is-sub" href="{root}home-care/physiotherapy-at-home/">Physiotherapy at home</a></li>
        <li><a class="is-sub" href="{root}home-care/doctor-visit-at-home/">Doctor visit at home</a></li>
        <li><a class="is-sub" href="{root}home-care/your-care-team/">Your care team</a></li>
        <li><a class="is-sub" href="{root}home-care/how-it-works/">How it works</a></li>
        <li><a href="{root}anaesthesia-services/">Anaesthesia <span aria-hidden="true">&#8594;</span></a></li>
        <li><a href="{root}critical-care/">Critical care &amp; pain <span aria-hidden="true">&#8594;</span></a></li>
        <li><a href="{root}for-hospitals/">For hospitals <span aria-hidden="true">&#8594;</span></a></li>
        <li><a href="{root}about/">About <span aria-hidden="true">&#8594;</span></a></li>
        <li><a href="{root}learn/">Learn <span aria-hidden="true">&#8594;</span></a></li>
        <li><a href="{root}questions/">Questions (FAQ) <span aria-hidden="true">&#8594;</span></a></li>
        <li><a href="{root}contact/">Contact <span aria-hidden="true">&#8594;</span></a></li>
      </ul>
      <div class="btn-group">
        <a class="btn btn-primary" href="{root}contact/#assessment" style="width:100%;">Request an assessment</a>
        <a class="btn btn-secondary" href="{PHONE_HREF}" style="width:100%;">Call {PHONE_DISPLAY}</a>
      </div>
      <p class="cta-note">Home when it's safe. Hospital when it's needed.</p>
    </div>
    <div class="drawer-footer">
      In an emergency, call <strong>108</strong> or go to the nearest hospital. PEGAhealth home care is not an emergency service.
    </div>
  </div>

  <main id="main">
{body_html}
  </main>

  <footer class="site-footer">
    <div class="container">
      <div class="footer-top">
        <div>
          <a href="{root}" aria-label="PEGAhealth home">
            <img class="footer-logo-full" src="{root}assets/logos/pegahealth-logo-full-white.svg" alt="PEGAhealth — Pre-emptive Group of Anaesthesiologists" width="280" height="82">
          </a>
          <p class="footer-tagline">{escape(CANONICAL_DESC)}</p>
        </div>

        <div class="footer-cols">
          <div class="footer-col">
            <h4>Home care</h4>
            <ul>
              <li><a href="{root}home-care/">Home care overview</a></li>
              <li><a href="{root}home-care/nurse-at-home/">Nurse at home</a></li>
              <li><a href="{root}home-care/care-after-icu/">Care after ICU</a></li>
              <li><a href="{root}home-care/care-after-surgery/">Care after surgery</a></li>
              <li><a href="{root}home-care/physiotherapy-at-home/">Physiotherapy at home</a></li>
              <li><a href="{root}home-care/doctor-visit-at-home/">Doctor visit at home</a></li>
              <li><a href="{root}home-care/your-care-team/">Your care team</a></li>
              <li><a href="{root}home-care/how-it-works/">How it works</a></li>
            </ul>
          </div>
          <div class="footer-col">
            <h4>Clinical services</h4>
            <ul>
              <li><a href="{root}anaesthesia-services/">Anaesthesia solutions</a></li>
              <li><a href="{root}critical-care/">Critical care &amp; pain</a></li>
              <li><a href="{root}pain-management/">Pain management</a></li>
              <li><a href="{root}for-hospitals/">For hospitals &amp; surgeons</a></li>
            </ul>
          </div>
          <div class="footer-col">
            <h4>About &amp; trust</h4>
            <ul>
              <li><a href="{root}about/">About PEGAhealth</a></li>
              <li><a href="{root}about/clinical-leadership/">Clinical leadership</a></li>
              <li><a href="{root}about/fact-sheet/">Fact sheet</a></li>
              <li><a href="{root}contact/">Contact &amp; assessment</a></li>
            </ul>
          </div>
          <div class="footer-col">
            <h4>Learn &amp; FAQ</h4>
            <ul>
              <li><a href="{root}questions/">Questions (FAQ)</a></li>
              <li><a href="{root}learn/">Learn articles</a></li>
              <li><a href="{root}learn/after-surgery-family-checklist/">Family checklist</a></li>
              <li><a href="{root}pre-launch/">Pre-launch tracker</a></li>
            </ul>
          </div>
        </div>
      </div>

      <div class="footer-contact-bar">
        <div>
          <span class="footer-contact-label">Phone</span>
          <a class="footer-contact-value" href="{PHONE_HREF}">{PHONE_DISPLAY}</a>
        </div>
        <div>
          <span class="footer-contact-label">Email</span>
          <a class="footer-contact-value" href="mailto:{EMAIL}">{EMAIL}</a>
        </div>
        <div>
          <span class="footer-contact-label">Web</span>
          <a class="footer-contact-value" href="{root}">www.pegahealth.in</a>
        </div>
        <div>
          <span class="footer-contact-label">Visit</span>
          <span class="footer-contact-value">{escape(ADDRESS_SHORT)} &ndash; 380060</span>
        </div>
      </div>

      <div class="footer-mandatory">
        <p><strong>In an emergency, call 108 or go to the nearest hospital. PEGAhealth home care is not an emergency service.</strong></p>
        <p>Services are subject to clinical eligibility, staffing and local availability. Gujarati pages (<code>/gu/</code>) are planned for Phase 2 with native medical review.</p>
      </div>

      <div class="footer-bottom">
        <span>&copy; 2026&ndash;2027 PEGAhealth &middot; Pre-emptive Group of Anaesthesiologists &middot; Ahmedabad, Gujarat</span>
        <div class="footer-legal-links">
          <a href="{root}privacy-notice/">Privacy notice</a>
          <a href="{root}terms/">Terms</a>
          <a href="{root}editorial-policy/">Editorial policy</a>
          <a href="{root}pre-launch/">Draft checklist</a>
        </div>
      </div>
    </div>
  </footer>

  <div class="mobile-sticky-bar" role="region" aria-label="Quick contact actions">
    <a class="btn btn-secondary btn-sm" href="{PHONE_HREF}">{ICONS["phone"]} Call now</a>
    <a class="btn btn-primary btn-sm" href="{root}contact/#assessment">Request assessment</a>
  </div>

  <script src="{root}assets/js/main.js" defer></script>
</body>
</html>
"""
    return html

def write_page(out_root, rel_path, content):
    full_path = os.path.join(out_root, rel_path)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, "w", encoding="utf-8") as fh:
        fh.write(content)
