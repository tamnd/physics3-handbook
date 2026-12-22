---
title: Chuỗi Fourier phức
source: content/M2-oscillations-and-waves/09-fourier-analysis/01-fou-complex-series.md
source_hash: "9180b0ef"
translator: agent:e1ch03
reviewed_by: ""
---

Hãy ngân một nốt đều trước một chiếc điện thoại vẽ âm thanh thành đường cong. Một hình dạng lặp đi lặp lại, từ mép này sang mép kia của màn hình. Chương 8 viết hình dạng của sợi dây trên $0 \le x \le L$ thành một tổng các hàm sin, vì mỗi hàm sin là một mode của dây. Đường cong của nốt bạn ngân không có hai đầu cố định. Với chu kì $T$, nó cần cả hàm côsin lẫn hàm sin, và có thể có thêm một giá trị trung bình. Cách gọn nhất để viết chung tất cả là dùng mũi tên quay $e^{i\omega t}$ của Chương 1, vì mũi tên này mang một hàm côsin và một hàm sin cùng một lúc (@eq:sho-complex).

## Chuỗi {#sec:fou-series}

Cho $x(t)$ lặp lại với chu kì $T$, tức là $x(t + T) = x(t)$, và đặt
$$ \omega_1 = \frac{2\pi}{T} , \qquad f_1 = \frac{1}{T} $$
là tần số góc và tần số của âm cơ bản. Các dao động lặp lại với chu kì $T$ là $e^{in\omega_1 t}$ với mọi số nguyên $n$, dương, âm hoặc bằng không.

