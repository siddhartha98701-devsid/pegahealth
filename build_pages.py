"""Generates the complete multi-page PEGAhealth website draft + robots.txt, sitemap.xml, llms.txt.

Run: python3 build_pages.py
"""

import os
from html import escape
from build_lib import (
    ADDRESS_SHORT,
    BASE_URL,
    CANONICAL_DESC,
    EMAIL,
    ICONS,
    PHONE_DISPLAY,
    PHONE_HREF,
    breadcrumb_schema,
    ecg_divider,
    faq_schema,
    marquee_band,
    media_figure,
    medical_webpage_schema,
    rel_root,
    render_document,
    render_faq_block,
    render_page_hero,
    render_pine_cta,
    render_siblings,
    render_team_arch,
    service_schema,
    tok,
    write_page,
)

OUT = os.path.dirname(os.path.abspath(__file__))

SITEMAP_URLS = []

def save(rel_path, canonical_path, title, meta_desc, active_nav, body_html,
         extra_schemas=None, noindex=False, add_to_sitemap=True):
    html = render_document(
        rel_path=rel_path,
        canonical_path=canonical_path,
        title=title,
        meta_desc=meta_desc,
        active_nav=active_nav,
        body_html=body_html,
        extra_schemas=extra_schemas,
        noindex=noindex,
    )
    write_page(OUT, rel_path, html)
    if add_to_sitemap and not noindex:
        SITEMAP_URLS.append(canonical_path)


# ==============================================================================
# 1. HOME PAGE (/)
# ==============================================================================
def build_home():
    rel = "index.html"
    root = ""
    home_body = f"""
<section class="hero">
  <div class="container">
    <div class="hero-grid">
      <div class="hero-copy">
        <p class="eyebrow" data-type="track">Ahmedabad, Gujarat &middot; Anaesthesiologist-led care</p>
        <h1>Expert doctors.<br>Care at home.</h1>
        <div class="short-rule"></div>
        <p class="lead">PEGAhealth is a team of anaesthesiologists in Ahmedabad. These are the doctors who keep you safe and pain-free during an operation. We look after patients at home after surgery or an ICU stay, and we provide anaesthesia doctors to hospitals.</p>
        <div class="btn-group">
          <a class="btn btn-primary" href="{root}contact/#assessment">Book a home care visit</a>
          <a class="btn btn-secondary" href="{PHONE_HREF}">{ICONS["phone"]} Call {PHONE_DISPLAY}</a>
        </div>
        <p class="cta-note">Home when it's safe. Hospital when it's needed.</p>
      </div>

      <div class="hero-panel reveal" aria-label="One partner across three care settings">
        <div class="hero-panel-top">
          <img class="hero-emblem" src="{root}assets/logos/pegahealth-emblem.svg" alt="PEGAhealth emblem" width="68" height="68">
          <div class="hero-panel-meta">Pre-emptive Group of<br>Anaesthesiologists<br>Clinical expertise &middot; Connected care</div>
        </div>
        <div class="continuum-steps">
          <a class="continuum-row" href="{root}anaesthesia-services/">
            <span class="continuum-icon">{ICONS["theatre"]}</span>
            <span>
              <span class="continuum-row-label">01 &middot; In theatre</span>
              <span class="continuum-row-title">Anaesthesia solutions</span>
              <span class="continuum-row-sub">Planned &amp; urgent perioperative care for hospitals</span>
            </span>
            <span class="continuum-arrow" aria-hidden="true">&#8594;</span>
          </a>
          <a class="continuum-row" href="{root}critical-care/">
            <span class="continuum-icon">{ICONS["monitor"]}</span>
            <span>
              <span class="continuum-row-label">02 &middot; In hospital</span>
              <span class="continuum-row-title">Critical care &amp; pain</span>
              <span class="continuum-row-sub">ICU support, sedation and interventional pain</span>
            </span>
            <span class="continuum-arrow" aria-hidden="true">&#8594;</span>
          </a>
          <a class="continuum-row" href="{root}home-care/">
            <span class="continuum-icon">{ICONS["home"]}</span>
            <span>
              <span class="continuum-row-label">03 &middot; At home</span>
              <span class="continuum-row-title">Anaesthesiologist-led home care</span>
              <span class="continuum-row-sub">Nursing, recovery, physio &amp; doctor visits</span>
            </span>
            <span class="continuum-arrow" aria-hidden="true">&#8594;</span>
          </a>
        </div>
      </div>
    </div>

    {ecg_divider()}

    <div class="hero-pillars">
      <div>
        <span class="spec-num-wrap"><span class="hero-pillar-num">01</span></span>
        <span class="hero-pillar-title">Precision in theatre</span>
        <span class="hero-pillar-desc">Pre-anaesthesia check, technique choice and continuous monitoring.</span>
      </div>
      <div>
        <span class="spec-num-wrap"><span class="hero-pillar-num">02</span></span>
        <span class="hero-pillar-title">Coordination in hospital</span>
        <span class="hero-pillar-desc">Perioperative insight for complex, high-dependency and pain cases.</span>
      </div>
      <div>
        <span class="spec-num-wrap"><span class="hero-pillar-num">03</span></span>
        <span class="hero-pillar-title">Continuity at home</span>
        <span class="hero-pillar-desc">A doctor checks first, builds your team and stays with one written plan.</span>
      </div>
    </div>
  </div>
</section>

{marquee_band()}

<section class="section surface-white section-flush-top">
  <div class="container">
    <div class="section-header reveal">
      <p class="eyebrow" data-type="track"><span class="eyebrow-num">01</span> What we do</p>
      <h2 data-type="mask">One partner across the care continuum.</h2>
      <p class="lead">PEGAhealth brings anaesthesia, critical care and anaesthesiologist-led home care together under one commitment: patient-centred clinical judgement.</p>
    </div>

    <span class="carousel-hint">Swipe to explore &#8594;</span>
    <div class="grid-3 mobile-carousel" data-carousel>
      <a class="card reveal" href="{root}home-care/">
        <span class="card-icon">{ICONS["home"]}</span>
        <span class="card-eyebrow">At home</span>
        <h3>Care at home</h3>
        <p class="card-body">Nurse at home, care after ICU or surgery, physiotherapy and doctor visits, led by an anaesthesia doctor with one written care plan.</p>
        <div class="card-footer"><span>See home care</span><span aria-hidden="true">&#8594;</span></div>
      </a>

      <a class="card reveal" href="{root}for-hospitals/">
        <span class="card-icon">{ICONS["theatre"]}</span>
        <span class="card-eyebrow">In theatre</span>
        <h3>Anaesthesia for hospitals</h3>
        <p class="card-body">Qualified anaesthesia doctors for operations: check-up before, vigilant care during, and pain control planned from the start.</p>
        <div class="card-footer"><span>For hospitals</span><span aria-hidden="true">&#8594;</span></div>
      </a>

      <a class="card reveal" href="{root}pain-management/">
        <span class="card-icon">{ICONS["target"]}</span>
        <span class="card-eyebrow">In hospital &amp; recovery</span>
        <h3>Pain treatment</h3>
        <p class="card-body">Assessment-led help for pain after surgery and long-term pain, including ultrasound-guided regional nerve blocks and recovery inputs.</p>
        <div class="card-footer"><span>See pain treatment</span><span aria-hidden="true">&#8594;</span></div>
      </a>
    </div>
    <div class="carousel-dots" data-carousel-dots aria-hidden="true"></div>
  </div>
</section>

<section class="section surface-paper">
  <div class="container">
    <div class="split-2" style="align-items:center;">
      <div class="reveal">
        <p class="eyebrow" data-type="track"><span class="eyebrow-num">02</span> Why an anaesthesiologist at home?</p>
        <h2 data-type="mask">The watchfulness of the operating theatre, now at home.</h2>
        <div class="short-rule"></div>
        <p class="lead">During an operation, the anaesthesia doctor watches you all the time: your breathing, heartbeat, oxygen and pain. They notice small changes early and act fast.</p>
        <p class="mt-2">That is exactly what a patient needs in the first days and weeks after leaving the hospital or ICU. At PEGAhealth, we plan for problems before they happen — and we tell you honestly if hospital is the safer place.</p>
        <div class="mt-3">
          <a class="text-link" href="{root}home-care/how-it-works/">See how home care works <span aria-hidden="true">&#8594;</span></a>
        </div>
      </div>

      <div>
        {media_figure(root, "recovery-bedroom.jpg", "Sunlit calm contemporary bedroom prepared for quiet recovery after discharge", "Calm home recovery environment — prepared around comfort, lighting and safety.", aspect="16x10", eager=True)}
      </div>
    </div>

    <div class="pov-block mt-6 reveal" style="max-width:68ch;">
      <p class="eyebrow" data-type="track">Our point of view</p>
      <blockquote data-type="scrub">Clinical care should be precise in the operating room, coordinated in the ward and thoughtfully continued at home.</blockquote>
    </div>
  </div>
</section>

<section class="section surface-white">
  <div class="container">
    <div class="section-header reveal">
      <p class="eyebrow" data-type="track">Across every setting</p>
      <h2 data-type="mask">Designed around calm precision and clear plans.</h2>
      <p class="lead">From the operating room to daily recovery at home, every environment follows one unhurried clinical standard.</p>
    </div>

    <span class="carousel-hint">Swipe gallery &#8594;</span>
    <div class="grid-3 mobile-carousel mobile-carousel-wide" data-carousel>
      {media_figure(root, "theatre-precision.jpg", "Minimalist modern operating theatre ceiling surgical light against calm sage-white walls", "In theatre — calm perioperative precision.", aspect="4x3")}
      {media_figure(root, "care-plan-desk.jpg", "Deep pine linen notebook, minimalist pen and dark pine stethoscope on pale stone surface", "One written care plan — reviewed by your doctor.", aspect="4x3")}
      {media_figure(root, "home-continuity.jpg", "Bright uncluttered modern Indian living room with clear walking space and natural daylight", "At home — safe movement and thoughtful continuity.", aspect="4x3")}
    </div>
    <div class="carousel-dots" data-carousel-dots aria-hidden="true"></div>
  </div>
</section>

<section class="section surface-paper">
  <div class="container">
    <div class="section-header-split reveal">
      <div class="section-header-main">
        <p class="eyebrow" data-type="track"><span class="eyebrow-num">03</span> How it works</p>
        <h2 data-type="mask">Check. Team. Plan. Care.</h2>
        <p class="lead mt-2">Four simple steps, so your family always knows who is looking after you, what they watch for, and what happens if things change.</p>
      </div>
      <a class="text-link" href="{root}home-care/how-it-works/">View full 6-step pathway <span aria-hidden="true">&#8594;</span></a>
    </div>

    <span class="carousel-hint">Swipe steps &#8594;</span>
    <div class="grid-4 mobile-carousel" data-carousel>
      <div class="card reveal">
        <span class="spec-num-wrap"><span class="spec-num">01</span></span>
        <h3>We check</h3>
        <p class="card-body">Our doctor checks if home is safe for the patient before care begins.</p>
      </div>
      <div class="card reveal">
        <span class="spec-num-wrap"><span class="spec-num">02</span></span>
        <h3>We build your team</h3>
        <p class="card-body">Doctors, specialists, nurses and physiotherapists, chosen for the patient.</p>
      </div>
      <div class="card reveal">
        <span class="spec-num-wrap"><span class="spec-num">03</span></span>
        <h3>We plan ahead</h3>
        <p class="card-body">A written plan lists the warning signs and what we do for each one.</p>
      </div>
      <div class="card reveal">
        <span class="spec-num-wrap"><span class="spec-num">04</span></span>
        <h3>We stay with you</h3>
        <p class="card-body">One doctor leads, checks progress and arranges hospital care if needed.</p>
      </div>
    </div>
    <div class="carousel-dots" data-carousel-dots aria-hidden="true"></div>
  </div>
</section>

<section class="section surface-paper">
  <div class="container">
    <div class="section-header-split reveal">
      <div class="section-header-main">
        <p class="eyebrow"><span class="eyebrow-num">04</span> Your care team</p>
        <h2>One team. One plan. One doctor in charge.</h2>
        <p class="lead mt-2">Your team can include specialist doctors such as heart, brain or kidney specialists, along with nurses and physiotherapists. You always have one person to call. Select any role below to inspect how coordination works.</p>
      </div>
      <a class="text-link" href="{root}home-care/your-care-team/">Meet the care team <span aria-hidden="true">&#8594;</span></a>
    </div>

    <div class="reveal">
      {render_team_arch()}
    </div>
  </div>
</section>

<section class="section surface-white">
  <div class="container">
    <div class="section-header reveal">
      <p class="eyebrow"><span class="eyebrow-num">05</span> What we always do</p>
      <h2>Six commitments behind every care plan.</h2>
      <p class="lead">Built around clear clinical roles, honest scope, and written expectations before care starts.</p>
    </div>

    <div class="grid-3">
      <div class="spec-row" style="grid-template-columns:36px 1fr; padding:20px 0; border-top:1px solid var(--pine);">
        <span class="spec-icon">{ICONS["award"]}</span>
        <div><h3 class="spec-title">Qualified, checked professionals</h3><p class="spec-desc mt-1">Credentialled doctors, nurses and therapists assigned to match clinical needs.</p></div>
      </div>
      <div class="spec-row" style="grid-template-columns:36px 1fr; padding:20px 0; border-top:1px solid var(--pine);">
        <span class="spec-icon">{ICONS["users"]}</span>
        <div><h3 class="spec-title">Clear roles</h3><p class="spec-desc mt-1">Defined responsibilities across patient, family, nurse, specialist and hospital team.</p></div>
      </div>
      <div class="spec-row" style="grid-template-columns:36px 1fr; padding:20px 0; border-top:1px solid var(--pine);">
        <span class="spec-icon">{ICONS["lock"]}</span>
        <div><h3 class="spec-title">Private, careful records</h3><p class="spec-desc mt-1">Clear documentation handled with confidentiality under DPDP Act 2023 principles.</p></div>
      </div>
      <div class="spec-row" style="grid-template-columns:36px 1fr; padding:20px 0;">
        <span class="spec-icon">{ICONS["clipboard"]}</span>
        <div><h3 class="spec-title">Training &amp; case reviews</h3><p class="spec-desc mt-1">Ongoing review of care plans and clinical handovers by the lead doctor.</p></div>
      </div>
      <div class="spec-row" style="grid-template-columns:36px 1fr; padding:20px 0;">
        <span class="spec-icon">{ICONS["shield"]}</span>
        <div><h3 class="spec-title">Safety &amp; escalation</h3><p class="spec-desc mt-1">Every written plan states warning signs and when to take the patient to hospital.</p></div>
      </div>
      <div class="spec-row" style="grid-template-columns:36px 1fr; padding:20px 0;">
        <span class="spec-icon">{ICONS["file"]}</span>
        <div><h3 class="spec-title">Costs written down first</h3><p class="spec-desc mt-1">Services and fees are shared in writing after the check-up, before care begins.</p></div>
      </div>
    </div>
  </div>
</section>

<section class="section surface-paper">
  <div class="container">
    <div class="section-header-split reveal">
      <div class="section-header-main">
        <p class="eyebrow"><span class="eyebrow-num">06</span> Helpful reading</p>
        <h2>Plain-language guides for families.</h2>
        <p class="lead mt-2">Every article names its writer, the reviewing doctor with registration number, and the review date — no patient stories, only clear medical education.</p>
      </div>
      <a class="text-link" href="{root}learn/">All guides &amp; checklist <span aria-hidden="true">&#8594;</span></a>
    </div>

    <span class="carousel-hint">Swipe guides &#8594;</span>
    <div class="grid-3 mobile-carousel" data-carousel>
      <a class="card reveal" href="{root}learn/what-does-an-anaesthesiologist-do/">
        <span class="card-eyebrow">Anaesthesia explainer</span>
        <h3>What does an anaesthesiologist actually do?</h3>
        <p class="card-body">Understand how anaesthesia doctors keep you safe before, during and after surgery — and why their training suits complex home recovery.</p>
        <div class="card-footer"><span>Reviewed {tok("DATE")}</span><span aria-hidden="true">&#8594;</span></div>
      </a>
      <a class="card reveal" href="{root}learn/bringing-someone-home-after-icu/">
        <span class="card-eyebrow">Home care guide</span>
        <h3>Bringing someone home after ICU: what families should prepare</h3>
        <p class="card-body">A calm, practical look at the questions to ask before discharge, warning signs to watch for, and how a written plan helps.</p>
        <div class="card-footer"><span>Reviewed {tok("DATE")}</span><span aria-hidden="true">&#8594;</span></div>
      </a>
      <a class="card reveal" href="{root}learn/after-surgery-family-checklist/">
        <span class="card-eyebrow">Printable tool</span>
        <h3>Bringing someone home after surgery: a family checklist</h3>
        <p class="card-body">An interactive, printable checklist covering medicines, wound care, home safety, equipment and when to call 108.</p>
        <div class="card-footer"><span>Open checklist</span><span aria-hidden="true">&#8594;</span></div>
      </a>
    </div>
    <div class="carousel-dots" data-carousel-dots aria-hidden="true"></div>
  </div>
</section>

{render_pine_cta(root)}
"""
    save(
        rel,
        "/",
        "Home Care and Anaesthesia Doctors in Ahmedabad | PEGAhealth",
        "Doctor-led home care in Ahmedabad: nurse at home, care after ICU or surgery, physiotherapy. Led by anaesthesia specialists. Call +91 9099097585.",
        "",
        home_body,
    )


