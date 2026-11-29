/* DataLegacy site JS — nav, record animation, fit checker, UTM capture, form handling */
(function () {
  "use strict";

  /* ---- mobile nav ---- */
  var tog = document.querySelector(".navtoggle");
  var nav = document.querySelector(".nav");
  var navclose = document.querySelector(".navclose");
  function setNav(open) {
    nav.classList.toggle("open", open);
    tog.setAttribute("aria-expanded", open ? "true" : "false");
    document.documentElement.style.overflow = open ? "hidden" : "";
  }
  if (tog && nav) {
    tog.addEventListener("click", function () { setNav(!nav.classList.contains("open")); });
    if (navclose) navclose.addEventListener("click", function () { setNav(false); });
    nav.querySelectorAll("a").forEach(function (a) { a.addEventListener("click", function () { setNav(false); }); });
  }

  /* ---- hero record animation: quick auto-play, no scroll-jacking ----
     Each PII line highlights brass, then redacts. Whole cycle ~2.5s,
     runs once when the panel enters view. */
  var rec = document.getElementById("recanim");
  if (rec) {
    var lines = rec.querySelectorAll(".rline[data-pii]");
    var state = rec.querySelector("[data-state]");
    var reduceRec = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (reduceRec) {
      lines.forEach(function (l) { l.classList.add("done"); });
      if (state) state.textContent = "ANONYMIZED";
    } else {
      var inView = true, timers = [];
      var later = function (fn, ms) { timers.push(setTimeout(fn, ms)); };
      var cycle = function () {
        if (!inView) { later(cycle, 1200); return; }
        timers = [];
        /* reset to source */
        lines.forEach(function (l) { l.classList.add("reset"); l.classList.remove("done", "hot"); });
        if (state) state.textContent = "SOURCE";
        later(function () {
          lines.forEach(function (l) { l.classList.remove("reset"); });
          rec.classList.add("scanning");
          lines.forEach(function (l, i) {
            later(function () { l.classList.add("hot"); }, 300 + i * 650);
            later(function () { l.classList.remove("hot"); l.classList.add("done"); }, 720 + i * 650);
          });
          later(function () {
            rec.classList.remove("scanning");
            if (state) state.textContent = "ANONYMIZED";
          }, 300 + lines.length * 650 + 250);
          later(cycle, 300 + lines.length * 650 + 3200);
        }, 1500);
      };
      if ("IntersectionObserver" in window) {
        new IntersectionObserver(function (es) {
          es.forEach(function (e) { inView = e.isIntersecting; });
        }, { threshold: 0.25 }).observe(rec);
      }
      cycle();
    }
  }

  /* ---- fit checker (illustrative; nothing sent or stored) ---- */
  var fits = document.querySelectorAll("input.fit");
  var verdict = document.querySelector("[data-fitverdict]");
  if (fits.length && verdict) {
    var update = function () {
      var n = 0; fits.forEach(function (f) { if (f.checked) n++; });
      if (n === 0) verdict.textContent = "Toggle what applies to you.";
      else if (n === fits.length) verdict.textContent = "Strong fit on paper. The 30-minute call confirms it.";
      else if (n >= 3) verdict.textContent = "Likely worth a call. Fit is confirmed in 30 minutes.";
      else verdict.textContent = "A few of these are still open. Fit is confirmed on a 30-minute call, and some specialist firms qualify with fewer staff.";
    };
    fits.forEach(function (f) { f.addEventListener("change", update); });
  }

  /* ---- UTM capture: persists across pages, fills hidden form fields ---- */
  var KEYS = ["utm_source", "utm_medium", "utm_campaign", "utm_term", "utm_content"];
  try {
    var qs = new URLSearchParams(location.search);
    var hasUtm = KEYS.some(function (k) { return qs.get(k); });
    if (hasUtm) {
      var data = {};
      KEYS.forEach(function (k) { data[k] = qs.get(k) || ""; });
      data.referrer = document.referrer || "";
      data.landing_page = location.pathname;
      sessionStorage.setItem("dl_attr", JSON.stringify(data));
    } else if (!sessionStorage.getItem("dl_attr") && document.referrer && document.referrer.indexOf(location.host) === -1) {
      sessionStorage.setItem("dl_attr", JSON.stringify({ referrer: document.referrer, landing_page: location.pathname }));
    }
    var attr = JSON.parse(sessionStorage.getItem("dl_attr") || "{}");
    document.querySelectorAll("form[data-dlform]").forEach(function (form) {
      KEYS.concat(["referrer", "landing_page"]).forEach(function (k) {
        var input = form.querySelector('input[name="' + k + '"]');
        if (input && attr[k]) input.value = attr[k];
      });
    });
  } catch (e) { /* storage unavailable — forms still work */ }

  /* ---- time zone note on the call form ---- */
  var tz = document.querySelector("[data-tznote]");
  if (tz) { try { tz.textContent = "Times are in your local time zone (" + Intl.DateTimeFormat().resolvedOptions().timeZone + ")."; } catch (e) {} }

  /* ---- forms: AJAX submit to Formspree, then thank-you redirect + conversion hooks ---- */
  document.querySelectorAll("form[data-dlform]").forEach(function (form) {
    form.addEventListener("submit", function (ev) {
      ev.preventDefault();
      var btn = form.querySelector('button[type="submit"], .btn');
      var note = form.querySelector(".formnote");
      if (note) note.remove();
      if (btn) { btn.disabled = true; btn.dataset.label = btn.textContent; btn.textContent = "Sending\u2026"; }
      fetch(form.action, {
        method: "POST",
        body: new FormData(form),
        headers: { "Accept": "application/json" }
      }).then(function (res) {
        if (!res.ok) throw new Error("formspree " + res.status);
        var goal = form.getAttribute("data-goal") || "lead";
        try { if (typeof gtag === "function") gtag("event", "generate_lead", { form: goal }); } catch (e) {}
        try { if (typeof fbq === "function") fbq("track", "Lead", { content_name: goal }); } catch (e) {}
        location.href = "thank-you.html";
      }).catch(function () {
        if (btn) { btn.disabled = false; btn.textContent = btn.dataset.label || "Submit"; }
        var n = document.createElement("p");
        n.className = "formnote";
        n.textContent = "Something went wrong sending the form. Please try again, or email us directly at info@datalegacy.io.";
        form.insertBefore(n, form.firstChild);
        n.scrollIntoView({ block: "center" });
      });
    });
  });

  /* ---- Calendly inline embed: UTM passthrough + booking conversion events ---- */
  var cal = document.querySelector("[data-calendly]");
  if (cal) {
    var calUrl = cal.getAttribute("data-calendly") + "?hide_gdpr_banner=1&background_color=FBFBF7&text_color=17241D&primary_color=1C3A2D";
    try {
      var cattr = JSON.parse(sessionStorage.getItem("dl_attr") || "{}");
      ["utm_source","utm_medium","utm_campaign","utm_term","utm_content"].forEach(function (k) {
        if (cattr[k]) calUrl += "&" + k + "=" + encodeURIComponent(cattr[k]);
      });
    } catch (e) {}
    var cdiv = document.createElement("div");
    cdiv.className = "calendly-inline-widget";
    cdiv.setAttribute("data-url", calUrl);
    cdiv.style.minWidth = "300px";
    cdiv.style.height = "780px";
    cal.innerHTML = "";
    cal.appendChild(cdiv);
    var cs = document.createElement("script");
    cs.src = "https://assets.calendly.com/assets/external/widget.js";
    cs.async = true;
    document.body.appendChild(cs);
    window.addEventListener("message", function (e) {
      if (/calendly\.com$/.test(e.origin) && e.data && e.data.event === "calendly.event_scheduled") {
        try { if (typeof gtag === "function") gtag("event", "generate_lead", { form: "call_booked" }); } catch (err) {}
        try { if (typeof fbq === "function") fbq("track", "Schedule"); } catch (err) {}
      }
    });
  }

  /* ---- thank-you page conversion events ---- */
  if (/thank-you/.test(location.pathname)) {
    try { if (typeof gtag === "function") gtag("event", "conversion_thank_you"); } catch (e) {}
    try { if (typeof fbq === "function") fbq("track", "CompleteRegistration"); } catch (e) {}
  }
})();

