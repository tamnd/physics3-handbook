---
title: Lời giải
source: content/F5-computational-physics/02-numbers-in-a-computer/solutions.md
source_hash: "ead755fa"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:flt-ready
1. Sai số làm tròn trải đều trên $\pm 0{,}005$ s, nên độ bất định chuẩn của nó là $\qty{0.01}{s}/\sqrt{12} = \qty{0.00289}{s}$.
2. $\sigma \sqrt{n}$, vì phương sai của các sai số độc lập cộng lại.
3. $13 = 1101_2$ và $0{,}375 = 1/4 + 1/8 = 0{,}011_2$.
4. Mười sáu: $2^{53} = 9\,007\,199\,254\,740\,992$.
:::

::: answer chk:flt-integers
1. $200 = 128 + 64 + 8 = 11001000_2$. Nó vừa với `uint8` và mọi kiểu không dấu lớn hơn. Một `int8` đọc mẫu này thành $200 - 256 = -56$, vì bit đầu của nó là 1.
2. Sau $2^{31} - 1 = 2\,147\,483\,647$ mẫu, mất 2 147 483,647 s, tức 24,86 ngày.
3. Phép đổi bỏ phần lẻ, nên 32767,9 thành 32767, vừa với kiểu. Số 32768 không vừa, và mọi số từ 32768 trở lên cũng thế, nên phép kiểm tra từ chối `x >= 32768`.
:::

::: answer chk:flt-floats
1. $-2{,}5 = -1{,}25 \times 2^{1}$. Vậy $s = 1$, $e = 1023 + 1 = 1024$, và phần phân số là $0{,}25 \times 2^{52}$, viết trong hệ mười sáu là $\mathtt{4000000000000}$.
2. @eq:flt-gap cho $1{,}11 \times 10^{-13} < \operatorname{gap} \le 2{,}22 \times 10^{-13}$. Lũy thừa của 2 ở dưới $10^{3}$ là $2^{9} = 512$, nên khoảng cách là $2^{9 - 52} = 2^{-43} = 1{,}1369 \times 10^{-13}$, gần đầu dưới.
3. Có: $0{,}625 = 1/2 + 1/8 = 0{,}101_2$. Không: $0{,}7 = 7/10$ có thừa số 5 ở mẫu số, nên các chữ số nhị phân của nó không bao giờ dừng.
:::

::: answer chk:flt-roundoff
1. $\lvert \delta \rvert \le \tfrac12\epsilon_\mathrm{m} = 1{,}11 \times 10^{-16}$. Tích gần 21, nên sai số của nó không quá $21 \times 1{,}11 \times 10^{-16} = 2{,}33 \times 10^{-15}$, lớn hơn $10^{-15}$.
2. Với $\hat S_k \approx k$, cận là $\tfrac12\epsilon_\mathrm{m} \sum_{k=2}^{10^4} k = 5{,}55 \times 10^{-9}$, tức $6 \times 10^{-9}$ với một chữ số. Ước lượng là $\epsilon_\mathrm{m} (\sum k^2/12)^{1/2} = 3{,}70 \times 10^{-11}$, nhỏ hơn khoảng 150 lần.
3. Tổng mà một số hạng gặp có độ lớn cỡ các số hạng chưa được cộng, gần $1/k$. Khi đó số hạng $1/k^2$ bằng $1/k$ lần tổng, ít nhất $10^{-6}$ với $k \le 10^6$. Nửa khoảng cách tương đối của `float32` là $2^{-24} = 6{,}0 \times 10^{-8}$, nên không số hạng nào bị làm tròn mất.
:::

::: answer chk:flt-cancellation
1. Khoảng sáu. Số điều kiện vào khoảng $2 \times 10^{10}$, nên sai số của hiệu có thể lên tới $2 \times 10^{10} \times 10^{-16} = 2 \times 10^{-6}$ giá trị của nó.
2. Chỉ $x = 10^{-3}$. Tại đó @eq:flt-cos-error cho $\epsilon_\mathrm{m}/(2x^2) = 1{,}1 \times 10^{-10}$, nên khoảng mười chữ số là đúng. Tại $x = 10^{-7}$ nó cho $1{,}1 \times 10^{-2}$, tức hai chữ số.
3. $q = (10^6 + \sqrt{10^{12} - 4})/2$ bằng $10^6$ tới rất nhiều chữ số, nên nghiệm nhỏ là $1/q = 1{,}00 \times 10^{-6}$.
4. Một sai số tương đối chung $\delta$ đi vào @eq:flt-diff dưới dạng $x\delta - y\delta = (x - y)\delta$, nên sai số tương đối của hiệu đúng bằng $\delta$. Chỉ phần khác nhau của các sai số mới bị nhân với $\kappa$.
:::

