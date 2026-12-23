---
title: Lời giải
source: content/F1-estimation-scaling-and-dimensional-analysis/09-power-laws/solutions.md
source_hash: "3f511025"
translator: agent:f1
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pwl-ready
1. $\log_{10} 500 = 2.70$ và $\log_{10} 0.002 = -2.70$.
2. $\log_{10} y = \log_{10} 3 + 2 \log_{10} x = 0.477 + 2 \log_{10} x$.
3. Độ dốc là $(7 - 2)/(3 - 1) = 2.5$.
:::

::: answer chk:pwl-log-log
1. $\log_{10}(5/50)/\log_{10}(200/2) = -1/2$.
2. $1.1^{3} = 1.33$, nên $y$ tăng 33 %.
3. Không. Khoảng từ 3 đến 20 chưa đến một bậc mười. Một đường log-chuẩn hay một luật lũy thừa có ngưỡng cắt cũng trông thẳng trên một khoảng như thế.
:::

::: answer chk:pwl-least-squares
1. $u(b) = 0.02/\sqrt{4.0} = 0.010$.
2. Mỗi $X_i - \bar X$ tăng gấp đôi, nên $S_{XX}$ tăng 4 lần và $u(b)$ chỉ còn một nửa.
3. Điều kiện 4: luật không phải là một đường thẳng trên các trục logarit trên khoảng của dữ liệu.
:::

::: answer chk:pwl-gutenberg-richter
1. Hai bước một đơn vị chia số trận cho $10^{2}$, nên 2 trận mỗi năm.
2. $10^{1.5 \times 2} = 1000$.
3. Dưới một độ lớn nào đó danh mục bỏ sót động đất, nên số đếm ở đó quá nhỏ và chúng sẽ làm cong đường thẳng. Gần các độ lớn nhỏ nhất, danh mục còn trộn lẫn các loại độ lớn.
:::

::: answer chk:pwl-likelihood
1. $\hat{\alpha} = 1 + 5/3.0 = 2.67$ và $u(\hat{\alpha}) = 1.67/\sqrt{5} = 0.75$. Năm giá trị ít hơn nhiều so với khoảng 50, nên số mũ được biết kém. Ngay cả độ bất định của nó cũng chỉ là một chỉ dẫn thô.
2. Trong đuôi, phần lớn các khoảng không chứa giá trị nào hoặc chỉ chứa một giá trị. Các khoảng rỗng bị bỏ đi, và một khoảng có một giá trị cho mật độ cao hơn nhiều so với mật độ thật. Vậy đầu phải của đường thẳng bị nâng lên, và độ dốc của nó quá thoải.
3. $M_\text{c} = 3.95$, nên $b = 0.4343/(4.40 - 3.95) = 0.97$ và $u(b) = 0.97/\sqrt{400} = 0.05$.
:::

::: answer chk:pwl-fractals
1. $L = 4608 \times (5/20)^{1 - 1.27} = 4608 \times 4^{0.27} = 6700$ km.
2. Đường tròn thì trơn: một cung ngắn của nó gần như thẳng, nên các bước đi theo nó ngày càng sát hơn. Một bờ biển có những vịnh nhỏ hơn bên trong các vịnh của nó. Vậy một độ mở ngắn hơn luôn tìm thêm được độ dài.
3. $d = 60 \times (1/4)^{1/2.5} = 60 \times 0.574 = 34$ mm.
:::

::: answer chk:pwl-crumpled-lab
1. $D_\text{f} = 1/0.38 = 2.63$ và $u(D_\text{f}) = 0.02/0.38^{2} = 0.14$.
2. Các khối lượng đến từ các phần của một tờ giấy và được biết tới khoảng 1 %. Các đường kính tản mát vài phần trăm. Bình phương tối thiểu đòi hỏi độ tản mát nằm ở đại lượng trên trục dọc.
3. $D_\text{f} = \ln 16/\ln(70/22) = 2.773/1.157 = 2.40$.
:::

## Bài tập

