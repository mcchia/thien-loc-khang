"""Dựng trang chính (public/index.html) và trang Tết (public/tet/index.html).
Sửa chữ ở đây rồi chạy: python3 tools/build_lp.py && python3 tools/build_pages.py"""
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent / "public"
SITE = "https://thienlockhang.pages.dev/"

def cd(key, cls=""):
    u = "".join(f'<span><b data-u="{k}">00</b><small>{t}</small></span>' for k, t in (("d", "ngày"), ("h", "giờ"), ("m", "phút"), ("s", "giây")))
    return f'<span class="cd {cls}" data-cd="{key}" role="timer">{u}</span>'

BAR = {"a": f'<a class="top-bar" href="#nam-moi"><span>Trang quà Tết mở sau</span>{cd("start")}</a>',
       "b": f'<a class="top-bar" href="#when"><span data-after="Chúc mừng năm mới Đinh Mùi">Giao thừa Đinh Mùi còn</span>{cd("eve")}</a>'}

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
<script src="{r}assets/js/config.js"></script><script src="{r}assets/lp/season.js"></script>
{extra}</head>
<body class="{cls}">
<a class="skip" href="#main">Chuyển đến nội dung</a>
{BAR[cls]}
<header class="hd"><div class="w"><a class="logo" href="#main"><img src="{r}assets/img/emblem.png" alt="" width="259" height="177"><span>Thiên Lộc Khang<small>Gạo thơm ST25</small></span></a>
<nav aria-label="Điều hướng chính">{nav}</nav>{cta}</div></header>
<main id="main">
{body}
</main>
<dialog id="view"><p></p><button type="button" aria-label="Đóng">×</button></dialog>
<script src="{r}assets/lp/lp.js"></script>
<script src="{r}assets/lp/game.js"></script>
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
    return f"""<section class="order" id="order"><div class="w panel"><div class="say"><h2>{h2}</h2><p>{lead}</p>
<ul><li><span>Điện thoại, Zalo</span><a href="tel:+84862598768">0862 598 768</a></li><li><span>Email</span><a href="mailto:linhnhk514@gmail.com">linhnhk514@gmail.com</a></li></ul></div>
<div class="card" id="card"><div class="tabs" role="tablist" aria-label="Bạn mua cho ai"><button type="button" role="tab" id="t-home" data-tab="home" aria-controls="p-home" aria-selected="true">Gia đình</button><button type="button" role="tab" id="t-biz" data-tab="biz" aria-controls="p-biz" aria-selected="false" tabindex="-1">Doanh nghiệp</button></div>
<form id="p-home" role="tabpanel" aria-labelledby="t-home" data-title="{tag} Đơn gia đình" novalidate>
<div class="bags" id="bags-home"></div><p class="sum" id="sum" aria-live="polite"></p>
<div class="two"><label>Họ và tên<input name="name" autocomplete="name" required></label><label>Số điện thoại<input name="phone" type="tel" inputmode="tel" autocomplete="tel" required></label></div>
<label>Địa chỉ nhận hàng<input name="address" autocomplete="street-address" placeholder="Số nhà, đường, phường, tỉnh" required></label>
<fieldset><legend>Thanh toán</legend><div class="seg"><label><input type="radio" name="payment" value="cod" checked><span>Khi nhận hàng</span></label><label><input type="radio" name="payment" value="bank"><span>Chuyển khoản</span></label></div></fieldset>
<label>Ghi chú <em>(nếu có)</em><input name="note" placeholder="Giờ nhận hàng, người nhận thay"></label>{HP}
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

def faq(h2, groups):
    g = "".join("<div>" + (f"<h3>{t}</h3>" if t else "") + "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in items) + "</div>" for t, items in groups)
    return f'<section class="sec faq" id="faq"><div class="w"><h2>{h2}</h2><div class="{"cols" if len(groups) > 1 else "one"}">{g}</div></div></section>'

W = 'width="600" height="750"'
IC = {
 "hat": '<path d="M20 33C9 27 10 14 20 6c10 8 11 21 0 27Z"/><path d="M20 12v21M20 20l4-4M20 26l-5-4"/>',
 "quet": '<path d="M6 13V7h6M34 13V7h-6M6 27v6h6M34 27v6h-6M6 20h28"/><path d="M16 15.5c2-2 6-2 8 0M16 24.5c2 2 6 2 8 0"/>',
 "giay": '<path d="M11 5h13l6 6v24H11zM24 5v6h6M16 18h9M16 24h9"/><path d="m16 30 2 2 4-4"/>',
 "tui": '<path d="M11 11h18l2 24H9zM11 11V6h18v5M17 8.5h6"/><path d="M20 30c-4-2.500-4-7 0-10 4 3 4 7.500 0 10Z"/>',
 "bat": '<path d="M6 20h28c0 7-5 12-10 13v2h-8v-2C11 32 6 27 6 20Z"/><path d="M10 20c1-5 5-8 10-8s9 3 10 8M16 7c-2-2 1-3 0-5M24 7c-2-2 1-3 0-5"/>',
 "qua": '<path d="M7 16h26v5H7zM9 21h22v14H9zM20 16v19M20 16c-9 0-9-9-4-9 3 0 4 5 4 9Zm0 0c9 0 9-9 4-9-3 0-4 5-4 9Z"/>',
}
def icon(k): return f'<svg viewBox="0 0 40 40" width="40" height="40" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{IC[k]}</svg>'

def hero(i, c, h1, p, b1, b2):
    return f"""<section class="hero"><img class="wall" src="{i}tuong-{c}.webp" alt="" width="1920" height="989" fetchpriority="high"><img class="ear" src="{i}bong-lua.webp" alt="" width="893" height="642"><div class="arc"></div>
