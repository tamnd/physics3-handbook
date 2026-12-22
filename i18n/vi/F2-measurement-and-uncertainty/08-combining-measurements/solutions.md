---
title: Lời giải
source: content/F2-measurement-and-uncertainty/08-combining-measurements/solutions.md
source_hash: "72720901"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cmb-ready
1. $d = \qty{-0.06}{m/s^2}$ và $u(d) = \sqrt{0{,}03^2 + 0{,}04^2} = \qty{0.05}{m/s^2}$. Hiệu bằng 1,2 lần độ bất định chuẩn của nó, không quá 2, nên hai kết quả tương thích.
2. $a^2 u^2(x_1) + (1 - a)^2 u^2(x_2)$.
3. Giá trị trung bình $\bar{q}$.
4. $\sqrt{1 + 1 - 2 \times 0{,}5} = 1$.
:::

::: answer chk:cmb-two-results
1. $d = \qty{-0.006}{m}$ và $u(d) = \qty{0.0028284}{m}$, nên $\zeta = -2{,}12$. Hai kết quả không tương thích, dù sát giới hạn.
2. $u(d) = \sqrt{9 + 16 - 2 \times 0{,}5 \times 3 \times 4} = \sqrt{13} = 3{,}61$, so với 5 khi hai kết quả độc lập.
3. Hai đại lượng đo khác nhau có thể khác nhau thật, như $g$ ở hai thành phố. Khi đó $\zeta$ lớn không nói gì về sai số.
:::

::: answer chk:cmb-weighted-mean
1. Các trọng số là 1 và 0,25, nên $\bar{x}_\mathrm{w} = (10{,}0 + 0{,}25 \times 12{,}0)/1{,}25 = 10{,}4$ và $u = 1/\sqrt{1{,}25} = 0{,}894$.
2. Một phần chín trọng số.
3. Mọi trọng số đều bằng $1/u^2$, nên chúng triệt tiêu trong @eq:cmb-wmean và chỉ còn trung bình thường. Khi đó $W = 4/u^2$, và $u(\bar{x}_\mathrm{w}) = u/2$.
:::

::: answer chk:cmb-consistency
1. $R_\mathrm{B} = \sqrt{12/4} = 1{,}73$.
2. Nhân với 2. Giá trị trung bình không dịch chuyển.
3. Với 16 kết quả, $R_\mathrm{B}$ phân tán ít hơn quanh 1, và giới hạn 95 phần trăm của nó là 1,29; với 4 kết quả giới hạn là 1,61. Vì vậy 1,5 là một lời cảnh báo với 16 kết quả nhưng là bình thường với 4.
:::

::: answer chk:cmb-correlated
1. Không. $u_2/u_1 = 0{,}5$, và $r = 0{,}6$ lớn hơn, nên giá trị trung bình nằm ngoài $x_2$.
2. $a = (u^2 - u_{12})/(2u^2 - 2u_{12}) = 1/2$, và $u^2(\bar{x}) = (u^4 - u_{12}^2)/[2(u^2 - u_{12})] = (u^2 + u_{12})/2 = u^2(1 + r)/2$.
3. Không. Sai số của chuẩn có mặt trong cả hai số đọc và không bị trung bình hóa mất, nên giá trị trung bình không được biết tốt hơn chuẩn.
:::

::: answer chk:cmb-big-g
1. $0{,}000038/6{,}674300 = 5{,}7 \times 10^{-6}$, khoảng một phần tư của $2{,}2 \times 10^{-5}$ của CODATA, vốn lớn gấp 3,9 lần.
2. Mọi trọng số đều chia cho $3{,}9^2$. Tỉ số giữa các trọng số không đổi, và giá trị trung bình chỉ phụ thuộc vào các tỉ số đó.
3. $R_\mathrm{B} = 3{,}61$, so với giới hạn 95 phần trăm là 1,29 cho mười sáu kết quả.
:::

::: answer chk:cmb-planck
1. $1{,}7 \times 0{,}000\,000\,037\,6 = 0{,}000\,000\,064$, theo đơn vị $10^{-34}$ J s.
2. Một sai số chung cho mọi kết quả của một phương pháp làm chúng dịch chuyển cùng nhau. Nó không làm thay đổi độ phân tán của chúng quanh giá trị trung bình riêng, và chỉ lộ ra khi so với phương pháp kia.
3. Ba cân cùng loại có thể có chung một sai số của phương pháp, và sự phù hợp giữa chúng sẽ không để lộ sai số ấy. Hai phương pháp có sai số khác nhau thì kiểm tra lẫn nhau.
:::