::: answer exr:pwl-exponents
(a) 3. (b) $-2/3$. (c) $y$ giảm 10 lần. (d) $-1/2$, như nhau.
:::

::: solution exr:pwl-exponents
(a) $\alpha = \log_{10} 8/\log_{10} 2 = 3$.

(b) $\alpha = \log_{10}(1/100)/\log_{10} 1000 = -2/3$.

(c) $(400/4)^{-1/2} = 100^{-1/2} = 0.1$.

(d) $\ln(5/50)/\ln(200/2) = -2.303/4.605 = -0.5$. Tỉ số của hai logarit không phụ thuộc vào cơ số.
:::

::: answer exr:pwl-close-planets
(a) 1,499. (b) 0,031. (c) 0,0029. (d) Hãy lấy hai điểm ở xa nhau nhất có thể.
:::

::: solution exr:pwl-close-planets
(a) Độ thay đổi ngang là $\log_{10}(1.496/1.082) = 0.1407$ và độ thay đổi dọc là $\log_{10}(365.2/224.7) = 0.2109$. Vậy $\alpha = 0.2109/0.1407 = 1.499$.

(b) Sai số 1 % ở một chu kì làm độ thay đổi dọc lệch đi $\log_{10} 1.01 = 0.00432$. Số mũ thay đổi $0.00432/0.1407 = 0.031$.

(c) Với Trái Đất và Sao Hải Vương, độ thay đổi ngang là 1,4797, nên số mũ thay đổi $0.00432/1.4797 = 0.0029$.

(d) Sai số của độ thay đổi dọc bị chia cho độ thay đổi ngang. Một độ thay đổi ngang dài gấp mười lần cho một số mũ ít nhạy với sai số của dữ liệu hơn mười lần.
:::

::: answer exr:pwl-local-slopes
(c) 0 với luật lũy thừa, từ $-1$ đến $-1.26$ với đường log-chuẩn, và từ $-1.02$ đến $-1.2$ với đường có ngưỡng cắt. (d) Không bao giờ với luật lũy thừa, ở $x = e^{9} = 8100$ với đường log-chuẩn, và ở $x = 50$ với đường có ngưỡng cắt.
:::

::: solution exr:pwl-local-slopes
(a) $\ln y = -(\ln x)^{2}/18 - \ln x$. Đạo hàm theo $\ln x$ là $-2 \ln x/18 - 1 = -1 - (\ln x)/9$.

(b) $\ln y = -(x - 1)/50 - \ln x$. Số hạng thứ nhất cho $x \times (-1/50) = -x/50$, và số hạng thứ hai cho $-1$. Vậy độ dốc cục bộ là $-1 - x/50$.

(c) Luật lũy thừa có độ dốc $-1.1$ ở mọi nơi. Độ dốc log-chuẩn đi từ $-1$ ở $x = 1$ đến $-1 - 2.303/9 = -1.26$ ở $x = 10$. Độ dốc của đường có ngưỡng cắt đi từ $-1.02$ đến $-1.2$. Trên một bậc mười, cả ba độ dốc đều nằm giữa $-1$ và $-1.26$.

(d) $-1 - (\ln x)/9 = -2$ cho $\ln x = 9$, nên $x = 8100$. $-1 - x/50 = -2$ cho $x = 50$. Luật lũy thừa không bao giờ có độ dốc $-2$.
:::

::: answer exr:pwl-fit-by-hand
(a) $b = 1.034$ và $a = 8.351$. (b) $s = 0.024$ và $u(b) = 0.021$. (c) Hai kết quả phù hợp nhau. Bốn điểm trên 1,5 đơn vị độ lớn xác định độ dốc kém hơn 21 điểm trên 2 đơn vị.
:::