::: answer chk:flt-units
1. Đơn vị là $\sqrt{0{,}25/9{,}80665}\ \mathrm{s} = 0{,}15967$ s, bằng một nửa đơn vị của thanh dài 1 m. Chu kì là $2\pi \times 0{,}15967 = 1{,}0032$ s.
2. $1000\,\tau = 2{,}151 \times 10^{-9}$ s, khoảng 2 ns.
3. Không. Trong đơn vị đó, hai số hạng trở thành 1 và $1/(1 + h/R)$. Chúng vẫn gần nhau như trước, và $\kappa = 2R/h$ không đổi. Chỉ dạng không có phép trừ mới giúp được.
:::

## Số nguyên và số dấu phẩy động

::: answer exr:flt-predict-check
(a) 0,9999999999999999, không phải 1. (b) Khoảng $10^{-8}$, như bước ngẫu nhiên của @eq:flt-walk cho. (c) Từ số nhỏ nhất trở lên.
:::

::: solution exr:flt-predict-check
(a) Không phải 1, mà là 0,9999999999999999, số dấu phẩy động ngay dưới 1, thiếu $2^{-53} = 1{,}11 \times 10^{-16}$. (b) Gần $10^{-8}$: lần chạy của @sec:flt-roundoff lệch $-1{,}148 \times 10^{-8}$, và bước ngẫu nhiên của @eq:flt-walk cho $1{,}247 \times 10^{-8}$. Cận, $1{,}894 \times 10^{-5}$, là trường hợp xấu nhất, khoảng 1650 lần sai số tìm được. (c) Từ số nhỏ nhất trở lên. Cộng từ $k = 1$ bằng `float32`, tổng ngừng thay đổi tại $k = 4097$, và chỉ bốn chữ số đầu của nó đúng tại $N = 10^6$.
:::

::: answer exr:flt-clocks
(a) 49,71 ngày. (b) Ngày 7 tháng 2 năm 2106. (c) 327,67 m/s, nên tốc độ âm thanh không vừa.
:::

::: solution exr:flt-clocks
(a) $2^{32}$ ms $= 4\,294\,967{,}296$ s $= 49{,}71$ ngày. (b) $2^{32}$ s sau đầu năm 1970, tức ngày 7 tháng 2 năm 2106. (c) 32767 cm/s, tức 327,67 m/s. Tốc độ âm thanh không vừa, nên một chương trình lưu nó cần một phép kiểm tra khoảng giá trị như `ToInt16`, hoặc một kiểu lớn hơn.
:::

::: answer exr:flt-fields
1: dấu 0, $e = 1023$, phần phân số 0. $-0{,}75$: dấu 1, $e = 1022$, phần phân số $\mathtt{8000000000000}$. $10^{8}$: dấu 0, $e = 1049$, phần phân số $\mathtt{7d78400000000}$.
:::

::: solution exr:flt-fields
$1 = 1{,}0 \times 2^{0}$: dấu 0, $e = 1023$, phần phân số 0. $-0{,}75 = -1{,}5 \times 2^{-1}$: dấu 1, $e = 1022$, phần phân số $0{,}5 \times 2^{52} = \mathtt{8000000000000}$. $10^{8} = 1{,}4901161193847656 \times 2^{26}$: dấu 0, $e = 1049$. Trong hệ nhị phân, $10^{8} = 101\,1111\,0101\,1110\,0001\,0000\,0000_2$, gồm 27 chữ số; 26 chữ số sau số 1 đứng đầu mở đầu phần phân số, là $\mathtt{7d78400000000}$. Mỗi số là một số nguyên có ít chữ số nhị phân nhân một lũy thừa của 2. Vì thế phần còn lại của 52 bit là các chữ số không.
:::

::: answer exr:flt-third
(a) $e = 1021$ và phần phân số $\mathtt{5555555555555}$, làm tròn xuống. (b) Sai số tương đối là $-2^{-54} = -\epsilon_\mathrm{m}/4$. (c) Tích chính xác $1 - 2^{-54}$ rơi vào trường hợp cách đều, và được làm tròn về 1.
:::

