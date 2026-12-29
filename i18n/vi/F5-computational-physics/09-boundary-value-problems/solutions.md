---
title: Lời giải
source: content/F5-computational-physics/09-boundary-value-problems/solutions.md
source_hash: "81e263b8"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:bvp-ready
1. Với $p = y'$: $y' = p$ và $p' = -y$.
2. $(1{,}331 - 2 + 0{,}729)/0{,}01 = 6{,}0$, đúng bằng $f''(1) = 6$. Số hạng sai số của sai phân bậc hai chứa $f''''$, mà đạo hàm này bằng không với một đa thức bậc ba.
3. $f(1) = -1$ và $f(2) = 2$, nên $s_2 = 2 - 2 \times (2 - 1)/(2 + 1) = 4/3$.
4. $(2 - \lambda)^2 - 1 = 0$, nên $\lambda = 1$ và $\lambda = 3$.
:::

::: answer chk:bvp-shooting
1. Trọng lượng gấp đôi làm $k$ gấp đôi, nên độ võng $kL^2/8$ gấp đôi, thành 15 m. Đường dây xích cho 15,05 m.
2. Phương trình của hộp tuyến tính theo $\psi$. Một hệ số góc ban đầu khác chỉ nhân cả phát bắn với một hằng số, và để các điểm không của nó ở nguyên chỗ cũ. Phương trình của sợi cáp không tuyến tính, và hệ số góc ở đầu quyết định sợi cáp kết thúc ở đâu.
3. Lớn và dương: `Example_harmonicShoot` với $\varepsilon = 4$ kết thúc ở $+8{,}4 \times 10^4$. Năng lượng nằm giữa các mức $\varepsilon = 3$ và 5, và phát bắn cắt trục hai lần, nhiều hơn một lần so với hàm sóng của mức 3.
:::

::: answer chk:bvp-differences
1. $-(2 + q)\theta_1 + \theta_2 = -\theta_\mathrm{b}$ và $2\theta_1 - (2 + q)\theta_2 = 0$. Phương trình thứ hai cho $\theta_1 = (2 + q)\theta_2/2$. Khi đó $\theta_2 = 2\theta_\mathrm{b}/((2 + q)^2 - 2)$ và $\theta_1 = (2 + q)\theta_\mathrm{b}/((2 + q)^2 - 2)$. Khi $q \to 0$ cả hai tiến tới $\theta_\mathrm{b}$, đúng như với một thanh không mất nhiệt.
2. Số khoảng gấp bốn lần chia một sai số cỡ $h^2$ cho 16: $6{,}0 \times 10^{-7}$ K.
3. Điều kiện ở đầu mút cho $\theta_{n+1} = \theta_{n-1}$. Đưa nó vào hàng cuối sẽ loại bỏ điểm ảo, và chỉ còn lại $\theta_1$ đến $\theta_n$.
:::

::: answer chk:bvp-eigen
1. $h = 1/5$, nên $\lambda_1^{(h)} = 100\sin^2(\pi/10) = 9{,}549$, so với $\pi^2 = 9{,}870$: thấp hơn 3,2 phần trăm.
2. Các phần tử trụ là $-0{,}5$, rồi $-0{,}5 - 1/(-0{,}5) = 1{,}5$, rồi $-0{,}5 - 1/1{,}5 = -1{,}17$. Có hai phần tử âm, và hai giá trị riêng, 0,59 và 2, nằm dưới 2,5.
3. Nó nằm trên miệng giếng, nên một electron có năng lượng ấy không bị giếng giữ lại. Vectơ riêng là một sóng dừng giữa hai đầu lưới ở $\pm 10$ nm, nơi chương trình đặt $\psi = 0$. Nó dịch chuyển khi hai đầu lưới dịch chuyển, như @exr:bvp-well-walls cho thấy.
:::

::: answer chk:bvp-wells
1. $0{,}049 \times 0{,}05 = 2{,}5$ meV. `Example_jump` in ra $2{,}452 \times 10^{-3}$ eV với $h = 0{,}05$ nm.
2. Với hộp, tích phân bằng $\pi^4$, nên sai số là $-\pi^4h^2/12 = -97{,}41/(12 \times 121) = -0{,}0671$. `Example_boxError` in ra $-0{,}0669$.
3. $(4 \times 0{,}999843726 - 0{,}999374609)/3 = 1{,}000000098$, cách mức đúng 1 chưa tới $10^{-7}$.
:::

::: answer chk:bvp-beam
1. Âm tỉ lệ với $1/L^2$: $80 \times (10/15)^2 = 35{,}6$ Hz.
2. Hộp là bài toán bậc hai, với một điều kiện ở điểm đầu, nên chỉ còn một hệ số góc chưa biết, và nó chỉ phóng to hay thu nhỏ phát bắn. Dầm là bài toán bậc bốn, với hai điều kiện ở chỗ kẹp, nên có hai giá trị đầu chưa biết. Tỉ số của chúng quyết định đầu tự do có thỏa mãn được cả hai điều kiện của nó hay không, và một phát bắn không thể thử mọi tỉ số. Hai phát bắn thì có thể, vì mọi phát bắn khác là một tổ hợp của chúng.
3. Ở $b = 1{,}8$, $1 + \cos b\cosh b = 1 - 0{,}2272 \times 3{,}1075 = 0{,}294$. Ở $b = 1{,}9$, nó bằng $1 - 0{,}3233 \times 3{,}4177 = -0{,}105$. Vậy $D$ đi từ $0{,}147$ tới $-0{,}052$ và đi qua không ở giữa hai giá trị ấy, tại 1,8751.
:::

## Phương pháp bắn

::: answer exr:bvp-predict-check
(a) Ba. (b) 4 lần. (c) Có: 1,000000000, 3,000000002, 5,000000007 và 7,000000018.
:::

::: solution exr:bvp-predict-check
(a) Các tỉ số của `Example_box` là 0,993, 0,973 và 0,940 cho ba mức thấp nhất, và 0,896 cho mức thứ tư, thấp hơn 10,4 phần trăm. Vậy ba mức nằm trong khoảng 10 phần trăm, tức lựa chọn thứ ba. Các mức còn lại rơi xuống ngày càng thấp, tới dưới một nửa với $k = 10$.

(b) `Example_boxError` in ra các sai số giảm từ $-6{,}69 \times 10^{-2}$ xuống $-1{,}84 \times 10^{-2}$ và $-4{,}83 \times 10^{-3}$ khi $N$ đi từ 10 lên 20 và 40. Mỗi lần bước gần như giảm một nửa, và sai số chỉ còn gần 1/4, đúng như @eq:bvp-box-error nói.

(c) Có. Các độ lệch lớn tới hàng triệu, nhưng dấu của chúng đổi ở mỗi mức, nên mỗi mức nằm trong một khoảng chứa và phương pháp chia đôi thu hẹp khoảng ấy lại. Sai số ở chín chữ số thập phân đến từ các bước Runge-Kutta, như @exr:bvp-harmonic-steps cho thấy.
:::

::: answer exr:bvp-cable-parabola
(b) $s = -kL/2 = -0{,}1$. (c) Hệ số góc thật dốc hơn 0,17 phần trăm. Bước dây cung đầu tiên lệch $4{,}9 \times 10^{-4}$, vì căn bậc hai làm độ lệch cong đi một chút.
:::

::: solution exr:bvp-cable-parabola
(a) Với 1 thay cho căn bậc hai, $y'' = k$. Hai lần lấy tích phân với $y(0) = 0$ và $y'(0) = s$ cho $y = sx + kx^2/2$, nên $m(s) = y(L) = sL + kL^2/2$, một đường thẳng theo $s$.

(b) Dây cung qua hai điểm của một đường thẳng chính là đường thẳng ấy, nên điểm không của nó là điểm không của $m$: $s = -kL/2$. Với $k = 1/1500$ trên mỗi mét và $L = 300$ m, giá trị ấy là $-0{,}1$, hệ số góc của parabol có độ võng 7,5000 m.

(c) Đường dây xích cần $-\sinh(kL/2) = -0{,}100167$, dốc hơn 0,17 phần trăm, vì $\sinh u = u + u^3/6 + \cdots$. Độ lệch đầy đủ hơi cong khỏi một đường thẳng, vì $\sqrt{1 + y'^2}$ phụ thuộc vào hệ số góc. Bước dây cung đầu tiên, $-0{,}10066$, dốc quá $4{,}9 \times 10^{-4}$, với độ lệch $-0{,}148$ m. Các bước sau làm việc trên một đoạn cong ngắn hơn nhiều, ở đó nó còn thẳng hơn nữa, và chúng hội tụ nhanh.
:::

::: answer exr:bvp-harmonic-steps
(a) 1,0000000000, 3,0000000001, 5,0000000004 và 7,0000000013: các sai số chỉ còn khoảng 1/16. (b) Vẫn chín chữ số thập phân như trước. (c) Các bước Runge-Kutta.
:::

::: solution exr:bvp-harmonic-steps
(a) Với 2400 bước, các mức là 1,0000000000, 3,0000000001, 5,0000000004 và 7,0000000013. Các sai số khoảng $2 \times 10^{-9}$, $7 \times 10^{-9}$ và $1{,}8 \times 10^{-8}$ của ba mức trên giảm xuống $1 \times 10^{-10}$, $4 \times 10^{-10}$ và $1{,}3 \times 10^{-9}$, mỗi sai số chỉ còn khoảng 1/16, đúng như bậc bốn của Runge-Kutta dự đoán khi bước giảm một nửa.

(b) Từ $-7$ đến 7 với 1400 bước, các mức là 1,0000000001, 3,0000000016, 5,0000000068 và 7,0000000182, trùng đến chín chữ số thập phân với kết quả của 1200 bước từ $-6$. Bắt đầu xa hơn không làm chúng thay đổi.

(c) Vậy các sai số đến từ các bước, không phải từ việc bắt đầu ở một khoảng cách hữu hạn. Phần đuôi mà điểm bắt đầu bỏ qua cỡ $e^{-18}$ lần đỉnh, và nó làm mức dịch đi cỡ bình phương của nó, $e^{-36} \approx 2 \times 10^{-16}$, nhỏ hơn rất nhiều so với các sai số này. Bên trong giếng, phát bắn dao động với số sóng $\sqrt{\varepsilon - x^2}$. Một mức cao hơn có số sóng lớn hơn và nhiều vòng dao động hơn trên mỗi bước, và sai số của mỗi bước tăng theo một lũy thừa cao của tích số sóng với $h$.
:::

::: answer exr:bvp-half-well
(a) 1,000000000 và 5,000000007. (b) 3,000000002 và 7,000000018. (c) Vẫn các mức ấy, với một nửa số bước cho mỗi phát bắn.
:::

::: solution exr:bvp-half-well
(a) Với $\psi(0) = 1$ và $\psi'(0) = 0$, phát bắn là chẵn, và `Levels` tìm được các mức chẵn 1,000000000 và 5,000000007. Giữa hai mức ấy $\psi(6)$ lại cỡ hàng triệu, $-1{,}7 \times 10^6$ tại $\varepsilon = 2$.

(b) Với $\psi(0) = 0$ và $\psi'(0) = 1$, phát bắn là lẻ, và `Levels` tìm được 3,000000002 và 7,000000018.

(c) Gộp lại, hai danh sách là các mức của `Example_harmonicShoot`, trùng từng chữ số. Mỗi phát bắn giờ chỉ cần 600 bước thay cho 1200, nên công giảm một nửa, và mỗi danh sách chỉ có một mức trong hai mức liền nhau, nên hai mức kề nhau không bao giờ chung một khoảng chứa. Cái giá phải trả là bạn phải biết tính đối xứng. Một giếng nghiêng, như giếng của LED, không có tính đối xứng nào.
:::

## Sai phân hữu hạn

::: answer exr:bvp-fin-heat
(b) Một phía: 0,272778, 0,288408 và 0,296242 W. Hình thang: 0,304194, 0,304116 và 0,304096 W. (c) Ước lượng một phía có sai số cỡ $h$, tổng hình thang có sai số cỡ $h^2$.
:::

::: solution exr:bvp-fin-heat
(a) Nhiệt đi qua chân thanh là $-kA\,\theta'(0)$. Từ @eq:bvp-fin-exact, $\theta'(x) = -\theta_\mathrm{b}\,\mu\sinh\mu(L - x)/\cosh\mu L$, nên $\theta'(0) = -\theta_\mathrm{b}\,\mu\tanh\mu L$. Với $A = \pi D^2/4 = 1{,}963 \times 10^{-5}$ m$^2$, $kA = 3{,}927 \times 10^{-3}$ W m/K. Với $\mu = 6{,}3246$ trên mỗi mét và $\tanh 0{,}3162 = 0{,}3061$, nhiệt là 0,304090 W.

(b) Với $n = 5$, 10 và 20, sai phân một phía cho 0,272778, 0,288408 và 0,296242 W. Tổng hình thang của $\alpha P\theta$, với $P = \pi D$, cho 0,304194, 0,304116 và 0,304096 W.

(c) Các sai số của sai phân một phía là 0,0313, 0,0157 và 0,0078 W: mỗi lần gấp đôi $n$ chúng giảm một nửa, nên chúng cỡ $h$. Các sai số của tổng hình thang là $1{,}0 \times 10^{-4}$, $2{,}6 \times 10^{-5}$ và $6 \times 10^{-6}$ W, mỗi lần chỉ còn 1/4: cỡ $h^2$. Các giá trị trên lưới chính xác đến cỡ $h^2$, nhưng một sai phân một phía của chúng thì không. Một sai phân trung tâm với một điểm ảo ở chân thanh cho đúng các số của tổng hình thang.
:::

::: answer exr:bvp-fin-tip
(a) 37,988150 K. (c) 37,988823 K với $n = 5$, với các sai số bị chia cho 4 sau mỗi lần gấp đôi. Đầu mút lạnh hơn một đầu mút cách nhiệt 0,092 K.
:::

::: solution exr:bvp-fin-tip
(a) Thử $\theta = \theta_\mathrm{b}\,[\cosh\mu(L - x) + \beta\sinh\mu(L - x)]/[\cosh\mu L + \beta\sinh\mu L]$. Nó là nghiệm của @eq:bvp-fin và có $\theta(0) = \theta_\mathrm{b}$. Ở đầu mút $\theta(L) = \theta_\mathrm{b}/[\cosh\mu L + \beta\sinh\mu L]$ và $\theta'(L) = -\mu\beta\,\theta(L)$. Điều kiện $-k\theta'(L) = \alpha\theta(L)$ được thỏa mãn với $\beta = \alpha/k\mu = 0{,}0079$. Với $\cosh 0{,}3162 = 1{,}0504$ và $\sinh 0{,}3162 = 0{,}3215$, đầu mút ở 37,988150 K.

(b) Sai phân trung tâm biến điều kiện thành $-k(\theta_{n+1} - \theta_{n-1})/2h = \alpha\theta_n$, nên $\theta_{n+1} = \theta_{n-1} - 2h(\alpha/k)\,\theta_n$. Đưa nó vào @eq:bvp-fin-row tại $i = n$: $2\theta_{n-1} - (2 + \mu^2h^2 + 2h\alpha/k)\,\theta_n = 0$.

(c) Chỉ phần tử đường chéo cuối cùng của `Fin` thay đổi. Đầu mút có nhiệt độ 37,988823, 37,988318, 37,988192 và 37,988161 K với $n = 5$, 10, 20 và 40. Các sai số $6{,}73 \times 10^{-4}$, $1{,}68 \times 10^{-4}$, $4{,}21 \times 10^{-5}$ và $1{,}05 \times 10^{-5}$ K, mỗi lần chỉ còn 1/4: vẫn cỡ $h^2$, vì hàng mới cũng là một sai phân trung tâm. Đầu mút lạnh hơn đầu mút cách nhiệt 0,092 K, điều đó cho thấy đầu mút cách nhiệt là một mô hình khá tốt cho thanh này.
:::

::: answer exr:bvp-fin-march
(c) $+1{,}54 \times 10^{-4}$, $1{,}54 \times 10^{-6}$, $1{,}54 \times 10^{-8}$, $1{,}54 \times 10^{-10}$, $4{,}8 \times 10^{-13}$ và $-3{,}4 \times 10^{-12}$ K với $n = 10$ đến $10^6$.
:::

::: solution exr:bvp-fin-march
(a) Hàng @eq:bvp-fin-row là $(\theta_{i+1} - \theta_i) - (\theta_i - \theta_{i-1}) = \mu^2h^2\,\theta_i$, tức là $\delta_{i+1} - \delta_i = \mu^2h^2\,\theta_i$. Ở đầu mút, điểm ảo cho $\delta_{n+1} = \theta_{n-1} - \theta_n = -\delta_n$, nên $-2\delta_n = \mu^2h^2\,\theta_n$.

(b) Bắt đầu với $\theta_n = 1$ và $\delta_n = -\mu^2h^2/2$. Với $i$ chạy từ $n$ xuống 1, đặt $\theta_{i-1} = \theta_i - \delta_i$ rồi $\delta_{i-1} = \delta_i - \mu^2h^2\,\theta_{i-1}$. Cuối cùng nhân với $\theta_\mathrm{b}/\theta_0$.

(c) Các sai số của đầu mút là $+1{,}54 \times 10^{-4}$, $1{,}54 \times 10^{-6}$, $1{,}54 \times 10^{-8}$ và $1{,}54 \times 10^{-10}$ K với $n = 10$ đến $10^4$, theo đúng quy luật $h^2$. Với $10^5$ và $10^6$ chúng là $4{,}8 \times 10^{-13}$ và $-3{,}4 \times 10^{-12}$ K, ở mức sai số làm tròn, trong khi `Fin` cho $-1{,}0 \times 10^{-7}$ và $1{,}5 \times 10^{-3}$ K. Số nhỏ $\mu^2h^2$ không bao giờ được cộng vào 2. Nó nhân với $\theta_i$ và được cộng vào $\delta_i$, bản thân $\delta_i$ cũng nhỏ, nên nó giữ được các chữ số của mình.

(d) Các nghiệm của @eq:bvp-fin là $\cosh\mu x$ và $\sinh\mu x$. Trên chiều dài thanh chúng tăng nhiều nhất $e^{\mu L} = 1{,}37$ lần, nên không nghiệm nào có thể lấn át nghiệm kia, theo cả hai chiều. Trong giếng điều hoà, nghiệm tăng nhanh đã tăng lên một thừa số gần $e^{18}$ từ điểm quay lui đến $x = 6$.
:::

::: hint exr:bvp-fin-march
Viết hàng dưới dạng hiệu của hai hiệu kề nhau. Với (d), so sánh mức tăng có thể có của $\cosh\mu x$ và $\sinh\mu x$ trên chiều dài thanh với mức mà nghiệm tăng nhanh của giếng điều hoà đã đạt được sau điểm quay lui.
:::

## Giá trị riêng

::: answer exr:bvp-count-hand
(a) 3. (b) 1: chỉ có 0,59. (c) Các khoảng chứa $[0, 2]$, $[0, 1]$ và $[0{,}5; 1]$.
:::

::: solution exr:bvp-count-hand
(a) Tại $x = 3{,}5$ các phần tử trụ là $-1{,}5$, rồi $-1{,}5 - 1/(-1{,}5) = -0{,}833$, rồi $-1{,}5 - 1/(-0{,}833) = -0{,}3$. Cả ba đều âm, và cả ba giá trị riêng đều nằm dưới 3,5.

(b) Phần tử trụ đầu tiên $q_1 = 0$ trở thành $10^{-300}$. Khi đó $q_2 = 0 - 1/10^{-300} = -10^{300}$, và $q_3 = 0 - 1/(-10^{300}) = 10^{-300}$. Có một phần tử trụ âm. Số đếm là số đếm của một điểm hơi thấp hơn 2: nó đếm 0,59, và không đếm chính giá trị riêng 2.

(c) Đếm tại điểm giữa của $[0, 4]$, $x = 2$: số đếm là 1, lớn hơn 0, nên giá trị riêng thấp nhất nằm trong $[0, 2]$. Tại $x = 1$ các phần tử trụ là 1, rồi 0, trở thành $10^{-300}$, rồi $-10^{300}$: số đếm 1, nên ta có $[0, 1]$. Tại $x = 0{,}5$ các phần tử trụ là 1,5, 0,833 và 0,3: số đếm 0, nên ta có $[0{,}5; 1]$, khoảng chứa $2 - \sqrt 2 = 0{,}586$.
:::

::: answer exr:bvp-points-per-wave
(b) 18,1 bước trên một bước sóng cho 1 phần trăm, 57,4 bước cho 0,1 phần trăm. (c) Chỉ mức thấp nhất. (d) Tới mức 110.
:::

::: solution exr:bvp-points-per-wave
(a) Từ @eq:bvp-box-exact, $\lambda_k^{(h)}/(k\pi)^2 = (4/h^2)\sin^2(k\pi h/2)/(k\pi)^2 = (\sin z/z)^2$ với $z = k\pi h/2$. Với $p = 2/(kh)$, $z = \pi/p$.

(b) Với $z$ nhỏ, $(\sin z/z)^2 \approx 1 - z^2/3$. Tỉ số 0,99 cần $z = 0{,}1736$, nên $p = 18{,}1$. Tỉ số 0,999 cần $z = 0{,}0548$, nên $p = 57{,}4$.

(c) Với $h = 1/11$, $p = 22/k$, chỉ đạt ít nhất 18,1 khi $k = 1$. Thật vậy, `Example_box` cho tỉ số 0,993 với mức thấp nhất và 0,973 với mức kế tiếp.

(d) Với $h = 1/1001$, $p = 2002/k \ge 18{,}1$ khi $k \le 110$. Một lưới 1000 điểm cho khoảng một phần mười số giá trị riêng của nó chính xác đến 1 phần trăm.
:::

::: answer exr:bvp-well-walls
(a) $-0{,}4063$, $-0{,}0954$ và 0,0105 eV. (b) Hai mức liên kết giữ nguyên; mức thứ ba giảm từ 0,0250 eV. (c) Ước lượng là 0,0111 eV.
:::

::: solution exr:bvp-well-walls
(a) Với hai đầu ở $\pm 15$ nm và 5999 điểm, $h$ vẫn là 0,005 nm, và ba giá trị riêng thấp nhất là $-0{,}4063$, $-0{,}0954$ và 0,0105 eV.

(b) Các mức liên kết giống nhau đến bốn chữ số thập phân. Hàm sóng của chúng đã tắt hẳn từ lâu trước khi tới hai đầu. Với độ dài tắt dần nhiều nhất 1,5 nm, chúng được nhân với một thừa số gần $e^{-8{,}5/1{,}5} = 0{,}003$ trên 8,5 nm từ giếng đến hai đầu cũ, và dời hai đầu ra xa hơn không làm thay đổi điều gì thấy được. Giá trị riêng thứ ba giảm từ 0,0250 xuống 0,0105 eV.

(c) Một mức của hộp tỉ lệ nghịch với bình phương độ rộng. Độ rộng tăng từ 20 lên 30 nm, nên ước lượng là $0{,}0250 \times (20/30)^2 = 0{,}0111$ eV, gần với 0,0105 eV tìm được. Ước lượng bỏ qua giếng và điện trường, là những thứ chiếm phần còn lại. Một giá trị riêng dịch chuyển theo hai đầu lưới thuộc về lưới, không thuộc về vật lí.
:::

::: answer exr:bvp-red-shift
(a) 2,755 eV. (b) 452,8 nm: dịch về phía đỏ 2,8 nm. (c) Nó cộng thêm vào.
:::

::: solution exr:bvp-red-shift
(a) $E = hc/\lambda = 1239{,}84/450 = 2{,}755$ eV.

(b) $2{,}7552 - 0{,}0168 = 2{,}7384$ eV, và $\lambda = 1239{,}84/2{,}7384 = 452{,}8$ nm, dài hơn 2,8 nm. Quy tắc cho một thay đổi nhỏ, $\Delta\lambda = \lambda^2\,\Delta E/hc$, cho 2,7 nm.

(c) Điện trường đẩy electron về phía thấp của giếng và đẩy lỗ trống về phía bên kia. Mỗi mức dịch về phía mép của dải năng lượng của nó, nên cả hai độ dịch đều làm giảm năng lượng của photon, và độ dịch về phía đỏ của ánh sáng lớn hơn độ dịch của riêng electron. Một điện áp ngược đặt lên điốt chống lại điện trường của lớp và làm ánh sáng dịch ngược về phía xanh, và từ độ dịch ấy nhóm của Takeuchi tìm ra điện trường [@takeuchi1998].
:::

## Các giếng

::: answer exr:bvp-jump-width
(a) Giếng trên lưới rộng khoảng $w - h$. (b) 0,25 và 0,68 meV, so với 0,2 và 0,7 meV. (c) $-0{,}389829$ và $-0{,}105450$ eV; các sai số bằng 1/730 và 1/840 sai số khi $V = 0$.
:::

::: solution exr:bvp-jump-width
(a) Mỗi điểm của lưới đại diện cho một đoạn dài $h$ của đường thẳng quanh nó. Với $V = 0$ tại hai điểm trên thành giếng, các điểm thấy $-v_0$ chạy từ $-1{,}5 + h$ đến $1{,}5 - h$. Các đoạn của chúng phủ $w - h$, nên lưới giải một giếng hẹp hơn khoảng $h$.

(b) Một giếng hẹp hơn $h$ nâng các mức lên $h\,\lvert \mathrm{d}E/\mathrm{d}w \rvert$. Với $h = 0{,}005$ nm, lượng này là $0{,}049 \times 0{,}005 = 0{,}25$ meV với mức dưới và $0{,}135 \times 0{,}005 = 0{,}68$ meV với mức trên. Lưới của @sec:bvp-eigen cho các mức cao hơn điều kiện khớp $2{,}5 \times 10^{-4}$ và $6{,}8 \times 10^{-4}$ eV, làm tròn đến bốn chữ số thập phân là 0,2 và 0,7 meV. Vậy giếng hẹp hơn giải thích toàn bộ sai số.

(c) Với $-0{,}25$ eV tại các điểm trên thành giếng, lưới cho $-0{,}3898289$ và $-0{,}1054502$ eV, so với $-0{,}3898293$ và $-0{,}1054510$ eV từ điều kiện khớp. Các sai số là $3{,}4 \times 10^{-7}$ và $8{,}0 \times 10^{-7}$ eV, chỉ bằng 1/730 và 1/840 sai số khi $V = 0$. `Example_jump` in ra $2{,}110 \times 10^{-6}$ eV cho giá trị trung bình ở $h = 0{,}0125$ nm. Chia tỉ lệ theo $(0{,}005/0{,}0125)^2 = 0{,}16$, nó cho $3{,}38 \times 10^{-7}$ eV, đúng như tìm được: sai số với giá trị trung bình có cỡ $h^2$.
:::

::: answer exr:bvp-harmonic-p4
(b) Ở $h = 0{,}1$: $-6{,}254 \times 10^{-4}$, $-3{,}129 \times 10^{-3}$, $-8{,}139 \times 10^{-3}$ và $-1{,}566 \times 10^{-2}$, so với $-6{,}250 \times 10^{-4}$, $-3{,}125 \times 10^{-3}$, $-8{,}125 \times 10^{-3}$ và $-1{,}5625 \times 10^{-2}$. (c) $h \le 5{,}7 \times 10^{-4}$.
:::

::: solution exr:bvp-harmonic-p4
(a) Với $N = \sqrt 2\,\pi^{-1/4}$, $\psi_1' = N(1 - x^2)e^{-x^2/2}$ và $\psi_1'' = N(x^3 - 3x)e^{-x^2/2}$. Khi đó
$$ \int\psi_1''^2\,\mathrm{d}x = N^2\int(x^6 - 6x^4 + 9x^2)\,e^{-x^2}\mathrm{d}x = \frac{2}{\sqrt\pi}\,\sqrt\pi\left(\frac{15}{8} - 6 \cdot \frac34 + 9 \cdot \frac12\right) = \frac{15}{4} , $$
và @eq:bvp-level-error cho $-(h^2/12)(15/4) = -5h^2/16$. Với một mức bất kì, $\psi_n'' = (x^2 - \varepsilon_n)\psi_n$ và tích phân bằng $\langle x^4 \rangle - 2\varepsilon_n\langle x^2 \rangle + \varepsilon_n^2$. Với $\langle x^2 \rangle = \varepsilon_n/2$ và $\langle x^4 \rangle = \tfrac34(2n^2 + 2n + 1)$, nó bằng $\tfrac34(2n^2 + 2n + 1)$, từ đó cho sai số $-(h^2/16)(2n^2 + 2n + 1)$.

(b) Các sai số là

| $n$ | $h = 0{,}1$ | $h = 0{,}05$ | $-(h^2/16)(2n^2 + 2n + 1)$ ở $h = 0{,}1$ |
| --- | --- | --- | --- |
| 0 | $-6{,}254 \times 10^{-4}$ | $-1{,}563 \times 10^{-4}$ | $-6{,}250 \times 10^{-4}$ |
| 1 | $-3{,}129 \times 10^{-3}$ | $-7{,}815 \times 10^{-4}$ | $-3{,}125 \times 10^{-3}$ |
| 2 | $-8{,}139 \times 10^{-3}$ | $-2{,}032 \times 10^{-3}$ | $-8{,}125 \times 10^{-3}$ |
| 3 | $-1{,}566 \times 10^{-2}$ | $-3{,}909 \times 10^{-3}$ | $-1{,}5625 \times 10^{-2}$ |

Công thức đúng trong phạm vi 0,3 phần trăm ở $h = 0{,}1$, và mỗi sai số chỉ còn gần 1/4 khi bước giảm một nửa. Các mức cao hơn sai nhiều hơn, vì hàm sóng của chúng uốn gắt hơn.

(c) Một sai số dưới $5 \times 10^{-7}$ với mức 3 đòi $25h^2/16 \le 5 \times 10^{-7}$, nên $h \le 5{,}7 \times 10^{-4}$, khoảng 21000 điểm trên $[-6, 6]$.
:::

::: answer exr:bvp-quartic-scale
(b) 0,1201 và 0,4302 eV. (c) 1,5619, so với 1,5662.
:::

::: solution exr:bvp-quartic-scale
(a) Với $x = su$, $\mathrm{d}^2/\mathrm{d}x^2 = s^{-2}\,\mathrm{d}^2/\mathrm{d}u^2$, và phương trình trở thành $-s^{-2}\psi_{uu} + \lambda s^4u^4\psi = \varepsilon\psi$. Nhân với $s^2$: $-\psi_{uu} + \lambda s^6u^4\psi = \varepsilon s^2\psi$. Với $s^6 = 1/\lambda$, đây là giếng với $\lambda = 1$ và năng lượng $\varepsilon s^2$, nên $\varepsilon s^2 = \varepsilon_n$ và $\varepsilon = \lambda^{1/3}\varepsilon_n$.

(b) Chia $-c\psi'' + ax^4\psi = E\psi$ cho $c$. Đó là giếng của (a) với $\lambda = a/c$ và $\varepsilon = E/c$, nên $E = c\,(a/c)^{1/3}\varepsilon_n = c^{2/3}a^{1/3}\varepsilon_n$. Với $c = 0{,}0381$ eV nm$^2$ và $a = 1$ eV/nm$^4$, $c^{2/3}a^{1/3} = 0{,}11323$ eV, và hai mức thấp nhất là $0{,}11323 \times 1{,}06036 = 0{,}1201$ eV và $0{,}11323 \times 3{,}79967 = 0{,}4302$ eV.

(c) $11{,}644746/7{,}455698 = 1{,}5619$, và $(3{,}5/2{,}5)^{4/3} = 1{,}5662$. Chúng chênh nhau 0,3 phần trăm ngay ở $n = 2$ và 3, và quy tắc trở nên chính xác khi $n$ tăng.
:::

::: answer exr:bvp-spurious-airy
(a) $-0{,}8610$ và $-0{,}6073$ eV, đúng như lưới cho. (b) $-1{,}4610$, $-1{,}2073$, $-0{,}9996$ và $-0{,}8160$ eV, ở $\langle z \rangle = -13{,}1$, $-11{,}7$, $-10{,}6$ và $-9{,}5$ nm. Công thức cho hai giá trị đầu, và với các không điểm tiếp theo của hàm Airy thì cho cả hai giá trị còn lại.
:::

::: solution exr:bvp-spurious-airy
(a) $(cF^2)^{1/3} = (0{,}2117 \times 0{,}0144)^{1/3} = 0{,}144998$ eV và $Fz_0 = -1{,}2$ eV. Khi đó $E_1 = -1{,}2 + 2{,}33811 \times 0{,}144998 = -0{,}8610$ eV và $E_2 = -1{,}2 + 4{,}08795 \times 0{,}144998 = -0{,}6073$ eV, hai giá trị riêng thấp nhất của `Example_spurious` đến bốn chữ số thập phân.

(b) Với đầu lưới ở $-15$ nm, lưới từ $-15$ đến 10 nm có 4999 điểm. Bốn giá trị riêng thấp nhất là $-1{,}4610$, $-1{,}2073$, $-0{,}9996$ và $-0{,}8160$ eV, với $\langle z \rangle$ ở $-13{,}1$, $-11{,}7$, $-10{,}6$ và $-9{,}5$ nm. Cả bốn nằm trong góc ở đầu mới. Công thức với $Fz_0 = -1{,}8$ eV cho $-1{,}4610$ và $-1{,}2073$ eV, và với các không điểm tiếp theo, $a_3 = 5{,}52056$ và $a_4 = 6{,}78671$, nó cho $-0{,}9996$ và $-0{,}8160$ eV. Đầu lưới hạ xuống 0,6 eV, và mọi trạng thái trong góc cũng vậy. Electron trong giếng bây giờ là giá trị riêng thứ bảy, ở $-0{,}4278$ eV và $\langle z \rangle = -1{,}0$ nm.

(c) Một trạng thái trong góc tắt dần bên ngoài điểm quay lui của nó, nơi $Fz = E$, trên quãng $(c/F)^{1/3} = 1{,}2$ nm, và nhanh hơn hàm mũ. Với trạng thái thấp nhất của (a), điểm quay lui ở $-7{,}2$ nm, cách giếng 5,7 nm, gần năm lần quãng tắt dần, và đáy giếng, không bao giờ thấp hơn $-0{,}68$ eV, nằm trên $E_1$ ở mọi nơi. Trạng thái chỉ cảm thấy giếng qua một cái đuôi nhỏ hơn $10^{-3}$ giá trị lớn nhất của nó, và mức của nó dịch ít hơn chữ số thập phân thứ tư. Công thức mô tả cái tam giác mà lưới đã tạo ra, và lưới giải đúng cái tam giác ấy. Lỗi nằm ở bài toán mà nó được giao.
:::

::: hint exr:bvp-spurious-airy
Với (b), chỉ đổi đầu bên trái và số điểm trong `Example_spurious`. Với (c), so sánh quãng $(c/F)^{1/3}$ mà trên đó một trạng thái trong góc tắt dần với khoảng cách từ điểm quay lui của nó tới giếng.
:::

## Dầm và thước

::: answer exr:bvp-beam-roots
(c) $\epsilon = 7{,}76 \times 10^{-4}$ với $k = 3$ và $-3{,}355 \times 10^{-5}$ với $k = 4$, so với $7{,}758 \times 10^{-4}$ và $-3{,}355 \times 10^{-5}$.
:::

::: solution exr:bvp-beam-roots
(a) Với $u = (\cosh bx - \cos bx)/2b^2$, các đạo hàm là $u' = (\sinh bx + \sin bx)/2b$, $u'' = (\cosh bx + \cos bx)/2$, $u''' = b(\sinh bx - \sin bx)/2$ và $u'''' = b^4u$. Tại $x = 0$, chúng cho $u = u' = u''' = 0$ và $u'' = 1$, giá trị đầu thứ nhất của `BeamEnd`. Cũng vậy, $v = (\sinh bx - \sin bx)/2b^3$ có $v = v' = v'' = 0$ và $v''' = 1$ tại chỗ kẹp. Tại $x = 1$:
$$ D = u''v''' - u'''v'' = \frac{(\cosh b + \cos b)^2}{4} - \frac{\sinh^2 b - \sin^2 b}{4} = \frac{2 + 2\cos b\cosh b}{4} , $$
vì $\cosh^2 b - \sinh^2 b = 1$ và $\cos^2 b + \sin^2 b = 1$. Đây là @eq:bvp-beam-exact.

