# Thiên Lộc Khang — corporate website

Static, bilingual (EN / VI) B2B website. No build step; works on GitHub Pages.
Hosted free on Cloudflare Pages (or Netlify) straight from this repo; no build step. Live address: https://thienlockhang.pages.dev/

```
index.html            page structure + English copy
assets/css/styles.css design system
assets/js/config.js   ★ owner settings: contact, form endpoint, feature flags, indexing
assets/js/i18n.js     Vietnamese copy (English lives in index.html)
assets/js/main.js     language switch, form, nav, review mode
assets/img, video     optimised from the supplied materials
```

Preview locally: `python3 -m http.server` in this folder.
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
11. **Event section** — photo/video are from 24 Nov 2026 with no event name/organiser; add it, and confirm the people shown agree to appear.
12. **No downloads** — the site offers "Contact us" only; the "Hồ sơ TLK" PDF contains personal ID numbers and must never be published.
13. **Vietnamese copy** and the **privacy notice** are drafts: please have a native sales lead and a lawyer proofread them.

## Deliberately not on the site
Prices, payment terms, quotation numbers, director/shareholder names and ID numbers, residential addresses, capital structure, customer names, and any claim of export history, certifications (BRC, ISO, HACCP, GlobalG.A.P., organic), capacity or testimonials — none are supported by the supplied files.
The company was registered in April 2025, so the site speaks of documentation and responsiveness rather than "years of experience".

## B2C order page — `/shop/`
Retail ordering for consumers (Vietnamese by default, EN toggle). Customers add 1 kg / 5 kg bags, enter a delivery address and choose COD or bank transfer. **No payment is taken online**; the team calls each customer to confirm price, delivery fee and time. All settings are in `public/assets/js/config.js → shop`.

How orders reach you:
- **Recommended:** set `shop.orderEndpoint` to a free Formspree form (formspree.io, 50 submissions/month free). Orders then arrive in your inbox with an order code (e.g. `TLK-261216-AB12`).
- **Until then:** the customer gets a confirmation screen with the order pre-written and must press **Send via Zalo** (opens chat with 0983 050 104; order copied to clipboard) or **Send via email**. If they don't send it, you never receive it. Set the endpoint before promoting the page.

Before promoting the shop:
1. **Prices** — none were supplied for retail, so `price: null` and the page says "price confirmed by phone". Enter VND prices (incl. VAT) to show prices and totals.
2. **1 kg photo** — the 1 kg card uses the 5 kg pack photo, marked "Illustration". Add a real 1 kg photo and set `imageIsIllustration: false`.
3. **Delivery areas / fees** — placeholder wording in `deliveryAreaVi/En`; confirm.
4. **Bank account** — fill `shop.bank` to show transfer details after ordering; otherwise the page says you'll send them by phone.
5. **Legal (Vietnam):** a website that takes orders must be **notified to the Ministry of Industry and Trade** (free, at online.gov.vn) and should then show the MOIT badge. E-commerce rules also expect the seller's full business address on the site, so revisit `showStreetAddress`. Customer data handling falls under **Decree 13/2023 on personal data protection** — have the privacy notice reviewed.

## Deploy (free) — Cloudflare Pages
Live: https://thienlockhang.pages.dev/ (project name `thienlockhang`, production branch `main`, no build command, output directory `public`). Every push to `main` redeploys.
A custom domain such as thienlockhang.vn is the only paid item (domain registration) and is optional.
