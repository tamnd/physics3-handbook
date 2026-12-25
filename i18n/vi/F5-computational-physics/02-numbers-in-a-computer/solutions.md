---
title: Lời giải
source: content/F5-computational-physics/02-numbers-in-a-computer/solutions.md
source_hash: "cbab082f"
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
