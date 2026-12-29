---
title: Bài tập
source: content/F6-data-analysis-for-physicists/04-bayesian-inference/exercises.md
source_hash: "8bda3b19"
translator: agent:m1ch08
reviewed_by: ""
---

## Từ hàm hợp lí đến hậu nghiệm

::: exercise exr:bay-predict-check {level=1 kind=context}
Hãy quay lại các dự đoán của bạn ở đầu chương. (a) Xem @fig:bay-priors. Với số đếm nào thì lựa chọn tiên nghiệm dời hậu nghiệm nhiều hơn, so với độ rộng của nó? (b) Theo phần cuối của @sec:bay-theorem, một tiên nghiệm phẳng theo $\tau = 1/\mu$ cho mật độ nào theo $\mu$? (c) Theo @sec:bay-grid, một lưới 100 ô mỗi trục cần bao nhiêu ô cho 20 tham số? Ở chỗ bạn đoán sai, hãy nói bạn đã bỏ sót ý nào của chương.
:::

::: exercise exr:bay-signal {level=2 kind=computation}
Chương 1 đã thấy 12 sự kiện trong một cửa sổ mà riêng phông cho trung bình 4,2, và xác suất để phông cho từ 12 trở lên là 0,00137 (@sec:prb-poisson). So sánh hai giả thuyết: không có tín hiệu, tức $\mu = 4.2$, và có thêm một tín hiệu 8 sự kiện, tức $\mu = 12.2$. (a) Tính $P(12 \mid \mu)$ cho cả hai. (b) Trước khi có dữ liệu, bạn cho tín hiệu xác suất 0,5. Khi đã biết 12 sự kiện, xác suất để không có tín hiệu là bao nhiêu? (c) Làm lại với xác suất 0,01 cho tín hiệu, ứng với một phép tìm kiếm không có lí do gì để chờ đợi nó. (d) Vì sao không đáp số nào bằng xác suất đuôi 0,00137?
:::

::: exercise exr:bay-gamma {level=2 kind=derivation}
Với tiên nghiệm phẳng, $k$ số đếm cho hậu nghiệm $p(\mu \mid k) = \mu^k e^{-\mu}/k!$. Dùng $\int_0^\infty \mu^n e^{-\mu}\,\mathrm{d}\mu = n!$. (a) Chứng tỏ diện tích của $p$ bằng 1. (b) Chứng tỏ trung bình của nó là $k + 1$ và phương sai là $k + 1$. (c) Chứng tỏ mốt của nó ở $\mu = k$. (d) Với $k = 12$, trung bình nằm trên mốt bao nhiêu độ lệch chuẩn?
:::

::: exercise exr:bay-two-runs {level=2 kind=derivation}
Một nguồn cho số đếm với tốc độ $\lambda$ mỗi giây. Một lần đo $t_1$ giây cho $k_1$ số đếm, và lần đo thứ hai $t_2$ giây cho $k_2$. (a) Viết hàm hợp lí của mỗi lần đo. (b) Bắt đầu từ một tiên nghiệm phẳng theo $\lambda$. Tìm hậu nghiệm sau lần đo thứ nhất, và dùng nó làm tiên nghiệm cho lần thứ hai. (c) Chứng tỏ kết quả là hậu nghiệm của $k_1 + k_2$ số đếm trong một lần đo $t_1 + t_2$ giây. (d) Trung bình và độ lệch chuẩn của nó là bao nhiêu?
:::

::: exercise exr:bay-tau {level=2 kind=derivation}
Một lần đo cho 12 số đếm. (a) Lấy một tiên nghiệm phẳng theo $\tau = 1/\mu$. Dùng @eq:prb-density-change để chứng tỏ rằng, khi viết thành mật độ theo $\mu$, nó tỉ lệ với $1/\mu^2$. (b) Chứng tỏ hậu nghiệm là $\mu^{10} e^{-\mu}/10!$, và cho biết trung bình và mốt của nó. (c) @exr:lik-reparam đã thấy hàm hợp lí có diện tích 1 theo $\mu$ và $1/132$ theo $\tau$. Trong hai hậu nghiệm, phẳng theo $\mu$ hay phẳng theo $\tau$, hậu nghiệm nào là hàm hợp lí được chỉnh cho diện tích bằng 1 theo chính biến của nó?
:::

## Tiên nghiệm

