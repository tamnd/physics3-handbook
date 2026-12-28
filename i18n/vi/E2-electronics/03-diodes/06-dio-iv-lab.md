---
title: "Thực hành: đường đặc trưng của điốt"
source: content/E2-electronics/03-diodes/06-dio-iv-lab.md
source_hash: "10baf53d"
translator: agent
reviewed_by: ""
---

Các đường đặc trưng của chương này đều lấy từ bảng thông số. Trong bài thực hành này, bạn tự đo hai đường đặc trưng thuận: của một 1N4148 và của một LED đỏ. Dòng điện đi từ vài micrôampe đến khoảng hai miliampe. Bo mạch trong bộ dụng cụ tạo ra một hiệu điện thế đặt được, và đọc hiệu điện thế ở hai đầu một điện trở. Đồ thị với dòng điện trên thang logarit khi đó cho hệ số lí tưởng $n$ của từng điốt, như ở @sec:dio-shockley.

::: lab lab:dio-iv (Đường đặc trưng của một 1N4148 và của một LED đỏ) {kind=home kit=maker}
*Mục tiêu.* Đo đường đặc trưng thuận của một 1N4148 và của một LED đỏ từ khoảng $\qty{3}{\mu A}$ đến $\qty{2}{mA}$. Vẽ chúng với dòng điện trên thang logarit, khớp định luật @eq:dio-shockley cho từng điốt, rồi tìm $n$ và $I_\mathrm{S}$ cùng độ bất định của chúng.

*Dụng cụ.* Bo mạch vi điều khiển trong bộ dụng cụ (một Arduino Uno hoặc một bo mạch tương thích), kèm cáp USB và một máy tính. Một bảng cắm và dây nối. Hai điện trở $\qty{1.0}{kΩ}$ và một điện trở $\qty{10}{kΩ}$. Một tụ điện hoá $\qty{100}{\mu F}$ chịu được từ $\qty{10}{V}$ trở lên. Một 1N4148 và một LED đỏ, chẳng hạn TLDR5800. Đồng hồ vạn năng trong bộ dụng cụ. Bạn tự viết chương trình ngắn cho bo mạch: phần cách làm liệt kê các bước của nó.

*Trước khi lắp: làm thử bài thực hành trong đầu.* Đi qua từng bước với các con số thật.