<img class="pack" src="{i}canh.webp" alt="Túi gạo thơm ST25 Lộc Khang 5 kg, bát cơm trắng và gạo hạt dài trên phiến đá" width="1800" height="1150" fetchpriority="high">
<div class="w"><div class="copy"><h1>{h1}</h1><p>{p}</p><div class="row">{b1}{b2}</div></div></div></section>"""

def why4(items):
    return '<section class="four" aria-label="Lý do chọn gạo Lộc Khang"><ul class="w">' + "".join(f'<li>{icon(k)}<div><h2>{t}</h2><p>{d}</p></div></li>' for k, t, d in items) + "</ul></section>"

def arches(i, id_, h2, lead, items):
    li = "".join(f'<li><a href="#order" data-tab="{tab}" data-need="{need}"><img src="{i}{img}.webp" alt="{alt}" {W} loading="lazy"><span><b>{t}</b><small>{d}</small></span></a></li>' for t, d, img, alt, tab, need in items)
    return f'<section class="sec" id="{id_}"><div class="w"><div class="mid"><h2>{h2}</h2><p class="lead">{lead}</p></div><ul class="arches">{li}</ul></div></section>'

def foot(links):
    return f"""</main>
<footer><div class="w"><p><b>Công ty TNHH Sản xuất và Thương mại Thiên Lộc Khang</b><br>Ảnh gian bếp, mâm cỗ và gia đình là ảnh chụp thật từ kho ảnh, dùng để minh họa.</p><nav aria-label="Trang khác">{links}</nav></div></footer>
<div class="bar"><a class="btn line" href="tel:+84862598768">Gọi điện</a><a class="btn" href="#order" data-tab="home">Đặt gạo</a></div>"""

I = "assets/lp/img/"
A = hero(I, "a", "Gạo ST25 Lộc&nbsp;Khang <i>cho&nbsp;mỗi&nbsp;bữa&nbsp;cơm</i>", "Hạt gạo dài, cơm dẻo, thơm nhẹ, cho bữa cơm gia đình và những gian bếp mỗi ngày.",
    '<a class="btn" href="#order" data-tab="home">Đặt gạo cho gia đình</a>', '<a class="btn line" href="#order" data-tab="biz" data-need="quotation">Báo giá cho doanh nghiệp</a>') + "\n" + why4([
    ("hat", "Hạt dài, cơm dẻo", "100% gạo ST25, thơm nhẹ khi nấu."), ("quet", "Chọn lọc kỹ", "Phân loại bằng máy quang học SORTEX."), ("giay", "Hồ sơ mở sẵn", "Kiểm nghiệm 26 chỉ tiêu, xem ngay tại trang."), ("tui", "Hai cỡ túi", "Túi 1 kg và túi 5 kg, hạn dùng 12 tháng.")]) + "\n\n" + arches(I, "ai", "Bạn mua gạo cho&nbsp;ai?", "Chọn đúng nhu cầu, phần đặt hàng phía dưới sẽ mở sẵn cho bạn.", [
    ("Gia đình", "Cho những bữa cơm mỗi ngày", "o-giadinh", "Hai mẹ con cùng nấu ăn trong bếp", "home", ""), ("Nhà hàng, bếp ăn", "Nhận mẫu nấu thử trước", "o-nhahang", "Đầu bếp đang nấu bên bếp lửa", "biz", "samples"),
    ("Quà tặng", "Gửi một món quà thiết thực", "o-qua", "Hộp quà buộc ruy băng", "biz", "gift"), ("Cửa hàng", "Hợp tác phân phối túi 1 kg, 5 kg", "o-tuithat", "Túi gạo ST25 Lộc Khang 5 kg tại gian hàng hội chợ", "biz", "partnership")]) + f"""