::: exercise exr:bay-jeffreys {level=3 kind=derivation}
Tiên nghiệm Jeffreys tỉ lệ với $\sqrt{I(\theta)}$, trong đó $I(\theta)$ là thông tin Fisher của @sec:lik-intervals. (a) Với một số đếm Poisson, $\ln L = k \ln \mu - \mu - \ln k!$. Chứng tỏ $I(\mu) = 1/\mu$, dùng việc trung bình của $k$ là $\mu$. (b) Viết hàm hợp lí theo $\tau = 1/\mu$. Chứng tỏ $I(\tau) = I(\mu)\,(\mathrm{d}\mu/\mathrm{d}\tau)^2 = 1/\tau^3$, nên quy tắc cho tiên nghiệm $\tau^{-3/2}$. (c) Chuyển tiên nghiệm $\mu^{-1/2}$ sang $\tau$ bằng @eq:prb-density-change, và chứng tỏ nó là tiên nghiệm của (b). Vì sao điều này làm cho quy tắc không phụ thuộc vào tên gọi của tham số?
:::

::: exercise exr:bay-zero-levels {level=1 kind=computation}
Một phép tìm kiếm thấy 0 sự kiện và không có phông. (a) Với tiên nghiệm phẳng, tìm các giới hạn trên ở mức 90 phần trăm và 99 phần trăm. (b) Làm như vậy với tiên nghiệm Jeffreys, dùng $\mu = z^2/2$ với $z$ là Gauss, như trong @ex:bay-zero. Phân bố Gauss chứa 90 phần trăm trong $\pm 1.645$ và 99 phần trăm trong $\pm 2.576$. (c) Ở mỗi mức, hai giới hạn chênh nhau bao nhiêu lần?
:::

::: exercise exr:bay-gauss-product {level=2 kind=derivation}
Một tiên nghiệm Gauss có trung bình $x_1$ và độ rộng $u_1$ gặp một hàm hợp lí Gauss có trung bình $x_2$ và độ rộng $u_2$. (a) Khai triển số mũ của tích chúng thành $-\tfrac{1}{2}(a\theta^2 - 2b\theta + c)$, và tìm $a$ và $b$. (b) Đưa về bình phương đủ và chứng tỏ hậu nghiệm là một phân bố Gauss có trung bình $b/a$ và độ rộng $1/\sqrt{a}$. (c) Chứng tỏ đây là @eq:bay-gauss-product. (d) Kết quả nào trong hai kết quả ảnh hưởng đến hậu nghiệm nhiều hơn, và vì sao?
:::

::: exercise exr:bay-h0-order {level=1 kind=context}
Lấy hai giá trị $H_0$ của @sec:bay-priors, $67.4 \pm 0.5$ của Planck và $73.04 \pm 1.04$ của SH0ES. (a) Dùng SH0ES làm tiên nghiệm và Planck làm dữ liệu. Hậu nghiệm là gì? Vì sao nó giống như trước? (b) Tính $\chi^2$ của hai kết quả quanh trung bình có trọng số của chúng (@sec:cmb-consistency). (c) F2 sẽ nhân độ bất định của trung bình có trọng số với tỉ số Birge $\sqrt{\chi^2/\nu}$. Điều đó cho kết quả gì? Khi ấy giá trị kết hợp có còn dùng được không?
:::

## Hậu nghiệm trên lưới

::: exercise exr:bay-cells {level=2 kind=computation}
Tính hậu nghiệm của 12 số đếm với tiên nghiệm phẳng bằng `Posterior`, trên miền từ 0 đến 40. (a) Tìm trung bình với 10, 20 và 40 ô. (b) Trung bình ngừng cải thiện ở khoảng $13 - 6 \times 10^{-6}$. Chứng tỏ đây là trung bình của mật độ gamma hình dạng 13 bị cắt ở 40. (c) Lưới theo $\mu$ cho 0 số đếm và tiên nghiệm Jeffreys cần 10 000 ô để có hai chữ số đúng (@fig:bay-grid1). Vì sao hậu nghiệm này cần ít ô đến thế?
:::

::: exercise exr:bay-sqrt {level=2 kind=derivation}
Hậu nghiệm Jeffreys cho 0 số đếm là $p(\mu) = \mu^{-1/2} e^{-\mu}/\sqrt{\pi}$. (a) Dùng @eq:prb-density-change để chứng tỏ $s = \sqrt{\mu}$ có mật độ $2e^{-s^2}/\sqrt{\pi}$. (b) Một hàm Go cho $\ln p$ theo $s$, sai khác một hằng số, là `PoissonPost(0, JeffreysPrior)(s*s) + math.Log(2*s)`. Giải thích từng số hạng trong hai số hạng của nó. (c) Vì sao một lưới theo $s$ cho điểm 95 phần trăm chỉ với 100 ô, trong khi một lưới theo $\mu$ với 10 000 ô vẫn chưa làm được?
:::