# ==============================================================================
# 2. HOME CARE PILLAR (/home-care/)
# ==============================================================================
def build_home_care_pillar():
    rel = "home-care/index.html"
    root = rel_root(rel)
    canon = "/home-care/"
    faqs = [
        ("Can every patient be cared for at home?",
         "No. Some patients are safer in hospital. That is why our doctor checks first, and why every plan says when the patient should go to hospital. Home when it's safe. Hospital when it's needed."),
        ("What if the patient gets worse at night?",
         "Before care starts, we agree who the nurse calls, what our doctor will decide, and how the patient gets to hospital. In an emergency, always call 108 first."),
        ("How much does home care cost in Ahmedabad?",
         "It depends on the care needed and how many hours. We give you the cost in writing after the check-up, before care starts. " + tok("ADD starting prices when fixed")),
        ("Which areas do you cover?",
         "We operate from Sola, Science City Road, Ahmedabad. Exact service areas around Ahmedabad and Gandhinagar are being confirmed prior to launch: " + tok("confirm coverage list") + "."),
    ]
    body = render_page_hero(
        "Home care pillar &middot; Ahmedabad",
        "Home care in Ahmedabad, led by expert doctors",
        "<p>PEGAhealth gives home care in Ahmedabad that is led by anaesthesiologists, the doctors who keep you safe during an operation. Our doctor first checks if home is safe. Then we build a team for the patient and write a plan for what to watch and what to do if things change.</p>",
        root,
        crumbs=[("Home", "/"), ("Home care", canon)],
        clinical=True,
        also_called="home health care Ahmedabad, doctor-led home care, anaesthesiologist-led home care",
    ) + f"""
<section class="section surface-white">
  <div class="container">
    <div class="split-2" style="align-items:center;">
      <div class="reveal">
        <h2 data-type="mask">Why should an anaesthesia doctor lead home care?</h2>
        <div class="short-rule"></div>
        <p class="lead">These doctors are trained to watch breathing, heartbeat, oxygen and pain, and to act early when something changes.</p>
        <p class="mt-2">A patient who has just come home from surgery or the ICU needs exactly this watchfulness. We plan for problems before they happen.</p>
        <div class="mt-4">
          {media_figure(root, "care-plan-desk.jpg", "Minimalist flat-lay of a dark pine stethoscope and linen care plan notebook on pale stone", "Every home care patient begins with a written plan led by an anaesthesiologist.", aspect="4x3")}
        </div>
      </div>
      <div class="reveal">
        <h2>How does home care work?</h2>
        <div class="short-rule"></div>
        <ol class="timeline">
          <li class="timeline-item is-highlight">
            <div class="timeline-track"><span class="timeline-dot"></span><span class="timeline-line"></span></div>
            <div><span class="timeline-step-num">01</span><h3 class="timeline-title">We check</h3><p class="timeline-desc">Our doctor checks if home is safe for the patient.</p></div>
          </li>
          <li class="timeline-item">
            <div class="timeline-track"><span class="timeline-dot"></span><span class="timeline-line"></span></div>
            <div><span class="timeline-step-num">02</span><h3 class="timeline-title">We build your team</h3><p class="timeline-desc">Doctors, specialists, nurses and physiotherapists chosen for the patient.</p></div>
          </li>
          <li class="timeline-item">
            <div class="timeline-track"><span class="timeline-dot"></span><span class="timeline-line"></span></div>
            <div><span class="timeline-step-num">03</span><h3 class="timeline-title">We plan ahead</h3><p class="timeline-desc">Warning signs and what we do for each one, written down clearly.</p></div>
          </li>
          <li class="timeline-item">
            <div class="timeline-track"><span class="timeline-dot"></span></div>
            <div><span class="timeline-step-num">04</span><h3 class="timeline-title">We stay with you</h3><p class="timeline-desc">One doctor leads, checks progress and arranges hospital care if needed.</p></div>
          </li>
        </ol>
      </div>
    </div>
  </div>
</section>

<section class="section surface-paper">
  <div class="container">
    <div class="section-header reveal">
      <p class="eyebrow" data-type="track">Home care services</p>
      <h2 data-type="mask">What care can we give at home?</h2>
      <p class="lead">Every service is planned inside one shared care plan coordinated by your lead anaesthesiologist.</p>
    </div>

    <span class="carousel-hint">Swipe services &#8594;</span>
    <div class="grid-3 mobile-carousel" data-carousel>
      <a class="card reveal" href="{root}home-care/nurse-at-home/">
        <span class="card-icon">{ICONS["briefcase"]}</span>
        <h3>Nurse at home</h3>
        <p class="card-body">Planned nursing shifts for wound care, injections, drips, tubes and daily checks — following a doctor's written plan.</p>
        <div class="card-footer"><span>Learn more</span><span>&#8594;</span></div>
      </a>
      <a class="card reveal" href="{root}home-care/care-after-icu/">
        <span class="card-icon">{ICONS["monitor"]}</span>
        <h3>Care after ICU</h3>
        <p class="card-body">Structured step-down support at home for selected high-dependency patients after an ICU stay.</p>
        <div class="card-footer"><span>Learn more</span><span>&#8594;</span></div>
      </a>
      <a class="card reveal" href="{root}home-care/care-after-surgery/">
        <span class="card-icon">{ICONS["bed"]}</span>
        <h3>Care after surgery</h3>
        <p class="card-body">Pain control, wound care, medicines, mobility and monitoring in the crucial days after an operation.</p>
        <div class="card-footer"><span>Learn more</span><span>&#8594;</span></div>
      </a>
      <a class="card reveal" href="{root}home-care/physiotherapy-at-home/">
        <span class="card-icon">{ICONS["activity"]}</span>
        <h3>Physiotherapy at home</h3>
        <p class="card-body">Mobility, functional recovery and rehabilitation aligned directly with the doctor and nursing plan.</p>
        <div class="card-footer"><span>Learn more</span><span>&#8594;</span></div>
      </a>
      <a class="card reveal" href="{root}home-care/doctor-visit-at-home/">
        <span class="card-icon">{ICONS["stethoscope"]}</span>
        <h3>Doctor visit at home</h3>
        <p class="card-body">Planned anaesthesiologist and specialist reviews at home to adjust the care plan and speak with your family.</p>
        <div class="card-footer"><span>Learn more</span><span>&#8594;</span></div>
      </a>
      <a class="card reveal" href="{root}home-care/your-care-team/">
        <span class="card-icon">{ICONS["users"]}</span>
        <h3>Your care team</h3>
        <p class="card-body">See how our lead anaesthesiologist brings in experts, specialists and super-specialists around one plan.</p>
        <div class="card-footer"><span>Meet the model</span><span>&#8594;</span></div>
      </a>
    </div>
    <div class="carousel-dots" data-carousel-dots aria-hidden="true"></div>
  </div>
</section>

<section class="section surface-white">
  <div class="container">
    <div class="split-2">
      <div class="reveal">
        <h2>Who is home care for?</h2>
        <div class="short-rule"></div>
        <ul class="check-list">
          <li><span class="check-mark">{ICONS["check"]}</span><span><strong>Someone coming home after an operation</strong> who needs safe wound, pain and medicine support.</span></li>
          <li><span class="check-mark">{ICONS["check"]}</span><span><strong>Someone leaving the ICU or hospital</strong> who still needs close monitoring and a written escalation plan.</span></li>
          <li><span class="check-mark">{ICONS["check"]}</span><span><strong>Someone who needs a nurse every day</strong> following clear medical instructions.</span></li>
          <li><span class="check-mark">{ICONS["check"]}</span><span><strong>Someone learning to walk and move again</strong> with physiotherapy linked to one plan.</span></li>
        </ul>
        <p class="mt-3" style="font-size:14px;">Elderly &amp; bedridden patient care at home: {tok("confirm before publishing dedicated service page")}.</p>
      </div>
      <div class="reveal">
        <div class="safety-callout">
          <h3>Limits &amp; honest scope</h3>
          <p><strong>Home is not a substitute for every hospital service.</strong> Some patients are safer in hospital, and we will tell you honestly after the doctor's check if home care is not appropriate.</p>
          <p>Services are subject to clinical eligibility, staffing and local availability. <strong>Medical emergencies require emergency services (call 108) or hospital care.</strong></p>
        </div>
        <div class="mt-4">
          <h3 class="mb-2">Likely service areas around Sola {tok("confirm coverage")}</h3>
          <ul class="chip-list chip-list-scroll">
            <li class="chip">Sola &amp; Science City</li>
            <li class="chip">Thaltej &amp; Bodakdev</li>
            <li class="chip">Satellite &amp; Vastrapur</li>
            <li class="chip">Prahlad Nagar &amp; SG Highway</li>
            <li class="chip">Bopal &amp; South Bopal</li>
            <li class="chip">Gota &amp; Chandkheda</li>
            <li class="chip chip-muted">Gandhinagar {tok("confirm")}</li>
          </ul>
          <p class="mt-2" style="font-size:13.5px;">Dedicated locality pages will be published only for confirmed areas, each with true local escalation details.</p>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section surface-paper">
  <div class="container-narrow">
    <div class="section-header reveal">
      <p class="eyebrow">FAQ</p>
      <h2>Questions families ask</h2>
    </div>
    {render_faq_block(faqs, prefix="hc-faq")}
    <p class="mt-4"><a class="text-link" href="{root}questions/">See all questions &amp; answers <span aria-hidden="true">&#8594;</span></a></p>
  </div>
</section>

{render_pine_cta(root)}
"""
    save(
        rel, canon,
        "Home Care in Ahmedabad, Led by Anaesthesia Doctors | PEGAhealth",
        "Nurse at home, care after ICU or surgery, physiotherapy and doctor visits in Ahmedabad. A doctor checks first, builds your team and plans ahead.",
        "home-care", body,
        extra_schemas=[
            breadcrumb_schema([("Home", "/"), ("Home care", canon)], canon),
            medical_webpage_schema("Anaesthesiologist-led home care in Ahmedabad", canon, "Home care"),
            faq_schema([(q, a.replace(tok("ADD starting prices when fixed"), "").replace(tok("confirm coverage list"), "")) for q, a in faqs]),
        ],
    )