::: answer chk:cmb-lab
1. Thời gian. Vì $g = 2H/t^2$, độ bất định tương đối của $t$ được tính hai lần trong độ bất định của $g$.
2. Độ trễ như nhau trong mọi lần thả, nên nó cũng có mặt trong giá trị trung bình. Lấy trung bình chỉ làm giảm độ phân tán.
3. Cạnh đường rơi, ở giữa độ cao, nơi tiếng gõ và tiếng chạm sàn cách đều điện thoại.
:::

## Hai kết quả và trung bình có trọng số

::: answer exr:cmb-predict-check
(a) $\qty{9.804}{m/s^2}$ với $u = \qty{0.0179}{m/s^2}$, gần con lắc hơn; $\zeta = -0{,}67$. (b) $\zeta^2 = 1 + 2u_1u_2/(u_1^2 + u_2^2)$. (c) Quả bóng rơi trong @ex:cmb-far-off.
:::

::: solution exr:cmb-predict-check
(a) Các trọng số là $1/0{,}02^2 = 2500$ và $1/0{,}04^2 = 625$, nên $W = 3125$ và $\bar{g}_\mathrm{w} = (2500 \times 9{,}81 + 625 \times 9{,}78)/3125 = \qty{9.804}{m/s^2}$, với $u = 1/\sqrt{3125} = \qty{0.0179}{m/s^2}$. Hiệu bằng $-0{,}03$ với $u(d) = \sqrt{0{,}02^2 + 0{,}04^2} = 0{,}0447$, nên $\zeta = -0{,}67$, và hai kết quả tương thích. (b) Hai thanh chạm nhau thì $\lvert d \rvert = u_1 + u_2$, nên $\zeta^2 = (u_1 + u_2)^2/(u_1^2 + u_2^2) = 1 + 2u_1u_2/(u_1^2 + u_2^2)$. Vì $0 < 2u_1u_2 \le u_1^2 + u_2^2$, $\zeta^2$ lớn hơn 1 và không quá 2. (c) Một kết quả mới cộng thêm một trọng số dương vào $W$, nên $1/\sqrt{W}$ giảm. Trong @ex:cmb-far-off quả bóng rơi làm $u$ theo công thức giảm từ 0,0091 xuống 0,0087 m/s². Nhưng bốn giá trị không nhất quán, và $u$ trung thực, mở rộng theo $R_\mathrm{B}$, là 0,0207 m/s².
:::

::: answer exr:cmb-scales
(a) $\zeta = 1{,}6$: tương thích. (b) $\qty{1.2591}{kg}$ với $u = \qty{0.0024}{kg}$.
:::

::: solution exr:cmb-scales
(a) $d = \qty{0.008}{kg}$ và $u(d) = \sqrt{0{,}004^2 + 0{,}003^2} = \qty{0.005}{kg}$, nên $\zeta = 1{,}6$, không quá 2. (b) Các trọng số là $1/0{,}004^2 = 62\,500$ và $1/0{,}003^2 = 111\,111$ theo $\mathrm{kg^{-2}}$, nên $W = 173\,611$. Khi đó $\bar{m}_\mathrm{w} = (62\,500 \times 1{,}254 + 111\,111 \times 1{,}262)/173\,611 = \qty{1.2591}{kg}$ và $u = 1/\sqrt{173\,611} = \qty{0.0024}{kg}$. (c) Hai cân phải cân cùng một gói hàng, sai số của chúng phải độc lập, tức là không dùng chung quả cân hiệu chuẩn, và độ bất định của chúng phải đúng.
:::

::: answer exr:cmb-weights-derive
(c) Phương sai bằng $1/W + \sum_i e_i^2 u^2(x_i)$, nhỏ nhất khi mọi $e_i = 0$.
:::

