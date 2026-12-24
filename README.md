# Thiên Lộc Khang — corporate website

Static website hosted free on Cloudflare Pages straight from this repo. Live address: https://thienlockhang.pages.dev/

Each page is in ONE language, so Vietnamese and English never mix:

```
public/index.html        Company page, Vietnamese   (https://thienlockhang.pages.dev/)
public/tet/index.html    Tết 2027 gift page, Vietnamese (https://thienlockhang.pages.dev/tet/)
public/en/index.html     Company page, English      (https://thienlockhang.pages.dev/en/)
public/shop/index.html   Retail order page, Vietnamese only (domestic COD / Zalo / VietQR)
tools/build_pages.py     ★ wording and layout of the English company page
tools/qc_copy.py         copy check (no English in VI, no banned/unverifiable claims, VN number format)
docs/COPY_REVIEW.md      all page text in one table, ready to paste into ChatGPT or give to an editor
public/assets/js/config.js ★ owner settings: contact, form endpoint, feature flags, indexing
public/assets/css/styles.css  company page design      public/assets/css/shop.css  shop design
public/assets/js/main.js  company page behaviour       public/assets/js/shop.js    shop behaviour
```

**Changing text:** edit `public/index.html` and `public/tet/index.html` directly (shared design in `public/assets/lp/`). For English, edit the EN list in `tools/build_pages.py`.
Then run `python3 tools/build_pages.py`, which rebuilds the English page and stamps asset versions on every page.

Preview locally: `python3 -m http.server` inside `public/`.
**Review mode:** open `/?review=1` — every item that needs your confirmation is outlined in red with a note.

## Before launch (checklist)

1. **Indexing is OFF** (`noindex`). Set `allowIndexing: true` in `config.js` after review, and add the site to the sitemap if wanted.
2. **Enquiry form** — set `form.endpoint` (Formspree / Getform / Basin). Until then the form opens the visitor's email client.
3. **Contact details** — set to linhnhk514@gmail.com / +84 983 050 104 (confirmed). A company-domain email would look more credible; add WhatsApp in `config.js` if used.
4. **Company details** — the company pages show only the company name: no tax code, address or founding year (owner decision). The registered address is deliberately not stored in `config.js` (the file is public). The /shop/ page also shows no tax code (owner decision, Dec 2026). Note: Decree 52/2013 asks selling websites to identify the seller; add it back if required when notifying online.gov.vn.
5. **Food-safety certificate** 129/2023/NNPTNT-LAN (14 Jul 2023) is hidden: such certificates are usually valid 3 years, so it may have expired. Confirm before enabling `showFoodSafetyCert`.
6. **Production partner** — copy says rice is milled at a *contracted partner facility in Long An*, as stated on the product declaration (manufacturer: V.S Thiên Lộc Phú Co., Ltd). Confirm the aerial/machinery photos show that facility, and decide whether to name it.
7. **ST25 name** — "100% ST25" rests on the self-declaration; keep purchase records as proof. The 2019 award claim was removed from every page (Dec 2026): it belongs to the breeder, not to this company.
8. **Lab report** — VNTEST forbids quoting parts of the report without its consent, so pages show the original document only, with no figures.
9. **One product only** — every document (bag, lab report, self-declaration, GS1) covers *Gạo thơm ST25 Lộc Khang*. The "Jasmine 5 %" line existed only in an unfilled quotation template, so it was removed. Add another product only with its own documents.
10. **Tết gift sets** — the 1 kg pack is confirmed. The catalogue publisher is not named; ask them before listing as a partner.
11. **Trade-fair photos** — removed from the company pages at the owner's request (people appear in them; use only with their consent).
12. **No downloads** — the site offers "Contact us" only; the "Hồ sơ TLK" PDF contains personal ID numbers and must never be published.
13. **Vietnamese copy** was rewritten after the content review (8 sections: hero, product, about, mill, lab tests and food safety, supply solutions, process + FAQ, contact). The privacy notice is final wording for the site, but a legal check against Decree 13/2023 is still recommended.

## Deliberately not on the site
Prices, payment terms, quotation numbers, director/shareholder names and ID numbers, residential addresses, capital structure, customer names, and any claim of export history, certifications (BRC, ISO, HACCP, GlobalG.A.P., organic), capacity or testimonials — none are supported by the supplied files.
The company was registered in April 2025, so the site speaks of documentation and responsiveness rather than "years of experience".

## B2C landing page — `/shop/`
Single-product page for consumers (Vietnamese only), built around the journey in `docs/customer-journey.md`: hook → reasons → trust → 3-step order → confirmation. COD or **VietQR** bank transfer; nothing is charged online.

**Orders → Google Sheet + email (free):**
1. The sheet **"Thiên Lộc Khang — Đơn hàng online"** already exists in the owner's Google Drive (headers, status dropdown).
2. Open it → Extensions → Apps Script → paste `apps-script/Code.gs` → Deploy → New deployment → Web app (Execute as: Me, Access: Anyone) → copy the `/exec` URL.
3. Put that URL in `public/assets/js/config.js → shop.orderEndpoint`. Every order then becomes a row and an email to `linhnhk514@gmail.com`.
4. **WhatsApp alert (free, optional):** get a CallMeBot apikey for WhatsApp 0983 050 104 (steps at the top of `apps-script/Code.gs`), save it as Script property `CALLMEBOT_APIKEY`, run `testWhatsApp` once.
Until step 3, customers must send their order via Zalo/email from the confirmation screen.

Still to fill in `config.js → shop`:
1. **Prices** — hidden by owner decision; the page shows "Giá báo khi gọi" and VietQR codes carry no amount. Set `price` (VND incl. VAT) to show them later.
2. **Bank account** — removed from the public files (Dec 2026); the QR is OFF (`shop.showQr: false`). Fill in `shop.bank` only when prices are shown.
   **Shop hotline / Zalo:** 0862 598 768 (`shop.phoneDisplay`, `shop.zalo`); the company pages keep 0983 050 104.
3. **1 kg photo** — the 1 kg option uses the 5 kg bag image.
4. **Legal (Vietnam):** notify the Ministry of Industry and Trade at online.gov.vn (free) before promoting; show the full business address; personal data falls under Decree 13/2023.

## Deploy (free) — Cloudflare Pages
Live: https://thienlockhang.pages.dev/ (project name `thienlockhang`, production branch `main`, no build command, output directory `public`). Every push to `main` redeploys.
A custom domain such as thienlockhang.vn is the only paid item (domain registration) and is optional.
