---
title: Ghi chú
source: content/B1-physics-of-everyday-things/11-weather-at-home/notes.md
source_hash: "105cd7cc"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
**Magnus và áp suất của hơi nước.** Năm 1844, ở Berlin, Gustav Magnus đo áp suất của hơi nước trên một dải nhiệt độ rộng. Ông khớp các số đo của mình bằng hàm mũ của một tỉ số, chính là dạng của @eq:wth-magnus [@magnus1844]. Sau đó có nhiều công thức khớp cùng dạng. Năm 1996, Alduchov và Eskridge so sánh chúng với dữ liệu hiện đại và chọn ra ba con số mà chương này dùng [@alduchov1996].

**Espy và chân mây.** Vào những năm 1830, nhà khoa học Mỹ James Pollard Espy cho rằng không khí bốc lên thì lạnh đi khi nở ra. Theo ông, mây hình thành ở nơi không khí đạt tới điểm sương. Quy tắc của ông đặt chân mây cao khoảng một trăm thước Anh cho mỗi độ Fahrenheit chênh lệch giữa nhiệt độ và điểm sương [@romps2017]. Như vậy là khoảng $\qty{165}{m}$ cho mỗi kelvin. Quy tắc dùng ngày nay, $\qty{125}{m/K}$, đến từ hai gradien của @sec:wth-lapse-rate [@lawrence2005]. Năm 2017, Romps tìm ra một công thức chính xác cho độ cao mà ở đó không khí bốc lên trở nên bão hoà [@romps2017].

**Steadman và chỉ số nhiệt.** Năm 1979, Robert Steadman dựng một mô hình người mặc quần áo đi bộ trong bóng râm. Mô hình cho nhiệt độ của không khí khô gây cùng cảm giác như không khí ẩm [@steadman1979]. Năm 1990, Lans Rothfusz khớp các bảng của ông bằng một công thức theo nhiệt độ và độ ẩm tương đối [@rothfusz1990]. Cơ quan Khí tượng Quốc gia Hoa Kỳ vẫn dùng công thức đó.

**Buys Ballot và gió.** Năm 1857, nhà khí tượng học Hà Lan Christophorus Buys Ballot phát biểu quy tắc mang tên ông. Ở nửa bắc của Trái Đất, khi gió thổi sau lưng bạn thì vùng áp thấp ở bên trái [@wallace2006]. Các đài khí tượng dùng quy tắc này để biết một cơn bão nằm ở đâu chỉ từ hướng gió, rất lâu trước khi có radar và vệ tinh.
:::

## Nguồn và tài liệu đọc thêm

- **Một cuốn sách nhập môn.** Cuốn *Atmospheric Science* của Wallace và Hobbs là giáo trình nhập môn chuẩn [@wallace2006]. Chương nhiệt động lực học của nó bàn về các gradien, độ ẩm và các lần thám không kĩ hơn chương này.
- **Dữ liệu.** Bộ dữ liệu `hanoi-weather` chứa mọi bản tin của sân bay Nội Bài trong năm 2024 [@smith2011] và bốn lần thám không trên Hà Nội [@durre2018]. Hãy vẽ một tháng mà bạn chọn, và tìm trong đó thuỷ triều, các frông và những ngày ẩm.
- **Các quy tắc kinh nghiệm.** Lawrence đưa ra các quy tắc nối độ ẩm tương đối với điểm sương, cùng lịch sử của chúng [@lawrence2005].
- **Thuỷ triều khí quyển.** Dai và Wang vẽ bản đồ thuỷ triều hằng ngày của áp suất trên toàn Trái Đất từ các bản tin thời tiết [@dai1999].
- **Giọt nước.** Gunn và Kinzer đo tốc độ rơi của các giọt nước trong không khí lặng, từ giọt mưa phùn tới những hạt mưa lớn nhất [@gunn1949]. Bảng của họ đến nay vẫn là bảng chuẩn.
- **Bão.** Báo cáo hằng năm của Tổ chức Khí tượng Thế giới về khí hậu châu Á mô tả Yagi và các cơn bão khác của năm 2024 [@wmo2025asia].
- **Khí quyển chuẩn.** Khí quyển chuẩn Hoa Kỳ cho nhiệt độ và áp suất của một khí quyển trung bình lên tới $\qty{1000}{km}$ [@ussa1976].

## Giới hạn của mô hình

