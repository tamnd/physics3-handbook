---
title: Điốt Zener, LED và điốt quang
source: content/E2-electronics/03-diodes/05-dio-zener-led.md
source_hash: "56d34ca4"
translator: agent
reviewed_by: ""
---

Các điốt cho đến giờ đều là van. Ba loại điốt khác dùng chính những gì một chiếc van phải tránh: sự đánh thủng, và ánh sáng mà lớp chuyển tiếp có thể phát ra hoặc hấp thụ. Điốt Zener làm việc ở vùng đánh thủng và giữ một hiệu điện thế cố định. Điốt phát quang biến dòng điện thành ánh sáng, còn điốt quang biến ánh sáng thành dòng điện. Cả ba đều là lớp chuyển tiếp pn, và định luật ở @sec:dio-shockley vẫn mô tả đường đặc trưng thuận của chúng.

## Điốt Zener

Một điện áp ngược đủ lớn sẽ đánh thủng lớp chuyển tiếp (@sec:dio-one-way). Với 1N4148, điều đó xảy ra từ $\qty{100}{V}$ trở lên, và mạch điện không bao giờ được để nó xảy ra. **Điốt Zener** được chế tạo để bị đánh thủng ở một hiệu điện thế thấp, chọn trước, và người ta cố ý dùng nó ở đó. Trong vùng đánh thủng, đường đặc trưng của nó đổ gần như thẳng đứng xuống (@fig:dio-zener a). Khi dòng điện đã vượt qua chỗ gập, hiệu điện thế hầu như không đổi theo nó nữa. Đó đúng là điều một nguồn chuẩn cần.

::: figure fig:dio-zener {fig=e2-03-zener width=1}
Một điốt Zener $\qty{5.1}{V}$, loại BZX55C5V1 [@vishay2024bzx55]. (a) Đường đặc trưng của nó. Theo chiều thuận, nó là một điốt silic bình thường. Theo chiều ngược, nó hầu như không cho dòng qua cho đến khoảng $\qty{-5}{V}$, rồi bị đánh thủng, và dòng điện đổ gần như thẳng đứng xuống. Điểm chấm đánh dấu $\qty{-5}{mA}$ ở $\qty{-5.1}{V}$. (b) Một nguồn chuẩn $\qty{5.1}{V}$ lấy từ pin $\qty{9.0}{V}$: điốt mắc ngược, catốt của nó, tức vạch có hai đầu gập, quay về phía cực dương. Trong $\qty{5.7}{mA}$ qua điện trở, $\qty{1.0}{mA}$ đi vào tải và $\qty{4.7}{mA}$ đi qua điốt.
:::

BZX55C5V1 là một điốt Zener nhỏ vỏ thuỷ tinh, trông khá giống 1N4148 [@vishay2024bzx55]. Ở dòng ngược $\qty{5}{mA}$, hiệu điện thế của nó nằm trong khoảng từ $\qty{4.8}{V}$ đến $\qty{5.4}{V}$. Giá trị danh định, gọi là *điện áp Zener*, là $V_\mathrm{Z} = \qty{5.1}{V}$. Điện trở động ở đó tối đa là $r_\mathrm{z} = \qty{35}{Ω}$, ứng với độ dốc của phần dốc đứng trên đường đặc trưng. Ở $\qty{1}{mA}$, gần chỗ gập, nó có thể lên tới $\qty{550}{Ω}$. Vì vậy, điốt Zener cần một dòng điện $I_\mathrm{Z}$ cỡ vài miliampe để giữ hiệu điện thế cho tốt. Kí hiệu của nó có hai đầu gập nhỏ ở vạch, và khi lắp thì catốt quay về phía cực dương (@fig:dio-zener b).