1. *Nguồn.* Bo mạch không có đầu ra nào cho một hiệu điện thế không đổi tuỳ chọn giữa $\qty{0}{V}$ và $\qty{5}{V}$. Chân 9 cho một sóng vuông giữa $\qty{0}{V}$ và $\qty{5}{V}$ ở $\qty{490}{Hz}$. Lệnh `analogWrite(9, d)` giữ chân ở mức cao trong một phần $d/255$ của mỗi chu kì, nên trung bình bằng $d/255$ hiệu điện thế nguồn. Một bộ lọc gồm $\qty{1.0}{kΩ}$ và $\qty{100}{\mu F}$, với $RC = \qty{0.1}{s}$, giữ lại giá trị trung bình và làm phẳng phần còn lại. Gợn sóng lớn nhất khi $d = 128$. Khi đó sóng dao động $\qty{2.5}{V}$ quanh giá trị trung bình, và đẩy $\qty{2.5}{mA}$ vào tụ điện trong nửa chu kì, tức $\qty{1.0}{ms}$. Hiệu điện thế trên tụ vì thế thay đổi $\qty{2.5}{mA} \times \qty{1.0}{ms}/\qty{100}{\mu F} = \qty{25}{mV}$ từ đỉnh đến đỉnh.
2. *Dòng điện.* Sao không tính hiệu điện thế ở nút A từ $d$? Nguồn của bo mạch không đúng $\qty{5}{V}$, và khi có dòng điện thì điện trở của bộ lọc chiếm một phần hiệu điện thế. Vì vậy đầu vào A0 đọc nút A, đầu vào A1 đọc điốt ở D, và $I = (V_\mathrm{A} - V_\mathrm{D})/R$ (@fig:dio-lab-setup). Cả bộ lọc lẫn dòng rò của tụ điện đều không ảnh hưởng đến phép tính này. Với $R = \qty{10}{kΩ}$ và chân luôn ở mức cao, 1N4148 nhận $(\qty{4.95}{V} - \qty{0.5}{V})/\qty{11}{kΩ} = \qty{0.40}{mA}$. Với $R = \qty{1.0}{kΩ}$, nó nhận đến $\qty{2.2}{mA}$, còn LED đến $\qty{1.6}{mA}$. Một chân của bo mạch cấp dòng này dễ dàng.
3. *Độ phân giải.* Mỗi đầu vào đổi một hiệu điện thế từ không đến hiệu điện thế nguồn thành một số nguyên từ 0 đến 1023. Với nguồn $\qty{4.95}{V}$, một bước là $\qty{4.95}{V}/1024 = \qty{4.83}{mV}$. Chỉ giữ các số chỉ có $V_\mathrm{A} - V_\mathrm{D}$ từ $\qty{20}{mV}$ trở lên, tức bốn bước: với $\qty{10}{kΩ}$, đó là $\qty{2}{\mu A}$. Mỗi đầu vào có nhiễu cỡ một bước, và trung bình của 100 số chỉ chính xác đến một hai milivôn.
4. *Thời gian.* Sau mỗi lần đổi $d$, bộ lọc cần ổn định, với hằng số thời gian nhiều nhất là $\qty{0.1}{s}$. Chờ $\qty{1}{s}$, tức mười hằng số thời gian, thì phần thay đổi còn lại chưa tới $10^{-4}$. Đọc lần lượt A0 và A1 100 lần mất khoảng $\qty{22}{ms}$, tức mười một chu kì của sóng vuông. Vì thế gợn sóng triệt tiêu khi lấy trung bình. Các đầu vào cần một nguồn có điện trở dưới $\qty{10}{kΩ}$. Ở $\qty{3}{\mu A}$, điốt có điện trở động khoảng $\qty{17}{kΩ}$, mắc song song với $R$ cho $\qty{6}{kΩ}$.
5. *Nhiệt.* Ở $\qty{2}{mA}$, 1N4148 tiêu thụ $\qty{1.3}{mW}$, và lớp chuyển tiếp của nó nóng thêm $\qty{1.3}{mW} \times \qty{350}{K/W} = \qty{0.5}{K}$. Điều đó làm hiệu điện thế trên nó giảm khoảng $\qty{1}{mV}$ (@sec:dio-shockley). LED tiêu thụ $\qty{2.5}{mW}$ ở $\qty{1.5}{mA}$, cũng là một ảnh hưởng nhỏ.
6. *Phòng đo.* Nhiệt độ đi vào phép khớp qua $V_\mathrm{T}$, và $n$ tỉ lệ với $1/T$. Sai $\qty{2}{K}$ ở nhiệt độ phòng ứng với sai 0,7 % ở $n$.

*Lắp đặt.*

1. Nối bo mạch với máy tính. Dùng đồng hồ vạn năng đo hiệu điện thế của chân ghi 5V so với GND, rồi ghi lại thành $V_\mathrm{ref}$. Đo cả ba điện trở.
2. Rút bo mạch ra. Lắp mạch ở @fig:dio-lab-setup với $R = \qty{10}{kΩ}$ và 1N4148. Vạch của nó, tức catốt, nối về GND. Chân âm của tụ điện, chân ngắn hơn, cũng nối về GND.
3. Cắm bo mạch vào và nạp chương trình của bạn.

::: figure fig:dio-lab-setup {fig=e2-03-lab-setup width=0.8}
Mạch điện của @lab:dio-iv. Chân 9 cho một sóng vuông; bộ lọc gồm $\qty{1.0}{kΩ}$ và $\qty{100}{\mu F}$ biến nó thành một hiệu điện thế không đổi ở nút A, do đầu vào A0 đọc. Điện trở $R$, lúc đầu là $\qty{10}{kΩ}$ rồi đến $\qty{1.0}{kΩ}$, dẫn dòng điện đến điốt ở D, do đầu vào A1 đọc. Điốt là một 1N4148 hoặc một LED đỏ, có catốt nối về GND.
:::