::: solution exr:cmb-weights-derive
(a) $\sum_i a_i^2 u^2(x_i)$, vì các sai số độc lập. (b) Với $u^2(x_i) = 1/w_i$,
$$ \sum_i \Bigl(\frac{w_i}{W} + e_i\Bigr)^2 \frac{1}{w_i} = \sum_i \frac{w_i}{W^2} + \frac{2}{W}\sum_i e_i + \sum_i \frac{e_i^2}{w_i} = \frac{1}{W} + \sum_i e_i^2 u^2(x_i) , $$
vì $\sum_i w_i = W$ và $\sum_i e_i = 0$. (c) Tổng cuối không bao giờ âm, và chỉ bằng không khi mọi $e_i = 0$, tức là khi $a_i = w_i/W$. Khi đó phương sai bằng $1/W$.
:::

::: answer exr:cmb-thermometers
(a) 20,155 °C với $u = 0{,}048$ °C. (b) $\chi^2 = 6{,}11$, $R_\mathrm{B} = 1{,}75$, trên 1,73. (c) Nhiệt kế rẻ tiền, cao hơn giá trị trung bình 2,23 lần $u$ của nó.
:::

::: solution exr:cmb-thermometers
(a) Các trọng số theo $\mathrm{°C^{-2}}$ là $1/0{,}3^2 = 11{,}111$, $1/0{,}05^2 = 400$ và $1/0{,}2^2 = 25$, nên $W = 436{,}111$. Trung bình có trọng số là $(11{,}111 \times 20{,}4 + 400 \times 20{,}12 + 25 \times 20{,}6)/436{,}111 = 20{,}1546$ °C, với $u = 1/\sqrt{436{,}111} = 0{,}048$ °C. (b) Các phần dư chia cho $u$ của chúng là $0{,}82$, $-0{,}69$ và $2{,}23$, nên $\chi^2 = 6{,}11$ và $R_\mathrm{B} = \sqrt{6{,}11/2} = 1{,}75$. Con số này hơi cao hơn giới hạn 1,73: một khi bình phương lớn như vậy xuất hiện ngẫu nhiên với xác suất 0,047. (c) Nhiệt kế rẻ tiền đóng góp phần lớn $\chi^2$. Hãy tìm nguyên nhân trước khi mở rộng bất cứ điều gì: hiệu chuẩn của nó, độ sâu của nó trong bể, thời gian nó cần để ổn định. Nếu không tìm thấy nguyên nhân nào, hãy mở rộng theo quy tắc của Birge, và nói rõ điều đó.
:::

## Sự nhất quán

::: answer exr:cmb-birge-two
(a) $\chi^2 = w_1 w_2 (x_2 - x_1)^2/W = (x_2 - x_1)^2/(u_1^2 + u_2^2)$. (b) Với một bậc tự do, $R_\mathrm{B} = \sqrt{\chi^2} = \lvert \zeta \rvert$.
:::

::: solution exr:cmb-birge-two
(a) Từ @eq:cmb-wmean, $x_1 - \bar{x}_\mathrm{w} = w_2(x_1 - x_2)/W$ và $x_2 - \bar{x}_\mathrm{w} = w_1(x_2 - x_1)/W$. Vì vậy
$$ \chi^2 = \frac{w_1 w_2^2 + w_2 w_1^2}{W^2}(x_2 - x_1)^2 = \frac{w_1 w_2}{W}(x_2 - x_1)^2 = \frac{(x_2 - x_1)^2}{u_1^2 + u_2^2} , $$
vì $w_1 w_2/(w_1 + w_2) = 1/(1/w_1 + 1/w_2)$. (b) Với $n = 2$, $R_\mathrm{B} = \sqrt{\chi^2/1}$, và theo (a) đó là $\lvert d \rvert/u(d) = \lvert \zeta \rvert$ với các kết quả độc lập. (c) Trung bình có trọng số của con lắc và quả bóng có $R_\mathrm{B} = 3{,}39$, và $\zeta$ khi coi là độc lập bằng $-3{,}39$ (@sec:cmb-free-fall-lab).
:::

::: answer exr:cmb-resistors
(a) $\qty{99.870}{\Omega}$, $u = \qty{0.025}{\Omega}$, $\chi^2 = 22{,}3$, $R_\mathrm{B} = 2{,}36$. (b) $-1{,}00$, $0{,}37$, $-0{,}25$, $4{,}40$, $-1{,}34$. (c) $\qty{99.843}{\Omega}$, $u = \qty{0.025}{\Omega}$, $\chi^2 = 1{,}90$, $R_\mathrm{B} = 0{,}69$. (d) Không.
:::

