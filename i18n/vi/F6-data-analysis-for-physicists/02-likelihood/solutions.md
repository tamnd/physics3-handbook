---
title: Lời giải
source: content/F6-data-analysis-for-physicists/02-likelihood/solutions.md
source_hash: "e59c8735"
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

::: answer chk:lik-binned-unbinned
1. Các số hạng $\ln \nu_j$ của những khoảng có một sự kiện, trong đó $\ln \nu_j = \ln f(m_i \mid \theta) + \ln(nw)$. Các số hạng $-\nu_j$ của mọi khoảng cộng lại thành $-n$, dù tham số là bao nhiêu.
2. $1 - 0.933 = 0.067$, chừng 7 phần trăm. Phần trên 150 GeV quá nhỏ, không đáng kể.
3. $s$ tốt nhất là 0. Tại $M$ đó dữ liệu không muốn có đỉnh, và $\ln L$ là của riêng phông phẳng.
:::

::: answer chk:lik-intervals
1. Đạo hàm bậc hai bằng $-4$, nên $\hat\sigma = 1/2$. Logarit hàm hợp lí là một parabol, và khoảng là 4,5 đến 5,5.
2. Với số đếm lớn, phân bố Poisson gần với phân bố Gauss, nên $\ln L$ gần với parabol trên cả khoảng. Độ cong $k/\mu^2$ của nó thay đổi ít từ 90 đến 110.
3. $z = \sqrt{2 \times 0.36} = 0.85$.
:::

::: answer chk:lik-toys
1. Ước lượng bị chệch xuống, trung bình 0,3 độ bất định của nó. Các khoảng có độ dài đúng.
2. $n/(n - 1) = 3/2$ lần.
3. Chỉ số đếm 0 phủ 0,3, vì khoảng của 1 bắt đầu từ 0,302. Vậy độ phủ là $e^{-0.3} = 0.741$.
:::

::: answer chk:lik-lab
1. Tại 125 GeV thừa số $A(M)$ bằng 1, nên một chương trình quên nó vẫn qua được phép thử. Tại 111 GeV nó bằng 0,691, và lỗi lộ ra.
2. $0.656 \times 15 = 9.8$ sự kiện, so với 7,1 của phép khớp chính. Miền này bỏ ra ngoài các sự kiện phông từ 136 đến 149 GeV. Vì thế phép khớp thấy mức phông thấp hơn, 0,26 sự kiện mỗi GeV so với 0,52, và dồn thêm sự kiện cho đỉnh.
3. Theo độ rộng: nó làm $\hat M$ dịch 1,16 GeV, còn miền khớp chỉ làm dịch nhiều nhất 0,36 GeV.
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

## Biểu đồ tần số và từng sự kiện

::: answer exr:lik-narrow-bins
(a) Mỗi khoảng rỗng góp $-\nu_j$, và mỗi khoảng có một sự kiện góp $\ln f(m_i \mid \theta) + \ln(nw) - \nu_j$. Tổng mọi $\nu_j$ là $n$, và $\ln(nw)$ như nhau với mọi sự kiện, nên chỉ $\sum_i \ln f(m_i \mid \theta)$ phụ thuộc $\theta$. (b) Số hạng $-\nu$, số sự kiện chờ đợi.
:::

::: solution exr:lik-narrow-bins
(a) Trong @eq:lik-binned, một khoảng có $k_j = 0$ góp $-\nu_j$, vì $0 \ln\nu_j = 0$ và $\ln 0! = 0$. Một khoảng có $k_j = 1$ góp $\ln\nu_j - \nu_j$, vì $\ln 1! = 0$. Đặt $\nu_j = n f(m_i \mid \theta)\, w$ cho khoảng chứa sự kiện $i$. Logarit của nó tách thành $\ln f(m_i \mid \theta) + \ln(nw)$. Gom mọi số hạng $-\nu_j$, của khoảng rỗng cũng như khoảng có sự kiện: chúng cộng lại thành $n$ lần diện tích của mật độ, tức $n$ với mọi $\theta$. $n$ số hạng $\ln(nw)$ cũng không phụ thuộc $\theta$. Vậy $\ln L = \sum_i \ln f(m_i \mid \theta) - n + n\ln(nw)$, tức @eq:lik-unbinned cộng một hằng số. (b) Nếu mô hình dự đoán tổng cộng $\nu$ sự kiện, các giá trị trung bình là $\nu_j = \nu f(m_j \mid \theta)\, w$ và tổng của chúng là $\nu$. Số hạng $-\nu$ giờ phụ thuộc một tham số nên còn lại, và mỗi sự kiện góp thêm $\ln\nu$. Đó là hàm hợp lí mở rộng. Cực đại của nó theo $\nu$ nằm ở $\hat\nu = n$, như với một số đếm Poisson.
:::

