---
title: Tranzito làm khoá
source: content/E2-electronics/04-transistors/02-trn-switch.md
source_hash: "645e3ffa"
translator: agent
reviewed_by: ""
---

Việc đơn giản nhất của tranzito là bật và tắt một tải. Chân của một bo mạch không cấp nổi dòng điện của một bóng đèn hay một rơle. Nó chỉ cấp được dòng điện cực gốc nhỏ, đủ để tranzito mang dòng điện lớn ấy. Mục này thiết kế một khoá như thế từ hai bảng thông số, của 2N3904 và của vi điều khiển trên Arduino Uno. Mục tìm điện trở cực gốc, kiểm tra rằng tranzito mở hẳn, và tính công suất nó tiêu hao. Sau đó mục đóng ngắt một cuộn dây, và tìm hiểu điốt mắc song song với cuộn dây trên @fig:trn-opening để làm gì.

## Bật đèn từ một chân

::: figure fig:trn-switch {fig=e2-04-switch width=0.7}
Một chân ở $\qty{0}{V}$ hoặc $\qty{5}{V}$ điều khiển cực gốc của một tranzito 2N3904 qua điện trở $\qty{470}{Ω}$. Cực góp nối một đèn LED, định mức $\qty{12}{V}$ và $\qty{60}{mA}$, xuống đất. Khi chân ở mức cao, cực gốc nhận từ $\qty{6.7}{mA}$ đến $\qty{9.3}{mA}$ và tranzito bão hoà. Khi chân ở mức thấp, không có dòng điện cực gốc và đèn tắt.
:::

Trong mạch quen dùng trên @fig:trn-switch, tranzito nằm dưới tải, nên cực phát của nó ở $\qty{0}{V}$, tức là đất của bo mạch. Một điện trở nối chân với cực gốc. Khi chân ở mức thấp, cực gốc không có dòng điện và tranzito ở vùng ngắt. Khi chân ở mức cao, một dòng điện chạy vào cực gốc, và tranzito mở. Tải có nguồn riêng, ở đây là $\qty{12}{V}$, không nhất thiết là nguồn của bo mạch; chỉ cần nối chung đất.

Khoá phải mở hẳn, không được mở một nửa. Trong vùng tích cực, tranzito sẽ nhận một phần hiệu điện thế của nguồn, và cùng với nó là một công suất lớn. Trong vùng bão hoà, nó chỉ nhận $V_\mathrm{CE} \approx \qty{0.2}{V}$. Muốn bão hoà, dòng điện cực gốc phải lớn hơn dòng điện của tải chia cho $\beta$, lấy $\beta$ nhỏ nhất trong bảng thông số. Khi đó mạch bên ngoài giới hạn dòng điện cực góp, chứ không phải tranzito. Người thiết kế chừa một khoảng dư rộng rãi, và bảng thông số của 2N3904 cho điện áp bão hoà ở $I_\mathrm{C}/I_\mathrm{B} = 10$. Đó là lựa chọn quen dùng: dòng điện cực gốc bằng một phần mười dòng điện của tải.

::: example ex:trn-lamp (Điện trở cực gốc của khoá bật đèn)
*Bài toán.* Một đèn lấy $\qty{60}{mA}$ từ nguồn $\qty{12}{V}$. Một tranzito 2N3904 đóng ngắt nó theo một chân của Arduino Uno, như trên @fig:trn-switch. Chọn điện trở cực gốc. Kiểm tra dòng điện của chân, rồi tìm hiệu điện thế của đèn và công suất của tranzito.

