---
title: Lời giải
source: content/F6-data-analysis-for-physicists/05-markov-chain-monte-carlo/solutions.md
source_hash: "79ebaa3c"
translator: agent:m1ch08
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mcm-ready
1. Trung bình là 13 và độ lệch chuẩn là $\sqrt{13} = 3.61$.
2. Lưới $100^6 = 10^{12}$ ô mất $10^6$ s, khoảng 12 ngày.
3. Theo @eq:bay-slice, bề rộng là $\sqrt{1 - 0.9^2} = 0.436$.
4. Với $u = \sqrt{z}$ và $\mathrm{d}u/\mathrm{d}z = 1/(2\sqrt{z})$, mật độ là $1/(2\sqrt{z})$ khi $1 \le z \le 4$.
5. Khi $h < 2/\omega$; với bước lớn hơn, sai số tăng lên sau mỗi bước.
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

::: answer chk:mcm-hamiltonian
1. $\epsilon < 2 \times 0.1 = 0.2$. Trục hẹp quyết định giới hạn.
2. $e^{-0.5} = 0.61$. Với $\Delta H = -0.5$, quỹ đạo luôn được chấp nhận.
3. Với động lượng cũ, hạt sẽ giữ nguyên năng lượng $H$ và đi mãi trên một quỹ đạo. Động lượng mới làm $H$ thay đổi, nhờ đó chuỗi có thể tới mọi mức của $U$.
:::

::: answer chk:mcm-convergence
1. $W = 0.0004$. Trung bình của các trung bình là 2,00, nên $B = (1000/3)(0 + 0.0001 + 0.0001 + 0) = 0.0667$. Khi đó $\hat R = \sqrt{(0.999 \times 0.0004 + 0.0000667)/0.0004} = 1.080$.
2. $\hat R$ tách đôi so nửa đầu của mỗi chuỗi với nửa sau của nó. Một sự trôi làm hai nửa khác nhau, kể cả khi mọi chuỗi trôi giống nhau và các nửa sau của chúng khớp nhau.
3. Các chuỗi khớp với nhau, nên mỗi chuỗi đã trộn đều trong vùng mà nó khám phá. Không có gì cho biết vùng ấy chứa toàn bộ hậu nghiệm: các chuỗi từ những điểm xuất phát gần nhau có thể cùng nằm trong một đỉnh giả.
:::

::: answer chk:mcm-supernovae
1. $q_0 = 1.5 \times 0.3529 - 1 = -0.471$, thấp hơn giá trị $-0.449$ của Chương 4 là 0,022, nằm trong độ lệch chuẩn 0,027 của nó.
2. $\delta H_0 = H_0 (\ln 10/5)\, \delta M = 71.6 \times 0.4605 \times 0.027 = 0.89$ km/s/Mpc.
3. Các môđun chỉ phụ thuộc vào $M$ và $H_0$ qua biểu thức trong ngoặc $M - M_{70} - 5 \log_{10}(H_0/70)$. Một thay đổi của $M$ luôn có thể được bù lại bằng một thay đổi của $H_0$.
:::

## Thuật toán Metropolis-Hastings

::: answer exr:mcm-predict-check
(a) Chuỗi chấp nhận 21,4 phần trăm, xa gấp 36 lần. (b) Không. (c) Nó thôi tăng, ở gần 0,02. Một bước dài dọc theo thung lũng và ngắn theo chiều ngang. (d) Bằng 1,0035; chưa, cả bốn chuỗi đều ở sai chỗ.
:::

::: solution exr:mcm-predict-check
(a) Bảng của @sec:mcm-tuning cho các bước nhảy bình phương trung bình $1.55 \times 10^{-5}$ và $4.3 \times 10^{-7}$ theo $\Delta$, chênh nhau 36 lần. Một tỉ lệ chấp nhận cao nghĩa là các bước ngắn, chứ không phải tiến nhanh. (b) Không. Ở bước 50, log của hậu nghiệm nằm thấp hơn giá trị của nó tại trung bình của lưới 160 và 79. Các điểm của giai đoạn khởi động ghi lại đường đi từ điểm xuất phát. (c) Bước nhảy bằng 0,0199 ở bội 0,4 và 0,0205 ở bội 1. Một bước dài hơn dọc theo trục sẽ rời khỏi thung lũng và bị từ chối. Thung lũng cần những bước dài theo chiều dọc và ngắn theo chiều ngang của nó. Các đường thẳng nối những người đi của tập hợp cho đúng những bước như thế. (d) Với $f$, bốn chuỗi cho $\hat R = 1.0035$, thấp hơn cả ngưỡng cũ 1,1. Cả bốn đều nằm trong cực tiểu giả gần 3,47 Hz, với $\chi^2 = 2419$, so với 64 ở đỉnh thật. $\hat R$ so các chuỗi với nhau và không thể thấy đỉnh mà chưa chuỗi nào ghé qua.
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

