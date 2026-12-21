/* Thiên Lộc Khang — company page behaviour (VI page "/" and EN page "/en/").
   All visible text is in the HTML of each page; nothing is translated here. */
(function () {
  "use strict";
  var CFG = window.TLK_CONFIG || {};
  var doc = document, root = doc.documentElement, lang = root.lang;

  function get(path) { return path.split(".").reduce(function (o, k) { return o && o[k]; }, CFG); }
  function $(id) { return doc.getElementById(id); }

  /* Config-driven contact details */
  doc.querySelectorAll("[data-cfg-text]").forEach(function (el) { var v = get(el.getAttribute("data-cfg-text")); if (v) el.textContent = v; });
  doc.querySelectorAll("[data-cfg-href]").forEach(function (el) {
    el.setAttribute("href", el.getAttribute("data-cfg-href").replace(/\{([^}]+)\}/g, function (_, p) { return get(p) || ""; }));
  });
  var wa = get("contact.whatsapp");
  if (wa) { $("wa-li").hidden = false; $("wa-link").href = "https://wa.me/" + wa; }
  if (get("contact.showStreetAddress")) $("addr").textContent = lang === "vi" ? get("contact.streetAddressVi") : get("contact.streetAddressEn");
  if (CFG.allowIndexing) { var rb = doc.querySelector('meta[name="robots"]'); if (rb) rb.remove(); }

  /* Feature flags */
  doc.querySelectorAll("[data-flag]").forEach(function (el) {
    if (CFG.flags && CFG.flags[el.getAttribute("data-flag")] === false) { if (el.tagName === "OPTION") el.remove(); else el.hidden = true; }
  });

  /* Review mode: ?review=1 outlines items that need the owner's confirmation */
  if (new URLSearchParams(location.search).get("review") === "1") {
    doc.querySelectorAll("[data-review]").forEach(function (el) {
      el.hidden = false; el.classList.add("review-flag");
      el.setAttribute("data-review-label", "REVIEW: " + el.getAttribute("data-review"));
    });
  }

  /* Mobile menu */
  var menuBtn = doc.querySelector(".menu-btn"), nav = $("nav");
  function closeNav() { nav.classList.remove("open"); menuBtn.setAttribute("aria-expanded", "false"); }
  menuBtn.addEventListener("click", function () { menuBtn.setAttribute("aria-expanded", String(nav.classList.toggle("open"))); });
  nav.addEventListener("click", function (e) { if (e.target.tagName === "A") closeNav(); });
  doc.addEventListener("keydown", function (e) { if (e.key === "Escape") closeNav(); });
  var header = doc.querySelector(".site-header");
  function onScroll() { header.classList.toggle("scrolled", window.scrollY > 8); }
  window.addEventListener("scroll", onScroll, { passive: true }); onScroll();

  /* CTA buttons pre-select the request type and product */
  var form = $("enquiry-form"), typeSel = $("f-type"), prodSel = $("f-product"), extra = $("quote-extra");
  function syncType() { extra.hidden = typeSel.value !== "quotation"; }
  typeSel.addEventListener("change", syncType); syncType();
  doc.querySelectorAll("[data-enquiry]").forEach(function (a) {
    a.addEventListener("click", function () {
      typeSel.value = a.getAttribute("data-enquiry");
      var p = a.getAttribute("data-product"); if (p) prodSel.value = p;
      syncType();
    });
  });

  /* Enquiry form */
  var msg = $("form-msg"), M = form.dataset, fallback = $("fallback");
  $("fallback-copy").addEventListener("click", function () {
    var t = $("fallback-text"), b = this;
    function done() { b.textContent = M.msgCopied; }
    t.select();
    if (navigator.clipboard) navigator.clipboard.writeText(t.value).then(done, function () {});
    else if (doc.execCommand("copy")) done();
  });
  function setMsg(text, kind) { msg.textContent = text; msg.className = "form-msg " + (kind || ""); }
  form.addEventListener("submit", function (e) {
    e.preventDefault();
    if (form.website.value) return; // spam trap
    var ok = true;
    form.querySelectorAll("[required]").forEach(function (f) {
      var bad = f.type === "checkbox" ? !f.checked : !f.value.trim();
      if (f.type === "email" && f.value && !/^\S+@\S+\.\S+$/.test(f.value)) bad = true;
      f.classList.toggle("invalid", bad); f.setAttribute("aria-invalid", String(bad)); if (bad) ok = false;
    });
    if (!ok) { setMsg(M.msgRequired, "err"); form.querySelector(".invalid").focus(); return; }
    fallback.hidden = true;

    var data = {}; new FormData(form).forEach(function (v, k) { if (k !== "website") data[k] = v; });
    if (extra.hidden) { delete data.volume; delete data.destination; }
    data.language = lang;
    var typeLabel = typeSel.options[typeSel.selectedIndex].text;
    var prodLabel = prodSel.value ? prodSel.options[prodSel.selectedIndex].text : "-";
    var subject = (get("form.subjectPrefix") || "") + " " + typeLabel + " — " + data.company;
    // The email to the owner is always in Vietnamese
    var body = [
      "Loại yêu cầu: " + typeLabel, "Sản phẩm: " + prodLabel, "",
      "Họ tên: " + data.name, "Doanh nghiệp: " + data.company, "Email: " + data.email, "Điện thoại: " + (data.phone || "-"),
      "Khối lượng dự kiến: " + (data.volume || "-"), "Nơi đến: " + (data.destination || "-"), "",
      "Nội dung:", data.message, "", "(Gửi từ trang " + (lang === "vi" ? "tiếng Việt" : "tiếng Anh") + ")"
    ].join("\n");

    var endpoint = get("form.endpoint");
    if (endpoint) {
      setMsg(M.msgSending); data._subject = subject;
      fetch(endpoint, { method: "POST", headers: { "Content-Type": "application/json", "Accept": "application/json" }, body: JSON.stringify(data) })
        .then(function (r) { if (!r.ok) throw new Error(r.status); setMsg(M.msgOk, "ok"); form.reset(); syncType(); })
        .catch(function () { setMsg(M.msgErr, "err"); });
    } else {
      // Many visitors have no mail app set up, so always offer the text to copy as well
      setMsg(M.msgMailto + " " + get("contact.email") + ".", "ok");
      $("fallback-text").value = subject + "\n\n" + body; fallback.hidden = false;
      location.href = "mailto:" + get("contact.email") + "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(body);
    }
  });

  /* Dialogs: privacy, quality records, document/photo viewer */
  function open(d) { if (d.showModal) d.showModal(); else d.setAttribute("open", ""); }
  doc.querySelectorAll("[data-open]").forEach(function (b) { b.addEventListener("click", function () { open($(b.getAttribute("data-open"))); }); });
  doc.querySelectorAll("dialog").forEach(function (d) { d.addEventListener("click", function (e) { if (e.target === d) d.close(); }); });
  var lb = $("lightbox");
  function view(src, cap) { $("lb-img").src = src; $("lb-img").alt = cap; $("lb-cap").textContent = cap; open(lb); }
  doc.querySelectorAll("[data-doc]").forEach(function (b) {
    b.addEventListener("click", function () { view(b.getAttribute("data-doc"), b.querySelector("span").textContent); });
  });
  doc.querySelectorAll("img[data-zoom]").forEach(function (im) {
    im.tabIndex = 0; im.setAttribute("role", "button");
    function go() { var fc = im.parentNode.querySelector("figcaption"); view(im.currentSrc || im.src, fc ? fc.textContent : im.alt); }
    im.addEventListener("click", go);
    im.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); go(); } });
  });

  $("year").textContent = new Date().getFullYear();
})();
