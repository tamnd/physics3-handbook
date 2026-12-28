---
title: Bài tập
source: content/F6-data-analysis-for-physicists/02-likelihood/exercises.md
source_hash: "f4a1c16c"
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
