---
title: Bài tập
source: content/F6-data-analysis-for-physicists/02-likelihood/exercises.md
source_hash: "3e6237ad"
translator: agent:m1ch08
reviewed_by: ""
---

## Hàm hợp lí

::: exercise exr:lik-predict-check {level=1 kind=context}
Hãy quay lại các dự đoán của bạn ở đầu chương. (a) Giá trị trung bình Poisson nào làm cho 12 số đếm có xác suất lớn nhất? (b) Thời gian sống tốt nhất rút từ các thời điểm phân rã là trung bình hay trung vị của chúng? (c) Tìm $b = 0.5$ và $b = 1$ trong bảng dữ liệu mô phỏng ở @sec:lik-least-squares. Phép khớp với $u = \sqrt{k}$ ra quá thấp hay quá cao? Ở chỗ bạn đoán sai, hãy nói bạn đã bỏ sót ý nào của chương.
:::

::: exercise exr:lik-two-bins {level=1 kind=computation}
Một nguồn được đếm hai lần. (a) Hai lần chạy dài như nhau và cho 7 và 13 số đếm. Hãy viết $\ln L(\mu)$ cho giá trị trung bình chung $\mu$ của mỗi lần chạy và tìm $\hat\mu$. (b) Bây giờ lần chạy thứ hai dài gấp đôi, nên giá trị trung bình của nó là $2\mu$. Hãy tìm lại $\hat\mu$. (c) Một người lấy trung bình hai tốc độ, 7 và $13/2$, và được 6,75. Vì sao hàm hợp lí cho một đáp số khác?
:::

::: exercise exr:lik-reparam {level=2 kind=derivation}
Một lần chạy cho 12 số đếm. (a) Chứng tỏ rằng diện tích dưới $L(\mu) = \mu^{12} e^{-\mu}/12!$ từ 0 đến $\infty$ bằng 1. (b) Viết hàm hợp lí như một hàm của $\tau = 1/\mu$. Chứng tỏ rằng diện tích của nó theo $\tau$ bằng $1/132$. Gợi ý: đổi biến $u = 1/\tau$ và dùng $\int_0^\infty u^n e^{-u}\,\mathrm{d}u = n!$. (c) Chứng tỏ rằng giá trị lớn nhất của nó nằm tại $\tau = 1/12$. Tính chất nào còn giữ được qua phép đổi biến, và tính chất nào thì không?
:::

::: exercise exr:lik-underflow {level=1 kind=computation}
Một nghìn thời điểm phân rã có trung bình 2,2 μs. (a) Chứng tỏ rằng $\ln L$ ở đỉnh bằng $-n(\ln\hat\tau + 1)$, với $\hat\tau$ tính bằng μs, rồi tính giá trị của nó. (b) Số `float64` chuẩn nhỏ nhất vào khoảng $2.2 \times 10^{-308}$, và logarit của nó là $-708.4$. Từ bao nhiêu thời điểm phân rã như thế trở lên thì tích $L$ bị tràn dưới?
:::

## Cực đại của hàm hợp lí

::: exercise exr:lik-lifetime-hand {level=1 kind=computation}
Bốn muon phân rã sau 0,5, 1,2, 2,9 và 0,4 μs. (a) Tìm $\hat\tau$. (b) Tính $\ln L$ tại $\hat\tau$, tại 1 μs và tại 2 μs. (c) Bốn thời gian ấy có xác suất dưới $\hat\tau$ lớn gấp bao nhiêu lần dưới 1 μs, và gấp bao nhiêu lần dưới 2 μs?
:::

::: exercise exr:lik-score-mean {level=3 kind=derivation}
Cho $f(x \mid \theta)$ là một mật độ mà miền giá trị của $x$ không phụ thuộc $\theta$. (a) Chứng tỏ rằng trung bình hàm điểm của một sự kiện, $\int (\partial \ln f/\partial\theta)\, f\,\mathrm{d}x$, bằng không tại $\theta$ thật. (b) Kiểm tra kết quả với mật độ hàm mũ của thời gian sống. (c) Lấy mật độ đều $f(x \mid \theta) = 1/\theta$ trên $0 \le x \le \theta$. Hãy tính trung bình hàm điểm và giải thích vì sao lập luận của (a) không áp dụng được.
:::