# ==============================================================================
# 3. HOME CARE SUB-PAGES (Reusable structured builder per SEO plan p.16-17)
# ==============================================================================
def build_home_care_subpages():
    pages = [
        {
            "slug": "nurse-at-home",
            "title": "Nurse at Home in Ahmedabad, Doctor-Planned | PEGAhealth",
            "meta": "Trained nurse at home in Ahmedabad for wound care, injections, drips, tubes and daily checks — following a written plan made by our anaesthesia doctor.",
            "h1": "A trained nurse at home, with a doctor's plan",
            "eyebrow": "Home care &middot; Nursing",
            "crumb": "Nurse at home",
            "also": "home nursing, nursing care at home, skilled nursing, ghar par nurse",
            "answer": "Our trained nurse comes to your home for wound care, injections, drips, tubes and daily checks. The nurse follows a written plan made by our doctor, and calls the doctor if anything changes.",
            "included": [
                ("Wound & dressing care", "Planned dressing changes and close watch for signs of infection."),
                ("Injections, IV drips & medicines", "Given strictly to the treating doctor's written prescription."),
                ("Tubes & daily checks", "Care of catheters, feeding tubes and regular observation logs."),
                ("Shift planning", "Planned nursing shifts matched to the patient's clinical need (round-the-clock options " + tok("confirm availability") + ")."),
            ],
            "who": [
                "Patients discharged after surgery who need daily dressing or injections.",
                "People needing regular vital checks (breathing, pulse, oxygen, temperature).",
                "Families who want one written medical plan connecting nurse and doctor.",
            ],
            "limits": "A nurse at home works inside the limits of a written plan and is not an emergency service. If breathing worsens, chest pain starts, or sudden confusion appears, call 108 or go to hospital immediately.",
            "faqs": [
                ("Do you give a nurse at home 24 hours a day?", "We arrange nurses for the hours the patient needs, from planned visits to extended shifts. Round-the-clock availability depends on clinical eligibility and staffing " + tok("confirm before claiming 24/7") + "."),
                ("How much does a nurse at home cost in Ahmedabad?", "It depends on the care level and hours needed. We share the exact fee in writing after the doctor's check, before care starts."),
                ("Who supervises the nurse at home?", "A PEGAhealth lead anaesthesiologist writes the care plan, defines warning signs and reviews documented logs regularly."),
            ],
            "siblings": [
                ("Up to pillar", "Home care overview", "home-care/"),
                ("Related care", "Care after surgery", "home-care/care-after-surgery/"),
                ("Related care", "Doctor visit at home", "home-care/doctor-visit-at-home/"),
            ],
        },
        {
            "slug": "care-after-icu",
            "title": "Care at Home After ICU in Ahmedabad | PEGAhealth",
            "meta": "Structured step-down care at home after ICU discharge in Ahmedabad. An anaesthesiologist checks safety first, plans monitoring and sets warning signs.",
            "h1": "Out of the ICU. Still in safe hands.",
            "eyebrow": "Home care &middot; Step-down care",
            "crumb": "Care after ICU",
            "also": "ICU care at home, step-down care, care after ICU discharge (note: home care is never equivalent to a hospital ICU)",
            "answer": "Leaving the ICU does not mean the risk is over. Our doctor checks if home is safe, sets up the right equipment and nurse, and writes down the warning signs and what to do for each one.",
            "included": [
                ("Pre-discharge suitability check", "An anaesthesiologist reviews whether home is clinically safe before transfer."),
                ("Close monitoring plan", "Clear targets for oxygen, breathing, heartbeat, blood pressure and pain."),
                ("Equipment coordination", "Equipment such as oxygen, monitors or a hospital bed arranged where needed " + tok("confirm equipment list") + "."),
                ("Written escalation pathway", "Every plan names exact warning signs and how the patient returns to hospital if needed."),
            ],
            "who": [
                "Selected high-dependency patients medically cleared for step-down recovery at home.",
                "Families preparing to bring a loved one home after a prolonged ICU stay.",
                "Patients needing coordinated input from specialists alongside nursing care.",
            ],
            "limits": "PEGAhealth does not promise hospital-level 'Home ICU' safety. Unstable patients belong in a hospital ICU. In any medical emergency, call 108 or go to the nearest hospital.",
            "faqs": [
                ("Can a patient go home straight from the ICU?", "Sometimes, if the doctor says home is safe. Our doctor checks first and tells you honestly if hospital is the better place."),
                ("Can you set up ICU equipment at home?", "We arrange the equipment the patient needs, such as oxygen, monitors or a hospital bed, after our doctor's check " + tok("confirm equipment list") + "."),
                ("What if the patient gets worse at night?", "The nurse follows the written plan and calls our doctor. If hospital care is needed, we help arrange escalation. In an emergency, call 108 first."),
            ],
            "siblings": [
                ("Up to pillar", "Home care overview", "home-care/"),
                ("Related care", "Nurse at home", "home-care/nurse-at-home/"),
                ("Related care", "Your care team", "home-care/your-care-team/"),
            ],
        },
        {
            "slug": "care-after-surgery",
            "title": "Care at Home After Surgery in Ahmedabad | PEGAhealth",
            "meta": "Post-operative care at home in Ahmedabad led by anaesthesiologists: pain control, wound dressing, medicines, walking and early warning-sign checks.",
            "h1": "Safe recovery at home after an operation",
            "eyebrow": "Home care &middot; Post-discharge",
            "crumb": "Care after surgery",
            "also": "post-operative care, post-surgery care, recovery care, wound dressing at home",
            "answer": "The first days after an operation matter most. We help with pain, wounds, eating, walking and medicines at home, and our doctor watches for problems like infection, clots or breathing trouble.",
            "included": [
                ("Pain control follow-through", "Continuing the pain-relief plan started in theatre so recovery feels manageable."),
                ("Wound, drain & medicine care", "Structured checks, dressings and clear medicine schedules."),
                ("Mobility & nutrition support", "Safe early movement with physiotherapy linked into the same care plan."),
                ("Early warning-sign tracking", "Watching breathing, fever, swelling and wound changes against the surgeon's handover."),
            ],
            "who": [
                "Patients returning home after major abdominal, orthopaedic or joint procedures.",
                "Older adults needing calm, structured support in the first two weeks post-surgery.",
                "Families who want a written discharge plan shared with the operating hospital team.",
            ],
            "limits": "Surgical complications such as uncontrolled bleeding, high fever, severe shortness of breath or chest pain require immediate hospital review or calling 108.",
            "faqs": [
                ("Who leads care after surgery at home?", "An anaesthesiologist leads the home care plan, coordinating with your surgeon and nursing team on one shared document."),
                ("Will I have a written discharge checklist?", "Yes. You can also explore our free printable guide: Bringing someone home after surgery: a family checklist."),
                ("How soon can home care start after discharge?", "Exact turnaround depends on the clinical check and team readiness " + tok("ADD typical hours once confirmed") + "."),
            ],
            "siblings": [
                ("Up to pillar", "Home care overview", "home-care/"),
                ("Related care", "Physiotherapy at home", "home-care/physiotherapy-at-home/"),
                ("Helpful tool", "Family discharge checklist", "learn/after-surgery-family-checklist/"),
            ],
        },
        {
            "slug": "physiotherapy-at-home",
            "title": "Physiotherapy at Home in Ahmedabad | PEGAhealth",
            "meta": "Physiotherapy at home in Ahmedabad integrated with your doctor's and nurse's written care plan for mobility, functional recovery and rehabilitation.",
            "h1": "Physiotherapy at home, part of one care plan",
            "eyebrow": "Home care &middot; Rehabilitation",
            "crumb": "Physiotherapy at home",
            "also": "home physio, rehabilitation at home, physio after knee replacement, stroke physiotherapy at home",
            "answer": "Our physiotherapist helps the patient sit, stand and walk again at home. The exercises are part of the same care plan, so the doctor and nurse know how the patient is doing.",
            "included": [
                ("Functional mobility goals", "Step-by-step plans for bed mobility, sitting balance, standing and safe walking."),
                ("Post-surgery rehab", "Guided movement aligned with your surgeon's precautions and pain plan."),
                ("Breathing & chest exercises", "Important for patients recovering after long hospital or ICU stays."),
                ("Shared progress notes", "Physio notes feed straight back to the lead doctor and home nurse."),
            ],
            "who": [
                "Patients rebuilding strength after surgery, joint replacement or prolonged bed rest.",
                "Individuals recovering from stroke or neurological illness " + tok("confirm sub-specialty coverage") + ".",
                "Patients who benefit from pain review alongside physical rehabilitation.",
            ],
            "limits": "Exercise intensity is adjusted carefully for safety. New chest pain, dizziness, sudden weakness or severe breathlessness during activity means stopping immediately and calling 108 or a doctor.",
            "faqs": [
                ("Why link physiotherapy to an anaesthesiologist's care plan?", "Pain and breathing affect how well a patient moves. Having pain control, nursing and physiotherapy on one shared plan avoids conflicting instructions."),
                ("Do you share progress updates with our family?", "Yes. Regular updates and written goals are shared with the family as part of care coordination."),
                ("Can physiotherapy begin after a knee replacement?", "Rehab follows your orthopaedic surgeon's clearance and precautions " + tok("confirm dedicated situation page") + "."),
            ],
            "siblings": [
                ("Up to pillar", "Home care overview", "home-care/"),
                ("Related care", "Care after surgery", "home-care/care-after-surgery/"),
                ("Related care", "Your care team", "home-care/your-care-team/"),
            ],
        },
        {
            "slug": "doctor-visit-at-home",
            "title": "Doctor Visit at Home in Ahmedabad | PEGAhealth",
            "meta": "Planned doctor visit at home in Ahmedabad led by anaesthesiologists to check recovery, update the care plan, answer family questions and guide escalation.",
            "h1": "A doctor who comes to your home",
            "eyebrow": "Home care &middot; Medical reviews",
            "crumb": "Doctor visit at home",
            "also": "home visit doctor, doctor home visit, specialist visit at home",
            "answer": "Our doctor comes home to check the patient, change the plan and speak with the family. It is planned care, not an emergency service. In an emergency, call 108.",
            "included": [
                ("Clinical assessment", "Detailed review of breathing, heart rate, oxygen, pain, wounds and medicines."),
                ("Written care plan update", "Clear adjustments shared with both the family and the nursing team."),
                ("Specialist coordination", "Arranging referral input from other specialists when clinically required and available."),
                ("Honest escalation advice", "Clear guidance when staying home is safe — and when hospital care is needed."),
            ],
            "who": [
                "Patients unable to travel comfortably for routine post-discharge reviews.",
                "Families considering starting nurse-led home care after hospital or ICU stay.",
                "Patients needing coordinated review of pain, oxygen or recovery progress.",
            ],
            "limits": "Doctor home visits are scheduled, planned visits — never an emergency response service. For sudden severe symptoms, call 108 or go to the nearest hospital.",
            "faqs": [
                ("Is a doctor visit at home an emergency service?", "No. Planned doctor visits are scheduled after enquiry. For medical emergencies, always call 108 or go to the nearest hospital."),
                ("Can specialist doctors visit at home too?", "When needed, our lead doctor brings in specialists such as a heart, brain or kidney doctor and keeps everyone on one plan. This depends on availability."),
                ("What happens during the first home assessment?", "An anaesthesiologist checks whether home is safe, listens to your family's goals, explains what is and isn't possible at home, and provides a written plan and fee quote."),
            ],
            "siblings": [
                ("Up to pillar", "Home care overview", "home-care/"),
                ("Related care", "How it works", "home-care/how-it-works/"),
                ("Related care", "Care after ICU", "home-care/care-after-icu/"),
            ],
        },
    ]

    for p in pages:
        rel = f"home-care/{p['slug']}/index.html"
        root = rel_root(rel)
        canon = f"/home-care/{p['slug']}/"
        inc_rows = "".join(
            f'<div class="spec-row spec-row-no-icon"><span class="spec-num">{i:02d}</span>'
            f'<h3 class="spec-title">{escape(t)}</h3><p class="spec-desc">{d}</p></div>'
            for i, (t, d) in enumerate(p["included"], start=1)
        )
        who_items = "".join(
            f'<li><span class="check-mark">{ICONS["check"]}</span><span>{escape(w)}</span></li>'
            for w in p["who"]
        )
        body = render_page_hero(
            p["eyebrow"], p["h1"], f"<p>{p['answer']}</p>", root,
            crumbs=[("Home", "/"), ("Home care", "/home-care/"), (p["crumb"], canon)],
            clinical=True, also_called=p["also"],
        ) + f"""
<section class="section surface-white">
  <div class="container">
    <div class="section-header reveal">
      <p class="eyebrow">What is included</p>
      <h2>Planned around clinical need, written down clearly.</h2>
      <p class="lead">An anaesthesiologist is the doctor who keeps you safe and pain-free during an operation, and watches over you until you recover.</p>
    </div>
    <div class="spec-list reveal">{inc_rows}</div>
  </div>
</section>

<section class="section surface-paper">
  <div class="container">
    <div class="split-2">
      <div class="reveal">
        <h2>Who this service is for</h2>
        <div class="short-rule"></div>
        <ul class="check-list">{who_items}</ul>
      </div>
      <div class="reveal">
        <div class="safety-callout">
          <h3>Limits &amp; when hospital care is safer</h3>
          <p>{escape(p["limits"])}</p>
          <p>Services are subject to clinical eligibility, staffing and local availability.</p>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section surface-white">
  <div class="container-narrow">
    <div class="section-header reveal">
      <p class="eyebrow">Common questions</p>
      <h2>Questions about {escape(p["crumb"].lower())}</h2>
    </div>
    {render_faq_block(p["faqs"], prefix=p["slug"])}
    <div class="mt-6">
      <h3 class="mb-2">Explore related care</h3>
      {render_siblings(p["siblings"], root)}
    </div>
  </div>
</section>

{render_pine_cta(root)}
"""
        save(
            rel, canon, p["title"], p["meta"], "home-care", body,
            extra_schemas=[
                breadcrumb_schema([("Home", "/"), ("Home care", "/home-care/"), (p["crumb"], canon)], canon),
                medical_webpage_schema(p["crumb"] + " in Ahmedabad", canon, p["crumb"]),
                service_schema(p["crumb"], canon, p["answer"]),
                faq_schema(p["faqs"]),
            ],
        )


# ==============================================================================
# 4. YOUR CARE TEAM (/home-care/your-care-team/)
# ==============================================================================
def build_care_team():
    rel = "home-care/your-care-team/index.html"
    root = rel_root(rel)
    canon = "/home-care/your-care-team/"
    faqs = [
        ("Who is in charge of my care team?", "One lead PEGAhealth anaesthesiologist checks the patient, builds the team, owns the shared care plan and serves as the accountable clinical lead."),
        ("Can specialists such as a heart or brain doctor join?", "Yes, when clinically required and subject to availability. Our lead doctor brings in specialists and keeps everyone aligned on one plan."),
        ("Will our family have to repeat everything to different people?", "No. One written care plan and one point of contact keep family updates clear and coordinated."),
    ]
    body = render_page_hero(
        "Home care &middot; Care team model",
        "One team. One plan. One doctor in charge.",
        "<p>Our lead anaesthesiologist builds a team for each patient: specialists such as a heart, brain or kidney doctor when needed, plus nurses and physiotherapists. You get one plan and one person to call.</p>",
        root,
        crumbs=[("Home", "/"), ("Home care", "/home-care/"), ("Your care team", canon)],
        clinical=True,
        also_called="specialist doctors at home, care coordination, multidisciplinary home care team",
    ) + f"""
<section class="section surface-white">
  <div class="container">
    <div class="section-header reveal">
      <p class="eyebrow">Interactive team diagram</p>
      <h2>A care team, built around you.</h2>
      <p class="lead">Select any part of the team structure to see its exact role. An anaesthesiologist coordinates everything around one shared plan.</p>
    </div>
    <div class="reveal">{render_team_arch()}</div>
  </div>
</section>

<section class="section surface-paper">
  <div class="container">
    <div class="section-header reveal">
      <p class="eyebrow">How we coordinate</p>
      <h2>Four simple rules that prevent fragmented care.</h2>
    </div>
    <div class="grid-4">
      <div class="card reveal"><span class="card-icon">{ICONS["clipboard"]}</span><h3>One care plan</h3><p class="card-body">Every visit, observation and medicine adjustment lives inside a single written document.</p></div>
      <div class="card reveal"><span class="card-icon">{ICONS["phone"]}</span><h3>One point of contact</h3><p class="card-body">One number and coordinator for your family, instead of juggling separate agencies.</p></div>
      <div class="card reveal"><span class="card-icon">{ICONS["users"]}</span><h3>Joint case reviews</h3><p class="card-body">Lead doctor and treating specialists review progress together when complexity rises.</p></div>
      <div class="card reveal"><span class="card-icon">{ICONS["user"]}</span><h3>Family kept informed</h3><p class="card-body">Plain-language updates covering progress, warning signs and next steps.</p></div>
    </div>
    <p class="mt-4" style="font-size:14px;">Note: Specialist and super-specialist consultations are arranged through referral arrangements {tok("ADD named specialist panel once confirmed")} and remain subject to availability.</p>
  </div>
</section>

<section class="section surface-white">
  <div class="container-narrow">
    <h2 class="mb-3">Questions about your care team</h2>
    {render_faq_block(faqs, prefix="team-faq")}
    <div class="mt-6">
      {render_siblings([("Up to pillar", "Home care overview", "home-care/"), ("Process", "How home care works", "home-care/how-it-works/"), ("Leadership", "Clinical leadership", "about/clinical-leadership/")], root)}
    </div>
  </div>
</section>
{render_pine_cta(root)}
"""
    save(rel, canon, "Your Home Care Team: Doctors and Specialists | PEGAhealth",
         "A PEGAhealth anaesthesiologist builds your home care team with specialists, nurses and physiotherapists around one written care plan.",
         "home-care", body,
         extra_schemas=[breadcrumb_schema([("Home", "/"), ("Home care", "/home-care/"), ("Your care team", canon)], canon),
                        medical_webpage_schema("Your home care team", canon, "Home care coordination"),
                        faq_schema(faqs)])


