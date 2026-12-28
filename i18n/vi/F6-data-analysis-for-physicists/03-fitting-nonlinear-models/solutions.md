---
title: Lời giải
source: content/F6-data-analysis-for-physicists/03-fitting-nonlinear-models/solutions.md
source_hash: "9f56a863"
translator: agent:m1ch08
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:nlf-ready
1. Các trung bình là $\bar{x} = 1$ và $\bar{y} = 8/3$. Khi đó $B = 3/2 = 1.5$ và $A = 8/3 - 1.5 = 7/6 \approx 1.17$.
2. $u(\ln y) = u(y)/y = 0.02/0.05 = 0.4$.
3. $-2\ln L = \chi^2 + \text{hằng số}$, nên $\chi^2$ nhỏ nhất là hàm hợp lí lớn nhất.
4. $r = -0.01/(0.1 \times 0.2) = -0.5$.
:::

::: answer chk:nlf-models
1. Hai mô hình đầu là tuyến tính: $a + bx^2$ có các hàm 1 và $x^2$, còn $a e^{-x} + b$ có $e^{-x}$ và 1. Mô hình thứ ba, $a e^{-bx}$, thì không, vì $b$ nằm trong số mũ.
2. Logarit của một số bằng hay nhỏ hơn không thì không tồn tại.
3. Trọng số của $\ln y$ là $y^2/u^2$, nên tỉ số là $(1/0.04)^2 = 625$.
:::

::: answer chk:nlf-gauss-newton
1. Mô hình tuyến tính theo $\theta$, nên một bước rơi đúng vào đáp số bình phương tối thiểu từ bất kì điểm xuất phát nào: $\theta = \sum x_i^2 y_i / \sum x_i^4 = (1.2 + 14.4)/(1 + 16) = 15.6/17 = 0.918$.
2. Bước bị từ chối, và các tham số giữ nguyên chỗ cũ. $\lambda$ được nhân với 10, và một bước ngắn hơn được thử từ cùng điểm.
3. Gần cực tiểu, $\chi^2$ thay đổi theo bình phương của một bước. Vì vậy nó không phân biệt được hai điểm gần nhau hơn căn bậc hai của sai số làm tròn, khoảng $10^{-8}$. Các bước nhỏ hơn thế lang thang trong nhiễu làm tròn, và một phép khớp chờ tới $10^{-12}$ có thể không bao giờ dừng.
:::

::: answer chk:nlf-covariance
1. $\mathsf{H} = \tfrac{1}{2} \times 800 = 400$, nên $u(\theta) = 1/\sqrt{400} = 0.05$.
2. $u^2(a + b) = 0.01 + 0.04 + 2(-0.5)(0.1)(0.2) = 0.03$, nên $u(a + b) = 0.17$.
3. Không. $\chi^2/\nu = 1.1$, và với $\nu = 40$ nó tản mát $\sqrt{2/40} = 0.22$ quanh 1. Các độ bất định đã biết, và giá trị này phù hợp với chúng.
:::

## Những mô hình không phải đường thẳng

::: answer exr:nlf-predict-check
(a) Kém hơn: lệch xuống thấp và rộng gấp bốn. (b) Chỉ là bước cuối nhỏ hơn $10^{-8}$ của mỗi tham số. (c) Âm: một đỉnh cao hơn đi với một đỉnh hẹp hơn.
:::

::: solution exr:nlf-predict-check
(a) Trong 2000 bộ mô phỏng, đường thẳng qua $(t, \ln y)$ cho trung bình 0,776 s và độ tản mát 0,059 s. Phép khớp đường cong cho 0,8001 s và 0,0152 s. Đường thẳng lệch xuống thấp và tản mát gấp bốn lần. (b) Theo @sec:nlf-gauss-newton, hội tụ nghĩa là các bước đã trở nên nhỏ, không hơn. Từ điểm xuất phát thứ nhất của NIST, các bước của Eckerle4 không bao giờ nhỏ đi; từ những điểm xuất phát khác, một phép khớp có thể dừng ở một cực tiểu giả. (c) $r(H, \Gamma) = -0.71$. Các số đọc xác định diện tích $\tfrac{\pi}{2}H\Gamma$ tốt nhất, nên một chiều cao ra quá lớn đi với một độ rộng ra quá nhỏ.
:::

