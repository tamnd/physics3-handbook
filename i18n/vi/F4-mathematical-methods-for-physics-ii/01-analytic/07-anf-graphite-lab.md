---
title: "Thực hành: một thế trên giấy"
source: content/F4-mathematical-methods-for-physics-ii/01-analytic/07-anf-graphite-lab.md
source_hash: "631253f8"
translator: agent
reviewed_by: ""
---

Thế của một điện tích dây và của một cáp đồng trục là phần thực của một bội của $\ln z$ (@sec:anf-potentials, @sec:anf-edges). Bài thực hành này tạo ra một thế như vậy trên một tờ giấy. Một lớp than chì của bút chì dẫn điện. Khi một dòng điện không đổi chạy trong một lớp mỏng và đều, mật độ dòng tỉ lệ với trường và điện tích không dồn lại trong lớp, nên thế trong lớp thỏa mãn phương trình Laplace của mặt phẳng, như trong khay nước muối của E1. Với một đĩa giấy nhôm ở tâm của một hình tròn tô chì và một vành giấy nhôm quanh mép của nó, thế giữa chúng phải là $A + B\ln r$, một đường thẳng theo $\ln r$ (@fig:anf-lab).

::: lab lab:anf-graphite-potential (Một thế trên giấy) {kind=home kit=maker}
*Mục tiêu.* Đọc thế của một tờ giấy tô chì giữa một đĩa ở tâm và một vành ở ngoài tại hai mươi điểm, vẽ nó theo $\ln r$, và so sánh độ dốc với độ dốc mà các số đọc tại hai điện cực dự đoán.

*Dụng cụ.* Một bút chì mềm (6B đến 8B), một tờ giấy trắng nhẵn, giấy nhôm nhà bếp, một compa, một thước kẻ, một cái kéo, một pin 9 V có kẹp, hai dây dẫn có kẹp cá sấu, và một đồng hồ vạn năng ở thang 20 V một chiều.

*Các bước.*

1. Vẽ một hình tròn bán kính \qty{5.5}{cm} bằng compa và tô nó đều bằng bút chì, nhiều lớp và theo nhiều hướng, đến khi toàn bộ mặt có màu xám và bóng.
2. Cắt một đĩa giấy nhôm bán kính \qty{0.50}{cm} và một vành giấy nhôm có bán kính trong \qty{5.0}{cm} và bán kính ngoài \qty{6.0}{cm}. Đặt đĩa ở tâm và vành quanh mép, và ép chúng phẳng bằng một cuốn sách, chừa ra những chỗ bạn sẽ kẹp và chạm que đo. Vành phủ lên phần tô chì \qty{0.5}{cm}.
3. Với mũi compa ở tâm, đánh dấu các chấm nhỏ tại $r = 1{,}0$, $1{,}5$, $2{,}0$, $3{,}0$ và \qty{4.0}{cm} trên bốn tia vuông góc với nhau: sang phải, lên trên, sang trái và xuống dưới.
4. Kẹp dây $+$ của pin vào đĩa và dây $-$ vào vành. Kẹp dây COM của đồng hồ vào vành.
5. Chạm que đo vào than chì sát mép đĩa và sát mép trong của vành, và ghi lại các số đọc $V_a$ và $V_b$.
6. Chạm que đo vào từng chấm trong hai mươi chấm, giữ thẳng đứng và ấn nhẹ, và ghi lại các số đọc.
7. Vẽ các số đọc theo $\ln(r/\qty{1}{cm})$, khớp một đường thẳng, và so sánh độ dốc của nó với $-(V_a - V_b)/\ln(b/a)$.

::: safety
Chỉ dùng một pin 9 V, không bao giờ dùng một bộ đổi nguồn cắm điện lưới. Không để hai kẹp của pin chạm vào nhau hay vào cùng một miếng giấy nhôm: như thế là đoản mạch pin, và pin nóng lên. Tháo kẹp pin ra khi bạn không đọc số.
:::
:::

::: figure fig:anf-lab {fig=f4-01-lab width=1}
(a) Tờ giấy nhìn từ trên xuống: hình tròn tô chì, đĩa giấy nhôm ở tâm ($+$) và vành giấy nhôm quanh mép ($-$), và hai mươi điểm của bước 3 trên bốn tia. (b) Các số đọc mô phỏng theo $\ln(r/\qty{1}{cm})$ (chấm), đường bình phương tối thiểu (màu nhấn), và đường thẳng qua các số đọc $V_a = \qty{7.84}{V}$ tại $r = a$ và $V_b = \qty{0.62}{V}$ tại $r = b$ (nét đứt). Hai đường gần như trùng nhau.
:::