# ==============================================================================
# 5. HOW IT WORKS (/home-care/how-it-works/)
# ==============================================================================
def build_how_it_works():
    rel = "home-care/how-it-works/index.html"
    root = rel_root(rel)
    canon = "/home-care/how-it-works/"
    steps = [
        ("01", "Enquiry", "We understand the patient's condition, current location (home or hospital), and your family's immediate questions."),
        ("02", "Clinical assessment", "An anaesthesiologist checks the patient first to confirm whether home care is clinically safe — and tells you honestly if hospital is safer."),
        ("03", "Team building", "A personalised team of experts, specialists and super-specialists is planned around the patient's exact needs."),
        ("04", "Personalised care plan", "Staffing, visit schedule, observations, warning signs, equipment and written costs are agreed before care begins."),
        ("05", "Coordinated delivery", "The lead anaesthesiologist coordinates nurses, physiotherapists and specialist input around one shared care plan."),
        ("06", "Review & escalation", "Regular clinical review keeps the plan current, with a written escalation pathway to hospital if needed."),
    ]
    itemlist_schema = {
        "@context": "https://schema.org",
        "@type": "ItemList",
        "name": "How PEGAhealth anaesthesiologist-led home care works",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "We check", "description": "Our doctor checks if home is safe for the patient."},
            {"@type": "ListItem", "position": 2, "name": "We build your team", "description": "Doctors, specialists, nurses and physiotherapists, chosen for the patient."},
            {"@type": "ListItem", "position": 3, "name": "We plan ahead", "description": "A written plan lists the warning signs and what we do for each one."},
            {"@type": "ListItem", "position": 4, "name": "We stay with you", "description": "One doctor leads, checks progress and arranges hospital care if needed."},
        ],
    }
    line_sep = '<span class="timeline-line"></span>'
    tl_html = "".join(
        f'<li class="timeline-item{" is-highlight" if i == 3 else ""}">'
        f'<div class="timeline-track"><span class="timeline-dot"></span>{line_sep if i < 6 else ""}</div>'
        f'<div><span class="timeline-step-num">STEP {n}</span><h3 class="timeline-title">{escape(t)}</h3><p class="timeline-desc">{escape(d)}</p></div></li>'
        for i, (n, t, d) in enumerate(steps, start=1)
    )
    body = render_page_hero(
        "Home care &middot; Process",
        "Check. Team. Plan. Care.",
        "<p>Four simple steps: We check if home is safe. We build your team. We plan ahead for problems. We stay with you until the patient is well. We approach home care as a coordinated clinical pathway — not a collection of isolated visits.</p>",
        root,
        crumbs=[("Home", "/"), ("Home care", "/home-care/"), ("How it works", canon)],
        clinical=True,
        also_called="home care process, how to arrange home care in Ahmedabad",
    ) + f"""
<section class="section surface-white">
  <div class="container">
    <div class="split-2">
      <div class="reveal">
        <p class="eyebrow">A plan before a placement</p>
        <h2>Six clear stages from first call to ongoing review.</h2>
        <div class="short-rule"></div>
        <p class="lead">Eligibility and escalation are always anaesthesiologist-led. No team is placed without a clinical check and a written plan.</p>
        <div class="safety-callout mt-4">
          <h3>Before care starts, you receive in writing:</h3>
          <p>The scope of services, named warning signs, when to escalate to hospital (or call 108), and the complete fee schedule.</p>
        </div>
      </div>
      <div class="reveal">
        <ol class="timeline">{tl_html}</ol>
      </div>
    </div>
    <div class="mt-6">
      {render_siblings([("Up to pillar", "Home care overview", "home-care/"), ("Care team", "Your care team", "home-care/your-care-team/"), ("Next step", "Request an assessment", "contact/#assessment")], root)}
    </div>
  </div>
</section>
{render_pine_cta(root)}
"""
    save(rel, canon, "How Home Care Works | PEGAhealth Ahmedabad",
         "Check. Team. Plan. Care. See the 6-step anaesthesiologist-led home care pathway at PEGAhealth in Ahmedabad.",
         "home-care", body,
         extra_schemas=[breadcrumb_schema([("Home", "/"), ("Home care", "/home-care/"), ("How it works", canon)], canon),
                        medical_webpage_schema("How home care works", canon, "Home care process"),
                        itemlist_schema])


# ==============================================================================
# 6. ANAESTHESIA SOLUTIONS (/anaesthesia-services/)
# ==============================================================================
def build_anaesthesia():
    rel = "anaesthesia-services/index.html"
    root = rel_root(rel)
    canon = "/anaesthesia-services/"
    rows = [
        ("clipboard", "Pre-anaesthetic care", "Risk assessment, optimisation and preparation before procedures."),
        ("lungs", "General anaesthesia", "Airway planning, anaesthesia delivery and patient-specific monitoring."),
        ("target", "Regional & neuraxial", "Ultrasound-guided regional techniques, spinal and other blocks."),
        ("monitor", "Intraoperative support", "Anaesthetic management across surgical specialties and settings."),
        ("bed", "Recovery & pain", "Recovery planning, analgesia and enhanced recovery inputs."),
        ("clock", "Urgent case response", "Time-sensitive procedures, subject to agreed hospital coverage."),
    ]
    faqs = [
        ("How do hospitals engage PEGAhealth for anaesthesia?", "Hospitals, nursing homes and surgical teams agree a structured service arrangement around case needs, rosters, perioperative pathways, accountability and written terms. Visit our For hospitals page to start a conversation."),
        ("Which surgical specialties do you support?", "Scope is tailored to each hospital partner and surgical team, covering planned and time-sensitive procedures as agreed in writing."),
        ("How is urgent case coverage agreed?", "Urgent case response is provided strictly within the coverage hours, roster and response terms agreed with each clinical partner."),
    ]
    spec_html = "".join(
        f'<div class="spec-row"><span class="spec-icon">{ICONS[ic]}</span><h3 class="spec-title">{escape(t)}</h3><p class="spec-desc">{escape(d)}</p></div>'
        for ic, t, d in rows
    )
    body = render_page_hero(
        "Anaesthesia solutions &middot; Ahmedabad &amp; Gujarat",
        "Anaesthesia, delivered with clarity",
        "<p>PEGAhealth gives hospitals in Ahmedabad and Gujarat qualified anaesthesia doctors for their operations. We check the patient before surgery, keep them safe and pain-free during it, and plan their recovery and pain relief after it. Each hospital gets a plan that fits its needs.</p>",
        root,
        crumbs=[("Home", "/"), ("Anaesthesia solutions", canon)],
        clinical=True,
        show_ctas=False,
    ) + f"""
<section class="section surface-white">
  <div class="container">
    <div class="section-header-split reveal">
      <div class="section-header-main">
        <p class="eyebrow" data-type="track">Perioperative services</p>
        <h2 data-type="mask">Dependable anaesthesia support tailored to each hospital.</h2>
        <p class="lead mt-2">An anaesthesiologist is the doctor who keeps you safe and pain-free before, during and after an operation.</p>
      </div>
      <a class="btn btn-primary" href="{root}for-hospitals/">Partner enquiry</a>
    </div>
    <div class="mb-4">
      {media_figure(root, "theatre-precision.jpg", "Calm minimalist modern surgical ceiling lamp against pale sage-white walls", "Quiet architectural precision in modern operating theatre care.", aspect="16x10")}
    </div>
    <div class="spec-list reveal">{spec_html}</div>
  </div>
</section>

<section class="section surface-paper">
  <div class="container" data-tabs>
    <div class="section-header reveal">
      <p class="eyebrow">The care pathway</p>
      <h2>Prepared before. Present throughout. Attentive after.</h2>
      <p class="lead">Select a stage to see how structured handovers build continuity between patient, surgeon, anaesthesiologist and nursing team.</p>
    </div>

    <div class="tab-bar" role="tablist" aria-label="Anaesthesia care pathway stages">
      <button class="tab-btn" type="button" role="tab" id="tab-before" aria-controls="panel-before" aria-selected="true" tabindex="0">01 &middot; Before</button>
      <button class="tab-btn" type="button" role="tab" id="tab-during" aria-controls="panel-during" aria-selected="false" tabindex="-1">02 &middot; During</button>
      <button class="tab-btn" type="button" role="tab" id="tab-after" aria-controls="panel-after" aria-selected="false" tabindex="-1">03 &middot; After</button>
    </div>

    <div class="tab-panel is-active" id="panel-before" role="tabpanel" aria-labelledby="tab-before">
      <span class="card-eyebrow">Stage 01 &middot; Pre-anaesthesia</span>
      <h3 class="mt-1">Risk assessment, planning and informed consent.</h3>
      <p class="mt-2">The anaesthesiologist meets the patient, reviews medical history, medicines and allergies, explains fasting instructions and discusses whether general, spinal or ultrasound-guided regional anaesthesia suits the operation.</p>
    </div>
    <div class="tab-panel" id="panel-during" role="tabpanel" aria-labelledby="tab-during">
      <span class="card-eyebrow">Stage 02 &middot; Intraoperative</span>
      <h3 class="mt-1">The right technique, vigilant monitoring and clear communication.</h3>
      <p class="mt-2">Continuous watch of breathing, heartbeat, blood pressure, oxygen and temperature — coordinated closely with the surgical and theatre nursing team throughout the procedure.</p>
    </div>
    <div class="tab-panel" id="panel-after" role="tabpanel" aria-labelledby="tab-after">
      <span class="card-eyebrow">Stage 03 &middot; Recovery &amp; handover</span>
      <h3 class="mt-1">Recovery assessment, pain control, handover and follow-up.</h3>
      <p class="mt-2">Pain relief is planned from the start. Structured handover to ward nursing — and, when appropriate, continuity through PEGAhealth home care after discharge.</p>
    </div>

    <div class="grid-3 mt-5">
      <div class="card reveal"><h3>Handovers</h3><p class="card-body">Defined roles at every stage so nothing falls between theatre and ward.</p></div>
      <div class="card reveal"><h3>Flexibility</h3><p class="card-body">Care adjusted carefully to each patient, surgical list and hospital workflow.</p></div>
      <div class="card reveal"><h3>Coordination</h3><p class="card-body">Aligned closely with surgeons, ward teams and post-discharge planning.</p></div>
    </div>
  </div>
</section>

<section class="section surface-white">
  <div class="container-narrow">
    <h2 class="mb-3">Questions about anaesthesia services</h2>
    {render_faq_block(faqs, prefix="anaes-faq")}
  </div>
</section>

{render_pine_cta(root, heading="Built to work with your surgical team.", sub="Talk to PEGAhealth about anaesthesia service arrangements for your hospital or nursing home.", primary_label="For hospitals", primary_href="for-hospitals/")}
"""
    save(rel, canon,
         "Anaesthesia Services for Hospitals in Gujarat | PEGAhealth",
         "Anaesthesiologist-led perioperative care for hospitals and surgical teams in Ahmedabad and Gujarat: assessment, general and regional anaesthesia, recovery.",
         "anaesthesia", body,
         extra_schemas=[breadcrumb_schema([("Home", "/"), ("Anaesthesia solutions", canon)], canon),
                        medical_webpage_schema("Anaesthesia services for hospitals", canon, "Anaesthesia"),
                        faq_schema(faqs)])


# ==============================================================================
# 7. CRITICAL CARE & PAIN (/critical-care/) + PAIN MANAGEMENT (/pain-management/)
# ==============================================================================
def build_critical_care():
    rel = "critical-care/index.html"
    root = rel_root(rel)
    canon = "/critical-care/"
    faqs = [
        ("What is interventional pain management?", "Assessment-led procedures such as targeted nerve blocks that calm pain signals for suitable surgical or long-lasting pain conditions. See our Pain management page for details."),
        ("When is sedation used instead of general anaesthesia?", "For suitable diagnostic or shorter therapeutic procedures where calm comfort and spontaneous breathing are appropriate, assessed individually by the anaesthesiologist."),
        ("Do you support ICUs in other hospitals?", "We support partner hospitals with critical care doctors and perioperative coordination, with exact scope and hours agreed in writing " + tok("confirm current ICU model") + "."),
    ]
    body = render_page_hero(
        "Critical care &amp; pain &middot; Ahmedabad",
        "When complexity rises, expertise matters",
        "<p>Anaesthesia doctors are trained to care for very sick patients. PEGAhealth's doctors help hospitals care for ICU and high-risk patients, treat long-lasting and after-surgery pain, and give safe sedation for some procedures. What we do is agreed with each hospital.</p>",
        root,
        crumbs=[("Home", "/"), ("Critical care & pain", canon)],
        clinical=True,
    ) + f"""
<section class="section surface-white">
  <div class="container">
    <div class="spec-list reveal">
      <div class="spec-row">
        <span class="spec-icon">{ICONS["stethoscope"]}</span>
        <h3 class="spec-title">Critical care support</h3>
        <p class="spec-desc">Expertise for high-dependency situations, ICU support and coordination with treating teams in partner hospitals.</p>
      </div>
      <div class="spec-row">
        <span class="spec-icon">{ICONS["target"]}</span>
        <h3 class="spec-title">Pain management</h3>
        <p class="spec-desc">Assessment-led perioperative and interventional pain pathways. <a class="prose-link" href="{root}pain-management/">Explore pain management &#8594;</a></p>
      </div>
      <div class="spec-row">
        <span class="spec-icon">{ICONS["monitor"]}</span>
        <h3 class="spec-title">Sedation &amp; procedural care</h3>
        <p class="spec-desc">Anaesthetic support and continuous monitoring for suitable diagnostic and therapeutic procedures outside or inside theatre.</p>
      </div>
    </div>
    <p class="mt-4"><strong>Scope and response are agreed with each clinical partner.</strong></p>
    {ecg_divider()}
  </div>
</section>

<section class="section surface-paper">
  <div class="container-narrow">
    <h2 class="mb-3">Questions about critical care &amp; pain</h2>
    {render_faq_block(faqs, prefix="cc-faq")}
    <div class="mt-6">
      {render_siblings([("Sub-page", "Pain management", "pain-management/"), ("Related", "Anaesthesia solutions", "anaesthesia-services/"), ("At home", "Care after ICU", "home-care/care-after-icu/")], root)}
    </div>
  </div>
</section>
{render_pine_cta(root)}
"""
    save(rel, canon,
         "Critical Care and Pain Management, Ahmedabad | PEGAhealth",
         "Anaesthesiologist-led critical care support, interventional pain management and procedural sedation for patients and hospitals in Ahmedabad.",
         "critical-care", body,
         extra_schemas=[breadcrumb_schema([("Home", "/"), ("Critical care & pain", canon)], canon),
                        medical_webpage_schema("Critical care and pain management", canon, "Critical care"),
                        faq_schema(faqs)])

