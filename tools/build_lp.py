"""Dựng trang chính (public/index.html) và trang Tết (public/tet/index.html).
Sửa chữ ở đây rồi chạy: python3 tools/build_lp.py && python3 tools/build_pages.py"""
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent / "public"
SITE = "https://thienlockhang.pages.dev/"
GO = '<span class="go"><svg viewBox="0 0 18 18" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 14 14 4M6 4h8v8"/></svg></span>'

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
<link rel="preload" href="{r}assets/lp/fonts/{'cormorant-latin' if cls=='b' else 'manrope-latin'}-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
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
    return f'''<div class="docs">
<div><button class="pv" type="button" data-t="Phiếu kiểm nghiệm VNTEST" data-doc="{g}doc-lab-report-1.webp {g}doc-lab-report-2.webp" aria-label="Xem phiếu kiểm nghiệm"><img class="pg two" src="{r}assets/lp/docs/lab-2.jpg" alt="" loading="lazy"><img class="pg" src="{r}assets/lp/docs/lab-1.jpg" alt="" loading="lazy"></button><h3>Phiếu kiểm nghiệm VNTEST</h3><p>26 chỉ tiêu, 2 trang. Số DV141810700/01, ngày 23/05/2025.</p><button class="lnk" type="button" data-t="Phiếu kiểm nghiệm VNTEST" data-doc="{g}doc-lab-report-1.webp {g}doc-lab-report-2.webp">Xem phiếu kiểm nghiệm</button></div>
<div><button class="pv" type="button" data-t="Bản tự công bố sản phẩm" data-doc="{g}doc-self-declaration.webp" aria-label="Xem bản tự công bố"><img class="pg" src="{r}assets/lp/docs/declaration.jpg" alt="" loading="lazy"></button><h3>Bản tự công bố sản phẩm</h3><p>Do doanh nghiệp lập theo quy định, không phải chứng nhận của bên thứ ba.</p><button class="lnk" type="button" data-t="Bản tự công bố sản phẩm" data-doc="{g}doc-self-declaration.webp">Xem bản tự công bố</button></div>
<div><button class="pv" type="button" data-t="Chứng nhận mã số mã vạch GS1" data-doc="{g}doc-gs1-certificate.webp" aria-label="Xem chứng nhận GS1"><img class="qr" src="{r}assets/lp/gs1-qr.png" alt="Mã QR tra cứu sản phẩm" loading="lazy"></button><h3>Mã GS1</h3><p>Quét mã để mở hồ sơ sản phẩm trên hệ thống GS1 Việt Nam.</p><a class="lnk" href="https://verify.gs1.gov.vn/01/08938562986017" target="_blank" rel="noopener">Tra mã trên GS1 Việt Nam</a></div>
</div><p class="fine">Kết quả kiểm nghiệm có giá trị với mẫu gửi thử. Địa chỉ trên giấy tờ đã được che.</p>'''

def form(title, opts, place, extra, btn):
    o = "".join(f'<option value="{v}">{t}</option>' for v, t in opts)
    return f'''<div id="form"><form id="ask" novalidate data-title="{title}">
<label>Bạn cần<select id="need" name="need" data-l="Nhu cầu">{o}</select></label>
<div class="two"><label>Họ và tên *<input id="name" name="name" data-l="Họ tên" autocomplete="name" required></label>
<label>Điện thoại hoặc Zalo *<input id="phone" name="phone" data-l="Điện thoại/Zalo" type="tel" autocomplete="tel" required></label></div>
<div class="two"><label>Doanh nghiệp <em>(nếu có)</em><input id="company" name="company" data-l="Doanh nghiệp" autocomplete="organization"></label>
<label>Quy cách<select id="pack" name="pack" data-l="Quy cách"><option value="">Chưa quyết định</option><option value="1kg">Túi 1 kg</option><option value="5kg">Túi 5 kg</option><option value="other">Cả hai hoặc quy cách khác</option></select></label></div>
<div class="two"><label>Số lượng dự kiến<input id="qty" name="qty" data-l="Số lượng" placeholder="Ví dụ: 100 túi 5 kg"></label><label>{place}<input id="place" name="place" data-l="{place}"></label></div>{extra}
<label>Ghi chú <em>(không bắt buộc)</em><textarea id="notes" name="notes" data-l="Ghi chú" rows="3"></textarea></label>
<input class="hp" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
<label class="ck"><input id="consent" type="checkbox" name="consent" required><span>Tôi đồng ý để Lộc Khang liên hệ về yêu cầu này. *</span></label>
<button class="btn" type="submit">{btn}</button><p class="msg" id="msg" role="status"></p>
<details class="privacy"><summary>Chính sách quyền riêng tư</summary><p>Thông tin trong biểu mẫu chỉ được dùng để phản hồi yêu cầu và trao đổi liên quan. Thiên Lộc Khang không bán hoặc chia sẻ thông tin này cho bên thứ ba vì mục đích khác. Để xem, sửa hoặc xóa thông tin, hãy liên hệ qua email hoặc số điện thoại trên trang.</p></details></form>
<div class="sent" id="sent" hidden tabindex="-1"><h3></h3><p id="sent-p" style="margin-top:8px"></p><pre id="sent-t"></pre>
<div class="row" id="sent-b"><a class="btn" id="to-zalo" target="_blank" rel="noopener">Sao chép và mở Zalo</a><a class="btn alt" id="to-mail">Gửi qua email</a></div><p id="copied" role="status" style="margin:12px 0"></p>
<button class="btn alt" type="button" id="back">Sửa lại thông tin</button></div></div>'''

