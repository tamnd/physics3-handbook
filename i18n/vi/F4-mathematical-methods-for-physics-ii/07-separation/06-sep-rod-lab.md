---
title: "Thực hành: nhiệt trong một thanh"
source: content/F4-mathematical-methods-for-physics-ii/07-separation/06-sep-rod-lab.md
source_hash: "7218b785"
translator: agent
reviewed_by: ""
---

Thanh ở phần mở đầu cho hệ số khuếch tán qua độ dốc của bốn đường song song (@sec:sep-ends). Thanh ấy có lớp xốp lí tưởng. Một thanh thật mất nhiệt qua lớp xốp, nên đỉnh thanh dừng lại dưới \qty{70}{°C} và các khoảng cách giảm nhanh hơn sổ tay dự đoán. Liệu một lần đo hai mươi phút có cho cả hệ số khuếch tán lẫn độ mất nhiệt? Các mode nói là có, vì độ mất nhiệt cộng cùng một tốc độ vào mọi mode và uốn cong đường dừng.

## Mô hình có mất nhiệt

Lớp xốp để lọt một dòng nhiệt tăng theo phần vượt của thanh so với phòng, $T - T_\mathrm{a}$. Tính trên một đơn vị nhiệt dung, điều này thêm số hạng $-\beta\,(T - T_\mathrm{a})$ vào phương trình nhiệt, trong đó $\beta$ là một tốc độ đo bằng $\unit{s^{-1}}$. Đo nhiệt độ từ phòng, $u = T - T_\mathrm{a}$, để
$$ \frac{\partial u}{\partial t} = D\,\frac{\partial^2 u}{\partial x^2} - \beta u , \qquad u(0, t) = U , \qquad \frac{\partial u}{\partial x}(L, t) = 0 , $$
với $U = T_\mathrm{w} - T_\mathrm{a}$ cho nước ở $x = 0$ và đỉnh cách nhiệt ở $x = L$.