## Monte Carlo Hamilton

::: answer exr:mcm-leapfrog-exact
(a) Mỗi ánh xạ là một phép trượt có ma trận Jacobi tam giác với các số 1 trên đường chéo, nên định thức của nó bằng 1. (b) Mỗi bước đi ngược lại xoá bước trước nó. (c) Đề xuất đưa $(\theta, \phi)$ tới $(\theta', -\phi')$ và đưa trở lại, với định thức Jacobi bằng 1; hệ số Hastings bằng 1 và tỉ số của các mật độ đích là $e^{-\Delta H}$.
:::

::: solution exr:mcm-leapfrog-exact
(a) Một nửa cú hích đưa $(\theta, \phi)$ tới $(\theta, \phi + \tfrac{\epsilon}{2} \nabla \ln p(\theta))$. Ma trận Jacobi có ma trận đơn vị ở các khối của $\theta$ và $\phi$, các số không ở phía trên, và các đạo hàm bậc hai của $\ln p$ ở phía dưới. Một ma trận tam giác có các số 1 trên đường chéo thì có định thức bằng 1. Một bước trôi đưa $(\theta, \phi)$ tới $(\theta + \epsilon \phi, \phi)$, với cùng cấu trúc ấy. Tích của các ánh xạ có định thức 1 cũng có định thức 1. (b) Sau nửa cú hích cuối cùng, hãy đảo dấu $\phi$. Nửa cú hích tiếp theo cộng thêm cùng một lực tại cùng $\theta$, và nó xoá nửa cú hích cuối, vì dấu đã bị đảo. Bước trôi sau đó đưa $\theta$ lùi lại $\epsilon\phi$, và cứ thế ngược dọc quỹ đạo. Sau $L$ bước, hạt đứng ở $\theta$ với động lượng $-\phi$. (c) Gọi $F$ là bước nhảy cóc rồi đến phép đảo dấu. Theo (b), $F(F(\theta, \phi)) = (\theta, \phi)$, nên đề xuất từ $(\theta', -\phi')$ là $(\theta, \phi)$, và nó được chọn một cách chắc chắn. Một đề xuất tất định, là nghịch đảo của chính nó và giữ nguyên thể tích, tác động như một $q$ đối xứng, nên hệ số Hastings bằng 1. Mật độ đích trong không gian pha là $e^{-H}$, và $H$ không đổi dưới phép đảo dấu, vì nó chứa $\phi^2$. @eq:mcm-hastings cho $\min(1, e^{-H(\theta', \phi')}/e^{-H(\theta, \phi)}) = \min(1, e^{-\Delta H})$. Sau đó động lượng bị bỏ đi và được rút lại từ đầu, việc này cũng giữ nguyên $e^{-H}$.
:::

::: answer exr:mcm-hmc-period
(b) $\vartheta = 0.3011$. Bước nhảy bình phương trung bình bằng 3,98 cho mỗi quỹ đạo khi $L = 10$ và 0,069 khi $L = 20$. (c) Cho mỗi lần tính là 0,362 và 0,0033, so với 0,329 và 0,379, và với 0,0031 và 0,0032.
:::

::: solution exr:mcm-hmc-period
(a) Một bước: $\phi_{1/2} = \phi_0 - \tfrac{\epsilon}{2}\theta_0$, rồi $\theta_1 = \theta_0 + \epsilon\phi_{1/2} = (1 - \epsilon^2/2)\theta_0 + \epsilon\phi_0$. Công thức cho $\theta_0 \cos\vartheta + \epsilon\phi_0 = (1 - \epsilon^2/2)\theta_0 + \epsilon\phi_0$. (b) $\cos\vartheta = 0.955$, nên $\vartheta = 0.3011$, và $\epsilon/\sin\vartheta = 1.0114$. Với $\theta_0$ và $\phi_0$ độc lập có phương sai 1, trung bình của $(\theta_L - \theta_0)^2$ là $(\cos L\vartheta - 1)^2 + 1.0114^2 \sin^2 L\vartheta$. Khi $L = 10$, $L\vartheta = 3.011$, gần $\pi$, và trung bình bằng 3,98: hạt sang tới phía bên kia. Khi $L = 20$, $L\vartheta = 6.023$, gần $2\pi$, và trung bình bằng 0,069: hạt quay về. (c) Chia cho 11 và cho 21, ta được 0,362 và 0,0033. Bảng cho 0,329 và 0,379 khi $L = 10$. Gần $L\vartheta = \pi$, sau mỗi quỹ đạo chuỗi gần như đảo dấu $\theta_0$. Vậy bước nhảy gần bằng $4\theta_0^2$, và $\theta_0^2$ thay đổi chậm từ quỹ đạo này sang quỹ đạo sau. Khi đó trung bình trên chừng 16 000 quỹ đạo chứa ít giá trị độc lập, và sai số của nó lên tới vài phần trăm. Các quỹ đạo bị từ chối, 0,3 và 1,2 phần trăm, cũng làm nó giảm đi một chút.
:::