*Lời giải.* Nhắm tới $I_\mathrm{B} = \qty{60}{mA}/10 = \qty{6.0}{mA}$. Chân cho ít nhất $\qty{4.1}{V}$ khi nó cấp $\qty{20}{mA}$ [@atmel2015atmega328p]. Bảng thông số của tranzito cho phép $V_\mathrm{BE}$ lên tới $\qty{0.95}{V}$ khi bão hoà [@onsemi2021bjt]. Vậy điện trở nhiều nhất là
$$ R = \frac{\qty{4.1}{V} - \qty{0.95}{V}}{\qty{6.0}{mA}} = \qty{525}{Ω} . $$
Giá trị chuẩn ngay dưới là $\qty{470}{Ω}$. Nó cho ít nhất $(\qty{4.1}{V} - \qty{0.95}{V})/\qty{470}{Ω} = \qty{6.7}{mA}$. Nhiều nhất, với chân ở $\qty{5.0}{V}$ và $V_\mathrm{BE} = \qty{0.65}{V}$, nó cho $(\qty{5.0}{V} - \qty{0.65}{V})/\qty{470}{Ω} = \qty{9.3}{mA}$. Bảng thông số cho $V_\mathrm{CE}$ nhiều nhất là $\qty{0.3}{V}$ ở $\qty{50}{mA}$ với dòng điện cực gốc $\qty{5}{mA}$. Vậy đèn nhận ít nhất $\qty{11.7}{V}$, và tranzito nhận nhiều nhất $\qty{0.3}{V} \times \qty{60}{mA} = \qty{18}{mW}$.

*Kiểm tra.* Hệ số khuếch đại nhỏ nhất ở $\qty{50}{mA}$ là 60, nên dòng điện cực gốc $\qty{1.0}{mA}$ đã đủ; $\qty{6.7}{mA}$ lớn hơn sáu lần mức đó. Chân cấp chưa tới một nửa mức $\qty{20}{mA}$ của nó, và còn xa giới hạn $\qty{40}{mA}$. Tranzito nhận 3 % của mức $\qty{625}{mW}$.
:::

Sao không tăng dòng điện cực gốc thêm nữa cho chắc? Chân có giới hạn riêng, và bo mạch có một giới hạn chung cho mọi chân. Cũng không được bỏ điện trở cực gốc. Cực gốc và cực phát tạo thành một điốt, và một chân $\qty{5}{V}$ nối thẳng vào nó sẽ đẩy ra một dòng điện mà chỉ chân giới hạn được. Tranzito bão hoà cũng tắt chậm. Điện tích mà dòng điện cực gốc dư thừa tích lại trong cực gốc phải chảy ra hết trước. Với 2N3904, việc đó mất tới $\qty{200}{ns}$ [@onsemi2021bjt]. Con số ấy không đáng gì với một bóng đèn, nhưng quá lâu với một tín hiệu nhanh.

## Đường tải của rơle

::: figure fig:trn-saturation {fig=e2-04-saturation width=0.9}
Các đường đặc trưng ra của mô hình 2N3904, với dòng điện cực gốc từ $\qty{0.1}{mA}$ đến $\qty{0.4}{mA}$ và $\qty{6.7}{mA}$. Đường thẳng là đường tải của cuộn dây rơle trên @fig:trn-opening, $\qty{70}{Ω}$ từ nguồn $\qty{5}{V}$. Khi tắt, tranzito có $\qty{5}{V}$ và không có dòng điện. Khi mở một nửa, với dòng điện cực gốc $\qty{0.2}{mA}$, nó có $\qty{2.85}{V}$ và $\qty{31}{mA}$, và biến $\qty{87}{mW}$ thành nhiệt. Khi mở, với $\qty{6.7}{mA}$, nó có $\qty{0.17}{V}$ và $\qty{69}{mA}$, và chỉ biến $\qty{12}{mW}$ thành nhiệt.
:::

Cuộn dây của rơle trên @fig:trn-opening có điện trở $\qty{70}{Ω}$ và cần $\qty{5}{V}$. Khi tranzito nằm dưới cuộn dây, hiệu điện thế và dòng điện của nó tuân theo đường tải của Chương 1, @eq:ckt-load-line:
$$ I_\mathrm{C} = \frac{\qty{5.0}{V} - V_\mathrm{CE}}{\qty{70}{Ω}} . $$
@fig:trn-saturation vẽ đường này trên các đường đặc trưng ra, và điểm làm việc là chỗ nó cắt đường của dòng điện cực gốc. Mọi điểm của đường tải giữa hai đầu đều là một trạng thái có thể có của khoá.

