---
title: Bài tập
source: content/F6-data-analysis-for-physicists/03-fitting-nonlinear-models/exercises.md
source_hash: "f077c9d7"
translator: agent:m1ch08
reviewed_by: ""
---

## Những mô hình không phải đường thẳng

::: exercise exr:nlf-predict-check {level=1 kind=context}
Hãy quay lại các dự đoán của bạn ở đầu chương. (a) Xem bảng dữ liệu mô phỏng ở @sec:nlf-models. Đường thẳng qua $(t, \ln y)$ có làm tốt bằng phép khớp đường cong không? (b) Theo quy tắc của @sec:nlf-gauss-newton, một phép khớp đã hội tụ nghĩa là gì? (c) Tương quan giữa chiều cao và độ rộng ở @sec:nlf-covariance mang dấu gì? Ở chỗ bạn đoán sai, hãy nói bạn đã bỏ sót ý nào của chương.
:::

::: exercise exr:nlf-linear-or-not {level=1 kind=derivation}
Mô hình nào sau đây tuyến tính theo các tham số? (a) $y = a \sin \omega t + b \cos \omega t$, với $\omega$ đã biết và các tham số $a$, $b$. (b) $y = C \sin(\omega t + \varphi)$, với $\omega$ đã biết và các tham số $C$, $\varphi$. (c) $y = a/(1 + bx)$. (d) $y = a x^b$. Với mỗi mô hình không tuyến tính, hãy nói liệu một phép đổi tham số hay một phép biến đổi $y$ có làm nó thành tuyến tính không, và cái giá phải trả là gì.
:::

::: exercise exr:nlf-weighted-log {level=2 kind=computation}
Một đường thẳng được khớp qua các điểm $(t_i, \ln y_i)$ của một sự tắt dần, với trọng số của F2. (a) Dùng @eq:lsq-u-ln để chứng tỏ trọng số của một điểm là $y_i^2/u_i^2$. (b) Trong sự tắt dần mô phỏng, số đọc đầu tiên là 0,989 và số đọc ở 2,2 s là 0,039, cả hai với $u = 0.02$. Trọng số của số đọc đầu lớn hơn bao nhiêu lần? (c) Các trọng số dùng số đọc $y_i$, không dùng giá trị thật. Hãy giải thích vì sao một số đọc ra thấp khi đó nhận trọng số quá nhỏ, và điều đó đẩy thời gian tắt dần khớp được về phía nào.
:::

::: exercise exr:nlf-slices-limits {level=2 kind=derivation}
Giữ $A$ cố định trong mô hình tắt dần và cho $\tau$ thay đổi. (a) Chứng tỏ khi $\tau \to 0$, khi bình phương tiến về $(y_1 - A)^2/u^2 + \sum_{i \ge 2} y_i^2/u^2$, trong đó số đọc 1 là số đọc tại $t = 0$. (b) Chứng tỏ khi $\tau \to \infty$, nó tiến về $\sum_i (y_i - A)^2/u^2$. (c) Hãy giải thích vì sao các giới hạn này làm lát cắt của @fig:nlf-slices chững lại ở cả hai phía, và vì sao một đường cong chững lại không có một công thức duy nhất cho cực tiểu của nó.
:::

## Gauss-Newton và Levenberg-Marquardt

::: exercise exr:nlf-gn-hand {level=1 kind=computation}
Một sự tắt dần $y = e^{-t/\tau}$ với $A = 1$ đã biết được đọc tại $t = 0.5$, 1 và 1,5 s, cho $y = 0.54$, 0,30 và 0,15, mỗi số đọc có cùng $u$. (a) Bước một bước Gauss-Newton từ $\tau = 1$ s bằng @eq:nlf-gn. Giữ năm chữ số. (b) Bước thêm hai bước nữa. Mỗi bước làm khoảng cách tới cực tiểu co lại bao nhiêu lần? (c) Thay vào đó, bước một bước từ $\tau = 4$ s. Nó rơi vào đâu, và vì sao?
:::