::: exercise exr:lik-newton-z {level=2 kind=computation}
Hàm điểm của 47 sự kiện Z và độ dốc của nó có các giá trị sau:

| $M$ (GeV) | 85 | 90,68 | 96 |
| --- | --- | --- | --- |
| $S(M)$ (GeV⁻¹) | 16,266 | $-1.342$ | $-12.572$ |
| $S'(M)$ (GeV⁻²) | 0,00697 | $-6.181$ | $-4.135$ |

(a) Thực hiện một bước Newton từ mỗi giá trị. (b) Tại điểm xuất phát nào trong ba điểm thì $\ln L$ có dạng một ngọn đồi? (c) Vì sao một $S'$ dương đẩy phương pháp Newton đi sai hướng, ngay cả khi bước đi nhỏ?
:::

## Bình phương tối thiểu từ hàm hợp lí

::: exercise exr:lik-weighted-mean {level=2 kind=derivation}
Các số đọc $y_i$ của một đại lượng $\mu$ có những độ bất định chuẩn $u_i$ khác nhau. (a) Từ @eq:lik-chi2, chứng tỏ rằng $\hat\mu$ là trung bình có trọng số của @eq:cmb-wmean. (b) Chứng tỏ rằng $\mathrm{d}^2\ln L/\mathrm{d}\mu^2 = -\sum 1/u_i^2$. (c) Tìm $\hat\mu$ cho các số đọc $9.8 \pm 0.1$ và $10.1 \pm 0.2$.
:::

::: exercise exr:lik-mass-width {level=1 kind=computation}
Dùng @eq:lik-gauss-parabola cho 12 sự kiện của cửa sổ, với $\sigma = 2$ GeV. (a) Cách $\hat M$ bao xa thì $\ln L$ giảm đi $\tfrac{1}{2}$? (b) So sánh đáp số với $\sigma/\sqrt{n}$. (c) Khoảng cách ấy thay đổi thế nào với 48 sự kiện?
:::

::: exercise exr:lik-three-levels {level=2 kind=computation}
Hai khoảng chứa 1 và 3 số đếm. (a) Tìm mức phẳng theo khi bình phương Neyman, theo khi bình phương Pearson và theo hàm hợp lí Poisson. (b) Thêm một khoảng thứ ba chứa 0 số đếm và tìm lại ba mức. (c) Quy tắc nào không bị khoảng trống làm thay đổi, và vì sao đó là một khuyết điểm?
:::

::: exercise exr:lik-pearson-bias {level=2 kind=derivation}
(a) Chứng tỏ rằng $\chi^2(b) = \sum (k_i - b)^2/b$ nhỏ nhất tại chỗ $b^2$ bằng trung bình của các $k_i^2$. (b) Với các số đếm Poisson có giá trị trung bình $b$, trung bình của $k^2$ là $b + b^2$. Chứng tỏ rằng khi đó $\hat b/b$ gần với $\sqrt{1 + 1/b}$. (c) Tính giá trị ấy tại $b = 0.5$, 1 và 5, rồi so sánh với bảng dữ liệu mô phỏng ở @sec:lik-least-squares. Vì sao dữ liệu mô phỏng cho kết quả thấp hơn một chút?
:::

## Biểu đồ tần số và từng sự kiện

::: exercise exr:lik-narrow-bins {level=2 kind=derivation}
Bắt đầu từ hàm hợp lí theo khoảng @eq:lik-binned với $\nu_j = n f(m_j \mid \theta)\, w$. (a) Cho các khoảng hẹp đến mức mỗi khoảng chứa 0 hoặc 1 sự kiện. Chứng tỏ rằng $\ln L$ trở thành @eq:lik-unbinned cộng các số hạng không phụ thuộc $\theta$. (b) Các khoảng rỗng đã góp tổng cộng $-n$. Giả sử thay vào đó số sự kiện chờ đợi $\nu$ cũng là một tham số, như khi đo một tốc độ. Khi đó số hạng nào còn lại trong $\ln L$?
:::