::: solution exr:pwl-fit-by-hand
(a) $Y = \log_{10} N$ là 2,6771, 2,1443, 1,6064 và 1,1335. Các giá trị trung bình là $\bar X = 6.25$ và $\bar Y = 1.8903$. Các độ lệch $X - \bar X$ là $-0.75$, $-0.25$, 0,25 và 0,75, nên $S_{XX} = 1.25$ và $S_{XY} = -1.2922$. Độ dốc của đường thẳng là $-1.0337$, nên $b = 1.034$. Khi đó $a = \bar Y + b \bar X = 1.8903 + 1.0337 \times 6.25 = 8.351$.

(b) Các phần dư là 0,0115, $-0.0045$, $-0.0255$ và 0,0185. Tổng bình phương của chúng là 0,001144. Với $n - 2 = 2$, $s = \sqrt{0.001144/2} = 0.0239$, và $u(b) = 0.0239/\sqrt{1.25} = 0.021$.

(c) Hiệu so với $1.030 \pm 0.007$ là 0,004, nằm gọn trong các độ bất định. 21 điểm của ví dụ có $S_{XX} = 7.7$ và 19 bậc tự do, nên chúng xác định độ dốc tốt hơn. Cả hai độ bất định đều không đáng tin, vì các điểm của một số đếm tích lũy dùng chung dữ liệu.
:::

::: answer exr:pwl-residual-patterns
(a) Điều kiện 4 không đạt. (b) Điều kiện 3 không đạt. (c) Một điểm ở xa đường thẳng: một giá trị sai hoặc một sự kiện hiếm.
:::

::: solution exr:pwl-residual-patterns
(a) Các phần dư tạo thành một cái bát, nên dữ liệu theo một đường cong trên các trục logarit chứ không theo một đường thẳng. Độ dốc khớp được là trung bình của một độ dốc thay đổi, và nó phụ thuộc vào khoảng của dữ liệu. Hãy khớp một khoảng ngắn hơn, hoặc một luật có chỗ uốn.

(b) Độ trải của các phần dư tăng theo $X$, nên độ tản mát của $\log y$ không có cùng một cỡ. Các điểm tản mát nhiều nhất kéo đường thẳng quá mạnh, và $u(b)$ sai. Hãy cho mỗi điểm một trọng số, hoặc khớp khoảng mà ở đó độ trải không đổi.

(c) Một phần dư lớn hơn các phần dư khác khoảng mười lần. Nó có thể là một lỗi trong dữ liệu hoặc một sự kiện hiếm. Nó kéo đường thẳng về phía nó. Hãy kiểm tra điểm đó, và khớp khi có nó và khi không có nó để xem nó làm độ dốc thay đổi bao nhiêu.
:::

::: answer exr:pwl-band-width
(a) $\pm 0.088$, một hệ số 1,22. (b) Ở khoảng 5 g và ở khoảng 1500 kg.
:::

::: solution exr:pwl-band-width
(a) $X - \bar X = -2.2032$, nên nửa độ rộng là $3.18 \times 0.0360 \times \sqrt{0.2 + 4.854/12.432} = 0.1145 \times 0.768 = 0.088$. Dưới dạng một hệ số của $P$, đó là $10^{0.088} = 1.22$.

(b) Ở $\bar X$ căn bậc hai là $\sqrt{0.2}$. Gấp đôi giá trị này cần $0.2 + (X - \bar X)^{2}/S_{XX} = 0.8$. Vậy $(X - \bar X)^{2} = 0.6 \times 12.432 = 7.46$ và $X - \bar X = \pm 2.731$. Khi đó $X = 3.190$ hoặc $-2.273$, cho $m = \qty{1550}{kg}$ hoặc $m = \qty{0.0053}{kg}$.
:::

::: answer exr:pwl-year-b
(a) Giá trị trung bình là 1,036 và độ lệch chuẩn là 0,081. (b) 7,5. (c) Không.
:::

::: solution exr:pwl-year-b
(a) Tổng của năm giá trị là 5,178, nên giá trị trung bình là 1,0356. Bình phương các độ lệch cộng lại được 0,02641. Chia cho 4 được phương sai 0,00660, nên độ lệch chuẩn là 0,081.

