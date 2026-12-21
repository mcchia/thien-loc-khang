(function () {
  "use strict";
  var CFG = window.TLK_CONFIG || {};
  var VI = window.TLK_VI || {};
  var doc = document, root = doc.documentElement;

  function get(path) {
    return path.split(".").reduce(function (o, k) { return o && o[k]; }, CFG);
  }

  /* ---------- Config-driven text / links ---------- */
  doc.querySelectorAll("[data-cfg-text]").forEach(function (el) {
    var v = get(el.getAttribute("data-cfg-text")); if (v) el.textContent = v;
  });
  doc.querySelectorAll("[data-cfg-href]").forEach(function (el) {
    el.setAttribute("href", el.getAttribute("data-cfg-href").replace(/\{([^}]+)\}/g, function (_, p) { return get(p) || ""; }));
  });
  var wa = get("contact.whatsapp");
  if (wa) { var li = doc.getElementById("wa-li"); li.hidden = false; doc.getElementById("wa-link").href = "https://wa.me/" + wa; }
  if (CFG.allowIndexing) { var rb = doc.querySelector('meta[name="robots"]'); if (rb) rb.remove(); }

  /* ---------- Feature flags ---------- */
  doc.querySelectorAll("[data-flag]").forEach(function (el) {
    var f = el.getAttribute("data-flag");
    if (CFG.flags && CFG.flags[f] === false) { if (el.tagName === "OPTION") el.remove(); else el.hidden = true; }
  });
  /* Street address (hidden by default) */
  var addrEl = doc.getElementById("addr");
  function renderAddress(lang) {
    if (get("contact.showStreetAddress")) {
      addrEl.removeAttribute("data-i");
      addrEl.textContent = lang === "vi" ? get("contact.streetAddressVi") : get("contact.streetAddressEn");
    }
  }

  /* ---------- Review mode (?review=1) ---------- */
  var qs = new URLSearchParams(location.search);
  if (qs.get("review") === "1") {
    root.classList.add("review");
    doc.querySelectorAll("[data-review]").forEach(function (el) {
      el.hidden = false; // show hidden-by-flag items so they can be reviewed
      el.classList.add("review-flag");
      el.setAttribute("data-review-label", "REVIEW: " + el.getAttribute("data-review"));
    });
  }

  /* ---------- Language ---------- */
  var nodes = [].slice.call(doc.querySelectorAll("[data-i]"));
  var phNodes = [].slice.call(doc.querySelectorAll("[data-i-ph]"));
  nodes.forEach(function (n) { n._en = n.innerHTML; });
  phNodes.forEach(function (n) { n._en = n.getAttribute("placeholder"); });
  var metaDesc = doc.querySelector('meta[name="description"]');
  var enTitle = doc.title, enDesc = metaDesc.getAttribute("content");
  var viTitle = "Thiên Lộc Khang | Cung ứng gạo thơm ST25 cho đối tác B2B";
  var viDesc = "Gạo Việt chất lượng cho đối tác trong nước và quốc tế: gạo thơm ST25 và gạo phục vụ xuất khẩu, chất lượng được kiểm chứng, quy cách đóng gói theo yêu cầu.";

  function setLang(lang, persist) {
    if (lang !== "vi") lang = "en";
    root.lang = lang; root.setAttribute("data-lang", lang);
    nodes.forEach(function (n) {
      var k = n.getAttribute("data-i");
      if (lang === "vi" && VI[k] != null) n.innerHTML = VI[k]; else n.innerHTML = n._en;
    });
    phNodes.forEach(function (n) {
      var k = n.getAttribute("data-i-ph");
      n.setAttribute("placeholder", lang === "vi" && VI[k] ? VI[k] : n._en);
    });
    doc.title = lang === "vi" ? viTitle : enTitle;
    metaDesc.setAttribute("content", lang === "vi" ? viDesc : enDesc);
    doc.querySelectorAll("[data-set-lang]").forEach(function (b) {
      b.setAttribute("aria-pressed", b.getAttribute("data-set-lang") === lang ? "true" : "false");
    });
    renderAddress(lang);
    if (persist) { try { localStorage.setItem("tlk-lang", lang); } catch (e) {} }
  }
  doc.querySelectorAll("[data-set-lang]").forEach(function (b) {
    b.addEventListener("click", function () { setLang(b.getAttribute("data-set-lang"), true); });
  });
  var stored = null; try { stored = localStorage.getItem("tlk-lang"); } catch (e) {}
  var initial = qs.get("lang") || stored || ((navigator.language || "").toLowerCase().indexOf("vi") === 0 ? "vi" : "en");
  setLang(initial, false);
  function t(k, fallback) { return root.lang === "vi" && VI[k] ? VI[k] : fallback; }

  /* ---------- Mobile nav ---------- */
  var menuBtn = doc.querySelector(".menu-btn"), nav = doc.getElementById("nav");
  function closeNav() { nav.classList.remove("open"); menuBtn.setAttribute("aria-expanded", "false"); }
  menuBtn.addEventListener("click", function () {
    var open = nav.classList.toggle("open"); menuBtn.setAttribute("aria-expanded", open ? "true" : "false");
  });
  nav.addEventListener("click", function (e) { if (e.target.tagName === "A") closeNav(); });
  doc.addEventListener("keydown", function (e) { if (e.key === "Escape") closeNav(); });

  /* Header shadow on scroll */
  var header = doc.querySelector(".site-header");
  function onScroll() { header.classList.toggle("scrolled", window.scrollY > 8); }
  window.addEventListener("scroll", onScroll, { passive: true }); onScroll();

  /* ---------- Reveal on scroll ---------- */
  var reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  var rev = doc.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window && !reduce) {
    root.classList.add("js-reveal");
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });
    rev.forEach(function (el) { io.observe(el); });
  }

  /* ---------- CTA buttons pre-select the request type / product ---------- */
  var typeSel = doc.getElementById("f-type"), prodSel = doc.getElementById("f-product");
  var quoteExtra = doc.getElementById("quote-extra");
  function syncType() { quoteExtra.hidden = typeSel.value !== "quotation"; }
  typeSel.addEventListener("change", syncType); syncType();
  doc.querySelectorAll("[data-enquiry]").forEach(function (a) {
    a.addEventListener("click", function () {
      typeSel.value = a.getAttribute("data-enquiry");
      var p = a.getAttribute("data-product");
      if (p) prodSel.value = p;
      syncType();
    });
  });

  /* ---------- Enquiry form ---------- */
  var form = doc.getElementById("enquiry-form"), msg = doc.getElementById("form-msg");
  function setMsg(text, kind) { msg.textContent = text; msg.className = "form-msg " + (kind || ""); }
  form.addEventListener("submit", function (e) {
    e.preventDefault();
    if (form.website.value) return; // honeypot
    var ok = true;
    [].forEach.call(form.querySelectorAll("[required]"), function (f) {
      var bad = f.type === "checkbox" ? !f.checked : !f.value.trim();
      if (f.type === "email" && f.value && !/^\S+@\S+\.\S+$/.test(f.value)) bad = true;
      f.classList.toggle("invalid", bad); if (bad) ok = false;
    });
    if (!ok) { setMsg(t("msg_required", "Please complete the required fields and tick the consent box."), "err"); return; }

    var data = {}; new FormData(form).forEach(function (v, k) { if (k !== "website") data[k] = v; });
    data.language = root.lang;
    var typeLabel = typeSel.options[typeSel.selectedIndex].text;
    var subject = (CFG.form && CFG.form.subjectPrefix || "") + " " + typeLabel + " — " + data.company;
    if (quoteExtra.hidden) { delete data.volume; delete data.destination; }
    var prodLabel = prodSel.value ? prodSel.options[prodSel.selectedIndex].text : "-";
    var body = [
      "Request: " + typeLabel, "Product: " + prodLabel, "",
      "Name: " + data.name, "Company: " + data.company, "Email: " + data.email, "Phone: " + (data.phone || "-"),
      "Estimated volume: " + (data.volume || "-"), "Destination: " + (data.destination || "-"), "",
      "Request details:", data.message || "-"
    ].join("\n");

    var endpoint = CFG.form && CFG.form.endpoint;
    if (endpoint) {
      setMsg(t("msg_sending", "Sending…"));
      data._subject = subject;
      fetch(endpoint, { method: "POST", headers: { "Content-Type": "application/json", "Accept": "application/json" }, body: JSON.stringify(data) })
        .then(function (r) { if (!r.ok) throw new Error(r.status); setMsg(t("msg_ok", "Thank you. Thiên Lộc Khang has received your request and will reply shortly."), "ok"); form.reset(); syncType(); })
        .catch(function () { setMsg(t("msg_err", "Your request could not be sent. Please email Thiên Lộc Khang directly."), "err"); });
    } else {
      setMsg(t("msg_mailto", "Opening your email application to complete the request…"), "ok");
      location.href = "mailto:" + get("contact.email") + "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(body);
    }
  });

  /* ---------- Privacy dialog / misc ---------- */
  var pv = doc.getElementById("privacy");
  doc.getElementById("privacy-open").addEventListener("click", function () {
    if (pv.showModal) pv.showModal(); else pv.setAttribute("open", "");
  });
  /* ---------- Document / photo viewer ---------- */
  var lb = doc.getElementById("lightbox"), lbImg = doc.getElementById("lb-img"), lbCap = doc.getElementById("lb-cap");
  function openLb(src, cap) {
    lbImg.src = src; lbImg.alt = cap; lbCap.textContent = cap;
    if (lb.showModal) lb.showModal(); else lb.setAttribute("open", "");
  }
  doc.querySelectorAll("[data-doc]").forEach(function (b) {
    b.addEventListener("click", function () { openLb(b.getAttribute("data-doc"), b.querySelector("span").textContent); });
  });
  doc.querySelectorAll("img[data-zoom]").forEach(function (im) {
    im.tabIndex = 0; im.setAttribute("role", "button");
    function go() { var fc = im.parentNode.querySelector("figcaption"); openLb(im.currentSrc || im.src, fc ? fc.textContent : im.alt); }
    im.addEventListener("click", go);
    im.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); go(); } });
  });
  lb.addEventListener("click", function (e) { if (e.target === lb) lb.close(); });

  doc.getElementById("year").textContent = new Date().getFullYear();
})();
