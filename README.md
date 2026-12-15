# Thiên Lộc Khang — corporate website

Static, bilingual (EN / VI) B2B website. No build step; works on GitHub Pages.
Hosted free on Cloudflare Pages (or Netlify) straight from this repo; no build step. Planned address: https://thienlockhang.pages.dev/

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

## Deploy (free) — Cloudflare Pages
1. Sign in at dash.cloudflare.com → **Workers & Pages → Create → Pages → Connect to Git** → pick `mcchia/thien-loc-khang`.
2. Project name `thienlockhang` (gives `https://thienlockhang.pages.dev`). Production branch `main`. Framework preset **None**, build command empty, output directory `/`.
3. Save and Deploy. Every push to `main` redeploys automatically.
If the name is taken, choose another and update the `https://thienlockhang.pages.dev/` URLs in `index.html` and `assets/js/config.js`.
(Netlify works the same way: Add new site → Import from Git, no build command, publish directory `.`.)
A custom domain such as thienlockhang.vn is the only paid item (a domain registration); it is optional.
