---
title: Điốt
source: content/E2-electronics/03-diodes/index.md
source_hash: "dddd8bd5"
translator: agent
reviewed_by: ""
---

::: figure fig:dio-opening {fig=e2-03-opening width=1}
Cái đi vào một bộ sạc điện thoại và cái đi ra, vẽ trong cùng $\qty{40}{ms}$. (a) Hiệu điện thế của ổ cắm điện, $\qty{230}{V}$ hiệu dụng ở $\qty{50}{Hz}$: một đường hình sin có biên độ $\qty{325}{V}$, đổi dấu một trăm lần mỗi giây. (b) Hiệu điện thế ở đầu cắm USB của bộ sạc, $\qty{5.0}{V}$, như đồng hồ đo ở thang vôn một chiều đọc được: không đổi, và luôn có một dấu. Hai đồ thị có thang dọc khác nhau.
:::

Cắm bộ sạc điện thoại vào ổ điện, rồi đặt đồng hồ vạn năng ở thang vôn một chiều vào hai chân của đầu cắm USB. Đồng hồ chỉ $\qty{5.0}{V}$, và số chỉ đứng yên. Bây giờ hãy xem cái gì đi vào bộ sạc (@fig:dio-opening). Ổ cắm cho $\qty{230}{V}$ hiệu dụng ở $\qty{50}{Hz}$, ở Việt Nam là $\qty{220}{V}$. Đó là một đường hình sin vọt lên $\qty{325}{V}$, rồi quay về qua số không xuống $\qty{-325}{V}$, năm mươi lần mỗi giây. Điện thoại thì cần một hiệu điện thế nhỏ và không bao giờ đổi dấu. Một chiếc hộp cỡ ngón tay cái biến thứ này thành thứ kia.

Chương 2 đã cho thấy một mạng gồm điện trở, tụ điện và cuộn cảm làm được gì với một hàm sin. Nó làm hàm sin lớn lên hoặc nhỏ đi và dịch nó đi, chỉ có thế. Hàm sin $\qty{50}{Hz}$ đi vào thì hàm sin $\qty{50}{Hz}$ đi ra. Biến áp có thể làm nó nhỏ đi, nhưng nó vẫn là một hàm sin có giá trị trung bình bằng không. Không mạng nào như thế tạo được một hiệu điện thế không đổi từ một hàm sin, vì mọi linh kiện trong đó đều tuyến tính. Muốn từ hai dấu lấy ra một dấu, bộ sạc cần một linh kiện đối xử khác nhau với hai dấu. Linh kiện đó là điốt.

Điốt cho dòng điện đi qua theo một chiều và hầu như chặn hẳn theo chiều kia. Đây là linh kiện đầu tiên trong tập này không tuân theo định luật Ohm, và cũng là linh kiện đơn giản nhất trong số đó. Đường đặc trưng vôn-ampe của nó không phải một đường thẳng mà là một hàm mũ, và hàm mũ ấy sinh ra từ vật lí của lớp chuyển tiếp bên trong điốt. Vì vậy câu hỏi của chương nghe có vẻ thực dụng, nhưng cũng là một câu hỏi vật lí: bộ sạc điện thoại biến điện xoay chiều thành điện một chiều như thế nào?

Trước hết, chương mô tả điốt như một linh kiện, dựa vào bảng thông số của một điốt nhỏ thông dụng, 1N4148. Chương đưa ra ba mô hình của điốt, mỗi mô hình hợp với một số câu hỏi. Sau đó là định luật hàm mũ của điốt, cho biết hiệu điện thế trên điốt thay đổi thế nào theo dòng điện và theo nhiệt độ. Có điốt trong tay, chương dựng các mạch chỉnh lưu, làm phẳng điện áp ra bằng một tụ điện và tìm phần gợn sóng còn lại. Rồi chương mở một bộ sạc điện thoại trên giấy, để xem vì sao nó nhỏ như vậy. Nửa sau của chương gặp những điốt làm việc khác. Điốt Zener giữ một hiệu điện thế, LED phát ra ánh sáng, còn điốt quang đo ánh sáng. Chương kết thúc bằng một bài thực hành đo đường đặc trưng của điốt bằng bo mạch Arduino.