::: exercise exr:nlf-lm-limit {level=3 kind=derivation}
Viết $\mathsf{A} = \mathsf{J}^\mathsf{T}\mathsf{J}$, $\mathsf{D} = \mathrm{diag}\,\mathsf{A}$ và $\mathbf{g} = \mathsf{J}^\mathsf{T}\mathbf{r}$, để @eq:nlf-lm có dạng $(\mathsf{A} + \lambda \mathsf{D})\delta = \mathbf{g}$. (a) Chứng tỏ với $\lambda$ lớn, bước là $\delta = \mathsf{D}^{-1}\mathbf{g}/\lambda$ cộng các số hạng cỡ $1/\lambda^2$. (b) Chứng tỏ khi đó $\chi^2(\theta + \delta) - \chi^2(\theta) = -2\,\mathbf{g}^\mathsf{T}\mathsf{D}^{-1}\mathbf{g}/\lambda$ cộng các số hạng cỡ $1/\lambda^2$, nên một $\lambda$ đủ lớn làm $\chi^2$ giảm trừ khi $\mathbf{g} = 0$. (c) Một tham số được viết theo đơn vị khác, $\theta_j \to c\,\theta_j$. Chứng tỏ bước của LM đổi theo đúng cách đó, nên nó không phụ thuộc đơn vị. Điều đó còn đúng không nếu thay $\mathsf{D}$ bằng $\lambda$ nhân ma trận đơn vị?
:::

::: exercise exr:nlf-eckerle-start {level=2 kind=computation}
Hãy tìm giá trị xuất phát cho Eckerle4 từ một cái nhìn vào @fig:nlf-opening. Số đọc lớn nhất là 0,3698 ở 451,5 nm, và các số đọc giảm còn một nửa giá trị ấy ở khoảng 446,6 và 456,4 nm. (a) Chứng tỏ độ rộng toàn phần tại nửa cực đại của vạch @eq:nlf-eckerle là $2\sqrt{2\ln 2}\, b_2$. (b) Ước lượng $b_3$, $b_2$ và $b_1$, rồi so với các giá trị được chứng nhận 451,54; 4,0888 và 1,5544. (c) Từ điểm xuất phát thứ nhất của NIST, $b_2 = 10$ và $b_3 = 500$, mô hình ở 451,5 nm lớn bao nhiêu so với đỉnh của nó? Còn từ điểm xuất phát thứ hai, $b_2 = 5$ và $b_3 = 450$?
:::

## Hiệp phương sai từ độ cong

::: exercise exr:nlf-line-cov {level=2 kind=derivation}
Khớp đường thẳng $g = A + Bx$ với trọng số $w_i = 1/u_i^2$. (a) Chứng tỏ $\mathsf{J}^\mathsf{T}\mathsf{J}$ có các phần tử $W = \sum w_i$, $\sum w_i x_i$ và $\sum w_i x_i^2$, và tổng thứ hai của @eq:nlf-curvature bằng không. (b) Nghịch đảo nó và chứng tỏ kết quả là @eq:lsq-u-a, @eq:lsq-u-b và @eq:lsq-u-ab. Dùng $\sum w_i x_i^2 = S_{xx} + W\bar{x}_\mathrm{w}^2$. (c) Vì sao hiệp phương sai từ độ cong là đúng hoàn toàn với một đường thẳng, và chỉ gần đúng với một sự tắt dần?
:::

::: exercise exr:nlf-hand-cov {level=1 kind=computation}
Quay lại ba số đọc của @exr:nlf-gn-hand, giờ với $u = 0.02$ cho mỗi số đọc. Cực tiểu nằm ở $\tau = 0.8136$ s. (a) Tính cột $\mathsf{J}$ tại đó, có thừa số $1/u$. (b) Tìm $u(\tau)$ theo @eq:nlf-cov. (c) Khi bình phương tại cực tiểu là 0,31, với số bậc tự do ít hơn số số đọc một đơn vị. Có nên nhân $u(\tau)$ không?
:::

::: exercise exr:nlf-area {level=2 kind=computation}
Diện tích dưới đường cộng hưởng của @eq:nlf-lorentz là $\tfrac{\pi}{2} H\Gamma$. (a) Chứng tỏ điều này bằng cách lấy tích phân trên mọi $f$. (b) Từ phép khớp ở @sec:nlf-covariance, $H = 0.99909$, $\Gamma = 3.99061$ Hz, $u(H) = 0.015944$, $u(\Gamma) = 0.090075$ Hz và $r(H, \Gamma) = -0.7056$. Tìm diện tích và độ bất định của nó bằng @eq:cov-law. (c) Tìm lại độ bất định khi bỏ tương quan. Tương quan làm nó co lại bao nhiêu lần?
:::

::: exercise exr:nlf-glass-decay {level=2 kind=context}
Khi một chiếc ly ngân tự do, tiếng của nó tắt dần theo $e^{-t/\tau}$. Phổ công suất của một tiếng như vậy là đường cộng hưởng của @eq:nlf-lorentz với $\Gamma = 1/(\pi\tau)$. (a) Với phép khớp ở @sec:nlf-covariance, hãy tìm $\tau$ và số chu kì $f_0\tau$ trong khoảng thời gian đó. Chứng tỏ nó bằng $Q/\pi$. (b) Một ly rượu vang tốt ngân khoảng một giây. Lấy $\tau = 1$ s ở 880 Hz và tìm $\Gamma$ và $Q$. (c) Một lần quét với bước 1 Hz, như trong đường cộng hưởng mô phỏng, sẽ đặt bao nhiêu số đọc trong độ rộng ấy? Bạn sẽ chọn bước nào?
:::