::: exercise exr:lik-cms-window {level=2 kind=computation}
Phép khớp của @ex:lik-cms-peak cho $\hat M = 124.64$ GeV và $\hat s = 0.253$ với 28 sự kiện, $\sigma = 2$ GeV. (a) Phép khớp chờ đợi bao nhiêu sự kiện phông trong cửa sổ của Chương 1, từ 121 đến 130 GeV? (b) Phần nào của đỉnh nằm trong cửa sổ ấy? (c) Tổng cộng phép khớp chờ đợi bao nhiêu sự kiện ở đó? Chương 1 đếm được 12.
:::

::: exercise exr:lik-edge-area {level=1 kind=computation}
Thừa số $A(M)$ của @eq:lik-peak-bg là diện tích của một hàm Gauss rộng 2 GeV giữa 110 và 150 GeV. (a) Tìm $A$ với $M$ = 110, 111 và 112 GeV. (b) Một chương trình bỏ quên $A(M)$. Với một đỉnh ở 111 GeV và $s = 0.5$, diện tích của mật độ là bao nhiêu? Chương trình ấy sẽ né những giá trị nào của $M$?
:::

## Khoảng từ hàm hợp lí

::: exercise exr:lik-poisson-four {level=1 kind=computation}
Một khoảng của biểu đồ tần số chứa 4 số đếm. (a) Cho khoảng $\hat\mu \pm \hat\sigma$ từ độ cong. (b) Tìm khoảng hợp lí theo @eq:lik-half. Kiểm tra một đầu mút bằng cách thay lại vào $\ln L$. (c) Phía nào dài hơn, và vì sao?
:::

::: exercise exr:lik-lifetime-expand {level=2 kind=derivation}
Với $n$ thời gian phân rã có trung bình $\hat\tau$, đặt $x = \tau/\hat\tau$. (a) Chứng tỏ rằng $\ln L(\tau) - \ln L(\hat\tau) = -n(\ln x + 1/x - 1)$. (b) Khai triển $\ln x + 1/x - 1$ đến lũy thừa bậc ba của $x - 1$. Chứng tỏ rằng hai đầu mút của khoảng hợp lí nằm gần $\hat\tau (1 \pm 1/\sqrt{n} + 2/3n)$. (c) Tính cho 20 thời gian của @ex:lik-muon, rồi so với 1,81 và 2,84 μs.
:::

::: exercise exr:lik-rate-interval {level=2 kind=derivation}
Dùng 20 thời gian phân rã của @ex:lik-muon, với $\hat\tau = 2.25$ μs. (a) Viết $\ln L$ như một hàm của tốc độ $\lambda = 1/\tau$ và tìm $\hat\lambda$. (b) Chứng tỏ rằng $\ln L(\lambda) - \ln L(\hat\lambda)$ tại $\lambda = 1/\tau$ bằng $\ln L(\tau) - \ln L(\hat\tau)$. Khoảng hợp lí của $\lambda$ là gì? (c) Tìm khoảng của $\lambda$ từ độ cong theo $\lambda$. Rồi tìm nó từ độ cong theo $\tau$, $\hat\tau \pm \hat\tau/\sqrt{20}$, lộn ngược lại. Vì sao hai cách không khớp nhau, trong khi khoảng hợp lí thì như nhau theo cả hai cách?
:::

::: exercise exr:lik-z-gap {level=1 kind=computation}
Dùng bảng của @ex:lik-z-gap. (a) Với $\sigma_\mathrm{det}$ = 0,9 và 2,1 GeV, tìm $z = \sqrt{2\Delta}$ từ độ giảm $\Delta$ tại khối lượng của Z. Tìm xác suất để một biến Gauss rơi cách giá trị trung bình xa chừng ấy hoặc xa hơn, về phía nào cũng được. (b) Độ phân giải lớn nhất làm khoảng cách bớt đáng ngạc nhiên nhất. Vì sao ta không được chọn độ phân giải vì lí do đó?
:::