Điều gì làm lớp chuyển tiếp bị đánh thủng, và vì sao điốt này bị đánh thủng ở $\qty{5}{V}$, điốt kia ở $\qty{100}{V}$? Có hai hiệu ứng gây ra điều đó. Trong lớp chuyển tiếp pha tạp mạnh, vùng nghèo mỏng đến mức điện trường kéo electron đi xuyên thẳng qua hàng rào thế. Đó là hiệu ứng đường hầm lượng tử, tức hiệu ứng Zener đúng nghĩa, và nó chiếm ưu thế dưới khoảng $\qty{5}{V}$. Trong lớp chuyển tiếp pha tạp yếu hơn, một hạt tải điện được điện trường tăng tốc sẽ va chạm và giải phóng thêm hạt tải điện. Mỗi hạt mới lại giải phóng thêm những hạt khác nữa. Sự *đánh thủng thác lũ* này chiếm ưu thế trên khoảng $\qty{6}{V}$, và đó là kiểu đánh thủng của 1N4148. Hai hiệu ứng thay đổi theo nhiệt độ theo hai chiều ngược nhau. Bảng thông số cho từ $\qty{-2.6}{mV/K}$ đến $\qty{-1.7}{mV/K}$ với điốt $\qty{3.3}{V}$, và từ $\qty{+2.0}{mV/K}$ đến $\qty{+4.8}{mV/K}$ với điốt $\qty{6.8}{V}$. Gần $\qty{5}{V}$, hai hiệu ứng trộn lẫn. Điốt $\qty{5.1}{V}$ chỉ thay đổi tối đa $\pm 0{,}02$ % cho mỗi kelvin, khoảng $\qty{1}{mV/K}$.

::: example ex:dio-zener (Nguồn chuẩn 5,1 V từ pin 9 V)
*Bài toán.* Ở @fig:dio-zener(b), một pin $\qty{9.0}{V}$ cấp điện cho BZX55C5V1 qua điện trở $\qty{680}{Ω}$, và tải lấy một dòng ổn định $\qty{1.0}{mA}$. Tìm các dòng điện. Hiệu điện thế ra thay đổi bao nhiêu khi điện áp pin giảm $\qty{1.0}{V}$, và khi tháo tải ra?

*Lời giải.* Điốt giữ $\qty{5.1}{V}$, nên hiệu điện thế trên điện trở là $\qty{9.0}{V} - \qty{5.1}{V} = \qty{3.9}{V}$. Dòng qua điện trở là $\qty{3.9}{V}/\qty{680}{Ω} = \qty{5.7}{mA}$. Tải lấy $\qty{1.0}{mA}$, còn điốt nhận $\qty{4.7}{mA}$ còn lại, gần với $\qty{5}{mA}$ của bảng thông số. Với các thay đổi nhỏ, điốt tương đương một điện trở tối đa $r_\mathrm{z} = \qty{35}{Ω}$. Tải lấy một dòng cố định, nên thay đổi của pin đi qua một mạch chia áp gồm $\qty{680}{Ω}$ và $\qty{35}{Ω}$:
$$ \Delta V_\mathrm{out} = \qty{1.0}{V} \times \frac{\qty{35}{Ω}}{\qty{680}{Ω} + \qty{35}{Ω}} = \qty{49}{mV} . $$
Khi tháo tải ra, dòng $\qty{1.0}{mA}$ của nó chuyển sang chạy qua điốt. Đầu ra thấy điện trở và điốt mắc song song, tức $\qty{33}{Ω}$, nên hiệu điện thế ra tăng $\qty{1.0}{mA} \times \qty{33}{Ω} = \qty{33}{mV}$.

*Kiểm tra.* Một mạch chia áp gồm hai điện trở, cho $\qty{5.1}{V}$ từ $\qty{9.0}{V}$, sẽ thay đổi $\qty{1.0}{V} \times 5{,}1/9{,}0 = \qty{0.57}{V}$, lớn hơn khoảng mười hai lần. Pin mới $\qty{9.6}{V}$ cho dòng $\qty{6.6}{mA}$. Khi không có tải, toàn bộ dòng này đi qua điốt, và điốt tiêu thụ $\qty{6.6}{mA} \times \qty{5.1}{V} = \qty{34}{mW}$, thấp hơn nhiều so với giới hạn $\qty{500}{mW}$ của nó. Ở $\qty{7.0}{V}$, điện trở chỉ cho qua $\qty{2.8}{mA}$ và điốt chỉ còn $\qty{1.8}{mA}$, gần chỗ gập, nơi $r_\mathrm{z}$ tăng lên. Nguồn chuẩn chỉ giữ tốt khi điện áp pin còn trên khoảng $\qty{7}{V}$.
:::