def build_pain_management():
    rel = "pain-management/index.html"
    root = rel_root(rel)
    canon = "/pain-management/"
    faqs = [
        ("What is a nerve block?", "An injection that numbs one part of the body, like an arm or leg. It can mean less pain and fewer strong medicines after surgery."),
        ("Will I feel pain after surgery?", "Some pain is normal. Your anaesthesiologist plans pain relief before, during and after the operation to keep it under control."),
        ("Do you treat long-lasting pain?", "Pain assessment and interventional pathways are available subject to clinical suitability " + tok("confirm full list of chronic pain procedures") + "."),
    ]
    body = render_page_hero(
        "Critical care &amp; pain &middot; Pain medicine",
        "Pain care, planned from the start",
        "<p>PEGAhealth provides assessment-led pain management in Ahmedabad — covering pain relief before and after surgery, ultrasound-guided nerve blocks, and selected interventional pathways led by an anaesthesiologist and pain physician.</p>",
        root,
        crumbs=[("Home", "/"), ("Critical care & pain", "/critical-care/"), ("Pain management", canon)],
        clinical=True,
        also_called="pain specialist Ahmedabad, nerve block for pain, post-surgery pain relief",
    ) + f"""
<section class="section surface-white">
  <div class="container">
    <div class="grid-3">
      <div class="card card-tinted reveal"><span class="card-icon">{ICONS["bed"]}</span><h3>Perioperative pain relief</h3><p class="card-body">Comfort planning started before surgery so pain is controlled smoothly in recovery and after going home.</p></div>
      <div class="card card-tinted reveal"><span class="card-icon">{ICONS["target"]}</span><h3>Ultrasound-guided nerve blocks</h3><p class="card-body">Targeted regional numbing techniques to reduce pain in a specific limb or area with fewer heavy sedating medicines.</p></div>
      <div class="card card-tinted reveal"><span class="card-icon">{ICONS["clipboard"]}</span><h3>Interventional assessment</h3><p class="card-body">Individual evaluation for persistent pain conditions {tok("confirm procedures offered before launch")}.</p></div>
    </div>
    <div class="mt-6">
      {render_siblings([("Up to pillar", "Critical care & pain", "critical-care/"), ("At home", "Care after surgery", "home-care/care-after-surgery/"), ("Related", "Anaesthesia solutions", "anaesthesia-services/")], root)}
    </div>
  </div>
</section>
<section class="section surface-paper">
  <div class="container-narrow">
    <h2 class="mb-3">Questions about pain management</h2>
    {render_faq_block(faqs, prefix="pain-faq")}
  </div>
</section>
{render_pine_cta(root)}
"""
    save(rel, canon,
         "Pain Management Doctor in Ahmedabad | PEGAhealth",
         "Assessment-led perioperative pain relief and ultrasound-guided nerve blocks in Ahmedabad, led by an anaesthesiologist and pain physician.",
         "critical-care", body,
         extra_schemas=[breadcrumb_schema([("Home", "/"), ("Critical care & pain", "/critical-care/"), ("Pain management", canon)], canon),
                        medical_webpage_schema("Pain management in Ahmedabad", canon, "Pain management"),
                        faq_schema(faqs)])


# ==============================================================================
# 8. FOR HOSPITALS (/for-hospitals/)
# ==============================================================================
def build_for_hospitals():
    rel = "for-hospitals/index.html"
    root = rel_root(rel)
    canon = "/for-hospitals/"
    body = render_page_hero(
        "Hospital &amp; surgical partnerships",
        "Built to work with your team",
        "<p>PEGAhealth works with hospitals, nursing homes and surgical teams in Gujarat to provide anaesthesiologist-led perioperative care. Arrangements are structured around case needs, rosters, perioperative pathways, accountability and agreed commercial terms.</p>",
        root,
        crumbs=[("Home", "/"), ("For hospitals", canon)],
        clinical=False,
        show_ctas=False,
    ) + f"""
<section class="section surface-white">
  <div class="container">
    <div class="grid-3">
      <div class="card card-tinted reveal">
        <span class="card-eyebrow">Engagement model 01</span>
        <h3>Scheduled OT lists</h3>
        <p class="card-body">Qualified anaesthesia doctors aligned to planned surgical days, with pre-anaesthetic review and recovery handover. {tok("confirm exact model names")}</p>
      </div>
      <div class="card card-tinted reveal">
        <span class="card-eyebrow">Engagement model 02</span>
        <h3>On-call &amp; urgent cover</h3>
        <p class="card-body">Time-sensitive procedure coverage structured within written roster hours and escalation responsibilities.</p>
      </div>
      <div class="card card-tinted reveal">
        <span class="card-eyebrow">Engagement model 03</span>
        <h3>Discharge-to-home continuity</h3>
        <p class="card-body">For patients leaving your ICU or ward, care can continue at home with a written plan shared back with your treating team.</p>
      </div>
    </div>

    <div class="split-2 mt-6">
      <div class="reveal">
        <h2>Operational governance</h2>
        <div class="short-rule"></div>
        <ul class="check-list">
          <li><span class="check-mark">{ICONS["check"]}</span><span><strong>Credentialled professionals</strong> with registration status verified on file.</span></li>
          <li><span class="check-mark">{ICONS["check"]}</span><span><strong>Defined responsibilities</strong> and clear handover protocols across theatre, ward and home.</span></li>
          <li><span class="check-mark">{ICONS["check"]}</span><span><strong>Documentation &amp; privacy</strong> aligned with hospital records and DPDP Act 2023 expectations.</span></li>
          <li><span class="check-mark">{ICONS["check"]}</span><span><strong>Transparent written terms</strong> agreed with hospital leadership before onboarding begins.</span></li>
        </ul>
      </div>

      <div class="form-card reveal" id="partner-form">
        <h3 class="mb-2">Hospital partner enquiry</h3>
        <p style="font-size:14px; margin-bottom:20px;">Share your requirements to arrange a direct conversation with Dr. Mrugesh Prajapati and our operations team.</p>
        <form data-draft-form="hospital" class="form-grid">
          <div class="field">
            <label for="h-name">Hospital or nursing home name</label>
            <input id="h-name" name="hospital_name" type="text" required placeholder="e.g. City Surgical Hospital">
          </div>
          <div class="form-grid form-grid-2">
            <div class="field">
              <label for="h-city">City / area</label>
              <input id="h-city" name="city" type="text" required placeholder="Ahmedabad">
            </div>
            <div class="field">
              <label for="h-volume">Approx. monthly cases (optional)</label>
              <input id="h-volume" name="case_volume" type="text" placeholder="e.g. 40–60">
            </div>
          </div>
          <div class="field">
            <label for="h-spec">Surgical specialties / needs</label>
            <textarea id="h-spec" name="specialties" required placeholder="Planned OT lists, urgent cover, ICU support, post-discharge home care..."></textarea>
          </div>
          <div class="form-grid form-grid-2">
            <div class="field">
              <label for="h-contact">Contact person</label>
              <input id="h-contact" name="contact_name" type="text" required>
            </div>
            <div class="field">
              <label for="h-phone">Phone number</label>
              <input id="h-phone" name="phone" type="tel" required placeholder="+91">
            </div>
          </div>
          <label class="consent-box">
            <input type="checkbox" required>
            <span>We use these details only to respond to your partnership enquiry. See our <a class="prose-link" href="{root}privacy-notice/">Privacy notice</a>.</span>
          </label>
          <button class="btn btn-primary" type="submit">Send partner enquiry</button>
          <div class="form-status" aria-live="polite"></div>
        </form>
      </div>
    </div>
  </div>
</section>
"""
    save(rel, canon,
         "Partner With PEGAhealth | Anaesthesia for Hospitals, Gujarat",
         "PEGAhealth works with hospitals and surgical teams in Gujarat to provide anaesthesiologist-led perioperative care, ICU support and discharge-to-home continuity.",
         "hospitals", body,
         extra_schemas=[breadcrumb_schema([("Home", "/"), ("For hospitals", canon)], canon)])


# ==============================================================================
# 9. ABOUT (/about/), CLINICAL LEADERSHIP, FACT SHEET
# ==============================================================================
def build_about_pages():
    # /about/
    rel = "about/index.html"
    root = rel_root(rel)
    canon = "/about/"
    body = render_page_hero(
        "About PEGAhealth",
        "One partner across the care continuum",
        "<p>PEGAhealth (Pre-emptive Group of Anaesthesiologists) is an anaesthesiologist-led healthcare organisation based in Sola, Ahmedabad. It brings anaesthesia, critical care and home care together under one commitment: patient-centred clinical judgement.</p>",
        root,
        crumbs=[("Home", "/"), ("About", canon)],
        clinical=False,
        show_ctas=False,
    ) + f"""
<section class="section surface-white">
  <div class="container">
    <div class="split-2" style="align-items:center;">
      <div class="reveal">
        <p class="eyebrow" data-type="track">What &ldquo;pre-emptive&rdquo; means</p>
        <h2 data-type="mask">We plan for problems before they happen.</h2>
        <div class="short-rule"></div>
        <p class="lead">Anticipating risk is the core habit of an anaesthesiologist — both in the operating theatre and at home.</p>
        <p class="mt-2">Instead of waiting for a crisis, our team checks readiness first, documents clear warning signs, prepares escalation steps and keeps one accountable doctor leading every care plan.</p>
      </div>
      <div>
        {media_figure(root, "home-continuity.jpg", "Bright calm modern Indian living room with wide walking pathway and soft natural daylight", "Calm spaces, clear plans and thoughtful continuity beyond the hospital.", aspect="4x3")}
      </div>
    </div>
    <div class="pov-block reveal mt-6" style="max-width:68ch;">
      <p class="eyebrow" data-type="track">Our point of view</p>
      <blockquote data-type="scrub">Clinical care should be precise in the operating room, coordinated in the ward and thoughtfully continued at home.</blockquote>
    </div>
  </div>
</section>

<section class="section surface-paper">
  <div class="container">
    <div class="section-header reveal">
      <p class="eyebrow">Operational priorities</p>
      <h2>How we hold ourselves accountable.</h2>
    </div>
    <div class="grid-3">
      <div class="card reveal"><h3>Credentialled professionals</h3><p class="card-body">Named doctors with active registration numbers and verified qualifications.</p></div>
      <div class="card reveal"><h3>Defined responsibilities</h3><p class="card-body">Clear handover expectations between patient, family, nurse and hospital team.</p></div>
      <div class="card reveal"><h3>Documentation &amp; privacy</h3><p class="card-body">Structured records aligned with DPDP Act 2023 privacy principles.</p></div>
      <div class="card reveal"><h3>Training &amp; case reviews</h3><p class="card-body">Regular review of plans, observations and clinical quality.</p></div>
      <div class="card reveal"><h3>Safety &amp; escalation</h3><p class="card-body">Honest eligibility checks and written criteria for hospital return.</p></div>
      <div class="card reveal"><h3>Transparent terms</h3><p class="card-body">Written fee schedules and clear scope shared before care begins.</p></div>
    </div>

    <div class="card mt-5 reveal">
      <h3>Entity &amp; registration details</h3>
      <p class="card-body">Legal entity name: {tok("ADD registered entity name")} &middot; Clinical establishment registration: {tok("ADD registration details")} &middot; Founded: {tok("ADD year")} &middot; Address: {escape(ADDRESS_SHORT)} {tok("ADD PIN")}</p>
      <div class="btn-group mt-2">
        <a class="btn btn-secondary btn-sm" href="{root}about/clinical-leadership/">Clinical leadership</a>
        <a class="btn btn-secondary btn-sm" href="{root}about/fact-sheet/">Organisation fact sheet</a>
        <a class="btn btn-secondary btn-sm" href="{root}editorial-policy/">Editorial policy</a>
      </div>
    </div>
  </div>
</section>
{render_pine_cta(root)}
"""
    save(rel, canon, "About PEGAhealth | Pre-emptive Group of Anaesthesiologists",
         "About PEGAhealth in Sola, Ahmedabad: anaesthesiologist-led anaesthesia, critical care and home care built around precision, continuity and trust.",
         "about", body,
         extra_schemas=[breadcrumb_schema([("Home", "/"), ("About", canon)], canon)])

    # /about/clinical-leadership/
    rel_cl = "about/clinical-leadership/index.html"
    root_cl = rel_root(rel_cl)
    canon_cl = "/about/clinical-leadership/"
    physician_schema = {
        "@context": "https://schema.org",
        "@type": "Physician",
        "@id": f"{BASE_URL}/about/clinical-leadership/#mrugesh-prajapati",
        "name": "Dr. Mrugesh Prajapati",
        "medicalSpecialty": ["Anesthesia", "PainMedicine"],
        "hasCredential": [
            {"@type": "EducationalOccupationalCredential", "credentialCategory": "degree", "name": "MD Anaesthesiology"},
            {"@type": "EducationalOccupationalCredential", "credentialCategory": "registration", "name": "[ADD council] Reg. No. [ADD]"},
        ],
        "worksFor": {"@id": f"{BASE_URL}/#org"},
    }
    body_cl = render_page_hero(
        "Clinical leadership &middot; Doctor directory",
        "Expertise is the start. Trust is the standard.",
        "<p>Every service at PEGAhealth — in theatre, in hospital and at home — is led by qualified anaesthesiologists. Below is the factual, NMC-compliant doctor profile directory published strictly for patient information.</p>",
        root_cl,
        crumbs=[("Home", "/"), ("About", "/about/"), ("Clinical leadership", canon_cl)],
        clinical=False,
        show_ctas=False,
    ) + f"""
<section class="section surface-white">
  <div class="container-narrow">
    <article class="doctor-card reveal" id="mrugesh-prajapati">
      <div class="doctor-card-head">
        <div class="doctor-monogram" aria-label="Identification placeholder for Dr. Mrugesh Prajapati">
          MP
          <small>MD</small>
        </div>
        <div>
          <p class="eyebrow" style="margin-bottom:6px;">Founder</p>
          <h2>Dr. Mrugesh Prajapati</h2>
          <p class="mt-1">MD Anaesthesiology &middot; Pain Physician &middot; Reg. No. {tok("ADD")}</p>
        </div>
      </div>
      <div class="doctor-body">
        <p class="mb-3">Founder of PEGAhealth, with clinical experience spanning anaesthesia, critical care and pain management in Ahmedabad. His practice includes general, spinal and ultrasound-guided regional anaesthesia.</p>
        <table class="doctor-spec-table">
          <tbody>
            <tr><th>Role</th><td>Founder, PEGAhealth</td></tr>
            <tr><th>Qualifications</th><td>MD Anaesthesiology; Pain Physician {tok("ADD university and year")}</td></tr>
            <tr><th>Registration</th><td>{tok("Gujarat Medical Council / NMR")} Reg. No. {tok("ADD")} &middot; Status: {tok("active")}</td></tr>
            <tr><th>Areas of practice</th><td>Anaesthesia, critical care, pain management</td></tr>
            <tr><th>Techniques</th><td>General, spinal and ultrasound-guided regional anaesthesia</td></tr>
            <tr><th>Experience</th><td>{tok("ADD: years, hospitals served, verifiable roles")}</td></tr>
            <tr><th>Memberships &amp; publications</th><td>{tok("ADD: e.g. ISA membership, papers, talks")}</td></tr>
          </tbody>
        </table>
      </div>
    </article>

    <div class="safety-callout mt-4 reveal">
      <h4>Photograph compliance note (NMC cl. 9.2)</h4>
      <p>In line with the National Medical Commission Guidelines on Ethical Advertising and Public Communication (6 October 2026), no promotional portrait is used here. Once legal review confirms directory identification rules, a plain ID-style photograph with zero promotional styling may be added.</p>
    </div>

    <div class="mt-5">
      {render_siblings([("About", "About PEGAhealth", "about/"), ("Fact sheet", "Organisation fact sheet", "about/fact-sheet/"), ("Care team", "How the care team works", "home-care/your-care-team/")], root_cl)}
    </div>
  </div>
</section>
{render_pine_cta(root_cl)}
"""
    save(rel_cl, canon_cl, "Clinical Leadership | PEGAhealth Ahmedabad",
         "Doctor directory for PEGAhealth Ahmedabad: Dr. Mrugesh Prajapati, MD Anaesthesiology, Pain Physician — qualifications, areas of practice and registration details.",
         "about", body_cl,
         extra_schemas=[breadcrumb_schema([("Home", "/"), ("About", "/about/"), ("Clinical leadership", canon_cl)], canon_cl),
                        physician_schema])

    # /about/fact-sheet/
    rel_fs = "about/fact-sheet/index.html"
    root_fs = rel_root(rel_fs)
    canon_fs = "/about/fact-sheet/"
    body_fs = render_page_hero(
        "Canonical reference &middot; Public fact sheet",
        "PEGAhealth fact sheet",
        f"<p>{escape(CANONICAL_DESC)}</p>",
        root_fs,
        crumbs=[("Home", "/"), ("About", "/about/"), ("Fact sheet", canon_fs)],
        clinical=False,
        show_ctas=False,
    ) + f"""
<section class="section surface-white">
  <div class="container-narrow">
    <div class="table-wrap reveal">
      <table class="data-table">
        <thead><tr><th>Fact</th><th>Details</th></tr></thead>
        <tbody>
          <tr><td>Organisation name</td><td>PEGAhealth</td></tr>
          <tr><td>Expanded name</td><td>Pre-emptive Group of Anaesthesiologists</td></tr>
          <tr><td>Founding year</td><td>{tok("ADD year")}</td></tr>
          <tr><td>Legal entity</td><td>{tok("ADD registered entity name")}</td></tr>
          <tr><td>Founder</td><td>Dr. Mrugesh Prajapati, MD Anaesthesiology, Pain Physician, Reg. No. {tok("ADD")}</td></tr>
          <tr><td>Core services</td><td>Anaesthesia solutions for hospitals; critical care &amp; pain support; anaesthesiologist-led home care</td></tr>
          <tr><td>Home care services</td><td>Nurse at home, care after ICU, care after surgery, physiotherapy at home, doctor visit at home</td></tr>
          <tr><td>Location</td><td>{escape(ADDRESS_SHORT)} {tok("ADD PIN")}</td></tr>
          <tr><td>Service areas</td><td>Ahmedabad &amp; Gujarat {tok("confirm exact locality list")}</td></tr>
          <tr><td>Phone</td><td><a class="prose-link" href="{PHONE_HREF}">{PHONE_DISPLAY}</a></td></tr>
          <tr><td>Email</td><td><a class="prose-link" href="mailto:{EMAIL}">{EMAIL}</a></td></tr>
          <tr><td>Website</td><td>https://www.pegahealth.in/</td></tr>
          <tr><td>Emergency notice</td><td>PEGAhealth home care is not an emergency service. Call 108 or go to the nearest hospital.</td></tr>
        </tbody>
      </table>
    </div>
    <p class="mt-3" style="font-size:13.5px;">This page uses identical organisation facts across Google Business Profile, directories, press notes and structured data. Verify every bracketed item before launch.</p>
  </div>
</section>
"""
    save(rel_fs, canon_fs, "Fact Sheet | PEGAhealth Ahmedabad",
         "Official factual summary of PEGAhealth (Pre-emptive Group of Anaesthesiologists): leadership, services, location, contact details and scope.",
         "about", body_fs,
         extra_schemas=[breadcrumb_schema([("Home", "/"), ("About", "/about/"), ("Fact sheet", canon_fs)], canon_fs)])


