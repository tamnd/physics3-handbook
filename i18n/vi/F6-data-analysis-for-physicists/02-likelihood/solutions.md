---
title: Lời giải
source: content/F6-data-analysis-for-physicists/02-likelihood/solutions.md
source_hash: "4fc3dd5f"
translator: agent:m1ch08
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lik-ready
1. $P(3 \mid 3) = 3^3 e^{-3}/3! = 4.5\,e^{-3} = 0.224$.
2. Mật độ giảm theo thừa số $e^{-(2/2)^2/2} = e^{-1/2} = 0.607$, tức thấp hơn 1,65 lần.
3. Của các phần dư bình phương, tức hiệu giữa các số đọc và mô hình.
4. $x_1 = 1 - (1 - 2)/2 = 1.5$.
:::

::: answer chk:lik-function
1. $L(\mu) = P(0 \mid \mu) = e^{-\mu}$. Nó giảm ở mọi nơi, nên giá trị lớn nhất nằm ở biên, $\mu = 0$.
2. $L = 0.2 \times 0.5 = 0.1$ và $\ln L = -2.303$.
3. Thừa số ấy nhân $L$ với cùng một số tại mọi $\theta$. Nó không làm dịch cực đại, và nó triệt tiêu trong mọi tỉ số.
:::

::: answer chk:lik-maximum
1. $\ln L = 12\ln\mu - 3\mu + \text{hằng số}$, nên $\hat\mu = 4$, trung bình của các số đếm.
2. Trung bình của các thời gian, 3 μs.
3. $90.68 - (-1.342)/(-6.181) = 90.68 - 0.217 = 90.463$ GeV.
:::

::: answer chk:lik-least-squares
1. $-2\ln L = S/0.5^2 + \text{hằng số} = 4S + \text{hằng số}$, nên cả hai cực tiểu tại cùng các tham số.
2. Neyman: khoảng trống bị bỏ, và khoảng chứa 2 cho 2. Pearson: $\sqrt{(0 + 4)/2} = 1.41$. Poisson: số đếm trung bình, 1.
3. Một khoảng trống sẽ có $u = 0$, và số hạng $(k - b)^2/k$ của nó sẽ chia cho không.
:::

## Hàm hợp lí

::: answer exr:lik-predict-check
(a) $\mu = 12$. (b) Trung bình. (c) Quá cao: phép khớp cho 2,30 lần mức thật tại $b = 0.5$, và 1,32 lần tại $b = 1$.
:::

::: solution exr:lik-predict-check
(a) @sec:lik-maximum cho thấy một số đếm cho $\hat\mu = k$. Phần lớn mọi người đoán như vậy, và ở đây họ đoán đúng. (b) @eq:lik-lifetime cho trung bình. Trung vị của phân bố hàm mũ nằm ở $\tau\ln 2$, thấp hơn $\tau$ khoảng 30 phần trăm, nên nó cần hiệu chỉnh. (c) Nhiều người chờ một phép khớp gần đúng, hoặc hơi thấp vì các khoảng thấp. Ở mức thấp, các khoảng trống là hiệu ứng lớn hơn. Quy tắc Neyman phải bỏ chúng, và nó chỉ khớp những khoảng tình cờ chứa một sự kiện. Từ $b = 2$ trở đi sai số đổi chiều: các khoảng thấp nhận trọng số lớn và kéo phép khớp xuống.
:::

::: answer exr:lik-two-bins
(a) $\hat\mu = 10$. (b) $\hat\mu = 20/3 = 6.67$ cho mỗi lần chạy có độ dài của lần đầu. (c) Hàm hợp lí cộng các số đếm và cộng các thời gian; lấy trung bình các tốc độ thì cho lần chạy ngắn trọng số quá lớn.
:::

::: solution exr:lik-two-bins
(a) $\ln L = (7\ln\mu - \mu) + (13\ln\mu - \mu) + \text{hằng số} = 20\ln\mu - 2\mu + \text{hằng số}$. Đạo hàm $20/\mu - 2$ bằng không tại $\mu = 10$. (b) Thừa số thứ hai bây giờ là $P(13 \mid 2\mu)$, nên $\ln L = 7\ln\mu - \mu + 13\ln(2\mu) - 2\mu + \text{hằng số}$. Số hạng $13\ln 2$ là một hằng số, và $\ln L = 20\ln\mu - 3\mu + \text{hằng số}$. Đạo hàm bằng không tại $\hat\mu = 20/3$: tổng các số đếm chia cho tổng thời gian. (c) Lần chạy thứ hai chứa nhiều số đếm hơn, nên tốc độ của nó được biết chính xác hơn. Trung bình thông thường của các tốc độ coi hai lần chạy như nhau, và như thế bỏ phí một phần thông tin của lần chạy dài.
:::

