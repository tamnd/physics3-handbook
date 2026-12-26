---
title: Giao thoa
source: content/E3-optics/07-optical-interference/index.md
source_hash: "034b04c4"
translator: agent
reviewed_by: ""
---

Hãy thổi bong bóng xà phòng và giữ yên. Các dải màu trượt trên bong bóng và thay đổi khi nước trong màng chảy xuống. Ngay trước khi bong bóng vỡ, một mảng đen hiện ra ở đỉnh. Sau cơn mưa, bạn thấy cũng những màu đó trên mặt đường ướt, nơi giọt dầu đã loang thành vết mỏng (@fig:ifr-opening). Vậy mà cả xà phòng lẫn dầu đều không có màu riêng. Chai nước xà phòng thì trong suốt, giọt dầu cũng vậy.

::: figure fig:ifr-opening {fig=e3-07-opening width=1}
Màu sắc không cần thuốc nhuộm. (a) Màng xà phòng trên vòng dây, dựng thẳng đứng, chảy xuống nên mỏng ở trên và dày hơn ở dưới. Các màu được tính cho ánh sáng trắng phản xạ trên màng có chiết suất 1,333, và dải trên cùng màu đen. (b) Vết dầu trên mặt đường ướt, dày nhất ở giữa, với các màu được tính cho dầu có $n = 1{,}47$ trên nước.
:::

Vậy các màu từ đâu ra? Màng xà phòng phản xạ ánh sáng hai lần, một lần ở mặt trước và một lần ở mặt sau. Trường của hai sóng phản xạ cộng lại ở nơi chúng gặp nhau. Chương 6 đã tìm xem mỗi lần phản xạ mạnh bao nhiêu (@sec:frs-coefficients). Chương này cộng hai sóng cùng với pha của chúng, và hỏi vì sao hai lần phản xạ trên màng mỏng hơn sợi tóc lại tạo ra màu. Cũng phép cộng sóng đó có thể đo độ dài cỡ một phần vạn milimét.

Trước hết, chương cộng hai chùm sáng và tìm các vân sáng và vân tối mà chúng tạo ra (@sec:ifr-two-beams). Sau đó, chương tách một sóng thành hai bằng cặp khe, như Young đã làm (@sec:ifr-young). Tiếp theo, chương tách sóng ở hai mặt của màng mỏng (@sec:ifr-films). Điều này giải thích màng xà phòng, vết dầu, vân tròn Newton và lớp phủ trên ống kính camera. Sau đó, chương dựng giao thoa kế Michelson, dụng cụ đo độ dài bằng cách đếm vân (@sec:ifr-michelson). Chương xem thí nghiệm của Michelson và Morley là một phép đo như vậy (@sec:ifr-michelson-morley). Chương kết thúc bằng giao thoa kế Michelson trên bàn bếp (@sec:ifr-michelson-lab).

## Mục tiêu

Sau chương này bạn có thể:

- cộng hai sóng ánh sáng bằng phasor, rồi tìm độ rọi năng lượng $I_1 + I_2 + 2\sqrt{I_1 I_2}\cos\delta$ và độ rõ của vân;
- tính các vân của hai khe Young với ánh sáng và các vân của gương Lloyd;
- tính màu của màng mỏng có kể đến sự đổi pha khi phản xạ, tính vân tròn Newton và lớp phủ của thấu kính;
- mô tả giao thoa kế Michelson: các vân, việc đếm vân và độ dài mà nó đo;
- xem số liệu Michelson-Morley năm 1887 như một phép đo bằng giao thoa kế;
- đo bước sóng của laser và sự nở vì nhiệt của thanh kim loại bằng giao thoa kế Michelson.

## Bạn đã sẵn sàng chưa?

Chương này dùng giao thoa của hai nguồn ở M2, hệ số phản xạ ở Chương 6 và quang lộ ở Chương 1. Hãy thử trả lời các câu hỏi. Nếu trả lời sai, hãy đọc mục mà câu hỏi nêu tên.

::: check chk:ifr-ready
1. Hai sóng âm cùng tần số tới một điểm với cường độ $I_1$ và $I_2 = I_1/4$. Tìm cường độ lớn nhất và nhỏ nhất khi độ lệch pha của chúng thay đổi. (M2, Chương 12, @sec:itf-two-intensity)
2. Hai loa cách nhau $d = \qty{1.0}{m}$ phát cùng một âm, cùng pha. Ở rất xa, theo hướng hợp góc $30^\circ$ với đường thẳng đi qua điểm giữa và vuông góc với đường nối hai loa, tìm hiệu đường đi. (M2, Chương 12, @eq:itf-far-delta)
3. Ánh sáng trong không khí gặp nước có $n = 1{,}333$ dọc theo pháp tuyến. Tìm hệ số phản xạ $r$ của trường, và cho biết trường phản xạ có đổi dấu không. Làm tương tự với ánh sáng trong nước gặp không khí. (Chương 6, @eq:frs-normal)
4. Tìm quang lộ của \qty{1.0}{\micro m} nước, $n = 1{,}333$, và bước sóng trong nước của ánh sáng \qty{600}{nm}. (Chương 1, @eq:lit-optical-path và @eq:lit-lambda-n)
5. Tìm môđun $\lvert 1 + 0{,}5e^{i\pi/3} \rvert$ của tổng hai số phức. (F3, Chương 1)
:::

## Dự đoán

::: figure fig:ifr-predict {fig=e3-07-predict width=0.75}
Hai khe và laser. (a) Laser chiếu sáng hai khe hẹp đặt gần nhau, và các vân sáng, vân tối chạy ngang bức tường ở xa. (b) Tấm bìa che một khe, và dấu hỏi nằm ở chỗ một vân tối của (a).
:::

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn cho câu hỏi về @fig:ifr-predict. Tấm bìa chặn một nửa ánh sáng tới bức tường. Ở chỗ một vân tối của (a), bức tường vẫn tối, tối hơn hay sáng hơn? Hãy đoán cho chỗ này và cho chỗ một vân sáng, rồi cho biết ánh sáng ở mỗi chỗ thay đổi bao nhiêu. @sec:ifr-young cho câu trả lời.