Chương này dùng đường tải và mạch tương đương Norton của Chương 1, cùng đáp ứng tần số của Chương 2. Từ E1, nó lấy sự phóng điện của tụ điện qua điện trở, giá trị hiệu dụng và biến áp. Nó dùng hàm mũ và logarit.

## Mục tiêu

Sau chương này, bạn có thể:

- đọc đường đặc trưng của điốt từ bảng thông số, và chọn mô hình đủ tốt cho một câu hỏi: công tắc, sụt áp cố định hay sụt áp kèm điện trở;
- tìm dòng điện của một mạch có điốt từ đường tải, và nói mỗi mô hình sai bao nhiêu;
- dùng định luật hàm mũ của điốt, tìm hiệu điện thế trên nó tăng bao nhiêu khi dòng điện tăng mười lần, và tìm hệ số lí tưởng từ hai số đo;
- thiết kế mạch chỉnh lưu có tụ lọc, tìm điện áp gợn sóng, và giải thích vì sao các điốt của mạch mang những xung dòng ngắn mà lớn;
- mô tả các tầng của bộ sạc điện thoại, giải thích vì sao nó có thể nhỏ và vì sao không được mở nó ra;
- chọn điện trở cho LED, dùng điốt Zener làm nguồn tham chiếu, và dùng điốt quang như một nguồn dòng;
- đo đường đặc trưng của một điốt nhỏ và của một LED đỏ, và tìm hệ số lí tưởng của chúng kèm độ bất định.

## Bạn đã sẵn sàng chưa?

Chương này dùng đường tải, sự phóng điện của tụ điện, giá trị hiệu dụng và logarit. Hãy thử các câu hỏi. Nếu có câu trả lời sai, hãy đọc lại @sec:ckt-parts-as-models, @eq:cur-rc-discharge, @eq:lac-rms và @eq:far-transformer.

::: check chk:dio-ready
1. Một nguồn $\qty{5.0}{V}$ cấp điện cho một điện trở $\qty{1.0}{kΩ}$ mắc nối tiếp với một tải. Viết phương trình đường tải, và tìm các điểm nó cắt hai trục.
2. Một tụ điện $\qty{1000}{\mu F}$ được nạp đến $\qty{12}{V}$ rồi phóng điện qua $\qty{120}{Ω}$. Tìm hằng số thời gian, và hiệu điện thế sau $\qty{10}{ms}$. So sánh độ giảm đó với độ giảm khi cũng tụ điện ấy cấp một dòng không đổi $\qty{100}{mA}$ trong cùng thời gian.
3. Một hàm sin có giá trị hiệu dụng $\qty{9.0}{V}$. Biên độ của nó là bao nhiêu?
4. Một biến áp có 2000 vòng dây ở cuộn sơ cấp và 80 vòng ở cuộn thứ cấp. Từ $\qty{230}{V}$ hiệu dụng, nó cho hiệu điện thế hiệu dụng bao nhiêu?
5. Tìm $\ln 10$, $\mathrm{e}^{4{,}6}$, và giá trị $x$ để $\mathrm{e}^{x} = 1000$.
:::

## Dự đoán

::: figure fig:dio-predict {fig=e2-03-predict width=0.8}
Một điốt nhỏ, 1N4148, mắc nối tiếp với một điện trở và một nguồn điều chỉnh được. Khi chỉnh nguồn để dòng điện bằng $\qty{1.0}{mA}$, vôn kế chỉ khoảng $\qty{0.6}{V}$ trên điốt. Tăng nguồn cho đến khi dòng điện bằng $\qty{10}{mA}$. Bây giờ vôn kế chỉ bao nhiêu?
:::

Trước khi đọc tiếp, hãy nhìn @fig:dio-predict. Một điốt silic nhỏ cho $\qty{1.0}{mA}$ đi qua khi hiệu điện thế trên nó khoảng $\qty{0.6}{V}$. Bạn tăng nguồn cho đến khi dòng điện lớn gấp mười, $\qty{10}{mA}$. Một điện trở khi đó sẽ cần hiệu điện thế gấp mười, $\qty{6}{V}$. Còn điốt cần bao nhiêu: $\qty{6}{V}$, $\qty{1.2}{V}$, hay một giá trị khác? Hãy viết ra một con số và một lí do. @ex:dio-decade cho câu trả lời từ bảng thông số.