::: answer exr:lik-reparam
(a) $12!/12! = 1$. (b) $10!/12! = 1/132$. (c) Vị trí của đỉnh còn giữ được; diện tích thì không.
:::

::: solution exr:lik-reparam
(a) $\int_0^\infty \mu^{12} e^{-\mu}\,\mathrm{d}\mu = 12!$, nên diện tích dưới $L(\mu)$ bằng 1. (b) Với $\mu = 1/\tau$, hàm hợp lí là $L(\tau) = \tau^{-12} e^{-1/\tau}/12!$. Đặt $u = 1/\tau$, khi đó $\mathrm{d}\tau = -\mathrm{d}u/u^2$ và hai cận đổi chỗ cho nhau. Diện tích trở thành $\int_0^\infty u^{12} e^{-u}\,u^{-2}\,\mathrm{d}u/12! = 10!/12! = 1/(12 \times 11) = 1/132$. (c) $\ln L(\tau) = -12\ln\tau - 1/\tau + \text{hằng số}$. Đạo hàm $-12/\tau + 1/\tau^2$ bằng không tại $\tau = 1/12$, tức $1/\hat\mu$. Vị trí cực đại dịch theo biến, vì $L$ nhận cùng các giá trị theo cùng thứ tự. Diện tích thì thay đổi, vì $L$ không nhận thêm thừa số $|\mathrm{d}\mu/\mathrm{d}\tau|$ như một mật độ. Đó là lí do diện tích dưới một hàm hợp lí không mang ý nghĩa gì.
:::

::: answer exr:lik-underflow
(a) $-1788$. (b) Từ khoảng 400 thời điểm trở lên.
:::

::: solution exr:lik-underflow
(a) Như trong @ex:lik-muon, $\ln L(\tau) = -n\ln\tau - \sum t_i/\tau$. Tại $\hat\tau = \bar t$, số hạng thứ hai bằng $-n\bar t/\bar t = -n$. Vậy $\ln L(\hat\tau) = -n(\ln\hat\tau + 1) = -1000 \times (0.7885 + 1) = -1788$. (b) Tích bị tràn dưới khi $\ln L$ xuống thấp hơn $-708.4$. Điều đó xảy ra khi $n > 708.4/1.7885 = 396$. Tổng $\ln L$ không có giới hạn như vậy: $-1788$ là một số `float64` bình thường.
:::

## Cực đại của hàm hợp lí

::: answer exr:lik-lifetime-hand
(a) $\hat\tau = 1.25$ μs. (b) $-4.893$, $-5.000$ và $-5.273$. (c) Gấp 1,11 lần và gấp 1,46 lần.
:::

::: solution exr:lik-lifetime-hand
(a) Bốn thời gian cộng lại được 5,0 μs, và trung bình của chúng là $\hat\tau = 1.25$ μs. (b) $\ln L(\tau) = -4\ln\tau - 5.0/\tau$. Tại 1,25 μs nó bằng $-0.893 - 4.000 = -4.893$. Tại 1 μs nó bằng $0 - 5.000 = -5.000$. Tại 2 μs nó bằng $-2.773 - 2.500 = -5.273$. (c) Tỉ số của hai hàm hợp lí bằng $e$ mũ hiệu các logarit của chúng. $e^{0.107} = 1.11$ và $e^{0.380} = 1.46$. Bốn thời gian không phân biệt tốt các thời gian sống này; ngay cả với 2 μs, cao hơn $\hat\tau$ 60 phần trăm, xác suất của dữ liệu cũng chỉ nhỏ hơn 1,46 lần.
:::

::: answer exr:lik-score-mean
(a) Trung bình là $\int \partial f/\partial\theta\,\mathrm{d}x = \mathrm{d}(1)/\mathrm{d}\theta = 0$. (b) $-1/\tau + \tau/\tau^2 = 0$. (c) Trung bình hàm điểm là $-1/\theta$, vì miền của $x$ dịch theo $\theta$.
:::

