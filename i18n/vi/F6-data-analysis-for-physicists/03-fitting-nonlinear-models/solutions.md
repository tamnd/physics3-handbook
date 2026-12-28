---
title: Lời giải
source: content/F6-data-analysis-for-physicists/03-fitting-nonlinear-models/solutions.md
source_hash: "e3ae4a05"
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

::: answer chk:nlf-traps
1. $\chi^2/\nu = 22.5$, nên có lẽ phép khớp đang ở một cực tiểu giả, hoặc mô hình sai. Vẽ đường cong lên trên các số đọc, và khớp lại từ nhiều điểm xuất phát, trong đó có một điểm lấy từ số lần đổi dấu.
2. Một hàm cosin tần số $f$ đổi dấu $2f$ lần mỗi giây, nên $f \approx 20/(2 \times 4) = 2.5$ Hz.
3. Các số đọc không mang độ bất định, nên không có $\nu$ để so với tổng bình phương. Một tổng lớn hơn 38% trông như mọi phép khớp khác.
:::

::: answer chk:nlf-nist
1. $|v - c|/|c| = 0.00002918/238.94 = 1.22 \times 10^{-7}$, nên được 6,9 chữ số.
2. Ở đáy thung lũng, tổng bình phương thay đổi theo bình phương của độ thay đổi tham số. Sai số $10^{-7}$ ở một tham số chỉ dời tổng đi khoảng $10^{-14}$ lần chính nó.
3. Nói chung là không. Nó được nhiều chữ số hơn khi hội tụ, vì nó đi bước nhỏ cuối cùng. Nhưng nó thất bại từ ba trong sáu điểm xuất phát, và hội tụ về một cực tiểu giả mà không cảnh báo.
:::

::: answer chk:nlf-glass
1. $Q = 880/8 = 110$ và $\tau = 1/(8\pi) = 39.8$ ms.
2. Các ô cách nhau $48\,000/8192 = 5.86$ Hz, nên độ rộng 8 Hz trải chưa tới hai ô. Phép khớp sẽ dựa trên hai hay ba ô và không xác định tốt được độ rộng.
3. Biên độ của điện thoại không kèm độ bất định, nên độ tản quanh đường khớp là ước lượng duy nhất cho nó. Đường cộng hưởng mô phỏng thì có $u = 0.02$ đã biết.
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

## Cực tiểu địa phương và thung lũng phẳng

::: answer exr:nlf-profile
(a) và (b) suy ra từ $\partial\chi^2/\partial A = 0$. (c) Số hạng thứ hai không bao giờ âm. Nó nhỏ ở bất cứ đâu sóng lệch nhịp với các số đọc: 36 ở 3,469 Hz và 51 ở 4,183 Hz, so với 2391 ở 2,007 Hz.
:::

::: solution exr:nlf-profile
(a) $\chi^2 = \sum_i (y_i - A g_i)^2/u^2$. Đạo hàm của nó theo $A$ là $-2\sum_i (y_i - A g_i) g_i/u^2$, bằng không tại $\hat A = \sum_i y_i g_i/\sum_i g_i^2$. (b) Khai triển bình phương: $\chi^2 = \left[\sum y_i^2 - 2A\sum y_i g_i + A^2 \sum g_i^2\right]/u^2$. Tại $A = \hat A$, hai số hạng cuối cộng lại thành $-(\sum y_i g_i)^2/\sum g_i^2$. (c) Số hạng thứ hai là một bình phương chia cho một tổng dương, nên profile không bao giờ vượt quá 2455,2. Nó chỉ lớn khi $g_i$ bám theo các số đọc. Một sóng sai tần số cùng nhịp được một lúc rồi lệch nhịp, và hai phần của $\sum y_i g_i$ gần như triệt tiêu nhau. Ở 3,469 Hz số hạng này là $2455.2 - 2419.2 = 36$, và ở 4,183 Hz là 51. Ở tần số thật, nó là $2455.2 - 64.1 = 2391$. Các chỗ trũng xa 2 Hz chỉ là những nơi sự triệt tiêu kém trọn vẹn hơn một chút.
:::

::: answer exr:nlf-sign-count
(a) 2 Hz và 2,67 Hz. (b) Từ nhiễu: gần 3 s, sóng đã giảm còn $e^{-3} = 0.05$, bằng cỡ $u$. (c) Cả hai đều dưới 3,1 Hz, trong thung lũng của cực tiểu thật.
:::