::: solution exr:flt-third
(a) $1/3 = \tfrac43 \times 2^{-2}$, nên $e = 1021$. Trong hệ nhị phân, $4/3 = 1{,}0101\dots_2$, và 52 bit của phần phân số là $0101\dots01 = \mathtt{5555555555555}$. Các bit tiếp theo là $0101\dots$, nhỏ hơn nửa đơn vị, nên số được làm tròn xuống. (b) Phần phân số là $(2^{52} - 1)/3$, nên số đó là $(2^{52} + (2^{52} - 1)/3)/2^{54} = (2^{54} - 1)/(3 \times 2^{54}) = \tfrac13 (1 - 2^{-54})$. Sai số của nó là $-1{,}850 \times 10^{-17}$, sai số tương đối $-2^{-54} = -\epsilon_\mathrm{m}/4$. (c) Tích chính xác là $1 - 2^{-54}$. Nó nằm chính giữa số dấu phẩy động ngay dưới 1, $1 - 2^{-53}$, và 1. Khi cách đều, ta chọn số lân cận có bit cuối bằng 0, tức là 1, vì $1 - 2^{-53}$ có phần phân số toàn chữ số một. Đáp số đúng là nhờ trường hợp cách đều, không phải vì sai số tự triệt tiêu.
:::

::: answer exr:flt-physics-gaps
(a) $9{,}31 \times 10^{-10}$ m, $3{,}05 \times 10^{-5}$ m và 64 s. (b) 0,5 m; 16 384 m và $3{,}4 \times 10^{10}$ s. (c) Không: gần 1 au, một `float32` chỉ giữ các vị trí cách nhau 16 km.
:::

::: solution exr:flt-physics-gaps
(a) Các lũy thừa của 2 ở dưới ba số đó là $2^{22}$, $2^{37}$ và $2^{58}$. Vậy các khoảng cách là $2^{-30} = 9{,}31 \times 10^{-10}$ m, $2^{-15} = 3{,}05 \times 10^{-5}$ m và $2^{6} = 64$ s. (b) Với `float32`, chúng là $2^{-1} = 0{,}5$ m, $2^{14} = 16\,384$ m và $2^{35} = 3{,}4 \times 10^{10}$ s. (c) Không. Gần 1 au, một `float32` chỉ giữ được các vị trí cách nhau 16 km, nên một vị trí bị làm tròn tới 8 km. Một `float64` giữ nó tới 15 µm.
:::

## Sai số làm tròn

::: answer exr:flt-kahan-toy
(a) 1000. (b) 1001. (c) Tổng chính xác 1001,2 làm tròn thành 1001, đúng kết quả của tổng Kahan.
:::

::: solution exr:flt-kahan-toy
(a) $1000 + 0{,}4 = 1000{,}4$ được làm tròn về 1000 ở mỗi bước, nên tổng thường cho 1000. (b) Số hạng đầu cho $s = 1000$ và $c = 0$. Số hạng thứ hai: $y = 0{,}4$, $t = 1000$, $c = (1000 - 1000) - 0{,}4 = -0{,}4$, $s = 1000$. Số hạng thứ ba: $y = 0{,}4 + 0{,}4 = 0{,}8$, $t = 1000{,}8 \to 1001$, $c = (1001 - 1000) - 0{,}8 = 0{,}2$, $s = 1001$. Số hạng thứ tư: $y = 0{,}4 - 0{,}2 = 0{,}2$, $t = 1001{,}2 \to 1001$, $c = -0{,}2$, $s = 1001$. Kết quả là 1001. (c) Tổng chính xác 1001,2 làm tròn thành 1001. Vậy tổng Kahan là kết quả tốt nhất mà 4 chữ số cho phép, còn tổng thường lệch 1,2.
:::

::: answer exr:flt-harmonic
(a) Giữa $2^{3}$ và $2^{4}$; từ $k = 2^{21} = 2\,097\,152$ trở đi. (b) Tại $k = 2\,097\,152$, ở giá trị 15,403683, cao hơn $\ln k + 0{,}5772 = 15{,}133$ một lượng 0,27. (c) Gần $k = 2^{48} = 2{,}8 \times 10^{14}$, sau khoảng 3,3 ngày.
:::