(b) $D = 0$ nghĩa là $\cos b = -1/\cosh b$, và với $b$ lớn, $1/\cosh b \approx 2e^{-b}$. Đặt $b = b_0 + \epsilon$ với $b_0 = (k - \tfrac12)\pi$. Vì $\cos b_0 = 0$ và $\sin b_0 = (-1)^{k+1}$, $\cos b \approx -(-1)^{k+1}\epsilon$. Cho nó bằng $-2e^{-b_0}$, và bỏ $\epsilon$ trong số mũ, ta được $\epsilon \approx 2(-1)^{k+1}e^{-b_0}$.

(c) Với $k = 3$, $b_0 = 7{,}853982$ và $\epsilon \approx 2e^{-7{,}853982} = 7{,}76 \times 10^{-4}$. Nghiệm là $7{,}8547574$, cao hơn $b_0$ một lượng $7{,}758 \times 10^{-4}$. Với $k = 4$, $\epsilon \approx -2e^{-10{,}995574} = -3{,}355 \times 10^{-5}$, và nghiệm $10{,}9955407$ nằm dưới $b_0$ một lượng $3{,}355 \times 10^{-5}$. Với $k = 2$, quy tắc cho $-0{,}0180$ so với $-0{,}0183$, và với $k = 1$ nó cho 0,42 so với 0,30, quá xa vùng $b$ lớn. Trên hai mode đầu tiên, các nghiệm bằng $(k - \tfrac12)\pi$ đến số chữ số mà một cây thước cần.
:::

