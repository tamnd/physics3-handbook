---
title: Ghi chú
source: content/B2-energy-and-environmental-physics/01-energy-in-numbers/notes.md
source_hash: "30d6da3e"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
**Một bản thống kê bắt đầu từ một công ty dầu.** Công ty BP xuất bản lần đầu Báo cáo Thống kê Năng lượng Thế giới vào năm 1952. Dần dần nó trở thành nguồn số liệu năng lượng hằng năm chính theo từng nước. Năm 2023, Viện Năng lượng (Energy Institute), một tổ chức nghề nghiệp ở London, tiếp quản báo cáo này. Số liệu của chương này lấy từ các ấn bản năm 2025 và 2026 của nó [@ei2025; @ei2026].

**Kilôoát giờ mỗi ngày.** Năm 2009, nhà vật lí David MacKay viết một cuốn sách hỏi xem nước Anh có thể sống bằng năng lượng tái tạo của chính mình hay không. Ông đếm mọi việc dùng năng lượng, từ chiếc ô tô tới một lần tắm nước nóng, bằng kilôoát giờ mỗi ngày cho mỗi người, một đơn vị mà ai cũng hình dung được. Sau đó ông đếm lượng cung mà gió, nắng, nước và sóng có thể cho, cũng bằng đơn vị ấy [@mackay2009]. @eq:enu-kwh-day đổi đơn vị của ông ra oát.
:::

## Nguồn và tài liệu đọc thêm

- **Đơn vị và chuỗi biến đổi.** Andrews và Jelley viết một cuốn giáo trình về năng lượng cho sinh viên vật lí và kĩ thuật [@andrews2017]. Sách trình bày các đơn vị, hiệu suất của nhà máy điện và chuỗi từ năng lượng sơ cấp tới năng lượng hữu ích.
- **Một người.** MacKay đếm năng lượng của một người Anh, từng việc một, bằng kW h mỗi ngày. Sách của ông được đọc miễn phí trên mạng [@mackay2009].
- **Số liệu.** Our World in Data cho năng lượng, điện năng và dân số của mỗi nước theo từng năm trong một tệp mở [@owid2026energy]. Bộ dữ liệu data/B2/owid-energy của cuốn sách này là một phần trích từ tệp đó, kèm chương trình đã tạo ra nó.
- **Hai phương pháp.** Our World in Data giải thích trong một bài ghi chú vì sao họ chuyển sang phương pháp hàm lượng năng lượng vật lí vào năm 2026, một năm sau Báo cáo Thống kê [@owid2026method]. Bài ghi chú cũng cho thấy các biểu đồ của họ đã thay đổi những gì.
- **Cân bằng năng lượng của một nước.** Liên Hợp Quốc mỗi năm công bố cân bằng năng lượng của mọi nước theo cùng một mẫu, đọc miễn phí [@unsd2025balances]. Bộ dữ liệu data/B2/vietnam-balance lưu trang của Việt Nam năm 2023 và kiểm tra mọi tổng trên trang đó.
- **Các dòng năng lượng của Hoa Kỳ.** Phòng thí nghiệm Quốc gia Lawrence Livermore mỗi năm vẽ một giản đồ Sankey về năng lượng của Hoa Kỳ, với dịch vụ năng lượng và năng lượng thải bỏ [@llnl2026flow].
- **Ánh nắng và đất đai.** Global Solar Atlas vẽ bản đồ ánh nắng trên mặt đất cho mọi nơi trên Trái Đất [@gsa2026]. Niên giám thống kê của Việt Nam cho diện tích và dân số của cả nước [@nso2025yearbook].

## Giới hạn của mô hình

