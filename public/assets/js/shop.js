/* Thiên Lộc Khang — B2C landing page (/shop/). Settings: config.js → shop. */
(function () {
  "use strict";
  var CFG = window.TLK_CONFIG || {}, SHOP = CFG.shop || {}, doc = document, root = doc.documentElement;
  var PRODUCTS = SHOP.products || [];

  /* English copy (Vietnamese is the source text in the HTML) */
  var EN = {
    cta: "Order", tag: "From the Mekong Delta", h1: "Lộc Khang <em>ST25</em> fragrant rice",
    sub: "Soft, fragrant, naturally sweet. From the Mekong Delta to your kitchen.", cta_now: "Order now",
    c1: "Variety named World's Best Rice 2019", c2: "Home delivery", c3: "Pay on delivery",
    w1t: "100% ST25 variety", w1p: "The rice variety named World's Best Rice in 2019.",
    w2t: "Long grain, soft rice", w2p: "Lightly fragrant, naturally sweet, stays soft when cool.",
    w3t: "Known origin", w3p: "Lab-tested by VNTEST, with a GS1 barcode you can look up.",
    n1: "Factory", n2: "Lab tests", n3: "Order", c4: "Lab-tested",
    fa_k: "Production facility", fa_t: "Modern milling among the rice fields",
    fa_s: "The rice is milled and packed at a partner mill in Tân Trụ, Long An (now part of Tây Ninh province). The mill's name and address are printed on every bag.",
    fg1: "The mill among the rice fields", fg2: "Optical colour sorter removes defective grains", fg3: "Bühler milling machine", fg4: "Whitening and polishing line", fg5: "Rice processing line",
    ff1: "Milled, whitened and polished on Bühler equipment", ff2: "SORTEX optical sorter for even, clean grains", ff3: "Packed in food-grade PE/PP/PA laminated bags",
    pr_k: "Documents & lab tests", pr_t: "Transparent, parameter by parameter",
    pr_s: "A sample of Lộc Khang ST25 was tested independently at the VNTEST Institute for Quality Testing and Inspection (report DV141810700/01, 23 May 2025).",
    lab_t: "Key lab results", ls1: "Whole grain", ls2: "Broken", ls3: "Moisture", ls4: "Protein / 100 g",
    nd1t: "Mycotoxins", nd1: "Aflatoxin B1, total aflatoxins, ochratoxin A: not detected",
    nd2t: "Pesticide residues", nd2: "2,4-D, acephate, carbofuran, fenthion, iprodione, methamidophos: not detected",
    nd3t: "Microbiology", nd3: "E. coli, Salmonella, coliforms, yeasts and moulds: not detected",
    nd4t: "Heavy metals", nd4: "Cadmium not detected; arsenic and lead: see measured values in the original report",
    lab_note: "See all 26 parameters in the original report. Results apply to the tested sample.",
    docs_t: "See the original documents", dc1: "VNTEST lab report – page 1", dc2: "VNTEST lab report – page 2", dc3: "GS1 barcode certificate", dc4: "Product self-declaration",
    docs_note: "Tap to enlarge. Personal addresses on the documents have been hidden.",
    vf_t: "Check it's genuine", vf_p: "Scan the QR code with your phone camera, or tap below, to open the product record on GS1 Vietnam (company prefix 8938562986, valid until 20 May 2028).", vf_btn: "Look up on GS1 Vietnam ↗",
    pf_t: "Product information", pt1: "Ingredient", pv1: "100% ST25 rice", pt2: "Moisture", pt3: "Broken grains", pt4: "Bag sizes", pv4: "1 kg, 5 kg",
    pt5: "Shelf life", pv5: "12 months from production date", pt6: "Storage", pv6: "Dry, cool, away from sunlight; in a container with a tight lid",
    pt7: "Responsible company", pv7: "Thiên Lộc Khang Production & Trading Co., Ltd (tax ID 0111026839)", pt8: "Product declaration", pv8: "No. 01/THIENLOCKHANG/2025",
    ev_k: "Fairs & events", ev_t: "Taste it in person", ev_p: "Thiên Lộc Khang brings ST25 to trade fairs and cooks it at the stand so visitors can taste it.",
    ot: "Order", os: "3 quick steps, under a minute.",
    s1: "Choose your bag", s2: "Delivery details", s3: "Payment",
    f_name: "Full name", f_phone: "Phone number", f_addr: "Delivery address", f_addr_ph: "House no., street, ward, province/city",
    f_note_t: "+ Add a note (optional)", f_note_ph: "Delivery time, call before arriving…",
    p_cod: "Cash on delivery", p_cod_d: "Pay the courier in cash", p_bank: "VietQR bank transfer", p_bank_d: "Scan with any banking app",
    t_label: "Subtotal", t_ship: "Delivery fee confirmed when we call", submit: "Place order",
    consent: "By ordering, you agree that we may use these details to contact you and deliver. <button type=\"button\" class=\"linkish\" id=\"privacy-open\">Privacy policy</button>",
    d_t: "Order placed!", d_code: "Order code", d_next: "We will call you to confirm your order and delivery fee before shipping.",
    d_manual: "<strong>Last step:</strong> send your order via Zalo or email so we receive it.",
    m_zalo: "Send via Zalo", m_mail: "Send via email", m_hint: "Your order is copied, just paste it into Zalo.", again: "Place another order",
    ft: "Questions", q1: "Where do you deliver, and what does it cost?", a1: "Nationwide by courier. We tell you the delivery fee when we call to confirm, before shipping.",
    q2: "Do I have to pay in advance?", a2: "No. Pay cash on delivery, or by VietQR bank transfer if you prefer.",
    q3: "How do I cook ST25?", a3: "Rinse gently and drain. Use about 1:1 water, roughly 1 cm above the rice. Keep the lid closed while cooking. Store dry, in a container with a tight lid.",
    q4: "Buying in bulk or for corporate Tết gifts?", a4: "Please send a request on our <a href=\"../#contact\">business page</a> for a quotation.",
    reg: "Tax ID", hq: "Hanoi, Vietnam", b2b: "For businesses", st_from: "ST25 fragrant rice",
    pv_t: "Privacy policy", pv_1: "We only use the name, phone number and address you give us to confirm, deliver and support your order. We share them with the courier only for delivery. We never sell your information.",
    pv_2: "You can ask us to view, correct or delete your information at any time using the phone or email at the bottom of the page.", close: "Close"
  };
  var DYN = {
    vi: { bag: "Túi", tbc: "Giá báo khi gọi", per: "/kg", from: "từ", tbc_total: "Báo khi gọi", err_bag: "Bạn chưa chọn túi gạo nào.", err_fields: "Vui lòng điền họ tên, số điện thoại và địa chỉ.",
      err_phone: "Số điện thoại chưa đúng, ví dụ 0983 050 104.", sending: "Đang gửi đơn…", err_send: "Mạng chậm, chưa gửi được. Bạn có thể gửi đơn qua Zalo bên dưới.",
      qr: "Quét mã để chuyển {amt}. Nội dung: {code}. Nên chuyển sau khi chúng tôi gọi xác nhận phí giao hàng.", qr_noamt: "Quét mã để chuyển khoản, nhập số tiền sau khi chúng tôi gọi xác nhận. Nội dung: {code}.",
      bank_tbc: "Chúng tôi sẽ gửi thông tin chuyển khoản khi gọi xác nhận đơn.", title: "Gạo thơm ST25 Lộc Khang — Đặt hàng giao tận nhà" },
    en: { bag: "Bag", tbc: "Price confirmed by phone", per: "/kg", from: "from", tbc_total: "Confirmed by phone", err_bag: "Please choose at least one bag.", err_fields: "Please enter your name, phone number and address.",
      err_phone: "Please check the phone number, e.g. 0983 050 104.", sending: "Sending your order…", err_send: "Connection problem, the order was not sent. You can send it via Zalo below.",
      qr: "Scan to transfer {amt}. Reference: {code}. Best transferred after we call to confirm the delivery fee.", qr_noamt: "Scan to transfer; enter the amount after we call to confirm. Reference: {code}.",
      bank_tbc: "We will send transfer details when we call to confirm your order.", title: "Lộc Khang ST25 fragrant rice — order for home delivery" }
  };
  function d(k) { return DYN[root.lang === "en" ? "en" : "vi"][k]; }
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

  /* Language (Vietnamese default) */
  var nodes = [].slice.call(doc.querySelectorAll("[data-i]")), ph = [].slice.call(doc.querySelectorAll("[data-i-ph]"));
  nodes.forEach(function (n) { n._vi = n.innerHTML; }); ph.forEach(function (n) { n._vi = n.getAttribute("placeholder"); });
  function setLang(l, persist) {
    l = l === "en" ? "en" : "vi"; root.lang = l;
    nodes.forEach(function (n) { var k = n.getAttribute("data-i"); n.innerHTML = l === "en" && EN[k] != null ? EN[k] : n._vi; });
    ph.forEach(function (n) { var k = n.getAttribute("data-i-ph"); n.setAttribute("placeholder", l === "en" && EN[k] ? EN[k] : n._vi); });
    doc.title = d("title");
    doc.querySelectorAll("[data-set-lang]").forEach(function (b) { b.setAttribute("aria-pressed", String(b.getAttribute("data-set-lang") === l)); });
    bindPrivacy(); heroPrices(); renderBags();
    if (persist) { try { localStorage.setItem("tlk-lang", l); } catch (e) {} }
  }
  doc.querySelectorAll("[data-set-lang]").forEach(function (b) { b.addEventListener("click", function () { setLang(b.getAttribute("data-set-lang"), true); }); });
  var stored = null; try { stored = localStorage.getItem("tlk-lang"); } catch (e) {}
  function bindPrivacy() {
    var b = $("privacy-open"); if (b) b.onclick = function () { var pv = $("privacy"); if (pv.showModal) pv.showModal(); else pv.setAttribute("open", ""); };
  }
  setLang(qs.get("lang") || stored || "vi", false);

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
      qty1: q1, qty5: q5, subtotal: subtotal(), payment: form.payment.value, source: source, lang: root.lang, website: ""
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
      .catch(function () { say(d("err_send"), true); showDone(o, text, false); })
      .then(function () { btn.disabled = false; });
  });

  function showDone(o, text, sent) {
    form.hidden = true; var box = $("done"); box.hidden = false;
    $("d-code").textContent = o.code;
    $("d-next").hidden = !sent;
    $("d-manual").hidden = sent;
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