CONTACT = '''<ul><li><span>Điện thoại</span><a href="tel:+84862598768">0862 598 768</a></li><li><span>Zalo</span><a href="https://zalo.me/0862598768" target="_blank" rel="noopener">0862 598 768</a></li><li><span>Email</span><a href="mailto:linhnhk514@gmail.com">linhnhk514@gmail.com</a></li></ul>'''
SPEC = '''<dl class="spec"><div><dt>Thành phần</dt><dd>100% gạo ST25</dd></div><div><dt>Quy cách</dt><dd>Túi 1 kg, túi 5 kg</dd></div><div><dt>Độ ẩm</dt><dd>Tối đa 14,5%</dd></div><div><dt>Tỷ lệ tấm</dt><dd>Tối đa 5%</dd></div><div><dt>Bao bì</dt><dd>Túi ghép màng PE, PP, PA</dd></div><div><dt>Hạn sử dụng</dt><dd>12 tháng kể từ ngày sản xuất</dd></div></dl>'''
CREDIT = "Ảnh cơm, hạt gạo, bông lúa và mâm cỗ là ảnh chụp thật, dùng để minh họa."

def faq(items):
    return "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in items)

I = "assets/lp/img/"
A = f'''<section class="hero"><img class="field" src="{I}lua.webp" alt="" width="1340" height="886" fetchpriority="high">
<div class="copy"><h1>Gạo ST25 Lộc&nbsp;Khang cho&nbsp;doanh&nbsp;nghiệp</h1><p>Túi 1 kg và 5 kg cho phân phối, bếp ăn và quà tặng. Bạn nấu thử trước, rồi mới quyết định đặt hàng.</p>
<div class="row"><a class="btn" href="#contact" data-need="samples">Nhận mẫu nấu thử</a><a class="btn alt" href="#contact" data-need="quotation">Nhận báo giá</a></div><p class="small">Mua cho gia đình? <a href="shop/">Đặt lẻ tại đây</a></p></div>
<img class="bag" src="{I}tui.webp" alt="Túi gạo thơm ST25 Lộc Khang 5 kg" width="599" height="1070"><img class="heap" src="{I}dong.webp" alt="" width="1340" height="640">
<div class="chips"><a href="#proof"><img src="assets/lp/docs/lab-1.jpg" alt=""><span>Phiếu kiểm nghiệm<span>VNTEST, 26 chỉ tiêu</span></span></a><a href="#proof"><img src="assets/lp/docs/declaration.jpg" alt=""><span>Bản tự công bố<span>Hồ sơ sản phẩm</span></span></a><a href="#mill"><img src="{I}sortex.webp" alt=""><span>Nhà máy xay xát<span>Tỉnh Tây Ninh</span></span></a></div></section>

<section class="sec" id="who"><div class="w"><div class="top"><h2>Bạn cần gạo cho việc gì?</h2></div>
<div class="need">
<a class="n1" href="#contact" data-need="partnership"><h3>Phân phối và bán lẻ</h3><p>Túi in đủ thông tin, có mã vạch GS1 để nhập kệ.</p><img class="bag" src="{I}tui.webp" alt=""><img class="bag" src="{I}tui.webp" alt=""><span class="act">Trao đổi phân phối{GO}</span></a>
<a class="n2" href="#contact" data-need="samples"><img src="{I}com.webp" alt=""><h3>Nhà hàng và bếp ăn</h3><p>Nấu thử bằng nồi của bếp bạn để xem độ dẻo và mùi thơm.</p><span class="act">Nhận mẫu nấu thử{GO}</span></a>
<a class="n3" href="tet/"><h3>Quà tặng doanh nghiệp</h3><p>Tính nhanh số túi cho nhân viên và đối tác dịp Tết.</p><img src="{I}bat.webp" alt=""><span class="act">Xem trang quà Tết{GO}</span></a>
</div></div></section>

<section id="product"><div class="w"><div class="prod"><div class="t"><h2>Hạt dài, cơm&nbsp;dẻo, thơm&nbsp;nhẹ</h2><p class="lead">Hai quy cách để chọn theo nhu cầu. Khối lượng khác được trao đổi theo từng đơn hàng.</p>{SPEC}<p class="fine">Thông số theo công bố trên bao bì. Ảnh là túi 5 kg.</p></div>
<div class="stage"><img class="disc" src="{I}hat.webp" alt="Hạt gạo dài chụp gần" loading="lazy"><img class="bag" src="{I}tui.webp" alt="Mặt trước túi gạo 5 kg" loading="lazy"></div></div></div></section>

<section class="sec" id="mill"><div class="w"><div class="top split"><h2>Nơi gạo được xay&nbsp;xát</h2><p class="lead">Nhà máy đối tác ở Long An, nay thuộc tỉnh Tây Ninh. Máy quang học loại hạt lỗi và hạt khác màu trước khi đóng túi.</p></div>
<div class="mill"><figure><img src="{I}nhamay.webp" alt="Nhà máy đối tác giữa đồng lúa, nhìn từ trên cao" loading="lazy"><figcaption>Nhà máy đối tác giữa đồng lúa</figcaption></figure><figure><img src="{I}sortex.webp" alt="Máy phân loại quang học SORTEX" loading="lazy"><figcaption>Máy phân loại quang học SORTEX</figcaption></figure><figure><img src="{I}may1.webp" alt="Máy xay xát Bühler" loading="lazy"><figcaption>Máy xay xát Bühler</figcaption></figure></div></div></section>

<section class="sec" id="proof" style="background:var(--mist)"><div class="w"><div class="top split"><h2>Xem hồ sơ trước khi đặt&nbsp;hàng</h2><p class="lead">Mở bản gốc và đọc đủ từng dòng, thay vì xem vài con số do chúng tôi chọn.</p></div>{docs("")}</div></section>

<section class="sec" id="process"><div class="w"><div class="top"><h2>Từ mẫu thử đến đặt hàng</h2></div>
<ol class="steps"><svg class="wave" viewBox="0 0 1280 92" preserveAspectRatio="none" fill="none" aria-hidden="true"><path d="M32 32C140 32 210 58 352 58S560 32 680 32s190 26 325 26 180-10 275-26" stroke="#b9c6ae" stroke-width="1.5" stroke-dasharray="2 7" stroke-linecap="round" vector-effect="non-scaling-stroke"/></svg>
<li><div class="dot">1</div><h3>Gửi nhu cầu</h3><p>Cho biết mục đích, quy cách và số lượng dự kiến.</p></li><li><div class="dot">2</div><h3>Nấu thử</h3><p>Nhận mẫu và tự đánh giá bằng bữa cơm thật.</p></li><li><div class="dot">3</div><h3>Nhận báo giá</h3><p>Giá, tiêu chuẩn và lịch giao được ghi bằng văn bản.</p></li><li><div class="dot">4</div><h3>Đặt hàng</h3><p>Xác nhận số lượng, chứng từ rồi giao theo lịch.</p></li></ol></div></section>

<section id="faq"><div class="w faq"><h2>Câu hỏi thường gặp</h2><div>{faq([("Đặt tối thiểu bao nhiêu?","Tùy quy cách và nơi giao. Số lượng tối thiểu được ghi rõ trong từng báo giá."),("Tôi có thể nhận báo giá mà chưa cần mẫu không?","Được. Chọn “Báo giá” trong biểu mẫu, bạn có thể xin mẫu sau."),("Giao hàng như thế nào?","Đơn trong nước giao theo thỏa thuận. Đơn xuất khẩu báo giá theo Incoterms® 2020."),("Có đóng gói theo quy cách riêng không?","Có thể đóng khối lượng khác theo đơn hàng. Nhãn riêng được trao đổi theo từng trường hợp.")])}</div></div></section>

<section class="sec" id="contact"><div class="w"><div class="ask"><img class="deco" src="{I}bong.webp" alt="" loading="lazy"><div class="say"><h2>Cho Lộc Khang biết bạn cần&nbsp;gì</h2><p>Chỉ cần tên và số điện thoại là đủ để bắt đầu.</p>{CONTACT}</div>
{form("[Website] Yêu cầu từ trang doanh nghiệp",[("samples","Mẫu nấu thử"),("quotation","Báo giá"),("partnership","Hợp tác phân phối"),("other","Việc khác")],"Nơi giao hàng","","Gửi yêu cầu")}</div></div></section>'''