::: exercise exr:nlf-scale {level=1 kind=computation}
Một người khớp Eckerle4 với độ bất định $u = 0.001$ cho mọi số đọc. Tổng bình phương phần dư là $1.4636 \times 10^{-3}$, với 35 số đọc và 3 tham số. (a) Tìm $\chi^2$ và $\chi^2/\nu$. (b) Độ bất định nào của một số đọc sẽ làm $\chi^2/\nu = 1$? (c) Hãy đưa ra hai cách giải thích khác nhau cho $\chi^2/\nu$ lớn. Phần dư ở @fig:nlf-residuals ủng hộ cách nào?
:::

::: exercise exr:nlf-runs {level=3 kind=computation}
Trong 35 phần dư của Eckerle4, 28 phần dư dương và 7 âm, và chúng tạo thành 7 chuỗi. (a) Tìm số chuỗi kì vọng theo @eq:gof-runs. (b) Với các dấu theo thứ tự ngẫu nhiên, phương sai của số chuỗi là $2n_+n_-(2n_+n_- - n)/[n^2(n-1)]$, với $n = n_+ + n_-$. Số chuỗi nằm dưới giá trị kì vọng bao nhiêu độ lệch chuẩn? (c) Mười bốn phần dư đầu, từ 400 đến 444 nm, đều dương. Điều đó nói gì về hình dạng của vạch so với một vạch Gauss?
:::

## Cực tiểu địa phương và thung lũng phẳng

::: exercise exr:nlf-profile {level=2 kind=derivation}
Giữ cố định $f$ trong hàm sin tắt dần của @eq:nlf-ring và viết $g_i = e^{-t_i}\cos(2\pi f t_i)$, để mô hình là $A g_i$. Mọi số đọc có cùng $u$. (a) Chứng tỏ rằng $A$ tốt nhất là $\hat A(f) = \sum_i y_i g_i / \sum_i g_i^2$. (b) Chứng tỏ rằng profile là
$$ \chi^2(f) = \frac{1}{u^2} \left[ \sum_i y_i^2 - \frac{\left( \sum_i y_i g_i \right)^2}{\sum_i g_i^2} \right] . $$
(c) Số hạng đầu là $\chi^2$ khi $A = 0$, bằng 2455,2 với tiếng ngân mô phỏng. Giải thích vì sao ở xa 2 Hz, profile luôn nằm thấp hơn giá trị đó một chút. Vì sao các chỗ trũng của nó ở đó không thể xuống thấp hơn nhiều?
:::

::: exercise exr:nlf-sign-count {level=1 kind=computation}
Các số đọc của tiếng ngân mô phỏng đổi dấu 8 lần trong 2 s đầu, và 16 lần trong cả 3 s. (a) Mỗi số đếm cho tần số nào, nếu một hàm cosin tần số $f$ đổi dấu $2f$ lần mỗi giây? (b) Sóng thật đổi dấu 12 lần trong 3 s. Bốn lần đổi dấu dư đến từ đâu? Hãy so $e^{-t}$ với $u = 0.05$ gần $t = 3$ s. (c) Mỗi ước lượng dẫn LM vào thung lũng nào của @sec:nlf-traps?
:::

::: exercise exr:nlf-mgh09-pole {level=2 kind=computation}
Cực tiểu giả của MGH09 là $\mathbf{b} = (0.2254, -0.4148, -0.0245, -0.1780)$, và các số đọc ở $x = 0.25$ và 0,5 là 0,0844 và 0,1600. (a) Tìm chỗ đường cong của @eq:nlf-mgh09 bằng không và chỗ nó có cực, với $x > 0$. (b) Tính đường cong giả ở $x = 0.25$, 0,43 và 0,5. So sánh với các số đọc và với đường cong được chứng nhận, đường này cho 0,0928 và 0,1489 ở 0,25 và 0,5. (c) Quy tắc nào của @sec:nlf-traps lẽ ra đã bắt được phép khớp này?
:::

## Đáp số được chứng nhận