- **Giá trị trung bình cho mỗi người.** Năng lượng bình quân đầu người chia toàn bộ năng lượng của một nước, kể cả nhà máy và xe tải, cho số dân. Đó không phải năng lượng của một hộ gia đình. Nó che giấu sự chênh lệch giàu nghèo trong một nước.
- **Số liệu đếm những gì.** Số liệu đếm nhiên liệu được mua bán và điện. Nó bỏ qua củi, than củi và phân gia súc mà các gia đình tự kiếm hay tự làm, cùng thức ăn của người và vật nuôi. Ở nơi người dân nấu bằng củi, năng lượng bình quân đầu người trong số liệu thấp hơn thực tế rất nhiều.
- **Hàng hoá làm ra ở đâu.** Mỗi nước bị tính năng lượng của hàng hoá sản xuất trong nước. Hàng làm ở Trung Quốc và bán sang châu Âu được cộng vào năng lượng của Trung Quốc, không phải của châu Âu.
- **Chuỗi biến đổi.** Các hiệu suất của @ex:enu-chain là giá trị mô hình. Hiệu suất của một nhà máy điện thật thay đổi theo mức tải, và mất mát của lưới điện thay đổi theo giờ và theo khoảng cách.
- **Hệ số thay thế.** Giá trị $\eta_\text{s} = 0{,}410$ là một lựa chọn của người làm thống kê cho năm 2024, không phải tính chất của một nhà máy điện nào. Một hệ số khác cho những tỉ trọng khác.
- **Cân bằng năng lượng.** Một bảng cân bằng được lập từ báo cáo của mỏ, nhà máy lọc dầu, nhà máy điện và người bán nhiên liệu, và các hàng không phải lúc nào cũng khớp nhau. Bảng của Việt Nam năm 2023 có chênh lệch thống kê $\qty{30.2}{TW h}$, và các lò luyện cốc có vẻ tạo ra năng lượng.
- **Hiệu suất của người dùng.** Hiệu suất của người dùng ở @fig:enu-llnl là các giá trị tròn cho Hoa Kỳ. Máy móc của Việt Nam khác: nhiều xe máy hơn, ít ô tô hơn và nhiều lò đốt than hơn.
- **Ước lượng và bài thực hành.** Các ước lượng ở @sec:enu-estimates dựa trên giá trị mô hình, và bản ghi mẫu của bài thực hành là mô phỏng. Một ngày nóng của một ngôi nhà không phải là cả năm của nó.

## Ứng dụng ngày nay

- **Hoá đơn tiền điện.** Hoá đơn tiền điện của một hộ gia đình ở Việt Nam đếm số kilôoát giờ, với giá cao hơn ở mỗi bậc sử dụng trong tháng.
- **Nhãn năng lượng.** Tủ lạnh bán ở Việt Nam có dán nhãn năng lượng. Nhãn cho điện năng tiêu thụ trong một năm bằng kW h, có thể đổi ra công suất trung bình với hệ số 8760 giờ.
- **Quy hoạch của một nước.** Quy hoạch điện của một nước bắt đầu từ năng lượng bình quân đầu người và tốc độ tăng của nó. Quy hoạch còn cần chuỗi hiệu suất từ nhiên liệu tới người dùng.
- **So sánh các nguồn.** Các báo cáo về tỉ trọng năng lượng tái tạo phải nói rõ chúng dùng phương pháp nào. Cùng một nước có thể có tỉ trọng thuỷ điện 7 phần trăm hay 15 phần trăm.
- **Quy hoạch lưới điện.** Người quy hoạch lưới điện đọc các dòng của bảng cân bằng để biết mỗi nhà máy điện mới sẽ tiết kiệm bao nhiêu nhiên liệu, và mỗi khu vực sẽ cần bao nhiêu điện.

## Thảo luận

1. Một người bạn đọc thấy Việt Nam dùng 1,47 kW cho mỗi người và nói rằng nhà mình dùng ít hơn nhiều. Hãy giải thích phần năng lượng còn lại đi đâu.
2. Hai báo cáo cho tỉ trọng điện gió và điện mặt trời của một nước, một theo phương pháp thay thế và một theo phương pháp hàm lượng năng lượng vật lí. Hãy quyết định nên trích báo cáo nào khi so sánh lượng nhiên liệu mà nước đó tiết kiệm được, và nêu lí do.
3. Hãy thảo luận xem năng lượng bình quân đầu người có phải là cách công bằng để so sánh một nước sản xuất hàng hoá cho cả thế giới với một nước mua hàng hoá ấy hay không.
4. Trên @fig:enu-sankey, hãy tìm dải xám lớn nhất. Hãy thảo luận xem thay đổi nào làm nó nhỏ đi nhiều nhất: nhà máy điện tốt hơn, nhiều điện gió và điện mặt trời hơn, hay dùng ít hơn.

Chỉ cho một người bạn: hãy tìm nhãn năng lượng của tủ lạnh ở nhà và đọc số kilôoát giờ trong một năm. Đổi nó ra công suất trung bình tính bằng oát với 8760 giờ của một năm. Đặt con số đó cạnh 97 W của chính cơ thể người bạn.

## Đi tiếp đến đâu

Chương 2 gặp một dòng năng lượng lớn hơn nhiều: ánh sáng Mặt Trời chiếu xuống Trái Đất, khoảng $\qty{1.7e17}{W}$, gấp khoảng chín nghìn lần công suất mà loài người dùng. Chương 4 giải thích vì sao một nhà máy nhiệt điện than mất hơn một nửa nhiên liệu của nó, phần mất mát lớn nhất trên @fig:enu-chain. Chương 13 lập ngân sách năng lượng của một hộ gia đình và của một nước từ các đơn vị và các phép đếm của chương này.