Nguồn chuẩn dùng điốt Zener rẻ và đơn giản, nhưng có nhược điểm. Nó tốn một dòng điện liên tục, và hiệu điện thế của nó lệch $\pm 6$ % từ điốt này sang điốt khác. Các vi mạch cần chính xác hơn dùng nguồn chuẩn làm từ tranzito. Nguồn chuẩn ấy cộng hiệu điện thế của một lớp chuyển tiếp, vốn giảm khoảng $\qty{2}{mV/K}$, với một hiệu điện thế tăng theo $T$, như ở nhiệt kế của @sec:dio-shockley. Hai thay đổi ấy triệt tiêu nhau.

## LED và điện trở mắc nối tiếp

**Điốt phát quang**, hay LED, phát ra ánh sáng khi có dòng điện thuận chạy qua. Trong lớp chuyển tiếp của nó, electron từ phía n gặp lỗ trống từ phía p và lấp vào đó. Mỗi electron rơi vào một lỗ trống đều nhả ra một phần năng lượng. Trong silic, năng lượng ấy biến thành nhiệt trong tinh thể. Trong các tinh thể như gali asenua và gali photphua, phần lớn năng lượng ấy thoát ra dưới dạng ánh sáng. Đường đặc trưng thuận của LED có cùng dạng hàm mũ như của 1N4148, nhưng nằm lệch sang phải (@fig:dio-led b). LED đỏ TLDR5800 cho dòng $\qty{20}{mA}$ ở điện áp điển hình $\qty{1.8}{V}$, và ở tối đa $\qty{2.2}{V}$ trong trường hợp xấu nhất [@vishay2015redled]. LED xanh lục TLHG4400 cần điện áp điển hình $\qty{2.4}{V}$ [@vishay2023greenled]. LED đỏ chịu được tới $\qty{50}{mA}$, và đã sáng rõ ở $\qty{10}{mA}$.

::: figure fig:dio-led {fig=e2-03-led width=1}
Một LED trên nguồn $\qty{5.0}{V}$ của cổng USB. (a) Mạch điện: điện trở $\qty{330}{Ω}$ mắc nối tiếp với một LED đỏ; hai mũi tên tượng trưng cho ánh sáng của nó. (b) Đường đặc trưng của 1N4148, của LED đỏ TLDR5800 và của LED xanh lục TLHG4400 [@vishay2015redled; @vishay2023greenled], cùng đường tải ứng với $\qty{5.0}{V}$ và $\qty{330}{Ω}$. Đường tải cắt đường đỏ ở $\qty{9.8}{mA}$ và đường xanh lục ở $\qty{8.0}{mA}$. Chính điện trở, chứ không phải LED, quyết định dòng điện.
:::

Sao không cấp cho LED đỏ một nguồn đúng $\qty{1.8}{V}$? Đường đặc trưng quá dốc để làm vậy. Với $n = 1{,}9$, hiệu điện thế thay đổi $\qty{0.1}{V}$ làm dòng điện thay đổi theo hệ số $\mathrm{e}^{\qty{0.1}{V}/(1{,}9 V_\mathrm{T})} = 7{,}8$. Độ chênh $\qty{0.4}{V}$ giữa LED điển hình và LED xấu nhất ứng với hệ số 3600. Một hiệu điện thế cho LED này $\qty{20}{mA}$ có thể chỉ cho LED khác cùng hộp vài microampe, hoặc vượt xa giới hạn của nó. Vì vậy, LED được cấp bằng dòng điện chứ không phải bằng hiệu điện thế. Cách đơn giản nhất là mắc nối tiếp một điện trở.

::: example ex:dio-led-resistor (Điện trở cho LED đỏ trên cổng USB)
*Bài toán.* Một LED đỏ TLDR5800 cần sáng ở khoảng $\qty{10}{mA}$ trên nguồn $\qty{5.0}{V}$ của cổng USB. Tìm điện trở. Tìm dòng điện với điện áp thuận điển hình và với điện áp thuận lớn nhất, và công suất trên từng linh kiện.

