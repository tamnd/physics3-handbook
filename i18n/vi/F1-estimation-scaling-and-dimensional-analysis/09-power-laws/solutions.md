---
title: Lời giải
source: content/F1-estimation-scaling-and-dimensional-analysis/09-power-laws/solutions.md
source_hash: "175edc56"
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