/* ================= scroll engine: chart, timeline rail, parallax lines, reveals ================= */
(function () {
  "use strict";
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var clamp = function (v, a, b) { return Math.max(a, Math.min(b, v)); };

  /* reveal-on-scroll (only elements below the fold at load) */
  var revealSel = ".sec h2, .sec .lead, .qrow, .step, .twocol > div, .offer, .fcard, .fitbox, .tscroll, .faq, .pull, .bignum, .flowdiag, .yearschart, .card";
  if (!reduce && "IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } });
    }, { threshold: 0.12 });
    document.querySelectorAll(revealSel).forEach(function (el) {
      if (el.getBoundingClientRect().top > window.innerHeight * 0.92) {
        el.classList.add("reveal"); io.observe(el);
      }
    });
  }

  var chart = document.getElementById("yearschart");
  var ybars = chart ? chart.querySelectorAll(".ybar") : [];
  var procwrap = document.getElementById("procwrap");
  var railfill = document.querySelector("[data-railfill]");
  var procfill = document.querySelector("[data-procfill]");
  var steps = procwrap ? procwrap.querySelectorAll(".step") : [];
  var paraTargets = document.querySelectorAll(".hero, .sec.dark, .fitbox, .site-foot");
  var vrows = document.querySelectorAll(".valtable tr");

  function frame() {
    var vh = window.innerHeight;
    /* chart bars grow with scroll */
    if (chart) {
      var r = chart.getBoundingClientRect();
      var p = clamp((vh * 0.92 - r.top) / (vh * 0.6), 0, 1.6);
      ybars.forEach(function (b, i) {
        b.style.transform = "scaleY(" + clamp(p * 1.7 - i * 0.055, 0, 1) + ")";
      });
    }
    /* timeline rail + progress bar + active steps */
    if (procwrap) {
      var pr = procwrap.getBoundingClientRect();
      var total = pr.height - 40;
      var passed = clamp(vh * 0.6 - pr.top - 20, 0, total);
      if (railfill) railfill.style.height = passed + "px";
      if (procfill) procfill.style.width = (passed / total * 100) + "%";
      steps.forEach(function (st) {
        var sr = st.getBoundingClientRect();
        st.classList.toggle("active", sr.top < vh * 0.62);
      });
    }
    /* rolling gold highlight on the value table */
    vrows.forEach(function (tr) {
      var rr = tr.getBoundingClientRect();
      var c = rr.top + rr.height / 2;
      tr.classList.toggle("vactive", c > vh * 0.3 && c < vh * 0.62);
    });
    /* gentle parallax on the background lines */
    paraTargets.forEach(function (sec) {
      var sr = sec.getBoundingClientRect();
      if (sr.bottom < 0 || sr.top > vh) return;
      sec.style.setProperty("--sy", ((sr.top + sr.height / 2 - vh / 2) / vh).toFixed(3));
    });
  }

  if (reduce) {
    vrows.forEach(function (tr) { tr.classList.add("vactive"); });
    ybars.forEach(function (b) { b.style.transform = "none"; });
    steps.forEach(function (st) { st.classList.add("active"); });
    if (railfill) railfill.style.height = "100%";
    if (procfill) procfill.style.width = "100%";
    return;
  }
  var ticking = false;
  function onScroll() {
    if (!ticking) { ticking = true; requestAnimationFrame(function () { frame(); ticking = false; }); }
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  window.addEventListener("resize", onScroll);
  frame();
})();

/* scenario carousel controls */
(function () {
  var wrap = document.getElementById("snapwrap");
  if (!wrap) return;
  function step(dir) {
    var card = wrap.querySelector(".scard");
    if (card) wrap.scrollBy({ left: dir * (card.getBoundingClientRect().width + 16), behavior: "smooth" });
  }
  document.querySelectorAll("[data-snap]").forEach(function (b) {
    b.addEventListener("click", function () { step(parseInt(b.getAttribute("data-snap"), 10)); });
  });
  wrap.addEventListener("keydown", function (e) {
    if (e.key === "ArrowRight") { step(1); e.preventDefault(); }
    if (e.key === "ArrowLeft") { step(-1); e.preventDefault(); }
  });
})();