FOOT_A = f'''</main>
<footer><div class="w"><div><b>Thiên Lộc Khang</b><br>Công ty TNHH Sản xuất và Thương mại Thiên Lộc Khang</div><nav aria-label="Trang khác"><a href="tet/">Quà Tết Đinh Mùi</a><a href="shop/">Mua lẻ online</a><a href="en/" lang="en">English</a></nav><p class="cr">{CREDIT}</p></div></footer>
<div class="bar"><a class="btn alt" href="tel:+84862598768">Gọi điện</a><a class="btn" href="#contact" data-need="samples">Nhận mẫu thử</a></div>'''

T = "../assets/lp/img/"
B = f'''<section class="hero"><div class="w"><div class="copy"><p class="date">Quà Tết Đinh Mùi 2027</p><h1>Tết&nbsp;bắt&nbsp;đầu <i>từ&nbsp;bữa&nbsp;cơm</i></h1><p>Gạo ST25 Lộc Khang túi 1 kg và 5 kg, làm quà cho nhân viên, đối tác và người thân.</p>
<div class="row"><a class="btn" href="#plan">Tính số túi cần chuẩn bị</a><a class="btn alt" href="#contact" data-need="samples">Nhận mẫu nấu thử</a></div></div>
<div class="tray"><img class="mam" src="{T}mam.webp" alt="Mâm cơm Việt với bát cơm trắng ở giữa" width="1050" height="791" fetchpriority="high"><img class="mai" src="{T}mai.webp" alt=""><img class="bag" src="{T}tui.webp" alt="Túi gạo thơm ST25 Lộc Khang 5 kg" width="599" height="1070"></div></div></section>

<section class="sec" id="who"><div class="w"><div class="top" style="text-align:center"><h2>Tết này, bạn gửi quà cho&nbsp;ai?</h2></div>
<ul class="gift"><li><div class="ring"><img class="bag" src="{T}tui.webp" alt="" loading="lazy"></div><h3>Nhân viên</h3><p>Một túi 5 kg mỗi người, mang về góp vào bữa cơm nhà.</p><a class="lnk" style="align-self:center" href="#plan">Tính theo số người</a></li>
<li><div class="ring"><img class="bowl" src="{T}bat.webp" alt="" loading="lazy"></div><h3>Đối tác, khách hàng</h3><p>Lời cảm ơn cuối năm mà cả nhà cùng dùng được.</p><a class="lnk" style="align-self:center" href="#contact" data-need="partner">Trao đổi quà đối tác</a></li>
<li><div class="ring"><img class="f" src="{T}mam.webp" alt="" loading="lazy"></div><h3>Gia đình</h3><p>Thêm gạo ngon cho mâm cơm tất niên và những ngày đầu năm.</p><a class="lnk" style="align-self:center" href="../shop/">Đặt lẻ giao tận nhà</a></li></ul></div></section>

<section id="why"><div class="w why"><div class="ph"><img src="{T}xuc.webp" alt="Hạt gạo dài trong muỗng xúc" loading="lazy"><img class="mai" src="{T}mai.webp" alt="" loading="lazy"></div><div><h2>Món quà dùng được mỗi&nbsp;ngày</h2><ul><li><h3>Gần gũi với mọi nhà</h3><p>Gạo có mặt trong bữa cơm ngày Tết và cả những ngày sau Tết.</p></li><li><h3>Thay lời chúc đủ đầy</h3><p>Tên Lộc Khang gợi lộc và an khang, vốn đã là lời chúc đầu năm.</p></li><li><h3>Dễ chia theo danh sách</h3><p>Túi 1 kg và 5 kg, hạn dùng 12 tháng kể từ ngày sản xuất.</p></li></ul></div></div></section>

<section class="sec" id="plan"><div class="w"><div class="calc"><div><h2>Cần bao nhiêu túi?</h2><p class="lead">Nhập số người nhận để ước tính, rồi gửi con số này để nhận báo giá.</p><form id="calc">
<label for="people">Số người nhận<input id="people" name="people" type="number" min="1" max="100000" step="1" inputmode="numeric" value="50"></label>
<fieldset><legend>Loại túi</legend><div class="seg"><label><input type="radio" name="size" value="1"><span>Túi 1 kg</span></label><label><input type="radio" name="size" value="5" checked><span>Túi 5 kg</span></label></div></fieldset>
<label for="per">Số túi mỗi người<select id="per" name="per"><option value="1">1 túi</option><option value="2">2 túi</option><option value="3">3 túi</option><option value="4">4 túi</option></select></label></form></div>
<div class="out"><div aria-live="polite"><strong id="bags"></strong><p id="kg"></p></div><div class="pile" id="pile" data-img="{T}tui-nho.webp" aria-hidden="true"></div><p class="pnote" id="pnote"></p><a class="btn" id="use" href="#contact">Nhận báo giá cho số lượng này</a></div></div></div></section>

<section id="product"><div class="w prod"><div class="stage"><img class="disc" src="{T}dong-go.webp" alt="Hạt gạo dài chụp gần" loading="lazy"><img class="bag" src="{T}tui.webp" alt="Mặt trước túi gạo 5 kg" loading="lazy"></div><div class="t"><h2>Hạt dài, cơm&nbsp;dẻo, thơm&nbsp;nhẹ</h2>{SPEC}<p class="fine">Thông số theo công bố trên bao bì. Ảnh là túi 5 kg, bao bì thường ngày, chưa có bản riêng cho Tết.</p></div></div></section>

<section class="sec" id="when"><div class="w"><div class="top split"><h2>Chuẩn bị sớm, trao quà đúng&nbsp;dịp</h2><p class="lead">Lịch gợi ý, tính lùi từ ngày ông Công ông Táo. Ngày giao chính thức ghi trong báo giá.</p></div>
<ol class="when"><li data-from="2026-12-24" data-to="2027-01-07"><time>Đến 7/1</time><h3>Lên danh sách, nấu thử</h3><p>Đếm số người nhận, chọn túi và xin mẫu.</p></li><li data-from="2027-01-08" data-to="2027-01-17"><time>8/1 đến 17/1</time><h3>Thống nhất đơn hàng</h3><p>Chốt báo giá, nơi nhận và lịch giao.</p></li><li data-from="2027-01-18" data-to="2027-01-30"><time>18/1 đến 30/1</time><h3>Nhận và trao quà</h3><p>30/1 là 23 tháng Chạp, ngày tiễn ông Táo.</p></li><li data-from="2027-01-31" data-to="2027-02-05"><time>31/1 đến 5/2</time><h3>Về nhà ăn Tết</h3><p>5/2 là 29 tháng Chạp, đêm Giao thừa.</p></li></ol></div></section>

<section class="sec" id="proof" style="background:var(--mist)"><div class="w"><div class="top split"><h2>An tâm hơn khi chọn&nbsp;quà</h2><p class="lead">Xem bản gốc tại đây, hoặc gửi cho phòng mua hàng khi cần duyệt.</p></div>{docs("../")}</div></section>

<section class="sec" id="faq" style="padding-bottom:0"><div class="w faq"><h2>Trước khi đặt quà</h2><div>{faq([("Có hộp quà Tết không?","Hiện sản phẩm có túi 1 kg và túi 5 kg. Nếu cần nhãn hoặc thiệp riêng, hãy ghi trong yêu cầu để trao đổi theo từng đơn."),("Giá bao nhiêu một túi?","Giá phụ thuộc vào số lượng, quy cách và nơi giao. Gửi số lượng dự kiến để nhận báo giá bằng văn bản."),("Đặt tối thiểu bao nhiêu?","Số lượng tối thiểu được ghi trong từng báo giá. Nếu chỉ cần vài túi, bạn đặt ở trang mua lẻ."),("Có giao đến nhiều địa chỉ không?","Hãy ghi các nơi nhận trong yêu cầu. Khả năng giao và chi phí được xác nhận khi báo giá.")])}</div></div></section>

<section class="sec" id="contact"><div class="w"><div class="ask"><img class="deco" src="{T}mai.webp" alt="" loading="lazy"><div class="say"><h2>Nhận báo giá quà&nbsp;Tết</h2><p>Để lại tên và số điện thoại. Nếu đã tính số túi ở trên, con số được điền sẵn.</p>{CONTACT}</div>
{form("[Quà Tết 2027] Yêu cầu báo giá",[("staff","Quà cho nhân viên"),("partner","Quà cho đối tác, khách hàng"),("samples","Mẫu nấu thử"),("other","Việc khác")],"Nơi nhận hàng",'<label>Cần hàng trước ngày<input id="by" name="by" data-l="Cần trước ngày" type="date" min="2026-12-24" max="2027-02-05"></label>',"Gửi yêu cầu báo giá")}</div></div></section>
<section class="wish"><div class="w"><p>Chúc nhà mình một năm no ấm, an khang.</p></div></section>'''
FOOT_B = f'''</main>
<footer><div class="w"><div><b>Thiên Lộc Khang</b><br>Công ty TNHH Sản xuất và Thương mại Thiên Lộc Khang</div><nav aria-label="Trang khác"><a href="../">Trang doanh nghiệp</a><a href="../shop/">Mua lẻ online</a></nav><p class="cr">{CREDIT}</p></div></footer>
<div class="bar"><a class="btn alt" href="tel:+84862598768">Gọi điện</a><a class="btn" href="#plan">Tính số túi</a></div>'''

