# Thiên Lộc Khang — corporate website

Static website hosted free on Cloudflare Pages straight from this repo. Live address: https://thienlockhang.pages.dev/

Each page is in ONE language, so Vietnamese and English never mix:

```
public/index.html        Company page, Vietnamese   (https://thienlockhang.pages.dev/)
public/en/index.html     Company page, English      (https://thienlockhang.pages.dev/en/)
public/shop/index.html   Retail order page, Vietnamese only (domestic COD / Zalo / VietQR)
tools/build_pages.py     ★ wording of both company pages (VI and EN lists) + shared layout
public/assets/js/config.js ★ owner settings: contact, form endpoint, feature flags, indexing
public/assets/css/styles.css  company page design      public/assets/css/shop.css  shop design
public/assets/js/main.js  company page behaviour       public/assets/js/shop.js    shop behaviour
```

**Changing company-page text:** edit the VI and/or EN list in `tools/build_pages.py`, run
`python3 tools/build_pages.py`, and commit. Run it after any CSS or JS change too: it refreshes the `?v=` tags that stop browsers from using old files. Do not edit `public/index.html` or `public/en/index.html` by hand
(they are regenerated).

Preview locally: `python3 -m http.server` inside `public/`.
**Review mode:** open `/?review=1` — every item that needs your confirmation is outlined in red with a note.

## Before launch (checklist)

1. **Indexing is OFF** (`noindex`). Set `allowIndexing: true` in `config.js` after review, and add the site to the sitemap if wanted.
2. **Enquiry form** — set `form.endpoint` (Formspree / Getform / Basin). Until then the form opens the visitor's email client.
3. **Contact details** — set to linhnhk514@gmail.com / +84 983 050 104 (confirmed). A company-domain email would look more credible; add WhatsApp in `config.js` if used.
4. **Address** — the registered office looks residential, so only "Hanoi, Vietnam" is shown. Switch on `showStreetAddress` only if it is a genuine business premises.
5. **Food-safety certificate** 129/2023/NNPTNT-LAN (14 Jul 2023) is hidden: such certificates are usually valid 3 years, so it may have expired. Confirm before enabling `showFoodSafetyCert`.
6. **Production partner** — copy says rice is milled at a *contracted partner facility in Long An*, as stated on the product declaration (manufacturer: V.S Thiên Lộc Phú Co., Ltd). Confirm the aerial/machinery photos show that facility, and decide whether to name it.
7. **ST25 name** — owner confirmed the ST25 name will be used. The "World's Best Rice 2019" line refers to the *variety*, not to a Thiên Lộc Khang award.
8. **Lab report** — the figures come from one 500 g sample (VNTEST, May 2025). Replace with a current report if you have one.
9. **Jasmine 5 % spec** — copied from the English quotation template; confirm it is an active offer. Price, payment terms, MOQ and Incoterm/port were deliberately **not** published.
10. **Tết gift sets** — the 1 kg pack is confirmed. The catalogue publisher is not named; ask them before listing as a partner.
11. **Event video** — now only on /shop/ (removed from the B2B page per the content review). Photo/video are from 24 Nov 2026 with no event name/organiser; add it, and confirm the people shown agree to appear.
12. **No downloads** — the site offers "Contact us" only; the "Hồ sơ TLK" PDF contains personal ID numbers and must never be published.
13. **Vietnamese copy** was rewritten after the content review (7-section structure, B2B tone). The privacy notice is final wording for the site, but a legal check against Decree 13/2023 is still recommended. Also confirm the 5% jasmine product (variety, specification, positioning against ST25).

## Deliberately not on the site
Prices, payment terms, quotation numbers, director/shareholder names and ID numbers, residential addresses, capital structure, customer names, and any claim of export history, certifications (BRC, ISO, HACCP, GlobalG.A.P., organic), capacity or testimonials — none are supported by the supplied files.
The company was registered in April 2025, so the site speaks of documentation and responsiveness rather than "years of experience".

## B2C landing page — `/shop/`
Single-product page for consumers (Vietnamese default, EN toggle), built around the journey in `docs/customer-journey.md`: hook → reasons → trust → 3-step order → confirmation. COD or **VietQR** bank transfer; nothing is charged online.

**Orders → Google Sheet + email (free):**
1. The sheet **"Thiên Lộc Khang — Đơn hàng online"** already exists in the owner's Google Drive (headers, status dropdown).
2. Open it → Extensions → Apps Script → paste `apps-script/Code.gs` → Deploy → New deployment → Web app (Execute as: Me, Access: Anyone) → copy the `/exec` URL.
3. Put that URL in `public/assets/js/config.js → shop.orderEndpoint`. Every order then becomes a row and an email to `linhnhk514@gmail.com`.
Until step 3, customers must send their order via Zalo/email from the confirmation screen.

Still to fill in `config.js → shop`:
1. **Prices** — hidden by owner decision; the page shows "Giá báo khi gọi" and VietQR codes carry no amount. Set `price` (VND incl. VAT) to show them later.
2. **Bank account** (`bank.bankId`, `accountNumber`, `accountName`) — enables the VietQR code.
3. **1 kg photo** — the 1 kg option uses the 5 kg bag image.
4. **Legal (Vietnam):** notify the Ministry of Industry and Trade at online.gov.vn (free) before promoting; show the full business address; personal data falls under Decree 13/2023.

## Deploy (free) — Cloudflare Pages
Live: https://thienlockhang.pages.dev/ (project name `thienlockhang`, production branch `main`, no build command, output directory `public`). Every push to `main` redeploys.
A custom domain such as thienlockhang.vn is the only paid item (domain registration) and is optional.