<section class="sec flush" id="product"><div class="w split"><div class="pic"><img src="{I}xoicom.webp" alt="Xới cơm trắng vừa nấu trong gian bếp nhà" width="860" height="700" loading="lazy"><img class="inset" src="{I}hat-can.webp" alt="Hạt gạo dài nhìn gần" width="420" height="420" loading="lazy"></div>
<div><h2>Từ hạt gạo đến bát&nbsp;cơm</h2><p class="lead">Hạt gạo dài, khi nấu cho cơm dẻo, hương thơm nhẹ nhàng. Thông số dưới đây theo công bố trên bao bì.</p>
<dl class="spec"><div><dt>Thành phần</dt><dd>100% gạo ST25</dd></div><div><dt>Độ ẩm</dt><dd>Tối đa 14,5%</dd></div><div><dt>Tỷ lệ tấm</dt><dd>Tối đa 5%</dd></div><div><dt>Hạn sử dụng</dt><dd>12 tháng kể từ ngày sản xuất</dd></div></dl></div></div>
<ol class="w cook"><li><h3>Vo nhẹ</h3><p>Vo với nước sạch, tránh chà xát mạnh, rồi để ráo.</p></li><li><h3>Đong nước</h3><p>Khoảng 1 gạo 1 nước, nước ngập mặt gạo chừng 1 cm.</p></li><li><h3>Ủ cơm</h3><p>Cơm chín thì đậy nắp thêm 10 phút, sau đó xới tơi.</p></li></ol></section>

<section class="sec" id="nhat-san"><div class="w panel game"><div class="say2"><h2>Nhặt sạn</h2><p>Ngày nhỏ, có lẽ ai cũng từng ngồi bên bà, bên mẹ, nhặt từng hạt thóc và viên sạn trước giờ nấu cơm. Trong 20 giây, hãy thử tìm lại ký ức ấy.</p><p class="how"><span class="v v0"></span><span class="v v2"></span> Chạm vào hạt thóc và viên sạn lẫn trong gạo.</p></div>
<div class="tray" id="tray" style="background-image:url({I}nen-gao.webp)"><div class="hud" hidden><b id="ns-score">0</b><i><u id="ns-time"></u></i></div><div class="cover" id="ns-start"><button class="btn" type="button">Bắt đầu nhặt gạo</button></div>
<div class="cover end" id="ns-end" hidden tabindex="-1"><p class="big"><b></b> hạt</p><p id="ns-say"></p><p class="fact">Ngày nay, máy quang học SORTEX làm việc này: loại hạt lỗi và hạt khác màu trước khi gạo Lộc Khang được đóng túi.</p><div class="row"><button class="btn" type="button" data-again>Chơi lại</button><button class="btn line" type="button" data-share="Mình vừa thử nhặt sạn như ngày xưa ngồi bên bà, bên mẹ. Bạn thử xem.">Chia sẻ trò chơi</button></div></div></div></div></section>

<section class="sec flush" id="origin"><div class="w"><div class="mid"><h2>Nguồn gốc và hồ sơ sản&nbsp;phẩm</h2><p class="lead">Gạo được xay xát tại nhà máy đối tác ở Long An, nay thuộc tỉnh Tây Ninh, trên dây chuyền Bühler, rồi qua máy quang học SORTEX trước khi đóng túi.</p></div>
<div class="media"><figure><img src="{I}nhamay.webp" alt="Nhà máy đối tác giữa đồng lúa, nhìn từ trên cao" loading="lazy"><figcaption>Nhà máy đối tác giữa đồng lúa</figcaption></figure><figure><img src="{I}sortex.webp" alt="Máy phân loại quang học SORTEX" loading="lazy"><figcaption>Máy phân loại quang học SORTEX</figcaption></figure><figure><video controls playsinline preload="none" poster="{I}hoicho.webp" aria-label="Gian hàng Thiên Lộc Khang tại hội chợ"><source src="assets/video/event.mp4" type="video/mp4"></video><figcaption>Gian hàng Thiên Lộc Khang tại hội chợ</figcaption></figure></div>
{docs("")}<p class="fine">Kết quả kiểm nghiệm có giá trị với mẫu gửi thử. Địa chỉ trên giấy tờ đã được che.</p></div></section>

