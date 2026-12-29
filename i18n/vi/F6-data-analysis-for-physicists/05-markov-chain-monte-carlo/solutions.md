---
title: Lời giải
source: content/F6-data-analysis-for-physicists/05-markov-chain-monte-carlo/solutions.md
source_hash: "0ed4339a"
translator: agent:m1ch08
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mcm-ready
1. Trung bình là 13 và độ lệch chuẩn là $\sqrt{13} = 3.61$.
2. Lưới $100^6 = 10^{12}$ ô mất $10^6$ s, khoảng 12 ngày.
3. Theo @eq:bay-slice, bề rộng là $\sqrt{1 - 0.9^2} = 0.436$.
4. Với $u = \sqrt{z}$ và $\mathrm{d}u/\mathrm{d}z = 1/(2\sqrt{z})$, mật độ là $1/(2\sqrt{z})$ khi $1 \le z \le 4$.
:::

::: answer chk:mcm-metropolis-hastings
1. Xác suất là $e^{-4.0 + 3.2} = e^{-0.8} = 0.449$.
2. Nó chỉ dùng tỉ số của hậu nghiệm tại hai điểm, và bằng chứng chia cả hai nên triệt tiêu.
3. Bước chuyển được đề xuất trong một nửa số lần và được chấp nhận với xác suất $\min(1, 0.2/0.3) = 2/3$, nên $P_{23} = 1/3$.
:::

::: answer chk:mcm-tuning
1. Tỉ lệ là $(2/\pi) \arctan 1 = 0.5$.
2. Bước bằng $2.38/\sqrt{50} = 0.337$ lần $\sigma_i$ theo tọa độ $i$. Tỉ lệ nên gần 0,234; ô (b) của @fig:mcm-accept cho khoảng 0,24 với $d = 50$.
3. Ít nhất là 300 điểm đầu tiên, và để an toàn thì nhiều hơn, chẳng hạn 1000 điểm đầu tiên. Mức gần $-2$ gợi ý khoảng 4 tham số, vì một hậu nghiệm Gauss của $d$ tham số trung bình nằm thấp hơn đỉnh của nó $d/2$.
:::

::: answer chk:mcm-ensemble
1. Điểm được đề xuất là $y = (0, 0) + 2\,[(1, 1) - (0, 0)] = (2, 2)$. Thừa số nằm giữa $\tfrac12$ và 2.
2. Xác suất là $\min(1, 2^2 \times 0.3) = \min(1, 1.2) = 1$: bước luôn được chấp nhận.
3. Mọi đề xuất đều nằm trên một đường thẳng qua hai người đi. Những người đi trên một đường thẳng sẽ ở mãi trên đó, và phần còn lại của không gian không bao giờ được lấy mẫu.
:::

## Thuật toán Metropolis-Hastings

::: answer exr:mcm-predict-check
(a) Chuỗi chấp nhận 21,4 phần trăm, xa gấp 36 lần. (b) Không. (c) Nó thôi tăng, ở gần 0,02. Một bước dài dọc theo thung lũng và ngắn theo chiều ngang.
:::

::: solution exr:mcm-predict-check
(a) Bảng của @sec:mcm-tuning cho các bước nhảy bình phương trung bình $1.55 \times 10^{-5}$ và $4.3 \times 10^{-7}$ theo $\Delta$, chênh nhau 36 lần. Một tỉ lệ chấp nhận cao nghĩa là các bước ngắn, chứ không phải tiến nhanh. (b) Không. Ở bước 50, log của hậu nghiệm nằm thấp hơn giá trị của nó tại trung bình của lưới 160 và 79. Các điểm của giai đoạn khởi động ghi lại đường đi từ điểm xuất phát. (c) Bước nhảy bằng 0,0199 ở bội 0,4 và 0,0205 ở bội 1. Một bước dài hơn dọc theo trục sẽ rời khỏi thung lũng và bị từ chối. Thung lũng cần những bước dài theo chiều dọc và ngắn theo chiều ngang của nó. Các đường thẳng nối những người đi của tập hợp cho đúng những bước như thế.
:::

::: answer exr:mcm-first-steps
(a) 0,92. (b) 0,46. (c) Lại là 8,004. (d) Nó từ chối đề xuất và lặp lại điểm của mình.
:::