*Lời giải.* Ở $\qty{10}{mA}$, hiệu điện thế trên điện trở là $\qty{5.0}{V} - \qty{1.8}{V} = \qty{3.2}{V}$, nên $R = \qty{3.2}{V}/\qty{0.010}{A} = \qty{320}{Ω}$. Giá trị thông dụng gần nhất là $\qty{330}{Ω}$, cho $\qty{3.2}{V}/\qty{330}{Ω} = \qty{9.7}{mA}$. Mô hình đường đặc trưng cho kết quả tốt hơn một chút: đường tải cắt nó ở $\qty{1.77}{V}$ và $\qty{9.8}{mA}$ (@fig:dio-led b), vì ở một nửa của $\qty{20}{mA}$ LED cần ít hơn $\qty{1.8}{V}$. Một LED ở đầu trên của khoảng chênh, $\qty{2.2}{V}$, nhận $(\qty{5.0}{V} - \qty{2.2}{V})/\qty{330}{Ω} = \qty{8.5}{mA}$, ít hơn khoảng một phần tám. Điện trở tiêu thụ $(\qty{9.8}{mA})^2 \times \qty{330}{Ω} = \qty{32}{mW}$, so với công suất định mức $\qty{250}{mW}$ của nó. LED tiêu thụ $\qty{9.8}{mA} \times \qty{1.77}{V} = \qty{17}{mW}$, so với giới hạn $\qty{100}{mW}$ của nó.

*Kiểm tra.* Trên một hiệu điện thế cố định, khoảng chênh của điện áp thuận làm dòng điện thay đổi theo hệ số 3600; có điện trở, nó chỉ thay đổi một phần tám. Điện trở biến một đường đặc trưng dốc đứng thành một đường thoai thoải. Nếu cổng USB cho cao hơn $\qty{0.25}{V}$, dòng điện chỉ tăng $\qty{0.25}{V}/\qty{330}{Ω} = \qty{0.76}{mA}$, tức 8 %, mắt hầu như không nhận ra.
:::

Cùng điện trở ấy cũng dùng được cho các điốt khác. Thay LED đỏ bằng LED xanh lục TLHG4400 thì dòng là $\qty{8.0}{mA}$; một điốt 1N4148 sẽ nhận $\qty{12.9}{mA}$ và không phát sáng. Mọi giao điểm đều nằm trên cùng một đường tải. Các đường đặc trưng dốc làm dòng điện thay đổi ít hơn nhiều so với hiệu điện thế.

## Màu sắc và điện áp thuận