::: solution exr:cmb-resistors
(a) Các trọng số theo $\Omega^{-2}$ là 400, 156,25, 625, 100 và 277,78, nên $W = 1559{,}03$. Trung bình có trọng số là $\qty{99.870}{\Omega}$ với $u = 1/\sqrt{1559{,}03} = \qty{0.025}{\Omega}$. Khi đó $\chi^2 = 22{,}3$, và $R_\mathrm{B} = \sqrt{22{,}3/4} = 2{,}36$, cao hơn hẳn 1,54. (b) Giá trị thứ tư cao hơn giá trị trung bình 4,40 lần $u$ của nó; các giá trị khác nằm trong khoảng 1,34. (c) Cách nối hai dây cộng thêm điện trở của dây đo, nên giá trị thứ tư trở thành $100{,}31 - 0{,}42 = \qty{99.89}{\Omega}$. Các trọng số không đổi, nên $u = \qty{0.025}{\Omega}$, giá trị trung bình là $\qty{99.843}{\Omega}$, $\chi^2 = 1{,}90$ và $R_\mathrm{B} = 0{,}69$. (d) Không. Trước khi biết nguyên nhân, giá trị thứ tư có thể là giá trị đúng. Dây đo là một nguyên nhân mà bạn có thể gọi tên và đo được mà không cần nhìn vào giá trị, nên phép hiệu chính là có cơ sở (@sec:cmb-consistency).
:::

::: hint exr:cmb-least-squares
Cho $\mathrm{d}S/\mathrm{d}c = -2\sum_i w_i (x_i - c)$ bằng không. Với phần thứ hai, viết $x_i - c = (x_i - \bar{x}_\mathrm{w}) - (c - \bar{x}_\mathrm{w})$, khai triển bình phương, và dùng $\sum_i w_i (x_i - \bar{x}_\mathrm{w}) = 0$. Đáp số của phần cuối là cách $\bar{x}_\mathrm{w}$ một khoảng $u(\bar{x}_\mathrm{w})$ về mỗi phía.
:::

::: hint exr:cmb-expected-chi2
Dùng đồng nhất thức của @exr:cmb-least-squares với $c = \mu$: $\chi^2 = \sum_i w_i (x_i - \mu)^2 - W(\bar{x}_\mathrm{w} - \mu)^2$. Tổng thứ nhất có kì vọng $n$, và số hạng cuối có kì vọng $W u^2(\bar{x}_\mathrm{w}) = 1$.
:::

## Các kết quả tương quan

::: answer exr:cmb-corr-derive
(a) $a(u_1^2 + u_2^2 - 2u_{12}) = u_2^2 - u_{12}$. (b) Tử số $u_2^2 - r u_1 u_2$ âm. (c) Mô hình khẳng định rằng hai sai số tỉ lệ chính xác với nhau.
:::

::: solution exr:cmb-corr-derive
(a) Độ dốc là $2a u_1^2 - 2(1 - a)u_2^2 + 2(1 - 2a)u_{12}$. Cho nó bằng không ta được $a(u_1^2 + u_2^2 - 2u_{12}) = u_2^2 - u_{12}$, trọng số của @eq:cmb-corr-mean. Thay $a$ và $1 - a = (u_1^2 - u_{12})/(u_1^2 + u_2^2 - 2u_{12})$ trở lại $u^2(\bar{x})$; các số hạng gom lại thành $(u_1^2 u_2^2 - u_{12}^2)/(u_1^2 + u_2^2 - 2u_{12})$. (b) Mẫu số là $u^2(d) > 0$. Với $u_{12} = r u_1 u_2$, tử số là $u_2(u_2 - r u_1)$, âm khi $r > u_2/u_1$. (c) Với $u_{12} = u_1 u_2$ tử số của $u^2(\bar{x})$ bằng không, còn mẫu số là $(u_1 - u_2)^2 > 0$. Mô hình khẳng định rằng sai số của $x_1$ luôn bằng $u_1/u_2$ lần sai số của $x_2$, nên khoảng cách giữa hai giá trị xác định chính xác sai số. Kết quả thực luôn có một phần độc lập, và một thay đổi nhỏ của $r$ gần 1 làm giá trị trung bình dịch chuyển xa, nên kết quả không tốt hơn giá trị của $r$.
:::