<section class="sec" id="nam-moi"><div class="w panel next"><div><h2>Hẹn nhau vào năm&nbsp;mới</h2><p>Đúng 0 giờ ngày 1/1/2027, trang này sẽ tự đổi sang trang quà Tết, dành cho những món quà và bữa cơm sum họp.</p>{cd("start", "xl")}<div class="row"><a class="btn" href="tet/">Xem trước trang Tết</a><a class="btn line" href="#order" data-tab="biz" data-need="gift">Đặt quà sớm</a></div></div><img src="{I}santet.webp" alt="Gia đình ba thế hệ chuẩn bị Tết trong sân nhà cổ, giữa thúng gạo và bánh chưng" width="1000" height="760" loading="lazy"></div></section>

""" + order("Đặt gạo Lộc&nbsp;Khang", "Chọn thẻ Gia đình để đặt túi lẻ, hoặc thẻ Doanh nghiệp để nhận mẫu nấu thử và báo giá.", "[Website]",
    [("quotation", "Báo giá"), ("samples", "Mẫu nấu thử"), ("gift", "Quà tặng, quà Tết"), ("partnership", "Hợp tác phân phối"), ("other", "Việc khác")], "Ví dụ: 100 túi 5 kg") + "\n\n" + faq("Trước khi đặt gạo", [
    ("Mua cho gia đình", [("Giá gạo và phí giao hàng là bao nhiêu?", "Lộc Khang báo giá gạo và phí giao khi gọi xác nhận đơn. Bạn đồng ý rồi hàng mới được gửi đi."), ("Tôi có phải trả tiền trước không?", "Không bắt buộc. Bạn có thể trả tiền khi nhận hàng, hoặc chuyển khoản sau khi đơn được xác nhận."), ("Bảo quản gạo thế nào?", "Để nơi khô ráo, có nắp đậy kín. Hạn sử dụng 12 tháng kể từ ngày sản xuất in trên túi.")]),
    ("Mua cho doanh nghiệp", [("Doanh nghiệp có được nấu thử trước không?", "Có. Chọn “Mẫu nấu thử” trong thẻ Doanh nghiệp để bếp của bạn tự đánh giá trước khi đặt hàng."), ("Đặt tối thiểu bao nhiêu?", "Tùy quy cách và nơi giao. Số lượng tối thiểu, giá và lịch giao được ghi rõ trong báo giá bằng văn bản."), ("Có đóng gói theo quy cách riêng không?", "Có thể đóng khối lượng khác theo đơn hàng. Nhãn riêng được trao đổi theo từng trường hợp.")])])

T = "../assets/lp/img/"
B = hero(T, "b", "Tết&nbsp;bắt&nbsp;đầu <i>từ&nbsp;bữa&nbsp;cơm</i>", "Một túi gạo gửi đi ngày Tết, thay cho câu hỏi thân quen của người ở nhà: con ăn cơm chưa?",
    '<a class="btn" href="#plan">Tính số túi quà</a>', '<a class="btn line" href="#order" data-tab="home">Đặt gạo đón Tết</a>') + "\n" + why4([
    ("qua", "Món quà thiết thực", "Nhà nào cũng dùng, dùng được nhiều bữa."), ("bat", "Hương cơm quen", "Cơm dẻo, thơm nhẹ từ gạo ST25."), ("tui", "Dễ chọn cỡ túi", "Túi 1 kg gọn nhẹ, túi 5 kg đủ đầy."), ("giay", "Hồ sơ rõ ràng", "Mở sẵn cho người duyệt mua.")]) + "\n\n" + arches(T, "ai", "Tết này gửi gạo cho&nbsp;ai?", "Mỗi người ta nhớ đến dịp cuối năm đều có một gian bếp và những bữa cơm đang chờ.", [
    ("Bố mẹ", "Gửi về căn bếp thân quen", "o-bome", "Bà và cháu chuẩn bị gạo gói bánh chưng", "home", ""), ("Nhân viên", "Túi 5 kg mang về mỗi mái ấm", "o-tuithat", "Túi gạo ST25 Lộc Khang 5 kg", "biz", "staff"),
    ("Đối tác", "Túi 1 kg, thay lời cảm ơn", "o-doitac", "Hộp quà đỏ rượu buộc ruy băng", "biz", "partner"), ("Bếp nhà mình", "Chuẩn bị cho ngày sum họp", "o-mamnha", "Mâm cơm ngày Tết trên bàn gỗ", "home", "")]) + f"""

