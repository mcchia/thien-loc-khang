"""Dựng trang chính (public/index.html) và trang Tết (public/tet/index.html).
Sửa chữ ở đây rồi chạy: python3 tools/build_lp.py && python3 tools/build_pages.py"""
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent / "public"
SITE = "https://thienlockhang.pages.dev/"

def page(cls, r, title, desc, url, og, color, nav, cta, body, extra=""):
    return f'''<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex, nofollow"><!-- tự gỡ khi allowIndexing = true trong config.js -->
<meta name="theme-color" content="{color}">
<link rel="canonical" href="{url}">
<link rel="icon" type="image/png" href="{r}assets/img/favicon.png">
<meta property="og:type" content="website"><meta property="og:locale" content="vi_VN">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}assets/lp/{og}">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="{r}assets/lp/fonts/cormorant-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}assets/lp/lp.css">
{extra}</head>
<body class="{cls}">
<a class="skip" href="#main">Chuyển đến nội dung</a>
<header class="hd"><div class="w"><a class="logo" href="#main"><img src="{r}assets/img/emblem.png" alt="" width="259" height="177"><span>Thiên Lộc Khang<small>Gạo thơm ST25</small></span></a>
<nav aria-label="Điều hướng chính">{nav}</nav>{cta}</div></header>
<main id="main">
{body}
</main>
<dialog id="view"><p></p><button type="button" aria-label="Đóng">×</button></dialog>
<script src="{r}assets/js/config.js"></script>
<script src="{r}assets/lp/lp.js"></script>
</body>
</html>
'''

def docs(r):
    g = f"{r}assets/img/docs/"
    return f"""<ul class="docs">
<li><div><h3>Phiếu kiểm nghiệm VNTEST</h3><p>26 chỉ tiêu, số DV141810700/01, ngày 23/05/2025.</p></div><button class="lnk" type="button" data-t="Phiếu kiểm nghiệm VNTEST" data-doc="{g}doc-lab-report-1.webp {g}doc-lab-report-2.webp">Xem phiếu</button></li>
<li><div><h3>Bản tự công bố sản phẩm</h3><p>Do doanh nghiệp lập theo quy định, số 01/THIENLOCKHANG/2025.</p></div><button class="lnk" type="button" data-t="Bản tự công bố sản phẩm" data-doc="{g}doc-self-declaration.webp">Xem bản công bố</button></li>
<li><div><h3>Mã GS1 08938562986017</h3><p>Tra hồ sơ sản phẩm trên hệ thống GS1 Việt Nam.</p></div><a class="lnk" href="https://verify.gs1.gov.vn/01/08938562986017" target="_blank" rel="noopener">Tra mã</a></li>
</ul>"""

PRIV = """<details class="privacy"><summary>Khi gửi, bạn đồng ý để Lộc Khang liên hệ về yêu cầu này. Xem chính sách quyền riêng tư</summary><p>Thông tin chỉ được dùng để xác nhận, giao hàng và trao đổi về yêu cầu của bạn. Đơn vị vận chuyển chỉ nhận phần cần cho việc giao hàng. Thiên Lộc Khang không bán thông tin này. Để xem, sửa hoặc xóa thông tin, hãy liên hệ qua số điện thoại hoặc email trên trang.</p></details>"""
HP = '<input class="hp" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">'

