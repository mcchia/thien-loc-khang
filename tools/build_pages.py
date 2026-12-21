#!/usr/bin/env python3
"""
Builds the two company pages from ONE layout and TWO text lists:

    public/index.html     Vietnamese (main page)
    public/en/index.html  English

Each page is entirely in one language: no text is swapped in the browser,
so Vietnamese and English never appear mixed.

To change wording: edit the VI or EN list below, then run
    python3 tools/build_pages.py
and commit both generated files. Contact details, flags and the form
endpoint stay in public/assets/js/config.js.
"""
import hashlib
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "public"
SITE = "https://thienlockhang.pages.dev/"

# --------------------------------------------------------------------------
# VIETNAMESE
# --------------------------------------------------------------------------
VI = dict(
    lang="vi", root="", self_url=SITE, other_url=SITE + "en/", other_href="en/",
    title="Thiên Lộc Khang | Cung ứng gạo thơm ST25 cho doanh nghiệp",
    desc="Cung ứng gạo thơm ST25 và gạo phục vụ xuất khẩu, chất lượng được kiểm chứng, quy cách đóng gói theo yêu cầu cho đối tác trong nước và quốc tế.",
    og_locale="vi_VN",
    skip="Chuyển đến nội dung", home="Trang chủ Thiên Lộc Khang", menu="Mở menu", lang_label="Ngôn ngữ", nav_label="Điều hướng chính",
    brand="Thiên Lộc Khang", brand_sub="Cung ứng gạo Việt Nam",
    nav1="Sản phẩm", nav2="Về chúng tôi", nav3="Chất lượng", nav4="Hợp tác", nav5="Liên hệ",
    cta_quote="Yêu cầu báo giá", cta_samples="Yêu cầu mẫu thử",

    hero_h1="Gạo Việt chất&nbsp;lượng<br><em>cho đối&nbsp;tác trong&nbsp;nước và quốc&nbsp;tế</em>",
    hero_p="Cung ứng gạo thơm ST25 và gạo phục vụ xuất khẩu, chất lượng được kiểm chứng, quy cách đóng gói theo yêu cầu.",
    tb1="Nguồn gốc Việt Nam", tb2="Kiểm nghiệm độc lập", tb3="Đóng gói linh hoạt",
    hero_alt="Cơ sở xay xát giữa cánh đồng lúa Đồng bằng sông Cửu Long",
    badge="<b>Giống ST25</b> đạt giải Gạo ngon nhất thế giới 2019",

    p_h2="Danh mục sản phẩm", p_sub="Gạo Việt Nam đáp ứng nhu cầu phân phối, bán lẻ và thương mại quốc tế.",
    p1_tag="Sản phẩm chủ lực", p1_t="Gạo thơm ST25 Lộc Khang", p1_alt="Túi gạo thơm ST25 Lộc Khang 5 kg",
    p1_p="Hạt dài, cơm dẻo thơm, phù hợp cho bán lẻ và dịch vụ ăn uống.",
    p1_b1="100% giống gạo ST25", p1_b2="Quy cách: 1 kg, 5 kg và theo yêu cầu", p1_b3="Hạn sử dụng: 12 tháng",
    spec="Xem thông số kỹ thuật",
    s1="Thành phần", s1v="100% gạo ST25", s2="Độ ẩm", s2v="tối đa 14,5%", s3="Tỷ lệ tấm", s3v="tối đa 5%",
    s4="Quy cách", s4v="Túi 1 kg, 5 kg; khối lượng khác theo yêu cầu", s5="Bao bì", s5v="Túi ghép màng PE, PP, PA đạt chuẩn thực phẩm",
    s6="Hạn sử dụng", s6v="12 tháng kể từ ngày sản xuất", s7="Bảo quản", s7v="Nơi khô ráo, thoáng mát, tránh ánh nắng trực tiếp",
    s_note="Thông số theo công bố trên bao bì.",
    retail='Mua lẻ cho gia đình? <a href="shop/">Đặt hàng online →</a>',
    p2_tag="Xuất khẩu", p2_t="Gạo thơm trắng 5% tấm", p2_pct="tấm tối đa",
    p2_p="Phục vụ nhu cầu nhập khẩu, thương mại và phân phối số lượng lớn.",
    p2_b1="Tỷ lệ tấm: tối đa 5%", p2_b2="Quy cách tham khảo: bao 5 kg, 25 kg", p2_b3="Thông số theo thỏa thuận đơn hàng",
    j1="Tỷ lệ tấm", j1v="tối đa 5%", j2="Độ thuần", j2v="tối thiểu 98%", j3="Độ ẩm", j3v="tối đa 14,0%",
    j4="Tạp chất", j4v="tối đa 0,1%", j5="Hạt hư hỏng", j5v="tối đa 0,5%", j6="Hạt vàng", j6v="tối đa 0,5%",
    j7="Hạt bạc phấn", j7v="tối đa 3,0%", j8="Hạt đỏ và sọc đỏ", j8v="tối đa 0,5%", j9="Hạt bạc bụng", j9v="tối đa 3,0%",
    j10="Đóng gói", j10v="Bao PP 5 kg hoặc 25 kg",
    p2_note="Thông số tham khảo. Thông số áp dụng được ghi trong báo giá và hợp đồng.",

    w_h2="Đối tác cung ứng gạo Việt Nam",
    w_sub="Thiên Lộc Khang kết nối nguồn gạo từ Đồng bằng sông Cửu Long với các đối tác phân phối, bán lẻ và thương mại quốc tế, hướng đến quan hệ hợp tác lâu dài thông qua chất lượng sản phẩm và điều kiện cung ứng rõ ràng.",
    v1t="Nguồn gạo Việt Nam", v1p="Nguồn gạo từ Đồng bằng sông Cửu Long.",
    v2t="Chất lượng được kiểm chứng", v2p="Hồ sơ kiểm nghiệm và thông số sản phẩm rõ ràng.",
    v3t="Quy cách linh hoạt", v3p="Đáp ứng nhu cầu bán lẻ, bán sỉ và đơn hàng doanh nghiệp.",
    v4t="Hợp tác chuyên nghiệp", v4p="Thống nhất tiêu chuẩn, quy cách và điều kiện thương mại theo từng đơn hàng.",
    legal_line="Công ty TNHH Sản xuất và Thương mại Thiên Lộc Khang. Mã số doanh nghiệp {no}. Trụ sở tại Hà Nội, thành lập năm 2025.",

    q_h2="Chất lượng và năng lực sản xuất", q_sub="Xay xát hiện đại, hồ sơ chất lượng rõ ràng.",
    qa_t="Năng lực sản xuất",
    qa_p="Gạo được xay xát tại cơ sở đối tác ở Đồng bằng sông Cửu Long, với hệ thống thiết bị xay xát Bühler và phân loại quang học SORTEX.",
    g1="Phân loại quang học", g1a="Máy phân loại quang học SORTEX", g2="Xay xát", g2a="Máy xay xát Bühler", g3="Xát trắng và đánh bóng", g3a="Dây chuyền xát trắng và đánh bóng gạo",
    qa_note="Tên và địa chỉ cơ sở sản xuất được ghi trên nhãn sản phẩm.",
    qb_t="Hồ sơ chất lượng",
    r1="Phiếu kết quả kiểm nghiệm độc lập VNTEST", r1s="Ngày cấp 23/05/2025",
    r2="Mã vạch GS1 và xác thực sản phẩm", r2s="Tra cứu trên GS1 Việt Nam ↗",
    r3="Hồ sơ tự công bố sản phẩm", r3s="Số 01/THIENLOCKHANG/2025",
    r4="Giấy chứng nhận cơ sở đủ điều kiện an toàn thực phẩm",
    q_more="Xem hồ sơ chất lượng →",
    m_t="Hồ sơ chất lượng", m_param="Chỉ tiêu", m_res="Kết quả",
    l1="Hạt nguyên", l1v="98,5%", l2="Tấm", l2v="1,5%", l3="Độ ẩm", l3v="11,6%", l4="Chất đạm", l4v="7,07 g/100 g",
    l5="Độc tố nấm mốc (aflatoxin, ochratoxin A)", l6="Dư lượng thuốc bảo vệ thực vật được kiểm", l7="Vi sinh vật gây bệnh (E. coli, Salmonella)", nd="Không phát hiện",
    m_cond="Kết quả áp dụng cho mẫu 500 g được Viện VNTEST thử nghiệm (phiếu DV141810700/01). Bản tự công bố do doanh nghiệp thực hiện, không phải chứng nhận của bên thứ ba. Địa chỉ cá nhân trên giấy tờ đã được che.",
    m_docs="Giấy tờ gốc (bấm để phóng to)",
    dc1="Phiếu kiểm nghiệm, trang 1", dc2="Phiếu kiểm nghiệm, trang 2", dc3="Chứng nhận mã số mã vạch GS1", dc4="Bản tự công bố sản phẩm",
    m_gs1="Quét mã để mở hồ sơ sản phẩm trên GS1 Việt Nam (mã doanh nghiệp 8938562986).", m_qr_alt="Mã QR xác thực sản phẩm trên GS1 Việt Nam",

    s_h2="Giải pháp cung ứng cho doanh nghiệp", s_sub="Quy cách và điều kiện cung ứng phù hợp với từng mô hình kinh doanh.",
    so1t="Nhập khẩu và thương mại", so1p="Cung ứng theo thông số và điều kiện thương mại quốc tế.",
    so2t="Phân phối và bán lẻ", so2p="Quy cách bán lẻ và bán sỉ phù hợp với từng kênh phân phối.",
    so3t="Dịch vụ ăn uống và chế biến", so3p="Cung ứng gạo cho khách sạn, nhà hàng, suất ăn và chế biến thực phẩm.",
    so4t="Thu mua và quà tặng doanh nghiệp", so4p="Giải pháp cho chương trình phúc lợi và quà tặng số lượng lớn.",

    pr_h2="Quy trình hợp tác", pr_sub="Bốn bước từ nhu cầu đến giao hàng.",
    st1t="Tiếp nhận nhu cầu", st1p="Xác định sản phẩm, số lượng và quy cách.",
    st2t="Xác nhận tiêu chuẩn", st2p="Trao đổi thông số kỹ thuật và mẫu thử.",
    st3t="Báo giá", st3p="Thống nhất giá và điều kiện thương mại.",
    st4t="Ký kết và giao hàng", st4p="Hoàn thiện hợp đồng, chứng từ và kế hoạch giao hàng.",
    faq_h2="Câu hỏi thường gặp",
    f1q="Số lượng đặt hàng tối thiểu là bao nhiêu?", f1a="Tùy theo sản phẩm, quy cách và nơi giao hàng; số lượng tối thiểu được ghi rõ trong từng báo giá.",
    f2q="Có thể nhận mẫu thử không?", f2a="Có. Chọn “Yêu cầu mẫu thử” trong biểu mẫu liên hệ; cách thức gửi mẫu được xác nhận theo từng yêu cầu.",
    f3q="Điều kiện giao hàng như thế nào?", f3a="Đơn xuất khẩu được báo giá theo Incoterms® 2020; cảng, điều kiện giao hàng và thanh toán được thống nhất theo từng đơn. Đơn trong nước giao theo thỏa thuận.",
    f4q="Có thể đóng gói theo quy cách riêng không?", f4a="Có. Có thể đóng gói khối lượng khác theo yêu cầu, khối lượng được ghi rõ trên bao bì. Phương án nhãn riêng được xác nhận theo từng trường hợp.",

    c_h2="Liên hệ hợp tác", c_sub="Trao đổi cùng Thiên Lộc Khang về nhu cầu cung ứng, báo giá và mẫu sản phẩm.",
    c_email="Email", c_phone="Điện thoại", c_hq="Trụ sở", c_hq_v="Hà Nội, Việt Nam", c_wa_chat="Nhắn tin",
    f_type="Tôi muốn", o_quote="Yêu cầu báo giá", o_samples="Yêu cầu mẫu thử", o_partner="Hợp tác phân phối", o_other="Yêu cầu khác",
    f_name="Họ và tên *", f_company="Tên doanh nghiệp *", f_email="Email *", f_phone="Điện thoại / WhatsApp",
    f_product="Sản phẩm quan tâm", o_choose="Chọn sản phẩm", o_custom="Quy cách riêng hoặc sản phẩm khác",
    f_volume="Khối lượng dự kiến", f_volume_ph="Ví dụ: 5 tấn mỗi tháng", f_dest="Quốc gia hoặc cảng đến (nếu xuất khẩu)",
    f_msg="Nội dung yêu cầu *", f_msg_ph="Quy cách, số lượng, thời gian giao hàng…",
    f_consent="Đồng ý cho Thiên Lộc Khang sử dụng thông tin để phản hồi yêu cầu. *", f_submit="Gửi yêu cầu",
    msg_required="Vui lòng điền các trường bắt buộc và đánh dấu ô đồng ý.", msg_sending="Đang gửi…",
    msg_ok="Cảm ơn Quý đối tác. Thiên Lộc Khang đã nhận yêu cầu và sẽ phản hồi sớm.",
    msg_err="Chưa gửi được. Vui lòng gửi email trực tiếp cho Thiên Lộc Khang.", msg_mailto="Hãy bấm Gửi trong ứng dụng email vừa mở. Nếu không có gì mở ra, sao chép nội dung bên dưới và gửi tới",
    copy="Sao chép nội dung", copied="Đã sao chép",

    ft_legal="Công ty TNHH Sản xuất và Thương mại Thiên Lộc Khang", ft_legal2="Tên tiếng Anh: Thien Loc Khang Production and Trading Co., Ltd",
    ft_no="Mã số doanh nghiệp", ft_shop="Mua lẻ online →", ft_privacy="Chính sách quyền riêng tư",
    pv_t="Chính sách quyền riêng tư",
    pv_1="Thông tin gửi qua biểu mẫu (họ tên, doanh nghiệp, email, điện thoại và nội dung yêu cầu) chỉ được sử dụng để phản hồi yêu cầu và trao đổi hợp tác liên quan.",
    pv_2="Thiên Lộc Khang không bán hoặc chia sẻ thông tin này cho bên thứ ba vì mục đích khác. Để xem, chỉnh sửa hoặc xóa thông tin, Quý đối tác vui lòng gửi email đến địa chỉ trong mục Liên hệ.",
    close="Đóng", viewer="Xem giấy tờ",
)

