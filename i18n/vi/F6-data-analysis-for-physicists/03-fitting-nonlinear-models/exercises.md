---
title: Bài tập
source: content/F6-data-analysis-for-physicists/03-fitting-nonlinear-models/exercises.md
source_hash: "5cabf49d"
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