EXTRA_A = f'''<link rel="alternate" hreflang="vi" href="{SITE}">
<link rel="alternate" hreflang="en" href="{SITE}en/">
<link rel="alternate" hreflang="x-default" href="{SITE}">
<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"Organization","name":"Thiên Lộc Khang","url":"{SITE}","logo":"{SITE}assets/img/emblem.png","email":"linhnhk514@gmail.com"}}
</script>
'''
if __name__ == "__main__":
    a = page("a", "", "Gạo ST25 Lộc Khang cho doanh nghiệp", "Gạo ST25 túi 1 kg và 5 kg cho phân phối, bếp ăn và quà tặng doanh nghiệp. Xem hồ sơ gốc và nấu thử trước khi đặt hàng.", SITE, "og-main.jpg", "#f8faf4",
        '<a href="#product">Sản phẩm</a><a href="#mill">Nhà máy</a><a href="#proof">Hồ sơ</a><a href="#process">Hợp tác</a><a href="tet/">Quà Tết</a><a href="en/" lang="en">English</a>', '<a class="btn" href="#contact" data-need="quotation">Nhận báo giá</a>', A, EXTRA_A).replace("\n</main>\n<dialog", "\n" + FOOT_A + "\n<dialog")
    b = page("b", "../", "Quà Tết gạo ST25 Lộc Khang | Tết bắt đầu từ bữa cơm", "Gạo ST25 túi 1 kg và 5 kg làm quà Tết Đinh Mùi cho nhân viên, đối tác và gia đình. Tính nhanh số túi, nhận báo giá theo danh sách của bạn.", SITE + "tet/", "og-tet.jpg", "#fbf7ef",
        '<a href="#who">Chọn quà</a><a href="#plan">Tính số túi</a><a href="#product">Sản phẩm</a><a href="#when">Lịch chuẩn bị</a><a href="#proof">Hồ sơ</a>', '<a class="btn" href="#contact" data-need="staff">Nhận báo giá</a>', B).replace("\n</main>\n<dialog", "\n" + FOOT_B + "\n<dialog")
    (ROOT / "index.html").write_text(a, encoding="utf-8"); (ROOT / "tet/index.html").write_text(b, encoding="utf-8"); print("Built index.html, tet/index.html")