# --------------------------------------------------------------------------
# ENGLISH
# --------------------------------------------------------------------------
EN = dict(
    lang="en", root="../", self_url=SITE + "en/", other_url=SITE, other_href="../",
    title="Thien Loc Khang | ST25 Fragrant Rice Supplier from Vietnam",
    desc="ST25 fragrant rice and export-grade rice from Vietnam, independently tested and packed to your specification for domestic and international partners.",
    og_locale="en_US",
    skip="Skip to content", home="Thien Loc Khang home", menu="Open menu", lang_label="Language", nav_label="Main navigation",
    brand="Thien Loc Khang", brand_sub="Vietnamese rice supplier",
    nav1="Products", nav2="About us", nav3="Quality", nav4="Partnership", nav5="Contact",
    cta_quote="Request a quotation", cta_samples="Request samples",

    hero_h1="Quality Vietnamese rice<br><em>for partners at home and abroad</em>",
    hero_p="ST25 fragrant rice and export-grade rice, independently tested and packed to your specification.",
    tb1="Vietnamese origin", tb2="Independently tested", tb3="Flexible packing",
    hero_alt="Rice mill among the rice fields of the Mekong Delta",
    badge="<b>The ST25 variety</b> was named World's Best Rice in 2019",

    p_h2="Our products", p_sub="Vietnamese rice for distribution, retail and international trade.",
    p1_tag="Flagship", p1_t="Loc Khang ST25 Fragrant Rice", p1_alt="Loc Khang ST25 fragrant rice, 5 kg bag",
    p1_p="Long grains that cook soft and fragrant. Suited to retail and food service.",
    p1_b1="100% ST25 variety", p1_b2="Packs: 1 kg, 5 kg or to order", p1_b3="Shelf life: 12 months",
    spec="View specifications",
    s1="Ingredient", s1v="100% ST25 rice", s2="Moisture", s2v="max 14.5%", s3="Broken grains", s3v="max 5%",
    s4="Packs", s4v="1 kg and 5 kg bags; other weights on request", s5="Packaging", s5v="Food-grade PE, PP and PA laminated bag",
    s6="Shelf life", s6v="12 months from production date", s7="Storage", s7v="Dry, cool place away from direct sunlight",
    s_note="Values as declared on the pack.",
    retail="",
    p2_tag="Export", p2_t="Jasmine White Rice, 5% Broken", p2_pct="broken, max",
    p2_p="For import, trading and large-volume distribution.",
    p2_b1="Broken grains: max 5%", p2_b2="Reference packing: 5 kg or 25 kg bags", p2_b3="Final specification agreed per order",
    j1="Broken grains", j1v="max 5%", j2="Purity", j2v="min 98%", j3="Moisture", j3v="max 14.0%",
    j4="Foreign matter", j4v="max 0.1%", j5="Damaged kernels", j5v="max 0.5%", j6="Yellow kernels", j6v="max 0.5%",
    j7="Chalky kernels", j7v="max 3.0%", j8="Red and red-streaked kernels", j8v="max 0.5%", j9="Silver-belly kernels", j9v="max 3.0%",
    j10="Packing", j10v="5 kg or 25 kg PP bags",
    p2_note="Reference specification. The binding specification is set out in the quotation and contract.",

    w_h2="Your Vietnamese rice supply partner",
    w_sub="Thien Loc Khang connects rice from the Mekong Delta with distribution, retail and international trading partners, building long-term relationships on product quality and clear supply terms.",
    v1t="Vietnamese origin", v1p="Rice sourced from the Mekong Delta.",
    v2t="Verified quality", v2p="Independent test reports and clear product specifications.",
    v3t="Flexible packing", v3p="Formats for retail, wholesale and corporate orders.",
    v4t="Professional partnership", v4p="Standards, packing and commercial terms agreed for every order.",
    legal_line="Thien Loc Khang Production and Trading Co., Ltd. Enterprise code {no}. Head office in Hanoi, established 2025.",

    q_h2="Quality and production", q_sub="Modern milling and clear quality records.",
    qa_t="Production capability",
    qa_p="Milled at a partner facility in the Mekong Delta, on Bühler milling lines with SORTEX optical sorting.",
    g1="Optical sorting", g1a="SORTEX optical sorter", g2="Milling", g2a="Bühler rice milling machines", g3="Whitening and polishing", g3a="Rice whitening and polishing line",
    qa_note="The partner facility's name and address are printed on the product label.",
    qb_t="Quality records",
    r1="Independent test report, VNTEST", r1s="Issued 23 May 2025",
    r2="GS1 barcode and product verification", r2s="Verify on GS1 Vietnam ↗",
    r3="Product self-declaration", r3s="No. 01/THIENLOCKHANG/2025",
    r4="Facility food-safety certificate",
    q_more="View quality records →",
    m_t="Quality records", m_param="Parameter", m_res="Result",
    l1="Whole grain", l1v="98.5%", l2="Broken grain", l2v="1.5%", l3="Moisture", l3v="11.6%", l4="Protein", l4v="7.07 g/100 g",
    l5="Mycotoxins (aflatoxins, ochratoxin A)", l6="Pesticide residues tested", l7="Pathogens (E. coli, Salmonella)", nd="Not detected",
    m_cond="Results apply to the 500 g sample tested by the VNTEST Institute (report DV141810700/01). The self-declaration is made by the company and is not a third-party certification. Personal addresses on the documents are blurred.",
    m_docs="Original documents (in Vietnamese; click to enlarge)",
    dc1="Test report, page 1", dc2="Test report, page 2", dc3="GS1 barcode certificate", dc4="Product self-declaration",
    m_gs1="Scan to open the product record on GS1 Vietnam (company prefix 8938562986).", m_qr_alt="GS1 Vietnam product verification QR code",

    s_h2="Supply solutions for business", s_sub="Packing and supply terms matched to your business model.",
    so1t="Import and trading", so1p="Supply to agreed specifications and international trade terms.",
    so2t="Distribution and retail", so2p="Retail and wholesale packs for each sales channel.",
    so3t="Food service and processing", so3p="Rice for hotels, restaurants, catering and food manufacturing.",
    so4t="Corporate purchasing and gifts", so4p="Volume supply for staff welfare and gift programmes.",

    pr_h2="How we work together", pr_sub="Four steps from requirement to delivery.",
    st1t="Requirement", st1p="Product, volume and packing.",
    st2t="Specification", st2p="Technical specifications and samples.",
    st3t="Quotation", st3p="Price and commercial terms agreed.",
    st4t="Contract and delivery", st4p="Contract, documents and delivery plan.",
    faq_h2="Frequently asked questions",
    f1q="What is the minimum order quantity?", f1a="It depends on the product, packing and destination, and is stated in each quotation.",
    f2q="Can we receive samples?", f2a="Yes. Choose “Request samples” in the contact form; how samples are sent is confirmed for each request.",
    f3q="What delivery terms do you offer?", f3a="Export orders are quoted under Incoterms® 2020, with port, terms and payment agreed per order. Domestic delivery is arranged by agreement.",
    f4q="Can you pack to our specification?", f4a="Yes. Other net weights can be packed on request, with the weight stated on the pack. Private-label options are confirmed case by case.",

    c_h2="Partner with us", c_sub="Talk to Thien Loc Khang about supply, quotations and product samples.",
    c_email="Email", c_phone="Phone", c_hq="Head office", c_hq_v="Hanoi, Vietnam", c_wa_chat="Chat",
    f_type="I would like to", o_quote="Request a quotation", o_samples="Request samples", o_partner="Discuss distribution", o_other="Other enquiry",
    f_name="Full name *", f_company="Company *", f_email="Email *", f_phone="Phone / WhatsApp",
    f_product="Product of interest", o_choose="Select a product", o_custom="Custom packing or other product",
    f_volume="Estimated volume", f_volume_ph="e.g. 5 tonnes a month", f_dest="Destination country or port (export)",
    f_msg="Your request *", f_msg_ph="Packing, quantity, delivery timing…",
    f_consent="I agree that Thien Loc Khang may use this information to respond to my request. *", f_submit="Send request",
    msg_required="Please complete the required fields and tick the consent box.", msg_sending="Sending…",
    msg_ok="Thank you. Thien Loc Khang has received your request and will reply shortly.",
    msg_err="Your request could not be sent. Please email Thien Loc Khang directly.", msg_mailto="Press Send in the email app that opens. If nothing opens, copy the text below and email it to",
    copy="Copy request", copied="Copied",

    ft_legal="Thien Loc Khang Production and Trading Co., Ltd", ft_legal2="Registered in Vietnam as Công ty TNHH Sản xuất và Thương mại Thiên Lộc Khang",
    ft_no="Enterprise code", ft_shop="", ft_privacy="Privacy notice",
    pv_t="Privacy notice",
    pv_1="Information submitted through the form (name, company, email, phone and your request) is used only to respond to your request and to related business discussions.",
    pv_2="Thien Loc Khang does not sell or share this information with third parties for any other purpose. To view, correct or delete your information, email us at the address in the Contact section.",
    close="Close", viewer="Document viewer",
)