Khi không có dòng điện cực gốc, điểm làm việc nằm ở đầu bên phải, $\qty{5}{V}$ và không có dòng điện. Với dòng điện cực gốc $\qty{0.2}{mA}$, nó nằm giữa đường tải, ở $\qty{2.85}{V}$ và $\qty{31}{mA}$. Cuộn dây nhận chưa tới một nửa hiệu điện thế của nó, nên rơle có thể không hút. Tranzito biến $\qty{2.85}{V} \times \qty{30.7}{mA} = \qty{87}{mW}$ thành nhiệt. Với dòng điện $\qty{6.7}{mA}$ từ điện trở cực gốc của @ex:trn-lamp, đường của dòng điện cực gốc đi gần như thẳng đứng ở mép trái. Điểm làm việc trượt xuống $\qty{0.17}{V}$ và $\qty{69}{mA}$, cuộn dây nhận $\qty{4.83}{V}$, và tranzito nhận $\qty{12}{mW}$. Khoá nên nằm ở hai đầu của đường tải. Nó phải đi qua khoảng giữa, nơi công suất lớn nhất, thật nhanh.

## Điốt song song với cuộn dây

Cuộn dây của rơle cũng là một cuộn cảm, có độ tự cảm tuỳ theo từng rơle. Khoảng $\qty{0.10}{H}$ là giá trị thường gặp ở một rơle nhỏ $\qty{5}{V}$; một máy đo độ tự cảm cho biết giá trị của rơle bạn dùng. Khi tranzito tắt, dòng điện của cuộn dây không thể dừng ngay. Ở E1 bạn đã thấy tia lửa mà nó gây ra ở một công tắc vừa mở (@fig:lac-flyback). Ở đây công tắc vừa mở là tranzito, và tia lửa sẽ xảy ra bên trong nó.

::: figure fig:trn-flyback {fig=e2-04-flyback width=1}
(a) Cuộn dây của một rơle, $\qty{70}{Ω}$ và $\qty{0.10}{H}$, được đóng ngắt bằng một tranzito 2N3904, với một điốt 1N4148 mắc song song với cuộn dây. (b) Dòng điện qua cuộn dây sau khi tranzito tắt ở $t = 0$. Khi có điốt (nét liền), dòng điện vòng qua điốt và tắt dần trong $\qty{2.9}{ms}$, còn cực góp ở dưới $\qty{5.9}{V}$. Khi không có điốt (nét đứt), hiệu điện thế của cực góp tăng tới khi tranzito bị đánh thủng, và dòng điện dừng trong vòng $\qty{0.12}{ms}$. Giả sử đánh thủng ở $\qty{60}{V}$.
:::

Hiệu điện thế sẽ lớn đến đâu? Cuộn dây tích $\tfrac12 LI^2 = \tfrac12 \times \qty{0.10}{H} \times (\qty{69}{mA})^2 = \qty{0.24}{mJ}$. Không có lối nào khác, dòng điện của nó nạp vào điện dung của tranzito và dây nối, khoảng $\qty{50}{pF}$. Như ở @est:lac-spark, hiệu điện thế sẽ đạt tới $I\sqrt{L/C}$, khoảng $\qty{3}{kV}$. Từ lâu trước đó, lớp chuyển tiếp của cực góp đã bị đánh thủng, ở đâu đó trên mức $\qty{40}{V}$ của bảng thông số. Chỗ đánh thủng mang dòng điện của cuộn dây trong một phần mười mili giây. Nó biến năng lượng thành nhiệt trong một điểm rất nhỏ của tinh thể. Một xung như thế có thể chưa giết tranzito, nhưng rơle thì đóng ngắt hàng nghìn lần.

::: definition def:trn-flyback (Điốt dập)
**Điốt dập** là một điốt mắc song song với một tải cảm, với catốt ở đầu dương, để nó chặn dòng khi tải đang bật. Khi khoá tắt, nó cho dòng điện của tải một đường khép kín. Nó giữ hiệu điện thế trên khoá ở mức hiệu điện thế nguồn cộng thêm sụt áp của một điốt.
:::