# ==============================================================================
# 10. QUESTIONS / FAQ HUB (/questions/)
# ==============================================================================
def build_faq():
    rel = "questions/index.html"
    root = rel_root(rel)
    canon = "/questions/"
    faqs = [
        ("What is home care?", "Home care is medical care given at the patient's home: nursing, doctor visits, physiotherapy and equipment. At PEGAhealth, a doctor plans and leads it.", "home"),
        ("Who leads home care at PEGAhealth?", "An anaesthesiologist leads it. This is the doctor who keeps you safe during an operation and is trained to watch breathing, heartbeat and pain closely.", "home"),
        ("What is an anaesthesiologist?", "A doctor who gives anaesthesia and watches over you during surgery. They are also trained in intensive care and pain relief.", "home"),
        ("Can a patient go home straight from the ICU?", "Sometimes, if the doctor says home is safe. Our doctor checks first and tells you honestly if hospital is the better place.", "home"),
        ("Can you set up ICU equipment at home?", "We arrange the equipment the patient needs, such as oxygen, monitors or a hospital bed, after our doctor's check. " + tok("confirm equipment list"), "home"),
        ("Do you give a nurse at home 24 hours a day?", "We arrange nurses for the hours the patient needs, from planned visits to extended shifts. Confirm round-the-clock availability before launch " + tok("confirm"), "home"),
        ("Can specialist doctors see the patient at home?", "Yes, when needed. Our lead doctor brings in specialists, such as a heart, brain or kidney doctor, and keeps everyone on one plan. This depends on availability.", "home"),
        ("What happens if the patient gets worse?", "The nurse follows the written plan and calls our doctor. If the patient needs hospital, we help arrange it. In an emergency, call 108 first.", "home"),
        ("How much does home care cost in Ahmedabad?", "It depends on the care and hours needed. We give you the cost in writing before care starts. " + tok("ADD starting price when fixed"), "home"),
        ("How quickly can home care start?", "Turnaround depends on the doctor's assessment, staffing and equipment needed. " + tok("ADD typical hours once confirmed"), "home"),
        ("Which areas do you cover?", "We are based in Sola, Science City Road, Ahmedabad. Exact service localities are being confirmed prior to launch: " + tok("ADD list of areas"), "home"),
        ("Is anaesthesia safe?", "Modern anaesthesia is very safe for most people. Your anaesthesiologist checks your health before surgery and watches you the whole time.", "anaesthesia"),
        ("What happens before my operation?", "The anaesthesiologist meets you, asks about your health and medicines, and explains the plan. Tell them about any allergies or past problems.", "anaesthesia"),
        ("Will I feel pain after surgery?", "Some pain is normal. Your anaesthesiologist plans pain relief before, during and after the operation to keep it under control.", "anaesthesia"),
        ("What is a nerve block?", "An injection that numbs one part of the body, like an arm or leg. It can mean less pain and fewer strong medicines after surgery.", "anaesthesia"),
        ("Is spinal anaesthesia better than general anaesthesia?", "Neither is always better. The choice depends on the operation, your health and safety. Your anaesthesiologist explains both and recommends the right fit.", "anaesthesia"),
        ("Can PEGAhealth provide anaesthesiologists for our hospital?", "Yes. We provide qualified anaesthesia doctors for planned and emergency operations, subject to agreed coverage. Contact us to discuss your needs.", "hospitals"),
        ("Do you run ICUs for hospitals?", "We support hospitals with critical care doctors and perioperative coordination. Exact models are agreed with each hospital " + tok("confirm"), "hospitals"),
        ("Can you help with patients after discharge?", "Yes. We can take over care at home after discharge, with a written plan shared with the hospital team.", "hospitals"),
    ]
    plain_pairs = [(q, a.replace(tok("confirm equipment list"), "").replace(tok("confirm"), "").replace(tok("ADD starting price when fixed"), "").replace(tok("ADD typical hours once confirmed"), "").replace(tok("ADD list of areas"), "").strip()) for q, a, _ in faqs]

    body = render_page_hero(
        "Answers first &middot; FAQ hub",
        "Home care and anaesthesia questions answered",
        "<p>Plain-language answers to the exact questions families and hospitals ask PEGAhealth. Each question starts with a direct short answer so you can scan quickly on a phone.</p>",
        root,
        crumbs=[("Home", "/"), ("Questions (FAQ)", canon)],
        clinical=True,
        show_ctas=False,
    ) + f"""
<section class="section surface-white">
  <div class="container-narrow">
    {render_faq_block(faqs, prefix="hub-faq", include_toolbar=True)}
    <div class="safety-callout mt-5">
      <h4>Medical disclaimer</h4>
      <p>This page is for general information only. It is not medical advice for any one patient. Please talk to a doctor about your own care. In an emergency, call <strong>108</strong> or go to the nearest hospital.</p>
    </div>
  </div>
</section>
{render_pine_cta(root)}
"""
    save(rel, canon,
         "Home Care and Anaesthesia Questions Answered | PEGAhealth Ahmedabad",
         "Direct answers about anaesthesiologist-led home care, nurse at home, ICU step-down care, surgery pain relief and hospital anaesthesia in Ahmedabad.",
         "learn", body,
         extra_schemas=[breadcrumb_schema([("Home", "/"), ("Questions (FAQ)", canon)], canon),
                        faq_schema(plain_pairs)])


# ==============================================================================
# 11. LEARN HUB + CHECKLIST + 3 COMPLETE SAMPLE ARTICLES
# ==============================================================================
def build_learn():
    rel = "learn/index.html"
    root = rel_root(rel)
    canon = "/learn/"
    calendar = [
        ("1", "Bringing someone home after ICU: what families should prepare", "What does an anaesthesiologist actually do?"),
        ("2", "Warning signs after surgery that need a doctor today", "General vs spinal anaesthesia: how the choice is made"),
        ("3", "Home care after knee replacement: week by week", "Fasting before surgery: why it matters"),
        ("4", "Care at home after ICU: who it suits and who it doesn't", "Nerve blocks for joint surgery, explained"),
        ("5", "Choosing home nursing in Ahmedabad: 10 questions to ask", "Anaesthesia for older patients: what changes"),
        ("6", "Preventing bedsores in a bedridden family member", "Pain after surgery: your options at home"),
        ("7", "Home care after a stroke: building the right team", "Diabetes and surgery: preparing safely"),
        ("8", "What a home care plan should contain", "Waking up from anaesthesia: what is normal"),
        ("9", "Physiotherapy at home: setting realistic goals", "Sedation vs general anaesthesia"),
        ("10", "When home is not the right place: signs to go back to hospital", "Heart conditions and anaesthesia"),
        ("11", "Caring for the carer: support for families", "Day-care surgery: going home the same day"),
        ("12", "A year of home care: what we have learned (method, not patient stories)", "Ask an anaesthesiologist: common questions answered"),
    ]
    cal_rows = "".join(f"<tr><td>Month {m}</td><td>{escape(a1)}</td><td>{escape(a2)}</td></tr>" for m, a1, a2 in calendar)
    body = render_page_hero(
        "Health education &middot; NMC cl. 5.1",
        "Plain-language guides for families and patients",
        "<p>Educational articles written to explain home care, surgery recovery and anaesthesia clearly — without fear, hype or patient testimonials. Every guide carries an author byline, medical reviewer with registration number, review date and cited clinical sources.</p>",
        root,
        crumbs=[("Home", "/"), ("Learn", canon)],
        clinical=False,
        show_ctas=False,
    ) + f"""
<section class="section surface-white">
  <div class="container">
    <div class="card card-tinted mb-4 reveal">
      <div class="split-2" style="align-items:center;">
        <div>
          <span class="card-eyebrow">Featured printable resource</span>
          <h2 class="mt-1">Bringing someone home after surgery: a family checklist</h2>
          <p class="mt-2">Tick off discharge documents, medicines, home safety, equipment and warning signs before leaving hospital. Saves your progress in your browser and prints cleanly.</p>
        </div>
        <div style="justify-self:start;">
          <a class="btn btn-primary" href="{root}learn/after-surgery-family-checklist/">Open printable checklist &#8594;</a>
        </div>
      </div>
    </div>

    <h2 class="mb-3">Published starter guides</h2>
    <div class="grid-3">
      <a class="card reveal" href="{root}learn/what-does-an-anaesthesiologist-do/">
        <span class="card-eyebrow">Anaesthesia &middot; 4 min read</span>
        <h3>What does an anaesthesiologist actually do?</h3>
        <p class="card-body">Before, during and after surgery — and why these doctors are well suited to plan safe home care.</p>
        <div class="card-footer"><span>Read guide</span><span>&#8594;</span></div>
      </a>
      <a class="card reveal" href="{root}learn/bringing-someone-home-after-icu/">
        <span class="card-eyebrow">Home care &middot; 5 min read</span>
        <h3>Bringing someone home after ICU: what families should prepare</h3>
        <p class="card-body">Questions to ask the hospital team, safe room setup, warning signs and honest limits of home care.</p>
        <div class="card-footer"><span>Read guide</span><span>&#8594;</span></div>
      </a>
      <a class="card reveal" href="{root}learn/general-vs-spinal-anaesthesia/">
        <span class="card-eyebrow">Anaesthesia &middot; 4 min read</span>
        <h3>General vs spinal anaesthesia: how the choice is made</h3>
        <p class="card-body">Plain comparison of how both techniques work, how doctors choose and what to expect afterwards.</p>
        <div class="card-footer"><span>Read guide</span><span>&#8594;</span></div>
      </a>
    </div>
  </div>
</section>

<section class="section surface-paper">
  <div class="container">
    <div class="section-header reveal">
      <p class="eyebrow">12-month editorial calendar</p>
      <h2>Planned monthly guides (2 articles per month)</h2>
      <p class="lead">Every upcoming article links to one service page and one situation page, with zero patient stories. Gujarati versions (<code>/gu/</code>) are planned for Phase 2 with native medical review.</p>
    </div>
    <div class="table-wrap reveal">
      <table class="data-table">
        <thead><tr><th>Month</th><th>Article 1 (Home care)</th><th>Article 2 (Anaesthesia &amp; pain)</th></tr></thead>
        <tbody>{cal_rows}</tbody>
      </table>
    </div>
  </div>
</section>
{render_pine_cta(root)}
"""
    save(rel, canon, "Learn: Home Care & Anaesthesia Guides | PEGAhealth",
         "Educational guides written and medically reviewed by anaesthesiologists in Ahmedabad: recovery after ICU, surgery preparation and pain relief.",
         "learn", body,
         extra_schemas=[breadcrumb_schema([("Home", "/"), ("Learn", canon)], canon)])

