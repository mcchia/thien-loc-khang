#!/usr/bin/env python3
"""
Builds the two company pages from ONE layout and TWO text lists:

    public/index.html     Vietnamese (main page)
    public/en/index.html  English

Each page is entirely in one language. To change wording: edit VI or EN below,
run  python3 tools/build_pages.py  and commit. Contact details, flags and the
form endpoint stay in public/assets/js/config.js.

Content rules (checked by tools/qc_copy.py):
- Only facts backed by the company's documents. The only product is
  Gạo thơm ST25 Lộc Khang (self-declaration 01/THIENLOCKHANG/2025).
- The mill is a partner mill: never call it "our factory".
- Lab results apply to the tested sample; a self-declaration is not a certification.
- No tax code, address or founding year on the company pages.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "public"
SITE = "https://thienlockhang.pages.dev/"

# --------------------------------------------------------------------------
# VIETNAMESE
# --------------------------------------------------------------------------
VI = dict(
    lang="vi", root="", self_url=SITE,
    title="Thiên Lộc Khang | Gạo thơm ST25 cho doanh nghiệp",
    desc="Gạo thơm ST25 Lộc Khang cho nhà phân phối, bán lẻ, dịch vụ ăn uống và doanh nghiệp. Có phiếu kiểm nghiệm độc lập, đóng gói theo yêu cầu.",
    og_locale="vi_VN",
    skip="Chuyển đến nội dung", home="Trang chủ Thiên Lộc Khang", menu="Mở menu", lang_label="Ngôn ngữ", nav_label="Điều hướng chính",
    brand="Thiên Lộc Khang", brand_sub="Gạo thơm ST25",
    nav1="Sản phẩm", nav2="Nhà máy", nav3="Kiểm nghiệm", nav4="Hợp tác", nav5="Liên hệ",
    cta_quote="Yêu cầu báo giá", cta_samples="Yêu cầu mẫu thử",

    # 01 Hero
    hero_h1="Gạo thơm ST25 Lộc Khang<br><em>cho đối tác doanh nghiệp</em>",
    hero_p="100% giống ST25, xay xát trên dây chuyền hiện đại, có phiếu kiểm nghiệm độc lập và đóng gói theo yêu cầu.",
    tb1="Giống gạo đạt giải năm 2019", tb2="Kiểm nghiệm độc lập", tb3="Đóng gói theo yêu cầu",
    hero_alt="Nhà máy xay xát giữa cánh đồng lúa Đồng bằng sông Cửu Long",
    badge="<b>Giống ST25</b> đạt giải Gạo ngon nhất thế giới năm 2019",

    # 02 Product
    p_h2="Gạo thơm ST25 Lộc Khang", p_sub="Hạt dài, cơm dẻo, thơm nhẹ. Phù hợp cho bán lẻ, bếp ăn và quà tặng.",
    p_alt="Túi gạo thơm ST25 Lộc Khang 5 kg",
    p_tag="Sản phẩm chủ lực",
    p_b1="100% giống gạo ST25", p_b2="Túi 1 kg, 5 kg hoặc quy cách theo đơn hàng", p_b3="Hạn sử dụng 12 tháng kể từ ngày sản xuất", p_b4="Có mã vạch GS1 trên từng túi",
    spec="Xem thông số kỹ thuật",
    s1="Thành phần", s1v="100% gạo ST25", s2="Độ ẩm", s2v="Tối đa 14,5%", s3="Tỷ lệ tấm", s3v="Tối đa 5%",
    s4="Quy cách", s4v="Túi 1 kg, 5 kg; khối lượng khác theo yêu cầu", s5="Bao bì", s5v="Túi ghép màng PE, PP, PA đạt chuẩn thực phẩm",
    s6="Hạn sử dụng", s6v="12 tháng kể từ ngày sản xuất", s7="Bảo quản", s7v="Nơi khô ráo, thoáng mát, tránh ánh nắng trực tiếp",
    s_note="Thông số theo công bố trên bao bì.",
    retail='Mua cho gia đình? <a href="shop/">Đặt hàng lẻ online →</a>',

    # 03 About
    a_h2="Đối tác cung ứng gạo ST25",
    a_p="Thiên Lộc Khang đưa gạo ST25 từ Đồng bằng sông Cửu Long đến nhà phân phối, hệ thống bán lẻ và doanh nghiệp, với chất lượng kiểm chứng được và điều kiện cung ứng rõ ràng.",
    a_alt="Nhân viên Thiên Lộc Khang giới thiệu gạo ST25 tại gian hàng hội chợ", a_cap="Gian hàng Thiên Lộc Khang tại hội chợ, tháng 11/2026",
    v1t="Nguồn gạo Việt Nam", v1p="Gạo từ vùng lúa Đồng bằng sông Cửu Long.",
    v2t="Chất lượng kiểm chứng", v2p="Phiếu kiểm nghiệm độc lập, thông số in rõ trên bao bì.",
    v3t="Quy cách linh hoạt", v3p="Đóng gói cho bán lẻ, bán sỉ và đơn hàng doanh nghiệp.",
    v4t="Hợp tác rõ ràng", v4p="Tiêu chuẩn, quy cách và điều kiện thương mại thống nhất bằng văn bản.",

    # 04 Factory
    f_h2="Nhà máy sản xuất", f_sub="Gạo được xay xát và đóng gói tại nhà máy đối tác ở Long An (nay thuộc Tây Ninh), giữa vùng lúa Đồng bằng sông Cửu Long.",
    g1="Máy phân loại quang học SORTEX", g1a="Máy phân loại hạt gạo bằng quang học SORTEX",
    g2="Máy xay xát Bühler", g2a="Dàn máy xay xát Bühler",
    g3="Dây chuyền xát trắng", g3a="Dây chuyền xát trắng và đánh bóng gạo",
    g4="Dây chuyền đánh bóng", g4a="Hàng máy đánh bóng gạo trong nhà xưởng",
    fp1t="Xay xát hiện đại", fp1p="Dây chuyền Bühler xay xát, xát trắng và đánh bóng gạo.",
    fp2t="Phân loại quang học", fp2p="Máy SORTEX loại bỏ hạt lỗi, hạt khác màu, cho hạt gạo đồng đều.",
    fp3t="Bao bì an toàn", fp3p="Túi ghép màng PE, PP, PA đạt chuẩn bao bì thực phẩm.",
    fp4t="Rõ nguồn gốc", fp4p="Tên và địa chỉ cơ sở sản xuất được ghi rõ trong bản tự công bố sản phẩm.",
    fp5t="Cơ sở đủ điều kiện an toàn thực phẩm", fp5p="Giấy chứng nhận số 129/2023/NNPTNT-LAN.",

    # 05 Food safety
    c_h2="Kiểm nghiệm và an toàn thực phẩm", c_sub="Mẫu gạo ST25 Lộc Khang được kiểm nghiệm độc lập tại Viện Kiểm nghiệm và Kiểm định Chất lượng VNTEST.",
    lab_t="Kết quả kiểm nghiệm", lab_meta="Phiếu số DV141810700/01, ngày 23/05/2025",
    st1="98,5%", st1l="Hạt nguyên", st2="1,5%", st2l="Tỷ lệ tấm", st3="11,6%", st3l="Độ ẩm", st4="7,07 g", st4l="Chất đạm / 100 g",
    nd1="Không phát hiện độc tố vi nấm (aflatoxin, ochratoxin A)",
    nd2="Không phát hiện dư lượng 6 hoạt chất thuốc bảo vệ thực vật được kiểm",
    nd3="Không phát hiện vi sinh vật gây bệnh (E. coli, Salmonella)",
    lab_note="Kết quả áp dụng cho mẫu được thử nghiệm. Xem đủ 26 chỉ tiêu trong phiếu gốc.",
    docs_t="Hồ sơ gốc", docs_hint="Bấm vào giấy tờ để xem lớn. Địa chỉ cá nhân đã được che.",
    dc1="Phiếu kiểm nghiệm, trang 1", dc2="Phiếu kiểm nghiệm, trang 2", dc3="Chứng nhận mã số mã vạch GS1", dc4="Bản tự công bố sản phẩm",
    gs1_t="Tự kiểm tra sản phẩm", gs1_p="Quét mã QR để xem hồ sơ sản phẩm trên hệ thống GS1 Việt Nam.", gs1_link="Tra cứu trên GS1 Việt Nam ↗",
    qr_alt="Mã QR tra cứu sản phẩm trên GS1 Việt Nam",
    decl_note="Bản tự công bố sản phẩm do doanh nghiệp lập theo quy định, không phải chứng nhận của bên thứ ba.",

    # 06 Solutions
    s_h2="Giải pháp cung ứng", s_sub="Quy cách và điều kiện cung ứng phù hợp với từng mô hình kinh doanh.",
    s_alt="Gian hàng trưng bày gạo ST25 Lộc Khang túi 5 kg",
    so1t="Phân phối và bán sỉ", so1p="Túi 1 kg, 5 kg có mã vạch, sẵn sàng cho kênh phân phối.",
    so2t="Siêu thị và bán lẻ", so2p="Bao bì in đủ thông tin sản phẩm, mã vạch GS1 tra cứu được.",
    so3t="Nhà hàng và bếp ăn", so3p="Quy cách lớn cho khách sạn, nhà hàng, suất ăn công nghiệp.",
    so4t="Quà tặng doanh nghiệp", so4p="Gạo ST25 cho chương trình phúc lợi và quà Tết số lượng lớn.",

    # 07 Process + FAQ
    pr_h2="Quy trình hợp tác", pr_sub="Bốn bước từ nhu cầu đến giao hàng.",
    st1t="Tiếp nhận nhu cầu", st1p="Xác định số lượng, quy cách và thời gian giao hàng.",
    st2t="Gửi mẫu thử", st2p="Đối tác nấu thử và đánh giá chất lượng gạo.",
    st3t="Báo giá", st3p="Thống nhất giá và điều kiện thương mại bằng văn bản.",
    st4t="Ký kết và giao hàng", st4p="Hoàn thiện hợp đồng, chứng từ và lịch giao hàng.",
    faq_h2="Câu hỏi thường gặp", faq_alt="Nấu thử gạo ST25 Lộc Khang tại gian hàng hội chợ", faq_cap="Nấu thử gạo ST25 tại hội chợ",
    f1q="Số lượng đặt hàng tối thiểu là bao nhiêu?", f1a="Tùy quy cách và nơi giao hàng. Số lượng tối thiểu được ghi rõ trong từng báo giá.",
    f2q="Có thể nhận mẫu thử không?", f2a="Có. Chọn “Yêu cầu mẫu thử” trong biểu mẫu liên hệ, Thiên Lộc Khang sẽ liên hệ để gửi mẫu.",
    f3q="Điều kiện giao hàng như thế nào?", f3a="Đơn trong nước giao theo thỏa thuận. Đơn xuất khẩu được báo giá theo Incoterms® 2020.",
    f4q="Có đóng gói theo quy cách riêng không?", f4a="Có. Ngoài túi 1 kg và 5 kg, có thể đóng gói khối lượng khác theo đơn hàng. Phương án nhãn riêng được trao đổi theo từng trường hợp.",

    # 08 Contact
    ct_h2="Liên hệ hợp tác", ct_sub="Gửi nhu cầu để nhận báo giá hoặc mẫu thử gạo ST25 Lộc Khang.",
    ct_alt="Đội ngũ Thiên Lộc Khang tại gian hàng hội chợ",
    c_email="Email", c_phone="Điện thoại", c_wa_chat="Nhắn tin",
    f_type="Tôi muốn", o_quote="Yêu cầu báo giá", o_samples="Yêu cầu mẫu thử", o_partner="Hợp tác phân phối", o_other="Yêu cầu khác",
    f_name="Họ và tên *", f_company="Tên doanh nghiệp *", f_email="Email *", f_phone="Điện thoại / Zalo",
    f_pack="Quy cách quan tâm", o_choose="Chọn quy cách", o_1kg="Túi 1 kg", o_5kg="Túi 5 kg", o_custom="Quy cách riêng",
    f_volume="Khối lượng dự kiến", f_volume_ph="Ví dụ: 2 tấn mỗi tháng", f_dest="Nơi giao hàng",
    f_msg="Nội dung yêu cầu *", f_msg_ph="Số lượng, thời gian giao hàng, yêu cầu khác…",
    f_consent="Đồng ý cho Thiên Lộc Khang sử dụng thông tin này để phản hồi yêu cầu. *", f_submit="Gửi yêu cầu",
    msg_required="Vui lòng điền các trường bắt buộc và đánh dấu ô đồng ý.", msg_sending="Đang gửi…",
    msg_ok="Cảm ơn Quý đối tác. Thiên Lộc Khang đã nhận yêu cầu và sẽ phản hồi sớm.",
    msg_err="Chưa gửi được. Vui lòng gửi email trực tiếp cho Thiên Lộc Khang.", msg_mailto="Đang mở ứng dụng email để hoàn tất yêu cầu…",

    ft_legal="Công ty TNHH Sản xuất và Thương mại Thiên Lộc Khang", ft_shop="Mua lẻ online →", ft_privacy="Chính sách quyền riêng tư",
    pv_t="Chính sách quyền riêng tư",
    pv_1="Thông tin gửi qua biểu mẫu (họ tên, doanh nghiệp, email, điện thoại và nội dung yêu cầu) chỉ được dùng để phản hồi yêu cầu và trao đổi hợp tác liên quan.",
    pv_2="Thiên Lộc Khang không bán hoặc chia sẻ thông tin này cho bên thứ ba vì mục đích khác. Để xem, sửa hoặc xóa thông tin, Quý đối tác vui lòng gửi email đến địa chỉ trong mục Liên hệ.",
    close="Đóng", viewer="Xem giấy tờ",
)

# --------------------------------------------------------------------------
# ENGLISH
# --------------------------------------------------------------------------
EN = dict(
    lang="en", root="../", self_url=SITE + "en/",
    title="Thien Loc Khang | ST25 Fragrant Rice for Business",
    desc="Loc Khang ST25 fragrant rice for distributors, retailers, food service and corporate buyers. Independently lab-tested, packed to order.",
    og_locale="en_US",
    skip="Skip to content", home="Thien Loc Khang home", menu="Open menu", lang_label="Language", nav_label="Main navigation",
    brand="Thien Loc Khang", brand_sub="ST25 fragrant rice",
    nav1="Product", nav2="Mill", nav3="Lab tests", nav4="Partnership", nav5="Contact",
    cta_quote="Request a quotation", cta_samples="Request samples",

    hero_h1="Loc Khang ST25 fragrant rice<br><em>for business partners</em>",
    hero_p="100% ST25 rice, milled on modern lines, independently lab-tested and packed to your requirements.",
    tb1="Award-winning variety (2019)", tb2="Independently tested", tb3="Packed to order",
    hero_alt="Rice mill among the rice fields of the Mekong Delta",
    badge="<b>The ST25 variety</b> was named World's Best Rice in 2019",

    p_h2="Loc Khang ST25 Fragrant Rice", p_sub="Long grains that cook soft with a light fragrance. Suited to retail, kitchens and gifting.",
    p_alt="Loc Khang ST25 fragrant rice, 5 kg bag",
    p_tag="Flagship product",
    p_b1="100% ST25 variety", p_b2="1 kg and 5 kg bags, or packed to order", p_b3="Shelf life 12 months from production", p_b4="GS1 barcode on every bag",
    spec="View specifications",
    s1="Ingredient", s1v="100% ST25 rice", s2="Moisture", s2v="Max 14.5%", s3="Broken grains", s3v="Max 5%",
    s4="Packs", s4v="1 kg and 5 kg bags; other weights on request", s5="Packaging", s5v="Food-grade PE, PP and PA laminated bag",
    s6="Shelf life", s6v="12 months from production date", s7="Storage", s7v="Dry, cool place away from direct sunlight",
    s_note="Values as declared on the pack.",
    retail="",

    a_h2="Your ST25 rice supply partner",
    a_p="Thien Loc Khang brings ST25 rice from the Mekong Delta to distributors, retailers and businesses, with verifiable quality and clear supply terms.",
    a_alt="Thien Loc Khang staff presenting ST25 rice at a trade fair stand", a_cap="Thien Loc Khang stand at a trade fair, November 2026",
    v1t="Vietnamese origin", v1p="Rice from the Mekong Delta growing region.",
    v2t="Verified quality", v2p="Independent lab report; specifications printed on every bag.",
    v3t="Flexible packing", v3p="Packs for retail, wholesale and corporate orders.",
    v4t="Clear terms", v4p="Standards, packing and commercial terms agreed in writing.",

    f_h2="The mill", f_sub="The rice is milled and packed at a partner mill in Long An (now Tay Ninh province), in the Mekong Delta rice region.",
    g1="SORTEX optical sorter", g1a="SORTEX optical rice sorter",
    g2="Bühler milling machines", g2a="Row of Bühler rice milling machines",
    g3="Whitening line", g3a="Rice whitening and polishing line",
    g4="Polishing line", g4a="Rice polishing machines in the mill",
    fp1t="Modern milling", fp1p="Bühler lines for milling, whitening and polishing.",
    fp2t="Optical sorting", fp2p="SORTEX sorters remove defective and off-colour grains for an even look.",
    fp3t="Safe packaging", fp3p="Food-grade PE, PP and PA laminated bags.",
    fp4t="Clear origin", fp4p="The producing mill's name and address are stated in the product self-declaration.",
    fp5t="Food-safety certified facility", fp5p="Certificate No. 129/2023/NNPTNT-LAN.",

    c_h2="Lab tests and food safety", c_sub="A sample of Loc Khang ST25 was tested independently by the VNTEST Institute for Quality Testing and Inspection.",
    lab_t="Lab results", lab_meta="Report No. DV141810700/01, 23 May 2025",
    st1="98.5%", st1l="Whole grain", st2="1.5%", st2l="Broken grain", st3="11.6%", st3l="Moisture", st4="7.07 g", st4l="Protein / 100 g",
    nd1="No mycotoxins detected (aflatoxins, ochratoxin A)",
    nd2="No residues detected for the 6 pesticides tested",
    nd3="No pathogens detected (E. coli, Salmonella)",
    lab_note="Results apply to the tested sample. All 26 parameters are in the original report.",
    docs_t="Original documents", docs_hint="Click a document to enlarge (documents are in Vietnamese). Personal addresses are blurred.",
    dc1="Test report, page 1", dc2="Test report, page 2", dc3="GS1 barcode certificate", dc4="Product self-declaration",
    gs1_t="Verify the product", gs1_p="Scan the QR code to see the product record on GS1 Vietnam.", gs1_link="Look up on GS1 Vietnam ↗",
    qr_alt="QR code to look up the product on GS1 Vietnam",
    decl_note="The product self-declaration is made by the company as required by law; it is not a third-party certification.",

    s_h2="Supply solutions", s_sub="Packing and supply terms matched to your business model.",
    s_alt="Trade fair display of Loc Khang ST25 rice in 5 kg bags",
    so1t="Distribution and wholesale", so1p="Barcoded 1 kg and 5 kg bags, ready for distribution.",
    so2t="Supermarkets and retail", so2p="Fully labelled packs with a verifiable GS1 barcode.",
    so3t="Restaurants and canteens", so3p="Larger packs for hotels, restaurants and catering.",
    so4t="Corporate gifts", so4p="ST25 rice for staff welfare and Lunar New Year gift programmes.",

    pr_h2="How we work together", pr_sub="Four steps from requirement to delivery.",
    st1t="Requirement", st1p="Quantity, packing and delivery timing.",
    st2t="Samples", st2p="You cook and assess the rice yourself.",
    st3t="Quotation", st3p="Price and commercial terms agreed in writing.",
    st4t="Contract and delivery", st4p="Contract, documents and delivery schedule.",
    faq_h2="Frequently asked questions", faq_alt="Cooking Loc Khang ST25 rice for tasting at a trade fair stand", faq_cap="Tasting ST25 at a trade fair",
    f1q="What is the minimum order quantity?", f1a="It depends on packing and destination, and is stated in each quotation.",
    f2q="Can we receive samples?", f2a="Yes. Choose “Request samples” in the contact form and Thien Loc Khang will arrange them with you.",
    f3q="What delivery terms do you offer?", f3a="Domestic delivery is arranged by agreement. Export orders are quoted under Incoterms® 2020.",
    f4q="Can you pack to our specification?", f4a="Yes. Besides 1 kg and 5 kg bags, other weights can be packed per order. Private-label options are discussed case by case.",

    ct_h2="Partner with us", ct_sub="Send your requirements for a quotation or samples of Loc Khang ST25.",
    ct_alt="The Thien Loc Khang team at a trade fair stand",
    c_email="Email", c_phone="Phone", c_wa_chat="Chat",
    f_type="I would like to", o_quote="Request a quotation", o_samples="Request samples", o_partner="Discuss distribution", o_other="Other enquiry",
    f_name="Full name *", f_company="Company *", f_email="Email *", f_phone="Phone / WhatsApp",
    f_pack="Packing of interest", o_choose="Select packing", o_1kg="1 kg bag", o_5kg="5 kg bag", o_custom="Custom packing",
    f_volume="Estimated volume", f_volume_ph="e.g. 2 tonnes a month", f_dest="Delivery location",
    f_msg="Your request *", f_msg_ph="Quantity, delivery timing, other requirements…",
    f_consent="I agree that Thien Loc Khang may use this information to respond to my request. *", f_submit="Send request",
    msg_required="Please complete the required fields and tick the consent box.", msg_sending="Sending…",
    msg_ok="Thank you. Thien Loc Khang has received your request and will reply shortly.",
    msg_err="Your request could not be sent. Please email Thien Loc Khang directly.", msg_mailto="Opening your email application to complete the request…",

    ft_legal="Thien Loc Khang Production and Trading Co., Ltd", ft_shop="", ft_privacy="Privacy notice",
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
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700&family=Fraunces:opsz,wght@9..144,500;9..144,600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{{root}}assets/css/styles.css">
<script type="application/ld+json">
{"@context":"https://schema.org","@type":"Organization","name":"Thiên Lộc Khang","url":"https://thienlockhang.pages.dev/","logo":"https://thienlockhang.pages.dev/assets/img/emblem.png","email":"linhnhk514@gmail.com"}
</script>
</head>
<body>
<a class="skip" href="#main">{{skip}}</a>
<svg width="0" height="0" style="position:absolute" aria-hidden="true">
  <symbol id="i-leaf" viewBox="0 0 24 24"><path d="M5 19c0-8 5-13 14-14-1 9-6 14-14 14Zm0 0 7-7" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></symbol>
  <symbol id="i-lab" viewBox="0 0 24 24"><path d="M9 3h6M10 3v6l-5 9a2 2 0 0 0 1.8 3h10.4A2 2 0 0 0 19 18l-5-9V3M7.5 14h9" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></symbol>
  <symbol id="i-box" viewBox="0 0 24 24"><path d="m12 3 8 4v10l-8 4-8-4V7l8-4ZM4 7l8 4 8-4M12 11v10" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></symbol>
  <symbol id="i-hand" viewBox="0 0 24 24"><path d="m3 12 4-4 4 2 3-2 7 5-4 4M7 8l-4 4 5 5 2-1 2 2 2-1 1 1M11 10l-2 2a1.5 1.5 0 0 0 2 2l2-1" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></symbol>
  <symbol id="i-truck" viewBox="0 0 24 24"><path d="M3 6h11v10H3zM14 10h4l3 3v3h-7M7 19a2 2 0 1 0 0-4 2 2 0 0 0 0 4Zm10 0a2 2 0 1 0 0-4 2 2 0 0 0 0 4Z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/></symbol>
  <symbol id="i-store" viewBox="0 0 24 24"><path d="M4 9 5.5 4h13L20 9M4 9h16M4 9a2.7 2.7 0 0 0 5.3 0 2.7 2.7 0 0 0 5.4 0A2.7 2.7 0 0 0 20 9M5 12v8h14v-8M10 20v-5h4v5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></symbol>
  <symbol id="i-bowl" viewBox="0 0 24 24"><path d="M3 11h18a9 9 0 0 1-18 0ZM8 7c0-1 1-1 1-2M12 7c0-1 1-1 1-2M16 7c0-1 1-1 1-2" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></symbol>
  <symbol id="i-gift" viewBox="0 0 24 24"><path d="M4 10h16v10H4zM3 7h18v3H3zM12 7v13M12 7c-2-4-6-3-5 0M12 7c2-4 6-3 5 0" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></symbol>
  <symbol id="i-gear" viewBox="0 0 24 24"><circle cx="12" cy="12" r="3" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M4.9 19.1 7 17M17 7l2.1-2.1" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></symbol>
  <symbol id="i-eye" viewBox="0 0 24 24"><path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12Z" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="12" cy="12" r="3" fill="none" stroke="currentColor" stroke-width="1.8"/></symbol>
  <symbol id="i-shield" viewBox="0 0 24 24"><path d="M12 3 5 6v6c0 4.5 3 7.5 7 9 4-1.5 7-4.5 7-9V6l-7-3Zm-3 9 2 2 4-4" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></symbol>
  <symbol id="i-pin" viewBox="0 0 24 24"><path d="M12 21s-7-6.5-7-12a7 7 0 0 1 14 0c0 5.5-7 12-7 12Z" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="12" cy="9" r="2.5" fill="none" stroke="currentColor" stroke-width="1.8"/></symbol>
  <symbol id="i-check" viewBox="0 0 24 24"><path d="m5 12.5 4.5 4.5L19 7.5" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></symbol>
  <symbol id="i-award" viewBox="0 0 24 24"><circle cx="12" cy="9" r="5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="m9 13.5-1.5 7L12 18l4.5 2.5-1.5-7" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/></symbol>
</svg>

<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="#top" aria-label="{{home}}">
      <img src="{{root}}assets/img/emblem.png" alt="" width="46" height="32">
      <span class="brand-text"><b>{{brand}}</b><small>{{brand_sub}}</small></span>
    </a>
    <nav class="nav" id="nav" aria-label="{{nav_label}}">
      <a href="#product">{{nav1}}</a>
      <a href="#mill">{{nav2}}</a>
      <a href="#lab">{{nav3}}</a>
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
        <li><svg><use href="#i-award"/></svg>{{tb1}}</li>
        <li><svg><use href="#i-lab"/></svg>{{tb2}}</li>
        <li><svg><use href="#i-box"/></svg>{{tb3}}</li>
      </ul>
    </div>
    <figure class="hero-visual">
      <img src="{{root}}assets/img/facility-aerial.webp" alt="{{hero_alt}}" width="1290" height="955" fetchpriority="high">
      <figcaption class="hero-badge"><svg><use href="#i-award"/></svg><span>{{badge}}</span></figcaption>
    </figure>
  </div>
</section>

<!-- 02 PRODUCT -->
<section class="section" id="product">
  <div class="wrap">
    <header class="sec-head"><h2>{{p_h2}}</h2><p>{{p_sub}}</p></header>
    <article class="product">
      <div class="product-media"><img src="{{root}}assets/img/pack-front.webp" alt="{{p_alt}}" width="769" height="1280" loading="lazy"></div>
      <div class="product-body">
        <span class="tag">{{p_tag}}</span>
        <ul class="ticks"><li>{{p_b1}}</li><li>{{p_b2}}</li><li>{{p_b3}}</li><li>{{p_b4}}</li></ul>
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
          <a class="btn btn-primary" href="#contact" data-enquiry="quotation">{{cta_quote}}</a>
          <a class="btn btn-secondary" href="#contact" data-enquiry="samples">{{cta_samples}}</a>
        </div>
        {{retail_block}}
      </div>
    </article>
  </div>
</section>

<!-- 03 ABOUT -->
<section class="section section-tint" id="about">
  <div class="wrap split">
    <figure class="split-media">
      <img src="{{root}}assets/img/booth-staff.webp" alt="{{a_alt}}" width="900" height="1200" loading="lazy" data-review="People are shown. Confirm they agree to appear on the website.">
      <figcaption>{{a_cap}}</figcaption>
    </figure>
    <div>
      <h2>{{a_h2}}</h2>
      <p class="split-lead">{{a_p}}</p>
      <ul class="cards-2x2">
        <li class="icard"><span class="ico"><svg><use href="#i-leaf"/></svg></span><h3>{{v1t}}</h3><p>{{v1p}}</p></li>
        <li class="icard"><span class="ico"><svg><use href="#i-lab"/></svg></span><h3>{{v2t}}</h3><p>{{v2p}}</p></li>
        <li class="icard"><span class="ico"><svg><use href="#i-box"/></svg></span><h3>{{v3t}}</h3><p>{{v3p}}</p></li>
        <li class="icard"><span class="ico"><svg><use href="#i-hand"/></svg></span><h3>{{v4t}}</h3><p>{{v4p}}</p></li>
      </ul>
    </div>
  </div>
</section>

<!-- 04 MILL -->
<section class="section" id="mill">
  <div class="wrap">
    <header class="sec-head"><h2>{{f_h2}}</h2><p>{{f_sub}}</p></header>
    <div class="mill">
      <div class="gallery" data-review="Photos from the 'Production facility' folder. Confirm they show the partner mill and may be published.">
        <figure class="g-big"><img src="{{root}}assets/img/optical-sorter.webp" alt="{{g1a}}" width="1280" height="853" loading="lazy" data-zoom><figcaption>{{g1}}</figcaption></figure>
        <figure><img src="{{root}}assets/img/mill-1.webp" alt="{{g2a}}" width="1280" height="853" loading="lazy" data-zoom><figcaption>{{g2}}</figcaption></figure>
        <figure><img src="{{root}}assets/img/mill-2.webp" alt="{{g3a}}" width="1280" height="853" loading="lazy" data-zoom><figcaption>{{g3}}</figcaption></figure>
        <figure class="g-wide"><img src="{{root}}assets/img/mill-3.webp" alt="{{g4a}}" width="1280" height="853" loading="lazy" data-zoom><figcaption>{{g4}}</figcaption></figure>
      </div>
      <ul class="points">
        <li><span class="ico"><svg><use href="#i-gear"/></svg></span><div><h3>{{fp1t}}</h3><p>{{fp1p}}</p></div></li>
        <li><span class="ico"><svg><use href="#i-eye"/></svg></span><div><h3>{{fp2t}}</h3><p>{{fp2p}}</p></div></li>
        <li><span class="ico"><svg><use href="#i-shield"/></svg></span><div><h3>{{fp3t}}</h3><p>{{fp3p}}</p></div></li>
        <li><span class="ico"><svg><use href="#i-pin"/></svg></span><div><h3>{{fp4t}}</h3><p>{{fp4p}}</p></div></li>
        <li data-flag="showFoodSafetyCert" data-review="Certificate 129/2023/NNPTNT-LAN (14 Jul 2023) may have expired. Confirm it is valid before switching on."><span class="ico"><svg><use href="#i-shield"/></svg></span><div><h3>{{fp5t}}</h3><p>{{fp5p}}</p></div></li>
      </ul>
    </div>
  </div>
</section>

<!-- 05 LAB TESTS & FOOD SAFETY -->
<section class="section section-tint" id="lab">
  <div class="wrap">
    <header class="sec-head"><h2>{{c_h2}}</h2><p>{{c_sub}}</p></header>
    <div class="cards-2 cards-stretch">
      <article class="panel" data-flag="showLabResults">
        <h3>{{lab_t}}</h3>
        <p class="meta">{{lab_meta}}</p>
        <div class="stats">
          <div><b>{{st1}}</b><span>{{st1l}}</span></div><div><b>{{st2}}</b><span>{{st2l}}</span></div>
          <div><b>{{st3}}</b><span>{{st3l}}</span></div><div><b>{{st4}}</b><span>{{st4l}}</span></div>
        </div>
        <ul class="checks">
          <li><svg><use href="#i-check"/></svg>{{nd1}}</li><li><svg><use href="#i-check"/></svg>{{nd2}}</li><li><svg><use href="#i-check"/></svg>{{nd3}}</li>
        </ul>
        <p class="note">{{lab_note}}</p>
      </article>
      <article class="panel">
        <h3>{{docs_t}}</h3>
        <p class="meta">{{docs_hint}}</p>
        <div class="docthumbs">
          <button type="button" data-doc="{{root}}assets/img/docs/doc-lab-report-1.webp"><img src="{{root}}assets/img/docs/doc-lab-report-1-thumb.webp" alt="" width="360" height="511" loading="lazy"><span>{{dc1}}</span></button>
          <button type="button" data-doc="{{root}}assets/img/docs/doc-lab-report-2.webp"><img src="{{root}}assets/img/docs/doc-lab-report-2-thumb.webp" alt="" width="360" height="511" loading="lazy"><span>{{dc2}}</span></button>
          <button type="button" data-doc="{{root}}assets/img/docs/doc-gs1-certificate.webp"><img src="{{root}}assets/img/docs/doc-gs1-certificate-thumb.webp" alt="" width="360" height="466" loading="lazy"><span>{{dc3}}</span></button>
          <button type="button" data-doc="{{root}}assets/img/docs/doc-self-declaration.webp"><img src="{{root}}assets/img/docs/doc-self-declaration-thumb.webp" alt="" width="360" height="466" loading="lazy"><span>{{dc4}}</span></button>
        </div>
        <div class="gs1">
          <img src="{{root}}assets/img/gs1-qr.webp" alt="{{qr_alt}}" width="600" height="600" loading="lazy">
          <div><b>{{gs1_t}}</b><p>{{gs1_p}}</p><a class="text-link" href="https://verify.gs1.gov.vn/01/08938562986017" target="_blank" rel="noopener">{{gs1_link}}</a></div>
        </div>
        <p class="note">{{decl_note}}</p>
      </article>
    </div>
  </div>
</section>

<!-- 06 SOLUTIONS -->
<section class="section section-dark" id="solutions">
  <div class="wrap">
    <header class="sec-head"><h2>{{s_h2}}</h2><p>{{s_sub}}</p></header>
    <div class="split split-even">
      <figure class="split-media split-media-wide"><img src="{{root}}assets/img/booth-stand.webp" alt="{{s_alt}}" width="900" height="502" loading="lazy"></figure>
      <ul class="cards-2x2">
        <li class="icard icard-dark"><span class="ico"><svg><use href="#i-truck"/></svg></span><h3>{{so1t}}</h3><p>{{so1p}}</p></li>
        <li class="icard icard-dark"><span class="ico"><svg><use href="#i-store"/></svg></span><h3>{{so2t}}</h3><p>{{so2p}}</p></li>
        <li class="icard icard-dark"><span class="ico"><svg><use href="#i-bowl"/></svg></span><h3>{{so3t}}</h3><p>{{so3p}}</p></li>
        <li class="icard icard-dark"><span class="ico"><svg><use href="#i-gift"/></svg></span><h3>{{so4t}}</h3><p>{{so4p}}</p></li>
      </ul>
    </div>
  </div>
</section>

<!-- 07 PROCESS + FAQ -->
<section class="section" id="process">
  <div class="wrap">
    <header class="sec-head"><h2>{{pr_h2}}</h2><p>{{pr_sub}}</p></header>
    <ol class="steps">
      <li><b>1</b><h3>{{st1t}}</h3><p>{{st1p}}</p></li>
      <li><b>2</b><h3>{{st2t}}</h3><p>{{st2p}}</p></li>
      <li><b>3</b><h3>{{st3t}}</h3><p>{{st3p}}</p></li>
      <li><b>4</b><h3>{{st4t}}</h3><p>{{st4p}}</p></li>
    </ol>
    <div class="split split-faq">
      <figure class="split-media split-media-wide">
        <img src="{{root}}assets/img/booth-tasting.webp" alt="{{faq_alt}}" width="900" height="502" loading="lazy">
        <figcaption>{{faq_cap}}</figcaption>
      </figure>
      <div class="faq">
        <h3 class="faq-title">{{faq_h2}}</h3>
        <details><summary>{{f1q}}</summary><p>{{f1a}}</p></details>
        <details><summary>{{f2q}}</summary><p>{{f2a}}</p></details>
        <details><summary>{{f3q}}</summary><p>{{f3a}}</p></details>
        <details><summary>{{f4q}}</summary><p>{{f4a}}</p></details>
      </div>
    </div>
  </div>
</section>

<!-- 08 CONTACT -->
<section class="section section-tint" id="contact">
  <div class="wrap contact-grid">
    <div class="contact-info">
      <h2>{{ct_h2}}</h2>
      <p>{{ct_sub}}</p>
      <img class="contact-photo" src="{{root}}assets/img/booth-team.webp" alt="{{ct_alt}}" width="900" height="502" loading="lazy" data-review="People are shown. Confirm they agree to appear on the website.">
      <ul class="contact-list">
        <li><span>{{c_email}}</span><a data-cfg-href="mailto:{contact.email}" data-cfg-text="contact.email" href="mailto:linhnhk514@gmail.com">linhnhk514@gmail.com</a></li>
        <li><span>{{c_phone}}</span><a data-cfg-href="tel:{contact.phoneHref}" data-cfg-text="contact.phoneDisplay" href="tel:+84983050104">+84 983 050 104</a></li>
        <li id="wa-li" hidden><span>WhatsApp</span><a id="wa-link" href="#" rel="noopener" target="_blank">{{c_wa_chat}}</a></li>
      </ul>
    </div>
    <form class="enq" id="enquiry-form" novalidate
      data-msg-required="{{msg_required}}" data-msg-sending="{{msg_sending}}" data-msg-ok="{{msg_ok}}" data-msg-err="{{msg_err}}" data-msg-mailto="{{msg_mailto}}">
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
      <label class="field"><span>{{f_pack}}</span>
        <select name="product" id="f-product">
          <option value="">{{o_choose}}</option><option value="ST25 1kg">{{o_1kg}}</option><option value="ST25 5kg">{{o_5kg}}</option><option value="Custom">{{o_custom}}</option>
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
    </form>
  </div>
</section>
</main>

<footer class="site-footer">
  <div class="wrap foot-grid">
    <div>
      <div class="brand brand-foot"><img src="{{root}}assets/img/emblem.png" alt="" width="46" height="32"><span class="brand-text"><b>{{brand}}</b></span></div>
      <p>{{ft_legal}}</p>
    </div>
    <nav aria-label="{{nav_label}}">
      <a href="#product">{{nav1}}</a><a href="#mill">{{nav2}}</a><a href="#lab">{{nav3}}</a><a href="#process">{{nav4}}</a><a href="#contact">{{nav5}}</a>
    </nav>
    <div class="foot-contact">
      <a data-cfg-href="mailto:{contact.email}" data-cfg-text="contact.email" href="mailto:linhnhk514@gmail.com">linhnhk514@gmail.com</a>
      <a data-cfg-href="tel:{contact.phoneHref}" data-cfg-text="contact.phoneDisplay" href="tel:+84983050104">+84 983 050 104</a>
      {{shop_link}}
    </div>
  </div>
  <div class="wrap foot-base">
    <span>© <span id="year">2026</span> {{brand}}</span>
    <button type="button" class="link-btn" data-open="privacy">{{ft_privacy}}</button>
  </div>
</footer>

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


def render(t):
    t = dict(t)
    if t["lang"] == "vi":
        t["lang_switch"] = '<span aria-current="true">VI</span><a href="en/" hreflang="en" lang="en">EN</a>'
    else:
        t["lang_switch"] = '<a href="../" hreflang="vi" lang="vi">VI</a><span aria-current="true">EN</span>'
    t["retail_block"] = f'<p class="retail">{t["retail"]}</p>' if t["retail"] else ""
    t["shop_link"] = f'<a href="shop/" class="foot-shop">{t["ft_shop"]}</a>' if t["ft_shop"] else ""
    out = TEMPLATE
    for k, v in t.items():
        out = out.replace("{{" + k + "}}", v)
    if "{{" in out:
        raise SystemExit("Missing text for: " + ", ".join(sorted({s.split('}}')[0] for s in out.split("{{")[1:]})))
    return out


def stamp_assets(path):
    """Add ?v=<content hash> to CSS/JS links so browsers never mix old and new files."""
    import hashlib, re
    html = path.read_text(encoding="utf-8")
    def repl(m):
        f = ROOT / "assets" / m.group(2)
        return m.group(1) + "assets/" + m.group(2) + "?v=" + hashlib.md5(f.read_bytes()).hexdigest()[:8]
    html = re.sub(r'((?:\.\./|/)?)assets/((?:css|js)/[\w.-]+\.(?:css|js))(?:\?v=\w+)?', repl, html)
    path.write_text(html, encoding="utf-8")


if __name__ == "__main__":
    diff = set(VI) ^ set(EN)
    if diff:
        raise SystemExit("VI and EN lists differ: " + ", ".join(sorted(diff)))
    (ROOT / "index.html").write_text(render(VI), encoding="utf-8")
    (ROOT / "en").mkdir(exist_ok=True)
    (ROOT / "en" / "index.html").write_text(render(EN), encoding="utf-8")
    for page in ("index.html", "en/index.html", "shop/index.html"):
        stamp_assets(ROOT / page)
    print("Built public/index.html (VI) and public/en/index.html (EN); asset versions stamped")