(b) Hiệu là $1.128 - 0.942 = 0.186$. Độ bất định tổng hợp là $\sqrt{0.019^{2} + 0.016^{2}} = 0.0248$. Hiệu bằng $0.186/0.0248 = 7.5$ lần độ bất định đó.

(c) Các giá trị tản mát nhiều hơn khoảng năm lần so với điều mà độ bất định của chúng nói. Mỗi điểm của phép khớp đếm mọi trận động đất có độ lớn từ $M$ trở lên, nên các điểm dùng chung dữ liệu. Độ tản mát của chúng không độc lập, điều kiện 2 không đạt, và bình phương tối thiểu cho một độ bất định quá nhỏ.
:::

::: answer exr:pwl-energy-share
(b) 71 %. (c) $b = 1.5$.
:::

::: solution exr:pwl-energy-share
(a) Với $b = 1$, các trận động đất của đơn vị từ $M + 1$ đến $M + 2$ ít hơn các trận từ $M$ đến $M + 1$ mười lần. Mỗi trận có năng lượng gấp $10^{1.5}$ lần. Gộp lại chúng giải phóng năng lượng gấp $10^{1.5}/10 = 10^{1/2} = 3.16$ lần.

(b) Lấy năng lượng của đơn vị từ 5 đến 6 là 1. Các đơn vị từ 6 đến 7 và từ 7 đến 8 cho 3,16 và 10. Phần của đơn vị cuối là $10/(1 + 3.16 + 10) = 0.71$.

(c) Nói chung tỉ số của (a) là $10^{1.5 - b}$. Nó bằng 1 khi $b = 1.5$.
:::

::: answer exr:pwl-return-times
(a) Khoảng 2,6 ngày, 3 tháng và 9 năm. (b) Khoảng 14. (c) Quá lớn.
:::

::: solution exr:pwl-return-times
(a) $N(6) = 10^{8.324 - 6.180} = 10^{2.144} = 139$ trận mỗi năm, nên $T = 365/139 = 2.6$ ngày. $N(7.5) = 10^{0.599} = 3.97$ trận mỗi năm, nên $T$ là 92 ngày, khoảng 3 tháng. $N(9) = 10^{-0.946} = 0.113$ trận mỗi năm, nên $T = 8.8$ năm.

(b) $120 \times 0.113 = 14$.

(c) Định luật được khớp từ 5,5 đến 7,5. Trên 8,5 số đếm giảm nhanh hơn định luật, nên định luật dự đoán quá nhiều trận động đất lớn nhất, và 14 là quá lớn.
:::

::: answer exr:pwl-mle-ten
(a) $2.51 \pm 0.48$. (b) $2.67 \pm 0.68$. (c) Chúng khớp nhau, nhưng cả hai dựa trên ít hơn 50 giá trị.
:::

::: solution exr:pwl-mle-ten
(a) Tổng logarit của mười giá trị là 6,617. Vậy $\hat{\alpha} = 1 + 10/6.617 = 2.51$, và $u(\hat{\alpha}) = 1.51/\sqrt{10} = 0.48$.

(b) Sáu giá trị từ 1,5 trở lên: 1,5, 3,4, 1,8, 2,6, 7,9 và 2,2. Tổng các $\ln(x_i/1.5)$ là 3,595. Vậy $\hat{\alpha} = 1 + 6/3.595 = 2.67$, và $u(\hat{\alpha}) = 1.67/\sqrt{6} = 0.68$.

(c) Hiệu số, 0,16, nhỏ hơn nhiều so với mỗi độ bất định. Nhưng mười giá trị, hay sáu, ít hơn nhiều so với khoảng 50. Số mũ được biết kém, và công thức của $u(\hat{\alpha})$ chỉ đúng với $n$ lớn. Một $x_\text{min}$ lớn hơn để lại ít giá trị hơn, nên kết quả của nó kém chắc chắn hơn.
:::

::: answer exr:pwl-tail-moments
(c) Trung bình là 3 và trung vị là 1,59.
:::