::: solution exr:mcm-first-steps
(a) Tỉ số là $(10.658/12)^{12} e^{12 - 10.658} = e^{-1.423 + 1.342} = e^{-0.081} = 0.922$. (b) Tỉ số là $(8.004/10.658)^{12} e^{10.658 - 8.004} = e^{-3.437 + 2.654} = e^{-0.783} = 0.457$. (c) Một bước bị từ chối lặp lại điểm cũ, nên điểm thứ ba là 8,004. Phép kiểm thử kiểm tra rằng điểm thứ hai và điểm thứ ba bằng nhau. (d) Tại đó log của hậu nghiệm bằng $-\infty$, nên $\ln u < -\infty$ sai với mọi $u$, và chuỗi đứng nguyên chỗ cũ. Một trung bình âm có hậu nghiệm bằng không.
:::

::: answer exr:mcm-repeat
(a) $1/a(\theta)$. (b) Thời gian chuỗi ở một điểm bằng số lần ghé thăm nhân với $1/a$. (c) Trung bình dời lên, tới 13,14: các bước từ $\mu$ nhỏ hay rơi xuống dưới không.
:::

::: solution exr:mcm-repeat
(a) Ở mỗi bước, chuỗi rời $\theta$ với xác suất $a(\theta)$. Số bước nó ở lại đó tuân theo phân bố hình học, với trung bình $1/a(\theta)$.

(b) Gọi $f(\theta)$ là mật độ của các điểm phân biệt gần $\theta$. Trung bình mỗi điểm được đếm $1/a(\theta)$ lần, nên chuỗi dành ở đó một phần số bước tỉ lệ với $f(\theta)/a(\theta)$. Phần ấy bằng $p(\theta)$, nên $f(\theta) \propto p(\theta)\, a(\theta)$.

(c) Tỉ lệ $a$ tăng theo $\mu$, nên các điểm phân biệt cho $\mu$ lớn nhiều trọng số hơn so với $p$, và trung bình dời lên. Tích phân của $p\, a$ trên một lưới mịn cho trung bình 13,14 và độ lệch chuẩn 3,58, so với 13 và 3,61. Từ $\mu = 6$, một bước có độ rộng 4 rơi xuống dưới không với xác suất 0,07, và những bước ấy luôn bị từ chối. Ở phía thấp của đỉnh, các bước về phía $\mu$ nhỏ hơn cũng đi xuống dốc gắt hơn.
:::

::: answer exr:mcm-two-state
(a) $P_{11} = 4/7$, $P_{12} = 3/7$, $P_{21} = 1$, $P_{22} = 0$. (b) $-3/7 = -0.429$. (c) $P$ hoán đổi hai trạng thái; phân bố đích là dừng, nhưng chuỗi cứ luân phiên và không bao giờ đạt tới nó.
:::

::: solution exr:mcm-two-state
(a) Một bước từ 1 sang 2 luôn được đề xuất và được chấp nhận với xác suất $\min(1, 0.3/0.7) = 3/7$. Một bước từ 2 sang 1 luôn được chấp nhận. Vậy
$$ P = \begin{pmatrix} 4/7 & 3/7 \\ 1 & 0 \end{pmatrix} . $$
Các dòng chảy là $0.7 \times 3/7 = 0.3$ và $0.3 \times 1 = 0.3$, bằng nhau.

(b) Gọi $f$ là xác suất của trạng thái 1. Sau một bước, nó bằng $f' = f(1 - P_{12}) + (1 - f) P_{21}$. Phân bố đích thỏa mãn cùng phương trình ấy, $\pi_1 = \pi_1(1 - P_{12}) + \pi_2 P_{21}$. Trừ hai vế cho nhau: $f' - \pi_1 = (f - \pi_1)(1 - P_{12} - P_{21})$. Thừa số là $1 - 3/7 - 1 = -3/7$. Ở mỗi bước, hiệu đổi dấu và độ lớn của nó được nhân với 0,429, nên sau 10 bước nó còn $2 \times 10^{-4}$ lần giá trị ban đầu.

(c) Với $\pi = (0.5, 0.5)$, mọi bước đều được chấp nhận, và $P = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$. Chuỗi đi 1, 2, 1, 2 và cứ thế. Phân bố đích là dừng, vì $(0.5, 0.5)\,P = (0.5, 0.5)$. Nhưng thừa số của (b) bằng $-1$, và một chuỗi từ trạng thái 1 không bao giờ quên điểm xuất phát. Đây là chuỗi tuần hoàn mà @sec:mcm-metropolis-hastings loại ra. Trung bình theo thời gian của nó vẫn là $(0.5, 0.5)$.
:::

