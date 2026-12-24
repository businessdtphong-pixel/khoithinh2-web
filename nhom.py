"""Bốn trang nhóm hàng: giày tây, giày nữ, giày bata, túi xách. Sửa chữ và ảnh ở đây rồi chạy build.py.
Ảnh lấy từ thư mục Drive "Photoroom" (xem NHOM trong anh.py). Chỉ nói điều đúng ở cửa hàng: không giá, không chất liệu. Xưng "cửa hàng" hoặc "Khôi Thịnh 2", không dùng chữ "tiệm"."""
# kieu: (tên trên nhãn, câu bên dưới, ảnh, mô tả ảnh). Trang giày tây lấy thẳng 8 mẫu trong GIAY của build.py.
TRANG = [
 dict(tep="giay-tay", ten="Giày tây", h1="Giày tây nam", mau="#DE3129",
  title="Giày tây nam Tây Ninh: Derby, Oxford, giày lười | Khôi Thịnh 2",
  desc="Giày tây nam Derby - Oxford, giày tăng chiều cao, giày lười và dép sục (Mule) tại Khôi Thịnh 2, 159 Phạm Văn Đồng, Long Hoa, Hòa Thành, Tây Ninh. Từ năm 1996.",
  lead="Khôi Thịnh 2 bắt đầu từ một hiệu đóng giày thủ công năm 1996. Ba mươi năm sau, giày tây vẫn là món cửa hàng tự hào nhất.",
  nut="Hỏi size giày tây", anh="nh-tay-len-chan", alt="Người mẫu mang giày Derby đen C5387 với quần tây đen", tag="C5387, Derby",
  h2="Tám mẫu đang có ở cửa hàng", p2="Bạn ưng đôi nào thì nhắn mã giày và size chân. Khôi Thịnh 2 xem giúp còn size không trước khi bạn ghé.", kieu=None,
  h2_meo="Chọn giày tây cho vừa chân", meo=[
   ("Đi tiệc, đi họp", "Chọn đôi Derby hoặc Oxford đen, mũi trơn. Kiểu này hợp với hầu hết các bộ vest."),
   ("Đi làm mỗi ngày", "Giày lười và dép sục xỏ vào là đi. Màu nâu dễ phối với quần kaki, quần jean."),
   ("Muốn cao thêm", "Giày tăng chiều cao nâng gót từ bên trong, nhìn ngoài vẫn như giày tây thường."),
   ("Lúc thử", "Mang đúng loại vớ bạn hay đi. Đứng lên bước vài bước, ngón chân không chạm mũi giày, gót không tuột là vừa.")],
  dt="Không vừa size", toi=("tiem-giay-tay", "Kệ giày lười nam màu kem, đen, nâu tại cửa hàng Khôi Thịnh 2")),
 dict(tep="giay-nu", ten="Giày nữ", h1="Giày nữ", mau="#7E0E12",
  title="Giày nữ ở Tây Ninh: cao gót, búp bê, sandal | Khôi Thịnh 2",
  desc="Giày cao gót, giày búp bê, sandal, đế xuồng và dép nữ tại Khôi Thịnh 2, 159 Phạm Văn Đồng, Long Hoa, Hòa Thành, Tây Ninh. Ảnh chụp thật tại cửa hàng.",
  lead="Đôi đi làm, đôi đi tiệc, đôi để đi cả ngày. Bạn cứ ghé thử từng đôi, soi gương thoải mái rồi hãy chọn.",
  nut="Nhờ Khôi Thịnh 2 chọn giày", anh="nh-nu-quai-hau", alt="Giày cao gót quai hậu mũi nhọn màu đen và kem, lót in chữ Khôi Thịnh 2", tag="Cao gót quai hậu",
  h2="Kệ giày nữ có gì", p2="Ảnh chụp ngay tại cửa hàng. Mẫu về thay đổi theo đợt, bạn thích đôi nào thì gửi ảnh qua Zalo để Khôi Thịnh 2 xem còn không.", kieu=[
   ("Giày cao gót", "Mũi nhọn, gót cao vừa hay cao hẳn. Có đôi trơn để đi làm và đôi lấp lánh để đi tiệc.", "nh-nu-cao-got", "Kệ giày cao gót nữ màu đen, kem, nâu và ánh kim"),
   ("Búp bê, quai cài", "Mũi tròn, quai cài ngang mu bàn chân. Dễ mang, dễ phối, đi học hay đi làm đều xinh.", "nh-nu-quai-cai", "Kệ giày búp bê quai cài màu trắng, đen, nâu"),
   ("Sandal cao gót", "Quai mảnh, cài cổ chân. Đi với đầm dài hay quần ống suông đều đẹp.", "nh-nu-sandal-cao", "Kệ sandal cao gót quai mảnh màu bạc, kem, đen"),
   ("Đế xuồng", "Vẫn cao mà bước vững hơn, vì cả bàn chân được đỡ đều.", "nh-nu-de-xuong", "Kệ sandal đế xuồng nữ màu kem và đen trên tường đỏ"),
   ("Dép cao gót, dép sục", "Xỏ vào là đi. Hợp những hôm vội mà vẫn muốn chỉn chu.", "nh-nu-dep", "Kệ dép cao gót và dép sục nữ màu đen, nâu, trắng"),
   ("Sandal đế thấp", "Nhẹ chân cho ngày đi nhiều, đi chơi xa hay dạo phố.", "nh-nu-sandal-thap", "Sandal nữ đế thấp màu đen quai tết bím")],
  h2_meo="Chọn sao cho dễ mang", meo=[
   ("Mới tập đi cao gót", "Bắt đầu với gót vuông hoặc đế xuồng. Chân đứng vững hơn gót nhọn nhiều."),
   ("Phải đứng cả ngày", "Ưu tiên búp bê, đế bằng hoặc đế xuồng thấp. Để dành đôi gót nhọn cho buổi tiệc."),
   ("Bàn chân hơi bè", "Mũi tròn và mũi vuông rộng rãi hơn mũi nhọn. Nếu thích mũi nhọn, thử thêm một size lớn hơn để so."),
   ("Lúc thử", "Nên thử vào buổi chiều, khi chân nở nhất. Vừa lúc đó thì cả ngày đều vừa.")],
  dt="Không vừa size", toi=("tiem-cao-got", "Kệ cao gót và sandal nữ tại cửa hàng Khôi Thịnh 2")),
 dict(tep="giay-bata", ten="Giày bata", h1="Giày bata", mau="#DE3129",
  title="Giày bata, sneaker nam nữ, trẻ em ở Tây Ninh | Khôi Thịnh 2",
  desc="Giày bata, sneaker nam, nữ và trẻ em tại Khôi Thịnh 2, 159 Phạm Văn Đồng, Long Hoa, Hòa Thành, Tây Ninh. Ghé thử tại cửa hàng, mở cửa 08:00 đến 21:30.",
  lead="Có người gọi là bata, có người gọi là sneaker. Gọi sao cũng được, Khôi Thịnh 2 có nguyên một bức tường đỏ cho bạn thử.",
  nut="Hỏi size giày bata", anh="nh-bata-tuong", alt="Tường đỏ trưng bày giày bata nam nhiều màu tại Khôi Thịnh 2", tag="Bata nam",
  h2="Bata cho cả nhà", p2="Ngoài kệ bata nam ở trên, cửa hàng có kệ riêng cho nữ và cho các bé.", kieu=[
   ("Bata nữ", "Trắng trơn dễ phối, hồng nhạt, xanh nhạt cho nhẹ nhàng, đen cho gọn. Có đôi cột dây, có đôi xỏ chân.", "nh-bata-nu", "Kệ giày bata nữ màu trắng, hồng, xanh, đen trên tường đỏ"),
   ("Bata trẻ em", "Trắng đi học, màu tươi đi chơi. Nhiều đôi dùng quai dán để bé tự mang được.", "nh-bata-be", "Kệ giày bata trẻ em màu trắng, nâu nhạt, nhiều đôi quai dán")],
  h2_meo="Mua bata sao cho êm chân", meo=[
   ("Chừa mũi một chút", "Khi đứng thẳng, trước ngón dài nhất nên còn khoảng một ngón tay út. Đi nhiều sẽ không bị đau móng."),
   ("Thử cả hai chân", "Hai bàn chân thường không bằng nhau. Chọn size theo chân lớn hơn."),
   ("Mua cho bé", "Dẫn bé tới thử là chắc nhất. Nếu bé ở nhà, đặt chân bé lên giấy, vẽ viền rồi mang tờ giấy tới cửa hàng."),
   ("Giữ giày trắng", "Lau vết dơ bằng khăn ẩm ngay trong ngày. Phơi nơi thoáng, tránh nắng gắt để keo và đế bền hơn.")],
  dt="Không vừa size", toi=("ls-goc-duong", "Cửa hàng Khôi Thịnh 2 ở góc đường Phạm Văn Đồng")),
 dict(tep="tui-xach", ten="Túi xách", h1="Túi xách", mau="#7E0E12",
  title="Túi xách nữ, túi đeo, balo ở Tây Ninh | Khôi Thịnh 2",
  desc="Túi xách nữ, túi đeo, balo và vali tại Khôi Thịnh 2, 159 Phạm Văn Đồng, Long Hoa, Hòa Thành, Tây Ninh. Chọn túi cùng lúc với giày cho hợp.",
  lead="Chọn xong đôi giày thì chọn luôn chiếc túi. Đặt cạnh nhau ngay tại cửa hàng là biết hợp hay không.",
  nut="Hỏi mẫu túi", anh="nh-tui-quai-kim", alt="Túi xách nữ màu đen quai kim loại vàng, đặt cạnh đôi cao gót đen quai tết", tag="Túi đen quai kim loại",
  h2="Vài chiếc túi ở cửa hàng", p2="Ảnh chụp ngay tại cửa hàng. Túi thường về mỗi mẫu một ít, bạn thích chiếc nào thì nhắn Khôi Thịnh 2 xem còn không.", kieu=[
   ("Túi xách đi làm", "Dáng hộp đứng, có nắp gài. Màu nâu ấm, buộc thêm khăn là khác hẳn.", "nh-tui-nau", "Túi xách nữ màu nâu có nắp gài và khăn buộc quai"),
   ("Túi dáng vòm", "Khóa kéo ôm quanh miệng túi, quai xách tay. Trắng sáng, hợp với giày đỏ đô, giày kem.", "nh-tui-trang", "Túi xách nữ dáng vòm màu trắng, quai xách tay"),
   ("Túi đeo", "Đeo chéo hay đeo vai đều gọn, rảnh tay khi đi chợ, đi chơi.", "nh-tui-deo", "Túi đeo nữ màu đen dáng bán nguyệt, quai dài"),
   ("Túi cho bé gái", "Nơ to, viền ren, tim nhỏ xíu. Đi với giày búp bê là bé thích ngay.", "nh-tui-be", "Túi bé gái màu trắng có nơ và viền ren")],
  h2_meo="Chọn túi cho hợp việc", meo=[
   ("Đựng gì mỗi ngày", "Mang theo món bạn hay bỏ túi, đặt thử vào ngay tại cửa hàng. Vừa rồi hãy lấy."),
   ("Đi với giày nào", "Không cần trùng màu, chỉ cần cùng tông ấm hoặc cùng tông lạnh. Đen, nâu và kem dễ phối nhất."),
   ("Mua làm quà", "Người nhận chưa ưng vẫn đổi được trong 30 ngày, khi túi còn mới và còn nguyên tem."),
   ("Cần món khác", "Cửa hàng còn có balo, vali, túi trang điểm, bóp ví và dây nịt. Bạn cứ hỏi nhân viên.")],
  dt="Chưa ưng ý", toi=("tui", "Hàng túi giấy đỏ in logo Khôi Thịnh 2 tại cửa hàng")),
]
# Dãy ảnh dẫn sang trang khác: tệp, tên, ảnh, mô tả
BON = [("giay-tay", "Giày tây", "tiem-giay-tay", "Kệ giày lười và giày tây nam"), ("giay-nu", "Giày nữ", "nh-nu-cao-got", "Kệ giày cao gót nữ"), ("giay-bata", "Giày bata", "nh-bata-tuong", "Tường giày bata"), ("tui-xach", "Túi xách", "nh-tui-quai-kim", "Túi xách nữ màu đen quai kim loại"), ("giay-cuoi", "Giày cưới", "cuoi-6422", "Đôi giày cưới cô dâu và chú rể")]