# --------------------------------------------------------------------------
# LAYOUT (shared). {{key}} is replaced by the text above.
# --------------------------------------------------------------------------
TEMPLATE = r"""<!DOCTYPE html>
<html lang="{{lang}}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{{title}}</title>
<meta name="description" content="{{desc}}">
<meta name="robots" content="noindex, nofollow"><!-- removed automatically when TLK_CONFIG.allowIndexing = true -->
<meta name="theme-color" content="#123a22">
<link rel="canonical" href="{{self_url}}">
<link rel="alternate" hreflang="vi" href="https://thienlockhang.pages.dev/">
<link rel="alternate" hreflang="en" href="https://thienlockhang.pages.dev/en/">
<link rel="alternate" hreflang="x-default" href="https://thienlockhang.pages.dev/">
<link rel="icon" type="image/png" href="{{root}}assets/img/favicon.png">
<meta property="og:type" content="website">
<meta property="og:locale" content="{{og_locale}}">
<meta property="og:title" content="{{title}}">
<meta property="og:description" content="{{desc}}">
<meta property="og:url" content="{{self_url}}">
<meta property="og:image" content="https://thienlockhang.pages.dev/assets/img/og-image.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="{{root}}assets/css/fonts.css">
<link rel="stylesheet" href="{{root}}assets/css/styles.css">
<script type="application/ld+json">
{"@context":"https://schema.org","@type":"Organization","name":"THIEN LOC KHANG PRODUCTION AND TRADING CO., LTD","alternateName":["Thiên Lộc Khang","Công ty TNHH Sản xuất và Thương mại Thiên Lộc Khang"],"url":"https://thienlockhang.pages.dev/","logo":"https://thienlockhang.pages.dev/assets/img/emblem.png","taxID":"0111026839","address":{"@type":"PostalAddress","addressLocality":"Hanoi","addressCountry":"VN"},"email":"linhnhk514@gmail.com"}
</script>
</head>
<body>
<a class="skip" href="#main">{{skip}}</a>
<svg width="0" height="0" style="position:absolute" aria-hidden="true">
  <symbol id="i-leaf" viewBox="0 0 24 24"><path d="M5 19c0-8 5-13 14-14-1 9-6 14-14 14Zm0 0 7-7" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></symbol>
  <symbol id="i-lab" viewBox="0 0 24 24"><path d="M9 3h6M10 3v6l-5 9a2 2 0 0 0 1.8 3h10.4A2 2 0 0 0 19 18l-5-9V3M7.5 14h9" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></symbol>
  <symbol id="i-box" viewBox="0 0 24 24"><path d="m12 3 8 4v10l-8 4-8-4V7l8-4ZM4 7l8 4 8-4M12 11v10" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></symbol>
  <symbol id="i-hand" viewBox="0 0 24 24"><path d="m3 12 4-4 4 2 3-2 7 5-4 4M7 8l-4 4 5 5 2-1 2 2 2-1 1 1M11 10l-2 2a1.5 1.5 0 0 0 2 2l2-1" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></symbol>
  <symbol id="i-ship" viewBox="0 0 24 24"><path d="M3 17c2 2 4 2 6 0 2 2 4 2 6 0 2 2 4 2 6 0M5 14l-1-4h16l-2 4M8 10V6h8v4M12 3v3" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></symbol>
  <symbol id="i-store" viewBox="0 0 24 24"><path d="M4 9 5.5 4h13L20 9M4 9h16M4 9a2.7 2.7 0 0 0 5.3 0 2.7 2.7 0 0 0 5.4 0A2.7 2.7 0 0 0 20 9M5 12v8h14v-8M10 20v-5h4v5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></symbol>
  <symbol id="i-bowl" viewBox="0 0 24 24"><path d="M3 11h18a9 9 0 0 1-18 0ZM8 7c0-1 1-1 1-2M12 7c0-1 1-1 1-2M16 7c0-1 1-1 1-2" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></symbol>
  <symbol id="i-gift" viewBox="0 0 24 24"><path d="M4 10h16v10H4zM3 7h18v3H3zM12 7v13M12 7c-2-4-6-3-5 0M12 7c2-4 6-3 5 0" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></symbol>
  <symbol id="i-doc" viewBox="0 0 24 24"><path d="M7 3h7l4 4v14H7zM14 3v4h4M10 12h5M10 16h5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></symbol>
  <symbol id="i-barcode" viewBox="0 0 24 24"><path d="M4 5v14M7 5v14M10 5v14M14 5v14M17 5v14M20 5v14" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></symbol>
  <symbol id="i-award" viewBox="0 0 24 24"><circle cx="12" cy="9" r="5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="m9 13.5-1.5 7L12 18l4.5 2.5-1.5-7" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/></symbol>
  <symbol id="i-grain" viewBox="0 0 24 24"><path d="M12 21V9M12 9c-2-1.5-2-4.5 0-6 2 1.5 2 4.5 0 6Zm0 4c-2.5 0-4.5-1.5-5-4 2.5 0 4.5 1.5 5 4Zm0 0c2.5 0 4.5-1.5 5-4-2.5 0-4.5 1.5-5 4Zm0 4c-2.5 0-4.5-1.5-5-4 2.5 0 4.5 1.5 5 4Zm0 0c2.5 0 4.5-1.5 5-4-2.5 0-4.5 1.5-5 4Z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/></symbol>
</svg>

<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="#top" aria-label="{{home}}">
      <img src="{{root}}assets/img/emblem.png" alt="" width="46" height="32">
      <span class="brand-text"><b>{{brand}}</b><small>{{brand_sub}}</small></span>
    </a>
    <nav class="nav" id="nav" aria-label="{{nav_label}}">
      <a href="#products">{{nav1}}</a>
      <a href="#about">{{nav2}}</a>
      <a href="#quality">{{nav3}}</a>
      <a href="#process">{{nav4}}</a>
      <a href="#contact">{{nav5}}</a>
    </nav>
    <div class="header-actions">
      <div class="lang" role="group" aria-label="{{lang_label}}">{{lang_switch}}</div>
      <a class="btn btn-primary btn-sm head-cta" href="#contact" data-enquiry="quotation">{{cta_quote}}</a>
      <button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav" aria-label="{{menu}}"><span></span><span></span></button>
    </div>
  </div>
</header>

<main id="main">

<!-- 01 HERO -->
<section class="hero" id="top">
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <h1>{{hero_h1}}</h1>
      <p class="lead">{{hero_p}}</p>
      <div class="cta-row">
        <a class="btn btn-primary" href="#contact" data-enquiry="quotation">{{cta_quote}}</a>
        <a class="btn btn-secondary" href="#contact" data-enquiry="samples">{{cta_samples}}</a>
      </div>
      <ul class="trust">
        <li><svg><use href="#i-leaf"/></svg>{{tb1}}</li>
        <li><svg><use href="#i-lab"/></svg>{{tb2}}</li>
        <li><svg><use href="#i-box"/></svg>{{tb3}}</li>
      </ul>
    </div>
    <figure class="hero-visual">
      <img src="{{root}}assets/img/facility-aerial.webp" alt="{{hero_alt}}" width="1290" height="949" fetchpriority="high">
      <figcaption class="hero-badge"><svg><use href="#i-award"/></svg><span>{{badge}}</span></figcaption>
    </figure>
  </div>
</section>

<!-- 02 PRODUCTS -->
<section class="section" id="products">
  <div class="wrap">
    <header class="sec-head"><h2>{{p_h2}}</h2><p>{{p_sub}}</p></header>
    <div class="cards-2">
      <article class="pcard">
        <div class="pcard-media"><img src="{{root}}assets/img/pack-front.webp" alt="{{p1_alt}}" width="769" height="1280" loading="lazy"></div>
        <div class="pcard-body">
          <span class="tag">{{p1_tag}}</span>
          <h3>{{p1_t}}</h3>
          <p>{{p1_p}}</p>
          <ul class="ticks"><li>{{p1_b1}}</li><li>{{p1_b2}}</li><li>{{p1_b3}}</li></ul>
          <details class="acc">
            <summary>{{spec}}</summary>
            <table class="spec"><tbody>
              <tr><th>{{s1}}</th><td>{{s1v}}</td></tr><tr><th>{{s2}}</th><td>{{s2v}}</td></tr><tr><th>{{s3}}</th><td>{{s3v}}</td></tr>
              <tr><th>{{s4}}</th><td>{{s4v}}</td></tr><tr><th>{{s5}}</th><td>{{s5v}}</td></tr><tr><th>{{s6}}</th><td>{{s6v}}</td></tr>
              <tr><th>{{s7}}</th><td>{{s7v}}</td></tr>
            </tbody></table>
            <p class="note">{{s_note}}</p>
          </details>
          <div class="cta-row">
            <a class="btn btn-primary" href="#contact" data-enquiry="quotation" data-product="ST25">{{cta_quote}}</a>
            <a class="btn btn-secondary" href="#contact" data-enquiry="samples" data-product="ST25">{{cta_samples}}</a>
          </div>
          {{retail_block}}
        </div>
      </article>

      <article class="pcard" data-flag="showJasmineSpec" data-review="Specification copied from the quotation template (Jasmine 5% broken). Confirm the variety, figures and how it differs from ST25.">
        <div class="pcard-media pcard-media-alt" aria-hidden="true">
          <svg><use href="#i-grain"/></svg><span class="pct">5%</span><span class="pct-l">{{p2_pct}}</span>
        </div>
        <div class="pcard-body">
          <span class="tag">{{p2_tag}}</span>
          <h3>{{p2_t}}</h3>
          <p>{{p2_p}}</p>
          <ul class="ticks"><li>{{p2_b1}}</li><li>{{p2_b2}}</li><li>{{p2_b3}}</li></ul>
          <details class="acc">
            <summary>{{spec}}</summary>
            <table class="spec"><tbody>
              <tr><th>{{j1}}</th><td>{{j1v}}</td></tr><tr><th>{{j2}}</th><td>{{j2v}}</td></tr><tr><th>{{j3}}</th><td>{{j3v}}</td></tr>
              <tr><th>{{j4}}</th><td>{{j4v}}</td></tr><tr><th>{{j5}}</th><td>{{j5v}}</td></tr><tr><th>{{j6}}</th><td>{{j6v}}</td></tr>
              <tr><th>{{j7}}</th><td>{{j7v}}</td></tr><tr><th>{{j8}}</th><td>{{j8v}}</td></tr><tr><th>{{j9}}</th><td>{{j9v}}</td></tr>
              <tr><th>{{j10}}</th><td>{{j10v}}</td></tr>
            </tbody></table>
            <p class="note">{{p2_note}}</p>
          </details>
          <div class="cta-row">
            <a class="btn btn-primary" href="#contact" data-enquiry="quotation" data-product="Jasmine 5%">{{cta_quote}}</a>
            <a class="btn btn-secondary" href="#contact" data-enquiry="samples" data-product="Jasmine 5%">{{cta_samples}}</a>
          </div>
        </div>
      </article>
    </div>
  </div>
</section>

<!-- 03 WHY THIEN LOC KHANG -->
<section class="section section-tint" id="about">
  <div class="wrap">
    <header class="sec-head sec-head-wide"><h2>{{w_h2}}</h2><p>{{w_sub}}</p></header>
    <ul class="cards-4">
      <li class="icard"><span class="ico"><svg><use href="#i-leaf"/></svg></span><h3>{{v1t}}</h3><p>{{v1p}}</p></li>
      <li class="icard"><span class="ico"><svg><use href="#i-lab"/></svg></span><h3>{{v2t}}</h3><p>{{v2p}}</p></li>
      <li class="icard"><span class="ico"><svg><use href="#i-box"/></svg></span><h3>{{v3t}}</h3><p>{{v3p}}</p></li>
      <li class="icard"><span class="ico"><svg><use href="#i-hand"/></svg></span><h3>{{v4t}}</h3><p>{{v4p}}</p></li>
    </ul>
    <p class="legal-line">{{legal_line}}</p>
  </div>
</section>

<!-- 04 QUALITY & PRODUCTION -->
<section class="section" id="quality">
  <div class="wrap">
    <header class="sec-head"><h2>{{q_h2}}</h2><p>{{q_sub}}</p></header>
    <div class="cards-2 cards-stretch">
      <article class="panel">
        <h3>{{qa_t}}</h3>
        <p>{{qa_p}}</p>
        <div class="gallery" data-review="Photos from the 'Production facility' folder. Confirm they show the partner mill and may be published.">
          <figure class="g-big"><img src="{{root}}assets/img/optical-sorter.webp" alt="{{g1a}}" width="1280" height="853" loading="lazy" data-zoom><figcaption>{{g1}}</figcaption></figure>
          <figure><img src="{{root}}assets/img/mill-1.webp" alt="{{g2a}}" width="1280" height="853" loading="lazy" data-zoom><figcaption>{{g2}}</figcaption></figure>
          <figure><img src="{{root}}assets/img/mill-2.webp" alt="{{g3a}}" width="1280" height="853" loading="lazy" data-zoom><figcaption>{{g3}}</figcaption></figure>
        </div>
        <p class="note">{{qa_note}}</p>
      </article>
      <article class="panel">
        <h3>{{qb_t}}</h3>
        <ul class="records">
          <li data-flag="showLabResults"><span class="ico"><svg><use href="#i-lab"/></svg></span><div><b>{{r1}}</b><span>{{r1s}}</span></div></li>
          <li><span class="ico"><svg><use href="#i-barcode"/></svg></span><div><b>{{r2}}</b><a href="https://verify.gs1.gov.vn/01/08938562986017" target="_blank" rel="noopener">{{r2s}}</a></div></li>
          <li><span class="ico"><svg><use href="#i-doc"/></svg></span><div><b>{{r3}}</b><span>{{r3s}}</span></div></li>
          <li data-flag="showFoodSafetyCert" data-review="Certificate 129/2023/NNPTNT-LAN (14 Jul 2023) may have expired. Confirm before switching on."><span class="ico"><svg><use href="#i-doc"/></svg></span><div><b>{{r4}}</b><span>129/2023/NNPTNT-LAN</span></div></li>
        </ul>
        <p class="docs-label">{{m_docs}}</p>
        <div class="docthumbs">
          <button type="button" data-doc="{{root}}assets/img/docs/doc-lab-report-1.webp"><img src="{{root}}assets/img/docs/doc-lab-report-1-thumb.webp" alt="" width="360" height="511" loading="lazy"><span>{{dc1}}</span></button>
          <button type="button" data-doc="{{root}}assets/img/docs/doc-lab-report-2.webp"><img src="{{root}}assets/img/docs/doc-lab-report-2-thumb.webp" alt="" width="360" height="511" loading="lazy"><span>{{dc2}}</span></button>
          <button type="button" data-doc="{{root}}assets/img/docs/doc-gs1-certificate.webp"><img src="{{root}}assets/img/docs/doc-gs1-certificate-thumb.webp" alt="" width="360" height="466" loading="lazy"><span>{{dc3}}</span></button>
          <button type="button" data-doc="{{root}}assets/img/docs/doc-self-declaration.webp"><img src="{{root}}assets/img/docs/doc-self-declaration-thumb.webp" alt="" width="360" height="466" loading="lazy"><span>{{dc4}}</span></button>
        </div>
        <button type="button" class="text-link" data-open="records">{{q_more}}</button>
      </article>
    </div>
  </div>
</section>

<!-- 05 SOLUTIONS -->
<section class="section section-dark" id="solutions">
  <div class="wrap">
    <header class="sec-head"><h2>{{s_h2}}</h2><p>{{s_sub}}</p></header>
    <ul class="cards-4">
      <li class="icard icard-dark"><span class="ico"><svg><use href="#i-ship"/></svg></span><h3>{{so1t}}</h3><p>{{so1p}}</p></li>
      <li class="icard icard-dark"><span class="ico"><svg><use href="#i-store"/></svg></span><h3>{{so2t}}</h3><p>{{so2p}}</p></li>
      <li class="icard icard-dark"><span class="ico"><svg><use href="#i-bowl"/></svg></span><h3>{{so3t}}</h3><p>{{so3p}}</p></li>
      <li class="icard icard-dark"><span class="ico"><svg><use href="#i-gift"/></svg></span><h3>{{so4t}}</h3><p>{{so4p}}</p></li>
    </ul>
  </div>
</section>

<!-- 06 PROCESS + FAQ -->
<section class="section" id="process">
  <div class="wrap">
    <header class="sec-head"><h2>{{pr_h2}}</h2><p>{{pr_sub}}</p></header>
    <ol class="steps">
      <li><b>1</b><h3>{{st1t}}</h3><p>{{st1p}}</p></li>
      <li><b>2</b><h3>{{st2t}}</h3><p>{{st2p}}</p></li>
      <li><b>3</b><h3>{{st3t}}</h3><p>{{st3p}}</p></li>
      <li><b>4</b><h3>{{st4t}}</h3><p>{{st4p}}</p></li>
    </ol>
    <div class="faq">
      <h3 class="faq-title">{{faq_h2}}</h3>
      <details><summary>{{f1q}}</summary><p>{{f1a}}</p></details>
      <details><summary>{{f2q}}</summary><p>{{f2a}}</p></details>
      <details><summary>{{f3q}}</summary><p>{{f3a}}</p></details>
      <details><summary>{{f4q}}</summary><p>{{f4a}}</p></details>
    </div>
  </div>
</section>

<!-- 07 CONTACT -->
<section class="section section-tint" id="contact">
  <div class="wrap contact-grid">
    <div class="contact-info">
      <h2>{{c_h2}}</h2>
      <p>{{c_sub}}</p>
      <ul class="contact-list">
        <li><span>{{c_email}}</span><a data-cfg-href="mailto:{contact.email}" data-cfg-text="contact.email" href="mailto:linhnhk514@gmail.com">linhnhk514@gmail.com</a></li>
        <li><span>{{c_phone}}</span><a data-cfg-href="tel:{contact.phoneHref}" data-cfg-text="contact.phoneDisplay" href="tel:+84983050104">+84 983 050 104</a></li>
        <li id="wa-li" hidden><span>WhatsApp</span><a id="wa-link" href="#" rel="noopener" target="_blank">{{c_wa_chat}}</a></li>
        <li><span>{{c_hq}}</span><span id="addr">{{c_hq_v}}</span></li>
      </ul>
    </div>
    <form class="enq" id="enquiry-form" novalidate
      data-msg-required="{{msg_required}}" data-msg-sending="{{msg_sending}}" data-msg-ok="{{msg_ok}}" data-msg-err="{{msg_err}}" data-msg-mailto="{{msg_mailto}}" data-msg-copied="{{copied}}">
      <label class="field"><span>{{f_type}}</span>
        <select name="type" id="f-type">
          <option value="quotation">{{o_quote}}</option><option value="samples">{{o_samples}}</option>
          <option value="partnership">{{o_partner}}</option><option value="other">{{o_other}}</option>
        </select>
      </label>
      <div class="field-row">
        <label class="field"><span>{{f_name}}</span><input name="name" type="text" autocomplete="name" required></label>
        <label class="field"><span>{{f_company}}</span><input name="company" type="text" autocomplete="organization" required></label>
      </div>
      <div class="field-row">
        <label class="field"><span>{{f_email}}</span><input name="email" type="email" autocomplete="email" required></label>
        <label class="field"><span>{{f_phone}}</span><input name="phone" type="tel" autocomplete="tel"></label>
      </div>
      <label class="field"><span>{{f_product}}</span>
        <select name="product" id="f-product">
          <option value="">{{o_choose}}</option><option value="ST25">{{p1_t}}</option>
          <option value="Jasmine 5%" data-flag="showJasmineSpec">{{p2_t}}</option><option value="Custom">{{o_custom}}</option>
        </select>
      </label>
      <div class="field-row" id="quote-extra">
        <label class="field"><span>{{f_volume}}</span><input name="volume" type="text" placeholder="{{f_volume_ph}}"></label>
        <label class="field"><span>{{f_dest}}</span><input name="destination" type="text"></label>
      </div>
      <label class="field"><span>{{f_msg}}</span><textarea name="message" rows="4" required placeholder="{{f_msg_ph}}"></textarea></label>
      <input class="hp" type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
      <label class="check"><input type="checkbox" name="consent" required><span>{{f_consent}}</span></label>
      <div class="form-foot">
        <button class="btn btn-primary" type="submit">{{f_submit}}</button>
        <p class="form-msg" id="form-msg" role="status" aria-live="polite"></p>
      </div>
      <div class="fallback" id="fallback" hidden>
        <textarea id="fallback-text" rows="6" readonly aria-label="{{copy}}"></textarea>
        <button class="btn btn-secondary btn-sm" type="button" id="fallback-copy">{{copy}}</button>
      </div>
    </form>
  </div>
</section>
</main>

<footer class="site-footer">
  <div class="wrap foot-grid">
    <div>
      <div class="brand brand-foot"><img src="{{root}}assets/img/emblem.png" alt="" width="46" height="32"><span class="brand-text"><b>{{brand}}</b></span></div>
      <p>{{ft_legal}}<br><small>{{ft_legal2}}</small><br>{{ft_no}}: <span data-cfg-text="company.enterpriseNo">0111026839</span></p>
    </div>
    <nav aria-label="{{nav_label}}">
      <a href="#products">{{nav1}}</a><a href="#about">{{nav2}}</a><a href="#quality">{{nav3}}</a><a href="#process">{{nav4}}</a><a href="#contact">{{nav5}}</a>
    </nav>
    <div class="foot-contact">
      <a data-cfg-href="mailto:{contact.email}" data-cfg-text="contact.email" href="mailto:linhnhk514@gmail.com">linhnhk514@gmail.com</a>
      <a data-cfg-href="tel:{contact.phoneHref}" data-cfg-text="contact.phoneDisplay" href="tel:+84983050104">+84 983 050 104</a>
      <span>{{c_hq_v}}</span>
      {{shop_link}}
    </div>
  </div>
  <div class="wrap foot-base">
    <span>© <span id="year">2026</span> {{brand}}</span>
    <button type="button" class="link-btn" data-open="privacy">{{ft_privacy}}</button>
  </div>
</footer>

<dialog id="records" class="modal" aria-labelledby="records-t">
  <form method="dialog"><button class="modal-close" aria-label="{{close}}">×</button></form>
  <h2 id="records-t">{{m_t}}</h2>
  <div data-flag="showLabResults">
    <table class="spec">
      <thead><tr><th>{{m_param}}</th><th>{{m_res}}</th></tr></thead>
      <tbody>
        <tr><th>{{l1}}</th><td>{{l1v}}</td></tr><tr><th>{{l2}}</th><td>{{l2v}}</td></tr><tr><th>{{l3}}</th><td>{{l3v}}</td></tr><tr><th>{{l4}}</th><td>{{l4v}}</td></tr>
        <tr><th>{{l5}}</th><td>{{nd}}</td></tr><tr><th>{{l6}}</th><td>{{nd}}</td></tr><tr><th>{{l7}}</th><td>{{nd}}</td></tr>
      </tbody>
    </table>
  </div>
  <p class="note">{{m_cond}}</p>
  <div class="gs1"><img src="{{root}}assets/img/gs1-qr.webp" alt="{{m_qr_alt}}" width="600" height="600" loading="lazy"><p>{{m_gs1}}</p></div>
</dialog>

<dialog id="privacy" class="modal modal-sm" aria-labelledby="privacy-t">
  <form method="dialog"><button class="modal-close" aria-label="{{close}}">×</button></form>
  <h2 id="privacy-t">{{pv_t}}</h2>
  <p>{{pv_1}}</p>
  <p>{{pv_2}}</p>
</dialog>

<dialog id="lightbox" class="modal lightbox" aria-label="{{viewer}}">
  <form method="dialog"><button class="modal-close" aria-label="{{close}}">×</button></form>
  <img id="lb-img" src="" alt="">
  <p id="lb-cap"></p>
</dialog>

<script src="{{root}}assets/js/config.js"></script>
<script src="{{root}}assets/js/main.js"></script>
</body>
</html>
"""