Phần dừng thoả $Du'' = \beta u$, nên nó là tổng của $e^{mx}$ và $e^{-mx}$ với $m = \sqrt{\beta/D}$. Đỉnh phẳng chọn tổ hợp nằm ngang tại $x = L$:
$$ u_\mathrm{s}(x) = U\,\frac{\cosh\bigl(m(L - x)\bigr)}{\cosh mL} . $$ {#eq:sep-lab-steady}
Phần còn lại, $u - u_\mathrm{s}$, bằng không ở mặt nước và nằm ngang ở đỉnh, như ở @eq:sep-quarter. Các mode của phần này vẫn là các sóng một phần tư $\sin\kappa_n x$. Phép tách biến cho mỗi mode tốc độ $D\kappa_n^2 + \beta$, nên độ mất nhiệt cộng $\beta$ vào mọi tốc độ. Khi các mode cao đã tắt, mỗi cảm biến theo
$$ T_i(t) = S_i - A_i\,e^{-\lambda t} , \qquad \lambda = D\kappa_1^2 + \beta = D\bigl(\kappa_1^2 + m^2\bigr) , $$ {#eq:sep-lab-rate}
với $\kappa_1 = \pi/(2L)$. Lần đo khi đó cho hai con số. Tốc độ chung $\lambda$ đến từ các số đọc muộn, còn $m$ đến từ hình dạng của bốn giá trị dừng $S_i$. Gộp lại, chúng cho $D = \lambda/(\kappa_1^2 + m^2)$ và $\beta = m^2 D$. Nếu bỏ qua độ mất nhiệt, riêng tốc độ sẽ cho $D = \lambda/\kappa_1^2$, một giá trị quá lớn.

## Bài thực hành

::: lab lab:sep-heated-rod (Hệ số khuếch tán của nhôm từ một thanh được đun nóng) {kind=home kit=maker}
*Mục tiêu.* Dựng một đầu thanh nhôm vào nước nóng, và ghi bốn cảm biến dọc thanh mỗi giây trong hai mươi phút. Khớp tốc độ và đường dừng của @eq:sep-lab-rate và @eq:sep-lab-steady, rồi tìm hệ số khuếch tán $D$ và tốc độ mất nhiệt $\beta$. So $D$ với giá trị sổ tay $\qty{9.79e-5}{m^2/s}$ của @ex:sep-aluminium.

*Dụng cụ.* Một bo Arduino Uno hoặc bo tương tự, kèm cáp và máy tính. Bốn cảm biến DS18B20 trong vỏ nhỏ TO-92 và một điện trở \qty{4.7}{k\Omega}. Một thanh nhôm đường kính chừng \qty{10}{mm}, dài \qty{35}{cm}. Ống xốp bọc ống nước vừa với thanh, băng dính và một ít keo tản nhiệt. Một nồi nước trên bếp, hoặc một cốc lớn được châm thêm từ ấm đun, và một nhiệt kế nhà bếp.

*Lắp đặt.* Bốn cảm biến dùng chung một dây dữ liệu, bus 1-Wire của bo, với điện trở kéo nó lên \qty{5}{V} (@fig:sep-lab-setup). Mỗi cảm biến có số sê-ri riêng, nên chương trình có thể cho cả bốn cái bắt đầu đo cùng lúc rồi đọc lần lượt từng cái. Ở 12 bit, mỗi lần đo mất tới \qty{750}{ms} và cho giá trị theo bước \qty{0.0625}{°C} [@maxim2019ds18b20]. Đánh dấu mực nước trên thanh, cách đỉnh \qty{30}{cm}, và dán các cảm biến ở \qty{7.5}{cm}, \qty{15}{cm}, \qty{22.5}{cm} và \qty{30}{cm} trên vạch, có keo dưới mỗi cái. Bọc xốp quanh thanh từ vạch trở lên, phủ cả các cảm biến và đầu trên.

*Các bước.*

1. Trước khi bắt đầu, hãy ghi lại dự đoán. Với lớp xốp lí tưởng, các khoảng cách giảm đi $e$ lần trong $\tau_1 = \qty{372.58}{s}$ (@sec:sep-ends). Thanh thật sẽ nhanh hơn hay chậm hơn, và đỉnh thanh có tới \qty{70}{°C} không?
2. Đun nước tới \qty{70}{°C} và kiểm tra bằng nhiệt kế. Bắt đầu ghi khi thanh còn trong không khí một phút. Các số đọc này cho độ lệch của từng cảm biến.
3. Ở $t = 0$, dựng thanh vào nước tới vạch. Giữ nước trong khoảng \qty{1}{K} quanh \qty{70}{°C}, và ghi bốn cảm biến mỗi giây trong \qty{20}{min}.
4. Lấy trung bình mỗi cảm biến trong phút ở ngoài không khí. Lấy trung bình của bốn giá trị làm nhiệt độ phòng $T_\mathrm{a}$, và trừ khỏi mỗi cảm biến phần vượt của riêng nó so với trung bình ấy.
5. Với $t \ge \qty{300}{s}$, khớp $S_i - A_i e^{-\lambda t}$ cho cả bốn cảm biến cùng lúc, mỗi cái có $S_i$ và $A_i$ riêng và chung một $\lambda$. Công cụ giải của bảng tính hoặc vài dòng Python là đủ.
6. Khớp @eq:sep-lab-steady với bốn giá trị $S_i - T_\mathrm{a}$ để tìm $U$ và $m$. Kiểm tra rằng $T_\mathrm{a} + U$ gần nhiệt độ của nước.
7. Tính $D = \lambda/(\kappa_1^2 + m^2)$ và $\beta = m^2 D$, rồi so $D$ với giá trị sổ tay. Tính cả $\lambda/\kappa_1^2$, hệ số khuếch tán khi bỏ qua độ mất nhiệt.

::: safety
Nước \qty{70}{°C} làm bỏng da trong vài giây. Đặt nồi vững trên bếp, quay tay cầm vào trong, và cầm thanh ở chỗ bọc xốp. Để bo mạch, cáp và máy tính xa nước, và lau khô thanh trước khi đưa lại gần chúng. Đầu kim loại còn nóng vài phút sau khi rời khỏi nước.
:::
:::

::: figure fig:sep-lab-setup {fig=f4-07-lab-setup width=1}
Cách nối dây của bài thực hành. Bốn cảm biến dùng chung dây đất, nguồn \qty{5}{V} và một dây dữ liệu tới chân 2 của bo. Một điện trở \qty{4.7}{k\Omega} kéo dây dữ liệu lên \qty{5}{V}. Các cảm biến nằm trên thanh của @fig:sep-opening, ở bốn độ cao ghi trên hình.
:::

## Kết quả

Trang này không có bộ số liệu đo thật. Các số đọc dưới đây đến từ mô hình của phần trước, với $D = \qty{9.79e-5}{m^2/s}$, $\beta = \qty{9.0e-4}{s^{-1}}$, phòng ở \qty{20}{°C} và nước ở \qty{70}{°C}. Mỗi cảm biến có độ lệch riêng vài phần mười kelvin, độ trễ \qty{3}{s} và nhiễu \qty{0.03}{K}, và nó đọc theo bước \qty{0.0625}{°C}. Một lần đo thật cho các số của riêng nó, và phần sau nói chúng có thể khác ở đâu.

Trong không khí, bốn cảm biến đọc trung bình \qty{20.195}{°C}, \qty{19.690}{°C}, \qty{20.115}{°C} và \qty{19.745}{°C}, từ thấp nhất tới đỉnh. Nhiệt độ phòng là trung bình của chúng, $T_\mathrm{a} = \qty{19.936}{°C}$, và mỗi cảm biến được hiệu chỉnh theo độ chênh so với giá trị ấy. Cứ hai phút, các số đọc đã hiệu chỉnh là:

| $t$ (s) | \qty{7.5}{cm} | \qty{15}{cm} | \qty{22.5}{cm} | \qty{30}{cm} |
| --- | --- | --- | --- | --- |
| 0 | 19,93 | 19,93 | 19,95 | 19,94 |
| 120 | 49,93 | 35,31 | 27,01 | 24,38 |
| 240 | 55,12 | 43,75 | 36,70 | 34,32 |
| 360 | 57,80 | 48,87 | 43,26 | 41,38 |
| 480 | 59,55 | 52,12 | 47,63 | 45,94 |
| 600 | 60,87 | 54,25 | 50,32 | 49,00 |
| 720 | 61,55 | 55,75 | 52,13 | 51,00 |
| 840 | 62,12 | 56,56 | 53,26 | 52,19 |
| 960 | 62,37 | 57,18 | 54,07 | 53,07 |
| 1080 | 62,55 | 57,50 | 54,57 | 53,57 |
| 1200 | 62,74 | 57,81 | 54,88 | 53,94 |

Phép khớp ở bước 5 dùng 3604 số đọc và cho $\lambda = \qty{3.5864e-3}{s^{-1}}$ với sai lệch không quá \qty{0.0019e-3}{s^{-1}}, nên các khoảng cách giảm đi $e$ lần trong \qty{278.83}{s}. Các số đọc tản mát quanh đường khớp \qty{0.035}{K}, do nhiễu và các bước gộp lại. Các giá trị dừng là $S_i = \qty{62.959}{°C}$, \qty{58.227}{°C}, \qty{55.487}{°C} và \qty{54.589}{°C}, mỗi giá trị chính xác tới \qty{0.003}{K}. Đỉnh dừng lại thấp hơn nước hơn \qty{15}{K} (@fig:sep-lab-readings).

::: figure fig:sep-lab-readings {fig=f4-07-lab-readings width=1}
Lần đo của bài thực hành, lấy từ mô hình có mất nhiệt, không phải từ phép đo. (a) Bốn số đọc đã hiệu chỉnh mỗi \qty{30}{s} (chấm) và đường khớp của bước 5 với $t \ge \qty{300}{s}$, cảm biến ở đỉnh có màu nhấn. Đường mảnh ở \qty{70}{°C} là nước. (b) Các khoảng cách $S_i - T_i$ trên thang logarit. Sau \qty{300}{s} chúng là bốn đường song song với độ dốc $-\lambda$, dốc hơn độ dốc $-1/\tau_1$ của lớp xốp lí tưởng (nét đứt).
:::

Bước 6 khớp hàm cosh của @eq:sep-lab-steady với bốn giá trị dừng. Nó cho $U = \qty{49.984(4)}{K}$ và $m = \qty{3.0303(6)}{m^{-1}}$, với $\chi^2 = 1{,}52$ cho hai bậc tự do (@fig:sep-lab-steady). Khi đó $T_\mathrm{a} + U = \qty{69.92}{°C}$, đúng nhiệt độ nước trong phạm vi các độ lệch. Với $\kappa_1 = \pi/(\qty{0.60}{m}) = \qty{5.2360}{m^{-1}}$, bước 7 cho
$$ D = \frac{\lambda}{\kappa_1^2 + m^2} = \frac{\qty{3.5864e-3}{s^{-1}}}{\qty{27.416}{m^{-2}} + \qty{9.183}{m^{-2}}} = \qty{9.799e-5}{m^2/s} , \qquad \beta = m^2 D = \qty{9.00e-4}{s^{-1}} . $$
Phép khớp trả lại giá trị sổ tay trong phạm vi \qty{0.1}{\%}, với độ bất định thống kê \qty{0.005e-5}{m^2/s}. Riêng tốc độ cho $\lambda/\kappa_1^2 = \qty{1.308e-4}{m^2/s}$, lớn quá \qty{34}{\%}.

::: figure fig:sep-lab-steady {fig=f4-07-lab-steady width=0.8}
Phần vượt dừng $S_i - T_\mathrm{a}$ của bốn cảm biến (chấm) theo độ cao, với hàm cosh đã khớp của @eq:sep-lab-steady (màu nhấn). Với lớp xốp lí tưởng, cả thanh sẽ dừng ở nhiệt độ nước, cao hơn phòng \qty{50}{K} (nét đứt). Độ mất nhiệt kéo đường xuống theo thừa số $1/\cosh mL = 0{,}693$ ở đỉnh.
:::

## Bài thực hành cho thấy gì

Độ mất nhiệt không phải là một hiệu chỉnh nhỏ. Với $\beta = \qty{9.0e-4}{s^{-1}}$, nó thêm một phần ba vào tốc độ của mode đầu, và giữ đỉnh thấp hơn nước \qty{15}{K}. Một thanh \qty{10}{mm} có nhiệt dung $\rho c_p A = \qty{190}{J/(m.K)}$ trên mỗi mét. Vậy lớp xốp cho qua $\beta\rho c_p A = \qty{0.171}{W/(m.K)}$, một dòng nhiệt tính trên mỗi mét thanh và mỗi kelvin vượt. Một ống bọc dày \qty{2}{cm} với độ dẫn nhiệt \qty{0.035}{W/(m.K)} cho qua $2\pi \times \qty{0.035}{W/(m.K)}/\ln 5 = \qty{0.137}{W/(m.K)}$, xấp xỉ như vậy. Hai phép khớp tách được độ mất nhiệt khỏi sự khuếch tán. Độ cong của đường dừng cho tỉ số $\beta/D$, rồi tốc độ chung cho chính $D$.

Sai số thống kê là nhỏ nhất. Các vạch trên thanh quan trọng hơn. Quanh các giá trị này $D$ tăng theo $L^{1{,}5}$, nên một vạch mực nước lệch \qty{5}{mm} làm $D$ đổi chừng \qty{2.5}{\%}. Hệ số khuếch tán của một hợp kim có thể khác của nhôm nguyên chất \qty{10}{\%} hoặc hơn, như phần ghi chú của chương đã nói. Các độ lệch tới \qty{0.5}{°C} [@maxim2019ds18b20] triệt tiêu ở bước 4, vì nhiệt độ phòng chỉ vào như một mức chung. Độ trễ vài giây làm mỗi đường đến muộn mà không đổi độ dốc, nên nó dịch các $A_i$ chừng \qty{1}{\%} và để nguyên $\lambda$. Nước trôi \qty{1}{K} làm các số đọc muộn dịch tới \qty{1}{K}, lớn hơn nhiễu nhiều, nên một bể nước ổn định là quan trọng nhất.

Vì sao chỉ khớp sau \qty{300}{s}? Lúc đó mode thứ hai, với tốc độ $D\kappa_2^2 + \beta = \qty{0.0251}{s^{-1}}$, đã giảm theo thừa số $e^{-7{,}5}$, dưới \qty{0.1}{\%}. Các số đọc sớm hơn sẽ trộn hai tốc độ làm một. Phép khớp dùng phép tách biến của chương hai lần, một lần theo thời gian qua các tốc độ và một lần theo không gian qua hình dạng dừng.

::: check chk:sep-rod-lab
1. Phép khớp cho $\lambda = \qty{3.0e-3}{s^{-1}}$ và $m = \qty{2.0}{m^{-1}}$ trên một thanh dài \qty{30}{cm}. Tìm $D$ và $\beta$.
2. Vì sao một độ lệch chung cho cả bốn cảm biến không làm đổi $D$?
3. Một lần đo với lớp xốp lí tưởng cho đỉnh dừng ở \qty{70}{°C}. Phép khớp của bước 6 trả lại giá trị $m$ nào?
:::