::: answer exr:cmb-tree
(a) $\qty{0.010683}{m^2}$, $\qty{0.015896}{m^2}$, $\qty{0.012952}{m^2}$. (b) Các trọng số 0,334, 0,617, 0,049; $\qty{16.651}{m}$ với $u = \qty{0.130}{m}$. (c) $\qty{16.632}{m}$ với $u = \qty{0.101}{m}$. (d) 1,16 và 1,30.
:::

::: solution exr:cmb-tree
(a) Điểm không có $u = 0{,}3^\circ/\sqrt{3} = \qty{0.0030230}{rad}$. Mỗi hiệp phương sai bằng $0{,}02^2 + c_i c_j \times 0{,}0030230^2$: với 8 m và 15 m, $0{,}0004 + 37{,}271 \times 30{,}190 \times 9{,}1385 \times 10^{-6} = \qty{0.010683}{m^2}$; với 8 m và 40 m, $\qty{0.015896}{m^2}$; với 15 m và 40 m, $\qty{0.012952}{m^2}$. Các hệ số tương quan là 0,44, 0,35 và 0,34. (b) Nghịch đảo $\mathsf{V}$, cộng các hàng của nó, rồi chia cho tổng mọi phần tử: các trọng số là 0,334, 0,617 và 0,049. Giá trị trung bình là $\qty{16.651}{m}$, và $u = \qty{0.130}{m}$. (c) Với các trọng số $1/u^2$ và không có hiệp phương sai, giá trị trung bình là $\qty{16.632}{m}$ với $u = \qty{0.101}{m}$. (d) Giá trị trung bình có hiệp phương sai cách 16,50 m một khoảng 1,16 lần $u$ của nó, và giá trị kia 1,30 lần. Các hiệp phương sai làm $u$ tăng 28 phần trăm: điểm không dùng chung có mặt trong mọi chiều cao, và ba lần ngắm không trung bình hóa nó đi được. Giá trị $u$ bằng 0,130 m chỉ thấp hơn chút ít so với 0,143 m của chiều cao đơn lẻ tốt nhất.
:::

## G, h và bài thí nghiệm

::: answer exr:cmb-g-subset
(a) $6{,}674267$ với $u = 0{,}000039$, $\chi^2 = 88{,}7$, $R_\mathrm{B} = 2{,}61$. (b) Cân xoắn: $6{,}674355$, $R_\mathrm{B} = 3{,}59$. Các phương pháp khác: $6{,}673921$, $R_\mathrm{B} = 3{,}64$. $\zeta = 3{,}80$.
:::

::: solution exr:cmb-g-subset
(a) Lập ma trận của mười bốn giá trị cùng ba tương quan, cả ba vẫn còn, và áp dụng quy tắc ma trận của @sec:cmb-correlated. Theo đơn vị $10^{-11}\ \mathrm{m^3\,kg^{-1}\,s^{-2}}$, giá trị trung bình là 6,674267 với $u = 0{,}000039$, và $\chi^2 = 88{,}7$ với 13 bậc tự do, nên $R_\mathrm{B} = 2{,}61$, gấp đôi giới hạn 1,31. (b) Mười hai cân xoắn cho $6{,}674355$ với $u = 0{,}000041$ và $R_\mathrm{B} = 3{,}59$. Bốn giá trị còn lại cho $6{,}673921$ với $u = 0{,}000107$ và $R_\mathrm{B} = 3{,}64$. Hai nhóm không có cặp tương quan nào chung, nên $u(d) = 0{,}000114$ và $\zeta = 3{,}80$. (c) Không có giá trị hay cặp giá trị đơn lẻ nào gây ra độ phân tán, và cũng không có phương pháp đơn lẻ nào. Các giá trị trong mỗi loại thí nghiệm bất đồng với nhau mạnh như cả tập, và các loại cũng bất đồng với nhau. Nhiều thí nghiệm hẳn có những sai số mà bảng tổng hợp độ bất định của chúng không bao gồm.
:::

::: answer exr:cmb-planck-ccm
(a) Sáu giá trị bằng hoặc dưới $5 \times 10^{-8}$, gồm hai cân Kibble và bốn quả cầu; bốn giá trị bằng hoặc dưới $2 \times 10^{-8}$. Có. (b) 1,92. (c) Mọi trọng số thay đổi theo cùng một hệ số.
:::