<section class="sec flush" id="plan"><div class="w panel calc"><div><h2>Tết này cần bao nhiêu túi&nbsp;gạo?</h2><form id="calc">
<label for="people">Số người nhận quà<input id="people" name="people" type="number" min="1" max="100000" step="1" inputmode="numeric" value="50"></label>
<div class="two"><fieldset><legend>Cỡ túi</legend><div class="seg"><label><input type="radio" name="size" value="1"><span>1 kg</span></label><label><input type="radio" name="size" value="5" checked><span>5 kg</span></label></div></fieldset>
<label for="per">Mỗi người<select id="per" name="per"><option value="1">1 túi</option><option value="2">2 túi</option><option value="3">3 túi</option><option value="4">4 túi</option></select></label></div></form></div>
<div class="out"><div aria-live="polite"><strong id="bags"></strong><p id="kg"></p></div><a class="btn" id="use" href="#order" data-tab="biz" data-need="staff">Nhận báo giá theo số lượng này</a></div></div></section>

<section class="sec" id="why"><div class="w split"><div class="pic"><img src="{T}samvay.webp" alt="Gia đình ba thế hệ mặc áo dài quây quần bên mâm cơm Tết" width="885" height="750" loading="lazy"></div>
<div><h2>Một món quà, nhiều bữa&nbsp;cơm</h2><p class="lead">Trước giao thừa, nhiều nhà vẫn giữ nếp đong đầy hũ gạo để mong một năm no đủ. Tặng gạo ngày Tết là gửi lời thăm hỏi giản dị ấy đến gian bếp của người mình thương.</p><p class="lead">Tên Lộc Khang gợi lộc và an khang, vốn đã là lời chúc đầu năm.</p><p class="fine">Gạo dùng bao bì thường ngày, hiện chưa có hộp quà riêng cho Tết.</p></div></div></section>

<section class="sec flush" id="hung-loc"><div class="w panel game loc"><div class="say2"><h2>Hứng lộc đầu&nbsp;xuân</h2><p>Di chuyển túi gạo để hứng bao lì xì trong 25 giây. Xong lượt, bạn mở một lời chúc và gửi thành thiệp cho người đang chờ mình về ăn cơm.</p><p class="how">Kéo ngón tay hoặc chuột, hay dùng phím mũi tên. Bao vàng được 3 điểm.</p></div>
<div class="tray" id="loc"><canvas id="hl" width="900" height="640" aria-label="Trò chơi hứng lì xì"></canvas><div class="hud" hidden><b id="hl-score">0</b><i><u id="hl-time"></u></i></div>
<div class="cover" id="hl-start"><div class="row"><button class="btn" type="button" data-play>Bắt đầu hứng lộc</button><button class="btn line" type="button" data-card>Viết thiệp luôn</button></div></div>
<div class="cover end card2" id="hl-end" hidden tabindex="-1"><canvas id="thiep" width="1080" height="1350" aria-label="Thiệp chúc Tết"></canvas><div><p class="big" id="hl-say"></p><label>Gửi đến<input id="to" maxlength="28" placeholder="Bố mẹ, chị Lan…" autocomplete="off"></label><label>Từ<input id="from" maxlength="28" placeholder="Tên của bạn" autocomplete="off"></label><div class="row"><button class="btn" type="button" id="save">Tải thiệp</button><button class="btn line" type="button" id="other">Lời chúc khác</button></div><button class="lnk" type="button" data-again>Chơi lại</button></div></div></div></div></section>

<section class="sec" id="when"><div class="w"><div class="mid"><h2>Chuẩn bị sớm, trao quà đúng&nbsp;dịp</h2><p class="lead">Lịch gợi ý, tính lùi từ ngày ông Công ông Táo. Ngày giao chính thức được ghi trong báo giá.</p></div>
<ol class="when"><li data-from="2026-12-24" data-to="2027-01-07"><time>Đến 7/1</time><h3>Lên danh sách, nấu thử</h3><p>Đếm số người nhận, chọn cỡ túi và xin mẫu.</p></li><li data-from="2027-01-08" data-to="2027-01-17"><time>8/1 đến 17/1</time><h3>Thống nhất đơn hàng</h3><p>Chốt báo giá, nơi nhận và lịch giao.</p></li><li data-from="2027-01-18" data-to="2027-01-30"><time>18/1 đến 30/1</time><h3>Nhận và trao quà</h3><p>30/1 là 23 tháng Chạp, ngày tiễn ông Táo.</p></li></ol></div></section>