::: solution exr:nlf-sign-count
(a) $8/(2 \times 2) = 2$ Hz, và $16/(2 \times 3) = 2.67$ Hz. (b) Sóng $e^{-t}\cos(4\pi t)$ có độ lớn $e^{-2.5} = 0.08$ ở 2,5 s và $e^{-3} = 0.05$ ở 3 s, không lớn hơn độ tản của một số đọc. Ở đó dấu của một số đọc do nhiễu quyết định ngang với sóng. Các lần đổi dấu dư rơi vào khoảng 2,5 đến 2,6 s và 2,85 đến 2,95 s. Số đếm trong 2 s đầu, khi sóng còn nổi hẳn trên nhiễu, là số đếm tốt hơn. (c) Các điểm xuất phát có $f \le 3.1$ Hz đều tới cực tiểu thật, nên cả hai đều tới. Số đếm thô vẫn dùng được, vì thung lũng của cực tiểu thật rộng.
:::

::: answer exr:nlf-mgh09-pole
(a) Một không điểm ở $x = 0.4148$ và một cực ở $x = 0.4343$. (b) 0,0764, $-0.41$ và 0,1607. (c) Vẽ đường cong trên một lưới mịn, hoặc khớp từ một điểm xuất phát thứ hai.
:::

::: solution exr:nlf-mgh09-pole
(a) Tử số $x(x + b_2)$ bằng không tại $x = -b_2 = 0.4148$. Mẫu số $x^2 - 0.0245x - 0.1780$ bằng không tại $x = [0.0245 + \sqrt{0.0245^2 + 4 \times 0.1780}\,]/2 = 0.4343$. (b) Ở 0,25, đường cong giả cho 0,0764, so với số đọc 0,0844 và giá trị được chứng nhận 0,0928. Ở 0,5, nó cho 0,1607, so với 0,1600 và 0,1489. Tại cả hai số đọc, nó gần bằng hoặc gần hơn đường cong được chứng nhận. Ở 0,43, giữa hai số đọc, nó cho $-0.41$, một giá trị âm ở nơi mọi số đọc đều dương. (c) Lưới mịn của quy tắc 4 cho thấy cực ngay lập tức. Quy tắc 2 cũng dùng được: LM từ cùng điểm xuất phát tới đáp số được chứng nhận với tổng bình phương nhỏ hơn. Quy tắc 3 không giúp được, vì các số đọc không mang độ bất định.
:::

## Đáp số được chứng nhận

::: answer exr:nlf-misra-start
(a) $b_1 b_2 \approx 0.13$. (b) $b_2 \approx 5.2 \times 10^{-4}$, gần điểm xuất phát thứ hai. (c) Một điểm xuất phát lấy từ các số đọc nằm gần đáp số và tiết kiệm phần lớn số bước.
:::

::: solution exr:nlf-misra-start
(a) $b_1 b_2 \approx 10.07/77.6 = 0.130$. (b) $b_2 = 0.130/250 = 5.2 \times 10^{-4}$. Điểm xuất phát thứ hai của NIST là $(250, 5 \times 10^{-4})$, gần như cùng một điểm. (c) Điểm xuất phát thứ nhất có $b_1 b_2 = 0.05$, nên đường cong của nó tăng quá chậm, và LM mất 37 bước để tìm ra thung lũng mà dọc theo đó $b_1 b_2$ đúng. Một điểm xuất phát dựng từ hai số đọc và một mức ước chừng đã nằm sẵn trong thung lũng đó. Nó cũng giữ phép khớp tránh xa các cực tiểu giả, nếu mô hình có.
:::

::: answer exr:nlf-half-digits
(a) $\sigma_1 = 26.6$. (b) Khoảng $9 \times 10^{-8}$, tức 9,4 chữ số. (c) LM, phương pháp so sánh các tổng, được 9,6; Gauss-Newton tìm không điểm của gradient, đại lượng thay đổi tuyến tính, và đạt 11.
:::

::: hint exr:nlf-half-digits
Ở (b), đặt $(b_1 - \hat b_1)^2/\sigma_1^2 = 10^{-16} S_\mathrm{min}$ và giải ra $b_1 - \hat b_1$.
:::

::: solution exr:nlf-half-digits
(a) Độ lệch đã nhân hệ số bằng $s$ nhân độ lệch chưa nhân, nên $\sigma_1 = 2.707/0.1019 = 26.57$. (b) $S$ thay đổi thấy được khi $(b_1 - \hat b_1)^2/\sigma_1^2 > 10^{-16} \times 0.12455$, tức là khi $|b_1 - \hat b_1| > 26.57 \times \sqrt{1.2455 \times 10^{-17}} = 26.57 \times 3.53 \times 10^{-9} = 9.4 \times 10^{-8}$. So với 238,94, đó là $3.9 \times 10^{-10}$, tức 9,4 chữ số. (c) LM quyết định bằng cách so sánh các tổng bình phương, và 9,6 chữ số của nó nằm ở giới hạn này. Gauss-Newton không bao giờ so sánh các tổng. Bước của nó đến từ $\mathsf{J}^\mathsf{T}\mathbf{r}$, đại lượng tỉ lệ với độ dốc của $S$, và độ dốc đi qua không một cách tuyến tính. Vậy bước đó có thể định vị cực tiểu gần tới độ chính xác của phép tính, như F5 đã thấy với phương pháp Newton trên độ dốc của một thế năng (@sec:rts-minima).
:::