def build_checklist():
    rel = "learn/after-surgery-family-checklist/index.html"
    root = rel_root(rel)
    canon = "/learn/after-surgery-family-checklist/"
    groups = [
        ("1. Discharge papers & written plan", [
            ("chk-1", "Final discharge summary signed by the treating hospital team"),
            ("chk-2", "Clear list of all medicines, exact doses, timings and duration"),
            ("chk-3", "Follow-up appointment dates with the surgeon or treating doctor"),
            ("chk-4", "Written list of warning signs that mean return to hospital or call 108"),
            ("chk-5", "One contact number for your home care doctor or nurse coordinator"),
        ]),
        ("2. Safe home setup", [
            ("chk-6", "Clean, quiet bedroom with good lighting and easy bathroom access"),
            ("chk-7", "Clear pathway free of loose rugs, wires or clutter for walking"),
            ("chk-8", "Backup power or charged phone for night-time calls and monitors"),
            ("chk-9", "Hand-washing soap, sanitizer and clean towels ready for caregivers"),
            ("chk-10", "Any prescribed equipment confirmed before leaving hospital (bed, oxygen, walker)"),
        ]),
        ("3. Medicines, wounds & daily comfort", [
            ("chk-11", "All prescribed medicines purchased before the first night home"),
            ("chk-12", "Simple daily log sheet ready for temperature, pulse, oxygen and pain scores"),
            ("chk-13", "Clean dressing supplies stored if wound care is needed"),
            ("chk-14", "Clear instructions on eating, drinking and when bathing is safe"),
            ("chk-15", "Pain-relief schedule understood — including what to do if pain increases"),
        ]),
        ("4. Emergency readiness", [
            ("chk-16", "108 ambulance number and nearest hospital address saved on every family phone"),
            ("chk-17", "Lift size, staircase width and society gate access checked for stretcher movement"),
            ("chk-18", "Family members agree who calls first and who travels if hospital return is needed"),
        ]),
    ]
    g_html = ""
    for gtitle, items in groups:
        rows = "".join(
            f'<label class="checklist-item" for="{cid}"><input type="checkbox" id="{cid}"><span>{escape(txt)}</span></label>'
            for cid, txt in items
        )
        g_html += f'<div class="checklist-group"><h3>{escape(gtitle)}</h3>{rows}</div>'

    body = render_page_hero(
        "Printable family guide &middot; Learn",
        "Bringing someone home after surgery: a family checklist",
        "<p>Use this 18-point checklist before leaving hospital to make the first days at home calmer and safer. Your ticks stay privately in your browser — nothing is uploaded anywhere.</p>",
        root,
        crumbs=[("Home", "/"), ("Learn", "/learn/"), ("Family discharge checklist", canon)],
        clinical=True,
        show_ctas=False,
    ) + f"""
<section class="section surface-white">
  <div class="container-narrow">
    <div class="checklist-progress no-print">
      <strong data-checklist-count>0 of 18 ready</strong>
      <div class="progress-bar-track" aria-hidden="true"><div class="progress-bar-fill" data-checklist-fill></div></div>
      <div class="btn-group">
        <button class="btn btn-primary btn-sm" type="button" data-checklist-print>{ICONS["printer"]} Print checklist</button>
        <button class="btn btn-secondary btn-sm" type="button" data-checklist-reset>Reset</button>
      </div>
    </div>

    <div data-discharge-checklist>{g_html}</div>

    <div class="safety-callout mt-4">
      <h4>When to call 108 or return to hospital right away</h4>
      <p>Seek immediate emergency care for trouble breathing, chest pain, heavy bleeding, sudden confusion, severe swelling in one leg, or unmanageable pain. PEGAhealth home care is not an emergency service.</p>
    </div>

    <div class="mt-5 no-print">
      {render_siblings([("Learn hub", "All guides & calendar", "learn/"), ("Service", "Care after surgery", "home-care/care-after-surgery/"), ("Book check", "Request an assessment", "contact/#assessment")], root)}
    </div>
  </div>
</section>
{render_pine_cta(root)}
"""
    save(rel, canon,
         "Bringing Someone Home After Surgery: Family Checklist | PEGAhealth",
         "Free interactive, printable 18-point checklist for families preparing to bring a loved one home after surgery in Ahmedabad.",
         "learn", body,
         extra_schemas=[breadcrumb_schema([("Home", "/"), ("Learn", "/learn/"), ("Family discharge checklist", canon)], canon),
                        medical_webpage_schema("Family discharge checklist after surgery", canon, "Post-discharge care")])

def build_articles():
    articles = [
        {
            "slug": "what-does-an-anaesthesiologist-do",
            "title": "What Does an Anaesthesiologist Actually Do? | PEGAhealth",
            "meta": "Plain-language guide explaining how an anaesthesiologist keeps patients safe before, during and after surgery — and in home recovery.",
            "h1": "What does an anaesthesiologist actually do?",
            "answer": "An anaesthesiologist is the doctor who keeps you safe and pain-free during an operation, and watches over you until you recover. Their training covers breathing, heartbeat, blood pressure, oxygen, intensive care and pain relief.",
            "content": f"""
<h2>Before your operation</h2>
<p>Your anaesthesiologist reviews your health history, medicines, allergies and past reactions to anaesthesia. Together, you discuss fasting rules, safe options and any extra checks needed before surgery day.</p>
<h2>During your operation</h2>
<p>While the surgeon performs the procedure, the anaesthesiologist watches your breathing, heartbeat, oxygen and blood pressure continuously. They adjust medicines moment by moment to keep you steady and comfortable.</p>
<h2>After surgery — and at home</h2>
<p>Anaesthesiologists plan pain control from the start and oversee safe waking and handover to the ward. Because they are trained to notice small changes early, that same skill set helps when a patient returns home after surgery or an ICU stay.</p>
<p>Explore how this applies to <a class="prose-link" href="../home-care/">anaesthesiologist-led home care</a> and <a class="prose-link" href="../anaesthesia-services/">hospital anaesthesia services</a>.</p>
""",
            "sources": "Indian Society of Anaesthesiologists (ISA) patient education materials; World Health Organization (WHO) Safe Surgery guidelines " + tok("add exact citations & dates before launch"),
        },
        {
            "slug": "bringing-someone-home-after-icu",
            "title": "Bringing Someone Home After ICU: What Families Should Prepare | PEGAhealth",
            "meta": "A calm guide for families preparing to bring a patient home after ICU discharge: questions to ask, written plans and warning signs.",
            "h1": "Bringing someone home after ICU: what families should prepare",
            "answer": "Leaving the ICU is a positive milestone, but the first days at home still need a clear medical plan. Before transfer, ask whether home is genuinely safe, what monitoring is needed, and which warning signs mean returning to hospital.",
            "content": f"""
<h2>Ask honestly: is home the right place right now?</h2>
<p>Not every patient is ready to leave hospital care. An independent clinical check confirms whether breathing, oxygen, medicines and family support make home recovery safe.</p>
<h2>Build one written plan before discharge day</h2>
<ul>
  <li><strong>Who is in charge:</strong> know the lead doctor coordinating nurses and specialists.</li>
  <li><strong>What to watch:</strong> agree clear observation targets and daily logging.</li>
  <li><strong>When to escalate:</strong> write down exact warning signs and how transport to hospital works.</li>
  <li><strong>Costs in writing:</strong> confirm staffing hours and equipment fees before care starts.</li>
</ul>
<h2>Emergency safety</h2>
<p>Home care is planned support — never a substitute for an emergency room. For sudden breathing trouble, chest pain or unresponsiveness, call <strong>108</strong> immediately. Read more on our <a class="prose-link" href="../../home-care/care-after-icu/">care after ICU page</a>.</p>
""",
            "sources": "Society of Critical Care Medicine (SCCM) &amp; Indian Society of Critical Care Medicine discharge guidance " + tok("add exact citations & dates before launch"),
        },
        {
            "slug": "general-vs-spinal-anaesthesia",
            "title": "General vs Spinal Anaesthesia: How the Choice Is Made | PEGAhealth",
            "meta": "Plain comparison of general and spinal anaesthesia: how each works, typical situations and why the anaesthesiologist recommends one over the other.",
            "h1": "General vs spinal anaesthesia: how the choice is made",
            "answer": "Neither general nor spinal anaesthesia is always better. General anaesthesia puts you fully to sleep, while spinal anaesthesia numbs the lower half of your body while you stay awake or lightly relaxed. Your anaesthesiologist chooses based on safety and the surgery.",
            "content": f"""
<h2>Side-by-side comparison</h2>
<div class="table-wrap mt-2 mb-3">
  <table class="data-table">
    <thead><tr><th>Feature</th><th>General anaesthesia</th><th>Spinal anaesthesia</th></tr></thead>
    <tbody>
      <tr><td>Awareness</td><td>Completely asleep during surgery</td><td>Awake or lightly drowsy (sedated if suitable)</td></tr>
      <tr><td>Where it works</td><td>Whole body</td><td>Lower body, hips and legs</td></tr>
      <tr><td>Common uses</td><td>Head, chest, upper abdomen and longer procedures</td><td>Knee/hip, lower abdomen, pelvic and C-section procedures</td></tr>
      <tr><td>Recovery</td><td>Wake up steadily in recovery room</td><td>Feeling returns gradually over a few hours</td></tr>
    </tbody>
  </table>
</div>
<h2>How your doctor decides</h2>
<p>The choice depends on the operation itself, your heart and lung health, blood-thinning medicines and how long the surgery will take. Always tell your anaesthesiologist about past reactions or allergies. Learn more on our <a class="prose-link" href="../../anaesthesia-services/">anaesthesia solutions page</a> and <a class="prose-link" href="../../pain-management/">pain management page</a>.</p>
""",
            "sources": "World Federation of Societies of Anaesthesiologists (WFSA) &amp; ISA public education guidance " + tok("add exact citations & dates before launch"),
        },
    ]

    for a in articles:
        rel = f"learn/{a['slug']}/index.html"
        root = rel_root(rel)
        canon = f"/learn/{a['slug']}/"
        # fix internal relative links in content snippet when depth = 2 (../../)
        content_fixed = a["content"].replace('href="../home-care/"', f'href="{root}home-care/"').replace('href="../anaesthesia-services/"', f'href="{root}anaesthesia-services/"')
        body = render_page_hero(
            "Learn &middot; Patient education",
            a["h1"], f"<p>{a['answer']}</p>", root,
            crumbs=[("Home", "/"), ("Learn", "/learn/"), (a["h1"], canon)],
            clinical=True, show_ctas=False,
        ) + f"""
<section class="section surface-white">
  <div class="container-narrow">
    <p style="font-size:13.5px; margin-bottom:24px;"><strong>Author:</strong> {tok("ADD author name")} &middot; <strong>Medical reviewer:</strong> Dr. Mrugesh Prajapati, MD Anaesthesiology, Reg. No. {tok("ADD")} &middot; <strong>Last reviewed:</strong> {tok("DATE")}</p>
    <article class="article-prose">{content_fixed}</article>
    <div class="safety-callout mt-5">
      <h4>Sources &amp; disclaimer</h4>
      <p><strong>Sources:</strong> {a["sources"]}</p>
      <p>General health education only — not personal medical advice. Speak with your doctor about your own care.</p>
    </div>
    <div class="mt-5">
      {render_siblings([("Learn hub", "All guides & calendar", "learn/"), ("Checklist", "Family discharge checklist", "learn/after-surgery-family-checklist/"), ("FAQ", "Common questions answered", "questions/")], root)}
    </div>
  </div>
</section>
{render_pine_cta(root)}
"""
        save(rel, canon, a["title"], a["meta"], "learn", body,
             extra_schemas=[breadcrumb_schema([("Home", "/"), ("Learn", "/learn/"), (a["h1"], canon)], canon),
                            medical_webpage_schema(a["h1"], canon, "Patient education")])


# ==============================================================================
# 12. CONTACT & ASSESSMENT (/contact/)
# ==============================================================================
def build_contact():
    rel = "contact/index.html"
    root = rel_root(rel)
    canon = "/contact/"
    body = render_page_hero(
        "Contact &middot; Ahmedabad",
        "Talk to us about care",
        "<p>Request a planned home care assessment or speak with our coordinator about hospital anaesthesia services. Please do not share medical diagnoses or reports in the open form below.</p>",
        root,
        crumbs=[("Home", "/"), ("Contact", canon)],
        clinical=False,
        show_ctas=False,
    ) + f"""
<section class="section surface-white" id="assessment">
  <div class="container">
    <div class="split-2 split-2-wide-right">
      <div class="reveal">
        <h2>Direct contact details</h2>
        <div class="short-rule"></div>
        <div class="spec-list" style="border-top:1px solid var(--pine);">
          <div class="spec-row" style="grid-template-columns:36px 1fr; padding:18px 0;">
            <span class="spec-icon">{ICONS["phone"]}</span>
            <div><span class="card-eyebrow">Phone</span><a class="spec-title" style="display:block; margin-top:2px;" href="{PHONE_HREF}">{PHONE_DISPLAY}</a></div>
          </div>
          <div class="spec-row" style="grid-template-columns:36px 1fr; padding:18px 0;">
            <span class="spec-icon">{ICONS["mail"]}</span>
            <div><span class="card-eyebrow">Email</span><a class="spec-title" style="display:block; margin-top:2px;" href="mailto:{EMAIL}">{EMAIL}</a></div>
          </div>
          <div class="spec-row" style="grid-template-columns:36px 1fr; padding:18px 0;">
            <span class="spec-icon">{ICONS["map-pin"]}</span>
            <div><span class="card-eyebrow">Visit</span><span class="spec-title" style="display:block; margin-top:2px;">{escape(ADDRESS_SHORT)} {tok("ADD PIN")}</span></div>
          </div>
          <div class="spec-row" style="grid-template-columns:36px 1fr; padding:18px 0;">
            <span class="spec-icon">{ICONS["clock"]}</span>
            <div><span class="card-eyebrow">Office &amp; enquiry hours</span><span class="spec-title" style="display:block; margin-top:2px;">{tok("ADD verified hours")}</span></div>
          </div>
        </div>

        <div class="card card-tinted mt-4">
          <h4>Map location</h4>
          <p class="card-body">B1401, The Capital, Science City Road, Sola, Ahmedabad, Gujarat. Embed verified Google Maps iframe here once exact coordinates {tok("ADD lat/lng")} and Google Business Profile are live.</p>
          <a class="text-link mt-1" href="https://maps.google.com/?q=The+Capital+Science+City+Road+Sola+Ahmedabad" target="_blank" rel="noopener noreferrer">Open area in Google Maps &#8594;</a>
        </div>

        <div class="safety-callout mt-4">
          <h4>Not an emergency service</h4>
          <p>In a medical emergency, call <strong>108</strong> or go to the nearest hospital immediately.</p>
        </div>
      </div>

      <div class="form-card reveal">
        <p class="eyebrow">Home care assessment request</p>
        <h2>Request a call from our coordinator</h2>
        <p class="mt-1 mb-3" style="font-size:14.5px;">This form asks only for basic coordination details. <strong>Do not enter diagnoses, test values or upload medical reports here.</strong></p>

        <form data-draft-form="assessment" class="form-grid">
          <div class="form-grid form-grid-2">
            <div class="field">
              <label for="c-age">Patient's age</label>
              <input id="c-age" name="patient_age" type="number" min="0" max="120" required placeholder="e.g. 68">
            </div>
            <div class="field">
              <label for="c-loc">Current location</label>
              <select id="c-loc" name="current_location" required>
                <option value="">Select location...</option>
                <option value="home">At home</option>
                <option value="hospital">Currently in hospital / planning discharge</option>
              </select>
            </div>
          </div>

          <div class="field">
            <label for="c-concern">Main concern (in a few plain words)</label>
            <select id="c-concern" name="main_concern" required>
              <option value="">Select main need...</option>
              <option value="post-icu">Care after ICU stay</option>
              <option value="post-surgery">Care after surgery</option>
              <option value="nursing">Nurse at home</option>
              <option value="physio">Physiotherapy at home</option>
              <option value="doctor-visit">Doctor visit at home</option>
              <option value="pain">Pain management enquiry</option>
              <option value="hospital">Hospital anaesthesia partnership</option>
              <option value="other">Other planned care enquiry</option>
            </select>
            <span class="field-hint">Please do not type diagnoses or sensitive reports here — our doctor will speak with you privately.</span>
          </div>

          <div class="form-grid form-grid-2">
            <div class="field">
              <label for="c-area">Area or pincode</label>
              <input id="c-area" name="area" type="text" required placeholder="e.g. Sola, 380060">
            </div>
            <div class="field">
              <label for="c-time">Preferred contact time</label>
              <select id="c-time" name="preferred_time" required>
                <option value="">Select time...</option>
                <option value="morning">Morning (9 am – 12 pm)</option>
                <option value="afternoon">Afternoon (12 pm – 4 pm)</option>
                <option value="evening">Evening (4 pm – 7 pm)</option>
              </select>
            </div>
          </div>

          <div class="form-grid form-grid-2">
            <div class="field">
              <label for="c-name">Your name (caller)</label>
              <input id="c-name" name="caller_name" type="text" required>
            </div>
            <div class="field">
              <label for="c-phone">Phone number</label>
              <input id="c-phone" name="phone" type="tel" required placeholder="+91">
            </div>
          </div>

          <label class="consent-box">
            <input type="checkbox" required>
            <span>We use these details only to respond to your request and plan care. See our <a class="prose-link" href="{root}privacy-notice/">Privacy notice</a>.</span>
          </label>

          <div>
            <button class="btn btn-primary" type="submit">Request an assessment</button>
            <p class="cta-note">Home when it's safe. Hospital when it's needed.</p>
          </div>
          <div class="form-status" aria-live="polite"></div>
        </form>
      </div>
    </div>
  </div>
</section>
"""
    save(rel, canon,
         "Contact PEGAhealth | Home Care Assessment, Ahmedabad",
         "Contact PEGAhealth in Sola, Ahmedabad (+91 9099097585, info@pegahealth.in) to request a planned home care assessment or hospital anaesthesia enquiry.",
         "contact", body,
         extra_schemas=[breadcrumb_schema([("Home", "/"), ("Contact", canon)], canon)])


