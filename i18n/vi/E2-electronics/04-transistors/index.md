---
title: Tranzito
source: content/E2-electronics/04-transistors/index.md
source_hash: "049cfd7d"
translator: agent
reviewed_by: ""
---

::: figure fig:trn-opening {fig=e2-04-opening width=1}
Một bo mạch bật máy bơm qua ba nấc dòng điện. Chân D7 của bo Arduino Uno đẩy khoảng $\qty{7}{mA}$ qua điện trở $\qty{470}{Ω}$ vào cực gốc của tranzito 2N3904. Tranzito cho $\qty{69}{mA}$ chạy qua cuộn dây $\qty{70}{Ω}$ của một rơle $\qty{5}{V}$. Tiếp điểm của rơle đóng mạch thứ hai, trong đó một ắc quy $\qty{12}{V}$ đẩy $\qty{2}{A}$ qua một máy bơm nhỏ. Điốt mắc song song với cuộn dây bảo vệ tranzito khi nó ngắt.
:::

Một chậu cây ngoài ban công cần tưới mỗi sáng, và bo Arduino thì biết giờ. Một máy bơm nhỏ của bể cá làm được việc ấy: nó lấy $\qty{2}{A}$ từ một ắc quy $\qty{12}{V}$. Chân của bo mạch cho $\qty{5}{V}$, và bảng thông số chỉ cho phép lấy từ nó tối đa $\qty{40}{mA}$, còn khi dùng bình thường là $\qty{20}{mA}$ [@atmel2015atmega328p]. Nối thẳng vào máy bơm, chân ấy sẽ hỏng ngay, còn máy bơm thậm chí không quay. Cần có một thứ để dòng điện nhỏ của chân điều khiển một dòng điện lớn gấp trăm lần.

@fig:trn-opening cho thấy cách làm thường gặp. Chân đẩy vài miliampe vào một tranzito. Tranzito cho dòng gấp mười lần chạy qua cuộn dây của một rơle. Rơle đóng một tiếp điểm mang dòng điện của máy bơm. Hai nấc từ $\qty{7}{mA}$ lên $\qty{2}{A}$ là những nấc điều khiển, chứ không phải nấc năng lượng. Năng lượng của máy bơm lấy từ ắc quy của nó, năng lượng của cuộn dây lấy từ nguồn $\qty{5}{V}$. Chân chỉ quyết định khi nào chúng được chạy. Micrô cho vài milivôn, còn loa cần vài vôn. Cũng ý ấy, dùng nhẹ nhàng hơn, tạo ra tín hiệu lớn từ tín hiệu nhỏ. Vì vậy câu hỏi của chương này là: làm thế nào một dòng điện nhỏ điều khiển được một dòng điện lớn?

Chương 3 đã gặp một linh kiện có đường đặc trưng cong: điốt, có dòng điện tăng theo hàm mũ của hiệu điện thế. Tranzito là hai lớp chuyển tiếp như thế, quay lưng vào nhau trong cùng một tinh thể, nằm sát đến mức lớp này điều khiển lớp kia. Nó có ba cực. Dòng điện hay hiệu điện thế nhỏ ở một cực đặt ra dòng điện lớn giữa hai cực còn lại. Dòng điện lớn lấy từ nguồn, không phải từ tín hiệu nhỏ. Vì thế tranzito vừa đóng ngắt được, vừa khuếch đại được.

Trước hết, chương mô tả tranzito lưỡng cực theo bảng thông số của 2N3904. Chương đưa ra định luật hàm mũ và hệ số khuếch đại dòng điện của nó, rồi đến các đường đặc trưng và các giới hạn. Tiếp theo, chương dùng tranzito làm khoá đóng ngắt cho một đèn và cho cuộn dây của rơle. Chương tìm hiểu điốt mắc song song với cuộn dây để làm gì. Rồi chương gặp loại tranzito thứ hai, MOSFET, được điều khiển bằng hiệu điện thế mà hầu như không cần dòng điện. Chương đóng ngắt nó từ chân $\qty{3.3}{V}$ của bo ESP32. Nửa sau của chương biến tranzito thành bộ khuếch đại. Nó chọn một điểm làm việc mà độ phân tán của $\beta$ hầu như không làm xê dịch. Nó tìm hệ số khuếch đại với tín hiệu nhỏ từ độ dốc của định luật hàm mũ. Rồi nó gặp các giới hạn của một tranzito: độ méo, phần dao động bị xén ở hai đầu, và hiệu ứng Miller. Chương kết thúc bằng một bài thực hành lắp bộ khuếch đại chạy pin $\qty{9}{V}$ và đo hệ số khuếch đại cùng độ méo của nó bằng card âm thanh.

