# B2C customer journey — Gạo thơm ST25 Lộc Khang (/shop/)

**Who:** Vietnamese household buyers (mostly the person who cooks and shops for the family), 25–50, arriving **on a phone** from a Facebook/Zalo/TikTok post, an ad, or a friend's shared link. They already buy rice; the question is *why switch, is it real ST25, how much, and is it risky to order online?*

| Stage | What the buyer thinks | What the page does | Section |
|---|---|---|---|
| 1. Hook (0–3 s) | "What is this, and how much?" | Product name, one benefit line, bag photo, price chip, one CTA — all above the fold | Hero |
| 2. Reasons (3–10 s) | "Why this rice over mine?" | 3 one-line reasons: award-winning variety, taste/texture, verified origin | Why |
| 3. Trust (10–20 s) | "Is it real? Who makes it?" | Real photos: mill in the rice fields → optical sorting → the bag | Field to kitchen |
| 4. Decide & order (< 1 min) | "Let me just order quickly" | 3 numbered steps on one card: choose bag (5 kg pre-selected) → name / phone / one address field → COD or VietQR. Running subtotal | Order |
| 5. Reassure | "Did it work? What now?" | Order code, "we will call to confirm", VietQR with exact amount + code if paying by transfer | Confirmation |
| 6. Last doubts | Delivery fee? Pay first? How to cook? Bulk? | 4 short FAQs | FAQ |
| 7. After purchase | Call → delivery → reorder | Owner gets row in Google Sheet + email; status column tracks Mới → Đã gọi xác nhận → Đang giao → Hoàn tất | Google Sheet |

## Design decisions from the journey
- **Mobile first.** Sticky bottom bar with price + "Đặt hàng" appears after the hero, hides over the form.
- **Friction removed:** 3 required fields only (name, phone, address); note is optional and collapsed; 5 kg bag pre-selected; COD default (the dominant, lowest-risk choice for first-time buyers in Vietnam).
- **No account, no online card payment.** VietQR works with every Vietnamese banking app, is free, and needs no payment-gateway contract.
- **Copy cut to one line per idea.** Detailed specs, lab tables and company story stay on the B2B site.
- **Source tracking:** `utm_source` / `utm_campaign` (or the referring site) is saved with each order, so you can see which post or ad sells. Example link: `…/shop/?utm_source=facebook&utm_campaign=tet2027`.

## Not yet possible (and why)
- **Automatic payment confirmation** needs a bank-webhook service (e.g. SePay, Casso; free tiers exist) — check transfers manually for now.
- **Card / MoMo / VNPay checkout** requires a merchant contract and fees, so it is not included.
- **Instant delivery fee** needs a courier API (GHN, GHTK); the fee is confirmed on the call instead.
