---
title: Ghi chú
source: content/B1-physics-of-everyday-things/07-boiling-freezing-and-pressure/notes.md
source_hash: "a76484fe"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
**Pascal và ngọn núi.** Không khí có trọng lượng không, và trên núi nó có ép yếu hơn không? Năm 1647, Pascal lên kế hoạch cho một phép thử và nhờ anh rể là Périer thực hiện. Ngày 19 tháng Chín năm 1648, Périer đổ đầy thủy ngân vào các ống ở chân núi Puy de Dôme, rồi làm lại trên đỉnh núi. Trên đỉnh, cột thủy ngân thấp hơn ở chân núi vài xentimét. Pascal in bản tường thuật ngay trong năm ấy. Cột thủy ngân được giữ bởi trọng lượng của lớp không khí phía trên nó, đúng ý của @sec:bol-pressure [@pascal1648].

**Clapeyron, Clausius và hơi nước.** Năm 1834, Clapeyron vẽ chu trình Carnot thành một đường cong kín của áp suất theo thể tích. Ông xét một chu trình nhỏ giữa nước và hơi của nó, và tìm ra áp suất hơi thay đổi theo nhiệt độ ra sao [@clapeyron1834]. Ông vẫn coi nhiệt là một chất lưu không bị tiêu hao. Năm 1850, Clausius đặt cùng chu trình ấy lên sự tương đương giữa nhiệt và công. Kết quả của ông chứa nhiệt ẩn và nhiệt độ tuyệt đối, như trong @eq:bol-cc-slope [@clausius1850].

**Papin và nồi hầm.** Năm 1679, Papin trình bày một cái nồi kín có nắp đậy khít, giữ hơi nước ở bên trong. Hai năm sau, ông mô tả cách dùng nó để nấu ăn, làm mềm xương và làm hóa học [@papin1681]. Xương hầm xong mềm đủ để ăn, và thịt chín trong một phần nhỏ của thời gian thường lệ. Các kiểu nồi hầm về sau xả hơi qua một cái van trước khi nồi có thể nổ, như quả nặng của @fig:bol-cooker.

**Blagden và muối.** Năm 1788, Blagden làm đông đặc nước có hòa tan muối và các chất khác. Ông thấy độ hạ của điểm đông đặc tăng tỉ lệ với lượng chất tan, như @eq:bol-freezing nói cho dung dịch loãng [@blagden1788].
:::

## Nguồn và tài liệu đọc thêm

- **Khí quyển chuẩn.** Khí quyển chuẩn Hoa Kỳ năm 1976 cho nhiệt độ, áp suất và khối lượng riêng của không khí trung bình tới độ cao $\qty{1000}{km}$. Nó cũng cho các công thức đứng sau các bảng của nó [@ussa1976].
- **Tính chất của nước.** NIST WebBook cho áp suất hơi bão hòa, các entanpi và khối lượng riêng của nước và hơi nước [@lemmon2026]. Các giá trị của nó lấy từ hệ công thức của Wagner và Pruss, hệ này cũng cho một phương trình ngắn cho áp suất hơi [@wagner2002].
- **Không khí trên Everest.** West và nhóm của ông mô tả cách họ đo áp suất trên đỉnh Everest năm 1981. Họ cũng giải thích vì sao áp suất ấy cao hơn khí quyển chuẩn [@west1983].
- **Nước muối.** Bodnar khớp các điểm đông đặc đo được của nước muối, tới tận điểm cùng tinh, bằng một phương trình ngắn [@bodnar1993]. @tbl:bol-brine và @fig:bol-freezing dùng phương trình khớp này.
- **Nước đá.** Sổ tay CRC cho khối lượng riêng của nước đá cùng nhiều tính chất khác của nước và nước đá [@haynes2016].
- **Khí áp kế trong điện thoại.** Ứng dụng phyphox đọc khí áp kế của điện thoại và lưu các số đọc [@staacks2018]. Bảng thông số của BMP280 cho khoảng đo và độ chính xác của một chip như vậy [@bosch2021bmp280].

## Giới hạn của mô hình