::: solution exr:lik-score-mean
(a) Đạo hàm của một logarit là $\partial\ln f/\partial\theta = (\partial f/\partial\theta)/f$. Nhân với $f$ rồi lấy tích phân theo $x$: trung bình hàm điểm là $\int \partial f/\partial\theta\,\mathrm{d}x$. Khi các cận của $x$ không phụ thuộc $\theta$, ta được đưa đạo hàm ra ngoài tích phân. Còn lại $\mathrm{d}/\mathrm{d}\theta \int f\,\mathrm{d}x$. Tích phân của một mật độ bằng 1 với mọi $\theta$, nên đạo hàm của nó bằng 0. Với $n$ sự kiện, hàm điểm là tổng của $n$ số hạng như thế, và trung bình của nó cũng bằng 0. (b) Với $f = e^{-t/\tau}/\tau$, ta có $\ln f = -\ln\tau - t/\tau$ và hàm điểm của một sự kiện là $-1/\tau + t/\tau^2$. Trung bình của $t$ là $\tau$, nên trung bình hàm điểm là $-1/\tau + 1/\tau = 0$. (c) Ở đây $\ln f = -\ln\theta$ với mọi $x$ trong miền, nên hàm điểm bằng $-1/\theta$ với mọi sự kiện, và trung bình của nó cũng vậy. Lập luận của (a) hỏng ở bước đưa đạo hàm ra ngoài tích phân. Cận trên $\theta$ cũng dịch chuyển, và quy tắc lấy đạo hàm một tích phân khi đó thêm số hạng $f(\theta \mid \theta) = 1/\theta$. Hàm hợp lí của một mật độ như thế đạt cực đại ở biên, tại $x$ lớn nhất, nơi hàm điểm không bằng không.
:::

::: hint exr:lik-score-mean
Viết hàm điểm dưới dạng $(\partial f/\partial\theta)/f$, để thừa số $f$ của phép lấy trung bình triệt tiêu.
:::

::: answer exr:lik-newton-z
(a) Từ 85 GeV tới khoảng $-2250$ GeV; từ 90,68 GeV tới 90,463 GeV; từ 96 GeV tới 92,96 GeV. (b) Tại 90,68 và 96 GeV, nơi $S' < 0$. (c) Phương pháp Newton tìm nghiệm của $S$ bất kể độ dốc; với $S' > 0$, nghiệm ấy là một cực tiểu của $\ln L$.
:::

::: solution exr:lik-newton-z
(a) Mỗi bước là $M - S/S'$. Từ 85 GeV: $85 - 16.266/0.00697 = 85 - 2334 \approx -2250$ GeV. Từ 90,68 GeV: $90.68 - 0.217 = 90.463$ GeV. Từ 96 GeV: $96 - (-12.572)/(-4.135) = 96 - 3.04 = 92.96$ GeV. (b) $\ln L$ cong xuống, như đỉnh một ngọn đồi, ở nơi đạo hàm bậc hai $S'$ của nó âm. Điều đó đúng tại 90,68 và tại 96 GeV. Tại 85 GeV, $\ln L$ cong lên. (c) Tại 85 GeV hàm điểm dương, nên $\ln L$ tăng về phía $M$ lớn hơn, nơi có cực đại. Nhưng tiếp tuyến của $S$ cũng đi lên, nên nó cắt trục không ở bên trái. Phương pháp Newton đi theo tiếp tuyến và rời xa cực đại. Một nghiệm của $S$ với $S' > 0$ là một cực tiểu của $\ln L$, và ở đây phương pháp đang tìm chính nó. Độ dốc gần bằng không còn làm cho bước đi rất lớn.
:::

## Bình phương tối thiểu từ hàm hợp lí

::: answer exr:lik-weighted-mean
(a) $\hat\mu = \sum (y_i/u_i^2) / \sum (1/u_i^2)$. (b) Mỗi số hạng của $\chi^2$ có đạo hàm bậc hai $2/u_i^2$. (c) $\hat\mu = 9.86$.
:::