<section class="sec flush" id="proof"><div class="w"><div class="mid"><h2>Giấy tờ cho người duyệt&nbsp;mua</h2><p class="lead">Mở bản gốc ngay tại đây, hoặc gửi đường dẫn trang này cho phòng mua hàng.</p></div>{docs("../")}</div></section>

""" + order("Đặt gạo đón&nbsp;Tết", "Chọn số túi cho gia đình, hoặc gửi yêu cầu báo giá quà Tết cho doanh nghiệp.", "[Tết 2027]",
    [("staff", "Quà cho nhân viên"), ("partner", "Quà cho đối tác, khách hàng"), ("samples", "Mẫu nấu thử"), ("other", "Việc khác")], "Ví dụ: 50 túi 5 kg",
    '<label>Cần hàng trước ngày <em>(nếu có)</em><input name="by" data-l="Cần trước ngày" type="date" min="2026-12-24" max="2027-02-05"></label>') + "\n\n" + faq("Trước khi đặt quà Tết", [("", [("Giá bao nhiêu một túi?", "Doanh nghiệp nhận báo giá bằng văn bản theo số lượng, quy cách và nơi giao. Đơn gia đình được báo giá và phí giao khi gọi xác nhận."), ("Có nấu thử trước khi đặt quà được không?", "Có. Chọn “Mẫu nấu thử” trong thẻ Doanh nghiệp."), ("Tôi muốn gửi gạo về quê cho bố mẹ thì ghi thế nào?", "Ở thẻ Gia đình, bạn điền địa chỉ ở quê và ghi tên, số điện thoại người nhận vào ô Ghi chú. Phí và ngày giao được báo khi gọi xác nhận."), ("Có giao đến nhiều địa chỉ không?", "Hãy ghi các nơi nhận trong yêu cầu. Khả năng giao và chi phí được xác nhận khi báo giá.")])])

EXTRA_A = f'''<link rel="alternate" hreflang="vi" href="{SITE}">
<link rel="alternate" hreflang="en" href="{SITE}en/">
<link rel="alternate" hreflang="x-default" href="{SITE}">
<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"Organization","name":"Thiên Lộc Khang","url":"{SITE}","logo":"{SITE}assets/img/emblem.png","email":"linhnhk514@gmail.com"}}
</script>
'''
if __name__ == "__main__":
    a = page("a", "", "Gạo ST25 Lộc Khang | Đặt gạo cho gia đình và doanh nghiệp", "Gạo ST25 Lộc Khang hạt dài, cơm dẻo, thơm nhẹ. Túi 1 kg và 5 kg. Gia đình đặt giao tận nhà, doanh nghiệp nhận mẫu nấu thử và báo giá.", SITE, "og-main.jpg", "#1f4530",
        '<a href="#product">Hạt gạo</a><a href="#origin">Nguồn gốc</a><a href="#nhat-san">Trò chơi</a><a href="#faq">Hỏi đáp</a><a href="tet/">Quà Tết</a>', '<a class="btn" href="#order" data-tab="home">Đặt gạo</a>', A, EXTRA_A).replace("\n</main>\n<dialog", "\n" + foot('<a href="tet/">Quà Tết Đinh Mùi</a><a href="en/" lang="en">English</a>') + "\n<dialog")
    b = page("b", "../", "Quà Tết gạo ST25 Lộc Khang | Tết bắt đầu từ bữa cơm", "Gạo ST25 túi 1 kg và 5 kg làm quà Tết Đinh Mùi cho nhân viên, đối tác và gia đình. Tính số túi, nhận báo giá hoặc đặt ngay tại trang.", SITE + "tet/", "og-tet.jpg", "#5b1a1c",
        '<a href="#plan">Tính số túi</a><a href="#hung-loc">Thiệp chúc Tết</a><a href="#when">Lịch chuẩn bị</a><a href="#proof">Giấy tờ</a><a href="#faq">Hỏi đáp</a>', '<a class="btn" href="#order" data-tab="home">Đặt gạo</a>', B).replace("\n</main>\n<dialog", "\n" + foot('<a href="../?trang=chinh">Trang chính</a>') + "\n<dialog")
    (ROOT / "index.html").write_text(a, encoding="utf-8"); (ROOT / "tet/index.html").write_text(b, encoding="utf-8"); print("Built index.html, tet/index.html")