::: answer exr:nlf-linear-or-not
(a) Tuyến tính. (b) Không tuyến tính, nhưng $a = C\cos\varphi$ và $b = C\sin\varphi$ biến nó thành (a). (c) Không tuyến tính; $1/y$ tuyến tính theo $x$. (d) Không tuyến tính; $\ln y$ tuyến tính theo $\ln x$.
:::

::: solution exr:nlf-linear-or-not
(a) Nó là tổng của $a$ nhân $\sin\omega t$ và $b$ nhân $\cos\omega t$, cả hai là hàm cố định của $t$. (b) Pha $\varphi$ nằm trong hàm sin. Khai triển: $C\sin(\omega t + \varphi) = C\cos\varphi \sin\omega t + C\sin\varphi \cos\omega t$. Với $a = C\cos\varphi$ và $b = C\sin\varphi$, đây là (a), và phép đổi tham số không mất gì: phép khớp vẫn chính xác, còn $C = \sqrt{a^2 + b^2}$ và $\varphi$ suy ra từ $a$ và $b$, kèm độ bất định theo @eq:cov-law. (c) $1/y = 1/a + (b/a)x$ là một đường thẳng theo $x$, và (d) $\ln y = \ln a + b \ln x$ là một đường thẳng theo $\ln x$. Cả hai đều biến đổi $y$, nên làm méo sai số của nó, như logarit ở @sec:nlf-models. Trọng số phải theo phép biến đổi, và những số đọc gần không làm hỏng chúng.
:::

::: answer exr:nlf-weighted-log
(a) $y_i^2/u_i^2$. (b) Khoảng 643 lần. (c) Một số đọc thấp nhận trọng số quá nhỏ. Phép khớp dựa vào những số đọc ra cao, và thời gian tắt dần khớp được ra quá dài.
:::

::: solution exr:nlf-weighted-log
(a) Theo @eq:lsq-u-ln, $u(\ln y_i) = u_i/y_i$. Trọng số của F2 là nghịch đảo của phương sai, $y_i^2/u_i^2$. (b) Tỉ số là $(0.989/0.039)^2 = 643$. (c) Trọng số dùng $y_i$ thay cho giá trị thật. Một số đọc ra dưới đường cong nhận trọng số nhỏ hơn mức nó đáng có, còn một số đọc ra trên đường cong nhận trọng số lớn hơn. Ở những thời điểm muộn, đường thẳng khi đó bị kéo về phía các số đọc cao, và nó giảm quá chậm. Độ dốc $-1/\tau$ của nó có độ lớn quá nhỏ, nên $\tau$ ra quá dài. Phép khớp đường cong gán cho mỗi số đọc trọng số $1/u_i^2$, không phụ thuộc vào số đọc.
:::

::: answer exr:nlf-slices-limits
(a) và (b) suy ra từ các giới hạn của $e^{-t/\tau}$. (c) Khi bình phương tiến về một hằng số ở mỗi phía, nên nó không tăng như một parabol.
:::

::: solution exr:nlf-slices-limits
(a) Khi $\tau \to 0$, $e^{-t/\tau} \to 0$ với mọi $t > 0$, còn tại $t = 0$ nó bằng 1. Mô hình bằng $A$ ở số đọc đầu tiên và bằng không ở các số đọc khác, cho ra giới hạn ấy. (b) Khi $\tau \to \infty$, $e^{-t/\tau} \to 1$ với mọi $t$, và mô hình là đường phẳng $A$. (c) Cả hai giới hạn đều hữu hạn, nên lát cắt tiến về một hằng số ở mỗi phía: khoảng 8900 bên trái và 46 800 bên phải với sự tắt dần mô phỏng. Một đường cong chững lại không phải là parabol, và điều kiện độ dốc bằng không chứa $\tau$ trong các hàm mũ (@eq:nlf-normal). Không công thức nào giải được phương trình như vậy, và ở xa cực tiểu độ dốc gần bằng không nên nói rất ít về chỗ cực tiểu nằm.
:::

## Gauss-Newton và Levenberg-Marquardt

::: answer exr:nlf-gn-hand
(a) 0,79482 s. (b) 0,81345 s, rồi 0,81355 s; mỗi bước làm khoảng cách co lại khoảng 200 lần. (c) Nó rơi vào $-5.25$ s.
:::