*Cách làm.* Chương trình làm các bước dưới đây một lần cho mỗi loạt đo.

1. Với $d$ từ 0 đến 255, mỗi bước tăng 5, nó gọi `analogWrite(9, d)` rồi chờ $\qty{1}{s}$.
2. Nó đọc lần lượt A0 và A1 100 lần, và cộng dồn các số chỉ của từng đầu vào.
3. Nó gửi lên máy tính một dòng gồm $d$ và hai giá trị trung bình, tính theo bước của đầu vào.

Mỗi loạt đo mất khoảng một phút. Làm bốn loạt: 1N4148 với $\qty{10}{kΩ}$ và với $\qty{1.0}{kΩ}$, rồi LED với từng điện trở. Rút bo mạch ra trước mỗi lần thay đổi. Trong các loạt với $\qty{1.0}{kΩ}$, bạn có thể thấy LED sáng mờ.

*Phân tích.*

1. Đổi mỗi giá trị trung bình $N$ thành hiệu điện thế, $V = N \times V_\mathrm{ref}/1024$. Tìm $I = (V_\mathrm{A} - V_\mathrm{D})/R$, dùng giá trị $R$ bạn đã đo. Bỏ các dòng có $V_\mathrm{A} - V_\mathrm{D} < \qty{20}{mV}$.
2. Với từng điốt, vẽ $\ln(I/\qty{1}{A})$ theo $V_\mathrm{D}$. Các điểm của hai giá trị $R$ có nối liền với nhau không?
3. Khớp một đường thẳng $\ln(I/\qty{1}{A}) = a + bV_\mathrm{D}$ cho từng điốt. Theo @eq:dio-voltage, $n = 1/(bV_\mathrm{T})$ và $I_\mathrm{S} = \mathrm{e}^{a} \times \qty{1}{A}$, với $V_\mathrm{T}$ lấy ở nhiệt độ phòng của bạn.
4. Tìm độ bất định của $n$. Kết hợp sai số chuẩn của độ dốc với sai số của $V_\mathrm{ref}$ và của nhiệt độ. Sai số của $V_\mathrm{ref}$ nhân mọi hiệu điện thế, và do đó cả $n$, với cùng một hệ số. Sai số của $R$ chỉ dịch chuyển $\ln I$ và làm thay đổi $I_\mathrm{S}$, không làm thay đổi $n$.

*Một bản ghi mẫu.* Các bảng dưới đây là mô phỏng, không phải số đo. Chúng lấy từ mô hình 1N4148 ở @sec:dio-shockley và từ một mô hình LED đỏ với $n = 1{,}9$, ở $\qty{25}{°C}$ và $V_\mathrm{ref} = \qty{4.95}{V}$. Mỗi giá trị trung bình được cộng thêm nhiễu $\qty{1.5}{mV}$. Mỗi bảng chỉ ghi bảy dòng của một điốt. Bản ghi của bạn sẽ khác, và tìm ra vì sao khác cũng là một phần của bài thực hành.

| 1N4148: $R$ | $\qty{10}{kΩ}$ | $\qty{10}{kΩ}$ | $\qty{10}{kΩ}$ | $\qty{10}{kΩ}$ | $\qty{1.0}{kΩ}$ | $\qty{1.0}{kΩ}$ | $\qty{1.0}{kΩ}$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $V_\mathrm{A}$ (V) | 0,344 | 0,474 | 0,731 | 1,495 | 0,848 | 1,612 | 2,649 |
| $V_\mathrm{D}$ (V) | 0,311 | 0,376 | 0,429 | 0,494 | 0,548 | 0,613 | 0,650 |
| $I$ ($\mu$A) | 3,3 | 9,8 | 30,2 | 100,1 | 300 | 999 | 1999 |

| LED đỏ: $R$ | $\qty{10}{kΩ}$ | $\qty{10}{kΩ}$ | $\qty{10}{kΩ}$ | $\qty{10}{kΩ}$ | $\qty{1.0}{kΩ}$ | $\qty{1.0}{kΩ}$ | $\qty{1.0}{kΩ}$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $V_\mathrm{A}$ (V) | 1,400 | 1,529 | 1,781 | 2,542 | 1,895 | 2,655 | 3,174 |
| $V_\mathrm{D}$ (V) | 1,370 | 1,433 | 1,481 | 1,542 | 1,594 | 1,654 | 1,675 |
| $I$ ($\mu$A) | 3,0 | 9,6 | 30,0 | 100,0 | 301 | 1001 | 1499 |