::: solution exr:flt-harmonic
(a) Gần $k = 2 \times 10^{6}$, tổng vào khoảng $\ln(2 \times 10^{6}) + 0{,}5772 = 15{,}1$, nằm giữa $2^{3}$ và $2^{4}$. Khoảng cách ở đó là $2^{3 - 23} = 2^{-20}$, và $1/k < 2^{-21}$ khi $k > 2^{21} = 2\,097\,152$. (b) Tổng dừng tại $k = 2^{21} = 2\,097\,152$, ở giá trị 15,403683. Số hạng $2^{-21}$ đúng bằng nửa khoảng cách, và khi cách đều ta chọn số lân cận chẵn, ở đây chính là tổng. Tổng chính xác là $\ln 2^{21} + 0{,}5772 = 15{,}133$, nên tổng dấu phẩy động cao hơn 0,27. Các số hạng từ $k = 2^{20}$ đến $2^{21}$ nằm giữa nửa khoảng cách và một khoảng cách. Mỗi số hạng đó cộng thêm cả một khoảng cách, nhiều hơn độ lớn của nó. (c) Với `float64`, tổng gần $k = 2^{48}$ là $\ln 2^{48} + 0{,}5772 = 33{,}85$, nằm giữa $2^{5}$ và $2^{6}$, nơi nửa khoảng cách là $2^{5 - 53} = 2^{-48}$. Vậy nó dừng gần $k = 2^{48} = 2{,}8 \times 10^{14}$, sau khoảng 3,3 ngày.
:::

::: answer exr:flt-walk-ratio
(a) $\epsilon_\mathrm{m} n^2 \bar x/4$. (b) $\epsilon_\mathrm{m} \bar x\, n^{3/2}/6$. (c) Tỉ số là $\tfrac32 \sqrt{n}$, bằng 1500 với $n = 10^6$, so với 1519 trong lần chạy của @sec:flt-roundoff.
:::

::: solution exr:flt-walk-ratio
(a) $\hat S_k \approx k \bar x$, nên cận là $\tfrac12\epsilon_\mathrm{m} \bar x \sum_{k=2}^{n} k \approx \tfrac12\epsilon_\mathrm{m} \bar x\, n^2/2 = \epsilon_\mathrm{m} n^2 \bar x/4$. (b) $\sum_{k=2}^{n} (\epsilon_\mathrm{m} k \bar x)^2/12 \approx \epsilon_\mathrm{m}^2 \bar x^2 n^3/36$, có căn bậc hai là $\epsilon_\mathrm{m} \bar x\, n^{3/2}/6$. (c) Tỉ số là $\tfrac32 \sqrt{n}$. Cả cận lẫn ước lượng đều tỉ lệ với các khoảng cách, nên một thừa số chung của các khoảng cách bị triệt tiêu. Với $n = 10^6$, tỉ số là 1500. Lần chạy của @sec:flt-roundoff cho $1{,}894 \times 10^{-5}/1{,}247 \times 10^{-8} = 1519$; ở đó các khoảng cách là lũy thừa của 2, không tỉ lệ đúng với $\hat S_k$.
:::

## Sự triệt tiêu và đơn vị rút gọn

::: answer exr:flt-expm1
(a) `math.Exp(x) - 1` lệch $-9{,}70 \times 10^{-12}$, $8{,}27 \times 10^{-8}$ và $8{,}89 \times 10^{-5}$ giá trị của nó; `math.Expm1` đúng tới mọi chữ số được in. (b) Cận là $\epsilon_\mathrm{m}/(2x)$: $1{,}1 \times 10^{-11}$, $1{,}1 \times 10^{-6}$ và $1{,}1 \times 10^{-4}$. (c) $x = 1{,}600 \times 10^{-10}$, và cận là $6{,}9 \times 10^{-7}$.
:::

::: solution exr:flt-expm1
(a) Với `math.Exp(x) - 1`, chương trình in ra $1{,}0000050000069649 \times 10^{-5}$, $1{,}000000082740371 \times 10^{-10}$ và $1{,}000088900582341 \times 10^{-12}$. Chuỗi cho $1{,}0000050000166667 \times 10^{-5}$, $1{,}00000000005 \times 10^{-10}$ và $1{,}0000000000005 \times 10^{-12}$. Vậy các sai số tương đối là $-9{,}70 \times 10^{-12}$, $8{,}27 \times 10^{-8}$ và $8{,}89 \times 10^{-5}$. `math.Expm1` trả về giá trị của chuỗi, khớp tới mọi chữ số được in.