::: solution exr:pwl-tail-moments
(a) $\int_x^\infty \frac{\alpha - 1}{x_\text{min}} (x'/x_\text{min})^{-\alpha} \, \mathrm{d}x' = \left[ -(x'/x_\text{min})^{-(\alpha - 1)} \right]_x^\infty = (x/x_\text{min})^{-(\alpha - 1)}$, vì lũy thừa tiến tới 0 ở vô cùng khi $\alpha > 1$.

(b) Trung bình là $\int_{x_\text{min}}^\infty x \, p(x) \, \mathrm{d}x = (\alpha - 1) x_\text{min}^{\alpha - 1} \int_{x_\text{min}}^\infty x^{1 - \alpha} \, \mathrm{d}x$. Với $\alpha > 2$, tích phân bằng $x_\text{min}^{2 - \alpha}/(\alpha - 2)$, nên trung bình là $x_\text{min} (\alpha - 1)/(\alpha - 2)$. Với $\alpha \leq 2$, tích phân không hội tụ.

(c) Trung bình là $1.5/0.5 = 3$. Trung vị có $P(X \geq x) = 1/2$, nên $x^{-1.5} = 1/2$ và $x = 2^{2/3} = 1.59$. Các giá trị lớn hiếm gặp kéo trung bình lên, nhưng không làm trung vị dịch chuyển.
:::

::: answer exr:pwl-b-six
(a) $1.054 \pm 0.040$. (b) Chúng khớp nhau. (c) 1,20, lớn hơn khoảng 0,15.
:::

::: solution exr:pwl-b-six
(a) $M_\text{c} = 5.95$, nên $b = 0.4343/(6.362 - 5.95) = 0.4343/0.412 = 1.054$ và $u(b) = 1.054/\sqrt{697} = 0.040$.

(b) @ex:pwl-b-mle cho $1.06 \pm 0.02$ từ độ lớn 5,5. Hiệu số nhỏ hơn 0,01, nằm sâu trong các độ bất định.

(c) $b = 0.4343/(6.362 - 6.0) = 1.20$. Giá trị này lớn hơn 0,15, gần bốn lần độ bất định. Với độ lớn cho theo phần mười, mép dưới của khoảng một phần mười thấp nhất có ảnh hưởng.
:::

::: answer exr:pwl-ruler
(a) 1,27. (b) Khoảng 10 000 km. (c) Bản đồ không có chi tiết nhỏ hơn khoảng 1 km.
:::

::: solution exr:pwl-ruler
(a) Độ dốc là $\log_{10}(2564/5410)/\log_{10}(160/10) = -0.324/1.204 = -0.269$, nên $D_\text{f} = 1.27$.

(b) $L(1) = 5410 \times (1/10)^{-0.269} = 5410 \times 1.86 = 10\,000$ km.

(c) Đường của `coastline-gb` không có chi tiết nhỏ hơn khoảng 1 km, và cả đường chỉ dài 7320 km. Một đường đi dọc theo nó với $G = 1$ km không thể cho hơn số đó. Trên một bờ biển thật, một độ mở ngắn hơn tìm thấy thêm vịnh và đá. Vậy độ dài của một bờ biển chỉ có nghĩa khi đi kèm độ mở đã dùng để đo nó.
:::

::: answer exr:pwl-cantor
(a) $2^{k}$ mảnh dài $3^{-k}$. (b) $\ln 2/\ln 3 = 0.63$. (c) $(2/3)^{k}$, tiến tới 0.
:::

::: solution exr:pwl-cantor
(a) Mỗi bước nhân đôi số mảnh và chia độ dài của chúng cho 3.

(b) Các ô cạnh $\varepsilon = 3^{-k}$ phủ $2^{k}$ mảnh, nên $N = 2^{k} = \varepsilon^{-\ln 2/\ln 3}$. Vậy $D_\text{f} = \ln 2/\ln 3 = 0.63$, nằm giữa một tập hợp điểm và một đường.

(c) Tổng độ dài là $2^{k} \times 3^{-k} = (2/3)^{k}$, và nó tiến tới 0. Tập hợp không có độ dài, nhưng có vô số điểm.
:::

::: answer exr:pwl-sierpinski
(a) $3^{k}$ tam giác cạnh $2^{-k}$. (b) $\ln 3/\ln 2 = 1.58$. (c) Nó tiến tới 0 theo $(3/4)^{k}$.
:::

::: solution exr:pwl-sierpinski
(a) Mỗi bước biến mỗi tam giác thành ba tam giác có cạnh bằng một nửa.

(b) $N = 3^{k}$ ở cỡ $\varepsilon = 2^{-k}$, nên $N = \varepsilon^{-\ln 3/\ln 2}$ và $D_\text{f} = 1.58$, nằm giữa một đường và một diện tích.

(c) Mỗi bước giữ lại 3 trong 4 tam giác bằng nhau, nên diện tích giảm theo hệ số 3/4. Sau $k$ bước nó bằng $(3/4)^{k}$ diện tích ban đầu, và nó tiến tới 0.
:::

::: answer exr:pwl-boxes
(a) 23 và 46. (b) 1,00. (c) Có: đường này trơn.
:::

::: solution exr:pwl-boxes
(a) Đường chạm 23 ô của lưới 8 nhân 8 và 46 ô của lưới 16 nhân 16.

(b) Chia đôi $\varepsilon$ làm $N$ tăng gấp đôi, nên $D = \log_{10}(46/23)/\log_{10} 2 = 1.00$.

(c) Một đường trơn có số chiều 1. Với các ô lớn, ví dụ 2 nhân 2, đường chạm gần như mọi ô. Khi đó số đếm cho thấy kích thước của hình vuông, chứ không cho thấy hình dạng của đường. Phép đếm ô cần các ô nhỏ hơn nhiều so với tập hợp.
:::

::: answer exr:pwl-big-ball
(a) 104 mm. (b) $\qty{0.044}{g/cm^3}$, khoảng 5,5 % là giấy. (c) Nó giảm theo hệ số 0,76.
:::

::: solution exr:pwl-big-ball
(a) $d = 60 \times 4^{1/2.5} = 60 \times 1.74 = 104$ mm.

(b) Thể tích là $\pi \times (\qty{6.0}{cm})^{3}/6 = \qty{113}{cm^3}$, nên khối lượng riêng trung bình là $4.99/113 = \qty{0.044}{g/cm^3}$. Giá trị đó bằng $0.044/0.8 = 0.055$ lần khối lượng riêng của giấy.

(c) Khối lượng riêng là $m/d^{3}$, và $d \propto m^{1/2.5}$. Vậy nó tăng theo $m^{1 - 3/2.5} = m^{-0.2}$. Bốn tờ cho $4^{-0.2} = 0.76$ lần khối lượng riêng của một tờ.
:::

::: answer exr:pwl-outlier
(a) Quả bóng thấp nhất của nửa tờ. (b) $2.43 \pm 0.09$. (c) Khoảng 10 mm.
:::

::: solution exr:pwl-outlier
(a) Một quả bóng nửa tờ nằm ở khoảng 35 mm, gần các quả bóng một phần tư tờ. Hai quả kia nằm gần 45 mm. Đọc lệch 1 cm trên thang của thước cặp cho ra một điểm như vậy.

(b) Báo cáo $2.43 \pm 0.09$, từ quả bóng đã đo lại. Phép khớp đầu gần 2,5 hơn chỉ là do tình cờ. Độ bất định lớn hơn của nó đến từ điểm sai. Trong một bài thực hành thật bạn không biết giá trị thật, nên bạn không thể chọn kết quả khớp với nó.

(c) Một phần dư $-0.10$ của $\log_{10} d$ là một hệ số $10^{-0.10} = 0.79$. Đường thẳng cho khoảng 45 mm ở khối lượng đó, nên quả bóng lệch khoảng $0.21 \times 45 = 9$ mm, khoảng 1 cm.
:::