::: exercise exr:bay-cost {level=1 kind=computation}
Một máy tính tính hậu nghiệm tại $10^6$ ô mỗi giây. (a) Một lưới 30 ô mỗi trục cho sáu tham số của mô hình chuẩn của vũ trụ học mất bao lâu? (b) Cho 20 tham số thì sao? So sánh với tuổi của vũ trụ, $1.4 \times 10^{10}$ năm. (c) Vì sao một lưới thô hơn không cứu được trường hợp thứ hai?
:::

::: exercise exr:bay-offset {level=2 kind=derivation}
(a) Bắt đầu từ @eq:bay-modulus với khoảng cách độ sáng của @eq:bay-dl, và suy ra @eq:bay-offset. (b) Các siêu tân tinh cho $\Delta = 0.0317$. Cấp sao tuyệt đối $M$ nào sẽ cần cho $H_0 = 73$? Và cho $H_0 = 67.4$? (c) Hai giá trị của $M$ phải chênh nhau bao nhiêu? Vì sao việc hiệu chuẩn $M$ phải đến từ bên ngoài giản đồ Hubble?
:::

## Biên hoá

::: exercise exr:bay-gauss-slice {level=2 kind=derivation}
Một hậu nghiệm của hai tham số $x$ và $y$ là một hàm Gauss với các trung bình bằng 0, các độ lệch chuẩn $\sigma_x$ và $\sigma_y$, và hệ số tương quan $r$. Sai khác một hằng số, logarit của nó là
$$ \ln p = -\frac{1}{2(1 - r^2)} \left[ \frac{x^2}{\sigma_x^2} - \frac{2rxy}{\sigma_x \sigma_y} + \frac{y^2}{\sigma_y^2} \right] . $$
(a) Cố định $y = y_0$ và đưa về bình phương đủ theo $x$. Chứng tỏ rằng lát cắt là một hàm Gauss có trung bình $r \sigma_x y_0/\sigma_y$ và độ lệch chuẩn $\sigma_x \sqrt{1 - r^2}$, như trong @eq:bay-slice. (b) Thay vào đó, hãy đưa về bình phương đủ theo $y$ rồi lấy tích phân theo $y$. Chứng tỏ rằng hậu nghiệm biên của $x$ là một hàm Gauss có độ lệch chuẩn $\sigma_x$. (c) Với các siêu tân tinh, $\sigma_\Delta = 0.0082$, $\sigma_{q_0} = 0.0267$ và $r = 0.835$. Theo (a), trung bình của lát cắt dời đi bao nhiêu khi $q_0$ đi từ $-0.449$ tới $-0.55$? Lưới dời nó từ 0,0317 tới 0,0052.
:::

::: exercise exr:bay-log-centres {level=2 kind=computation}
Hậu nghiệm của 12 số đếm với tiên nghiệm phẳng là mật độ gamma có hình dạng 13. Hãy viết nó theo $\lambda = \ln \mu$. (a) Dùng @eq:prb-density-change để chứng tỏ rằng mật độ theo $\lambda$ tỉ lệ với $e^{13\lambda} \exp(-e^{\lambda})$. (b) Tìm mốt của nó, rồi đổi ngược về $\mu$. (c) Vì sao trung vị của nó là $\ln 12.668$? (d) Trung bình của nó là $\psi(13) = 2.5260$, trong đó $\psi$ là hàm digamma. Giá trị này cho $\mu$ bằng bao nhiêu? Xếp ba giá trị trung tâm theo thứ tự, và so sánh với thứ tự theo $\mu$.
:::

::: exercise exr:bay-slices {level=2 kind=computation}
Dùng `Posterior` và `LogLikeSN` với 955 siêu tân tinh dưới $z = 0.5$, như phép kiểm thử làm với $q_0 = -0.55$. (a) Tính lát cắt của $\Delta$ tại $q_0 = -0.40$ và tại $q_0 = -0.50$. Cho biết trung bình của mỗi lát cắt, và $H_0$ theo @eq:bay-h0 với $M = -19.253$. (b) Tìm độ dốc của trung bình lát cắt theo $q_0$. So sánh nó với $r \sigma_\Delta/\sigma_{q_0}$ từ @exr:bay-gauss-slice. (c) Nhân độ dốc với $\sigma_{q_0} = 0.0267$, rồi cộng bình phương kết quả với độ rộng 0,0045 của lát cắt. So sánh tổng với độ rộng của hậu nghiệm biên.
:::

## Khoảng khả tín

