---
title: Tích phân bằng máy tính
source: content/F3-mathematical-methods-for-physics-i/03-integrals/06-itg-numerical.md
source_hash: "5c903933"
translator: agent
reviewed_by: ""
---

Đo một sợi dây chun bằng các chai nước, bạn có chín cặp số mà không có công thức nào cho lực. Hàm sai số của @sec:itg-gaussian cũng không có công thức, và chu kì của một con lắc dao động rộng cũng vậy. Với tất cả những trường hợp này, ta quay về tổng của @sec:itg-sums, tính bằng tay hay bằng máy. Ta muốn tổng gần với tích phân mà chỉ cần ít số hạng, và có ba quy tắc làm được điều đó.

## Ba quy tắc

Cắt khoảng từ $a$ đến $b$ thành $n$ dải có độ rộng $h = (b - a)/n$, với các mép $x_0 = a$, $x_1$, và cứ thế đến $x_n = b$. Viết $f_i$ thay cho $f(x_i)$. Trên mỗi dải, các quy tắc thay đường cong bằng một hình có diện tích dễ tính (@fig:itg-rules).

- Quy tắc điểm giữa dùng hình chữ nhật có chiều cao bằng chiều cao của đường cong ở giữa dải: $M = h\sum_{i=1}^n f\bigl(x_i - \tfrac12 h\bigr)$.
- Quy tắc hình thang nối các giá trị ở hai mép bằng một đường thẳng: mỗi dải cho $\tfrac12 h(f_{i-1} + f_i)$, và các giá trị bên trong được tính hai lần,
$$ T = h\Bigl( \tfrac12 f_0 + f_1 + f_2 + \dots + f_{n-1} + \tfrac12 f_n \Bigr) . $$ {#eq:itg-trapezoid}
- Quy tắc Simpson lấy các dải theo từng cặp, và đặt một parabol đi qua ba giá trị của mỗi cặp. Với $n$ chẵn,
$$ S = \frac{h}{3}\Bigl( f_0 + 4f_1 + 2f_2 + 4f_3 + \dots + 2f_{n-2} + 4f_{n-1} + f_n \Bigr) . $$ {#eq:itg-simpson}

::: figure fig:itg-rules {fig=f3-03-rules width=1}
Ba quy tắc trên một cặp dải dưới một đường cong. (a) Quy tắc điểm giữa: các hình chữ nhật có chiều cao bằng chiều cao của đường cong ở giữa. (b) Quy tắc hình thang: các đoạn thẳng nối các giá trị ở các mép. (c) Quy tắc Simpson: một parabol đi qua ba giá trị.
:::

Sai số lớn đến đâu? Hãy khai triển đường cong gần điểm giữa của một dải thành chuỗi Taylor, như trong Chương 2. Phần thẳng của đường cong không gây sai số cho quy tắc điểm giữa lẫn quy tắc hình thang, như với lò xo của @ex:itg-spring. Sai số đầu tiên là do độ cong, $f''$. Với một đường cong trơn, hai sai số gần bằng
$$ M - I \approx -\frac{(b - a)h^2}{24}\,\overline{f''} , \qquad T - I \approx \frac{(b - a)h^2}{12}\,\overline{f''} , $$ {#eq:itg-rule-errors}
trong đó $I$ là tích phân và $\overline{f''}$ là giá trị trung bình của $f''$ trên khoảng. Chứng minh, với một cận sai số thay cho dấu $\approx$, có trong math3:N1, Chương 13. Với một đường cong cong lên, dây cung của hình thang nằm trên đường cong, và $T$ quá lớn. Hình chữ nhật điểm giữa thì thiếu ở một bên nhiều hơn phần thừa ở bên kia, và $M$ quá nhỏ. Sai số của $T$ vào khoảng $-2$ lần sai số của $M$, nên trung bình $(2M + T)/3$ khử cả hai sai số bậc $h^2$. Với $M$ và $T$ trên các dải có độ rộng $2h$, trung bình này chính là quy tắc Simpson trên các dải có độ rộng $h$, và sai số của nó giảm theo $h^4$.

Vậy sai số của mỗi quy tắc giảm theo một lũy thừa của bước. Chia đôi $h$ thì sai số của $M$ và $T$ giảm 4 lần, còn sai số của $S$ giảm 16 lần. Trên một đồ thị log-log của sai số theo $h$, mỗi quy tắc là một đường thẳng, với hệ số góc 2 hoặc 4 (@fig:itg-error-step).

::: example ex:itg-three-rules (Ba quy tắc trên hàm Gauss)
Tìm $\int_0^2 e^{-x^2}\,\mathrm{d}x$ bằng ba quy tắc với 4 dải, và so sánh với giá trị chính xác $\tfrac12\sqrt{\pi}\operatorname{erf}(2) = 0{,}8820814$.

*Các giá trị.* Với $h = 0{,}5$, các mép ở 0; 0,5; 1; 1,5 và 2, tại đó $e^{-x^2}$ bằng 1; 0,7788008; 0,3678794; 0,1053992 và 0,0183156. Các điểm giữa ở 0,25; 0,75; 1,25 và 1,75, với 0,9394131; 0,5697828; 0,2096114 và 0,0467706.

*Các quy tắc.* Quy tắc điểm giữa cho $0{,}5 \times 1{,}7655779 = 0{,}8827889$. Theo @eq:itg-trapezoid, $T = 0{,}5 \times (0{,}5 + 0{,}7788008 + 0{,}3678794 + 0{,}1053992 + 0{,}0091578) = 0{,}8806186$. Theo @eq:itg-simpson,
$$ S = \frac{0.5}{3}\bigl( 1 + 4 \times 0.7788008 + 2 \times 0.3678794 + 4 \times 0.1053992 + 0.0183156 \bigr) = 0.8818124 . $$
*Sai số.* $M - I = +7{,}08 \times 10^{-4}$, $T - I = -1{,}46 \times 10^{-3}$ và $S - I = -2{,}69 \times 10^{-4}$.

*Kiểm tra.* Sai số của $T$ bằng $-2{,}07$ lần sai số của $M$, gần với $-2$ của @eq:itg-rule-errors. Đường cong này cong xuống ở gần 0 và cong lên khi $x$ vượt quá $0{,}71$. Tính trên cả khoảng, phần cong xuống mạnh hơn, nên $T$ quá nhỏ còn $M$ quá lớn.
:::

Bảng cho sai số với nhiều dải hơn. Mỗi lần $n$ tăng gấp đôi, sai số của $M$ và $T$ giảm gần 4 lần, và sai số của $S$ giảm gần 16 lần. Quy tắc Simpson với 16 dải tốt hơn quy tắc hình thang với 64 dải.

| Số dải $n$ | $M - I$ | $T - I$ | $S - I$ |
| --- | --- | --- | --- |
| 2 | $+2{,}12 \times 10^{-3}$ | $-5{,}04 \times 10^{-3}$ | $-5{,}21 \times 10^{-2}$ |
| 4 | $+7{,}08 \times 10^{-4}$ | $-1{,}46 \times 10^{-3}$ | $-2{,}69 \times 10^{-4}$ |
| 8 | $+1{,}87 \times 10^{-4}$ | $-3{,}78 \times 10^{-4}$ | $-1{,}59 \times 10^{-5}$ |
| 16 | $+4{,}75 \times 10^{-5}$ | $-9{,}51 \times 10^{-5}$ | $-9{,}94 \times 10^{-7}$ |
| 32 | $+1{,}19 \times 10^{-5}$ | $-2{,}38 \times 10^{-5}$ | $-6{,}21 \times 10^{-8}$ |
| 64 | $+2{,}98 \times 10^{-6}$ | $-5{,}96 \times 10^{-6}$ | $-3{,}88 \times 10^{-9}$ |

Với 2 dải, quy tắc Simpson kém hơn hai quy tắc kia: một parabol không thể đi theo cái chuông từ 0 đến 2. Quy luật lũy thừa của $h$ chỉ đúng khi bước nhỏ so với khoảng mà trên đó đường cong uốn rõ rệt, ở đây vào khoảng 0,5. Khi đó các hệ số góc trong @fig:itg-error-step ổn định ở 2 và 4.

::: figure fig:itg-error-step {fig=f3-03-error-step width=0.8 interactive=numerical-rules}
Độ lớn sai số của ba quy tắc cho $\int_0^2 e^{-x^2}\,\mathrm{d}x$ theo bước $h$, trên các trục log-log. Sai số của quy tắc điểm giữa và quy tắc hình thang nằm trên các đường có hệ số góc 2, và sai số của quy tắc Simpson nằm trên một đường có hệ số góc 4.
:::

Từ bảng này còn rút ra một cách ước lượng sai số mà không cần giá trị chính xác. Hãy tính hai lần, với $n$ dải và với $2n$ dải. Với quy tắc hình thang, sai số giảm 4 lần, nên hai kết quả khác nhau khoảng ba lần sai số của kết quả tốt hơn. Nhiều chương trình làm đúng như vậy: chúng chia đôi $h$ cho đến khi hai kết quả khớp nhau đến độ chính xác cần thiết.

## Tích phân của dữ liệu đo

Các quy tắc chỉ cần giá trị của $f$, không cần công thức. Một bảng số đo cũng dùng được, và các nhà vật lí lấy tích phân của dữ liệu theo cách này. Khi các số đọc cách đều nhau, hãy dùng quy tắc hình thang, hoặc quy tắc Simpson nếu các số đọc biến thiên trơn và số dải là chẵn. Với các bước khác nhau, hãy dùng quy tắc hình thang cho từng dải. Khi đó sai số có hai phần: sai số của quy tắc, giảm theo bước, và sai số của các số đọc, không giảm.

::: example ex:itg-air-column (Khối lượng không khí phía trên bạn)
Khí quyển chuẩn Hoa Kì năm 1976 [@ussa1976] ghi khối lượng riêng của không khí ở từng kilômét từ mặt đất đến \qty{86}{km}; bảng này có trong bộ dữ liệu `ussa1976`. Tìm khối lượng không khí phía trên một mét vuông mặt đất ở mực nước biển. Dùng bước \qty{10}{km} khi tính bằng tay, rồi bước \qty{1}{km} khi tính bằng máy. So sánh với $p_0/g$, trong đó $p_0 = \const{atm}$ là áp suất ở mực nước biển.

*Phần tử.* Một lớp không khí có bề dày $\mathrm{d}z$ trên một mét vuông có khối lượng $\rho(z)\,\mathrm{d}z$, nên khối lượng của cột là $\int_0^{86\,\mathrm{km}} \rho\,\mathrm{d}z$, tính bằng $\mathrm{kg/m^2}$.

*Bằng tay.* Khối lượng riêng ở 0, 10, 20, cho đến \qty{80}{km} là 1,225; 0,41351; 0,0889099; 0,0184102; 0,00399568; 0,00102688; 0,000309678; $8{,}28286 \times 10^{-5}$ và $1{,}8458 \times 10^{-5}$ $\mathrm{kg/m^3}$. Phía trên \qty{80}{km}, cột chứa ít hơn một phần $10^5$ khối lượng của nó. Một nửa của hai giá trị ở hai đầu là 0,612509, và bảy giá trị bên trong có tổng 0,526245, nên theo @eq:itg-trapezoid
$$ m \approx (\qty{1.0e4}{m}) \times (0.612509 + 0.526245)\ \mathrm{kg/m^3} = \qty{11388}{kg/m^2} . $$
*Bằng máy tính.* Quy tắc hình thang trên cả 87 hàng cho \qty{10367}{kg/m^2}, và quy tắc Simpson trên 86 dải cho \qty{10358}{kg/m^2}. Các công thức của tiêu chuẩn, lấy tích phân với bước \qty{1}{m}, cho \qty{10356}{kg/m^2}. Sai số của ba tổng là $+10{,}0$ phần trăm, $+0{,}10$ phần trăm và $+0{,}02$ phần trăm.

*So với áp suất.* Áp suất ở mặt đất đỡ trọng lượng của cột, nên khối lượng phải vào khoảng $p_0/g_\text{n} = \const{atm}/\const{g_n} = \qty{10332}{kg/m^2}$. Tích phân lớn hơn 0,23 phần trăm. Trên cao, trọng trường yếu hơn: $g$ giảm một phần $2z/R$, khoảng 0,3 phần trăm ở \qty{10}{km}, và phần lớn không khí nằm dưới độ cao đó. Vậy cột không khí phải có khối lượng lớn hơn một chút mới tạo ra được áp suất $p_0$.

*Kiểm tra.* Khối lượng riêng giảm theo một đường cong cong lên. Vì vậy quy tắc hình thang cho kết quả quá lớn, và bước càng dài thì càng lớn, đúng như @eq:itg-rule-errors. Giữa các hàng dùng khi tính bằng tay, cứ lên cao 6 đến \qty{9}{km} thì khối lượng riêng giảm $e$ lần. Bước \qty{10}{km} dài hơn thế, các dây cung nằm cao hơn hẳn đường cong, và sai số 10 phần trăm không có gì đáng ngạc nhiên.
:::

::: figure fig:itg-air-column {fig=f3-03-air-column width=1}
(a) Khối lượng riêng của không khí theo độ cao trong Khí quyển chuẩn Hoa Kì, với các hình thang của bước \qty{10}{km}. Diện tích dưới đường cong là khối lượng của cột trên một mét vuông. (b) Phần khối lượng đó nằm dưới mỗi độ cao.
:::

@fig:itg-air-column b vẽ một tích phân thứ hai của cùng dữ liệu, với cận trên thay đổi. Một nửa không khí nằm dưới \qty{5.5}{km}, khoảng 74 phần trăm dưới \qty{10}{km}, nơi các máy bay chở khách bay, và 99 phần trăm dưới \qty{30}{km}. Đây chính là hàm diện tích của @sec:itg-sums, lập từ một bảng số.

::: check chk:itg-numerical
1. Tìm $\int_0^1 x^2\,\mathrm{d}x$ bằng quy tắc hình thang với 2 dải và bằng quy tắc Simpson với 2 dải. So sánh với giá trị chính xác. Vì sao ở đây quy tắc Simpson cho kết quả chính xác?
2. Quy tắc hình thang cho sai số $1{,}0 \times 10^{-3}$ với bước 0,1. Cần bước nào để sai số là $1{,}0 \times 10^{-5}$?
3. Một ô tô ghi lại tốc độ sau mỗi \qty{10}{s}: 0; 12; 20; 24 và \qty{25}{m/s}. Tìm quãng đường ô tô đi được trong \qty{40}{s} bằng quy tắc hình thang và bằng quy tắc Simpson.
:::
