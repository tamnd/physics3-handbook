---
title: Công suất trong các hoạ âm
source: content/F3-mathematical-methods-for-physics-i/14-fourier-series/05-fsr-power.md
source_hash: "3de5893d"
translator: agent
reviewed_by: ""
---

Khi một tín hiệu là hiệu điện thế giữa hai đầu một điện trở, giá trị trung bình của $s^2$ trong một chu kì quyết định công suất mà điện trở nhận. Khi nó là một âm, giá trị trung bình của $p^2$ quyết định âm to tới đâu. Trong mục này chúng ta tìm xem giá trị trung bình này được chia cho các hoạ âm như thế nào. Kết quả cho bạn cộng công suất của một tín hiệu từ phổ của nó, và nó cho biết một tổng riêng bỏ sót bao nhiêu.

## Đẳng thức Parseval

Bình phương chuỗi @eq:fsr-series và lấy giá trị trung bình trong một chu kì. Bình phương có một số hạng cho mỗi cặp hoạ âm. Theo @eq:fsr-orthogonality, giá trị trung bình của mỗi tích của hai hoạ âm khác nhau bằng không, và giá trị trung bình của $\cos^2 n\omega t$ hay $\sin^2 n\omega t$ là $1/2$. Chỉ còn lại bình phương của các số hạng:
$$ \overline{s^2} = \frac{1}{T}\int_0^T s(t)^2\,\mathrm{d}t = \left(\frac{a_0}{2}\right)^2 + \frac{1}{2}\sum_{n=1}^{\infty}\left(a_n^2 + b_n^2\right) = \left(\frac{a_0}{2}\right)^2 + \sum_{n=1}^{\infty}\frac{A_n^2}{2} . $$ {#eq:fsr-parseval}
Đây là đẳng thức Parseval (math3:N8). Mỗi hoạ âm góp phần riêng của nó, **công suất hoạ âm** $A_n^2/2$, và các pha không có mặt. Các phần cộng với nhau như bình phương các cạnh của một tam giác vuông trong nhiều chiều: các hoạ âm trực giao với nhau, như các trục. Cùng tổng này cho sai số của một tổng riêng. Hiệu $s - S_N$ chỉ có các hoạ âm trên $N$, nên trung bình bình phương của nó là tổng các $A_n^2/2$ với $n > N$. Đó là cách vẽ @fig:fsr-decay b.

::: example ex:fsr-square-power (Công suất trong mỗi hoạ âm của một sóng vuông)
Một sóng vuông biên độ $A$ đặt vào hai đầu một điện trở. Phần nào của công suất trung bình nằm trong hoạ âm cơ bản? Bao nhiêu hoạ âm cho 95 phần trăm của nó? Đẳng thức Parseval cho tổng nào?

*Trung bình của bình phương.* Sóng bằng $\pm A$, nên $s^2 = A^2$ tại mọi thời điểm và $\overline{s^2} = A^2$.

*Các phần.* Theo @eq:fsr-square-series, $A_n = 4A/(n\pi)$ với $n$ lẻ. Phần của hoạ âm $n$ là $A_n^2/2 = 8A^2/(n^2\pi^2)$. Với hoạ âm cơ bản, đó là $8/\pi^2 = 0{,}811$ của $A^2$, tức 81,1 phần trăm. Hoạ âm 3 có 9,0 phần trăm và hoạ âm 5 có 3,2 phần trăm.

*Tổng dồn.* Tổng tới $n = 3$ là 90,1 phần trăm, tới 5 là 93,3 phần trăm, và tới 7 là 95,0 phần trăm. Vậy các hoạ âm 1, 3, 5 và 7 mang 95 phần trăm công suất, như @fig:fsr-power cho thấy.

*Một tổng.* Mọi phần cộng lại bằng $A^2$:
$$ \frac{8A^2}{\pi^2}\left(1 + \frac{1}{9} + \frac{1}{25} + \dots\right) = A^2 , \qquad \text{so} \qquad 1 + \frac{1}{9} + \frac{1}{25} + \dots = \frac{\pi^2}{8} = 1.2337 . $$
Đây lại là tổng của @ex:fsr-triangle, giờ tìm từ công suất.

*Kiểm tra.* Tổng riêng $S_7$ bỏ sót 5,0 phần trăm công suất. Sai số hiệu dụng của nó là $\sqrt{0{,}050} = 0{,}22$ của giá trị hiệu dụng $A$, nằm giữa 0,32 của $S_3$ và 0,20 của $S_9$ trong @fig:fsr-decay b.
:::

::: figure fig:fsr-power {fig=f3-14-power width=0.8}
Công suất của một sóng vuông trong mỗi hoạ âm, tính theo phần trăm của công suất trung bình $A^2$ (các cột), và tổng dồn (các chấm). Hoạ âm cơ bản có 81,1 phần trăm. Các hoạ âm tới 7 có 95,0 phần trăm, và tổng tới gần 100 phần trăm một cách chậm chạp, vì các phần chỉ giảm như $1/n^2$.
:::

Hai sóng còn lại của @sec:fsr-three-waves chia công suất của chúng theo cách khác. Sóng tam giác có 98,6 phần trăm công suất trong hoạ âm cơ bản và 99,8 phần trăm tới hoạ âm 3. Với tai, nó gần như một sóng sin. Sóng răng cưa có $6/\pi^2 = 60{,}8$ phần trăm trong hoạ âm cơ bản, và âm của nó sáng và rè.

## Mức tính bằng đêxiben

Các hoạ âm của một tín hiệu thường trải trên một khoảng công suất lớn. Vì vậy một máy phân tích phổ cho thấy mức của mỗi hoạ âm bằng đêxiben, một thang lôgarit. Mức của hoạ âm $n$ so với hoạ âm cơ bản là
$$ L_n = 10\log_{10}\frac{A_n^2/2}{A_1^2/2} = 20\log_{10}\frac{A_n}{A_1} \quad \text{in dB} . $$ {#eq:fsr-decibels}
Một hệ số 10 về biên độ là 20 dB, và một hệ số 2 là khoảng 6 dB. Với sóng vuông $A_n/A_1 = 1/n$, nên hoạ âm 3 ở $-9{,}5$ dB, hoạ âm 5 ở $-14{,}0$ dB và hoạ âm 9 ở $-19{,}1$ dB. Với sóng tam giác $A_n/A_1 = 1/n^2$, nên các mức giảm nhanh gấp đôi: $-19{,}1$ dB cho hoạ âm 3 và $-28{,}0$ dB cho hoạ âm 5. @fig:fsr-decibels cho thấy hai phổ như một máy phân tích cho thấy chúng. Tốc độ $1/n$ là mức giảm 20 dB cho mỗi hệ số 10 về tần số, và tốc độ $1/n^2$ là mức giảm 40 dB. Vậy thang đêxiben cho thấy các bước nhảy và các góc của @sec:fsr-three-waves dưới dạng các đường dốc thẳng.

::: figure fig:fsr-decibels {fig=f3-14-decibels width=1 interactive=fsr-spectrum}
Mức của các hoạ âm lẻ bằng đêxiben dưới hoạ âm cơ bản, từ nền ở $-50$ dB, như trên một máy phân tích phổ. (a) Sóng vuông: $-9{,}5$ dB tại $n = 3$, và các mức giảm chậm. (b) Sóng tam giác: $-19{,}1$ dB tại $n = 3$, và các mức giảm nhanh gấp đôi khi tính bằng đêxiben. Trong hình động bạn chọn sóng và các góc của nó, và bạn thấy phổ thay đổi.
:::

## Lời giải cho dự đoán

Hai tín hiệu của @fig:fsr-predict có các hoạ âm của sóng vuông tới 15 với cùng các biên độ. Trong (a) chúng là các hàm sin, trong (b) chúng là các hàm cosin, với các pha đã dời. Theo @eq:fsr-parseval, các pha không làm thay đổi công suất: cả hai tín hiệu có $\overline{s^2} = 0{,}975\,A^2$. Nhưng các đỉnh thì khác nhau. Trong (a) đỉnh là $1{,}18\,A$. Trong (b) mọi hoạ âm có cực đại tại $t = 0$, nên chúng cộng lại thành $2{,}57\,A$. Một bộ khuếch đại phải cho qua tín hiệu (b) mà không xén cần một khoảng hiệu điện thế hơn gấp đôi. Còn âm thì sao? Với một âm đều, tai nghe các biên độ của các hoạ âm, và nó gần như không nghe được các pha của chúng. Helmholtz kiểm tra điều này vào những năm 1860 [@helmholtz1885], và điều này thường được gọi là định luật âm học Ohm. Qua một loa, hai tín hiệu nghe gần như giống nhau.

::: check chk:fsr-power
1. Một tín hiệu là $s(t) = 3 + 4\cos\omega t$ tính bằng vôn, đặt vào hai đầu một điện trở \qty{2}{\ohm}. Tìm $\overline{s^2}$ và công suất trung bình.
2. Hoạ âm 7 của một tín hiệu ở $-26$ dB. $A_7/A_1$ bằng bao nhiêu?
3. Một tổng riêng có 99 phần trăm công suất của một tín hiệu. Sai số hiệu dụng của nó bằng bao nhiêu phần của giá trị hiệu dụng của tín hiệu?
:::