::: solution exr:cmb-planck-ccm
(a) Bằng hoặc dưới $5 \times 10^{-8}$: NRC-17 và NIST-17 trong số các cân Kibble, và cả bốn quả cầu. Bằng hoặc dưới $2 \times 10^{-8}$: NRC-17, NIST-17, IAC-15 và IAC-17. Như vậy có ít nhất ba kết quả từ cả hai phương pháp đạt cận thứ nhất, và bốn kết quả đạt cận thứ hai; các điều kiện chỉ yêu cầu một (@sec:cmb-planck). (b) Việc mở rộng chia mọi phần dư cho 1,7: $3{,}26/1{,}7 = 1{,}92$, nay không quá 2. (c) Mọi trọng số đều chia cho $1{,}7^2$, và giá trị trung bình chỉ phụ thuộc vào tỉ số giữa các trọng số.
:::

::: answer exr:cmb-lab-result
(a) $\qty{0.45138}{s}$ với $u = \qty{0.63944}{ms}$. (b) $\qty{9.8160}{m/s^2}$ với $u = \qty{0.0304}{m/s^2}$. (c) $\zeta = 0{,}21$: tương thích. (d) $\qty{9.8107}{m/s^2}$ với $u = \qty{0.0163}{m/s^2}$, $R_\mathrm{B} = 0{,}21$.
:::

::: solution exr:cmb-lab-result
(a) $t = 0{,}4543 - 0{,}00291545 = \qty{0.45138455}{s}$. Coi độ trễ có phân bố chữ nhật thì $u = 0{,}3/\sqrt{3} = \qty{0.173205}{ms}$, nên $u(t) = \sqrt{0{,}61554^2 + 0{,}173205^2} = \qty{0.63944}{ms}$. (b) $g = 2 \times 1{,}000/0{,}45138455^2 = \qty{9.816047}{m/s^2}$. Các hệ số độ nhạy là $2/t^2 = \qty{9.81605}{s^{-2}}$ và $-4H/t^3 = \qty{-43.4931}{m/s^3}$, nên các thành phần là $\qty{0.012352}{m/s^2}$ từ $H$ và $\qty{0.027811}{m/s^2}$ từ $t$, và $u(g) = \qty{0.030431}{m/s^2}$. (c) $d = 9{,}816047 - 9{,}808494 = \qty{0.007553}{m/s^2}$, và $u(d) = \sqrt{0{,}030431^2 + 0{,}019301^2} = \qty{0.036036}{m/s^2}$, nên $\zeta = 0{,}21$. (d) Các trọng số là $1/0{,}019301^2 = 2684$ và $1/0{,}030431^2 = 1080$, nên giá trị trung bình là $\qty{9.8107}{m/s^2}$ với $u = \qty{0.0163}{m/s^2}$, và $R_\mathrm{B} = \lvert \zeta \rvert = 0{,}21$ (@exr:cmb-birge-two). Quả bóng đã hiệu chính góp 29 phần trăm trọng số. Chương 12 thực hiện đầy đủ phép hiệu chính này.
:::

::: answer exr:cmb-lab-own
Số liệu của chính bạn. Khi điện thoại ở giữa độ cao, hai độ trễ triệt tiêu nhau, và $g$ sẽ tăng khoảng 1,3 phần trăm với quãng rơi 1 m.
:::

::: solution exr:cmb-lab-own
(a) Làm theo @sec:cmb-free-fall-lab, và hãy dự kiến rằng điện thoại đặt trên bàn cho $g$ thấp đi khoảng $2\Delta t/t$, với $\Delta t$ là thời gian âm thanh đi từ sàn lên. (b) Ở giữa độ cao, tiếng gõ và tiếng chạm sàn đều cách điện thoại khoảng 0,5 m, nên cả hai âm thanh đến trễ khoảng 1,5 ms. Hai độ trễ triệt tiêu trong hiệu của hai thời điểm. Phép kiểm tra giờ đây sẽ đạt nếu phần còn lại của bảng tổng hợp độ bất định là đúng. (c) Các điều kiện là ba điều kiện của @sec:cmb-weighted-mean: cùng một đại lượng đo, ở đây là $g$ tại một nơi; sai số độc lập, trừ thước dây dùng chung; và độ bất định đúng, điều mà phép kiểm tra kiểm chứng.
:::