::: exercise exr:bay-three-intervals {level=1 kind=computation}
Một lần đo cho 3 số đếm, và tiên nghiệm phẳng, nên hậu nghiệm là mật độ gamma có hình dạng 4. (a) Dùng `Quantile` và `HPD` để tìm khoảng trung tâm và khoảng mật độ cao nhất ở mức 95 phần trăm. (b) Mỗi khoảng dài bao nhiêu? (c) Một lí thuyết dự đoán $\mu = 1$. Khoảng nào trong hai khoảng chứa giá trị ấy? Điều đó nói gì về việc kiểm tra một lí thuyết bằng một khoảng?
:::

::: exercise exr:bay-signal-prior {level=3 kind=computation}
@sec:bay-intervals đặt một tiên nghiệm phẳng cho tín hiệu $s$. Thay vào đó, hãy thử $p(s) \propto 1/\sqrt{s + b}$ với $s \ge 0$, tức tiên nghiệm Jeffreys cho trung bình $s + b$ của số đếm. (a) Viết hậu nghiệm cho 0 số đếm, và chứng tỏ rằng giờ nó phụ thuộc vào $b$. (b) Tìm giới hạn trên 95 phần trăm trên một lưới với $b = 1$ và với $b = 4.2$. (c) Chứng tỏ rằng với $b = 0$, giới hạn là 1,92 của @ex:bay-zero. (d) Khi $b$ tăng, các giá trị tiến về giới hạn nào, và vì sao?
:::

::: exercise exr:bay-one-count {level=2 kind=computation}
Một máy đếm có phông $b = 4.2$ thấy 1 số đếm. (a) Với tiên nghiệm phẳng cho $s \ge 0$, tìm giới hạn trên khả tín 95 phần trăm của $s$. Dùng tỉ số của @sec:bay-intervals hoặc một lưới. (b) Tìm giới hạn cổ điển: trung bình $\mu$ mà với nó $P(k \le 1 \mid \mu) = 0.05$, trừ đi phông. (c) Đặt hai giới hạn vào bảng của @sec:bay-intervals, giữa 0 và 2 số đếm.
:::

## Bài thực hành

::: exercise exr:bay-hubble-prior {level=2 kind=derivation}
Bài thực hành đặt một tiên nghiệm phẳng cho $H_0$. Thay vào đó, hãy lấy một tiên nghiệm phẳng theo $\ln H_0$. (a) Chứng tỏ rằng hậu nghiệm mới bằng hậu nghiệm cũ nhân với $1/H_0$, chia cho một hằng số. (b) Hậu nghiệm cũ gần với một hàm Gauss có trung bình $\bar H$ và độ rộng $\sigma$, với $\sigma \ll \bar H$. Chứng tỏ rằng trung bình dời đi khoảng $-\sigma^2/\bar H$. (c) Với $71.27 \pm 0.93$, trung bình dời đi bao nhiêu? Phép kiểm thử tìm được 71,258 trên lưới.
:::

::: exercise exr:bay-hubble-fifty {level=3 kind=computation}
Một bài thực hành nhỏ hơn lấy 50 siêu tân tinh của DES-SN5YR có độ dịch đỏ thấp nhất, tới $z = 0.0312$. (a) Cố định $q_0 = -0.449$, và tìm hậu nghiệm của $\Delta$ bằng `Posterior` và `LogLikeSN`. (b) Đổi nó thành hậu nghiệm của $H_0$ bằng `PostH0`, với $M = -19.253 \pm 0.027$. (c) Bao nhiêu phần độ bất định của $H_0$ đến từ các siêu tân tinh, và bao nhiêu từ $M$? So sánh với bài thực hành. (d) Làm lại (a) với $q_0 = -0.55$. Với các siêu tân tinh này, việc chọn $q_0$ có quan trọng không?
:::

::: exercise exr:bay-update {level=2 kind=computation}
Lấy tiên nghiệm của @fig:bay-update, mật độ gamma có hình dạng 16 và tốc độ 4. (a) Dùng `GammaUpdate` với 5 số đếm đầu tiên của `UpdateCounts`: 5, 5, 6, 8 và 5. Cho biết trung bình và độ lệch chuẩn hậu nghiệm, cùng trọng số $w$ của @eq:bay-gamma-update. (b) Làm như thế với cả 20 số đếm. (c) Thay vào đó, hãy bắt đầu từ tiên nghiệm phẳng, với hình dạng 1 và tốc độ 0, và dùng cả 20 số đếm. (d) Tiên nghiệm có giá trị bằng bao nhiêu số đếm trong bao nhiêu khoảng?
:::