::: solution exr:nlf-gn-hand
(a) Ở đây $J_i = (t_i/\tau^2) e^{-t_i/\tau}$ và $r_i = y_i - e^{-t_i/\tau}$; độ bất định chung $u$ triệt tiêu khỏi bước. Tại $\tau = 1$ s, mô hình là $(0.60653, 0.36788, 0.22313)$, nên $r = (-0.06653, -0.06788, -0.07313)$ và $J = (0.30327, 0.36788, 0.33470)$. Khi đó $\sum J_i r_i = -0.069624$ và $\sum J_i^2 = 0.339326$. Bước là $\delta = -0.069624/0.339326 = -0.20518$, và $\tau_1 = 0.79482$ s.

(b) Các bước tiếp theo cho $\tau_2 = 0.81345$ s và $\tau_3 = 0.81355$ s. Khoảng cách tới cực tiểu, 0,81355 s, lần lượt là 0,019; 0,0001 và 0,0000004. Mỗi bước làm khoảng cách co lại khoảng 200 lần, tức thêm khoảng hai chữ số. Phương pháp Newton sẽ bình phương khoảng cách ở mỗi bước. Gauss-Newton bỏ đi một phần của độ cong, nên nó làm khoảng cách co lại theo một thừa số cố định. Thừa số ấy nhỏ khi các phần dư tại cực tiểu nhỏ, như ở đây.

(c) Tại $\tau = 4$ s, mô hình gần bằng 1 ở cả ba thời điểm, và các đạo hàm nhỏ: $J = (0.02758, 0.04868, 0.06443)$. Khi đó $\sum J_i r_i = -0.06737$ và $\sum J_i^2 = 0.007281$, và bước là $-9.25$ s. Bước rơi vào $-5.25$ s, nơi mô hình tăng theo $t$. Tiếp tuyến tại 4 s gần như phẳng, nên phương pháp tin nó quá xa.
:::

::: answer exr:nlf-lm-limit
(a) $\delta = \mathsf{D}^{-1}\mathbf{g}/\lambda + O(1/\lambda^2)$. (b) Thay đổi của $\chi^2$ là $-2\,\mathbf{g}^\mathsf{T}\mathsf{D}^{-1}\mathbf{g}/\lambda + O(1/\lambda^2)$, một số âm. (c) $\delta_j \to c\,\delta_j$; với ma trận đơn vị thì điều đó không đúng.
:::

::: hint exr:nlf-lm-limit
Chia phương trình cho $\lambda$: $(\mathsf{D} + \mathsf{A}/\lambda)\delta = \mathbf{g}/\lambda$. Với (b), khai triển khi bình phương của mô hình tiếp tuyến, $\sum_i (r_i - \sum_j J_{ij}\delta_j)^2$, tới bậc hai theo $\delta$. Với (c), viết phép đổi đơn vị dưới dạng một ma trận chéo $\mathsf{C}$ có các phần tử $1/c_j$, rồi tìm xem $\mathsf{J}$, $\mathsf{A}$, $\mathsf{D}$ và $\mathbf{g}$ đổi thế nào.
:::

::: solution exr:nlf-lm-limit
(a) Chia cho $\lambda$: $(\mathsf{D} + \mathsf{A}/\lambda)\delta = \mathbf{g}/\lambda$. Với $\lambda$ lớn, số hạng $\mathsf{A}/\lambda$ nhỏ so với $\mathsf{D}$, nên $\delta = \mathsf{D}^{-1}\mathbf{g}/\lambda - \mathsf{D}^{-1}\mathsf{A}\mathsf{D}^{-1}\mathbf{g}/\lambda^2 + \dots$