::: answer exr:lik-cms-window
(a) 4,71 sự kiện. (b) 0,962. (c) $4.71 + 6.82 = 11.5$ sự kiện, so với 12 sự kiện đếm được.
:::

::: solution exr:lik-cms-window
(a) Phông chứa $(1 - 0.253) \times 28 = 20.9$ sự kiện, trải đều trên 40 GeV. Cửa sổ rộng 9 GeV, nên nó chờ đợi $20.9 \times 9/40 = 4.71$ sự kiện phông. (b) Đỉnh là một hàm Gauss tại 124,64 GeV với $\sigma = 2$ GeV. Cửa sổ bắt đầu ở $(121 - 124.64)/2 = -1.82$ độ lệch chuẩn và kết thúc ở $(130 - 124.64)/2 = 2.68$. Hàm Gauss có $0.9963 - 0.0344 = 0.962$ diện tích nằm giữa hai điểm ấy. Ở đây $A(M)$ bằng 1 đến rất nhiều chữ số. (c) Đỉnh chứa $0.253 \times 28 = 7.09$ sự kiện, và $7.09 \times 0.962 = 6.82$ trong số đó rơi vào cửa sổ. Cộng với phông, được 11,5 sự kiện, so với 12 sự kiện đếm được. Phép khớp khớp với số đếm của Chương 1, dù nó không dùng cửa sổ nào.
:::

::: answer exr:lik-edge-area
(a) 0,5; 0,691 và 0,841. (b) $0.5 \times 0.691 + 0.5 = 0.846$. Nó sẽ né các đỉnh gần mép miền.
:::

::: solution exr:lik-edge-area
(a) Điểm 110 GeV nằm dưới tâm $(M - 110)/2$ độ lệch chuẩn, nên phần hàm Gauss phía trên nó là $\Phi((M - 110)/2)$. Phần trên 150 GeV không đáng kể với các $M$ này. Tại $M = 110$ GeV, nửa hàm Gauss nằm dưới miền, nên $A = 0.5$. Tại 111 GeV, $A = \Phi(0.5) = 0.691$. Tại 112 GeV, $A = \Phi(1) = 0.841$. (b) Thiếu $A$, số hạng đỉnh có diện tích $s A(M)$ thay vì $s$, nên mật độ có diện tích $0.5 \times 0.691 + 0.5 = 0.846$. Khi đó mọi sự kiện nhận một mật độ nhỏ hơn mức đáng có, và $\ln L$ quá thấp. Chương trình sẽ ưa những giá trị $M$ mà không mất gì, xa các mép, bất kể dữ liệu nói gì.
:::

## Khoảng từ hàm hợp lí

::: answer exr:lik-poisson-four
(a) 2 đến 6. (b) 2,32 đến 6,35. (c) Phía trên, 2,35 so với 1,68.
:::

::: solution exr:lik-poisson-four
(a) Độ cong cho $\hat\sigma = \sqrt{4} = 2$, nên khoảng là $4 \pm 2$. (b) Hai đầu mút là nghiệm của $4\ln\mu - \mu = 4\ln 4 - 4 - \tfrac{1}{2}$. Một phép dò, hay hàm `Interval`, cho 2,32 và 6,35. Kiểm tra đầu dưới: $4\ln(2.318/4) - 2.318 + 4 = -2.183 + 1.682 = -0.50$. (c) Khoảng vươn 2,35 lên trên 4 và 1,68 xuống dưới. Logarit hàm hợp lí Poisson giảm dốc về phía $\mu = 0$, nơi nó tiến tới $-\infty$, và giảm chậm về phía $\mu$ lớn, nơi nó chỉ giảm như $-\mu$.
:::

