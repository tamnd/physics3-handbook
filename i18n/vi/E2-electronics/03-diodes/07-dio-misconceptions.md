---
title: Quan niệm sai
source: content/E2-electronics/03-diodes/07-dio-misconceptions.md
source_hash: "744d0ca5"
translator: agent
reviewed_by: ""
---

Có năm ý tưởng sai hay gặp về điốt. Mỗi ý tưởng dưới đây đi kèm bằng chứng chống lại nó.

::: misconception mis:dio-fixed-drop (Điốt luôn sụt áp đúng 0,7 V)
Hiệu điện thế trên điốt phụ thuộc vào dòng điện, nhiệt độ và loại điốt. Điốt 1N4148 có $\qty{0.49}{V}$ ở $\qty{0.1}{mA}$, $\qty{0.62}{V}$ ở $\qty{1}{mA}$ và $\qty{0.87}{V}$ ở $\qty{100}{mA}$ (@sec:dio-one-way). Mỗi lần dòng điện tăng gấp mười, hiệu điện thế tăng thêm $n \times \qty{59}{mV}$, khoảng $\qty{0.12}{V}$ với điốt này (@eq:dio-decade). Ở dòng điện cố định, hiệu điện thế giảm khoảng $\qty{2}{mV}$ cho mỗi kelvin (@fig:dio-temperature). Điốt Schottky sụt áp khoảng $\qty{0.4}{V}$ (@sec:dio-charger), còn LED đỏ sụt áp $\qty{1.8}{V}$ (@sec:dio-zener-led). Con số $\qty{0.7}{V}$ là mô hình thứ hai trong ba mô hình (@fig:dio-models). Nó đủ dùng khi nguồn lớn gấp nhiều lần độ sụt áp, nhưng sai từ một phần mười vôn trở lên ở dòng nhỏ.
:::

::: misconception mis:dio-turn-on (Điốt chỉ dẫn điện khi hiệu điện thế vượt quá "điện áp mở")
Đường đặc trưng của điốt không có góc nào. Với thang $\qty{100}{mA}$, dòng điện có vẻ bắt đầu ở gần $\qty{0.65}{V}$, nhưng với thang $\qty{1}{mA}$, cũng đường ấy rời trục ở gần $\qty{0.45}{V}$ (@fig:dio-curve). Chỗ gập dịch chuyển theo thang vẽ. Theo định luật ở @sec:dio-shockley, dòng điện tăng theo cùng một hệ số cho mỗi bước hiệu điện thế, kể cả ở những hiệu điện thế rất thấp. Bản ghi mẫu của bài thực hành có $\qty{3.3}{\mu A}$ qua 1N4148 ở chỉ $\qty{0.31}{V}$ (@lab:dio-iv). Dòng ấy nhỏ đối với một bóng đèn, nhưng lớn đối với một cảm biến ánh sáng hay một chiếc đồng hồ chạy nhiều năm bằng một viên pin.
:::

::: misconception mis:dio-charger-transformer (Bên trong bộ sạc điện thoại có một biến áp lớn cho 50 Hz)
Bộ sạc hoàn toàn không có biến áp nào làm việc ở tần số điện lưới. Trước hết, nó chỉnh lưu điện lưới vào một tụ lọc nguồn ở khoảng $\qty{300}{V}$. Sau đó, nó băm hiệu điện thế ấy ở khoảng $\qty{100}{kHz}$ qua một biến áp ferit nhỏ (@fig:dio-charger). Tích số vòng dây và tiết diện của biến áp phải tỉ lệ với $1/(fB_0)$, và ở $\qty{100}{kHz}$ tích ấy nhỏ hơn khoảng 330 lần so với ở $\qty{50}{Hz}$ (@est:dio-core). Vì thế biến áp của bộ sạc chỉ to bằng đầu ngón tay (@fig:dio-core). Khi bộ sạc đang cắm điện, các bộ phận của nó vẫn nối với điện lưới, nên không bao giờ được mở nó ra (@sec:dio-charger).
:::

::: misconception mis:dio-led-battery (Có thể nối thẳng LED vào pin)
LED cần được cấp một dòng điện, chứ không phải một hiệu điện thế. Đường đặc trưng của nó dốc đến mức chỉ cần tăng $\qty{0.1}{V}$ là dòng điện tăng khoảng 8 lần. Độ chênh $\qty{0.4}{V}$ giữa hai LED đỏ cùng loại ứng với hệ số 3600 (@sec:dio-zener-led). Một viên pin làm LED này sáng đẹp có thể để LED khác tối om hoặc làm cháy nó. Một điện trở mắc nối tiếp sẽ quyết định dòng điện. Điện trở $\qty{330}{Ω}$ trên nguồn $\qty{5.0}{V}$ cho LED đỏ $\qty{9.8}{mA}$, và khoảng chênh của LED chỉ làm dòng này thay đổi một phần tám (@ex:dio-led-resistor). Một món đồ chơi có LED gắn trên viên pin cúc áo nhỏ chạy được chỉ vì viên pin có điện trở trong lớn. Điện trở trong ấy làm thay việc của điện trở mắc nối tiếp.
:::

::: misconception mis:dio-photodiode-voltage (Điốt quang cho một hiệu điện thế tỉ lệ với ánh sáng)
Dòng điện của điốt quang tỉ lệ với ánh sáng, còn hiệu điện thế của nó thì không. BPW34 cho $\qty{75}{\mu A}$ cho mỗi klx, từ $\qty{10}{lx}$ đến $\qty{10}{klx}$ (@sec:dio-zener-led). Vôn kế mắc trên một điốt quang để trần đo điện áp hở mạch, vốn chỉ tăng theo logarit của ánh sáng (@eq:dio-voc). Nó chỉ $\qty{0.34}{V}$ ở $\qty{500}{lx}$ và $\qty{0.42}{V}$ ở $\qty{10}{klx}$, sáng gấp hai mươi lần. Muốn đo ánh sáng, hãy giữ điốt ở phân cực ngược và cho dòng điện của nó chạy qua một điện trở. Khi đó, $\qty{4.7}{kΩ}$ cho $\qty{0.18}{V}$ ở $\qty{500}{lx}$ và $\qty{3.5}{V}$ ở $\qty{10}{klx}$ (@ex:dio-bpw34).
:::