def order(h2, lead, tag, opts, qty_ph, by=""):
    """Khu đặt hàng chung: thẻ Gia đình và thẻ Doanh nghiệp đổi ngay tại chỗ, không chuyển trang."""
    o = "".join(f'<option value="{v}">{t}</option>' for v, t in opts)
    return f"""<section class="order" id="order"><div class="w"><div class="say"><h2>{h2}</h2><p>{lead}</p>
<ul><li><span>Điện thoại, Zalo</span><a href="tel:+84862598768">0862 598 768</a></li><li><span>Email</span><a href="mailto:linhnhk514@gmail.com">linhnhk514@gmail.com</a></li></ul></div>
<div class="card" id="card"><div class="tabs" role="tablist" aria-label="Bạn mua cho ai"><button type="button" role="tab" id="t-home" data-tab="home" aria-controls="p-home" aria-selected="true">Gia đình</button><button type="button" role="tab" id="t-biz" data-tab="biz" aria-controls="p-biz" aria-selected="false" tabindex="-1">Doanh nghiệp</button></div>
<form id="p-home" role="tabpanel" aria-labelledby="t-home" data-title="{tag} Đơn gia đình" novalidate>
<div class="bags" id="bags-home"></div>
<div class="two"><label>Họ và tên<input name="name" autocomplete="name" required></label><label>Số điện thoại<input name="phone" type="tel" inputmode="tel" autocomplete="tel" required></label></div>
<label>Địa chỉ nhận hàng<input name="address" autocomplete="street-address" placeholder="Số nhà, đường, phường, tỉnh" required></label>
<fieldset><legend>Thanh toán</legend><div class="seg"><label><input type="radio" name="payment" value="cod" checked><span>Khi nhận hàng</span></label><label><input type="radio" name="payment" value="bank"><span>Chuyển khoản</span></label></div></fieldset>
<label>Ghi chú <em>(nếu có)</em><input name="note" placeholder="Giờ nhận hàng, người nhận thay"></label>{HP}
<p class="sum" id="sum" aria-live="polite"></p>
<button class="btn" type="submit">Gửi đơn đặt gạo</button><p class="msg" role="status"></p>{PRIV}</form>
<form id="p-biz" role="tabpanel" aria-labelledby="t-biz" data-title="{tag} Yêu cầu doanh nghiệp" novalidate>
<label>Bạn cần<select name="need" id="need" data-l="Nhu cầu">{o}</select></label>
<div class="two"><label>Họ và tên<input name="name" data-l="Họ tên" autocomplete="name" required></label><label>Điện thoại hoặc Zalo<input name="phone" data-l="Điện thoại/Zalo" type="tel" inputmode="tel" autocomplete="tel" required></label></div>
<div class="two"><label>Doanh nghiệp <em>(nếu có)</em><input name="company" data-l="Doanh nghiệp" autocomplete="organization"></label><label>Nơi giao hàng <em>(nếu có)</em><input name="place" data-l="Nơi giao hàng"></label></div>
<label>Số lượng dự kiến <em>(nếu có)</em><input name="qty" id="qty" data-l="Số lượng" placeholder="{qty_ph}"></label>{by}
<label>Ghi chú <em>(nếu có)</em><textarea name="notes" data-l="Ghi chú" rows="2"></textarea></label>{HP}
<button class="btn" type="submit">Gửi yêu cầu</button><p class="msg" role="status"></p>{PRIV}</form>
<div class="sent" id="sent" hidden tabindex="-1"><h3></h3><p id="sent-p"></p><img id="sent-qr" alt="Mã VietQR để chuyển khoản" width="240" height="240" hidden><pre id="sent-t"></pre>
<div class="row" id="sent-b"><a class="btn" id="to-zalo" target="_blank" rel="noopener">Sao chép và mở Zalo</a><a class="btn line" id="to-mail">Gửi qua email</a></div><p id="copied" role="status"></p>
<button class="lnk" type="button" id="back">Sửa lại thông tin</button></div></div></div></section>"""

SPEC = """<dl class="spec"><div><dt>Thành phần</dt><dd>100% gạo ST25</dd></div><div><dt>Quy cách</dt><dd>Túi 1 kg, túi 5 kg</dd></div><div><dt>Độ ẩm</dt><dd>Tối đa 14,5%</dd></div><div><dt>Tỷ lệ tấm</dt><dd>Tối đa 5%</dd></div><div><dt>Hạn sử dụng</dt><dd>12 tháng kể từ ngày sản xuất</dd></div><div><dt>Bảo quản</dt><dd>Nơi khô ráo, có nắp đậy kín</dd></div></dl>"""