Chương này dùng đường tải và điểm làm việc của Chương 1, cùng định luật điốt và điện áp nhiệt của Chương 3. Từ E1, nó lấy cuộn cảm, có dòng điện không thể dừng ngay lập tức. Nó dùng hàm mũ và logarit.

## Mục tiêu

Sau chương này, bạn có thể:

- mô hình hoá tranzito lưỡng cực bằng định luật hàm mũ giữa cực gốc và cực phát và bằng hệ số khuếch đại dòng điện, với các số liệu trong bảng thông số của 2N3904;
- đọc các đường đặc trưng ra của tranzito, gọi tên ba vùng của nó, và kiểm tra một thiết kế theo các giới hạn về hiệu điện thế, dòng điện và công suất;
- chọn điện trở cực gốc của khoá tranzito từ bảng thông số của vi điều khiển, và kiểm tra rằng tranzito bão hoà cả với linh kiện kém nhất;
- dùng một điốt để bảo vệ tranzito khi nó đóng ngắt một cuộn dây, và tìm thời gian để dòng điện của cuộn dây tắt hẳn;
- mô hình hoá MOSFET bằng điện áp ngưỡng và các đường đặc trưng của nó, với các số liệu trong bảng thông số của 2N7000, và cho biết chân $\qty{3.3}{V}$ có mở được nó hay không;
- phân cực tranzito làm bộ khuếch đại sao cho điểm làm việc hầu như không phụ thuộc vào $\beta$, và tìm hệ số khuếch đại với tín hiệu nhỏ;
- giải thích một điện trở ở cực phát đổi hệ số khuếch đại lấy một hệ số khuếch đại ổn định và độ méo nhỏ hơn ra sao, và đo cả hai trên một tầng do chính bạn lắp.

## Bạn đã sẵn sàng chưa?

Chương này dùng đường tải, định luật điốt, dòng điện của cuộn cảm và nhiệt toả ra trên điện trở. Hãy thử trả lời các câu hỏi. Nếu sai câu nào, hãy đọc lại @sec:ckt-parts-as-models, @eq:dio-voltage, @eq:lac-lr-fall và @sec:dio-shockley.

::: check chk:trn-ready
1. Một nguồn $\qty{5.0}{V}$ cấp điện cho một tải qua $\qty{70}{Ω}$. Đường tải cắt hai trục ở đâu? Ở điểm giữa đường tải, tải tiêu thụ công suất bao nhiêu?
2. Một lớp chuyển tiếp silic có $n = 1$ mang $\qty{1.0}{mA}$ ở $\qty{0.65}{V}$. Nó cần hiệu điện thế bao nhiêu để mang $\qty{10}{mA}$, và để mang $\qty{0.1}{mA}$?
3. Một cuộn dây $\qty{0.10}{H}$ và $\qty{70}{Ω}$ đang mang $\qty{69}{mA}$, rồi dòng điện của nó chạy vòng qua một mạch kín không có nguồn. Tìm hằng số thời gian, và dòng điện sau $\qty{3}{ms}$.
4. Ở $\qty{69}{mA}$, cuộn dây trong câu 3 tích bao nhiêu năng lượng?
5. Một linh kiện biến $\qty{0.50}{W}$ thành nhiệt, và nhiệt độ của nó tăng $\qty{200}{K}$ cho mỗi oát. Trong phòng ở $\qty{25}{°C}$, nó nóng đến bao nhiêu độ?
:::

## Dự đoán

::: figure fig:trn-predict {fig=e2-04-predict width=0.8}
Một tranzito 2N3904 có một nguồn điều chỉnh được nối giữa cực gốc và cực phát, và một nguồn $\qty{5.0}{V}$ nối qua ampe kế đến cực góp. Khi giữa cực gốc và cực phát có $\qty{0.60}{V}$, ampe kế chỉ $\qty{0.14}{mA}$. Nguồn được vặn lên $\qty{0.66}{V}$, tăng 10 %. Bây giờ ampe kế chỉ bao nhiêu?
:::

Trước khi đọc tiếp, hãy nhìn @fig:trn-predict. Hiệu điện thế giữa cực gốc và cực phát của tranzito đặt ra dòng điện của cực góp. Ở $\qty{0.60}{V}$, cực góp có dòng $\qty{0.14}{mA}$. Bạn vặn nguồn lên thêm 10 %, tới $\qty{0.66}{V}$. Dòng điện có tăng 10 %, lên $\qty{0.15}{mA}$, không? Nó có tăng gấp đôi, hay làm điều gì khác? Hãy ghi ra một con số và một lí do. @ex:trn-ten-percent cho câu trả lời.
