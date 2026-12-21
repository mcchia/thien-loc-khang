/* Thiên Lộc Khang — B2C landing page (/shop/). Settings: config.js → shop. */
(function () {
  "use strict";
  var CFG = window.TLK_CONFIG || {}, SHOP = CFG.shop || {}, doc = document, root = doc.documentElement;
  var PRODUCTS = SHOP.products || [];

  var DYN = {
    vi: { bag: "Túi", tbc: "Giá báo khi gọi", per: "/kg", from: "từ", tbc_total: "Báo khi gọi", err_bag: "Bạn chưa chọn túi gạo nào.", err_fields: "Vui lòng điền họ tên, số điện thoại và địa chỉ.",
      err_phone: "Số điện thoại chưa đúng, ví dụ 0983 050 104.", sending: "Đang gửi đơn…", err_send: "Mạng chậm, đơn chưa gửi được.",
      ok_title: "Đặt hàng thành công!", manual_title: "Còn một bước: gửi đơn cho chúng tôi", manual_why: "Đơn chưa được gửi.", manual_how: "Bấm một trong hai nút dưới đây để chúng tôi nhận được đơn.",
      qr: "Quét mã để chuyển {amt}. Nội dung: {code}. Nên chuyển sau khi chúng tôi gọi xác nhận phí giao hàng.", qr_noamt: "Quét mã để chuyển khoản, nhập số tiền sau khi chúng tôi gọi xác nhận. Nội dung: {code}.",
      bank_tbc: "Chúng tôi sẽ gửi thông tin chuyển khoản khi gọi xác nhận đơn.", title: "Gạo thơm ST25 Lộc Khang — Đặt hàng giao tận nhà" }
  };
  function d(k) { return DYN.vi[k]; }
  function get(p) { return p.split(".").reduce(function (o, k) { return o && o[k]; }, CFG); }
  var fmt = new Intl.NumberFormat("vi-VN");
  function money(n) { return fmt.format(n) + "₫"; }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function priced(p) { return typeof p.price === "number" && p.price > 0; }
  function $(id) { return doc.getElementById(id); }

  /* Config-driven contact bits */
  doc.querySelectorAll("[data-cfg-text]").forEach(function (el) { var v = get(el.getAttribute("data-cfg-text")); if (v) el.textContent = v; });
  doc.querySelectorAll("[data-cfg-href]").forEach(function (el) { el.href = el.getAttribute("data-cfg-href").replace(/\{([^}]+)\}/g, function (_, p) { return get(p) || ""; }); });
  if (CFG.allowIndexing) { var rb = doc.querySelector('meta[name="robots"]'); if (rb) rb.remove(); }
  var zalo = SHOP.zalo ? "https://zalo.me/" + String(SHOP.zalo).replace(/\D/g, "") : "";
  if (zalo) { $("foot-zalo").href = zalo; $("foot-zalo").hidden = false; }

  /* Where did the visitor come from? (utm_source or referrer) → saved with the order */
  var qs = new URLSearchParams(location.search);
  var source = [qs.get("utm_source"), qs.get("utm_campaign")].filter(Boolean).join(" / ") ||
    (doc.referrer && doc.referrer.indexOf(location.host) === -1 ? new URL(doc.referrer).hostname : "") || "direct";

  /* Cart: quantity per bag */
  var qty = {};
  PRODUCTS.forEach(function (p, i) { qty[p.id] = i === PRODUCTS.length - 1 ? 1 : 0; }); // pre-select 1 × largest bag

  function heroPrices() {
    if (!PRODUCTS.some(priced)) {
      $("hero-prices").innerHTML = '<span class="pchip"><small>' + d("bag") + " " + PRODUCTS.map(function (p) { return p.weightKg + " kg"; }).join(" · ") + "</small><b>" + d("tbc") + "</b></span>";
      $("sticky-price").textContent = d("tbc"); return;
    }
    $("hero-prices").innerHTML = PRODUCTS.map(function (p) {
      return '<span class="pchip"><small>' + d("bag") + " " + p.weightKg + " kg</small><b>" + (priced(p) ? money(p.price) : d("tbc")) + "</b></span>";
    }).join("");
    var cheapest = PRODUCTS.filter(priced).sort(function (a, b) { return a.price - b.price; })[0];
    $("sticky-price").textContent = cheapest ? d("from") + " " + money(cheapest.price) : d("tbc");
  }
  function renderBags() {
    $("bags").innerHTML = PRODUCTS.map(function (p) {
      var q = qty[p.id] || 0;
      return '<div class="bag' + (q ? " on" : "") + '" data-id="' + esc(p.id) + '">' +
        '<img src="' + esc(p.image) + '" alt="" width="692" height="1101">' +
        '<div class="bag-info"><b>' + d("bag") + " " + p.weightKg + ' kg</b><span class="bag-price">' +
        (priced(p) ? money(p.price) + ' <small>(' + money(Math.round(p.price / p.weightKg)) + d("per") + ")</small>" : d("tbc")) + "</span></div>" +
        '<div class="stepper"><button type="button" data-step="-1" aria-label="−"' + (q ? "" : " disabled") + ">−</button>" +
        "<output>" + q + '</output><button type="button" data-step="1" aria-label="+"' + (q >= (p.maxQty || 50) ? " disabled" : "") + ">+</button></div></div>";
    }).join("");
    renderTotal();
  }
  function count() { return PRODUCTS.reduce(function (n, p) { return n + (qty[p.id] || 0); }, 0); }
  function subtotal() {
    var s = 0, ok = true;
    PRODUCTS.forEach(function (p) { if (!qty[p.id]) return; if (priced(p)) s += qty[p.id] * p.price; else ok = false; });
    return ok ? s : null;
  }
  function renderTotal() {
    var s = subtotal(); $("total").textContent = !count() ? "—" : s != null ? money(s) : d("tbc_total");
  }
  $("bags").addEventListener("click", function (e) {
    var b = e.target.closest("[data-step]"); if (!b) return;
    var id = b.closest(".bag").getAttribute("data-id"), p = PRODUCTS.filter(function (x) { return x.id === id; })[0];
    qty[id] = Math.max(0, Math.min(p.maxQty || 50, (qty[id] || 0) + Number(b.getAttribute("data-step"))));
    renderBags();
    var again = $("bags").querySelector('[data-id="' + id + '"] [data-step="' + b.getAttribute("data-step") + '"]');
    if (again && !again.disabled) again.focus();
  });
  // tapping the bag card itself adds one
  $("bags").addEventListener("click", function (e) {
    if (e.target.closest(".stepper")) return;
    var card = e.target.closest(".bag"); if (!card) return;
    var id = card.getAttribute("data-id"); if (!qty[id]) { qty[id] = 1; renderBags(); }
  });

  /* Page is Vietnamese-only (domestic retail: COD, Zalo, VietQR) */
  doc.title = d("title");
  var pvBtn = $("privacy-open");
  if (pvBtn) pvBtn.onclick = function () { var pv = $("privacy"); if (pv.showModal) pv.showModal(); else pv.setAttribute("open", ""); };
  heroPrices(); renderBags();

  /* Submit */
  var form = $("order-form"), msg = $("msg"), btn = $("submit");
  function say(t, bad) { msg.textContent = t; msg.className = "msg" + (bad ? " bad" : ""); }
  function code() {
    var t = new Date(), z = function (n) { return String(n).padStart(2, "0"); };
    return "TLK" + String(t.getFullYear()).slice(2) + z(t.getMonth() + 1) + z(t.getDate()) + "-" + Math.random().toString(36).slice(2, 6).toUpperCase();
  }
  form.addEventListener("submit", function (e) {
    e.preventDefault();
    if (form.website.value) return;
    if (!count()) { say(d("err_bag"), true); $("bags").scrollIntoView({ behavior: "smooth", block: "center" }); return; }
    var bad = false;
    ["name", "phone", "address"].forEach(function (n) { var f = form[n], b = !f.value.trim(); f.classList.toggle("invalid", b); if (b) bad = true; });
    if (bad) { say(d("err_fields"), true); return; }
    var phone = form.phone.value.replace(/[\s.\-()]/g, "");
    if (!/^(\+?84|0)\d{9,10}$/.test(phone)) { form.phone.classList.add("invalid"); form.phone.focus(); say(d("err_phone"), true); return; }

    var q1 = 0, q5 = 0;
    PRODUCTS.forEach(function (p) { if (p.weightKg === 1) q1 += qty[p.id] || 0; else if (p.weightKg === 5) q5 += qty[p.id] || 0; });
    var o = {
      code: code(), name: form.name.value.trim(), phone: phone, address: form.address.value.trim(), note: form.note.value.trim(),
      qty1: q1, qty5: q5, subtotal: subtotal(), payment: form.payment.value, source: source, lang: "vi", website: ""
    };
    var text = ["ĐƠN HÀNG " + o.code, "Túi 1 kg: " + q1 + " | Túi 5 kg: " + q5,
      "Tạm tính: " + (o.subtotal != null ? money(o.subtotal) : "báo khi gọi"), "Khách: " + o.name + " — " + o.phone,
      "Địa chỉ: " + o.address, o.note ? "Ghi chú: " + o.note : "", "Thanh toán: " + (o.payment === "bank" ? "Chuyển khoản" : "COD")].filter(Boolean).join("\n");

    if (!SHOP.orderEndpoint) { showDone(o, text, false); return; }
    btn.disabled = true; say(d("sending"));
    // text/plain avoids a CORS preflight, which Google Apps Script does not answer
    fetch(SHOP.orderEndpoint, { method: "POST", body: JSON.stringify(o) })
      .then(function (r) { return r.json(); })
      .then(function (res) { if (!res.ok) throw new Error(res.error); showDone(o, text, true); })
      .catch(function () { showDone(o, text, false, d("err_send")); })
      .then(function () { btn.disabled = false; });
  });

  function showDone(o, text, sent, why) {
    form.hidden = true; var box = $("done"); box.hidden = false;
    $("d-code").textContent = o.code;
    $("d-next").hidden = !sent;
    $("d-manual").hidden = sent;
    // Never claim success unless the order really reached us
    $("d-title").textContent = sent ? d("ok_title") : d("manual_title");
    box.classList.toggle("pending", !sent);
    box.querySelector(".done-ico use").setAttribute("href", sent ? "#i-check" : "#i-send");
    if (!sent) {
      $("d-why").innerHTML = "<strong>" + esc(why || d("manual_why")) + "</strong> " + esc(d("manual_how"));
      $("d-text").value = text;
    }
    if (!sent) {
      var z = $("m-zalo"); z.hidden = !zalo; z.href = zalo;
      z.onclick = function () { if (navigator.clipboard) navigator.clipboard.writeText(text).catch(function () {}); };
      $("m-mail").href = "mailto:" + get("contact.email") + "?subject=" + encodeURIComponent("Đơn hàng " + o.code) + "&body=" + encodeURIComponent(text);
    }
    var bank = SHOP.bank || {}, qr = $("d-qr");
    qr.hidden = o.payment !== "bank";
    if (o.payment === "bank") {
      if (bank.bankId && bank.accountNumber) {
        var url = "https://img.vietqr.io/image/" + encodeURIComponent(bank.bankId) + "-" + encodeURIComponent(bank.accountNumber) + "-compact2.png?addInfo=" +
          encodeURIComponent(o.code) + "&accountName=" + encodeURIComponent(bank.accountName || "") + (o.subtotal ? "&amount=" + o.subtotal : "");
        $("d-qr-img").src = url; $("d-qr-img").hidden = false;
        $("d-qr-text").textContent = (o.subtotal ? d("qr") : d("qr_noamt")).replace("{amt}", o.subtotal ? money(o.subtotal) : "").replace("{code}", o.code);
      } else { $("d-qr-img").hidden = true; $("d-qr-text").textContent = d("bank_tbc"); }
    }
    box.focus(); box.scrollIntoView({ behavior: "smooth", block: "start" });
    if (sent) { form.reset(); PRODUCTS.forEach(function (p) { qty[p.id] = 0; }); }
    say("");
    if (window.gtag) window.gtag("event", "purchase", { transaction_id: o.code });
  }
  $("again").addEventListener("click", function () {
    $("done").hidden = true; form.hidden = false; if (!count()) { qty[PRODUCTS[PRODUCTS.length - 1].id] = 1; } renderBags();
    $("order").scrollIntoView({ behavior: "smooth" });
  });

  /* Lightbox for documents and factory photos */
  var lb = $("lightbox");
  function openLb(src, cap) { $("lb-img").src = src; $("lb-img").alt = cap; $("lb-cap").textContent = cap; if (lb.showModal) lb.showModal(); else lb.setAttribute("open", ""); }
  doc.querySelectorAll("[data-doc]").forEach(function (b) {
    b.addEventListener("click", function () { openLb(b.getAttribute("data-doc"), b.querySelector("span").textContent); });
  });
  doc.querySelectorAll("img[data-zoom]").forEach(function (im) {
    im.tabIndex = 0; im.setAttribute("role", "button");
    function go() { var f = im.closest("figure"); openLb(im.currentSrc || im.src, f && f.querySelector("figcaption") ? f.querySelector("figcaption").textContent : im.alt); }
    im.addEventListener("click", go); im.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); go(); } });
  });
  lb.addEventListener("click", function (e) { if (e.target === lb) lb.close(); });

  /* Sticky mobile bar: show after the hero, hide over the order form */
  var sticky = $("sticky"), hero = doc.querySelector(".hero"), order = $("order");
  if ("IntersectionObserver" in window) {
    var seen = { hero: true, order: false };
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { seen[e.target === hero ? "hero" : "order"] = e.isIntersecting; });
      var show = !seen.hero && !seen.order; sticky.classList.toggle("show", show); sticky.setAttribute("aria-hidden", String(!show));
    });
    io.observe(hero); io.observe(order);
  }
})();