def faq(h2, groups):
    g = "".join("<div>" + (f"<h3>{t}</h3>" if t else "") + "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in items) + "</div>" for t, items in groups)
    return f'<section class="sec faq" id="faq"><div class="w"><h2>{h2}</h2><div class="{"cols" if len(groups) > 1 else "one"}">{g}</div></div></section>'

def hero(i, c, h1, p, b1, b2):
    return f"""<section class="hero"><img class="wall" src="{i}tuong-{c}.webp" alt="" width="1920" height="1080" fetchpriority="high"><img class="table" src="{i}ban-{c}.webp" alt="" width="1920" height="260">
<img class="pack" src="{i}nhom.webp" alt="Túi gạo thơm ST25 Lộc Khang 5 kg bên bát cơm trắng" width="1500" height="1275" fetchpriority="high">
<div class="w"><div class="copy"><h1>{h1}</h1><p>{p}</p><div class="row">{b1}{b2}</div></div></div></section>"""

def foot(links):
    return f"""</main>
<footer><div class="w"><p><b>Công ty TNHH Sản xuất và Thương mại Thiên Lộc Khang</b><br>Ảnh cơm và mâm cỗ là ảnh chụp thật, dùng để minh họa.</p><nav aria-label="Trang khác">{links}</nav></div></footer>
<div class="bar"><a class="btn line" href="tel:+84862598768">Gọi điện</a><a class="btn" href="#order" data-tab="home">Đặt gạo</a></div>"""

I = "assets/lp/img/"
A = hero(I, "xanh", "Gạo ST25 Lộc&nbsp;Khang <i>cho&nbsp;mỗi&nbsp;bữa&nbsp;cơm</i>", "Hạt dài, cơm dẻo, thơm nhẹ. Túi 1 kg và 5 kg cho bữa ăn gia đình và cho nhu cầu của doanh nghiệp.",
    '<a class="btn" href="#order" data-tab="home">Đặt gạo cho gia đình</a>', '<a class="btn line" href="#order" data-tab="biz" data-need="quotation">Báo giá cho doanh nghiệp</a>') + f"""

<section class="prod" id="product"><img src="{I}xoi.webp" alt="Cơm trắng vừa chín đang được xới ra đĩa, khói bốc lên" width="1340" height="894" loading="lazy"><div class="t"><h2>Hạt dài, cơm&nbsp;dẻo, thơm&nbsp;nhẹ</h2>{SPEC}<p class="fine">Thông số theo công bố trên bao bì.</p></div></section>

<section class="sec" id="origin"><div class="w"><div class="top"><h2>Rõ nơi xay xát, đủ giấy tờ để&nbsp;xem</h2><p class="lead">Gạo được xay xát tại nhà máy đối tác ở Long An, nay thuộc tỉnh Tây Ninh, trên dây chuyền Bühler. Máy quang học SORTEX loại hạt lỗi và hạt khác màu trước khi đóng túi.</p></div>
<div class="media"><figure><img src="{I}nhamay.webp" alt="Nhà máy đối tác giữa đồng lúa, nhìn từ trên cao" loading="lazy"><figcaption>Nhà máy đối tác giữa đồng lúa</figcaption></figure><figure><img src="{I}sortex.webp" alt="Máy phân loại quang học SORTEX" loading="lazy"><figcaption>Máy phân loại quang học SORTEX</figcaption></figure><figure><video controls playsinline preload="none" poster="assets/img/event-poster.jpg" aria-label="Gian hàng Thiên Lộc Khang tại hội chợ"><source src="assets/video/event.mp4" type="video/mp4"></video><figcaption>Gian hàng Thiên Lộc Khang tại hội chợ</figcaption></figure></div>
{docs("")}<p class="fine">Kết quả kiểm nghiệm có giá trị với mẫu gửi thử. Địa chỉ trên giấy tờ đã được che.</p></div></section>

""" + order("Đặt gạo Lộc&nbsp;Khang", "Chọn thẻ Gia đình để đặt túi lẻ, hoặc thẻ Doanh nghiệp để nhận mẫu nấu thử và báo giá.", "[Website]",
    [("quotation", "Báo giá"), ("samples", "Mẫu nấu thử"), ("partnership", "Hợp tác phân phối"), ("other", "Việc khác")], "Ví dụ: 100 túi 5 kg") + "\n\n" + faq("Trước khi đặt gạo", [
    ("Mua cho gia đình", [("Giá gạo và phí giao hàng là bao nhiêu?", "Lộc Khang báo giá gạo và phí giao khi gọi xác nhận đơn. Bạn đồng ý rồi hàng mới được gửi đi."), ("Tôi có phải trả tiền trước không?", "Không bắt buộc. Bạn có thể trả tiền khi nhận hàng, hoặc chuyển khoản sau khi đơn được xác nhận."), ("Nấu gạo ST25 thế nào cho ngon?", "Vo nhẹ rồi để ráo. Cho nước theo tỷ lệ khoảng 1:1, ngập mặt gạo chừng 1 cm, và giữ kín nắp trong lúc nấu.")]),
    ("Mua cho doanh nghiệp", [("Doanh nghiệp có được nấu thử trước không?", "Có. Chọn “Mẫu nấu thử” trong thẻ Doanh nghiệp để bếp của bạn tự đánh giá trước khi đặt hàng."), ("Đặt tối thiểu bao nhiêu?", "Tùy quy cách và nơi giao. Số lượng tối thiểu, giá và lịch giao được ghi rõ trong báo giá bằng văn bản."), ("Có đóng gói theo quy cách riêng không?", "Có thể đóng khối lượng khác theo đơn hàng. Nhãn riêng được trao đổi theo từng trường hợp.")])])

T = "../assets/lp/img/"
B = hero(T, "do", "Tết&nbsp;bắt&nbsp;đầu <i>từ&nbsp;bữa&nbsp;cơm</i>", "Gửi tặng gạo ST25 Lộc Khang thay lời chúc một năm mới đủ đầy, ấm áp bên gia đình.",
    '<a class="btn" href="#plan">Tính số túi quà</a>', '<a class="btn line" href="#order" data-tab="home">Đặt gạo cho gia đình</a>') + f"""

<section class="sec" id="plan"><div class="w calc"><div><h2>Tết này cần bao nhiêu túi&nbsp;gạo?</h2><form id="calc">
<label for="people">Số người nhận quà<input id="people" name="people" type="number" min="1" max="100000" step="1" inputmode="numeric" value="50"></label>
<div class="two"><fieldset><legend>Loại túi</legend><div class="seg"><label><input type="radio" name="size" value="1"><span>1 kg</span></label><label><input type="radio" name="size" value="5" checked><span>5 kg</span></label></div></fieldset>
<label for="per">Mỗi người<select id="per" name="per"><option value="1">1 túi</option><option value="2">2 túi</option><option value="3">3 túi</option><option value="4">4 túi</option></select></label></div></form></div>
<div class="out"><div aria-live="polite"><strong id="bags"></strong><p id="kg"></p></div><a class="btn" id="use" href="#order" data-tab="biz" data-need="staff">Nhận báo giá cho số lượng này</a></div></div></section>

<section class="prod" id="why"><img src="{T}mamtet.webp" alt="Mâm cỗ Việt với thịt gà, rau sống và bát cơm trắng" width="900" height="894" loading="lazy"><div class="t"><h2>Món quà cho những bữa cơm sum&nbsp;họp</h2><p class="lead">Gạo là món quà gần gũi, có mặt trong bữa cơm ngày Tết và cả những ngày sau Tết. Tên Lộc Khang gợi lộc và an khang, vốn đã là lời chúc đầu năm.</p>
<dl class="spec"><div><dt>Quà cho nhân viên</dt><dd>Túi 5 kg, đủ cho nhiều bữa cơm nhà</dd></div><div><dt>Quà kèm cho đối tác</dt><dd>Túi 1 kg, gọn và dễ mang theo</dd></div><div><dt>Hạn sử dụng</dt><dd>12 tháng kể từ ngày sản xuất</dd></div></dl><p class="fine">Hiện dùng bao bì thường ngày, chưa có hộp quà riêng cho Tết.</p></div></section>

<section class="sec" id="when"><div class="w"><div class="top"><h2>Chuẩn bị sớm, trao quà đúng&nbsp;dịp</h2><p class="lead">Lịch gợi ý, tính lùi từ ngày ông Công ông Táo. Ngày giao chính thức được ghi trong báo giá.</p></div>
<ol class="when"><li data-from="2026-12-24" data-to="2027-01-07"><time>Đến 7/1</time><h3>Lên danh sách, nấu thử</h3><p>Đếm số người nhận, chọn túi và xin mẫu.</p></li><li data-from="2027-01-08" data-to="2027-01-17"><time>8/1 đến 17/1</time><h3>Thống nhất đơn hàng</h3><p>Chốt báo giá, nơi nhận và lịch giao.</p></li><li data-from="2027-01-18" data-to="2027-01-30"><time>18/1 đến 30/1</time><h3>Nhận và trao quà</h3><p>30/1 là 23 tháng Chạp, ngày tiễn ông Táo.</p></li></ol></div></section>

<section class="sec" id="proof" style="padding-top:0"><div class="w"><div class="top"><h2>Giấy tờ cho người duyệt&nbsp;mua</h2><p class="lead">Mở bản gốc ngay tại đây, hoặc gửi đường dẫn trang này cho phòng mua hàng.</p></div>{docs("../")}</div></section>

""" + order("Đặt gạo đón&nbsp;Tết", "Chọn số túi cho gia đình, hoặc gửi yêu cầu báo giá quà Tết cho doanh nghiệp.", "[Tết 2027]",
    [("staff", "Quà cho nhân viên"), ("partner", "Quà cho đối tác, khách hàng"), ("samples", "Mẫu nấu thử"), ("other", "Việc khác")], "Ví dụ: 50 túi 5 kg",
    '<label>Cần hàng trước ngày <em>(nếu có)</em><input name="by" data-l="Cần trước ngày" type="date" min="2026-12-24" max="2027-02-05"></label>') + f"""


""" + faq("Trước khi đặt quà Tết", [("", [("Giá bao nhiêu một túi?", "Doanh nghiệp nhận báo giá bằng văn bản theo số lượng, quy cách và nơi giao. Đơn gia đình được báo giá và phí giao khi gọi xác nhận."), ("Có nấu thử trước khi đặt quà được không?", "Có. Chọn “Mẫu nấu thử” trong thẻ Doanh nghiệp."), ("Có giao đến nhiều địa chỉ không?", "Hãy ghi các nơi nhận trong yêu cầu. Khả năng giao và chi phí được xác nhận khi báo giá."), ("Làm sao để nhận gạo kịp Tết?", "Ghi ngày bạn cần hàng trong yêu cầu. Hai bên thống nhất lịch giao trước khi chốt đơn.")])])

EXTRA_A = f'''<link rel="alternate" hreflang="vi" href="{SITE}">
<link rel="alternate" hreflang="en" href="{SITE}en/">
<link rel="alternate" hreflang="x-default" href="{SITE}">
<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"Organization","name":"Thiên Lộc Khang","url":"{SITE}","logo":"{SITE}assets/img/emblem.png","email":"linhnhk514@gmail.com"}}
</script>
'''
if __name__ == "__main__":
    a = page("a", "", "Gạo ST25 Lộc Khang | Đặt gạo cho gia đình và doanh nghiệp", "Gạo ST25 Lộc Khang hạt dài, cơm dẻo, thơm nhẹ. Túi 1 kg và 5 kg. Gia đình đặt giao tận nhà, doanh nghiệp nhận mẫu nấu thử và báo giá.", SITE, "og-main.jpg", "#12402a",
        '<a href="#product">Sản phẩm</a><a href="#origin">Nguồn gốc</a><a href="#faq">Hỏi đáp</a><a href="tet/">Quà Tết</a>', '<a class="btn" href="#order" data-tab="home">Đặt gạo</a>', A, EXTRA_A).replace("\n</main>\n<dialog", "\n" + foot('<a href="tet/">Quà Tết Đinh Mùi</a><a href="en/" lang="en">English</a>') + "\n<dialog")
    b = page("b", "../", "Quà Tết gạo ST25 Lộc Khang | Tết bắt đầu từ bữa cơm", "Gạo ST25 túi 1 kg và 5 kg làm quà Tết Đinh Mùi cho nhân viên, đối tác và gia đình. Tính số túi, nhận báo giá hoặc đặt ngay tại trang.", SITE + "tet/", "og-tet.jpg", "#6b1412",
        '<a href="#plan">Tính số túi</a><a href="#when">Lịch chuẩn bị</a><a href="#proof">Giấy tờ</a><a href="#faq">Hỏi đáp</a>', '<a class="btn" href="#order" data-tab="home">Đặt gạo</a>', B).replace("\n</main>\n<dialog", "\n" + foot('<a href="../">Trang chính</a>') + "\n<dialog")
    (ROOT / "index.html").write_text(a, encoding="utf-8"); (ROOT / "tet/index.html").write_text(b, encoding="utf-8"); print("Built index.html, tet/index.html")
