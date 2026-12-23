---
title: Công suất trong các hoạ âm
source: content/F3-mathematical-methods-for-physics-i/14-fourier-series/05-fsr-power.md
source_hash: "0d7c610d"
translator: agent
reviewed_by: ""
---

Đặt một sóng vuông vào hai đầu một dây đun, dây nóng lên. Mỗi hoạ âm của sóng góp một phần nhiệt. Giá trị trung bình của $s^2$ trong một chu kì quyết định công suất mà một điện trở nhận từ điện áp, còn giá trị trung bình của $p^2$ quyết định cường độ của một âm. Trong mục này ta tìm xem một giá trị trung bình như thế được chia cho các hoạ âm ra sao. Khi đó, chỉ cần nhìn phổ của tín hiệu là bạn cộng được công suất của nó, và biết được một tổng riêng bỏ sót bao nhiêu.

## Đẳng thức Parseval

Bình phương chuỗi @eq:fsr-series và lấy giá trị trung bình trong một chu kì. Mỗi cặp hoạ âm cho một số hạng, và như vậy có vẻ phải tính rất nhiều. Nhưng theo @eq:fsr-orthogonality, tích của hai hoạ âm khác nhau luôn có giá trị trung bình bằng không. Giá trị trung bình của $\cos^2 n\omega t$ hay $\sin^2 n\omega t$ là $1/2$, nên chỉ còn lại bình phương của các số hạng:
$$ \overline{s^2} = \frac{1}{T}\int_0^T s(t)^2\,\mathrm{d}t = \left(\frac{a_0}{2}\right)^2 + \frac{1}{2}\sum_{n=1}^{\infty}\left(a_n^2 + b_n^2\right) = \left(\frac{a_0}{2}\right)^2 + \sum_{n=1}^{\infty}\frac{A_n^2}{2} . $$ {#eq:fsr-parseval}
Đây là đẳng thức Parseval (math3:N8). Mỗi hoạ âm góp phần riêng của mình, là **công suất hoạ âm** $A_n^2/2$, dù pha của nó là bao nhiêu. Bạn đã gặp một tổng như thế: bình phương độ dài của một vectơ bằng tổng bình phương các thành phần. Các hoạ âm trực giao với nhau, giống như các trục tọa độ. Từ tổng này ta cũng tính được sai số của một tổng riêng. Hiệu $s - S_N$ chỉ có các hoạ âm trên $N$, nên trung bình bình phương của nó là tổng các $A_n^2/2$ với $n > N$. Chúng tôi đã vẽ @fig:fsr-decay b theo cách đó.

::: example ex:fsr-square-power (Công suất trong mỗi hoạ âm của một sóng vuông)
Một sóng vuông biên độ $A$ đặt vào hai đầu một điện trở. Hãy tìm xem bao nhiêu phần công suất trung bình nằm trong hoạ âm cơ bản, và cần bao nhiêu hoạ âm để có 95 phần trăm công suất. Từ đẳng thức Parseval ta tính được tổng nào?

*Trung bình của bình phương.* Sóng bằng $\pm A$, nên $s^2 = A^2$ tại mọi thời điểm và $\overline{s^2} = A^2$.

*Các phần.* Theo @eq:fsr-square-series, $A_n = 4A/(n\pi)$ với $n$ lẻ. Phần của hoạ âm $n$ là $A_n^2/2 = 8A^2/(n^2\pi^2)$. Với hoạ âm cơ bản, đó là $8/\pi^2 = 0{,}811$ của $A^2$, tức 81,1 phần trăm. Hoạ âm 3 chiếm 9,0 phần trăm và hoạ âm 5 chiếm 3,2 phần trăm.

*Tổng dồn.* Cộng tới $n = 3$ ta có 90,1 phần trăm, tới 5 có 93,3 phần trăm, và tới 7 có 95,0 phần trăm. Vậy các hoạ âm 1, 3, 5 và 7 mang 95 phần trăm công suất, như @fig:fsr-power cho thấy.

*Một tổng.* Tất cả các phần cộng lại bằng $A^2$:
$$ \frac{8A^2}{\pi^2}\left(1 + \frac{1}{9} + \frac{1}{25} + \dots\right) = A^2 , \qquad \text{nên} \qquad 1 + \frac{1}{9} + \frac{1}{25} + \dots = \frac{\pi^2}{8} = 1.2337 . $$
Ta gặp lại tổng ở @ex:fsr-triangle, lần này nhờ công suất.

*Kiểm tra.* Tổng riêng $S_7$ bỏ sót 5,0 phần trăm công suất. Sai số hiệu dụng của nó bằng $\sqrt{0{,}050} = 0{,}22$ lần giá trị hiệu dụng $A$, nằm giữa giá trị 0,32 của $S_3$ và 0,20 của $S_9$ trong @fig:fsr-decay b.
:::

::: figure fig:fsr-power {fig=f3-14-power width=0.8}
Công suất của một sóng vuông trong mỗi hoạ âm, tính theo phần trăm của công suất trung bình $A^2$ (các cột), và tổng dồn (các chấm). Hoạ âm cơ bản chiếm 81,1 phần trăm. Các hoạ âm tới 7 chiếm 95,0 phần trăm, và tổng tiến tới 100 phần trăm rất chậm, vì các phần chỉ giảm như $1/n^2$.
:::

Hai sóng còn lại của @sec:fsr-three-waves chia công suất theo cách khác. Ở sóng tam giác, hoạ âm cơ bản chiếm 98,6 phần trăm công suất, và các hoạ âm tới 3 chiếm 99,8 phần trăm. Nghe bằng tai, nó gần như một sóng sin. Ở sóng răng cưa, hoạ âm cơ bản chỉ chiếm $6/\pi^2 = 60{,}8$ phần trăm, và âm nghe sáng và rè.

## Mức tính bằng đêxiben

Trên đồ thị công suất, cột của hoạ âm 9 của sóng tam giác thấp tới mức không nhìn thấy được. Các hoạ âm của một tín hiệu thường có công suất chênh nhau nhiều như vậy. Vì thế máy phân tích phổ hiện mức của mỗi hoạ âm bằng đêxiben, một thang logarit. Mức của hoạ âm $n$ so với hoạ âm cơ bản là
$$ L_n = 10\log_{10}\frac{A_n^2/2}{A_1^2/2} = 20\log_{10}\frac{A_n}{A_1} \quad \text{tính theo dB} . $$ {#eq:fsr-decibels}
Biên độ gấp 10 lần ứng với 20 dB, và gấp đôi ứng với khoảng 6 dB. Với sóng vuông $A_n/A_1 = 1/n$, nên hoạ âm 3 ở $-9{,}5$ dB, hoạ âm 5 ở $-14{,}0$ dB và hoạ âm 9 ở $-19{,}1$ dB. Với sóng tam giác $A_n/A_1 = 1/n^2$, nên các mức giảm nhanh gấp đôi: $-19{,}1$ dB cho hoạ âm 3 và $-28{,}0$ dB cho hoạ âm 5. @fig:fsr-decibels vẽ hai phổ đúng như bạn thấy trên máy phân tích. Các hệ số giảm như $1/n$ thì mức giảm 20 dB mỗi khi tần số tăng 10 lần, còn giảm như $1/n^2$ thì mức giảm 40 dB. Vậy nếu trục tần số cũng theo thang logarit, các mức giảm dọc theo một đường thẳng. Độ dốc của đường này cho biết tín hiệu có bước nhảy hay chỉ có góc nhọn.

::: figure fig:fsr-decibels {fig=f3-14-decibels width=1 interactive=fsr-spectrum}
Mức của các hoạ âm lẻ so với hoạ âm cơ bản, tính bằng đêxiben, vẽ từ nền $-50$ dB như trên một máy phân tích phổ. (a) Sóng vuông: $-9{,}5$ dB tại $n = 3$, và các mức giảm chậm. (b) Sóng tam giác: $-19{,}1$ dB tại $n = 3$, và các mức giảm nhanh gấp đôi khi tính bằng đêxiben.
:::

## Lời giải cho dự đoán

Hai tín hiệu của @fig:fsr-predict có các hoạ âm của sóng vuông tới 15, với biên độ như nhau. Trong (a) chúng là các hàm sin, trong (b) chúng là các hàm côsin, tức là pha đã dời đi. Theo @eq:fsr-parseval, các pha không làm thay đổi công suất: cả hai tín hiệu có $\overline{s^2} = 0{,}975\,A^2$. Nhưng các đỉnh thì khác nhau. Trong (a) đỉnh là $1{,}18\,A$. Trong (b) mọi hoạ âm cùng có cực đại tại $t = 0$, nên chúng cộng lại thành $2{,}57\,A$. Muốn cho qua tín hiệu (b) mà không xén, bộ khuếch đại cần một dải điện áp rộng hơn gấp đôi. Với âm thanh thì khác. Khi nghe một âm đều, tai nhận ra biên độ của các hoạ âm, nhưng gần như không nhận ra pha của chúng. Helmholtz đã kiểm tra điều này vào những năm 1860 [@helmholtz1885], và nó thường được gọi là định luật âm học Ohm. Phát qua loa, hai tín hiệu nghe gần như giống nhau.

::: check chk:fsr-power
1. Một tín hiệu là $s(t) = 3 + 4\cos\omega t$ tính bằng vôn, đặt vào hai đầu một điện trở \qty{2}{\ohm}. Tìm $\overline{s^2}$ và công suất trung bình.
2. Hoạ âm 7 của một tín hiệu ở $-26$ dB. $A_7/A_1$ bằng bao nhiêu?
3. Một tổng riêng có 99 phần trăm công suất của một tín hiệu. Sai số hiệu dụng của nó bằng bao nhiêu phần giá trị hiệu dụng của tín hiệu?
:::
