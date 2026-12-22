---
title: "Thí nghiệm: hằng số điện từ giấy nhôm nhà bếp"
source: content/E1-electricity-and-magnetism/05-capacitors/07-cap-epsilon0-lab.md
source_hash: "97c350fd"
translator: agent:e1ch02
reviewed_by: ""
---

Bạn đã dùng hằng số $\varepsilon_0$ từ Chương 1, và bây giờ bạn tự đo nó bằng hai tấm giấy nhôm nhà bếp, một ít giấy in và một [đồng hồ vạn năng]{.idx}. Một tụ điện hai bản có $C = \varepsilon_0 A/d$ (@eq:cap-plates), nên đồ thị của $C$ theo $A/d$ là một đường thẳng có hệ số góc $\varepsilon_0$. Đồng hồ và dây đo góp thêm điện dung riêng của chúng, và mép các bản góp thêm một ít nữa. Hai phần này như nhau ở mọi khoảng cách, nên chúng nâng đường thẳng lên nhưng không làm thay đổi hệ số góc.

::: lab lab:cap-epsilon0 (Hằng số điện từ một tụ điện bằng giấy nhôm) {kind=home kit=maker}
*Dụng cụ.* Giấy nhôm nhà bếp; hai tấm ván phẳng và cứng, cạnh khoảng \qty{25}{cm}, chẳng hạn tấm lưng của hai khung ảnh; băng dính trong; một ram 500 tờ giấy in; một thước kẻ; vài quyển sách nặng. Bạn cũng cần đồng hồ vạn năng của bộ dụng cụ chế tạo, có thang đo điện dung đọc được tới \qty{1}{pF}, và hai dây đo có kẹp cá sấu.

*Các bước.*

1. Đo độ dày của ram giấy bằng thước, và chia cho 500 để được độ dày $t$ của một tờ. Một ram dày \qty{50}{mm} cho $t = \qty{0.100}{mm}$.
2. Cắt hai hình vuông giấy nhôm, cạnh \qty{20.0}{cm}, mỗi hình có một cái tai hẹp ở một cạnh để kẹp dây. Dán phẳng mỗi hình vuông lên giữa một tấm ván, mặt nhôm hướng lên, và vuốt cho hết nếp nhăn. Đo các cạnh của lá nhôm.
3. Làm bốn miếng đệm: mỗi miếng là một chồng 10 mảnh giấy vuông nhỏ, cạnh khoảng \qty{2}{cm}. Đặt một miếng ở mỗi góc của tấm ván dưới, bên ngoài lá nhôm. Đặt tấm ván trên lên chúng, mặt nhôm hướng xuống, sao cho hai hình vuông nhôm nằm chồng lên nhau và hai cái tai ở hai phía đối diện. Đặt một quyển sách lên trên. @fig:cap-lab-setup cho thấy cách bố trí.
4. Kẹp dây đo vào hai cái tai và vào đồng hồ. Chọn thang đo điện dung nhỏ nhất của đồng hồ. Đừng dùng nút REL để chỉnh về không: phép khớp sẽ tìm ra điện dung thêm vào. Ghi lại số đọc.
5. Lặp lại với các miếng đệm 15, 20, 30 và 40 tờ. Với một chồng $N$ tờ, khoảng cách giữa hai bản là $d = Nt$.
6. Cuối cùng, bỏ các miếng đệm ra và đặt một chồng 20 tờ giấy nguyên lên lá nhôm dưới, để giấy lấp đầy khe. Đặt tấm ván trên và sách lên đó, và ghi lại số đọc.

::: safety
Mép cắt của giấy nhôm có thể cứa đứt tay: cầm các hình vuông ở mặt của chúng. Đặt sách trên một mặt bàn chắc chắn, ở chỗ sách không thể rơi vào tay hay chân. Đồng hồ chỉ đặt lên lá nhôm một hiệu điện thế nhỏ của riêng nó: không bao giờ nối lá nhôm, hoặc đồng hồ đang ở thang đo điện dung, với pin, bộ sạc hay ổ cắm điện.
:::
:::

## Phân tích

Nếu bạn đã làm thí nghiệm, hãy dùng số đọc của chính bạn. Các số đọc dưới đây là số liệu mô phỏng. Chúng tôi tạo ra chúng từ bốn phần. Phần thứ nhất là $\varepsilon_0 A/d$ với $A = \qty{0.0400}{m^2}$. Phần thứ hai là điện dung ở mép, lấy từ kết quả cho các dải phẳng trong @sec:cap-capacitance, áp dụng dọc theo bốn cạnh (khoảng \qty{8}{pF} ở mỗi khoảng cách). Phần thứ ba là \qty{13}{pF} của đồng hồ và dây đo. Phần cuối là sai số \qty{0.05}{mm} ở mỗi khoảng cách (lá nhôm không hoàn toàn phẳng, và các miếng đệm bị nén) và sai số \qty{1}{pF} ở mỗi số đọc.

| $N$ | 10 | 15 | 20 | 30 | 40 |
| --- | --- | --- | --- | --- | --- |
| $d$ (mm) | 1,0 | 1,5 | 2,0 | 3,0 | 4,0 |
| $A/d$ (m) | 40,00 | 26,67 | 20,00 | 13,33 | 10,00 |
| $C$ (pF) | 371 | 251 | 198 | 142 | 108 |
| $\delta C$ (pF) | 17,6 | 7,8 | 4,6 | 2,3 | 1,5 |