::: answer exr:bvp-tuning-fork
(a) 9,6 cm. (b) Gần $6{,}27 \times 440 = 2760$ Hz. (c) Gấp $\sqrt 2$ lần, 13,6 cm.
:::

::: solution exr:bvp-tuning-fork
(a) Từ @eq:bvp-beam-f, $fL^2 = K = (b_1^2/2\pi)\,t\sqrt{E/12\rho}$. Với $b_1^2 = 3{,}5160$, $t = 0{,}005$ m và $\sqrt{200 \times 10^9/(12 \times 7850)} = 1457$ m/s, $K = 0{,}5596 \times 0{,}005 \times 1457 = 4{,}077$ Hz m$^2$. Khi đó $L = \sqrt{K/f} = \sqrt{4{,}077/440} = 0{,}0963$ m, tức 9,6 cm.

(b) Mode thứ hai của một dầm bị kẹp có $f_2/f_1 = (b_2/b_1)^2 = 6{,}267$, nên tiếng keng ở gần 2760 Hz. Nó không phải là một họa âm của 440 Hz, vì thế nó nghe như tiếng keng, và nó tắt nhanh hơn nhiều so với âm thứ nhất.

(c) Âm tỉ lệ với $1/L^2$, nên một nốt thấp hơn cần một nhánh dài hơn. Tần số giảm một nửa cần chiều dài gấp $\sqrt 2$ lần, 13,6 cm. Một nhánh mỏng hơn cũng làm được điều đó, vì $f$ tỉ lệ với $t$.
:::

