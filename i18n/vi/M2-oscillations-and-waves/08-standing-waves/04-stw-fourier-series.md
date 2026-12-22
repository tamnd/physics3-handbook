---
title: Chuỗi Fourier
source: content/M2-oscillations-and-waves/08-standing-waves/04-stw-fourier-series.md
source_hash: "7bb44d55"
translator: agent:e1ch03
reviewed_by: ""
---

Một người chơi guitar dùng miếng gảy kéo dây lệch sang một bên rồi buông ra. Trước khi buông, dây gồm hai đoạn thẳng với một góc gãy tại miếng gảy, tức là một hình tam giác. Hình tam giác này không phải là dạng của một mode nào. Nhưng phương trình sóng là tuyến tính. Nếu ta viết được hình tam giác thành một tổng các dạng mode,
$$ y(x, 0) = \sum_{n=1}^{\infty} b_n\sin\frac{n\pi x}{L} , $$
thì mỗi số hạng chuyển động như một mode riêng, với tần số riêng của nó, và chuyển động của dây là
$$ y(x, t) = \sum_{n=1}^{\infty} b_n\sin\frac{n\pi x}{L}\cos\omega_n t . $$ {#eq:stw-motion-sum}
Hàm côsin theo thời gian cho mỗi mode bắt đầu ở độ lệch lớn nhất và ở trạng thái nghỉ, vì lúc buông dây đang đứng yên. Còn lại hai câu hỏi. Có phải mọi hình dạng của dây đều viết được thành một tổng các hàm sin không? Và làm sao tìm được các số $b_n$? Mục này trả lời cả hai.

## Chuỗi {#sec:stw-sine-series}

::: definition def:stw-fourier-series (Chuỗi Fourier sin)
**Chuỗi Fourier** của một hàm $y_0$ trên khoảng $0 \le x \le L$ là tổng
$$ y_0(x) = \sum_{n=1}^{\infty} b_n\sin\frac{n\pi x}{L} . $$ {#eq:stw-sine-series}
Các số $b_n$ là các **hệ số Fourier** của $y_0$. Chúng có cùng đơn vị với $y_0$.
:::

Mỗi số hạng bằng không tại $x = 0$ và tại $x = L$, nên tổng này hợp với một sợi dây có hai đầu cố định. Năm 1753 [Daniel Bernoulli]{.idx key="Bernoulli, Daniel"} viết chuyển động của dây thành một tổng các mode, còn [Euler]{.idx key="Euler, Leonhard"} thì không tin rằng một tổng các hàm sin trơn lại có thể tạo ra một hình dạng có góc gãy. Trong công trình về nhiệt, gửi [Viện Hàn lâm Paris]{.idx} năm 1807 và in năm 1822, [Fourier]{.idx key="Fourier, Joseph"} chỉ ra cách tính các hệ số của một hình dạng bất kì [@fourier1822]. Chứng minh rằng tổng này cho lại đúng hình dạng ban đầu ra đời muộn hơn; phát biểu của nó nằm ở cuối mục này.

## Tính trực giao {#sec:stw-orthogonality}

Chuỗi trộn tất cả các hệ số vào một tổng, còn ta muốn tìm từng hệ số một. Một tính chất của các dạng mode giúp ta tách chúng ra. Tích phân của tích hai dạng mode khác nhau dọc theo dây bằng không.

::: derivation der:stw-orthogonality (Các dạng mode trực giao với nhau)
Lấy hai số nguyên $n \ge 1$ và $n' \ge 1$. Công thức $\sin\alpha\,\sin\beta = \tfrac12\left[\cos(\alpha - \beta) - \cos(\alpha + \beta)\right]$ cho
$$ \int_0^L \sin\frac{n\pi x}{L}\,\sin\frac{n'\pi x}{L}\,\mathrm{d}x = \frac12\int_0^L \cos\frac{(n - n')\pi x}{L}\,\mathrm{d}x - \frac12\int_0^L \cos\frac{(n + n')\pi x}{L}\,\mathrm{d}x . $$
Với một số nguyên $j \ne 0$, tích phân của $\cos(j\pi x/L)$ từ $0$ đến $L$ là $\frac{L}{j\pi}\sin(j\pi) = 0$: hàm côsin đi trọn một số nguyên lần nửa vòng, và các phần dương và âm của nó triệt tiêu nhau (math3:N1). Khi $n \ne n'$, cả $n - n'$ và $n + n'$ đều khác không, và cả hai tích phân đều bằng không. Khi $n = n'$, tích phân thứ nhất là $\int_0^L 1\,\mathrm{d}x = L$ và tích phân thứ hai bằng không. Vậy
$$ \int_0^L \sin\frac{n\pi x}{L}\,\sin\frac{n'\pi x}{L}\,\mathrm{d}x = \begin{cases} L/2 & n = n' , \\ 0 & n \ne n' . \end{cases} $$ {#eq:stw-orthogonality}
:::

Các hàm mà tích của chúng có tích phân bằng không được gọi là trực giao. Từ này được mượn từ vectơ. Hai vectơ vuông góc có tích vô hướng bằng không, và tích phân của một tích đóng vai trò tích vô hướng cho các hàm (math3:A1). @fig:stw-orthogonality vẽ hai trường hợp: tích của hai mode khác nhau dương ở một số chỗ và âm ở những chỗ khác, và các diện tích triệt tiêu nhau đúng hoàn toàn. Tích của một mode với chính nó không bao giờ âm, và diện tích của nó bằng một nửa chiều dài dây nhân với một.

::: figure fig:stw-orthogonality {fig=m2-08-orthogonality width=1}
(a) Các mode 1 và 2 của một sợi dây (đường mảnh) và tích của chúng (đường đậm), với diện tích dưới đường tích được tô màu: phần nằm trên và phần nằm dưới trục bằng nhau. (b) Mode 2 và bình phương của nó, có diện tích bằng $L/2$. Hãy so sánh các diện tích tô màu ở trên và ở dưới trục trong mỗi hình.
:::

## Các hệ số {#sec:stw-coefficients}

Bây giờ nhân cả hai vế của @eq:stw-sine-series với $\sin(n'\pi x/L)$ rồi lấy tích phân từ $0$ đến $L$. Ở vế phải, mỗi số hạng của tổng cho một tích phân dạng @eq:stw-orthogonality. Tất cả chúng đều bằng không, trừ số hạng $n = n'$, cho $b_{n'} L/2$. Vậy hệ số của mode $n$ là
$$ b_n = \frac{2}{L}\int_0^L y_0(x)\sin\frac{n\pi x}{L}\,\mathrm{d}x . $$ {#eq:stw-coefficients}
Tích phân này đo xem hình dạng giống mode $n$ đến mức nào. Đây cũng chính là bước tìm thành phần của một vectơ theo một trục: lấy tích vô hướng với vectơ đơn vị của trục đó. Mỗi hệ số được tính bằng tích phân riêng của nó, nên việc thêm số hạng về sau không làm thay đổi các hệ số đã tìm được.

::: derivation der:stw-pluck-coefficients (Các hệ số của một dây được gảy)
Một sợi dây bị kéo lệch tại $x = d$ tới độ cao $h$ và được giữ đứng yên. Hình dạng của nó là hai đoạn thẳng:
$$ y_0(x) = \begin{cases} hx/d & 0 \le x \le d , \\ h(L - x)/(L - d) & d \le x \le L . \end{cases} $$
Đặt $k_n = n\pi/L$. Tích phân từng phần cho, trên đoạn thứ nhất,
$$ \int_0^d x\sin k_n x\,\mathrm{d}x = -d\,\frac{\cos k_n d}{k_n} + \frac{\sin k_n d}{k_n^2} , $$
và trên đoạn thứ hai, nơi $\sin k_n L = 0$,
$$ \int_d^L (L - x)\sin k_n x\,\mathrm{d}x = \frac{(L - d)\cos k_n d}{k_n} + \frac{\sin k_n d}{k_n^2} . $$
Nhân tích phân thứ nhất với $h/d$ và tích phân thứ hai với $h/(L - d)$, rồi cộng lại. Các số hạng côsin triệt tiêu nhau, và tổng là $(h/d)\sin(k_n d)/k_n^2 + (h/(L - d))\sin(k_n d)/k_n^2 = hL\sin(k_n d)/(k_n^2 d(L - d))$. Theo @eq:stw-coefficients,
$$ b_n = \frac{2hL^2}{n^2\pi^2 d(L - d)}\sin\frac{n\pi d}{L} . $$ {#eq:stw-pluck-coefficients}
:::

Có hai điều nổi bật trong @eq:stw-pluck-coefficients. Các hệ số giảm theo $1/n^2$, nên các mode cao yếu. Và thừa số $\sin(n\pi d/L)$ bằng không với mọi mode có nút tại điểm gảy. @sec:stw-timbre dùng cả hai điều này.

::: example ex:stw-pluck-middle (Gảy ở chính giữa)
Một sợi dây được gảy ở chính giữa, $d = L/2$, với độ cao $h = \qty{5.0}{mm}$. Khi đó $d(L - d) = L^2/4$ và @eq:stw-pluck-coefficients trở thành $b_n = (8h/(n^2\pi^2))\sin(n\pi/2)$. Hàm sin lần lượt bằng $1, 0, -1, 0, 1, \dots$, nên các mode chẵn không có mặt. Ước lượng trước: $8/\pi^2$ vào khoảng $0{,}8$, nên âm cơ bản có biên độ khoảng $\qty{4}{mm}$. Tính chi tiết,
$$ b_1 = \frac{8h}{\pi^2} = \qty{4.05}{mm}, \qquad b_3 = -\frac{8h}{9\pi^2} = \qty{-0.450}{mm}, \qquad b_5 = \frac{8h}{25\pi^2} = \qty{0.162}{mm} . $$
Tại chính giữa dây, $\sin(n\pi/2)$ bằng $1$, $-1$, $1$ với ba mode này, nên ba số hạng cộng lại thành $\qty{4.05}{mm} + \qty{0.450}{mm} + \qty{0.162}{mm} = \qty{4.66}{mm}$, đã bằng 93 phần trăm độ cao. Phần 7 phần trăm còn lại được bù dần bởi rất nhiều số hạng nhỏ của các mode cao hơn.
:::

@fig:stw-pluck-terms dựng hình tam giác từ các mode của nó, và @fig:stw-pluck-partial vẽ các tổng riêng cho một lần gảy tại một phần năm chiều dài. Ở xa góc gãy, tổng đã gần với hình dạng chỉ sau vài số hạng. Tại góc gãy, cần nhiều số hạng hơn hẳn, vì một góc gãy cần các sóng ngắn.

::: figure fig:stw-pluck-terms {fig=m2-08-pluck-terms width=1}
(a) Các mode 1, 3, 5 và 7 của một sợi dây được gảy ở chính giữa, mỗi mode với độ cao $b_n$ ở @ex:stw-pluck-middle. (b) Tổng của chúng (màu nhấn) trên hình tam giác của lần gảy (nét đứt màu xám). Hãy xem tổng của bốn số hạng lệch khỏi hình tam giác nhiều nhất ở đâu.
:::

::: figure fig:stw-pluck-partial {fig=m2-08-pluck-partial width=1}
Các tổng riêng của chuỗi của một sợi dây được gảy tại một phần năm chiều dài (màu nhấn), với các mode tới $N = 1$, $3$, $9$ và $27$, trên hình dạng của lần gảy (nét đứt màu xám). Hãy theo dõi góc gãy trở nên nhọn dần khi $N$ tăng.
:::

## Bước nhảy và độ vọt lố Gibbs {#sec:stw-gibbs}

Một sợi dây không thể có bước nhảy, nhưng một tín hiệu thì có thể, và Chương 9 cần những tín hiệu như vậy. Tín hiệu đơn giản nhất là một hằng số, $y_0(x) = h$ với $0 < x < L$. Chuỗi ở @eq:stw-sine-series bằng không ở cả hai đầu, nên gần mỗi đầu nó phải leo từ $0$ lên $h$ trong một khoảng ngắn. @eq:stw-coefficients cho
$$ b_n = \frac{2h}{L}\int_0^L \sin\frac{n\pi x}{L}\,\mathrm{d}x = \frac{2h}{n\pi}\left(1 - \cos n\pi\right) = \begin{cases} 4h/(n\pi) & n \text{ odd} , \\ 0 & n \text{ even} . \end{cases} $$ {#eq:stw-square-coefficients}
Ngoài khoảng này, chuỗi lặp lại hình dạng theo kiểu lộn ngược: nó bằng $-h$ khi $-L < x < 0$, và cứ thế tiếp tục. Vậy chuỗi là một [sóng vuông]{.idx}, nhảy từ $-h$ lên $h$ tại mỗi đầu dây. Các hệ số của nó chỉ giảm theo $1/n$, chậm hơn các hệ số của lần gảy.

@fig:stw-square-partial vẽ các tổng riêng $S_N(x) = \sum_{n=1}^{N} b_n\sin(n\pi x/L)$ với $N = 1, 3, 9, 27$. Ở giữa, chúng ổn định quanh $h$. Gần mỗi bước nhảy, chúng vọt lố. Khi $N$ tăng, chỗ vọt lố dịch lại gần bước nhảy hơn và hẹp hơn, nhưng không thấp đi. Độ cao của nó tiến tới khoảng 9 phần trăm bước nhảy, tức là cao hơn $h$ một đoạn $0{,}179h$ với bước nhảy $2h$. Đây là **hiện tượng Gibbs**. [Wilbraham]{.idx key="Wilbraham, Henry"} tìm ra nó năm 1848 [@wilbraham1848], và [Gibbs]{.idx key="Gibbs, J. Willard"} mô tả lại nó năm 1899 [@gibbs1899]. @fig:stw-gibbs-zoom nhìn bước nhảy qua một chiếc kính lúp.

::: figure fig:stw-square-partial {fig=m2-08-square-partial width=1 interactive=stw-fourier-partial}
Các tổng riêng $S_N$ của chuỗi của hằng số $h$ trên $[0, L]$, với $N = 1$, $3$, $9$ và $27$ (màu nhấn), trên sóng vuông mà chuỗi lặp lại (nét đứt màu xám). Hãy nhìn độ cao của đỉnh đầu tiên cạnh mỗi bước nhảy.
:::

::: figure fig:stw-gibbs-zoom {fig=m2-08-gibbs-zoom width=0.9}
Phần $0 \le x \le 0{,}15L$ của dây gần bước nhảy tại $x = 0$, với $N = 9$, $27$ và $81$. Đường chấm chấm ở mức $1{,}179h$. Hãy so sánh độ cao của ba đỉnh đầu tiên và khoảng cách của chúng tới bước nhảy.
:::

Chỗ vọt lố không có nghĩa là chuỗi sai. Tại mỗi điểm cố định $x$ bên trong dây, $S_N(x)$ tiến tới $h$ khi $N$ tăng: đỉnh dịch qua điểm đó về phía bước nhảy. Nhưng sai số lớn nhất trên toàn khoảng không tiến tới không. Một tổng các hàm sin trơn có thể tiến gần một bước nhảy bao nhiêu tùy ý tại từng điểm, nhưng không thể tại mọi điểm cùng một lúc.

## Khi nào chuỗi hội tụ {#sec:stw-convergence}

Định lí trả lời câu hỏi này được chứng minh trong Math 3.0 (math3:N8). Ở đây ta phát biểu nó cho các hình dạng của tập này.

::: remark rem:stw-convergence (Sự hội tụ của chuỗi Fourier)
Cho $y_0$ trơn từng khúc trên $[0, L]$: $y_0$ và $y_0'$ liên tục, trừ tại một số hữu hạn điểm, nơi chúng có giới hạn hữu hạn từ mỗi phía.

- Tại mỗi điểm $x$ với $0 < x < L$ mà $y_0$ liên tục, chuỗi @eq:stw-sine-series hội tụ về $y_0(x)$. Tại một bước nhảy, chuỗi hội tụ về trung bình của hai giới hạn, $\tfrac12\left[y_0(x^-) + y_0(x^+)\right]$.
- Khi $y_0$ còn liên tục trên $[0, L]$ và $y_0(0) = y_0(L) = 0$, [sự hội tụ là đều]{.idx key="hội tụ!đều"}: sai số lớn nhất trên toàn khoảng tiến tới không, và không có vọt lố.
- Các hệ số giảm theo $1/n$ khi hình dạng (hoặc bản sao lộn ngược lặp lại của nó) có bước nhảy, theo $1/n^2$ khi nó có góc gãy, và nhanh hơn khi nó trơn hơn.
:::

Mọi hình dạng mà một sợi dây thật có thể có đều liên tục và bằng không ở hai đầu, nên chuỗi của nó hội tụ ở mọi nơi mà không vọt lố. Sóng vuông có bước nhảy, và chuỗi của nó gặp phải độ vọt lố Gibbs. @fig:stw-coefficient-decay vẽ hai tốc độ giảm này.

::: figure fig:stw-coefficient-decay {fig=m2-08-coefficient-decay width=0.8}
Độ lớn của các hệ số Fourier $\lvert b_n\rvert / h$ theo $n$, trên các trục logarit, với sóng vuông (màu nhấn) và với lần gảy ở chính giữa (màu mực), cùng các đường $1/n$ và $1/n^2$ (nét đứt). Hãy so sánh các độ dốc.
:::

::: simulation sim:stw-series (Tổng riêng và chỗ vọt lố) {sim=series}
Chương trình `sims/M2/series` cộng chuỗi sin của sóng vuông và của lần gảy trên một dây dài 1 có hai đầu cố định, rồi so sánh các tổng riêng với các hình dạng. Với sóng vuông, đỉnh đầu tiên của tổng đến họa âm $n$ nằm tại $x = 1/(n + 1)$. Chỗ vọt lố bằng $0{,}137$ bước nhảy khi $n = 1$, $0{,}0912$ khi $n = 9$ và $0{,}0895$ khi $n = 199$ và $n = 999$. Giới hạn là $(2\,\mathrm{Si}(\pi)/\pi - 1)/2 = 0{,}0895$, trong đó $\mathrm{Si}(\pi) = 1{,}8519$ là tích phân sin. Sai số căn quân phương trên cả dây vẫn giảm: nó bằng $0{,}0450$ khi $n = 199$ và $0{,}0201$ khi $n = 999$, giảm $2{,}24 = \sqrt{999/199}$ lần. Vậy chuỗi hội tụ theo trung bình, như $n^{-1/2}$, nhưng không hội tụ đều gần bước nhảy. Trên $0{,}1 \le x \le 0{,}9$, xa các bước nhảy, sai số lớn nhất giảm gần như $1/n$, từ $0{,}0989$ khi $n = 20$ xuống $0{,}00206$ khi $n = 1000$. Với lần gảy tại $x = 0{,}2$, sai số lớn nhất nằm ở góc nhọn, bằng $0{,}0316$ khi $n = 20$ và $0{,}000633$ khi $n = 1000$. Với $10^6$ họa âm, @eq:stw-parseval cho $1{,}999999189$ với sóng vuông, so với giá trị đúng $2$, và phần đuôi còn thiếu vào khoảng $8/(\pi^2 n) = 8{,}1 \times 10^{-7}$. Hãy đổi các họa âm của các tổng bằng cờ `-square` và điểm gảy bằng `-p`.
:::

## Đẳng thức Parseval {#sec:stw-parseval}

Bình phương chuỗi rồi lấy tích phân dọc theo dây. Theo @eq:stw-orthogonality, mỗi tích của hai mode khác nhau cho không, và mỗi bình phương cho $L/2$. Vậy
$$ \frac{2}{L}\int_0^L y_0(x)^2\,\mathrm{d}x = \sum_{n=1}^{\infty} b_n^2 . $$ {#eq:stw-parseval}
Đây là đẳng thức Parseval. Trung bình bình phương của hình dạng được chia cho các mode, không có số hạng chéo nào. Với sóng vuông, vế trái là $2h^2$, và với @eq:stw-square-coefficients vế phải là $(16h^2/\pi^2)(1 + 1/9 + 1/25 + \dots)$. Như vậy đẳng thức còn cho ta tổng $1 + 1/3^2 + 1/5^2 + \dots = \pi^2/8$. @sec:stw-timbre dùng @eq:stw-parseval để chia năng lượng của một sợi dây cho các mode của nó.

::: check chk:stw-fourier-series
1. Tìm các hệ số Fourier của $y_0(x) = \qty{2.0}{mm}\,\sin(3\pi x/L) + \qty{0.5}{mm}\,\sin(7\pi x/L)$ trên $[0, L]$ mà không cần tính tích phân.
2. Chuỗi của hằng số $h$ cho giá trị bao nhiêu tại $x = 0$, và tại $x = L/2$? Dùng tổng $1 - 1/3 + 1/5 - \dots = \pi/4$.
3. Một hình dạng có góc gãy nhưng không có bước nhảy. $b_{30}$ nhỏ hơn $b_{10}$ khoảng bao nhiêu lần?
:::