::: answer exr:lik-lifetime-expand
(a) và (b) Xem lời giải. (c) 1,82 và 2,83 μs, cách hai đầu mút chính xác không quá 0,01 μs.
:::

::: solution exr:lik-lifetime-expand
(a) $\ln L(\tau) = -n\ln\tau - n\hat\tau/\tau$, vì tổng các thời gian là $n\hat\tau$. Tại $\hat\tau$ nó bằng $-n\ln\hat\tau - n$. Hiệu là $-n\ln(\tau/\hat\tau) - n\hat\tau/\tau + n = -n(\ln x + 1/x - 1)$. (b) Đặt $x = 1 + e$. Khi đó $\ln(1 + e) = e - e^2/2 + e^3/3$ và $1/(1 + e) = 1 - e + e^2 - e^3$, đến lũy thừa bậc ba. Tổng của chúng trừ 1 là $e^2/2 - 2e^3/3$. Hai đầu mút là nghiệm của $e^2/2 - 2e^3/3 = 1/2n$. Bỏ số hạng bậc ba, $e = \pm 1/\sqrt{n}$. Thử $e = a + c$ với $a = \pm 1/\sqrt{n}$ và $c$ nhỏ. Ở bậc thấp nhất, $ac - 2a^3/3 = 0$, nên $c = 2a^2/3 = 2/3n$. Cả hai đầu mút cùng dịch lên $2/3n$ lần $\hat\tau$. (c) Với $n = 20$: $1 \pm 0.2236 + 0.0333$, tức 0,810 và 1,257. Nhân với 2,25 μs, được 1,82 và 2,83 μs. Hai đầu mút chính xác là 1,81 và 2,84 μs.
:::

::: answer exr:lik-rate-interval
(a) $\ln L = n\ln\lambda - \lambda\sum t_i$, và $\hat\lambda = 1/\hat\tau = 0.444$ μs⁻¹. (b) 0,352 đến 0,551 μs⁻¹. (c) 0,345 đến 0,544 μs⁻¹ từ độ cong theo $\lambda$, và 0,363 đến 0,572 μs⁻¹ từ độ cong theo $\tau$.
:::

::: solution exr:lik-rate-interval
(a) Mỗi thời gian có mật độ $\lambda e^{-\lambda t}$, nên $\ln L = n\ln\lambda - \lambda\sum t_i$. Đạo hàm $n/\lambda - \sum t_i$ bằng không tại $\hat\lambda = n/\sum t_i = 1/\hat\tau = 0.444$ μs⁻¹. (b) Đặt $\lambda = 1/\tau$: khi đó $\ln L(\lambda) = -n\ln\tau - \sum t_i/\tau$, đúng là $\ln L(\tau)$ từng số hạng một. Vậy độ giảm từ đỉnh như nhau tại các điểm tương ứng, và độ giảm $1/2$ xảy ra tại $\lambda = 1/2.84$ và $1/1.81$, tức 0,352 và 0,551 μs⁻¹. (c) Đạo hàm bậc hai theo $\lambda$ là $-n/\lambda^2$, nên $\hat\sigma_\lambda = \hat\lambda/\sqrt{n} = 0.099$ μs⁻¹, và khoảng là 0,345 đến 0,544 μs⁻¹. Độ cong theo $\tau$ cho $2.25 \pm 0.50$, tức 1,75 đến 2,75 μs, lộn ngược lại thành 0,363 đến 0,572 μs⁻¹. Quy tắc độ cong giả định $\ln L$ là parabol theo tham số được dùng. Nó không thể là parabol theo cả $\tau$ lẫn $1/\tau$, nên ít nhất một trong hai đáp số bị lệch. Độ giảm $1/2$ chỉ dùng các giá trị của $L$, vốn không quan tâm tham số được gọi tên thế nào.
:::

