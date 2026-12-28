---
title: Bài tập
source: content/F6-data-analysis-for-physicists/04-bayesian-inference/exercises.md
source_hash: "e68d2817"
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