## Thí nghiệm: tiếng ngân của một chiếc ly

::: answer exr:nlf-glass-q
(a) $Q = 64.25 \pm 0.55$. (b) $\tau = 26.09 \pm 0.22$ ms. (c) Cả hai đều cách khoảng 1,9 độ bất định chuẩn.
:::

::: solution exr:nlf-glass-q
(a) $Q = 783.85/12.20 = 64.25$. Khi không có tương quan, $u(Q)/Q = \sqrt{(0.049/783.85)^2 + (0.105/12.20)^2} = \sqrt{3.9 \times 10^{-9} + 7.41 \times 10^{-5}} = 0.0086$. Vậy $u(Q) = 0.55$, gần như hoàn toàn do độ rộng. (b) $\tau = 1/(\pi \times 12.20) = 26.09$ ms, và $u(\tau)/\tau = u(\Gamma)/\Gamma = 0.0086$, nên $u(\tau) = 0.22$ ms. (c) $(65.3 - 64.25)/0.55 = 1.9$ và $(26.5 - 26.09)/0.22 = 1.9$. Cả hai đều do độ rộng, giá trị nằm trên 12,0 Hz 1,9 độ bất định chuẩn. Một độ lệch cỡ đó xuất hiện ở khoảng một trong 17 phép khớp.
:::

::: answer exr:nlf-block
(a) 6,25 s, tức 300 000 mẫu. (b) Giảm còn $e^{-15.7} = 1.5 \times 10^{-7}$ lần; tiếng ồn của căn phòng lấp đầy phần lớn khối. (c) Theo thời gian, mỗi mẫu của tiếng ngân đều có ích, và phép khớp dừng ở nơi tiếng ngân chạm mức nhiễu.
:::

::: solution exr:nlf-block
(a) Năm ô trong 0,80 Hz cần các ô cách nhau 0,16 Hz, nên khối kéo dài $1/0.16 = 6.25$ s, và $N = 6.25 \times 48\,000 = 300\,000$ mẫu. (b) $e^{-6.25/0.398} = e^{-15.7} = 1.5 \times 10^{-7}$. Sau khoảng 2 s, tiếng ngân đã giảm còn $e^{-5}$ lần lúc đầu, và phần còn lại của khối chỉ chứa tiếng ồn của căn phòng. Tiếng ồn đó trải ra mọi ô và vùi lấp hai cánh của đỉnh. (c) Theo thời gian, tiếng ngân là một sự tắt dần có dạng đã biết, mà phép khớp bám theo từ lúc gõ cho tới khi nó chạm mức nhiễu, khoảng một giây sau. Thời gian tắt hiện ra trực tiếp, như trong thí nghiệm của F2 (@lab:gof-ringing-glass). Phổ thì cần cả tiếng ngân nằm trong một khối, kéo theo nhiều nhiễu hơn hẳn.
:::

::: answer exr:nlf-exact-line
(a) $D \approx f_0^2 [4(f - f_0)^2 + \Gamma^2]$, từ đó ra @eq:nlf-line. (b) Thấp hơn $f_0$ 0,023 Hz. (c) Không; phần còn lại đến từ hai cánh lệch nhau.
:::

::: hint exr:nlf-exact-line
Ở (b), $D$ chỉ phụ thuộc $f$ qua $f^2$. Đặt đạo hàm của $D$ theo $f^2$ bằng không.
:::

::: solution exr:nlf-exact-line
(a) Gần $f_0$, $f_0^2 + \Gamma^2/4 - f^2 \approx 2f_0(f_0 - f)$, vì $\Gamma^2/4$ nhỏ so với $f_0^2$. Khi đó $D \approx 4f_0^2(f - f_0)^2 + \Gamma^2 f_0^2$, và
$$ a(f) \approx \frac{a_0\Gamma f_0}{f_0\sqrt{4(f - f_0)^2 + \Gamma^2}} = \frac{a_0}{\sqrt{1 + [2(f - f_0)/\Gamma]^2}} . $$
(b) Với $z = f^2$, $dD/dz = -2(f_0^2 + \Gamma^2/4 - z) + \Gamma^2$, bằng không tại $z = f_0^2 - \Gamma^2/4$. Đỉnh nằm ở $\sqrt{784^2 - 36} = 784 - 36/1568 = 783.977$ Hz, thấp hơn $f_0$ 0,023 Hz. (c) Không. Đỉnh chỉ giải thích chưa tới một phần ba của 0,08 Hz. Phần còn lại đến từ hai cánh. $D$ nhỏ hơn ở $f_0 - \Delta$ so với ở $f_0 + \Delta$, nên dạng chính xác nằm cao hơn ở cánh dưới đỉnh. Một vạch đối xứng khớp trên cửa sổ 120 Hz dời tâm xuống để bám theo cánh đó.
:::