Khi có điốt, dòng điện của cuộn dây rời tranzito đã tắt và vòng qua điốt, như trên @fig:trn-flyback. Cực góp nằm trên nguồn một sụt áp điốt, ở $\qty{5}{V} + \qty{0.84}{V} = \qty{5.84}{V}$, khi 1N4148 mang $\qty{69}{mA}$. Năng lượng của cuộn dây đi vào điện trở của chính nó và vào điốt. Điốt phải mang toàn bộ dòng điện của cuộn dây trong một lúc. Một 1N4148 làm được việc đó: nó chịu được $\qty{300}{mA}$ không đổi [@vishay2024diode].

::: example ex:trn-flyback (Cuộn dây giữ dòng bao lâu)
*Bài toán.* Cuộn dây trên @fig:trn-flyback mang $I_0 = \qty{69}{mA}$ khi tranzito tắt. Coi sụt áp của điốt là một hằng số $V_\mathrm{D} = \qty{0.8}{V}$. Dòng điện mất bao lâu để về không?

*Lời giải.* Theo vòng mạch, cuộn dây đẩy dòng điện của nó qua điện trở của nó và qua điốt: $L\,\mathrm{d}I/\mathrm{d}t = -(RI + V_\mathrm{D})$. Nghiệm bắt đầu từ $I_0$ là
$$ I(t) = \left(I_0 + \frac{V_\mathrm{D}}{R}\right)\mathrm{e}^{-t/\tau} - \frac{V_\mathrm{D}}{R} , \qquad \tau = \frac{L}{R} = \frac{\qty{0.10}{H}}{\qty{70}{Ω}} = \qty{1.43}{ms} . $$
Nó về không ở
$$ t_0 = \tau\ln\left(1 + \frac{RI_0}{V_\mathrm{D}}\right) = \qty{1.43}{ms} \times \ln\left(1 + \frac{\qty{70}{Ω} \times \qty{69}{mA}}{\qty{0.8}{V}}\right) = \qty{2.8}{ms} . $$

*Kiểm tra.* Nếu điốt không có sụt áp, dòng điện sẽ giảm theo @eq:lac-lr-fall và không bao giờ về không; sụt áp làm nó kết thúc. Đường cong trên @fig:trn-flyback, dùng đường đặc trưng thật của 1N4148, cho $\qty{2.9}{ms}$. Sụt áp của điốt thật nhỏ hơn khi dòng điện nhỏ, nên dòng điện kết thúc muộn hơn một chút.
:::

Điốt cũng có cái giá của nó: trong khi dòng điện của cuộn dây tắt dần, rơle vẫn đóng. Nó chỉ nhả khi dòng điện giảm dưới dòng nhả của nó, thường bằng một phần mười dòng điện đầy đủ. Trên @fig:trn-flyback, việc đó mất khoảng $\qty{2}{ms}$, một độ trễ không đáng kể với một máy bơm. Muốn nhả nhanh hơn, mắc thêm một điốt Zener nối tiếp với điốt dập để cực góp lên cao hơn, và dòng điện giảm nhanh hơn. Khi đó cực góp phải ở dưới mức $\qty{40}{V}$ của tranzito. Cũng điốt ấy bảo vệ khoá của động cơ, nam châm điện hay van điện từ; cuộn dây nào cũng cần một điốt như thế.

::: check chk:trn-switch
1. Một tranzito 2N3904 phải đóng ngắt $\qty{100}{mA}$ từ một chân $\qty{5.0}{V}$. Với hệ số khuếch đại cưỡng bức bằng 10 và $V_\mathrm{BE} = \qty{0.95}{V}$, nó cần điện trở cực gốc bao nhiêu? Dòng điện của chân có được phép không?
2. Trên đường tải của @fig:trn-saturation, công suất của tranzito lớn nhất ở $V_\mathrm{CE}$ bằng bao nhiêu, và lớn đến đâu?
3. Điốt dập mắc theo chiều nào: catốt nối vào nguồn hay vào cực góp? Nếu mắc ngược, tranzito sẽ ra sao?
4. Một cuộn dây $\qty{0.20}{H}$ và $\qty{100}{Ω}$ mang $\qty{50}{mA}$. Tìm năng lượng nó tích, và hiệu điện thế của cực góp khi có điốt dập, với nguồn $\qty{5}{V}$.
:::
