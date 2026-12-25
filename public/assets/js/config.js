/*
 * THIÊN LỘC KHANG — SITE CONFIGURATION
 * ---------------------------------------------------------------
 * Everything the owner may need to change lives here, so nothing has to be
 * edited inside index.html. Items marked  [REVIEW]  are NOT confirmed by the
 * supplied documents and must be checked/filled in before launch.
 * Open the site with  ?review=1  to see every flagged element outlined.
 */
window.TLK_CONFIG = {

  company: {
    nameVi: "Công ty TNHH Sản xuất và Thương mại Thiên Lộc Khang",
    nameEn: "THIEN LOC KHANG PRODUCTION AND TRADING CO., LTD",
    brand: "Thiên Lộc Khang",
    country: "Vietnam"
  },

  contact: {
    // Confirmed by owner. A company-domain email (e.g. sales@yourdomain) would look more credible to importers than Gmail.
    email: "linhnhk514@gmail.com",
    // One hotline for every page (company VI/EN and /shop/). Zalo uses the same number.
    phoneDisplay: "0862 598 768",        // shown on Vietnamese pages
    phoneDisplayEn: "+84 862 598 768",   // shown on the English page
    phoneHref: "+84862598768",
    zalo: "0862598768",
    whatsapp: "",                         // e.g. "84862598768" (digits only). Leave empty to hide the button.
    city: "Hanoi, Vietnam",

    // The registered office on the certificate looks like a residential-style address
    // (floor / alley / lane). It is therefore HIDDEN by default.
    // [REVIEW] Set showStreetAddress to true only if it is a real, public business premises.
    showStreetAddress: false,
    // The full address is deliberately NOT stored here: this file is public. Fill in only a business premises.
    streetAddressEn: "",
    streetAddressVi: ""
  },

  // SEASON SWITCH. At "start" the main page turns into the Tet page by itself (countdown reaches 00:00:00),
  // and at "end" visitors are sent back to the main page. "eve" is the countdown shown on the Tet page.
  // Times are Vietnam time (+07:00). Test any time with  /?dem=10  (pretends 10 seconds are left).
  season: {
    start: "2027-01-01T00:00:00+07:00",
    eve:   "2027-02-06T00:00:00+07:00",   // Giao thua, mung 1 Tet Dinh Mui
    end:   "2027-02-21T00:00:00+07:00"    // the day after Ram thang Gieng
  },

  // Enquiry form.
  // The site is static, so it needs a form-handling service to deliver enquiries to a CRM/inbox.
  // [REVIEW] Create a free endpoint (e.g. Formspree, Getform, Basin) and paste its URL below.
  // While empty, the form falls back to opening the visitor's email client (mailto) with the enquiry pre-filled.
  form: {
    endpoint: "",
    subjectPrefix: "[Website enquiry]"
  },

  // Content switches
  flags: {
    // Hide anything you have not yet verified. Default = shown, as the source documents support it.
    showLabResults: true,
    // Food-safety eligibility certificate quoted in the self-declaration (No. 129/2023/NNPTNT-LAN, issued 14 Jul 2023).
    // [REVIEW] Typically valid 3 years -> may have expired in Jul 2026. Hidden until you confirm it is current.
    showFoodSafetyCert: false
    // Note: only ST25 is documented (bag, lab report, self-declaration, GS1). The "Jasmine 5%" line in the
    // unfilled quotation template was removed from the site. Add a second product only with its own documents.
  },

  // ---------------------------------------------------------------
  // B2C ONLINE ORDERS  (page: /shop/)
  // ---------------------------------------------------------------
  shop: {
    // [REVIEW] Google Apps Script web-app URL (ends in /exec) — see apps-script/Code.gs.
    // Orders then go into the Google Sheet "Thiên Lộc Khang — Đơn hàng online" and you get an email.
    // While empty, the customer must send the order to you via Zalo or email themselves.
    orderEndpoint: "",

    // Hotline and Zalo for /shop/ — same as contact above.
    phoneDisplay: "0862 598 768",
    phoneHref: "+84862598768",
    zalo: "0862598768",

    currency: "VND",

    // Retail prices in VND, including VAT. Owner decision: prices stay hidden (null), so the page
    // shows "Giá báo khi gọi" and the price is given on the confirmation call.
    // To show prices later, set e.g. price: 45000 (VietQR then fills in the amount automatically).
    products: [
      { id: "st25-1kg", nameVi: "Gạo thơm ST25 Lộc Khang — túi 1 kg", nameEn: "Lộc Khang ST25 fragrant rice — 1 kg bag",
        weightKg: 1, price: null, image: "/assets/img/pack-cutout.webp",
        imageIsIllustration: true,   // [REVIEW] pack photo shows the 5 kg bag; replace with a 1 kg photo
        maxQty: 50 },
      { id: "st25-5kg", nameVi: "Gạo thơm ST25 Lộc Khang — túi 5 kg", nameEn: "Lộc Khang ST25 fragrant rice — 5 kg bag",
        weightKg: 5, price: null, image: "/assets/img/pack-cutout.webp",
        imageIsIllustration: false,
        maxQty: 50 }
    ],

    // [REVIEW] Delivery wording. Fees and areas were not supplied, so the page says the fee
    // is confirmed when you call the customer back.
    deliveryAreaVi: "Giao hàng toàn quốc qua đơn vị vận chuyển; nội thành Hà Nội có thể giao nhanh hơn.",
    deliveryAreaEn: "Nationwide delivery by courier; inner Hanoi may be faster.",

    // [REVIEW] Bank account for VietQR transfers. bankId = bank short name or BIN as listed on
    // vietqr.io (e.g. "vcb", "tcb", "mb", "acb", "bidv", "vietinbank"). While empty, bank-transfer
    // customers are told you will send details when you call.
    // Bank details were removed (Dec 2026) because this file is public. Fill them in only when
    // prices are shown and the QR is wanted, then set showQr: true.
    showQr: false,
    bank: { bankId: "", accountNumber: "", accountName: "", qrImage: "" }
  },

  // Set to true only after you have reviewed every [REVIEW] item.
  // While false the page carries <meta name="robots" content="noindex"> (injected by main.js)
  allowIndexing: false,

  // Public URL of this site once published (used for canonical / OG tags)
  siteUrl: "https://thienlockhang.pages.dev/"
};
