/* PEGAhealth — Modern Interactive Motion, Scroll Engine & Accessibility JS
   Zero external dependencies. GPU-composited transforms only. Respects prefers-reduced-motion. */
(function () {
  "use strict";

  document.documentElement.classList.remove("no-js");
  var prefersReduced = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  // 1. Header scroll state + reading progress hairline
  var header = document.querySelector(".site-header");
  var progressBar = document.querySelector(".scroll-progress");

  // 2. Mobile drawer navigation
  var menuBtn = document.querySelector("[data-menu-open]");
  var closeBtn = document.querySelector("[data-menu-close]");
  var drawer = document.getElementById("mobile-drawer");
  if (menuBtn && drawer) {
    var openDrawer = function () {
      drawer.classList.add("is-open");
      drawer.setAttribute("aria-hidden", "false");
      menuBtn.setAttribute("aria-expanded", "true");
      document.body.style.overflow = "hidden";
      if (closeBtn) closeBtn.focus();
    };
    var closeDrawer = function () {
      drawer.classList.remove("is-open");
      drawer.setAttribute("aria-hidden", "true");
      menuBtn.setAttribute("aria-expanded", "false");
      document.body.style.overflow = "";
      menuBtn.focus();
    };
    menuBtn.addEventListener("click", openDrawer);
    if (closeBtn) closeBtn.addEventListener("click", closeDrawer);
    drawer.addEventListener("keydown", function (e) {
      if (e.key === "Escape") closeDrawer();
    });
    drawer.querySelectorAll("a").forEach(function (a) {
      a.addEventListener("click", closeDrawer);
    });
  }

  // 3. Unique Typography Animation A: Masked Baseline Line-Rise on display headings
  function initMaskHeadings() {
    var targets = document.querySelectorAll("h1, [data-type='mask']");
    targets.forEach(function (el) {
      if (el.getAttribute("data-mask-done")) return;
      el.setAttribute("data-mask-done", "1");
      var plain = el.textContent.trim();
      el.setAttribute("aria-label", plain);

      // Preserve explicit <br> breaks into staggered masked lines
      var html = el.innerHTML;
      var lines = html.split(/<br\s*\/?>/i);
      if (lines.length === 1) {
        el.innerHTML =
          '<span class="type-mask-line" aria-hidden="true"><span class="type-mask-inner">' +
          lines[0] +
          "</span></span>";
      } else {
        el.innerHTML = lines
          .map(function (ln, idx) {
            return (
              '<span class="type-mask-line" aria-hidden="true"><span class="type-mask-inner" style="--line-delay:' +
              idx * 110 +
              'ms">' +
              ln.trim() +
              "</span></span>"
            );
          })
          .join("");
      }
    });
  }

  // 4. Unique Typography Animation B: Scroll-Scrubbed Word-by-Word Ink Reveal
  var scrubBlocks = [];
  function initScrubQuotes() {
    document.querySelectorAll("[data-type='scrub']").forEach(function (el) {
      var text = el.textContent.trim();
      if (!text) return;
      el.setAttribute("aria-label", text);
      el.classList.add("scrub-quote");
      var words = text.split(/\s+/);
      el.innerHTML = words
        .map(function (w) {
          return '<span class="scrub-word" aria-hidden="true">' + w + "</span>";
        })
        .join(" ");
      scrubBlocks.push({
        el: el,
        words: Array.prototype.slice.call(el.querySelectorAll(".scrub-word"))
      });
    });
  }

  if (!prefersReduced) {
    initMaskHeadings();
    initScrubQuotes();
  }

  // 5. Scroll Reveal + Optical Tracking + ECG Draw Observer
  var revealTargets = document.querySelectorAll(
    ".reveal, .reveal-scale, .ecg-svg, .short-rule, [data-type='track'], [data-type='mask'], h1"
  );
  function markVisible(el) {
    el.classList.add("is-visible");
    el.classList.add("is-type-ready");
  }

  if (!prefersReduced && "IntersectionObserver" in window && revealTargets.length) {
    var io = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            markVisible(entry.target);
            io.unobserve(entry.target);
          }
        });
      },
      { rootMargin: "0px 0px 48px 0px", threshold: 0.01 }
    );
    revealTargets.forEach(function (el) {
      var rect = el.getBoundingClientRect();
      if (rect.top < window.innerHeight + 48) {
        // Trigger above-the-fold line-rise nicely on next paint
        requestAnimationFrame(function () {
          requestAnimationFrame(function () {
            markVisible(el);
          });
        });
      } else {
        io.observe(el);
      }
    });
  } else {
    revealTargets.forEach(markVisible);
  }

  // 6. Scroll-Driven Parallax + Marquee + Reading Progress + Word Scrub (60fps rAF)
  var heroBgImg = document.querySelector("[data-hero-parallax]");
  var parallaxImgs = Array.prototype.slice.call(document.querySelectorAll("[data-parallax]"));
  var marqueeTrack = document.querySelector("[data-marquee-track]");
  var heroPanel = document.querySelector(".hero-panel");
  var ticking = false;

  // 5b. Branded Page-Transition Logo Loading Screen
  var pageLoader = document.getElementById("page-loader");
  var navTimer = null;
  function hideLoader() {
    if (navTimer) {
      clearTimeout(navTimer);
      navTimer = null;
    }
    if (pageLoader) pageLoader.classList.remove("is-active");
  }
  if (pageLoader && !prefersReduced) {
    // Only show smooth exit curtain when arriving from an internal transition
    var shouldGreet = false;
    try {
      shouldGreet = sessionStorage.getItem("pegahealth_nav_transition") === "1";
      sessionStorage.removeItem("pegahealth_nav_transition");
    } catch (e) {}
    if (shouldGreet) {
      pageLoader.classList.add("is-active");
      setTimeout(hideLoader, 240);
      setTimeout(hideLoader, 1400); // hard safety fallback
    }
    window.addEventListener("pageshow", function (ev) {
      if (ev.persisted) hideLoader();
    });
    document.addEventListener("keydown", function (ev) {
      if (ev.key === "Escape") hideLoader();
    });
    document.addEventListener("click", function (ev) {
      if (ev.defaultPrevented || ev.button !== 0 || ev.metaKey || ev.ctrlKey || ev.shiftKey || ev.altKey) return;
      var link = ev.target.closest && ev.target.closest("a[href]");
      if (!link) return;
      var href = link.getAttribute("href") || "";
      if (!href || href.charAt(0) === "#") return;
      if (link.hasAttribute("download") || link.getAttribute("target") === "_blank") return;
      if (/^(mailto:|tel:|javascript:)/i.test(href)) return;
      var dest;
      try {
        dest = new URL(link.href, window.location.href);
      } catch (e) { return; }
      if (dest.origin !== window.location.origin) return;
      // Same-page hash link — skip loader
      if (dest.pathname === window.location.pathname && dest.search === window.location.search) return;

      ev.preventDefault();
      try { sessionStorage.setItem("pegahealth_nav_transition", "1"); } catch (e) {}
      pageLoader.classList.add("is-active");
      navTimer = setTimeout(function () {
        window.location.href = dest.href;
      }, 360);
    });
  }

  function updateScrollEffects() {
    ticking = false;
    var y = window.scrollY || window.pageYOffset;
    var vh = window.innerHeight || 800;
    var maxScroll = Math.max(1, document.documentElement.scrollHeight - vh);

    if (header) {
      header.classList.toggle("is-scrolled", y > 16);
    }
    if (progressBar) {
      var ratio = Math.min(1, Math.max(0, y / maxScroll));
      progressBar.style.transform = "scaleX(" + ratio.toFixed(4) + ")";
    }

    if (prefersReduced) return;

    // Smooth full-bleed hero backdrop parallax scroll effect
    if (heroBgImg && y < vh * 1.35) {
      var hy = (y * 0.22).toFixed(1);
      var hs = (1.06 + Math.min(0.08, y / (vh * 10))).toFixed(4);
      heroBgImg.style.transform = "translate3d(0, " + hy + "px, 0) scale(" + hs + ")";
    }

    // Subtle hero panel parallax float on desktop
    if (heroPanel && window.innerWidth >= 1000 && y < vh * 1.2) {
      heroPanel.style.transform = "translate3d(0, " + (y * 0.045).toFixed(1) + "px, 0)";
    } else if (heroPanel) {
      heroPanel.style.transform = "";
    }

    // Parallax inside clipped editorial image frames
    parallaxImgs.forEach(function (img) {
      var parent = img.parentElement;
      if (!parent) return;
      var rect = parent.getBoundingClientRect();
      if (rect.bottom < -100 || rect.top > vh + 100) return;
      var progress = (rect.top + rect.height / 2 - vh / 2) / (vh / 2 + rect.height / 2);
      var offset = Math.max(-7, Math.min(7, progress * 6));
      img.style.transform = "translate3d(0, " + (-6 + offset).toFixed(2) + "%, 0)";
    });

    // Horizontal continuum marquee glides gently left as user scrolls down
    if (marqueeTrack) {
      var mRect = marqueeTrack.parentElement.getBoundingClientRect();
      if (mRect.bottom > -120 && mRect.top < vh + 120) {
        var shift = (y * -0.18) % 600;
        marqueeTrack.style.transform = "translate3d(" + shift.toFixed(1) + "px, 0, 0)";
      }
    }

    // Scroll-scrubbed word-by-word ink reveal
    scrubBlocks.forEach(function (blk) {
      var rect = blk.el.getBoundingClientRect();
      var start = vh * 0.88;
      var end = vh * 0.34;
      var p = (start - rect.top) / Math.max(1, start - end);
      p = Math.min(1, Math.max(0, p));
      var litCount = Math.round(p * blk.words.length);
      for (var i = 0; i < blk.words.length; i++) {
        blk.words[i].classList.toggle("is-lit", i < litCount);
      }
    });
  }

  function requestTick() {
    if (!ticking) {
      ticking = true;
      requestAnimationFrame(updateScrollEffects);
    }
  }
  window.addEventListener("scroll", requestTick, { passive: true });
  window.addEventListener("resize", requestTick, { passive: true });
  updateScrollEffects();

  // 7. Mobile Horizontal Scroll Carousel Progress Dots
  document.querySelectorAll("[data-carousel]").forEach(function (track) {
    var wrap = track.parentElement;
    if (!wrap) return;
    var dotsHost = wrap.querySelector("[data-carousel-dots]");
    var items = Array.prototype.slice.call(track.children);
    if (!dotsHost || items.length < 2) return;

    dotsHost.innerHTML = items
      .map(function (_, idx) {
        return '<span class="carousel-dot' + (idx === 0 ? " is-active" : "") + '"></span>';
      })
      .join("");
    var dots = Array.prototype.slice.call(dotsHost.querySelectorAll(".carousel-dot"));

    function syncDots() {
      var itemWidth = items[0].getBoundingClientRect().width + 16;
      var active = Math.round(track.scrollLeft / Math.max(1, itemWidth));
      active = Math.max(0, Math.min(items.length - 1, active));
      dots.forEach(function (d, i) {
        d.classList.toggle("is-active", i === active);
      });
    }
    track.addEventListener("scroll", syncDots, { passive: true });
  });

  // 8. Accessible Tabs (Care Pathway, Situation Selector, etc.)
  document.querySelectorAll("[data-tabs]").forEach(function (tabRoot) {
    var btns = Array.prototype.slice.call(tabRoot.querySelectorAll('[role="tab"]'));
    var panels = Array.prototype.slice.call(tabRoot.querySelectorAll('[role="tabpanel"]'));
    if (!btns.length) return;

    function activate(targetId) {
      btns.forEach(function (b) {
        var active = b.getAttribute("aria-controls") === targetId;
        b.setAttribute("aria-selected", active ? "true" : "false");
        b.setAttribute("tabindex", active ? "0" : "-1");
      });
      panels.forEach(function (p) {
        p.classList.toggle("is-active", p.id === targetId);
      });
    }

    btns.forEach(function (btn, idx) {
      btn.addEventListener("click", function () {
        activate(btn.getAttribute("aria-controls"));
      });
      btn.addEventListener("keydown", function (e) {
        var next = idx;
        if (e.key === "ArrowRight") next = (idx + 1) % btns.length;
        else if (e.key === "ArrowLeft") next = (idx - 1 + btns.length) % btns.length;
        else if (e.key === "Home") next = 0;
        else if (e.key === "End") next = btns.length - 1;
        else return;
        e.preventDefault();
        btns[next].focus();
        activate(btns[next].getAttribute("aria-controls"));
      });
    });
  });

  // 9. Interactive Care Team Architecture Diagram
  var teamArch = document.querySelector("[data-team-arch]");
  if (teamArch) {
    var detailData = {
      patient: {
        eyebrow: "Centre of every decision",
        title: "Patient & family",
        body: "Every care plan is written in plain language and shared with the patient and family. You always know who is visiting, what warning signs matter, and who to call.",
        bullets: [
          "One single point of contact for your family.",
          "Clear explanation of what home care covers — and when hospital care is safer.",
          "Costs shared in writing before care begins."
        ]
      },
      lead: {
        eyebrow: "Accountable clinical lead",
        title: "Lead anaesthesiologist & care coordinator",
        body: "An anaesthesiologist is trained to watch breathing, heartbeat, oxygen and pain closely. At PEGAhealth, this doctor checks if home is safe first, builds the team, and owns one shared care plan.",
        bullets: [
          "Conducts the initial clinical assessment before any placement.",
          "Writes the escalation plan stating when to go to hospital.",
          "Reviews progress regularly and coordinates all team members."
        ]
      },
      experts: {
        eyebrow: "Core clinical discipline",
        title: "Experts — Anaesthesia, critical care & pain",
        body: "Qualified doctors with perioperative and high-dependency understanding who anticipate complications early rather than reacting late.",
        bullets: [
          "Post-ICU and step-down risk planning.",
          "Perioperative and interventional pain guidance.",
          "Breathing, airway and monitoring oversight."
        ]
      },
      specialists: {
        eyebrow: "Brought in when clinically required",
        title: "Specialists — Medicine, surgery & orthopaedics",
        body: "When a patient's recovery needs specialist input, the lead anaesthesiologist coordinates with treating or referral specialists on the same shared plan. Availability varies.",
        bullets: [
          "General medicine for chronic conditions and medicines.",
          "Surgical and orthopaedic recovery coordination.",
          "Joint case reviews with the treating hospital team."
        ]
      },
      super: {
        eyebrow: "Complex case coordination",
        title: "Super-specialists — Cardiology, neurology & nephrology",
        body: "Selected complex patients benefit from super-specialist review — such as a heart, brain or kidney doctor — brought in as clinically required and subject to availability.",
        bullets: [
          "Coordinated referral inputs without fragmented visits.",
          "Medication and monitoring alignment across specialties.",
          "Clear escalation criteria agreed with the specialist."
        ]
      },
      allied: {
        eyebrow: "Day-to-day bedside support",
        title: "Allied care — Nurses, physiotherapists & caregivers",
        body: "Every nurse, physiotherapist and caregiver follows the same written care plan prepared by the lead anaesthesiologist, with clear handover notes and defined roles.",
        bullets: [
          "Planned nursing shifts for wounds, injections, tubes and observations.",
          "Physiotherapy aligned to functional recovery goals.",
          "Documented daily logs reviewed by the care coordinator."
        ]
      }
    };

    var nodes = teamArch.querySelectorAll("[data-team-node]");
    var elEyebrow = teamArch.querySelector("[data-team-eyebrow]");
    var elTitle = teamArch.querySelector("[data-team-title]");
    var elBody = teamArch.querySelector("[data-team-body]");
    var elBullets = teamArch.querySelector("[data-team-bullets]");

    nodes.forEach(function (node) {
      node.addEventListener("click", function () {
        var key = node.getAttribute("data-team-node");
        var info = detailData[key];
        if (!info) return;
        nodes.forEach(function (n) {
          n.classList.toggle("is-active", n === node);
          n.setAttribute("aria-pressed", n === node ? "true" : "false");
        });
        if (elEyebrow) elEyebrow.textContent = info.eyebrow;
        if (elTitle) elTitle.textContent = info.title;
        if (elBody) elBody.textContent = info.body;
        if (elBullets) {
          elBullets.innerHTML = info.bullets
            .map(function (b) { return "<li>" + b + "</li>"; })
            .join("");
        }
      });
    });
  }

  // 10. Accessible FAQ Accordions
  document.querySelectorAll(".faq-trigger").forEach(function (trigger) {
    trigger.addEventListener("click", function () {
      var expanded = trigger.getAttribute("aria-expanded") === "true";
      var panelId = trigger.getAttribute("aria-controls");
      var panel = document.getElementById(panelId);
      trigger.setAttribute("aria-expanded", expanded ? "false" : "true");
      if (panel) panel.hidden = expanded;
    });
  });

  // 11. FAQ Search & Category Filter
  var faqSearch = document.querySelector("[data-faq-search]");
  var faqFilters = document.querySelectorAll("[data-faq-filter]");
  var faqItems = document.querySelectorAll("[data-faq-item]");
  var faqEmpty = document.querySelector("[data-faq-empty]");
  var activeCat = "all";

  function applyFaqFilters() {
    if (!faqItems.length) return;
    var q = faqSearch ? faqSearch.value.trim().toLowerCase() : "";
    var visibleCount = 0;
    faqItems.forEach(function (item) {
      var cat = item.getAttribute("data-faq-cat") || "";
      var text = item.textContent.toLowerCase();
      var matchCat = activeCat === "all" || cat === activeCat;
      var matchQuery = !q || text.indexOf(q) !== -1;
      var show = matchCat && matchQuery;
      item.hidden = !show;
      if (show) visibleCount++;
    });
    if (faqEmpty) faqEmpty.hidden = visibleCount > 0;
  }

  if (faqSearch) faqSearch.addEventListener("input", applyFaqFilters);
  faqFilters.forEach(function (btn) {
    btn.addEventListener("click", function () {
      activeCat = btn.getAttribute("data-faq-filter") || "all";
      faqFilters.forEach(function (b) {
        b.setAttribute("aria-selected", b === btn ? "true" : "false");
      });
      applyFaqFilters();
    });
  });

  // 12. Interactive Printable Family Discharge Checklist
  var checklist = document.querySelector("[data-discharge-checklist]");
  if (checklist) {
    var storageKey = "pegahealth_discharge_checklist_v1";
    var boxes = Array.prototype.slice.call(checklist.querySelectorAll('input[type="checkbox"]'));
    var countEl = document.querySelector("[data-checklist-count]");
    var fillEl = document.querySelector("[data-checklist-fill]");
    var resetBtn = document.querySelector("[data-checklist-reset]");
    var printBtn = document.querySelector("[data-checklist-print]");

    var saved = {};
    try {
      saved = JSON.parse(localStorage.getItem(storageKey) || "{}");
    } catch (e) {
      saved = {};
    }

    function updateProgress() {
      var checked = 0;
      boxes.forEach(function (box) {
        var row = box.closest(".checklist-item");
        if (box.checked) checked++;
        if (row) row.classList.toggle("is-done", box.checked);
      });
      if (countEl) countEl.textContent = checked + " of " + boxes.length + " ready";
      if (fillEl) fillEl.style.width = boxes.length ? Math.round((checked / boxes.length) * 100) + "%" : "0%";
    }

    boxes.forEach(function (box) {
      if (saved[box.id]) box.checked = true;
      box.addEventListener("change", function () {
        saved[box.id] = box.checked;
        try {
          localStorage.setItem(storageKey, JSON.stringify(saved));
        } catch (e) {}
        updateProgress();
      });
    });

    if (resetBtn) {
      resetBtn.addEventListener("click", function () {
        saved = {};
        boxes.forEach(function (box) { box.checked = false; });
        try {
          localStorage.removeItem(storageKey);
        } catch (e) {}
        updateProgress();
      });
    }
    if (printBtn) {
      printBtn.addEventListener("click", function () {
        window.print();
      });
    }
    updateProgress();
  }

  // 13. Accessible Form Handler (Draft mode)
  document.querySelectorAll("form[data-draft-form]").forEach(function (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var status = form.querySelector(".form-status");
      var consent = form.querySelector('input[type="checkbox"][required]');
      if (!form.checkValidity()) {
        form.reportValidity();
        return;
      }
      if (consent && !consent.checked) {
        consent.focus();
        return;
      }
      var formType = form.getAttribute("data-draft-form");
      if (status) {
        status.classList.add("is-visible");
        status.setAttribute("role", "status");
        if (formType === "hospital") {
          status.innerHTML =
            "<strong>Draft preview — enquiry captured locally.</strong> On the live website this submits securely to PEGAhealth partner coordination (<code>info@pegahealth.in</code>). For immediate hospital enquiries, please call <a class=\"prose-link\" href=\"tel:+919099097585\">+91 9099097585</a>.";
        } else {
          status.innerHTML =
            "<strong>Draft preview — request validated.</strong> On the live website this request goes directly to the PEGAhealth care coordinator with DPDP Act 2023 consent logged. Please note: home care is not an emergency service — in an emergency, call <strong>108</strong>. For direct enquiries, call <a class=\"prose-link\" href=\"tel:+919099097585\">+91 9099097585</a>.";
        }
        status.scrollIntoView({ behavior: "smooth", block: "nearest" });
      }
    });
  });
})();