::: answer exr:mcm-hmc-ridge
(a) 5,7. (b) $e^{-5.7} = 0.003$. (c) Có thể: chừng 30 trong 10 000 động lượng có đủ năng lượng. Cận năng lượng không nói gì về hướng của động lượng, và đường đi không nhất thiết theo đúng đường cong của ô (b). (d) 16,0, và $e^{-16} = 10^{-7}$.
:::

::: solution exr:mcm-hmc-ridge
(a) $U = \chi^2/2 + \text{const}$, nên sống núi cao hơn cực tiểu $(2430.7 - 2419.2)/2 = 5.7$ đơn vị. (b) $\int_{5.7}^{\infty} e^{-K}\, \mathrm{d}K = e^{-5.7} = 0.0033$. (c) Trong 10 000 động lượng mới, chừng 33 động lượng mang đủ năng lượng. Một quỹ đạo chỉ vượt qua nếu nó cũng hướng về sống núi và giữ được phần lớn năng lượng cho chặng leo. Số quỹ đạo vượt qua sẽ ít hơn, nhưng chuỗi vẫn có thể thoát ra. Cận năng lượng cho biết những sống núi nào chắc chắn đóng, chứ không cho biết những sống núi nào mở. Chuỗi Metropolis phải leo bằng 35 bước nhỏ, và bước nào cũng bị kiểm tra. Một quỹ đạo leo trong một lần đi và chỉ bị kiểm tra một lần, ở cuối. (d) $(2436.0 - 2403.9)/2 = 16.0$ đơn vị, và $e^{-16.0} = 1.1 \times 10^{-7}$. Trên thực tế, sống núi ấy đã đóng.
:::

## Chuỗi đã hội tụ chưa?

::: answer exr:mcm-rhat-two
(c) $\hat R = 1.22$ khi $\delta = \sigma/2$ và 1,0025 khi $\delta = 0.05\sigma$. Ngưỡng chỉ bắt được trường hợp đầu.
:::

::: solution exr:mcm-rhat-two
(a) Mỗi $s_j^2$ có kì vọng $\sigma^2$, nên $W$ cũng vậy. Mỗi trung bình của một chuỗi có phương sai $\sigma^2/n$. Với $m = 2$, $B = n \sum_j (\bar\theta_j - \bar\theta)^2$ là phương sai mẫu của hai trung bình nhân với $n$, và kì vọng của nó là $n \cdot \sigma^2/n = \sigma^2$. Khi đó $\hat R^2 = [(n-1)W/n + B/n]/W$ gần bằng $(n - 1)/n + 1/n = 1$. (b) Các trung bình là $\mu \pm \delta$ cộng với nhiễu cỡ $\sigma/\sqrt{n}$, nên $\sum_j (\bar\theta_j - \bar\theta)^2$ gần bằng $2\delta^2$ và $B$ gần bằng $2n\delta^2$. Bên trong mỗi chuỗi, phương sai vẫn là $\sigma^2$. Khi đó $\hat R^2$ gần bằng $(n-1)/n + 2\delta^2/\sigma^2$, và tiến tới $1 + 2\delta^2/\sigma^2$. (c) Khi $\delta = \sigma/2$, $\hat R = \sqrt{1.5} = 1.22$. Khi $\delta = 0.05\sigma$, $\hat R = \sqrt{1.005} = 1.0025$. Ngưỡng 1,01 bắt được trường hợp đầu và bỏ sót trường hợp sau. Các chuỗi có trung bình chênh nhau một phần mười bề rộng của hậu nghiệm sẽ vượt qua, và điều đó thường vô hại.
:::

::: answer exr:mcm-rhat-ring
(a) 1,188. (b) $W = 0.00109$, và $\sqrt W = 0.033$ Hz. (c) Hai chuỗi trong các cực tiểu giả.
:::