Sai số $\delta C$ của mỗi điểm là do sai số \qty{0.05}{mm} của khoảng cách: $\delta C/C = \delta d/d$ cho phần $\varepsilon_0 A/d$, tức là số đọc trừ đi điện dung kí sinh khoảng \qty{20}{pF}. Sai số đọc \qty{1}{pF} được cộng thêm vào theo cách cộng bình phương. Khoảng cách \qty{1.0}{mm} có sai số 5 %, khoảng cách \qty{4.0}{mm} chỉ 1,2 %. Vì vậy các điểm có $A/d$ nhỏ được tính nặng hơn. Hãy khớp đường thẳng $C = \varepsilon_0 (A/d) + C_\mathrm{s}$ bằng phương pháp [bình phương tối thiểu]{.idx} với trọng số $1/\delta C^2$ (math3:P2, Chương 10). Với các số đọc này,
$$ \text{hệ số góc} = \qty{8.88(30)e-12}{F/m} , \qquad C_\mathrm{s} = \qty{20(4)}{pF} , $$
và $\chi^2 = 3{,}3$ với 3 bậc tự do, nên độ phân tán đúng cỡ mà các thanh sai số dự đoán (@fig:cap-lab-fit, @fig:cap-lab-residuals). Tung độ gốc $C_\mathrm{s}$ là [điện dung kí sinh]{.idx} của đồng hồ, dây đo và các mép. Nó phù hợp với giá trị mà chúng tôi đã đưa vào, khoảng \qty{21}{pF}.

::: figure fig:cap-lab-setup {fig=e1-05-lab-setup width=1}
Cách bố trí, đúng tỉ lệ ở hình nhìn từ bên, trừ khe được vẽ lớn gấp mười lần. Hai hình vuông giấy nhôm, cạnh \qty{20.0}{cm}, được dán lên hai tấm ván. Bốn chồng giấy bên ngoài lá nhôm giữ hai tấm ván cách nhau một khe $d$, và một quyển sách đè lên chúng. Hai dây đo nối các tai của lá nhôm với đồng hồ vạn năng.
:::

::: figure fig:cap-lab-fit {fig=e1-05-lab-fit width=0.8}
Các số đọc mô phỏng của thí nghiệm, $C$ theo $A/d$, với các thanh sai số, và đường thẳng bình phương tối thiểu có trọng số. Hệ số góc của nó là $\varepsilon_0 = \qty{8.88e-12}{F/m}$. Đường thẳng cắt trục $A/d = 0$ tại điện dung kí sinh $C_\mathrm{s} = \qty{20}{pF}$.
:::

Hệ số góc còn một sai số mà độ phân tán không cho thấy. Mỗi khoảng cách là $Nt$, nên một sai số của $t$ dịch mọi điểm trên đồ thị theo cùng một hệ số, và đường thẳng vẫn thẳng. Ram giấy dày $\qty{50}{mm}$ với sai số khoảng \qty{1}{mm}, tức sai số 2 % của $t$ và do đó của hệ số góc. Các cạnh của lá nhôm, \qty{200}{mm} với sai số \qty{1}{mm}, góp thêm 0,7 %. Các sai số này giống nhau cho mọi điểm, nên chúng cộng vào sai số của phép khớp, 3,4 %, theo cách cộng bình phương, chứ không cộng vào sai số của từng điểm. Kết quả là
$$ \varepsilon_0 = \qty{8.9(4)e-12}{F/m} , $$
với sai số 4 %. Nó phù hợp với giá trị [CODATA]{.idx} $\const{epsilon_0}$ trong phạm vi sai số.

::: figure fig:cap-lab-residuals {fig=e1-05-lab-residuals width=0.8}
Các phần dư của phép khớp: mỗi số đọc trừ đi đường thẳng, kèm thanh sai số của nó. Các điểm phân tán quanh không mà không có xu hướng nào; một trong năm điểm cách xa hơn một thanh sai số, đúng cỡ mà sự ngẫu nhiên gây ra.
:::

Bây giờ ta lấp đầy khe bằng giấy. Với 20 tờ trong khe, số đọc mô phỏng là \qty{498}{pF}. Trừ đi điện dung kí sinh và chia cho giá trị của đường thẳng khớp cho không khí ở cùng khoảng cách, $\qty{8.88}{pF/m} \times \qty{20.0}{m} = \qty{177.6}{pF}$:
$$ \kappa = \frac{\qty{498}{pF} - \qty{20}{pF}}{\qty{177.6}{pF}} = 2.69 \pm 0.07 . $$
Độ dày $t$ và diện tích $A$ bị triệt tiêu trong tỉ số này, nên sai số của nó chỉ do phép khớp. Sai số của hệ số góc và sai số của tung độ gốc liên quan với nhau (đường thẳng dốc hơn thì cắt trục thấp hơn), nên chúng triệt tiêu một phần trong $\kappa$. [Giấy]{.idx key="giấy" sub="hằng số điện môi của"} là một mạng sợi xenlulô với không khí xen giữa, và nó hút hơi nước từ không khí. Vì vậy $\kappa$ của giấy phụ thuộc vào loại giấy và vào thời tiết hôm đó, và giá trị của bạn có thể khác giá trị này. Chương 12 dùng giá trị $\varepsilon_0$ của bạn, cùng với giá trị $\mu_0$ từ Chương 8, để tính tốc độ ánh sáng.

::: check chk:cap-epsilon0-lab
1. Vì sao điện dung kí sinh làm thay đổi tung độ gốc mà không làm thay đổi hệ số góc?
2. Với các số đọc trong bảng, đồng hồ sẽ chỉ bao nhiêu khi khe là 25 tờ?
3. Một người bạn đo ram giấy được \qty{48}{mm}. Giá trị $\varepsilon_0$ của bạn ấy thay đổi thế nào? Giá trị $\kappa$ của bạn ấy thay đổi thế nào?
:::
