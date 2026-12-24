---
title: Ghi chú
source: content/S15-energy-momentum-and-rotation/03-kinetic-and-potential-energy/notes.md
source_hash: "87fa7b03"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1686, Gottfried Wilhelm Leibniz lập luận rằng thước đo đúng của chuyển động là khối lượng nhân bình phương tốc độ. Ông gọi đại lượng này là *vis viva*, tức "lực sống". Những người theo Descartes cho rằng khối lượng nhân tốc độ mới là thước đo đúng, và hai phe tranh luận suốt nhiều thập kỉ. Rốt cuộc cả hai đại lượng đều hữu ích: đại lượng thứ hai là động lượng ở Chương 6.

Trong những năm 1720, nhà vật lí người Hà Lan Willem 's Gravesande thả các quả cầu bằng đồng thau rơi xuống đất sét mềm. Độ sâu của mỗi vết lõm tăng theo độ cao thả, tức tăng theo bình phương tốc độ. Năm 1740, Émilie du Châtelet dùng những kết quả như vậy trong quyển *Institutions de physique* để bênh vực bình phương tốc độ. Quyển sách của bà đưa ý tưởng *vis viva* tới nhiều độc giả ở Pháp.

Năm 1807, Thomas Young dùng từ "energy" (năng lượng) cho khối lượng nhân bình phương tốc độ. Năm 1829, Gaspard-Gustave Coriolis, người đặt tên cho công, thêm thừa số $\tfrac12$ vào phía trước. Nhờ thừa số này, công của hợp lực bằng độ biến thiên động năng, như ở @eq:kpe-work-energy. Năm 1853, kĩ sư người Scotland William Rankine đặt tên cho thế năng. Trong những năm 1860, William Thomson và Peter Guthrie Tait đưa thuật ngữ "kinetic energy" (động năng) vào sử dụng trong sách của họ.

Năm 1676, Robert Hooke giấu định luật lò xo trong một câu đố đảo chữ bằng tiếng Latinh. Năm 1678, ông công bố lời giải: "độ giãn thế nào, lực thế ấy". Năng lượng ở @eq:kpe-spring suy ra từ định luật đó và từ công ở Chương 2.

## Ứng dụng ngày nay

Bộ luật Giao thông Đường bộ Anh cho các quãng đường phanh tăng theo bình phương tốc độ, làm tròn tới mét [@dft-highway-code]. Ở @exr:kpe-hc-force, một lực hãm phanh khoảng \qty{10}{kN} khớp với mọi hàng của bảng. Cùng quy tắc đó là lí do của giới hạn tốc độ thấp hơn ở gần trường học. Ô tô ở \qty{50}{km/h} mang động năng gấp $(50/30)^2 = 2{,}8$ lần khi ở \qty{30}{km/h}.

Vùng hấp thụ va chạm của ô tô cũng hoạt động theo quy tắc này. Khi va chạm, phần đầu xe gập lại trên quãng đường dài hơn. Vì vậy một lực nhỏ hơn lên người trong xe vẫn lấy đi được cùng lượng động năng.

Nhà máy thủy điện tích năng bơm nước lên hồ trên cao khi điện rẻ. Mỗi tấn nước được nâng lên \qty{100}{m} tích trữ $\qty{1000}{kg} \times \const{g} \times \qty{100}{m} = \qty{981}{kJ}$ thế năng trọng trường. Khi cần điện, nước chảy ngược xuống qua các tua bin.

Lò xo tích trữ năng lượng trong đồng hồ, đồ chơi, hệ thống treo ô tô và cây cung của cung thủ. Vận động viên nhảy sào tích trữ động năng trong cây sào bị uốn cong, rồi lấy lại năng lượng đó dưới dạng độ cao.

Trường học quay phim các chuyển động rơi, ném và nảy bằng điện thoại, rồi đo từng khung hình, như ở @sec:kpe-fall-lab. Tracker, chương trình miễn phí của dự án Open Source Physics do Douglas Brown viết, là công cụ phổ biến cho việc này.

## Sách khác

- Sách OpenStax University Physics miễn phí trình bày động năng và định lí động năng ở Mục 7.2 và 7.3 [@ling2016]. Mục 8.1 và 8.2 của sách coi thế năng là năng lượng của hệ, và trình bày các lực có thế năng.
- Sách OpenStax College Physics miễn phí, không dùng giải tích, trình bày động năng và định lí động năng ở Mục 7.2 [@urone2022]. Mục 7.3 trình bày thế năng trọng trường, còn Mục 7.4 trình bày năng lượng của lò xo.
- *Bài giảng* của Feynman bắt đầu phần năng lượng ở Chương 4 của Tập I bằng một câu chuyện [@feynman1963]. Cậu bé Dennis có 28 khối gỗ, và mẹ cậu đếm chúng mỗi tối. Một số khối gỗ trốn trong hộp hay dưới nước trong bồn tắm, nhưng đếm cẩn thận thì luôn đủ 28. Năng lượng được đếm theo cùng cách đó, trong nhiều kho.
- Van Heuvelen và Zou biểu diễn quá trình năng lượng bằng lời, bằng hình phác, bằng biểu đồ cột và bằng phương trình [@vanheuvelen2001]. Các biểu đồ cột ở @sec:kpe-bar-charts bắt đầu theo cách của hai tác giả này, chưa có số.

## Thảo luận

- Ô tô tăng tốc độ gấp đôi. Người lái cảm thấy xe chỉ "nhanh hơn một chút", nhưng quãng đường phanh dài gấp bốn. Vì sao cảm nhận về tốc độ đánh lừa chúng ta ở đây?
- Hai học sinh cho hai giá trị $U_g$ khác nhau của cùng một quyển sách trên cùng một giá sách. Cả hai có thể cùng đúng không? Họ phải thống nhất với nhau ở điểm nào?
- Hòn đá nằm yên trên đỉnh đồi có năng lượng không? Hòn đá nằm yên dưới đáy hố thì sao?
- Công của trọng lực không có cột trong biểu đồ, nhưng công của bàn tay thì có. Điều gì quyết định công nào có cột?
- Cú nảy trên bạt nhún tắt dần khi người nhảy giữ yên người. Năng lượng có thể đi đâu?
- Trong bài thực hành, tổng $K + U_g$ giữ nguyên trong phạm vi độ bất định. Điều đó có chứng minh rằng tổng giữ nguyên hoàn toàn không?

## Tiếp theo

Chương 4 cộng các kho của chương này thành một tổng và phát biểu khi nào tổng đó giữ nguyên. Chương 4 cũng theo dõi phần năng lượng mà lực cản và lực ma sát lấy đi, chuyển thành nhiệt năng. Mặt bạt nhún, quả bóng xốp ở @exr:kpe-foam và ô tô trượt bánh sẽ được xét tiếp ở đó. Chương 5 tìm công suất, tức năng lượng được truyền đi trong mỗi giây. Chương 11 thêm năng lượng của chuyển động quay, mà các bánh xe của ô tô đang phanh và quả bóng đang lăn mang theo.

Tập M1 Cơ học, Chương 6, chứng minh định lí động năng cho các lực thay đổi và các đường đi cong. Ở đó thế năng có được từ tích phân của lực, và $\tfrac12 k x^2$ suy ra từ tích phân đó. Học sinh thường nhắc lại định lí này mà không biết cách dùng [@lawson1987]. @exr:kpe-same-push lấy từ bài kiểm tra của Lawson và McDermott, với hai xe đẩy và cùng một lực. Parabol của $K$ theo $v$ là đường cong $y = a x^2$ ở math3:S15, Chương 9.