## Phân tích

*Số đọc mô phỏng.* Các số đọc dưới đây là số đọc mô phỏng, không phải một phép đo. Chúng được tính từ $V = V_b + (V_a - V_b)\ln(b/r)/\ln(b/a)$ với $a = \qty{0.50}{cm}$, $b = \qty{5.0}{cm}$, $V_a = \qty{7.84}{V}$ và $V_b = \qty{0.62}{V}$, một lớp tô hơi đậm hơn ở bên phải, cộng thêm tới \qty{0.08}{V} ở bên phải và bớt đi chừng ấy ở bên trái, một sai số ngẫu nhiên \qty{0.3}{mm} ở vị trí của que đo và \qty{0.01}{V} ở số đọc, làm tròn đến \qty{0.01}{V}. Các số đọc sát giấy nhôm thấp hơn \qty{9}{V} và cao hơn \qty{0}{V}: pin, các kẹp và chỗ tiếp xúc giữa giấy nhôm và than chì chiếm một phần hiệu điện thế. Hãy tự làm tờ giấy của bạn và dùng số liệu của chính bạn.

| $r$ (\unit{cm}) | phải (\unit{V}) | trên (\unit{V}) | trái (\unit{V}) | dưới (\unit{V}) |
| --- | --- | --- | --- | --- |
| 1,0 | 5,74 | 5,77 | 5,62 | 5,49 |
| 1,5 | 4,48 | 4,32 | 4,27 | 4,41 |
| 2,0 | 3,62 | 3,57 | 3,42 | 3,48 |
| 3,0 | 2,28 | 2,19 | 2,16 | 2,22 |
| 4,0 | 1,39 | 1,38 | 1,28 | 1,31 |

*Phép khớp.* Đường bình phương tối thiểu qua hai mươi điểm [@taylor1997] là $V = A + B\ln(r/\qty{1}{cm})$ với $A = \qty{5.652(33)}{V}$ và $B = \qty{-3.114(37)}{V}$, và các điểm tản mát quanh nó \qty{0.082}{V}. Hai số đọc tại các điện cực dự đoán độ dốc $-(V_a - V_b)/\ln(b/a) = -\qty{7.22}{V}/\ln 10 = \qty{-3.1356}{V}$. Độ dốc khớp được khác nó \qty{0.021}{V}, bằng 0,56 lần độ bất định của nó: các số đọc phù hợp với một thế tuyến tính theo $\ln r$. Đường thẳng cho \qty{7.811}{V} tại $r = a$ và \qty{0.640}{V} tại $r = b$, gần với các số đọc ở đó.

*Bài thực hành cho thấy gì.* Các mặt đẳng thế của tờ giấy là các đường tròn, và thế giảm cùng một bậc mỗi khi $r$ tăng lên cùng một thừa số: \qty{2.159}{V} cho mỗi lần $r$ gấp đôi, theo độ dốc khớp được. Đó là phần thực của $B\ln z$, thế của một điện tích dây và của cáp đồng trục, được tạo ra trên giấy. Hai điều trong các số đọc vượt ra ngoài mô hình. Các điểm ở \qty{1.0}{cm} tản mát nhiều nhất, vì ở đó thế thay đổi nhanh nhất, \qty{3.1}{V/cm}, nên một sai số \qty{0.3}{mm} ở vị trí que đo cho \qty{0.09}{V}; ở \qty{4.0}{cm} nó cho \qty{0.02}{V}. Và ở mọi bán kính bên phải đọc cao hơn bên trái, từ \qty{0.11}{V} đến \qty{0.21}{V}: trong các số đọc này lớp tô đậm hơn ở bên phải đã được đưa vào sẵn. Trên một tờ giấy thật, một hiệu giữ nguyên dấu từ bán kính này sang bán kính khác là dấu hiệu của lớp tô không đều; hãy tô lại phía nhạt và đọc lại một lần nữa. Hình vành của tờ giấy cũng là hình vành của @fig:anf-coax: qua $\ln z$ nó trở thành một hình chữ nhật, nên điện trở của nó là điện trở của một dải có chiều dài $\ln(b/a)$ và bề rộng $2\pi$ (@exr:anf-graphite-current).