- **Một nhiệt độ.** @eq:bol-isothermal giữ không khí ở một nhiệt độ. Không khí thật lạnh dần khi lên cao, và mô hình cho áp suất quá cao, trên Everest cao hơn giá trị thật 4,0 kPa.
- **Không khí trung bình.** Khí quyển chuẩn là giá trị trung bình theo năm ở các vĩ độ trung bình. Vào một ngày ở một nơi, áp suất có thể lệch vài kilôpascan, và nhiệt độ sôi lệch tới khoảng một kelvin.
- **Nhiệt ẩn không đổi.** @eq:bol-cc coi $L_\mathrm{v}$ là hằng số. Trong khoảng $\qty{20}{K}$ quanh điểm xuất phát sai số nhỏ, nhưng ở $\qty{20}{°C}$ đường thẳng từ $\qty{100}{°C}$ cao hơn giá trị thật 21 phần trăm.
- **Hơi lí tưởng.** @eq:bol-cc-slope coi hơi là khí lí tưởng. Gần $\qty{100}{°C}$, hơi thật đặc hơn 1,6 phần trăm, và độ dốc tính ra nhỏ hơn giá trị thật khoảng 2 phần trăm.
- **Mặt phẳng của nước tinh khiết.** Áp suất hơi bão hòa của @def:bol-saturation thuộc về mặt phẳng của nước tinh khiết. Một bọt nhỏ cần áp suất cao hơn, còn muối hay đường trong nước làm giảm $p_\mathrm{s}$.
- **Van đứng yên.** @eq:bol-cooker coi quả nặng nằm yên trên lỗ thoát hơi cho tới khi nó nhấc lên. Quả nặng thật lắc lư, và áp suất dao động vài kilôpascan quanh giá trị trung bình. Nồi áp suất điện giữ một áp suất dư thấp hơn bằng một lò xo và một cảm biến.
- **Tốc độ nấu chín.** Việc tốc độ gấp đôi sau mỗi $\qty{10}{K}$ ở @sec:bol-pressure-cooker là một mô hình, không phải một phép đo. Thức ăn thật mềm ra qua nhiều biến đổi cùng lúc, mỗi biến đổi có năng lượng riêng của nó.
- **Dung dịch loãng.** @eq:bol-freezing đúng khi có ít hạt tan. Trên vài phần trăm muối, các ion hút lẫn nhau và giữ nước lại, và mô hình lệch tới $\qty{0.8}{K}$ (@tbl:bol-brine).
- **Sự bay hơi trong một hình vẽ.** @fig:bol-evaporation cho thấy sự cân bằng ở mặt nước, không cho tốc độ bay hơi. Vũng nước khô nhanh hay chậm còn tùy vào gió và vào lượng hơi đã có trong không khí.

## Ứng dụng ngày nay

- **Đồng hồ đo độ cao.** Đồng hồ, điện thoại và máy bay tìm độ cao của mình từ áp suất bằng @eq:bol-standard. Trước khi hạ cánh, phi công đặt áp suất ở sân bay, để thời tiết không làm lệch số đọc.
- **Nấu ăn ở trên cao.** Công thức cho vùng cao thêm thời gian hoặc thêm nước, vì nước sôi ở nhiệt độ thấp hơn. Nồi áp suất tăng áp suất, và cùng với nó là nhiệt độ sôi (@sec:bol-pressure-cooker).
- **Dự báo thời tiết.** Các trạm quy áp suất về mực nước biển bằng cùng các mô hình ấy. Nhờ vậy bản đồ so sánh được những nơi có độ cao khác nhau.
- **Nồi hấp tiệt trùng.** Bệnh viện và phòng thí nghiệm diệt vi trùng bằng hơi nước ở khoảng $\qty{121}{°C}$ trong một bình kín, một chiếc nồi áp suất làm bằng thép dày.
- **Muối trên đường và kem.** Muối làm tan băng trên đường và vỉa hè bằng cách hạ điểm đông đặc, xuống tới điểm cùng tinh. Cũng hỗn hợp nước đá và muối ấy làm đông kem làm bằng tay.
- **Làm mát bằng bay hơi.** Chum đất, khăn ướt và tháp giải nhiệt mất nhiệt khi nước bay hơi khỏi chúng, theo nhiệt ẩn của @sec:bol-phase-changes.

## Thảo luận

- Một công thức ghi "đun sôi 10 phút". Đó có phải cùng một chỉ dẫn ở Hà Nội và ở Đà Lạt không? Bạn sẽ thêm gì vào?
- Vì sao tai bạn ù khi đi thang máy hay đi đường đèo, nhưng không ù khi ngồi ở nhà cả ngày?
- Một người bạn nói rằng nước ở $\qty{90}{°C}$ không thể sôi. Hãy dùng @eq:bol-boiling để trả lời.
- Một nồi áp suất trên Phan Xi Păng sôi ở $\qty{114.9}{°C}$, nóng hơn mọi nồi để hở ở mực nước biển. Một nhóm leo núi có nên mang theo một chiếc không? Bạn còn cân nhắc những gì nữa?
- Một chiếc áo ướt phơi ở Hà Nội tháng Bảy sẽ khô nhanh hơn hay chậm hơn ở Đà Lạt tháng Mười Hai? Những hiệu ứng nào kéo theo mỗi chiều?

## Đi tiếp đến đâu

Áp suất không khí đến từ trọng lượng của lớp không khí phía trên. Gần mặt đất, nó giảm khoảng 11 phần trăm sau mỗi kilômét. Nước sôi khi áp suất hơi bão hòa của nó đạt tới áp suất không khí. Vì vậy nhiệt độ sôi giảm khoảng $\qty{3.3}{K}$ sau mỗi kilômét lên cao. Cũng sự cân bằng giữa chất lỏng và hơi ấy quyết định sương trên cỏ và các đám mây. Nó cũng quyết định độ ẩm làm giới hạn sự đổ mồ hôi trong Chương 4 của B1. Nồi áp suất tăng áp suất, và do đó tăng nhiệt độ sôi. Muối hạ điểm đông đặc bằng cách chiếm chỗ ở mặt nước đá. Cũng phép đếm các hạt tan ấy điều khiển sự thẩm thấu, dòng nước đi qua thành của các tế bào sống.