::: answer exr:mcm-hastings-factor
(a) $q(\mu' \mid \mu) = \exp[-(\ln \mu' - \ln \mu)^2/2s^2]/(\sqrt{2\pi}\, s\, \mu')$. (d) 12.
:::

::: solution exr:mcm-hastings-factor
(a) Biến $w = \ln \mu'$ có mật độ Gauss $G(w) = \exp[-(w - \ln \mu)^2/2s^2]/(\sqrt{2\pi}\, s)$. Với $\mathrm{d}w/\mathrm{d}\mu' = 1/\mu'$, @eq:prb-density-change cho $q(\mu' \mid \mu) = G/\mu'$.

(b) Hàm Gauss chỉ phụ thuộc vào $(\ln \mu' - \ln \mu)^2$, giống nhau cho cả hai chiều. Vậy tỉ số là $(G/\mu)/(G/\mu') = \mu'/\mu$.

(c) Thiếu hệ số, bước từ $\mu$ sang $\mu'$ được chấp nhận với $\min(1, p(\mu')/p(\mu))$. Với phân bố đích $\pi = p/\mu$, dòng chảy từ $\mu$ sang $\mu'$ là $[p(\mu)/\mu]\,[G/\mu']\,\min[1, p(\mu')/p(\mu)] = G \min[p(\mu), p(\mu')]/(\mu \mu')$. Dòng chảy ngược lại là cùng biểu thức ấy với hai điểm đổi chỗ, và biểu thức đối xứng. Vậy chuỗi có cân bằng chi tiết với $p(\mu)/\mu$.

(d) Ta có $\mu^{12} e^{-\mu}/\mu = \mu^{11} e^{-\mu}$, mật độ gamma có trung bình 12. Chuỗi của `TestHastings` cho 12,031.
:::

::: answer exr:mcm-cost
(a) Lưới rẻ hơn: chi phí của nó bằng một phần mười. (b) Từ $d = 3$. (c) Lưới mất $10^{34}$ s; chuỗi mất 1 s.
:::

::: solution exr:mcm-cost
(a) Lưới cần $100^2 = 10^4$ lần tính và chuỗi cần $10^5$, nhiều gấp mười. Với các siêu tân tinh, lưới của Chương 4 có 15 360 ô, so với 100 000 bước của chuỗi. (b) Với $d = 3$, lưới cần $10^6$ và chuỗi cần $1.5 \times 10^5$. Với mỗi tham số mới, lưới bị nhân lên 100 lần, còn chuỗi chỉ thêm $50\,000$ bước, nên chuỗi giữ được phần hơn. (c) Lưới cần $10^{40}$ lần tính, tức $10^{34}$ s, gấp $2 \times 10^{16}$ lần tuổi của vũ trụ. Chuỗi cần $10^6$ lần tính, một giây.
:::

## Điều chỉnh một chuỗi

::: answer exr:mcm-rate
(b) $\mathrm{var}\,u = s^2$, $\mathrm{var}\,v = 4 + s^2$, $\rho = s/\sqrt{4 + s^2}$. (c) $a = 1 - (2/\pi)\arcsin \rho = (2/\pi) \arctan(2/s)$.
:::

::: hint exr:mcm-rate
Với (a), $p(\theta) \min[1, p(\theta')/p(\theta)] = \min[p(\theta), p(\theta')]$, và việc đổi tên $\theta$ với $\theta'$ cho nhau không làm thay đổi $q$. Với (b), hãy tính hiệp phương sai của $u$ và $v$ từ $\theta$ và $z$ độc lập. Với (c), bước chắc chắn được chấp nhận khi $u$ và $v$ trái dấu, và $\arcsin(s/\sqrt{4 + s^2}) = \arctan(s/2)$.
:::

::: solution exr:mcm-rate
(a) Tỉ lệ chấp nhận trung bình là
$$ a = \iint p(\theta)\, q(\theta' \mid \theta) \min\!\left[1, \frac{p(\theta')}{p(\theta)}\right] \mathrm{d}\theta\, \mathrm{d}\theta' = \iint q(\theta' \mid \theta) \min[p(\theta), p(\theta')]\, \mathrm{d}\theta\, \mathrm{d}\theta' . $$
Chia mặt phẳng thành phần $|\theta'| > |\theta|$ và phần $|\theta'| < |\theta|$. Vì $q$ đối xứng, việc đổi tên $\theta$ với $\theta'$ biến phần này thành phần kia, nên hai phần bằng nhau. Trong phần $|\theta'| < |\theta|$, mật độ nhỏ hơn trong hai mật độ là $p(\theta)$. Vậy $a = 2 \iint_{|\theta'| < |\theta|} p(\theta)\, q(\theta' \mid \theta)$. Đó là hai lần xác suất để $|\theta'| < |\theta|$ khi $\theta$ rút từ $p$ và $\theta'$ rút từ đề xuất.

(b) Ta có $\theta'^2 - \theta^2 = (\theta' - \theta)(\theta' + \theta) = s z\,(2\theta + s z) = uv$. Vì $\theta$ và $z$ độc lập với phương sai 1, $\mathrm{var}\,u = s^2$, $\mathrm{var}\,v = 4 + s^2$ và $\mathrm{cov}(u, v) = s^2$. Vậy $\rho = s^2/(s\sqrt{4 + s^2}) = s/\sqrt{4 + s^2}$.

(c) Điều kiện $|\theta'| < |\theta|$ nghĩa là $uv < 0$, tức trái dấu, với xác suất $\tfrac12 - \arcsin(\rho)/\pi$. Vậy $a = 1 - (2/\pi) \arcsin \rho$. Một góc có sin bằng $s/\sqrt{4 + s^2}$ thì có tang bằng $s/2$, nên $\arcsin \rho = \arctan(s/2)$. Cuối cùng, $\arctan(s/2) + \arctan(2/s) = \pi/2$ cho $a = (2/\pi) \arctan(2/s)$. Khi $s \to 0$, nó tiến tới 1, còn khi $s$ lớn, nó tiến tới $4/(\pi s)$.
:::

::: answer exr:mcm-tilt
(b) Tỉ lệ bằng tỉ lệ của một phân bố đích không tương quan. (c) Khoảng 35,5 phần trăm, so với 21,4 phần trăm khi bước dọc theo trục.
:::

::: solution exr:mcm-tilt
(a) Số mũ của phân bố đích là $-\tfrac12 (\theta - m)^\mathsf{T} \Sigma^{-1} (\theta - m)$. Với $\theta - m = L u$ và $\Sigma^{-1} = (L^\mathsf{T})^{-1} L^{-1}$, nó bằng $-\tfrac12 u^\mathsf{T} u$, phân bố chuẩn tắc ở mỗi tọa độ. Đề xuất $\theta' = \theta + s L z$ trở thành $L u' = L u + s L z$, nên $u' = u + s z$.

(b) Tỉ số $p(\theta')/p(\theta)$ như nhau trong cả hai bộ biến, nên mỗi lần chấp nhận là cùng một biến cố. Chuỗi theo $\theta$ chấp nhận với tần suất đúng như chuỗi trên một phân bố đích tròn theo $u$, dù $\Sigma$ là gì.

(c) Ô (b) của @fig:mcm-accept cho 0,355 với $d = 2$. Hậu nghiệm của các siêu tân tinh gần với Gauss, nên một bước rút từ ma trận hiệp phương sai của nó sẽ chấp nhận khoảng 35 phần trăm. Các bước dọc theo trục chấp nhận 21,4 phần trăm, vì chúng cắt ngang bề rộng hẹp của hình bầu dục nằm nghiêng.
:::

::: answer exr:mcm-burnin-level
(a) Trung bình $-d/2$ và độ lệch chuẩn $\sqrt{d/2}$. (b) Giá trị là $-1 \pm 1$, nên trung bình của 151 điểm độc lập sẽ có sai số 0,081. Hai chuỗi lệch 1,6 và 2,1 lần sai số ấy. (c) Các điểm có tương quan với nhau.
:::

::: solution exr:mcm-burnin-level
(a) Phân bố khi bình phương với $d$ bậc tự do có trung bình $d$ và phương sai $2d$. Một nửa của nó có trung bình $d/2$ và độ lệch chuẩn $\sqrt{2d}/2 = \sqrt{d/2}$.

(b) Với $d = 2$, trung bình là $-1$ và độ lệch chuẩn là 1. Với 151 điểm độc lập, trung bình có sai số $1/\sqrt{151} = 0.081$. Hai chuỗi khác $-1$ một lượng 0,13 và 0,17, tức 1,6 và 2,1 lần sai số ấy. Mốc so sánh là giá trị tại trung bình của lưới, nằm gần đỉnh.

(c) Các điểm kề nhau của một chuỗi ở gần nhau, và chuỗi của @fig:mcm-path chỉ chuyển đi một bước trong năm. Khi đó 151 điểm chứa ít giá trị độc lập hơn 151 rất nhiều, và sai số của trung bình của chúng gấp vài lần 0,081. Các chênh lệch nằm gọn trong sai số ấy.
:::

::: answer exr:mcm-moving
(a) Phân bố đích hẹp theo chiều ngang của elip. (b) 0,436 và 0,141. (c) Chuỗi chưa khám phá hết elip.
:::

::: solution exr:mcm-moving
(a) Theo chiều ngang của elip, phân bố đích có bề rộng $\sqrt{1 - r^2}$, một lát cắt kiểu @eq:bay-slice. Một bước dài hơn nhiều so với bề rộng ấy sẽ rơi ra ngoài phân bố đích theo phần lớn các hướng và bị từ chối. (b) Ta có $\sqrt{1 - 0.81} = 0.436$ và $\sqrt{1 - 0.9801} = 0.141$. Ở $r = 0.99$, bước 1 dài gấp bảy lần bề rộng ấy, và chỉ 11,8 phần trăm số bước được chấp nhận. (c) Độ lệch chuẩn 0,71 nghĩa là chuỗi mới thấy một phần chiều dài của elip. Các bước ngắn của nó đi dọc thung lũng như một bước đi ngẫu nhiên chậm chạp, và 1000 bước như thế là quá ít. Các bước phải ngắn để được chấp nhận và dài để đi xa, và @sec:mcm-ensemble giải quyết mâu thuẫn ấy.
:::

## Một tập hợp người đi

::: answer exr:mcm-zdraw
(a) $1/[2(\sqrt{a} - 1/\sqrt{a})]$, bằng $1/\sqrt{2}$ khi $a = 2$. (c) Trung bình $7/6 = 1.167$ và trung vị $1.125$.
:::

::: solution exr:mcm-zdraw
(a) Ta có $\int_{1/a}^{a} z^{-1/2}\, \mathrm{d}z = 2(\sqrt{a} - 1/\sqrt{a})$, nên hằng số là nghịch đảo của nó. Với $a = 2$, hằng số bằng $1/(2 \times 0.7071) = 0.7071$.

(b) Đại lượng $\sqrt{z} = u/\sqrt{a}$ phân bố đều trên $[1/\sqrt{a}, \sqrt{a}]$, nên mật độ của nó là hằng số theo $w = \sqrt{z}$. Với $\mathrm{d}w/\mathrm{d}z = 1/(2\sqrt{z})$, @eq:prb-density-change cho một mật độ tỉ lệ với $1/\sqrt{z}$.

(c) Trung bình là $c \int z^{1/2}\, \mathrm{d}z = c\, \tfrac{2}{3} (a^{3/2} - a^{-3/2})$. Với $a = 2$, nó bằng $0.7071 \times \tfrac23 \times 2.475 = 1.167$, đúng bằng $7/6$. Trung vị của $\sqrt{z}$ là điểm giữa của miền giá trị, $(0.7071 + 1.4142)/2 = 1.0607$, nên trung vị của $z$ là $1.0607^2 = 1.125$. Trung bình lớn hơn 1: các bước rời xa $x_j$ dài hơn một chút so với các bước tiến lại gần nó.
:::

::: answer exr:mcm-zfactor
(a) $g(z)/(r^d z^{d-1})$, sai khác một hằng số. (b) Tỉ số của đề xuất ngược trên đề xuất xuôi là $z^{d-1}$.
:::

::: hint exr:mcm-zfactor
Với (a), thừa số $z$ cố định khoảng cách $\rho = zr$, nên $\mathrm{d}\rho = r\, \mathrm{d}z$, và xác suất trải ra trên một lớp vỏ có diện tích $\rho^{d-1}\, \mathrm{d}\Omega$. Với (b), điểm $y$ cách $x_j$ một khoảng $zr$, nên bước quay lại có $zr$ thay cho $r$ và $1/z$ thay cho $z$.
:::

::: solution exr:mcm-zfactor
(a) Đề xuất nằm cách $x_j$ một khoảng $\rho = z r$, nên $\mathrm{d}\rho = r\, \mathrm{d}z$. Xác suất $g(z)\, \mathrm{d}z = g(z)\, \mathrm{d}\rho/r$ trải ra trên thể tích $\rho^{d-1}\, \mathrm{d}\rho\, \mathrm{d}\Omega$, với hướng đã cố định. Vậy mật độ trong $d$ chiều tỉ lệ với $g(z)/(r \rho^{d-1}) = g(z)/(r^d z^{d-1})$.

(b) Bước quay lại xuất phát từ $y$, cách $x_j$ một khoảng $zr$, và cần thừa số $1/z$. Mật độ của nó tỉ lệ với $g(1/z)/[(zr)^d z^{-(d-1)}] = g(1/z)/(z r^d)$. Với $g(z) = c\, z^{-1/2}$, ta có $g(1/z) = c\, z^{1/2} = z\, g(z)$. Vậy mật độ quay lại là $g(z)/r^d$, và tỉ số của chiều ngược trên chiều xuôi là $z^{d-1}$.

(c) Đưa tỉ số này vào @eq:mcm-hastings: $\alpha = \min[1, z^{d-1}\, p(y)/p(x_k)]$, chính là @eq:mcm-stretch-accept. Người đi $x_j$ đứng yên trong lúc dịch chuyển, và nó được chọn theo cùng một cách ở cả hai chiều, nên nó không thêm thừa số nào.
:::

::: answer exr:mcm-line
(a) Một đề xuất là một tổ hợp của hai điểm của mặt phẳng. (b) Mỗi lượt, tập hợp có thể lớn lên tới $a$ lần. (c) Chỉ cần $d + 1$ người đi là có thể trải ra khắp không gian; nhiều hơn thế giữ cho tập hợp khỏi sụp xuống, và sau giai đoạn khởi động, họ không tốn thêm gì cho mỗi lần tính.
:::

::: solution exr:mcm-line
(a) Ta có $y = (1 - z)\, x_j + z\, x_k$, và các trọng số cộng lại bằng 1. Hai điểm có $j_0 = 1$ cho $j_0 = (1 - z) + z = 1$. Vậy mọi đề xuất và mọi người đi đều ở lại trong mặt phẳng.

(b) Đám người đi nhỏ, nhưng có độ trải theo mọi hướng, nên những người đi trải ra khắp không gian. Mỗi bước có thể kéo giãn khoảng cách giữa hai người đi tới $a = 2$ lần. Trong giai đoạn khởi động 250 lượt, đám lớn lên tới cỡ của hậu nghiệm. Nhờ tính bất biến afin, một đám nhỏ không khó hơn một đám lớn có cùng hình dạng.

(c) Các đường thẳng nối $d + 1$ điểm không cùng nằm trên một mặt phẳng vươn tới mọi hướng của một không gian $d$ chiều. Có điều, với ít người đi như thế, mỗi người chỉ đi dọc các đường thẳng qua vài người khác. Khi đó tập hợp có thể sát lại gần một tập có số chiều thấp hơn và ở gần nó rất lâu. Hai lần số tham số là mức tối thiểu thường dùng. Khi những người đi đã ở trong hậu nghiệm, thêm người đi không tốn thêm gì cho mỗi lần tính. Tuy vậy, mỗi người đi phải trả cho giai đoạn khởi động của riêng mình. Hai trăm năm mươi lượt của `TestJerk` tốn $250 \times 32 = 8000$ lần tính, và gấp đôi số người đi sẽ tốn khoảng gấp đôi.
:::

::: answer exr:mcm-per-eval
(a) Chuỗi Metropolis tốt nhất cần khoảng 30 lần tính. Một người đi của tập hợp cần 9 lượt, tức 288 lần tính, nhưng trong đó cả 32 người đi đều di chuyển: mỗi người 9 lần tính. (b) Còn 56 000 điểm; 5600 điểm được vẽ.
:::

::: solution exr:mcm-per-eval
(a) Phương sai là $0.78^2 = 0.61$. Chuỗi Metropolis tốt nhất nhảy 0,0205 theo bình phương trung bình cho mỗi lần tính, nên nó cần $0.61/0.0205 = 30$ lần tính. Một người đi của tập hợp nhảy 0,0675 mỗi lượt, nên nó cần $0.61/0.0675 = 9$ lượt, tức $9 \times 32 = 288$ lần tính. Trong những lượt ấy, mỗi người đi trong 32 người đi đều đi xa chừng ấy, nên cái giá là $288/32 = 9$ lần tính cho mỗi người đi. (b) Sau giai đoạn khởi động còn 1750 lượt, tức $1750 \times 32 = 56\,000$ điểm. Cứ mười lượt lấy một, từ lượt 250 trở đi, cho 175 lượt, tức $175 \times 32 = 5600$ điểm.
:::