::: solution exr:lik-weighted-mean
(a) Với $g = \mu$, @eq:lik-chi2 cho $-2\ln L = \sum (y_i - \mu)^2/u_i^2 + \text{hằng số}$. Đạo hàm của nó theo $\mu$ là $-2\sum (y_i - \mu)/u_i^2$. Đạo hàm bằng không khi $\mu \sum 1/u_i^2 = \sum y_i/u_i^2$, chính là @eq:cmb-wmean. (b) Lấy đạo hàm thêm một lần: đạo hàm bậc hai của $-2\ln L$ là $2\sum 1/u_i^2$, nên của $\ln L$ là $-\sum 1/u_i^2$. Trọng số càng lớn, đỉnh càng nhọn. (c) Các trọng số là $1/0.1^2 = 100$ và $1/0.2^2 = 25$. Khi đó $\hat\mu = (100 \times 9.8 + 25 \times 10.1)/125 = 1232.5/125 = 9.86$. Nó nằm gần số đọc chính xác hơn.
:::

::: answer exr:lik-mass-width
(a) 0,577 GeV. (b) Nó bằng $\sigma/\sqrt{n} = 2/\sqrt{12}$. (c) Nó giảm một nửa, còn 0,289 GeV.
:::

::: solution exr:lik-mass-width
(a) Cho $n(M - \hat M)^2/(2\sigma^2) = \tfrac{1}{2}$. Khi đó $|M - \hat M| = \sigma/\sqrt{n} = 2/\sqrt{12} = 0.577$ GeV. (b) Đó là cùng một con số: độ bất định chuẩn của trung bình $n$ số đọc, mỗi số đọc có độ lệch chuẩn $\sigma$. Việc $\ln L$ giảm $\tfrac{1}{2}$ sẽ trở thành một quy tắc chung cho các khoảng ở phần sau của chương này. (c) Số sự kiện gấp bốn làm khoảng cách giảm một nửa, còn $2/\sqrt{48} = 0.289$ GeV.
:::

::: answer exr:lik-three-levels
(a) 1,5, 2,24 và 2. (b) 1,5, 1,83 và 1,33. (c) Quy tắc Neyman, vì nó bỏ khoảng trống.
:::

::: solution exr:lik-three-levels
(a) Neyman: hai khoảng, $\sum 1/k_i = 1 + 1/3 = 4/3$, nên $\hat b = 2/(4/3) = 1.5$. Pearson: $\hat b = \sqrt{(1 + 9)/2} = \sqrt 5 = 2.24$. Poisson: số đếm trung bình, $(1 + 3)/2 = 2$. (b) Quy tắc Neyman phải bỏ khoảng trống, nên $\hat b$ vẫn là 1,5. Pearson: $\sqrt{10/3} = 1.83$. Poisson: $4/3 = 1.33$. (c) Một khoảng trống cũng là một phép đo. Nó cho biết mức ở đó có lẽ thấp. Một quy tắc bỏ qua nó chỉ khớp những khoảng tình cờ bắt được sự kiện, và cho kết quả quá cao khi mức thấp.
:::

::: answer exr:lik-pearson-bias
(a) $\mathrm{d}\chi^2/\mathrm{d}b = N - \sum k_i^2/b^2 = 0$. (b) $\hat b \approx \sqrt{b + b^2} = b\sqrt{1 + 1/b}$. (c) 1,73, 1,41 và 1,10, so với 1,69, 1,39 và 1,09 từ dữ liệu mô phỏng.
:::

::: solution exr:lik-pearson-bias
(a) Khai triển bình phương: $\chi^2(b) = \sum k_i^2/b - 2\sum k_i + N b$, với $N$ khoảng. Đạo hàm là $-\sum k_i^2/b^2 + N$. Nó bằng không khi $b^2 = \sum k_i^2/N$, trung bình của các $k_i^2$. (b) Với nhiều khoảng, trung bình của các $k_i^2$ gần với giá trị kì vọng $b + b^2$ của nó. Khi đó $\hat b \approx \sqrt{b + b^2}$, và $\hat b/b \approx \sqrt{1 + 1/b}$. (c) $\sqrt 3 = 1.73$, $\sqrt 2 = 1.41$ và $\sqrt{1.2} = 1.10$. Dữ liệu mô phỏng cho kết quả nhỏ hơn một chút, vì mỗi phép khớp lấy căn bậc hai của trung bình $k_i^2$ riêng của nó. Trung bình của một căn bậc hai nhỏ hơn căn bậc hai của trung bình, vì hàm căn bậc hai cong xuống.
:::