::: exercise exr:nlf-misra-start {level=1 kind=context}
Hãy chọn một điểm xuất phát cho Misra1a từ các số đọc, như trong @ex:nlf-misra. (a) Số đọc đầu tiên là $y = 10.07$ ở $x = 77.6$. Dùng $1 - e^{-b_2 x} \approx b_2 x$ để ước lượng $b_1 b_2$. (b) Các số đọc vẫn còn tăng ở $x = 760$, nơi $y = 81.78$. Lấy $b_1 = 250$ và tìm $b_2$ từ (a). So sánh với điểm xuất phát thứ hai của NIST, $(250, 5 \times 10^{-4})$. (c) LM cần 5 bước từ điểm xuất phát thứ hai và 37 bước từ điểm thứ nhất. Điều đó nói gì về một điểm xuất phát lấy từ các số đọc?
:::

::: exercise exr:nlf-half-digits {level=3 kind=derivation}
Gần cực tiểu, tổng bình phương của Misra1a, với $b_2$ tốt nhất cho từng $b_1$, là $S(b_1) = S_\mathrm{min} + (b_1 - \hat b_1)^2/\sigma_1^2$, trong đó $\sigma_1$ là độ lệch chuẩn của $b_1$ khi $u = 1$. Ở đây $S_\mathrm{min} = 0.12455$. (a) Độ lệch chuẩn được chứng nhận của $b_1$, bằng 2,707, đã được nhân với $s = 0.1019$. Tìm $\sigma_1$. (b) Máy tính làm tròn $S$ tới khoảng $10^{-16}$ độ lớn của nó. $b_1$ có thể dời bao xa trước khi $S$ thay đổi nhiều hơn mức đó? Như vậy là bao nhiêu chữ số của $b_1 = 238.94$? (c) So sánh với 9,6 chữ số của LM, và giải thích vì sao Gauss-Newton, phương pháp giải $\mathsf{J}^\mathsf{T}\mathsf{J}\,\delta = \mathsf{J}^\mathsf{T}\mathbf{r}$ mà không so sánh các tổng, có thể làm tốt hơn.
:::

## Thí nghiệm: tiếng ngân của một chiếc ly

::: exercise exr:nlf-glass-q {level=1 kind=computation}
Phép khớp chiếc ly cầm ở bầu cho $f_0 = 783.85 \pm 0.049$ Hz và $\Gamma = 12.20 \pm 0.105$ Hz, với hệ số tương quan gần 0. (a) Tìm $Q$ và $u(Q)$ bằng @eq:cov-law. (b) Tìm $\tau = 1/(\pi\Gamma)$ và $u(\tau)$. (c) Mô phỏng đã dùng $Q = 65.3$ và $\tau = 26.5$ ms. Các giá trị đã khớp cách đó bao nhiêu độ bất định chuẩn?
:::

::: exercise exr:nlf-block {level=2 kind=context}
Một điện thoại lấy một khối $N$ mẫu ở 48 000 mẫu mỗi giây. Khối kéo dài $N/48\,000$ s, và các ô của nó cách nhau $48\,000/N$ Hz. (a) Chiếc ly cầm ở chân có $\Gamma = 0.80$ Hz. Khối phải dài bao lâu để có năm ô nằm trong $\Gamma$, và như vậy là bao nhiêu mẫu? (b) Tiếng ngân của chiếc ly đó có $\tau = 0.398$ s. Ở cuối một khối như vậy, biên độ của nó đã giảm bao nhiêu lần, và cái gì lấp đầy phần lớn khối? (c) Giải thích vì sao khớp tiếng ngân theo thời gian hợp với chiếc ly này hơn khớp phổ của nó.
:::

::: exercise exr:nlf-exact-line {level=3 kind=derivation}
Phổ của cả tiếng ngân là $a(f) = a_0\Gamma f_0/\sqrt{D}$ với $D = (f_0^2 + \Gamma^2/4 - f^2)^2 + \Gamma^2 f^2$ (@sec:nlf-resonance-lab). (a) Với $f$ gần $f_0$ và $\Gamma \ll f_0$, viết $f_0^2 - f^2 \approx 2f_0(f_0 - f)$ và $\Gamma^2 f^2 \approx \Gamma^2 f_0^2$. Chứng tỏ rằng $a(f)$ trở thành @eq:nlf-line. (b) Chứng tỏ rằng đỉnh của dạng chính xác nằm ở $f = \sqrt{f_0^2 - \Gamma^2/4}$. Với chiếc ly cầm ở bầu, $f_0 = 784$ Hz và $\Gamma = 12$ Hz, điểm đó thấp hơn $f_0$ bao nhiêu? (c) Phép khớp @eq:nlf-line với phổ không nhiễu đặt tâm thấp đi 0,08 Hz. Độ dời của đỉnh có đủ để giải thích điều đó không?
:::