::: solution exr:mcm-rhat-ring
(a) Trung bình của bốn trung bình là 2,9171. Các độ lệch là $-0.9098$; $-0.9097$; 0,5542 và 1,2654, tổng bình phương của chúng là 3,564, và chia cho 3 thì được 1,188. (b) $\hat R^2 - 1 = 33.05^2 - 1 = 1091$, nên $W = 1.188/1091 = 0.00109$ và $\sqrt W = 0.033$ Hz. (c) Mỗi chuỗi ở đỉnh thật góp $0.005^2 = 0.000025$ vào tổng của bốn phương sai, $4W = 0.0044$. Phần còn lại, 0,0043, đến từ các chuỗi trong các cực tiểu giả, với độ lệch chuẩn gần 0,05 và 0,04 Hz. Các cực tiểu giả rộng hơn cực tiểu thật vì biên độ tốt nhất ở đó chỉ là 0,13 hay 0,15. Khi đó một thay đổi của $f$ ít làm thay đổi mô hình. Bề rộng tỉ lệ với $1/A$, và $0.005 \times 1.04/0.13 = 0.04$ Hz.
:::

## Thực hành: hằng số Hubble và mật độ vật chất

::: answer exr:mcm-lab-low-z
(c) Hệ số của $z$ trong @eq:bay-dl là $(1 - q_0)/2$. Cho nó bằng $1 - \tfrac34\Omega_m$ thì được $q_0 = \tfrac32\Omega_m - 1$.
:::

::: solution exr:mcm-lab-low-z
(a) $E^2 = 1 + \Omega_m[(1 + z)^3 - 1] = 1 + 3\Omega_m z + O(z^2)$, nên $E = 1 + \tfrac32 \Omega_m z + O(z^2)$ và $1/E = 1 - \tfrac32 \Omega_m z + O(z^2)$. (b) Tích phân bằng $z - \tfrac34 \Omega_m z^2 + O(z^3)$. Nhân với $1 + z$: $z + (1 - \tfrac34 \Omega_m) z^2 + O(z^3)$. Vậy $d_L = (cz/H_0)[1 + (1 - \tfrac34\Omega_m) z + O(z^2)]$. (c) Trong @eq:bay-dl, hệ số của $z$ trong ngoặc là $(1 - q_0)/2$. Khi đó $1 - q_0 = 2 - \tfrac32\Omega_m$, và $q_0 = \tfrac32\Omega_m - 1$. Với $\Omega_m = 0.3529$, giá trị này là $-0.471$.
:::

::: answer exr:mcm-lab-cost
(a) Mất 860 s với các siêu tân tinh và 0,1 s với các nút. (b) $256\,000 \times 20 \times 9 = 4.6 \times 10^7$. (c) Nó không phụ thuộc vào các tham số.
:::

::: solution exr:mcm-lab-cost
(a) $1829^2 = 3.35 \times 10^6$ phép nhân, nhân với 256 000, là $8.6 \times 10^{11}$ ns, tức 860 s. Với các nút, $400 \times 256\,000 = 1.0 \times 10^8$ ns, tức 0,10 s. (b) $9 \times 20 \times 256\,000 = 4.6 \times 10^7$. Mỗi giá trị cần một phép khai căn, nên giờ đây phần này tốn kém hơn cả. Điểm cuối của một khoảng là điểm đầu của khoảng sau, nên có thể tiết kiệm một giá trị cho mỗi nút. Với cả 1829 siêu tân tinh, các môđun còn cần thêm $1829 \times 9$ giá trị cho mỗi lần tính. (c) Ma trận hiệp phương sai chứa các độ bất định của dữ liệu chứ không chứa các tham số. Nghịch đảo một ma trận 20 hàng tốn chừng 8000 phép tính, và làm việc đó một lần tiết kiệm được $2 \times 10^9$ phép tính trong cả lần chạy.
:::

::: answer exr:mcm-lab-tension
(a) 2,1. (b) 3,6. (c) Một độ căng hơn ba độ lệch chuẩn với Planck, mà các sai số hệ thống giảm xuống còn hai.
:::

::: solution exr:mcm-lab-tension
(a) $(0.3529 - 0.315)/\sqrt{0.0168^2 + 0.007^2} = 0.0379/0.0182 = 2.1$. (b) $(0.3635 - 0.315)/\sqrt{0.0114^2 + 0.007^2} = 0.0485/0.0134 = 3.6$. (c) Nó sẽ khẳng định một độ căng 3,6 độ lệch chuẩn, mà theo quy ước thông thường là bằng chứng của vật lí mới hay của một sai sót. Với các sai số hệ thống, tâm dời về phía Planck và bề rộng tăng lên, và độ căng còn 2,1. Chương 13 hỏi những con số như thế có ý nghĩa gì.
:::