(b) Gần $\theta$, $\chi^2(\theta + \delta) = \chi^2(\theta) - 2\,\mathbf{g}^\mathsf{T}\delta + \delta^\mathsf{T}\mathsf{A}\,\delta$ cộng các số hạng bậc cao hơn theo $\delta$. Thay $\delta$ từ (a) vào. Số hạng $-2\,\mathbf{g}^\mathsf{T}\delta$ bằng $-2\,\mathbf{g}^\mathsf{T}\mathsf{D}^{-1}\mathbf{g}/\lambda$ cộng bậc $1/\lambda^2$, còn số hạng $\delta^\mathsf{T}\mathsf{A}\,\delta$ có bậc $1/\lambda^2$. Các phần tử đường chéo của $\mathsf{D}$ là tổng các bình phương nên dương, do đó $\mathbf{g}^\mathsf{T}\mathsf{D}^{-1}\mathbf{g} = \sum_j g_j^2/D_{jj} > 0$ trừ khi $\mathbf{g} = 0$. Với $\lambda$ đủ lớn, số hạng đầu thắng thế, và $\chi^2$ giảm. Vì $-2\mathbf{g}$ là gradient của $\chi^2$, $\mathbf{g} = 0$ chỉ tại một điểm có gradient bằng không.

(c) Với $\theta_j' = c_j\theta_j$, đạo hàm theo $\theta_j'$ bằng đạo hàm theo $\theta_j$ chia cho $c_j$. Vậy $\mathsf{J}' = \mathsf{J}\mathsf{C}$, $\mathsf{A}' = \mathsf{C}\mathsf{A}\mathsf{C}$, $\mathsf{D}' = \mathsf{C}\mathsf{D}\mathsf{C}$ và $\mathbf{g}' = \mathsf{C}\mathbf{g}$. Phương trình mới là $\mathsf{C}(\mathsf{A} + \lambda\mathsf{D})\mathsf{C}\delta' = \mathsf{C}\mathbf{g}$, nên $\mathsf{C}\delta' = \delta$ và $\delta_j' = c_j\delta_j$. Bước đổi theo đúng cách tham số đổi, và đường đi không phụ thuộc đơn vị. Với $\lambda$ nhân ma trận đơn vị, ma trận mới là $\mathsf{C}\mathsf{A}\mathsf{C} + \lambda\,\mathsf{1}$, không bằng $\mathsf{C}(\mathsf{A} + \lambda\,\mathsf{1})\mathsf{C}$. Khi đó một phép đổi đơn vị làm đổi đường đi. Đó là lí do Marquardt nhân hệ số hãm theo đường chéo.
:::

::: answer exr:nlf-eckerle-start
(b) $b_3 \approx 451.5$, $b_2 \approx 4.16$, $b_1 \approx 1.54$. (c) $8 \times 10^{-6}$ đỉnh của nó từ điểm xuất phát thứ nhất, 0,96 từ điểm thứ hai.
:::

::: solution exr:nlf-eckerle-start
(a) Vạch giảm còn nửa đỉnh khi $(x - b_3)^2/(2b_2^2) = \ln 2$, tức tại $x = b_3 \pm b_2\sqrt{2\ln 2}$. Độ rộng toàn phần là $2\sqrt{2\ln 2}\,b_2 = 2.355\,b_2$.

(b) Tâm nằm giữa hai điểm nửa cực đại, $(446.6 + 456.4)/2 = 451.5$ nm. Độ rộng là $456.4 - 446.6 = 9.8$ nm, nên $b_2 = 9.8/2.355 = 4.16$ nm. Đỉnh của vạch là $b_1/b_2$, nên $b_1 = 0.3698 \times 4.16 = 1.54$. Cả ba đều nằm trong 2% quanh các giá trị được chứng nhận, và từ đó phép khớp hội tụ về cực tiểu được chứng nhận.

(c) Từ điểm xuất phát thứ nhất, số mũ ở 451,5 nm là $48.5^2/(2 \times 10^2) = 11.76$, và $e^{-11.76} = 7.8 \times 10^{-6}$. Từ điểm xuất phát thứ hai, nó là $1.5^2/(2 \times 5^2) = 0.045$, và $e^{-0.045} = 0.956$. Điểm xuất phát thứ nhất gần như không đặt gì vào chỗ các số đọc lớn.
:::

## Hiệp phương sai từ độ cong

::: answer exr:nlf-line-cov
(b) Ma trận nghịch đảo có $1/S_{xx}$, $1/W + \bar{x}_\mathrm{w}^2/S_{xx}$ và $-\bar{x}_\mathrm{w}/S_{xx}$. (c) Các đạo hàm bậc hai của một đường thẳng bằng không.
:::