::: answer exr:bvp-ruler-origin
(a) $K = 7113$ Hz cm$^2$, với các phần dư $-6{,}5$, $-4{,}3$, $-3{,}8$, $-2{,}7$, $+1{,}6$, $+1{,}5$, $+0{,}7$ và $+2{,}4$ phần trăm. (b) 17,8 Hz khi không có $\delta$, 18,7 Hz khi có. (c) Thấp đi 4,3 phần trăm ở 20 cm, so với 15,5 phần trăm ở 5 cm.
:::

::: solution exr:bvp-ruler-origin
(a) Đường thẳng qua gốc toạ độ có hệ số góc $\sum L_i y_i/\sum L_i^2$, với $y_i = 1/\sqrt{f_i}$, và $K = 7113$ Hz cm$^2$. Các phần dư của nó, đo so với $K/L^2$, là

| $L$ (cm) | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| phần dư (phần trăm) | $-6{,}5$ | $-4{,}3$ | $-3{,}8$ | $-2{,}7$ | $+1{,}6$ | $+1{,}5$ | $+0{,}7$ | $+2{,}4$ |

Các đoạn ngắn phát âm thấp hơn phép khớp này nói, còn các đoạn dài thì cao hơn, một xu hướng chạy từ đầu này sang đầu kia. Các phần dư do nhiễu sẽ đổi dấu một cách ngẫu nhiên. Một xu hướng cho biết mô hình sai, ở đây là nó bỏ qua độ lệch kẹp. Phép khớp có $\delta$ để lại các phần dư $+0{,}6$, $+0{,}3$, $-1{,}2$, $-1{,}5$, $+1{,}6$, $+0{,}6$, $-0{,}9$ và $+0{,}1$ phần trăm, không có xu hướng nào.

(b) Không có $\delta$, $7113/20^2 = 17{,}8$ Hz. Có $\delta$, $7820/20{,}44^2 = 18{,}7$ Hz.

(c) Độ lệch kẹp nhân âm với $(L/(L + \delta))^2$. Ở 20 cm, thừa số này là $(20/20{,}44)^2 = 0{,}957$, thấp đi 4,3 phần trăm. Ở 5 cm, nó là $(5/5{,}44)^2 = 0{,}845$, thấp đi 15,5 phần trăm. Độ lệch kẹp có tác dụng qua $\delta/L$, nên một cây thước dài che giấu nó, còn một cây thước ngắn để lộ nó. Vì thế các chiều dài ngắn quyết định phép khớp đối với $\delta$.
:::
