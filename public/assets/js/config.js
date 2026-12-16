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
    enterpriseNo: "0111026839",          // from the business registration certificate
    registeredYear: "2025",              // registered 16 Apr 2025
    country: "Vietnam"
  },

  contact: {
    // Confirmed by owner. A company-domain email (e.g. sales@yourdomain) would look more credible to importers than Gmail.
    email: "linhnhk514@gmail.com",
    phoneDisplay: "+84 983 050 104",
    phoneHref: "+84983050104",
    whatsapp: "",                         // e.g. "84983050104" (digits only). Leave empty to hide the button.
    city: "Hanoi, Vietnam",

    // The registered office on the certificate looks like a residential-style address
    // (floor / alley / lane). It is therefore HIDDEN by default.
    // [REVIEW] Set showStreetAddress to true only if it is a real, public business premises.
    showStreetAddress: false,
    streetAddressEn: "3rd Floor, No. 29C, Alley 58, Lane 23, Tran Binh Street, Mai Dich Ward, Cau Giay District, Hanoi, Vietnam",
    streetAddressVi: "Tầng 3, số 29C, ngõ 58, ngách 23, đường Trần Bình, phường Mai Dịch, quận Cầu Giấy, Hà Nội"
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
    showFoodSafetyCert: false,
    // Indicative export specification taken from the English quotation template (Jasmine 5 % broken).
    showJasmineSpec: true,
    // Event section (photo + video from 24 Nov 2026; event name/organiser not stated in the files).
    showEvents: true
  },

  // ---------------------------------------------------------------
  // B2C ONLINE ORDERS  (page: /shop/)
  // ---------------------------------------------------------------
  shop: {
    // [REVIEW] Where orders are delivered. Strongly recommended: create a free Formspree form
    // (formspree.io, free tier = 50 submissions / month) and paste its URL here.
    // While empty, the customer finishes the order by sending it to you via Zalo or email
    // (the order text is prepared for them) — you only receive it if they press send.
    orderEndpoint: "",

    // Zalo number for orders (digits only, Vietnamese format). Leave "" to hide the Zalo button.
    zalo: "0983050104",

    currency: "VND",

    // [REVIEW] Retail prices in VND, including VAT. NO prices were supplied for retail,
    // so they are null: the page then shows "price confirmed by phone" and still accepts orders.
    // Example: price: 45000
    products: [
      { id: "st25-1kg", nameVi: "Gạo thơm ST25 Lộc Khang — túi 1 kg", nameEn: "Lộc Khang ST25 fragrant rice — 1 kg bag",
        weightKg: 1, price: null, image: "/assets/img/pack-front.webp",
        imageIsIllustration: true,   // [REVIEW] pack photo shows the 5 kg bag; replace with a 1 kg photo
        maxQty: 50 },
      { id: "st25-5kg", nameVi: "Gạo thơm ST25 Lộc Khang — túi 5 kg", nameEn: "Lộc Khang ST25 fragrant rice — 5 kg bag",
        weightKg: 5, price: null, image: "/assets/img/pack-front.webp",
        imageIsIllustration: false,
        maxQty: 50 }
    ],

    // [REVIEW] Delivery wording. Fees and areas were not supplied, so the page says the fee
    // is confirmed when you call the customer back.
    deliveryAreaVi: "Giao hàng toàn quốc qua đơn vị vận chuyển; nội thành Hà Nội có thể giao nhanh hơn.",
    deliveryAreaEn: "Nationwide delivery by courier; inner Hanoi may be faster.",

    // Payment methods offered at checkout
    payment: {
      cod: true,              // cash on delivery
      bankTransfer: true      // shows bank details below after ordering, if filled in
    },
    // [REVIEW] Company bank account for transfers. Leave blank to say "we will send details when we call".
    bank: { bankName: "", accountName: "", accountNumber: "" }
  },

  // Set to true only after you have reviewed every [REVIEW] item.
  // While false the page carries <meta name="robots" content="noindex"> (injected by main.js)
  allowIndexing: false,

  // Public URL of this site once published (used for canonical / OG tags)
  siteUrl: "https://thienlockhang.pages.dev/"
};