def stamp(html):
    """Add ?v=<content hash> to CSS/JS links so browsers never mix new HTML with old files."""
    def add(m):
        f = ROOT / "assets" / m.group(2)
        return m.group(1) + m.group(2) + "?v=" + hashlib.sha1(f.read_bytes()).hexdigest()[:8] + '"'
    return re.sub(r'((?:href|src)="(?:\.\./)?assets/)((?:css|js)/[\w.-]+)(?:\?v=\w+)?"', add, html)


def render(t):
    t = dict(t)
    no = "0111026839"
    t["legal_line"] = t["legal_line"].replace("{no}", no)
    if t["lang"] == "vi":
        t["lang_switch"] = '<span aria-current="true">VI</span><a href="en/" hreflang="en" lang="en">EN</a>'
    else:
        t["lang_switch"] = '<a href="../" hreflang="vi" lang="vi">VI</a><span aria-current="true">EN</span>'
    t["retail_block"] = f'<p class="retail">{t["retail"]}</p>' if t["retail"] else ""
    t["shop_link"] = f'<a href="shop/" class="foot-shop">{t["ft_shop"]}</a>' if t["ft_shop"] else ""
    out = TEMPLATE
    for k, v in t.items():
        out = out.replace("{{" + k + "}}", v)
    out = stamp(out)
    left = [s for s in out.split("{{")[1:]]
    if left:
        raise SystemExit("Missing text for: " + ", ".join(sorted({s.split('}}')[0] for s in left})))
    return out


if __name__ == "__main__":
    missing = set(VI) ^ set(EN)
    if missing:
        raise SystemExit("VI and EN lists differ: " + ", ".join(sorted(missing)))
    (ROOT / "index.html").write_text(render(VI), encoding="utf-8")
    (ROOT / "en").mkdir(exist_ok=True)
    (ROOT / "en" / "index.html").write_text(render(EN), encoding="utf-8")
    shop = ROOT / "shop" / "index.html"
    shop.write_text(stamp(shop.read_text(encoding="utf-8")), encoding="utf-8")
    print("Built public/index.html (VI), public/en/index.html (EN); stamped public/shop/index.html")