(b) Lấy $\hat x = e^x(1 + \delta)$ và $\hat y = 1$, là số chính xác. Một giá trị $e^x$ ngay trên 1, được làm tròn đúng, có $\lvert e^x \delta \rvert \le \tfrac12\epsilon_\mathrm{m}$, tức nửa khoảng cách ở trên 1. Phép trừ 1 là chính xác, theo bổ đề Sterbenz. Khi đó @eq:flt-diff cho sai số tương đối $e^x\delta/(e^x - 1)$, không quá $\tfrac12\epsilon_\mathrm{m}/x$ khi $x$ nhỏ. Với ba giá trị, cận là $1{,}1 \times 10^{-11}$, $1{,}1 \times 10^{-6}$ và $1{,}1 \times 10^{-4}$, và mỗi sai số tìm được đều nằm trong cận của nó.

(c) $k_\mathrm{B}T = 1{,}380649 \times 10^{-23} \times 300 = 4{,}141947 \times 10^{-21}$ J và $h\nu = 6{,}62607015 \times 10^{-31}$ J, nên $x = 1{,}5997 \times 10^{-10}$. Sai số tương đối của $e^x - 1$ tính bằng `math.Exp` có thể lên tới $\tfrac12\epsilon_\mathrm{m}/x = 6{,}9 \times 10^{-7}$. Công suất tiếng ồn thừa hưởng sai số đó, nên chỉ khoảng sáu chữ số là đáng tin. Với `math.Expm1`, kết quả khớp với $k_\mathrm{B}T(1 - x/2) = 4{,}141947 \times 10^{-21}$ W/Hz tới mọi chữ số.
:::

::: answer exr:flt-variance
(a) $-512$ Hz², điều không thể có với một phương sai. (b) $0{,}0233334$ Hz². (c) $\sum x_k^2 = 8{,}67 \times 10^{18}$, nơi khoảng cách là 1024, lớn hơn rất nhiều so với giá trị thật $\sum (x_k - \bar x)^2 = 0{,}047$. (d) $0{,}0233334$ Hz²; phép dịch không làm đổi phương sai, và phép trừ $x_1$ là chính xác.
:::

::: solution exr:flt-variance
(a) Tổng các bình phương là $8{,}670000002380001 \times 10^{18}$, còn $(\sum x_k)^2/3$ là $8{,}670000002380002 \times 10^{18}$. Chúng khác nhau đúng một khoảng cách, $-1024$, và $s^2 = -1024/2 = -512$ Hz².

(b) Trung bình là $1\,700\,000\,000{,}2333336$ Hz. Bình phương các độ lệch cộng lại được 0,0466667, và $s^2 = 0{,}02333336$ Hz². Đây là phương sai chính xác của ba số đã lưu, tới mười chữ số. Nó khác phương sai của các số thập phân, 0,02333333 Hz². Lí do là khi được lưu, mỗi số đọc đã bị làm tròn tới một bội của khoảng cách $2^{-22} = 2{,}4 \times 10^{-7}$ Hz gần $1{,}7 \times 10^9$.

(c) Giữa $2^{62}$ và $2^{63}$, khoảng cách của `float64` là $2^{10} = 1024$. Mỗi số hạng lớn trong hai số hạng được làm tròn tới một bội của nó. Vì thế hiệu của chúng là một bội của 1024, trong khi hiệu thật là 0,047. Theo @eq:flt-kappa, $\kappa = 2 \times 8{,}67 \times 10^{18}/0{,}047 = 3{,}7 \times 10^{20}$, và không chữ số nào còn đúng.

(d) Các giá trị sau khi dịch là 0; 0,1000001 và 0,3000002. Mỗi phép trừ $x_1$ là chính xác, theo bổ đề Sterbenz. Phương sai của $x_k - c$ bằng phương sai của $x_k$ với mọi hằng số $c$. Bây giờ các tổng đều nhỏ, nên công thức một lượt gần như không mất gì và lại cho $0{,}02333336$ Hz². Bất kì giá trị nào gần số liệu cũng dùng được để dịch.
:::

::: answer exr:flt-reduced-oscillator
(a) Xem lời giải. (b) Một, là $\zeta$. (c) Đơn vị là 0,063246 s và $\zeta = 0{,}047434$; 100 đơn vị kéo dài 6,3246 s.
:::

::: solution exr:flt-reduced-oscillator
(a) Đặt $x = x_0 \tilde x$ và $t = \tilde t\sqrt{m/k}$. Mỗi đạo hàm theo $t$ bằng $\sqrt{k/m}$ nhân với đạo hàm theo $\tilde t$. Vậy $\dot x = x_0\sqrt{k/m}\,\tilde x'$ và $\ddot x = x_0 (k/m)\, \tilde x''$. Phương trình trở thành $k x_0 \tilde x'' + b x_0 \sqrt{k/m}\, \tilde x' + k x_0 \tilde x = 0$. Chia cho $k x_0$ ta được $\tilde x'' + (b/\sqrt{mk})\, \tilde x' + \tilde x = 0$, đúng dạng đã nêu với $2\zeta = b/\sqrt{mk}$. Tại $t = 0$, $x = x_0$, nên $\tilde x(0) = 1$.