::: answer exr:lik-z-gap
(a) $z = 1.44$ với xác suất 0,15, và $z = 0.85$ với xác suất 0,40. (b) Độ phân giải phải đến từ dữ liệu, không phải từ đáp số ta mong muốn.
:::

::: solution exr:lik-z-gap
(a) Với 0,9 GeV, độ giảm là 1,04, nên $z = \sqrt{2.08} = 1.44$. Một biến Gauss rơi xa hơn 1,44 độ lệch chuẩn về một phía với xác suất 0,075, nên về phía nào cũng được với xác suất 0,15. Với 2,1 GeV, độ giảm là 0,36, $z = \sqrt{0.72} = 0.85$, và xác suất là 0,40. (b) Độ phân giải là một tính chất của máy dò, mà Chương 1 ước lượng từ độ rộng của đỉnh Z là chừng 1,5 GeV, trong khoảng từ 0,9 đến 2,1 GeV. Chọn giá trị làm khoảng cách nhỏ nhất là dùng khoảng cách hai lần: một lần để chọn mô hình và một lần để đánh giá nó. Báo cáo trung thực đưa ra kết quả trên cả dải cho phép, $z$ từ 1,44 đến 0,85, và Chương 8 chỉ cách gộp dải ấy vào một khoảng.
:::

::: answer exr:lik-cramer-rao
(a) $I = n/\tau^2$, và phương sai của $\bar t$ là $\tau^2/n$. (b) Trung vị có phương sai $\tau^2/n$, và chia cho $\ln 2$ cho $\tau^2/(n(\ln 2)^2) = 2.08\,\tau^2/n$. (c) Gấp 2,08 lần.
:::

::: solution exr:lik-cramer-rao
(a) Từ $\ln L = -n\ln\tau - \sum t_i/\tau$, đạo hàm bậc hai là $n/\tau^2 - 2\sum t_i/\tau^3$. Trung bình của $\sum t_i$ là $n\tau$, nên trung bình của đạo hàm bậc hai là $n/\tau^2 - 2n/\tau^2 = -n/\tau^2$. Vậy $I = n/\tau^2$ và giới hạn là $\tau^2/n$. Mỗi thời gian có phương sai $\tau^2$, nên trung bình của chúng có phương sai $\tau^2/n$, đúng bằng giới hạn. (b) Trung vị của phân bố mũ là $m_0 = \tau\ln 2$, nơi mật độ bằng $e^{-\ln 2}/\tau = 1/2\tau$. Phương sai của trung vị mẫu là $1/(4n \cdot 1/4\tau^2) = \tau^2/n$. Chia trung vị cho $\ln 2 = 0.693$ thì phương sai chia cho $0.693^2 = 0.480$, được $2.08\,\tau^2/n$. (c) Phương sai giảm như $1/n$, nên $\tilde\tau$ cần số muon gấp 2,08 lần để có cùng độ chính xác. Trung vị bỏ đi thông tin mỗi thời gian dài nằm xa nó bao nhiêu, còn trung bình thì dùng thông tin ấy.
:::

::: hint exr:lik-cramer-rao
Ở (a), hãy lấy trung bình của $\sum t_i$ trước tiên. Ở (b), mật độ tại trung vị bằng một nửa giá trị của nó tại $t = 0$.
:::

## Kiểm tra một ước lượng bằng dữ liệu mô phỏng

::: answer exr:lik-pull-meaning
(a) Một độ chệch lên trên bằng nửa độ bất định. (b) Các khoảng dài gấp đôi mức cần. (c) Một phép khớp đôi khi tìm ra nghiệm sai; độ lệch chuẩn không phải là cách tóm tắt đúng.
:::