::: solution exr:nlf-line-cov
(a) Các đạo hàm của $g$ là 1 và $x_i$, nên $J_{i1} = 1/u_i$ và $J_{i2} = x_i/u_i$. Khi đó $(\mathsf{J}^\mathsf{T}\mathsf{J})_{11} = \sum w_i = W$, $(\mathsf{J}^\mathsf{T}\mathsf{J})_{12} = \sum w_i x_i = W\bar{x}_\mathrm{w}$ và $(\mathsf{J}^\mathsf{T}\mathsf{J})_{22} = \sum w_i x_i^2$. Mọi đạo hàm bậc hai của $A + Bx$ bằng không, nên tổng thứ hai của @eq:nlf-curvature triệt tiêu.

(b) Định thức là $W\sum w_i x_i^2 - W^2\bar{x}_\mathrm{w}^2 = W S_{xx}$. Nghịch đảo của một ma trận $2 \times 2$ đổi chỗ hai phần tử đường chéo, đổi dấu hai phần tử còn lại và chia cho định thức. Vậy $u^2(B) = W/(W S_{xx}) = 1/S_{xx}$, chính là @eq:lsq-u-b. $u(A, B) = -W\bar{x}_\mathrm{w}/(W S_{xx}) = -\bar{x}_\mathrm{w}/S_{xx}$, chính là @eq:lsq-u-ab. Và $u^2(A) = (S_{xx} + W\bar{x}_\mathrm{w}^2)/(W S_{xx}) = 1/W + \bar{x}_\mathrm{w}^2/S_{xx}$, chính là @eq:lsq-u-a.

(c) Với một đường thẳng, khi bình phương là một paraboloid đúng, và tổng thứ hai của @eq:nlf-curvature bằng không. Với một sự tắt dần, tổng ấy khác không, và khi bình phương chỉ là paraboloid ở gần cực tiểu (@fig:nlf-slices).
:::

::: answer exr:nlf-hand-cov
(a) $\mathsf{J} = (20.43, 22.10, 17.93)$ theo đơn vị s$^{-1}$. (b) $u(\tau) = 0.0285$ s. (c) Không.
:::

::: solution exr:nlf-hand-cov
(a) Tại $\tau = 0.8136$ s, các đạo hàm $(t_i/\tau^2) e^{-t_i/\tau}$ là $(0.4086, 0.4420, 0.3586)$. Chia cho $u = 0.02$, chúng là $(20.43, 22.10, 17.93)$. (b) $\mathsf{J}^\mathsf{T}\mathsf{J} = \sum J_i^2 = 1227$, nên $u(\tau) = 1/\sqrt{1227} = 0.0285$ s. (c) Độ bất định của các số đọc đã biết, và $\chi^2 = 0.31$ với $\nu = 2$ không có gì bất thường: với ít bậc tự do như vậy, $\chi^2/\nu$ tản mát $\sqrt{2/2} = 1$. Đừng nhân.
:::

::: answer exr:nlf-area
(b) $6.26 \pm 0.10$ Hz. (c) $\pm 0.17$ Hz, nên tương quan làm nó co lại theo thừa số 0,58.
:::

::: solution exr:nlf-area
(a) Đặt $z = 2(f - f_0)/\Gamma$, nên $\mathrm{d}f = (\Gamma/2)\,\mathrm{d}z$. Tích phân là $H(\Gamma/2)\int_{-\infty}^{\infty} \mathrm{d}z/(1 + z^2) = H(\Gamma/2)\pi$.

(b) Diện tích là $\tfrac{\pi}{2} \times 0.99909 \times 3.99061 = 6.263$ Hz. Với một tích, các độ bất định tương đối cộng lại, kèm số hạng chéo của @eq:cov-law. Các độ bất định tương đối là $0.015944/0.99909 = 0.01596$ và $0.090075/3.99061 = 0.02257$. Tổng bình phương của chúng là $7.642 \times 10^{-4}$, và số hạng chéo là $2(-0.7056)(0.01596)(0.02257) = -5.083 \times 10^{-4}$. Vậy phương sai tương đối là $2.558 \times 10^{-4}$, độ bất định tương đối là 1,60%, và diện tích là $6.26 \pm 0.10$ Hz.