::: definition def:fou-complex-series (Chuỗi Fourier phức)
**Chuỗi Fourier phức** của một tín hiệu $x(t)$ có chu kì $T$ là
$$ x(t) = \sum_{n=-\infty}^{\infty} c_n e^{in\omega_1 t} , $$ {#eq:fou-series}
với các hệ số phức
$$ c_n = \frac{1}{T}\int_0^T x(t)\,e^{-in\omega_1 t}\,\mathrm{d}t . $$ {#eq:fou-coefficients}
Hệ số $c_n$ có cùng đơn vị với $x$. Tích phân có thể lấy trên một khoảng bất kì có độ dài $T$.
:::

Công thức của các hệ số có được nhờ cùng một bước như ở @sec:stw-coefficients: nhân với một số hạng rồi lấy tích phân trên một chu kì, để mọi số hạng khác biến mất. Bước này thực hiện được vì các hàm mũ [trực giao]{.idx key="tính trực giao!của các hàm mũ phức"} với nhau.

::: derivation der:fou-orthogonality (Tính trực giao của các hàm mũ)
Với một số nguyên $j \ne 0$, $e^{ij\omega_1 t}$ đi quanh đường tròn đơn vị $j$ lần trong một chu kì, và
$$ \frac{1}{T}\int_0^T e^{ij\omega_1 t}\,\mathrm{d}t = \frac{e^{ij\omega_1 T} - 1}{ij\omega_1 T} = \frac{e^{i2\pi j} - 1}{i2\pi j} = 0 . $$
Với $j = 0$, hàm dưới dấu tích phân bằng $1$ và trung bình bằng $1$. Đặt $j = n - m$:
$$ \frac{1}{T}\int_0^T e^{in\omega_1 t}\,e^{-im\omega_1 t}\,\mathrm{d}t = \begin{cases} 1 & n = m , \\ 0 & n \ne m . \end{cases} $$ {#eq:fou-orthogonality}
Nhân @eq:fou-series với $e^{-im\omega_1 t}$ rồi lấy trung bình trên một chu kì. Mỗi số hạng với $n \ne m$ cho kết quả bằng không, còn số hạng $n = m$ cho $c_m$, đó chính là @eq:fou-coefficients.
:::

## Tín hiệu thực {#sec:fou-real-signals}

Áp suất âm hay độ cao của mặt biển là một số thực, nhưng các số hạng của @eq:fou-series là số phức. Các phần ảo phải triệt tiêu nhau. Lấy liên hợp phức của @eq:fou-coefficients: với $x$ thực, liên hợp của $e^{-in\omega_1 t}$ là $e^{in\omega_1 t}$, nên
$$ c_{-n} = \overline{c_n} . $$ {#eq:fou-conjugate}
Khi đó các số hạng $n$ và $-n$ là liên hợp của nhau, và tổng của chúng bằng hai lần phần thực của một trong hai số hạng. Trung bình $c_0$ là số thực, và
$$ x(t) = c_0 + \sum_{n=1}^{\infty} \operatorname{Re}\left(2c_n\,e^{in\omega_1 t}\right) . $$ {#eq:fou-real-series}
Hãy so sánh điều này với @eq:sho-complex: số $2c_n$ là [biên độ phức]{.idx} của họa âm $n$. Họa âm này có biên độ $2\lvert c_n\rvert$ và tần số $nf_1$. Mỗi số hạng của @eq:fou-real-series là một mũi tên dài $2\lvert c_n\rvert$ quay $n$ vòng trong mỗi chu kì. Các mũi tên đặt nối đuôi nhau cho một điểm trong mặt phẳng, và phần thực của điểm đó là tín hiệu, như ở @fig:fou-phasor-sum. Các $n$ âm không phải là các tần số mới. Chúng là các ảnh đối xứng làm cho tổng là số thực.

::: figure fig:fou-phasor-sum {fig=m2-09-phasor-sum width=1 interactive=fou-phasor-sum}
Sóng vuông như một tổng các mũi tên quay. (a) Tại một phần mười chu kì, các mũi tên $2c_ne^{in\omega_1 t}$ của các họa âm 1, 3, 5 và 7, đặt nối đuôi nhau. Phần thực của đầu mút cuối cùng là tổng của bốn số hạng. (b) Tổng của bốn số hạng trong một chu kì, trên sóng vuông. Hãy lần theo dấu chấm ở (b) ngược về đầu mút ở (a).
:::

::: definition def:fou-spectrum (Phổ)
**Phổ** của một tín hiệu tuần hoàn là tập hợp các độ lớn $\lvert c_n\rvert$ của các hệ số Fourier của nó, vẽ thành các cột tại các tần số $nf_1$. Trong phổ hai phía, $n$ chạy qua mọi số nguyên; với một tín hiệu thực, các cột tại $-nf_1$ và $nf_1$ có cùng độ cao theo @eq:fou-conjugate. Phổ một phía của một tín hiệu thực cho thấy các biên độ $2\lvert c_n\rvert$ của các họa âm, với $n \ge 1$.
:::

Phổ giữ lại các độ lớn và bỏ đi các pha $\arg c_n$. Tai người cũng làm gần như vậy: với phần lớn người nghe, hai âm có cùng các họa âm nhưng khác pha nghe giống nhau [@helmholtz1885].

::: example ex:fou-square-wave (Các hệ số của một sóng vuông)
Một sóng vuông có giá trị $A$ khi $0 < t < T/2$ và $-A$ khi $T/2 < t < T$. Tìm các hệ số và các họa âm của nó.

Trung bình bằng không, nên $c_0 = 0$. Với $n \ne 0$, dùng $\omega_1 T = 2\pi$ và $e^{-in\pi} = (-1)^n$, hai nửa của @eq:fou-coefficients cho
$$ \int_0^{T/2} e^{-in\omega_1 t}\,\mathrm{d}t = \frac{1 - (-1)^n}{in\omega_1} , \qquad \int_{T/2}^{T} e^{-in\omega_1 t}\,\mathrm{d}t = \frac{(-1)^n - 1}{in\omega_1} . $$
Tích phân thứ nhất mang dấu $+A$ và tích phân thứ hai mang dấu $-A$, nên
$$ c_n = \frac{A}{T}\,\frac{2\left(1 - (-1)^n\right)}{in\omega_1} = \frac{A\left(1 - (-1)^n\right)}{i\pi n} = \begin{cases} -\dfrac{2iA}{\pi n} & n \text{ odd} , \\ 0 & n \text{ even} . \end{cases} $$
Các họa âm chẵn không có mặt, và các họa âm lẻ giảm theo $1/n$: $\lvert c_1\rvert = 2A/\pi = 0{,}637A$, $\lvert c_3\rvert = 0{,}212A$, $\lvert c_5\rvert = 0{,}127A$. Biên độ phức của họa âm $n$ là $2c_n = -4iA/(\pi n)$, và $\operatorname{Re}(-ie^{in\omega_1 t}) = \sin n\omega_1 t$. Vậy
$$ x(t) = \frac{4A}{\pi}\left(\sin\omega_1 t + \frac{\sin 3\omega_1 t}{3} + \frac{\sin 5\omega_1 t}{5} + \dots\right) , $$
chính là chuỗi mà Chương 8 tìm được cho cùng sóng đó trên một sợi dây, @eq:stw-square-coefficients với $h = A$. Âm cơ bản có biên độ $4A/\pi = 1{,}27A$, lớn hơn độ cao $A$ của chính sóng; các họa âm cao hơn kéo tổng trở lại $A$.
:::

@fig:fou-square-saw đặt phổ của sóng vuông cạnh phổ của một [sóng răng cưa]{.idx}, sóng này tăng đều rồi tụt xuống. Với sóng răng cưa $A(2t/T - 1)$ trên $0 < t < T$, các bước tương tự cho $c_n = iA/(\pi n)$ với mọi $n \ne 0$. Sóng răng cưa có một bước nhảy trong mỗi chu kì còn sóng vuông có hai, nên cả hai phổ đều giảm theo $1/n$, như @rem:stw-convergence nói về một bước nhảy. Điều phân biệt chúng là những họa âm nào có mặt. Sóng vuông sau nửa chu kì thì như cũ nhưng đổi dấu, $x(t + T/2) = -x(t)$, và điều này loại bỏ mọi [họa âm chẵn]{.idx key="họa âm!bậc chẵn"}.

::: figure fig:fou-square-saw {fig=m2-09-square-saw width=1}
Hai tín hiệu có chu kì $T$ và phổ hai phía $\lvert c_n\rvert/A$ của chúng với $-9 \le n \le 9$: (a) sóng vuông, (b) sóng răng cưa. Hãy so sánh những cột nào bị thiếu trong mỗi phổ, và các cột giảm nhanh đến đâu.
:::

## Đẳng thức Parseval và công suất trong mỗi họa âm {#sec:fou-parseval}

Trung bình của $x^2$ trong một chu kì đo độ mạnh của một tín hiệu. Với một âm, nó tỉ lệ với công suất trung bình mà âm mang theo, và với một điện áp trên một điện trở, nó tỉ lệ với nhiệt lượng tỏa ra. Thay @eq:fou-series vào một thừa số $x$ và liên hợp của nó vào thừa số kia, rồi dùng @eq:fou-orthogonality. Mọi tích của hai số hạng khác nhau đều có trung bình bằng không, và
$$ \frac{1}{T}\int_0^T \lvert x(t)\rvert^2\,\mathrm{d}t = \sum_{n=-\infty}^{\infty} \lvert c_n\rvert^2 . $$ {#eq:fou-parseval}
Đây là [đẳng thức Parseval]{.idx} cho chuỗi phức (math3:N8). Với một tín hiệu thực, các số hạng $n$ và $-n$ bằng nhau, nên họa âm $n \ge 1$ chứa phần $2\lvert c_n\rvert^2$ của trung bình bình phương, tức là $\tfrac12(2\lvert c_n\rvert)^2$, trung bình bình phương của một hàm côsin có biên độ $2\lvert c_n\rvert$. Công suất trung bình được chia cho các họa âm mà không có số hạng chéo nào, dù các pha có giá trị thế nào.

Với sóng vuông, trung bình của $x^2$ là $A^2$, và họa âm $n$ chứa $2\lvert c_n\rvert^2 = 8A^2/(\pi^2n^2)$. Âm cơ bản chiếm phần $8/\pi^2 = 0{,}811$ của công suất, các họa âm đến 3 chiếm $0{,}901$, đến 5 chiếm $0{,}933$ và đến 7 chiếm $0{,}950$. @fig:fou-parseval vẽ các phần này. Tổng của tất cả các phần là 1, đó lại chính là tổng $1 + 1/9 + 1/25 + \dots = \pi^2/8$ của @sec:stw-parseval. Với sóng răng cưa, có trung bình bình phương $A^2/3$, âm cơ bản chiếm $2(A/\pi)^2/(A^2/3) = 6/\pi^2 = 0{,}608$, ít hơn so với sóng vuông, vì sóng răng cưa có cả các họa âm chẵn.

::: figure fig:fou-parseval {fig=m2-09-parseval width=0.8}
Phần công suất trung bình của sóng vuông trong mỗi họa âm lẻ (cột), và phần trong tất cả các họa âm đến $n$ (chấm). Hãy để ý âm cơ bản chứa bao nhiêu công suất, và vài phần trăm cuối cùng được thêm vào chậm thế nào.
:::

::: check chk:fou-complex-series
1. Một tín hiệu là $x(t) = 2 + 3\cos(\omega_1 t) + 4\sin(2\omega_1 t)$. Tìm $c_0$, $c_1$, $c_{-1}$, $c_2$ và $c_{-2}$ mà không cần tính tích phân.
2. Với tín hiệu ở câu 1, tìm trung bình của $x^2$ từ @eq:fou-parseval.
3. Một tín hiệu thực có $c_3 = \qty{1.0}{mV} - i\,\qty{1.0}{mV}$. $c_{-3}$ bằng bao nhiêu, và biên độ và tần số của họa âm thứ ba của nó là bao nhiêu nếu $T = \qty{5}{ms}$?
:::