::: exercise exr:lik-cramer-rao {level=3 kind=derivation}
(a) Với $n$ thời gian phân rã, chứng tỏ rằng trung bình của $-\mathrm{d}^2\ln L/\mathrm{d}\tau^2$ trên nhiều bộ dữ liệu là $I = n/\tau^2$. Chứng tỏ rằng phương sai của $\hat\tau = \bar t$ bằng đúng giới hạn $1/I$. (b) Một ước lượng khác là $\tilde\tau = (\text{trung vị của các thời gian})/\ln 2$. Với $n$ lớn, trung vị của một mật độ $f$ tản mát với phương sai $1/(4n f(m_0)^2)$, trong đó $m_0$ là trung vị thật. Chứng tỏ rằng phương sai của $\tilde\tau$ vào khoảng $2.08\,\tau^2/n$. (c) $\tilde\tau$ cần thêm bao nhiêu muon để đạt độ chính xác của $\hat\tau$?
:::

## Kiểm tra một ước lượng bằng dữ liệu mô phỏng

::: exercise exr:lik-pull-meaning {level=1 kind=context}
Ba phép khớp, mỗi phép được kiểm tra bằng 1000 bộ dữ liệu mô phỏng. Hãy nói mỗi kết quả cho biết gì về phép khớp. (a) Các độ lệch chuẩn hoá có trung bình 0,5 và độ lệch chuẩn 1,0. (b) Chúng có trung bình 0 và độ lệch chuẩn 0,5. (c) Chúng có trung bình 0 và độ lệch chuẩn 1,0 ở phần giữa, nhưng 3 phần trăm số đó nằm ngoài 5.
:::

::: exercise exr:lik-coverage-one {level=2 kind=computation}
Khoảng hợp lí của các số đếm 0 đến 4 là 0 đến 0,5; 0,302 đến 2,358; 0,898 đến 3,765; 1,584 đến 5,080 và 2,318 đến 6,346. (a) Những khoảng nào chứa $\mu = 2$? (b) Tính độ phủ tại $\mu = 2$, rồi so với @fig:lik-coverage. (c) Vì sao không số đếm nào từ 4 trở lên phủ $\mu = 2$?
:::

::: exercise exr:lik-rate-bias {level=2 kind=derivation}
Tổng $T$ của $n$ thời gian phân rã có mật độ $T^{n-1} e^{-T/\tau}/((n-1)!\,\tau^n)$. (a) Chứng tỏ rằng trung bình của $\hat\lambda = n/T$ là $n/((n-1)\tau)$. Dùng $\int_0^\infty T^{k} e^{-T/\tau}\,\mathrm{d}T = k!\,\tau^{k+1}$. (b) So với `TestRateBias` khi $n = 5$. (c) Cần bao nhiêu thời gian phân rã để độ chệch của tốc độ không quá 1 phần trăm?
:::

## Thực hành: khối lượng của đỉnh

::: exercise exr:lik-lab-width {level=2 kind=context}
Trong bài thực hành, độ rộng của đỉnh làm $\hat M$ dịch từ 125,41 GeV ($\sigma = 1.5$ GeV) xuống 124,25 GeV ($\sigma = 2.5$ GeV). (a) Lấy một nửa độ trải ấy làm độ bất định hệ thống. (b) Lấy độ bất định thống kê là trung bình hai nửa khoảng của phép khớp chính, $+1.41$ và $-1.33$ GeV. Cộng hai độ bất định theo bình phương. (c) So với tổng độ bất định trong bài báo CMS năm 2012, $\pm 0.4$ (thống kê) và $\pm 0.5$ (hệ thống) GeV. Kết quả của bạn có phù hợp với 125,20 GeV không?
:::