::: solution exr:lik-pull-meaning
(a) Các ước lượng trung bình rơi cao hơn giá trị thật nửa độ bất định của chúng, nên ước lượng bị chệch lên. Độ rộng 1 cho biết các độ bất định là đúng. (b) Các ước lượng chỉ tản mát bằng một nửa mức mà khoảng của chúng tuyên bố. Các khoảng dài gấp đôi, và chúng chứa giá trị thật trong chừng 95 phần trăm số bộ thay vì 68. (c) Phần giữa đúng, nhưng cứ 100 bộ thì có 3 bộ mà phép khớp rơi rất xa, như các đỉnh bị mất ở @sec:lik-toys. Vài bộ ấy chi phối độ lệch chuẩn của mọi độ lệch chuẩn hoá. Hãy xem từng bộ một, báo cáo các phân vị của độ lệch chuẩn hoá thay vì độ lệch chuẩn, và đếm riêng tỉ lệ các phép khớp bị lạc.
:::

::: answer exr:lik-coverage-one
(a) Khoảng của 1, 2 và 3. (b) $e^{-2}(2 + 2 + 4/3) = 0.722$. (c) Đầu dưới của chúng nằm trên 2.
:::

::: solution exr:lik-coverage-one
(a) Khoảng của 0 kết thúc ở 0,5, dưới 2. Khoảng của 1, 2 và 3 trải từ dưới 2 lên trên 2. Khoảng của 4 bắt đầu ở 2,318, trên 2. (b) Độ phủ là $P(1 \mid 2) + P(2 \mid 2) + P(3 \mid 2) = e^{-2}(2 + 4/2 + 8/6) = 5.333\, e^{-2} = 0.722$. Đó là một điểm trên @fig:lik-coverage, và `Coverage(2)` cho cùng kết quả. (c) Đầu dưới của khoảng tăng theo số đếm, và với số đếm 4 nó đã là 2,318. Vậy không số đếm nào lớn hơn phủ $\mu = 2$.
:::

::: answer exr:lik-rate-bias
(a) Xem lời giải. (b) $5/4 = 1.25$, đúng như phép thử tìm thấy. (c) Từ 101 thời gian trở lên.
:::

::: solution exr:lik-rate-bias
(a) Trung bình của $n/T$ là $\int_0^\infty (n/T)\, T^{n-1} e^{-T/\tau}\,\mathrm{d}T / ((n-1)!\,\tau^n)$. Tích phân là của $T^{n-2} e^{-T/\tau}$, bằng $(n-2)!\,\tau^{n-1}$. Vậy trung bình là $n (n-2)!\,\tau^{n-1}/((n-1)!\,\tau^n) = n/((n-1)\tau)$. (b) Với $n = 5$, thừa số là $5/4 = 1.25$, nên trung bình của $\hat\lambda$ là $1.25/\tau$, đúng như `TestRateBias` tìm thấy. (c) Độ chệch là $n/(n-1) - 1 = 1/(n-1)$. Nó không quá 0,01 khi $n - 1 \ge 100$, tức từ 101 thời gian phân rã trở lên.
:::

## Thực hành: khối lượng của đỉnh

::: answer exr:lik-lab-width
(a) 0,58 GeV. (b) $\sqrt{1.37^2 + 0.58^2} = 1.49$ GeV. (c) CMS có tổng cộng 0,64 GeV, nhỏ hơn 2,3 lần. Kết quả $124.6 \pm 1.5$ GeV phù hợp với 125,20 GeV.
:::

::: solution exr:lik-lab-width
(a) Độ trải là $125.41 - 124.25 = 1.16$ GeV, và một nửa của nó là 0,58 GeV. (b) Trung bình hai nửa khoảng là $(1.41 + 1.33)/2 = 1.37$ GeV. Cộng theo bình phương, $\sqrt{1.37^2 + 0.58^2} = \sqrt{1.877 + 0.336} = 1.49$ GeV. (c) Tổng của CMS là $\sqrt{0.4^2 + 0.5^2} = 0.64$ GeV, nên của ta lớn hơn 2,3 lần. Kết quả của ta là $124.6 \pm 1.5$ GeV, và 125,20 GeV cách nó 0,4 độ bất định. Lấy một nửa độ trải là một quy tắc thô. Chương 8 thay nó bằng một phép khớp cho độ rộng thay đổi.
:::