# ==============================================================================
# 13. LEGAL & GOVERNANCE PAGES (Privacy, Terms, Editorial Policy)
# ==============================================================================
def build_legal_pages():
    # Privacy Notice (DPDP Act 2023)
    rel = "privacy-notice/index.html"
    root = rel_root(rel)
    canon = "/privacy-notice/"
    save(rel, canon, "Privacy Notice | PEGAhealth",
         "PEGAhealth privacy notice drafted around India's Digital Personal Data Protection Act, 2023.", "",
         render_page_hero("Governance &middot; DPDP Act 2023", "Privacy notice",
                          "<p>This draft notice explains what information PEGAhealth collects through its website forms, why it is used, how long it is kept, and how you can withdraw consent.</p>",
                          root, crumbs=[("Home", "/"), ("Privacy notice", canon)], clinical=False, show_ctas=False)
         + f"""<section class="section surface-white"><div class="container-narrow"><article class="article-prose">
<p><strong>Important draft note:</strong> Have a qualified Indian healthcare &amp; privacy lawyer review and finalise this notice before launch. Legal entity: {tok("ADD legal entity name")}.</p>
<h2>What we collect</h2>
<p>Through the assessment form, we collect only coordination details: patient age, current location (home or hospital), general service category, area/pincode, preferred callback time, caller name and phone number. We ask that you do not enter diagnoses or upload medical reports on open web forms.</p>
<h2>Why we use it</h2>
<p>Details are used solely to respond to your enquiry, discuss whether a planned assessment is appropriate, and coordinate care.</p>
<h2>Retention &amp; security</h2>
<p>Data retention period: {tok("ADD retention schedule")}. Access is restricted to authorised PEGAhealth care coordination personnel.</p>
<h2>Withdrawing consent &amp; grievance contact</h2>
<p>You may request correction, deletion or withdrawal of consent at any time by emailing <a class="prose-link" href="mailto:{EMAIL}">{EMAIL}</a> or calling {PHONE_DISPLAY}. Grievance officer details: {tok("ADD grievance officer name & contact")}.</p>
</article></div></section>""",
         extra_schemas=[breadcrumb_schema([("Home", "/"), ("Privacy notice", canon)], canon)])

    # Terms
    rel_t = "terms/index.html"
    root_t = rel_root(rel_t)
    canon_t = "/terms/"
    save(rel_t, canon_t, "Terms of Service | PEGAhealth",
         "Scope, fees, cancellations and emergency disclaimers for PEGAhealth services and website.", "",
         render_page_hero("Governance &middot; Terms", "Terms of service",
                          "<p>Draft terms covering website use, clinical eligibility, written fee schedules, cancellations and emergency care limits.</p>",
                          root_t, crumbs=[("Home", "/"), ("Terms", canon_t)], clinical=False, show_ctas=False)
         + f"""<section class="section surface-white"><div class="container-narrow"><article class="article-prose">
<p><strong>Draft notice:</strong> Finalise with legal adviser before publication.</p>
<h2>Not an emergency service</h2>
<p>PEGAhealth home care is scheduled, planned medical care. In any emergency, call <strong>108</strong> or go to the nearest hospital.</p>
<h2>Eligibility &amp; written agreements</h2>
<p>All clinical services are subject to clinical eligibility, staffing and local availability. Hospital partnerships operate under signed service agreements.</p>
<h2>Fees &amp; cancellations</h2>
<p>Home care fees are provided in writing after assessment and before care begins. Cancellation and refund policy: {tok("ADD exact fee & cancellation terms")}.</p>
<h2>Website content</h2>
<p>Information on this website is educational and general. It does not replace an individual medical consultation.</p>
</article></div></section>""",
         extra_schemas=[breadcrumb_schema([("Home", "/"), ("Terms", canon_t)], canon_t)])

    # Editorial Policy
    rel_e = "editorial-policy/index.html"
    root_e = rel_root(rel_e)
    canon_e = "/editorial-policy/"
    save(rel_e, canon_e, "Editorial Policy | PEGAhealth",
         "How PEGAhealth writes, medically reviews, cites and corrects health education content under NMC 2026 guidelines.", "",
         render_page_hero("Governance &middot; E-E-A-T", "Editorial policy",
                          "<p>PEGAhealth publishes plain-language health education to help families understand home care, recovery and anaesthesia — written without hype, superlatives or patient testimonials.</p>",
                          root_e, crumbs=[("Home", "/"), ("Editorial policy", canon_e)], clinical=False, show_ctas=False)
         + f"""<section class="section surface-white"><div class="container-narrow"><article class="article-prose">
<h2>Who writes and reviews our content</h2>
<p>Every clinical page and Learn article carries an author byline and is medically reviewed by a named, registered doctor — currently Dr. Mrugesh Prajapati, MD Anaesthesiology, Reg. No. {tok("ADD")} — linked to the <a class="prose-link" href="{root_e}about/clinical-leadership/">clinical leadership directory</a>.</p>
<h2>Review schedule &amp; sources</h2>
<p>Review dates are updated only when content is actually checked, at least once every 12 months. Clinical statements cite recognised bodies such as WHO, ISA or peer-reviewed journals.</p>
<h2>NMC ethical communication standards</h2>
<ul>
  <li>No superlatives (&ldquo;best&rdquo;, &ldquo;No. 1&rdquo;, &ldquo;top&rdquo;, &ldquo;leading&rdquo;) without an independent, published method.</li>
  <li>No patient testimonials, recovery stories or before-and-after content, even with consent.</li>
  <li>Any AI-generated promotional material, if ever used, is clearly labelled as AI-generated (NMC cl. 7.2).</li>
</ul>
<h2>Corrections</h2>
<p>If you spot a factual error or outdated link, email <a class="prose-link" href="mailto:{EMAIL}">{EMAIL}</a> with the page URL so our clinical reviewer can check and correct it.</p>
</article></div></section>""",
         extra_schemas=[breadcrumb_schema([("Home", "/"), ("Editorial policy", canon_e)], canon_e)])


# ==============================================================================
# 14. INTERNAL PRE-LAUNCH COMPLIANCE TRACKER (/pre-launch/ — NOINDEX!)
# ==============================================================================
def build_pre_launch():
    rel = "pre-launch/index.html"
    root = rel_root(rel)
    canon = "/pre-launch/"
    items = [
        ("Identity & legal", "Legal entity name, founding year & clinical establishment registration", "/about/, /about/fact-sheet/", "ADD"),
        ("Doctor disclosure", "Dr. Mrugesh Prajapati GMC/NMR Reg. No., university, year, status & memberships", "Every review line, footer, /about/clinical-leadership/", "ADD"),
        ("Doctor photo rule", "Confirm with healthcare lawyer whether plain ID-style portrait is permitted (NMC cl. 9.2)", "/about/clinical-leadership/", "Legal review"),
        ("Location & NAP", "6-digit PIN code, exact office hours, lat/lng coordinates & Google Maps embed", "Footer, /contact/, JSON-LD", "ADD"),
        ("Service confirmations", "Confirm: Elderly/bedridden care page, 24-hour nursing shifts, equipment list, chronic pain procedures", "/home-care/, /questions/, /pain-management/", "Confirm"),
        ("Localities", "Confirm exact areas served around Sola/Ahmedabad & Gandhinagar before building locality pages", "/home-care/, /questions/", "Confirm"),
        ("Pricing & timing", "Add starting prices & typical hours from check-up to start (if fixed)", "/home-care/, /questions/", "ADD"),
        ("Exclusive 'First' claim", "Claims Guide p.3 suggests 'India's first anaesthesiologist-led home care'; SEO Plan p.28 says leave out unless lawyer verifies. Kept OFF by default.", "Hero & /home-care/", "Legal decision"),
        ("Review dates & authors", "Populate real review dates [DATE], author names and exact WHO/ISA citations on all Learn articles", "All clinical pages & /learn/", "ADD"),
        ("External profiles", "Create Google Business Profile & LinkedIn, add URLs to JSON-LD sameAs", "Site-wide JSON-LD", "ADD"),
        ("Form backend", "Connect assessment & hospital enquiry forms to secure email/CRM with DPDP consent logging", "/contact/, /for-hospitals/", "Dev deploy"),
        ("Phase 2 Gujarati", "Translate /home-care/ and /questions/ into /gu/ using a native Gujarati medical writer (never machine-translate)", "Phase 2 (Days 31–60)", "Planned"),
    ]
    rows = "".join(
        f"<tr><td>{escape(cat)}</td><td>{escape(desc)}</td><td><code>{escape(where)}</code></td><td><span class='phase-badge'>{escape(st)}</span></td></tr>"
        for cat, desc, where, st in items
    )
    body = render_page_hero(
        "Internal draft review &middot; noindex",
        "Pre-launch compliance &amp; verification tracker",
        "<p>This internal page (excluded from search engines and <code>sitemap.xml</code>) gathers every <code>[ADD]</code>, <code>[confirm]</code> and legal review item across all five PEGAhealth source documents so nothing slips through before launch.</p>",
        root,
        crumbs=[("Home", "/"), ("Pre-launch tracker", canon)],
        clinical=False,
        show_ctas=False,
    ) + f"""
<section class="section surface-white">
  <div class="container">
    <div class="table-wrap reveal">
      <table class="data-table">
        <thead><tr><th>Category</th><th>Action required before launch</th><th>Where it appears</th><th>Status</th></tr></thead>
        <tbody>{rows}</tbody>
      </table>
    </div>
    <div class="safety-callout mt-5">
      <h4>Source documents reconciled in this draft</h4>
      <p>1. <strong>PEGAhealth Brochure 2027</strong> &middot; 2. <strong>PEGAhealth Claims Guide (Dec 2026)</strong> &middot; 3. <strong>PEGAhealth Website Content &amp; SEO/AEO Plan (13 Dec 2026)</strong> &middot; 4. <strong>Master Brand Guidelines v1.0 (06 Oct 2026)</strong> &middot; 5. <strong>HD Vector Logo Three Pages PDF</strong> (losslessly extracted into SVGs).</p>
    </div>
  </div>
</section>
"""
    save(rel, canon, "Pre-launch Compliance Tracker (Internal) | PEGAhealth",
         "Internal draft checklist — noindex.", "", body, noindex=True, add_to_sitemap=False)


# ==============================================================================
# 15. SEO / AEO ROOT FILES: robots.txt, sitemap.xml, llms.txt
# ==============================================================================
def build_seo_files():
    robots = f"""User-agent: Googlebot
Allow: /

User-agent: OAI-SearchBot
Allow: /

User-agent: PerplexityBot
Allow: /

User-agent: *
Allow: /
Disallow: /pre-launch/

# Decide separately before launch whether to allow training crawlers:
# User-agent: GPTBot
# User-agent: Google-Extended
# User-agent: ClaudeBot

Sitemap: {BASE_URL}/sitemap.xml
"""
    with open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8") as fh:
        fh.write(robots)

    url_entries = "\n".join(
        f"  <url><loc>{BASE_URL}{u}</loc></url>"
        for u in SITEMAP_URLS
    )
    sitemap = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{url_entries}
</urlset>
"""
    with open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8") as fh:
        fh.write(sitemap)

    llms = f"""# PEGAhealth

> {CANONICAL_DESC}

Location: {ADDRESS_SHORT} [ADD PIN]
Phone: {PHONE_DISPLAY}
Email: {EMAIL}
Emergency notice: In an emergency, call 108 or go to the nearest hospital. PEGAhealth home care is not an emergency service.

## Key pages
- [Home]({BASE_URL}/)
- [Anaesthesiologist-led home care in Ahmedabad]({BASE_URL}/home-care/)
- [Nurse at home]({BASE_URL}/home-care/nurse-at-home/)
- [Care after ICU]({BASE_URL}/home-care/care-after-icu/)
- [Care after surgery]({BASE_URL}/home-care/care-after-surgery/)
- [Physiotherapy at home]({BASE_URL}/home-care/physiotherapy-at-home/)
- [Doctor visit at home]({BASE_URL}/home-care/doctor-visit-at-home/)
- [Your care team]({BASE_URL}/home-care/your-care-team/)
- [How home care works]({BASE_URL}/home-care/how-it-works/)
- [Anaesthesia services for hospitals]({BASE_URL}/anaesthesia-services/)
- [Critical care and pain]({BASE_URL}/critical-care/)
- [Pain management]({BASE_URL}/pain-management/)
- [For hospitals and surgeons]({BASE_URL}/for-hospitals/)
- [About PEGAhealth]({BASE_URL}/about/)
- [Clinical leadership (doctor directory)]({BASE_URL}/about/clinical-leadership/)
- [Fact sheet]({BASE_URL}/about/fact-sheet/)
- [Questions families ask (FAQ)]({BASE_URL}/questions/)
- [Learn articles & family discharge checklist]({BASE_URL}/learn/)
- [Contact & assessment request]({BASE_URL}/contact/)
"""
    with open(os.path.join(OUT, "llms.txt"), "w", encoding="utf-8") as fh:
        fh.write(llms)


def main():
    build_home()
    build_home_care_pillar()
    build_home_care_subpages()
    build_care_team()
    build_how_it_works()
    build_anaesthesia()
    build_critical_care()
    build_pain_management()
    build_for_hospitals()
    build_about_pages()
    build_faq()
    build_learn()
    build_checklist()
    build_articles()
    build_contact()
    build_legal_pages()
    build_pre_launch()
    build_seo_files()
    print(f"Built {len(SITEMAP_URLS) + 1} HTML pages + robots.txt + sitemap.xml + llms.txt")

if __name__ == "__main__":
    main()