- **Áp suất quy về mực nước biển.** @eq:wth-sea-level hình dung một cột không khí bên dưới trạm, có nhiệt độ bằng nhiệt độ của trạm. Với một trạm ở trên núi cao, cột đó không tồn tại. Cách chọn nhiệt độ cho nó có thể làm kết quả đổi vài héctôpascan.
- **Công thức Magnus.** @eq:wth-magnus đúng với sai lệch dưới $0{,}26\,\%$ từ 0 tới $\qty{50}{°C}$, trên nước lỏng. Trên băng, và dưới khoảng $\qty{-40}{°C}$, cần những con số khác.
- **Mặt nước phẳng.** Sự bão hoà được định nghĩa trên một mặt nước phẳng. Một giọt nhỏ xíu cần nhiều hơi nước hơn một chút mới lớn lên được, thêm một phần $\qty{1.1}{nm}/r$ như ở @sec:wth-clouds. Quy tắc đó đúng cho nước tinh khiết và cho những giọt lớn hơn hẳn $\qty{0.01}{µm}$. Một giọt đã hoà tan một hạt muối thì cần ít hơn.
- **Một khối khí không trộn lẫn.** Gradien đoạn nhiệt khô giả định khối khí không nhận nhiệt từ không khí xung quanh và không trộn lẫn. Các bọt khí thật trộn với không khí xung quanh ở rìa của chúng. Việc đó lấy đi một phần hơi ấm và một phần nước của chúng.
- **Quy tắc chân mây.** @eq:wth-cloud-base đúng cho những đám mây do các bọt khí từ mặt đất bốc lên tạo ra. Nó không cho chân của sương mù, của mây thấp từ biển tràn vào, hay của mây trên một frông. Các bản tin làm tròn nhiệt độ tới độ nguyên, nên quy tắc có độ bất định khoảng $\qty{90}{m}$.
- **Bề dày của một frông.** @ex:wth-front-depth coi không khí lạnh là một lớp có một nhiệt độ, vào một ngày lặng gió với thuỷ triều trung bình của tháng. Frông thật thì nghiêng, và thuỷ triều của một ngày lệch khỏi giá trị trung bình cỡ một héctôpascan. Bề dày tìm được chỉ đúng trong khoảng một thừa số hai.
- **Lõi ấm.** @ex:wth-warm-core giả định áp suất bên trong và bên ngoài cơn bão bằng nhau ở độ cao $\qty{15}{km}$, và lõi ấm chiếm cả cột không khí. Kết quả cho độ lớn của sự ấm lên, không cho hình dạng của nó.
- **Chỉ số nhiệt.** Chỉ số giả định có bóng râm, gió nhẹ và một người có vóc dáng trung bình. Công thức của Cơ quan Khí tượng Quốc gia Hoa Kỳ được khớp cho chỉ số nhiệt trên khoảng $\qty{27}{°C}$.

## Ứng dụng ngày nay

- **Máy bay.** Mọi sân bay đều báo chân mây, và phi công dùng nó để quyết định có thể hạ cánh bằng mắt hay không. Phi công tàu lượn dự báo chân mây của ngày bằng quy tắc của chương này.
- **Đồng hồ độ cao.** Đồng hồ độ cao trên máy bay là một khí áp kế. Phi công chỉnh nó theo áp suất quy về mực nước biển ở nơi đó, để nó đọc độ cao so với mực nước biển.
- **Điện thoại.** Phần lớn điện thoại có một khí áp kế nhỏ. Các ứng dụng dùng nó để đếm số tầng bạn đã leo.
- **Máy điều hoà và máy hút ẩm.** Cả hai làm lạnh không khí trên một dàn ống xuống dưới điểm sương của nó và cho nước chảy đi, như trong @exr:wth-ac-water.
- **Sơn và bê tông.** Thợ sơn kiểm tra để bề mặt ấm hơn điểm sương vài kelvin. Nếu không, một lớp nước mỏng hình thành dưới lớp sơn và sơn bong ra.
- **Sương mù ở sân bay.** Các sân bay báo sương mù và mù theo tầm nhìn xa. Dưới những ngưỡng đã định, máy bay phải hạ cánh bằng thiết bị, hoặc chờ.
- **Dự báo.** Mỗi ngày, hàng trăm quả bóng thời tiết bay lên vào cùng hai giờ. Các lần thám không của chúng khởi đầu cho những mô hình máy tính làm ra các bản dự báo trên điện thoại của bạn.

## Thảo luận

- Vì sao điểm sương cho biết không khí ẩm tới đâu tốt hơn độ ẩm tương đối?
- Một khí áp kế trong nhà giảm $\qty{3}{hPa}$ từ 9:00 tới 15:00. Bạn có nên lo không?
- Vào một buổi sáng lạnh, hơi thở của bạn tạo thành một đám mây nhỏ, còn vào một buổi chiều ấm thì không. Hãy giải thích bằng điểm sương.
- Vì sao mây trên một thành phố nóng thường có chân cao hơn mây trên vùng biển gần đó?
- Một phi công tàu lượn nói hôm nay không khí ẩm tới mức khó có một chuyến bay tốt. Cô ấy muốn nói gì?
- Vì sao hơi nước từ vòi ấm đun biến mất chỉ vài xentimét phía trên miệng vòi, trong khi một đám mây tồn tại hàng giờ?
- Vì sao các cơn bão yếu đi ngay sau khi vào bờ?

## Đi tiếp đến đâu

Không khí đè xuống bằng trọng lượng của nó, và áp suất giảm theo độ cao. Thuỷ triều hằng ngày của nó đi theo Mặt Trời, còn những thay đổi lớn hơn đi theo các vùng áp cao, áp thấp và các cơn bão. Hơi nước là một phần của áp suất đó, và điểm sương đo xem có bao nhiêu hơi nước. Một khối khí bốc lên thì nở ra và lạnh đi $\qty{9.76}{K/km}$, trong khi điểm sương của nó giảm khoảng $\qty{1.9}{K/km}$. Nơi hai đường gặp nhau, mây bắt đầu. Phía trên chân mây, hơi nước ngưng tụ trên những hạt muối và hạt khói, và ẩn nhiệt của nó làm khối khí lạnh đi chậm hơn. Nhiệt đó dựng nên những đám mây cao, những cơn dông buổi tối và những cơn bão nhiệt đới. Các frông nâng không khí ấm lên trên không khí lạnh, và mây hình thành ở cùng điểm sương đó. Tập B6 bàn đầy đủ về khí quyển, với gradien ẩm, các luồng gió và khí hậu, còn T1 bàn về ẩn nhiệt ở @sec:cal-latent-heat. Chương 12 rời bầu trời để nói về an toàn ở nhà và trên đường.