Ánh sáng được phát ra thành từng gói, gọi là photon. Một photon có bước sóng $\lambda$ mang năng lượng $hc/\lambda$, với $hc = \qty{1240}{eV nm}$. Trong LED, mỗi photon sinh ra từ một electron đã đi qua lớp chuyển tiếp. Vậy electron phải mang từ nguồn tới khoảng năng lượng ấy, và
$$ eV_\mathrm{F} \approx \frac{hc}{\lambda} . $$ {#eq:dio-colour}
LED đỏ TLDR5800 phát ánh sáng ở $\qty{648}{nm}$, tức photon $\qty{1240}{eV nm}/\qty{648}{nm} = \qty{1.91}{eV}$, và nó làm việc ở $\qty{1.8}{V}$. LED xanh lục TLHG4400 phát ánh sáng ở $\qty{565}{nm}$, tức photon $\qty{2.19}{eV}$, và nó cần $\qty{2.4}{V}$. LED đỏ TLHR4400, làm từ một vật liệu thứ ba, phát ánh sáng gần $\qty{620}{nm}$ ở $\qty{2.0}{V}$ [@vishay2023greenled].

Sự trùng khớp chỉ gần đúng, và lệch về cả hai phía. LED đỏ phát photon có năng lượng hơi lớn hơn $eV_\mathrm{F}$. Nhiệt của tinh thể bù phần chênh $\qty{0.1}{eV}$, khoảng bốn lần $k_\mathrm{B}T$. LED xanh lục lại cần hiệu điện thế lớn hơn năng lượng photon của nó, vì một phần hiệu điện thế rơi trên điện trở của tinh thể. Dù vậy, quy tắc này vẫn cho điện áp thuận từ màu sắc, sai lệch chỉ vài phần mười vôn. LED hồng ngoại ở $\qty{950}{nm}$, như trong điều khiển từ xa, cần khoảng $\qty{1.3}{V}$. LED xanh lam ở $\qty{470}{nm}$ cần ít nhất $\qty{2.6}{V}$, nhiều hơn mức một pin $\qty{1.5}{V}$ có thể cho. Màu sắc do vật liệu quyết định, không phải do lớp vỏ nhựa; vỏ chỉ nhuộm màu ánh sáng. Bài thực hành của chương này đo đường đặc trưng của một LED đỏ bên cạnh 1N4148 (@lab:dio-iv).

## Điốt quang như một nguồn dòng

**Điốt quang** biến ánh sáng thành dòng điện. Lớp chuyển tiếp của nó nằm ngay dưới một cửa sổ, và vùng nghèo được làm rộng. BPW34 là một điốt PIN: một lớp silic tinh khiết nằm giữa phía p và phía n làm vùng nghèo rộng ra. Một photon bị hấp thụ ở đó giải phóng một electron và một lỗ trống, và điện trường của lớp chuyển tiếp đẩy chúng tách ra. Electron đi về phía n, lỗ trống đi về phía p. Như vậy, ánh sáng đẩy một dòng điện chạy ngược qua lớp chuyển tiếp, bên trong điốt dòng đi từ catốt sang anốt. Mỗi photon bị hấp thụ cho nhiều nhất một electron, nên dòng điện tỉ lệ với ánh sáng.

::: figure fig:dio-photodiode {fig=e2-03-photodiode width=1}
Điốt quang BPW34 dùng làm cảm biến ánh sáng [@vishay2011bpw34]. (a) Mạch điện: một nguồn $\qty{5.0}{V}$ giữ điốt ở phân cực ngược, và dòng điện do ánh sáng giải phóng chạy tiếp qua điện trở $\qty{4.7}{kΩ}$; hiệu điện thế trên điện trở là tín hiệu. (b) Dòng ngược theo hiệu điện thế trên điốt, trong tối, ở $\qty{500}{lx}$ và ở $\qty{1}{klx}$. Theo chiều ngược, các đường đều nằm ngang: một nguồn dòng. Gần không, mỗi đường uốn cong và cắt trục ở điện áp hở mạch. Đường tải của mạch cắt hai đường có chiếu sáng ở gần $\qty{-4.7}{V}$.
:::

Khi có điện áp ngược, điốt quang chính là nguồn dòng ở @sec:ckt-norton. Dòng điện hầu như không phụ thuộc vào hiệu điện thế, như các đường nằm ngang trên @fig:dio-photodiode(b) cho thấy. Ánh sáng đối với mắt được đo bằng lux (lx): một văn phòng có khoảng $\qty{500}{lx}$, một ngày nhiều mây sáng sủa ngoài trời có khoảng $\qty{10}{klx}$. BPW34 có cửa sổ $\qty{7.5}{mm^2}$ và cho $\qty{75}{\mu A}$ dưới ánh sáng đèn $\qty{1}{klx}$ [@vishay2011bpw34]. Dòng điện của nó tỉ lệ với ánh sáng từ $\qty{10}{lx}$ đến $\qty{10}{klx}$. Trong tối, nó chỉ cho qua $\qty{2}{nA}$, kể cả ở $\qty{10}{V}$. Nó nhạy với ánh sáng từ $\qty{430}{nm}$ đến $\qty{1100}{nm}$, nhạy nhất gần $\qty{900}{nm}$, trong vùng hồng ngoại gần.

::: example ex:dio-bpw34 (Dòng điện của BPW34 dưới ánh sáng ban ngày)
*Bài toán.* Một điốt BPW34 đặt sau cửa sổ, dưới ánh sáng ban ngày khoảng $\qty{10}{klx}$. Ước lượng dòng điện của nó. Trong mạch ở @fig:dio-photodiode(a), với nguồn $\qty{5.0}{V}$, chọn điện trở cho tín hiệu lớn nhất mà điốt vẫn giữ được ít nhất $\qty{1}{V}$ điện áp ngược. Tìm tín hiệu dưới ánh sáng ban ngày, ở $\qty{500}{lx}$ và trong tối.

*Lời giải.* Theo tỉ lệ, $\qty{10}{klx}$ cho $10 \times \qty{75}{\mu A} = \qty{750}{\mu A}$. Điện trở mang dòng này và chỉ được nhận tối đa $\qty{5.0}{V} - \qty{1.0}{V} = \qty{4.0}{V}$. Vậy $R \le \qty{4.0}{V}/\qty{750}{\mu A} = \qty{5.3}{kΩ}$, và giá trị thông dụng ngay dưới là $\qty{4.7}{kΩ}$. Nó cho $\qty{750}{\mu A} \times \qty{4.7}{kΩ} = \qty{3.5}{V}$ dưới ánh sáng ban ngày và $\qty{37.5}{\mu A} \times \qty{4.7}{kΩ} = \qty{0.18}{V}$ ở $\qty{500}{lx}$. Trong tối, nó cho $\qty{2}{nA} \times \qty{4.7}{kΩ} = \qty{9.4}{\mu V}$.

*Kiểm tra.* Con số $\qty{75}{\mu A}$ cho mỗi klx đúng với ánh sáng đèn, vốn giàu hồng ngoại. Ánh sáng ban ngày có ít hồng ngoại hơn trên mỗi lux, nên $\qty{750}{\mu A}$ là ước lượng hơi cao. Dưới nắng trực tiếp, gần $\qty{100}{klx}$, dòng điện sẽ cần $\qty{35}{V}$ trên điện trở. Khi đó điện áp ngược trên điốt giảm về không, và tín hiệu dừng lại gần $\qty{5}{V}$: ngoài trời phải dùng điện trở nhỏ hơn. Điốt có điện dung $\qty{25}{pF}$ ở $\qty{3}{V}$, nên mạch đáp ứng trong khoảng $RC = \qty{4.7}{kΩ} \times \qty{25}{pF} = \qty{0.12}{\mu s}$.
:::

Vôn kế mắc trên một điốt quang để trần dưới ánh sáng sẽ chỉ bao nhiêu? Dòng điện do ánh sáng giải phóng giờ không có lối nào khác ngoài chạy thuận qua chính lớp chuyển tiếp. Điốt tự tích điện cho đến khi dòng thuận của nó, theo @eq:dio-shockley, bằng dòng điện do ánh sáng tạo ra:
$$ V_\mathrm{oc} = nV_\mathrm{T} \ln\!\left(\frac{I_\mathrm{ph}}{I_\mathrm{S}} + 1\right) , $$ {#eq:dio-voc}
trong đó $I_\mathrm{ph}$ là dòng điện do ánh sáng giải phóng. Bảng thông số cho $\qty{350}{mV}$ ứng với $\qty{47}{\mu A}$, và với $n = 1$ số liệu này xác định $I_\mathrm{S}$. Khi đó mô hình cho $\qty{0.34}{V}$ ở $\qty{500}{lx}$, $\qty{0.36}{V}$ ở $\qty{1}{klx}$ và $\qty{0.42}{V}$ ở $\qty{10}{klx}$. Ánh sáng mạnh gấp hai mươi lần chỉ thêm được $\qty{0.08}{V}$, nên hiệu điện thế của điốt quang để trần là một thước đo ánh sáng kém. Pin mặt trời là một điốt quang lớn dùng theo cách này, với tải lấy công suất từ nó ở gần điện áp hở mạch.

::: check chk:dio-zener-led
1. Một điốt BZX55C5V1 được cấp từ $\qty{12}{V}$ qua điện trở $\qty{1.0}{kΩ}$, không có tải. Tìm dòng điện và công suất của nó.
2. Tìm điện trở cho một LED xanh lục có $V_\mathrm{F} = \qty{2.4}{V}$ ở $\qty{10}{mA}$, trên nguồn $\qty{5.0}{V}$. Chọn một giá trị thông dụng, và tìm dòng điện mà nó cho.
3. Tìm năng lượng của một photon $\qty{940}{nm}$, và ước lượng điện áp thuận của một LED hồng ngoại ở bước sóng đó.
4. Một điốt BPW34 nằm dưới ánh sáng đèn $\qty{200}{lx}$. Tìm tín hiệu trên điện trở $\qty{4.7}{kΩ}$ và trên điện trở $\qty{100}{kΩ}$ trong mạch ở @fig:dio-photodiode(a).
:::