(c) Không có số hạng chéo, độ bất định tương đối là $\sqrt{7.642 \times 10^{-4}} = 2.76\%$, tức $\pm 0.17$ Hz. Tương quan làm độ bất định co lại theo thừa số $1.60/2.76 = 0.58$. Diện tích được biết tốt ngang chiều cao, và tốt hơn độ rộng.
:::

::: answer exr:nlf-glass-decay
(a) $\tau = 0.0798$ s và 70,2 chu kì. (b) $\Gamma = 0.318$ Hz và $Q = 2765$. (c) Không số đọc nào hoặc một; bước khoảng 0,05 Hz.
:::

::: solution exr:nlf-glass-decay
(a) $\tau = 1/(\pi \times 3.991) = 0.0798$ s. Trong khoảng thời gian đó, chiếc ly thực hiện $880.018 \times 0.0798 = 70.2$ chu kì. Vì $\tau = 1/(\pi\Gamma)$, nên $f_0\tau = f_0/(\pi\Gamma) = Q/\pi = 220.5/\pi = 70.2$. (b) $\Gamma = 1/\pi = 0.318$ Hz, và $Q = f_0/\Gamma = 880\pi = 2765$. (c) Một lần quét với bước 1 Hz sẽ đặt một số đọc trong độ rộng ấy, hoặc không số đọc nào, và phép khớp không tìm được $\Gamma$. Muốn có vài số đọc trong độ rộng thì cần bước khoảng 0,05 Hz, cho sáu số đọc. Một nguồn kích thích giữ tần số ổn định đến thế thì khó làm. Với một chiếc ly như vậy, ghi lại tiếng ngân và khớp sự tắt dần của nó thì dễ hơn.
:::

::: answer exr:nlf-scale
(a) $\chi^2 = 1464$ và $\chi^2/\nu = 45.7$ với $\nu = 32$. (b) $u = 0.0068$. (c) Các số đọc kém chính xác hơn lời khai, hoặc mô hình không mô tả được chúng; phần dư chỉ về phía mô hình.
:::

::: solution exr:nlf-scale
(a) $\chi^2 = 1.4636 \times 10^{-3}/(0.001)^2 = 1463.6$, và $\nu = 35 - 3 = 32$, nên $\chi^2/\nu = 45.7$. (b) $u^2 = 1.4636 \times 10^{-3}/32$, nên $u = 0.0068$, chính là độ lệch chuẩn phần dư $s$ của @sec:nlf-covariance. (c) Hoặc mỗi số đọc bất định cỡ 0,0068 chứ không phải 0,001, hoặc vạch Gauss sai hình dạng, và độ tản mát quanh nó là chỗ khớp sai chứ không phải nhiễu. Nhiễu sẽ cho các phần dư có dấu ngẫu nhiên. Những chuỗi dài cùng dấu ở @fig:nlf-residuals cho thấy mô hình khớp sai.
:::

::: answer exr:nlf-runs
(a) 12,2. (b) Thấp hơn 2,8 độ lệch chuẩn. (c) Hai cánh của vạch nằm trên một vạch Gauss.
:::

::: hint exr:nlf-runs
Ở (b), phương sai là $2 \cdot 28 \cdot 7\,(2 \cdot 28 \cdot 7 - 35)/(35^2 \cdot 34)$. Với (c), hãy hỏi các số đọc phải nằm ở đâu để mọi phần dư ở phía bước sóng ngắn đều dương, và khi đó phép khớp làm gì ở đỉnh.
:::

::: solution exr:nlf-runs
(a) $\langle R \rangle = 1 + 2 \cdot 28 \cdot 7/35 = 1 + 11.2 = 12.2$. (b) $2n_+n_- = 392$, nên phương sai là $392 \times 357/(1225 \times 34) = 139\,944/41\,650 = 3.36$. Độ lệch chuẩn là 1,83, và $(7 - 12.2)/1.83 = -2.84$. Với dấu ngẫu nhiên, ít chuỗi đến vậy là hiếm. (c) Các số đọc từ 400 đến 444 nm đều nằm trên đường khớp, ở cánh phía bước sóng ngắn. @fig:nlf-residuals cho thấy điều tương tự ở cánh phía bước sóng dài, trong khi phần giữa dao động quanh đường khớp. Một vạch Gauss giảm nhanh hơn các số đọc. Kính lọc cho qua một vạch có cánh rộng hơn vạch Gauss.
:::