(b) Với $\tilde x(0) = 1$ và $\tilde x'(0) = 0$, chỉ còn lại $\zeta$. Một họ đường cong, mỗi đường ứng với một giá trị $\zeta$, mô tả được mọi lò xo có cản.

(c) $\sqrt{m/k} = \sqrt{0{,}2/50}$ s $= 0{,}063246$ s, và $\zeta = 0{,}3/(2\sqrt{0{,}2 \times 50}) = 0{,}3/6{,}3246 = 0{,}047434$. Một lần chạy dài 100 đơn vị kéo dài $100 \times 0{,}063246 = 6{,}3246$ s, khoảng 16 chu kì.
:::

::: answer exr:flt-argon-state
(a) $T^* = 0{,}7275$. (b) $n = 2{,}1036 \times 10^{28}$ m⁻³ và $\rho^* = 0{,}8268$. (c) $1{,}065\,\sigma$, nhỏ hơn một chút so với $2^{1/6} = 1{,}122$.
:::

::: solution exr:flt-argon-state
(a) $T^* = 87{,}3/120 = 0{,}7275$.

(b) Khối lượng của một nguyên tử là $39{,}948 \times 1{,}66053906660 \times 10^{-27}$ kg $= 6{,}6335 \times 10^{-26}$ kg. Vậy $n = 1395{,}4/(6{,}6335 \times 10^{-26})$ m⁻³ $= 2{,}1036 \times 10^{28}$ m⁻³. Với $\sigma^3 = 3{,}9304 \times 10^{-29}$ m³, ta có $\rho^* = 0{,}8268$.

(c) $n^{-1/3} = \rho^{*-1/3}\,\sigma = 1{,}065\,\sigma$. Khoảng cách này nhỏ hơn một chút so với khoảng cách $2^{1/6}\sigma = 1{,}122\,\sigma$ của cực tiểu. Vậy mỗi nguyên tử nằm gần đáy giếng thế của các nguyên tử lân cận. Cả hai số rút gọn đều cỡ 1, như @sec:flt-units đã hứa.
:::

::: answer exr:flt-clock-fix
(a) $4{,}66 \times 10^{-11}$ s, tại nhịp 3 145 728 (87,38 giờ); bằng 0 tại 100 giờ. (b) 32 chữ số, với độ trôi 0,50 ms.
:::

::: solution exr:flt-clock-fix
(a) `float64(n)` là chính xác, còn số 0,1 đã lưu lớn hơn giá trị thật $5{,}55 \times 10^{-17}$ lần giá trị của nó. Vậy tích chính xác của hai số lớn hơn thời gian thật nhiều nhất $360000 \times 5{,}55 \times 10^{-17} = 2{,}0 \times 10^{-11}$ s. Việc làm tròn tích thêm nhiều nhất nửa khoảng cách. Trên $2^{18}$ s, khoảng cách là $2^{-34} = 5{,}82 \times 10^{-11}$ s, nên nửa khoảng cách là $2{,}91 \times 10^{-11}$ s. Tổng của hai phần, $4{,}9 \times 10^{-11}$ s, là cận của sai số. Chương trình tìm được sai số lớn nhất $4{,}66 \times 10^{-11}$ s tại nhịp $3 \times 2^{20} = 3\,145\,728$, sau 87,38 giờ. Tại 100 giờ, tích được làm tròn đúng thành 360000. Sai số không tăng theo số đếm, vì chỉ có một lần làm tròn chứ không phải mỗi nhịp một lần.

(b) Độ trôi sau 100 giờ là $3{,}6 \times 10^6\, e$, nên phần bị bỏ phải thỏa $e < 2{,}78 \times 10^{-10}$. `ChoppedTenth` cho $e = 3{,}73 \times 10^{-10}$ với 29, 30 và 31 chữ số, mỗi trường hợp ứng với độ trôi 1,34 ms. Số dư của $2^n$ khi chia cho 10 lần lượt là 2, 4, 8 và 6, nên $e = (2^n \bmod 10)/(10 \times 2^n)$ giảm không đều. Với 32 chữ số, $e = 1{,}40 \times 10^{-10}$, và độ trôi là 0,50 ms.
:::
