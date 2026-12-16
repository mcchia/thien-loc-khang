/* Thiên Lộc Khang — B2C order page. Settings live in config.js → shop. */
(function () {
  "use strict";
  var CFG = window.TLK_CONFIG || {}, SHOP = CFG.shop || {}, doc = document, root = doc.documentElement;
  var PRODUCTS = SHOP.products || [];

  /* ---------- Vietnamese copy (English is in the HTML) ---------- */
  var VI = {
    skip: "Chuyển đến nội dung", brand_sub: "Cửa hàng online",
    nav_products: "Sản phẩm", nav_how: "Cách đặt hàng", nav_cooking: "Cách nấu", nav_b2b: "Dành cho doanh nghiệp",
    hero_title: "Gạo thơm ST25 Lộc Khang,<br><span>giao tận nhà.</span>",
    hero_lead: "Gạo thơm 100% ST25 từ Đồng bằng sông Cửu Long — giống gạo được vinh danh Gạo ngon nhất thế giới năm 2019. Hạt dài, cơm dẻo, thơm. Đặt hàng online, chúng tôi sẽ gọi điện xác nhận.",
    hero_cta: "Đặt hàng ngay", hero_cta2: "Cách đặt hàng",
    b1: "100% ST25", b2: "Kiểm nghiệm VNTEST", b3: "Mã vạch GS1 xác thực", b4: "Thanh toán khi nhận hàng",
    prod_title: "Chọn sản phẩm", prod_lead: "Thêm sản phẩm vào đơn hàng, sau đó điền thông tin giao hàng bên dưới.",
    price_note: "Giá bán lẻ được xác nhận khi chúng tôi gọi cho bạn. Website không thu tiền trực tuyến.",
    co_title: "Thông tin của bạn", co_contact: "Liên hệ", co_delivery: "Địa chỉ giao hàng", co_payment: "Thanh toán",
    f_name: "Họ và tên *", f_phone: "Số điện thoại *", f_email: "Email (không bắt buộc)",
    f_province: "Tỉnh / thành phố *", f_ward: "Phường / xã *", f_street: "Số nhà, tên đường *",
    f_note: "Ghi chú giao hàng (không bắt buộc)", f_note_ph: "Thời gian nhận hàng, điểm mốc…",
    pay_cod: "Thanh toán khi nhận hàng (COD)", pay_cod_d: "Trả tiền mặt cho nhân viên giao hàng khi nhận gạo.",
    pay_bank: "Chuyển khoản ngân hàng", pay_bank_d: "Chúng tôi gửi thông tin tài khoản khi xác nhận đơn hàng.",
    f_consent: "Tôi đồng ý để Thiên Lộc Khang sử dụng họ tên, số điện thoại và địa chỉ của tôi để xử lý và giao đơn hàng này. *",
    sum_title: "Đơn hàng của bạn", sum_empty: "Giỏ hàng trống. Hãy thêm sản phẩm ở trên.",
    sum_sub: "Tạm tính", sum_ship: "Phí giao hàng", sum_ship_v: "Xác nhận qua điện thoại", sum_total: "Tổng (chưa gồm phí giao hàng)",
    place: "Đặt hàng", sum_note: "Website không thu tiền trực tuyến. Chúng tôi gọi điện xác nhận đơn hàng, phí và thời gian giao hàng trước khi gửi hàng.",
    how_title: "Cách đặt hàng",
    h1_t: "Đặt hàng", h1_p: "Chọn sản phẩm và nhập địa chỉ giao hàng.",
    h2_t: "Gọi xác nhận", h2_p: "Chúng tôi xác nhận giá, phí và thời gian giao hàng qua điện thoại hoặc Zalo.",
    h3_t: "Giao hàng", h3_p: "Gạo được giao tận nhà qua đơn vị vận chuyển.",
    h4_t: "Thanh toán", h4_p: "Trả tiền mặt khi nhận hàng hoặc chuyển khoản.",
    ck_title: "Cách nấu &amp; bảo quản gạo ST25", ck_lead: "Theo hướng dẫn in trên bao gạo.",
    ck1: "Lấy lượng gạo vừa đủ, vo nhẹ trong nước sạch và để ráo nước trước khi cho vào nồi.",
    ck2: "Đổ nước theo tỉ lệ khoảng 1 : 1 (1 gạo thì 1 nước), nước ngập mặt gạo khoảng 1 cm. Có thể điều chỉnh tùy khẩu vị.",
    ck3: "Nấu chín cơm, không mở nắp nồi để kiểm tra hay đảo cơm để giữ hương thơm và vị ngon.",
    ck4: "Dùng cơm khi còn nóng sẽ ngon hơn.",
    st_title: "Bảo quản", st1: "Nên dùng thùng gỗ hoặc thùng nhựa có nắp đậy kín.", st2: "Để nơi khô ráo, thoáng mát, tránh ánh nắng trực tiếp.", st3: "Dùng tốt nhất trong 12 tháng kể từ ngày sản xuất in trên bao.",
    st_link: "Xem kết quả kiểm nghiệm &amp; xác thực GS1 →",
    faq_title: "Câu hỏi thường gặp", q1: "Giao hàng ở đâu?",
    q2: "Khi nào tôi thanh toán?", a2: "Website không thu tiền. Bạn thanh toán tiền mặt khi nhận hàng, hoặc chuyển khoản sau khi chúng tôi gọi xác nhận đơn.",
    q3: "Tôi có thể mua số lượng lớn hoặc làm quà tặng doanh nghiệp không?", a3: "Có. Với nhu cầu bán sỉ, bếp ăn hoặc quà Tết doanh nghiệp, vui lòng dùng <a href=\"../#contact\">biểu mẫu yêu cầu dành cho doanh nghiệp</a> để nhận báo giá.",
    q4: "Tôi có thể thay đổi hoặc hủy đơn không?", a4: "Có, hãy báo khi chúng tôi gọi xác nhận, hoặc liên hệ qua điện thoại/Zalo trước khi hàng được gửi đi.",
    legal_vi: "Công ty TNHH Sản xuất và Thương mại Thiên Lộc Khang", reg: "Mã số doanh nghiệp", hq: "Hà Nội, Việt Nam",
    rights: "Bảo lưu mọi quyền.", privacy: "Thông báo quyền riêng tư", close: "Đóng",
    done_title: "Cảm ơn bạn đã đặt hàng", done_code: "Mã đơn hàng",
    done_sent: "Chúng tôi đã nhận đơn hàng và sẽ gọi vào số điện thoại bạn cung cấp để xác nhận giá, phí và thời gian giao hàng.",
    done_manual: "<strong>Còn một bước nữa:</strong> hãy gửi đơn hàng cho chúng tôi để chúng tôi nhận được. Chọn Zalo hoặc email bên dưới — thông tin đơn đã được điền sẵn.",
    send_zalo: "Gửi qua Zalo", send_email: "Gửi qua email", zalo_hint: "Với Zalo, đơn hàng đã được sao chép — hãy dán vào khung chat và bấm gửi.",
    bank_title: "Thông tin chuyển khoản", bank_note: "Vui lòng chờ cuộc gọi xác nhận trước khi chuyển khoản, và ghi mã đơn hàng ở nội dung chuyển khoản.",
    pv_t: "Thông báo quyền riêng tư",
    pv_1: "Chúng tôi chỉ thu thập thông tin bạn nhập khi đặt hàng (họ tên, số điện thoại, email nếu có, địa chỉ và ghi chú) và chỉ dùng để xác nhận, giao hàng và hỗ trợ đơn hàng. Họ tên, số điện thoại và địa chỉ được chia sẻ với đơn vị vận chuyển chỉ để giao hàng.",
    pv_2: "Chúng tôi không bán thông tin của bạn. Bạn có thể yêu cầu truy cập, chỉnh sửa hoặc xóa thông tin bất kỳ lúc nào qua thông tin liên hệ trên trang này.",
    // dynamic
    add: "Thêm vào đơn", in_cart: "Đã thêm", size: "Túi", per_kg: "/kg", tbc: "Giá xác nhận khi gọi điện", illus: "Ảnh minh họa",
    remove: "Xóa", tbc_short: "Xác nhận khi gọi", err_cart: "Vui lòng thêm ít nhất một sản phẩm vào đơn hàng.",
    err_fields: "Vui lòng điền đầy đủ các trường bắt buộc (*) và đồng ý với điều khoản.", err_phone: "Số điện thoại chưa đúng. Ví dụ: 0983 050 104.",
    sending: "Đang gửi đơn hàng…", err_send: "Chưa gửi được đơn hàng. Bạn có thể gửi qua Zalo hoặc email.",
    bank_name: "Ngân hàng", bank_acc_name: "Chủ tài khoản", bank_acc_no: "Số tài khoản", bank_tbc: "Chúng tôi sẽ gửi thông tin tài khoản khi gọi xác nhận đơn hàng.",
    title: "Đặt mua gạo thơm ST25 Lộc Khang online — Thiên Lộc Khang"
  };
  var EN_DYN = {
    add: "Add to order", in_cart: "Added", size: "Bag", per_kg: "/kg", tbc: "Price confirmed by phone", illus: "Illustration",
    remove: "Remove", tbc_short: "Confirmed by phone", err_cart: "Please add at least one bag to your order.",
    err_fields: "Please complete the required fields (*) and tick the consent box.", err_phone: "Please check the phone number, e.g. 0983 050 104.",
    sending: "Sending your order…", err_send: "Your order could not be sent. You can send it via Zalo or email instead.",
    bank_name: "Bank", bank_acc_name: "Account name", bank_acc_no: "Account number", bank_tbc: "We will send the account details when we call to confirm your order."
  };

  function get(path) { return path.split(".").reduce(function (o, k) { return o && o[k]; }, CFG); }
  function t(k) { return root.lang === "vi" ? (VI[k] != null ? VI[k] : EN_DYN[k]) : (EN_DYN[k] != null ? EN_DYN[k] : k); }
  var fmt = new Intl.NumberFormat("vi-VN");
  function money(n) { return fmt.format(n) + " ₫"; }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }

  /* ---------- Config-driven bits ---------- */
  doc.querySelectorAll("[data-cfg-text]").forEach(function (el) { var v = get(el.getAttribute("data-cfg-text")); if (v) el.textContent = v; });
  doc.querySelectorAll("[data-cfg-href]").forEach(function (el) {
    el.setAttribute("href", el.getAttribute("data-cfg-href").replace(/\{([^}]+)\}/g, function (_, p) { return get(p) || ""; }));
  });
  if (CFG.allowIndexing) { var rb = doc.querySelector('meta[name="robots"]'); if (rb) rb.remove(); }
  var zaloUrl = SHOP.zalo ? "https://zalo.me/" + String(SHOP.zalo).replace(/\D/g, "") : "";
  if (zaloUrl) { var fz = doc.getElementById("foot-zalo"); fz.href = zaloUrl; fz.hidden = false; }
  var pay = SHOP.payment || { cod: true, bankTransfer: true };
  doc.querySelectorAll("[data-pay]").forEach(function (el) { if (pay[el.getAttribute("data-pay")] === false) el.remove(); });
  var firstPay = doc.querySelector("#pay-options input"); if (firstPay) firstPay.checked = true;

  /* ---------- Cart state ---------- */
  var cart = {};
  try { cart = JSON.parse(localStorage.getItem("tlk-cart") || "{}") || {}; } catch (e) { cart = {}; }
  PRODUCTS.forEach(function (p) { if (cart[p.id] == null) cart[p.id] = 0; });
  Object.keys(cart).forEach(function (id) { if (!PRODUCTS.some(function (p) { return p.id === id; })) delete cart[id]; });
  function save() { try { localStorage.setItem("tlk-cart", JSON.stringify(cart)); } catch (e) {} }
  function pname(p) { return root.lang === "vi" ? p.nameVi : p.nameEn; }
  function hasPrice(p) { return typeof p.price === "number" && p.price > 0; }
  function itemCount() { return PRODUCTS.reduce(function (n, p) { return n + (cart[p.id] || 0); }, 0); }

  /* ---------- Render products ---------- */
  var grid = doc.getElementById("product-grid");
  function renderProducts() {
    grid.innerHTML = PRODUCTS.map(function (p) {
      var q = cart[p.id] || 0, max = p.maxQty || 99;
      var price = hasPrice(p)
        ? '<p class="pcard-price">' + money(p.price) + '</p><p class="pcard-unit">' + money(Math.round(p.price / p.weightKg)) + t("per_kg") + "</p>"
        : '<p class="pcard-price tbc">' + t("tbc") + "</p>";
      return '<article class="pcard' + (q ? " in-cart" : "") + '" data-id="' + esc(p.id) + '">' +
        '<div class="pcard-media"><img src="' + esc(p.image) + '" alt="' + esc(pname(p)) + '" loading="lazy" width="769" height="1280">' +
        (p.imageIsIllustration ? "<small>" + t("illus") + "</small>" : "") + "</div>" +
        '<div class="pcard-body"><span class="pcard-size">' + t("size") + " " + p.weightKg + " kg</span>" +
        "<h3>" + esc(pname(p)) + "</h3>" + price +
        '<div class="pcard-actions"><div class="qty" role="group" aria-label="' + esc(pname(p)) + '">' +
        '<button type="button" data-step="-1" aria-label="−"' + (q ? "" : " disabled") + ">−</button>" +
        "<output aria-live=\"polite\">" + q + "</output>" +
        '<button type="button" data-step="1" aria-label="+"' + (q >= max ? " disabled" : "") + ">+</button></div>" +
        (q ? '<span class="added">✓ ' + t("in_cart") + "</span>" : "") + "</div></div></article>";
    }).join("");
    doc.getElementById("price-note").hidden = PRODUCTS.every(hasPrice);
  }
  grid.addEventListener("click", function (e) {
    var b = e.target.closest("[data-step]"); if (!b) return;
    var id = b.closest(".pcard").getAttribute("data-id");
    var p = PRODUCTS.filter(function (x) { return x.id === id; })[0];
    cart[id] = Math.max(0, Math.min(p.maxQty || 99, (cart[id] || 0) + Number(b.getAttribute("data-step"))));
    save(); renderAll();
    var again = grid.querySelector('[data-id="' + id + '"] [data-step="' + b.getAttribute("data-step") + '"]');
    if (again && !again.disabled) again.focus();
    var cc = doc.getElementById("cart-count"); cc.classList.remove("bump"); void cc.offsetWidth; cc.classList.add("bump");
  });

  /* ---------- Summary ---------- */
  var lines = doc.getElementById("sum-lines");
  function totals() {
    var sub = 0, allPriced = true;
    PRODUCTS.forEach(function (p) { var q = cart[p.id] || 0; if (!q) return; if (hasPrice(p)) sub += q * p.price; else allPriced = false; });
    return { sub: sub, allPriced: allPriced };
  }
  function renderSummary() {
    var any = itemCount() > 0;
    lines.innerHTML = PRODUCTS.filter(function (p) { return cart[p.id]; }).map(function (p) {
      var q = cart[p.id];
      return '<div class="sum-line"><span>' + q + " × " + esc(pname(p)) + "</span><span>" + (hasPrice(p) ? money(q * p.price) : "—") + "</span>" +
        '<button type="button" class="rm" data-rm="' + esc(p.id) + '">' + t("remove") + "</button></div>";
    }).join("");
    doc.getElementById("sum-empty").hidden = any;
    var tt = totals();
    doc.getElementById("sum-subtotal").textContent = !any ? "—" : tt.allPriced ? money(tt.sub) : t("tbc_short");
    doc.getElementById("sum-total").textContent = !any ? "—" : tt.allPriced ? money(tt.sub) : t("tbc_short");
    doc.getElementById("cart-count").textContent = itemCount();
  }
  lines.addEventListener("click", function (e) {
    var b = e.target.closest("[data-rm]"); if (!b) return; cart[b.getAttribute("data-rm")] = 0; save(); renderAll();
  });
  function renderAll() { renderProducts(); renderSummary(); }

  /* ---------- Language ---------- */
  var nodes = [].slice.call(doc.querySelectorAll("[data-i]")), ph = [].slice.call(doc.querySelectorAll("[data-i-ph]"));
  nodes.forEach(function (n) { n._en = n.innerHTML; }); ph.forEach(function (n) { n._en = n.getAttribute("placeholder"); });
  var enTitle = doc.title;
  function setLang(lang, persist) {
    if (lang !== "en") lang = "vi";
    root.lang = lang; root.setAttribute("data-lang", lang);
    nodes.forEach(function (n) { var k = n.getAttribute("data-i"); n.innerHTML = lang === "vi" && VI[k] != null ? VI[k] : n._en; });
    ph.forEach(function (n) { var k = n.getAttribute("data-i-ph"); n.setAttribute("placeholder", lang === "vi" && VI[k] ? VI[k] : n._en); });
    doc.title = lang === "vi" ? VI.title : enTitle;
    doc.querySelectorAll("[data-set-lang]").forEach(function (b) { b.setAttribute("aria-pressed", String(b.getAttribute("data-set-lang") === lang)); });
    var area = lang === "vi" ? SHOP.deliveryAreaVi : SHOP.deliveryAreaEn;
    doc.getElementById("delivery-area").textContent = area || "";
    doc.getElementById("faq-area").textContent = (area || "") + " " + (lang === "vi" ? "Phí giao hàng được xác nhận khi chúng tôi gọi cho bạn." : "The delivery fee is confirmed when we call you.");
    renderAll();
    if (persist) { try { localStorage.setItem("tlk-lang", lang); } catch (e) {} }
  }
  doc.querySelectorAll("[data-set-lang]").forEach(function (b) { b.addEventListener("click", function () { setLang(b.getAttribute("data-set-lang"), true); }); });
  var qs = new URLSearchParams(location.search), stored = null;
  try { stored = localStorage.getItem("tlk-lang"); } catch (e) {}
  setLang(qs.get("lang") || stored || "vi", false); // B2C default: Vietnamese

  /* ---------- Place order ---------- */
  var form = doc.getElementById("order-form"), msg = doc.getElementById("order-msg"), btn = doc.getElementById("place-order");
  function setMsg(s, k) { msg.textContent = s; msg.className = "form-msg " + (k || ""); }
  function orderCode() {
    var d = new Date(), p = function (n) { return String(n).padStart(2, "0"); };
    return "TLK-" + String(d.getFullYear()).slice(2) + p(d.getMonth() + 1) + p(d.getDate()) + "-" + Math.random().toString(36).slice(2, 6).toUpperCase();
  }
  function orderText(o) { // always Vietnamese: it is read by the sales team
    var L = ["ĐƠN HÀNG " + o.code, ""];
    o.items.forEach(function (i) { L.push("- " + i.qty + " × " + i.name + (i.price ? " (" + money(i.price) + "/túi)" : "")); });
    L.push("Tạm tính: " + (o.allPriced ? money(o.subtotal) : "xác nhận khi gọi") + " — phí giao hàng xác nhận khi gọi", "");
    L.push("Khách hàng: " + o.name, "Điện thoại: " + o.phone);
    if (o.email) L.push("Email: " + o.email);
    L.push("Địa chỉ: " + o.street + ", " + o.ward + ", " + o.province);
    if (o.note) L.push("Ghi chú: " + o.note);
    L.push("Thanh toán: " + (o.payment === "bank" ? "Chuyển khoản" : "COD (tiền mặt khi nhận hàng)"));
    return L.join("\n");
  }

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    if (form.website.value) return; // honeypot
    if (!itemCount()) { setMsg(t("err_cart"), "err"); doc.getElementById("products").scrollIntoView({ behavior: "smooth" }); return; }
    var ok = true;
    [].forEach.call(form.querySelectorAll("[required]"), function (f) {
      var bad = f.type === "checkbox" ? !f.checked : !f.value.trim(); f.classList.toggle("invalid", bad); if (bad) ok = false;
    });
    if (!ok) { setMsg(t("err_fields"), "err"); return; }
    var phone = form.phone.value.replace(/[\s.\-()]/g, "");
    if (!/^(\+?84|0)\d{9,10}$/.test(phone)) { form.phone.classList.add("invalid"); setMsg(t("err_phone"), "err"); form.phone.focus(); return; }
    if (form.email.value && !/^\S+@\S+\.\S+$/.test(form.email.value)) { form.email.classList.add("invalid"); setMsg(t("err_fields"), "err"); return; }

    var tt = totals();
    var o = {
      code: orderCode(), createdAt: new Date().toISOString(), language: root.lang,
      items: PRODUCTS.filter(function (p) { return cart[p.id]; }).map(function (p) { return { id: p.id, name: p.nameVi, qty: cart[p.id], price: hasPrice(p) ? p.price : null }; }),
      subtotal: tt.sub, allPriced: tt.allPriced,
      name: form.name.value.trim(), phone: phone, email: form.email.value.trim(),
      province: form.province.value.trim(), ward: form.ward.value.trim(), street: form.street.value.trim(), note: form.note.value.trim(),
      payment: (form.querySelector("input[name=payment]:checked") || {}).value || "cod"
    };
    var text = orderText(o);

    if (SHOP.orderEndpoint) {
      btn.disabled = true; setMsg(t("sending"));
      fetch(SHOP.orderEndpoint, {
        method: "POST", headers: { "Content-Type": "application/json", "Accept": "application/json" },
        body: JSON.stringify(Object.assign({ _subject: "Đơn hàng " + o.code + " — " + o.name, order_text: text }, o, { items: text.split("\n").filter(function (l) { return l.indexOf("- ") === 0; }).join("; ") }))
      }).then(function (r) {
        if (!r.ok) throw new Error(r.status);
        showDone(o, text, true); clearOrder();
      }).catch(function () {
        setMsg(t("err_send"), "err"); showDone(o, text, false);
      }).then(function () { btn.disabled = false; });
    } else {
      showDone(o, text, false);
    }
  });

  function clearOrder() {
    PRODUCTS.forEach(function (p) { cart[p.id] = 0; }); save(); renderAll();
    var keep = form.querySelector("input[name=payment]:checked"); form.reset(); if (keep) keep.checked = true; setMsg("");
  }

  var done = doc.getElementById("done");
  function showDone(o, text, sent) {
    if (sent || !SHOP.orderEndpoint) setMsg("");
    doc.getElementById("done-code").textContent = o.code;
    doc.getElementById("done-sent").hidden = !sent;
    doc.getElementById("done-manual").hidden = sent;
    doc.getElementById("done-text").textContent = text;
    var za = doc.getElementById("send-zalo");
    if (zaloUrl) {
      za.hidden = false; za.href = zaloUrl; doc.getElementById("zalo-hint").hidden = false;
      za.onclick = function () { if (navigator.clipboard) navigator.clipboard.writeText(text).catch(function () {}); if (!sent) done._manualSent = true; };
    } else { za.hidden = true; doc.getElementById("zalo-hint").hidden = true; }
    var em = doc.getElementById("send-email");
    em.href = "mailto:" + get("contact.email") + "?subject=" + encodeURIComponent("Đơn hàng " + o.code + " — " + o.name) + "&body=" + encodeURIComponent(text);
    em.onclick = function () { done._manualSent = true; };
    var bank = SHOP.bank || {}, bankBox = doc.getElementById("done-bank"), dl = doc.getElementById("bank-dl");
    bankBox.hidden = o.payment !== "bank";
    if (bank.accountNumber) {
      dl.innerHTML = "<dt>" + t("bank_name") + "</dt><dd>" + esc(bank.bankName) + "</dd><dt>" + t("bank_acc_name") + "</dt><dd>" + esc(bank.accountName) +
        "</dd><dt>" + t("bank_acc_no") + "</dt><dd>" + esc(bank.accountNumber) + "</dd><dt>Nội dung / Reference</dt><dd>" + esc(o.code) + "</dd>";
    } else { dl.innerHTML = "<dd style='grid-column:1/-1;font-weight:400'>" + t("bank_tbc") + "</dd>"; }
    done._manualSent = false; done._pending = !sent;
    if (done.showModal) done.showModal(); else done.setAttribute("open", "");
  }
  done.addEventListener("close", function () { if (done._pending && done._manualSent) clearOrder(); });

  /* ---------- Nav, privacy, misc ---------- */
  var menuBtn = doc.querySelector(".menu-btn"), nav = doc.getElementById("nav");
  menuBtn.addEventListener("click", function () { var o = nav.classList.toggle("open"); menuBtn.setAttribute("aria-expanded", String(o)); });
  nav.addEventListener("click", function (e) { if (e.target.tagName === "A") { nav.classList.remove("open"); menuBtn.setAttribute("aria-expanded", "false"); } });
  var pv = doc.getElementById("privacy");
  doc.getElementById("privacy-open").addEventListener("click", function () { if (pv.showModal) pv.showModal(); else pv.setAttribute("open", ""); });
  doc.getElementById("year").textContent = new Date().getFullYear();
})();