::: figure fig:dio-lab-fit {fig=e2-03-lab-fit width=0.8}
Bản ghi mô phỏng của @lab:dio-iv với dòng điện trên thang logarit: 1N4148 (chấm đặc) và LED đỏ (chấm rỗng), mỗi điốt kèm đường thẳng khớp với nó. Hai đường gần như song song, với $n = 2{,}04$ và $n = 1{,}89$, và cách nhau khoảng $\qty{1.05}{V}$.
:::

Các điểm của mỗi điốt nằm trên một đường thẳng trong gần ba bậc độ lớn của dòng điện (@fig:dio-lab-fit), và hai loạt đo nối liền nhau. Phép khớp cho $n = 2{,}04$ với 1N4148, sai số chuẩn $0{,}02$. Đồng hồ vạn năng đọc hiệu điện thế nguồn chính xác đến khoảng 0,5 %, và nhiệt độ phòng được biết đến $\qty{2}{K}$. Vậy $n = 2{,}04 \pm 0{,}03$, và $I_\mathrm{S} = \qty{8.2}{nA}$. Kết quả này phù hợp với $n = 2{,}0$ khớp từ bảng thông số ở @sec:dio-shockley. $I_\mathrm{S}$ lệch một phần năm so với $\qty{6.8}{nA}$ ở đó, nhưng tính ra hiệu điện thế thì chỉ là $nV_\mathrm{T}\ln 1{,}2 = \qty{10}{mV}$. Phép khớp cũng cho $\qty{0.73}{V}$ ở $\qty{10}{mA}$, đúng giá trị của bảng thông số, dù dòng này nằm ngoài khoảng của bản ghi.

LED đỏ cho $n = 1{,}89 \pm 0{,}02$ và $I_\mathrm{S} = \qty{1.7e-18}{A}$. Đường của nó nằm bên phải đường của 1N4148 một khoảng $\qty{1.05}{V}$, nên $I_\mathrm{S}$ của nó nhỏ hơn khoảng $5 \times 10^{9}$ lần. Phép khớp cho $\qty{1.80}{V}$ ở $\qty{20}{mA}$, đúng giá trị điển hình của bảng thông số.

*Bản ghi của bạn.* Lập các bảng và vẽ đồ thị cho hai điốt của bạn. Cho $n$ và $I_\mathrm{S}$ của từng điốt, kèm độ bất định của $n$. Dùng phép khớp để tìm hiệu điện thế trên mỗi điốt ở $\qty{10}{mA}$ và ở $\qty{20}{mA}$, rồi so sánh với các bảng thông số [@vishay2024diode; @vishay2015redled]. Cuối cùng, kẹp 1N4148 giữa hai ngón tay cho ấm lên, rồi đo lại với $\qty{1.0}{kΩ}$ và $d = 255$. Hiệu điện thế trên nó giảm bao nhiêu, và theo @fig:dio-temperature thì điều đó ứng với nhiệt độ nào?

::: safety
Chỉ dùng điện một chiều từ $\qty{9}{V}$ trở xuống, lấy từ pin hoặc từ cổng USB, không bao giờ dùng điện lưới: đây là quy tắc cho mọi bài thực hành của tập này. Trong bài này, nguồn duy nhất là $\qty{5}{V}$ mà bo mạch lấy từ cổng USB của máy tính. Không bao giờ nối thẳng một LED hay một điốt từ một chân, hay từ chân 5V, xuống GND mà không có điện trở. Mắc thẳng vào $\qty{5}{V}$, một LED nhận dòng vượt xa giới hạn của nó (@sec:dio-zener-led), và có thể làm hỏng cả chân bo mạch. Lắp tụ điện hoá với chân âm nối về GND. Rút bo mạch ra trước khi thay đổi mạch.
:::
:::
