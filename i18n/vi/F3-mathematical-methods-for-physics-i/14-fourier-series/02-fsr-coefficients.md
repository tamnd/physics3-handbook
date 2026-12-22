---
title: Các hệ số
source: content/F3-mathematical-methods-for-physics-i/14-fourier-series/02-fsr-coefficients.md
source_hash: "351da032"
translator: agent
reviewed_by: ""
---

Chuỗi @eq:fsr-series có vô số hệ số. Làm thế nào để tìm mỗi hệ số từ tín hiệu? Các hoạ âm có một tính chất làm việc này trở nên dễ: trên một chu kì, tích của hai hoạ âm khác nhau có giá trị trung bình bằng không. Vì vậy một tích phân lấy ra một hệ số và bỏ đi mọi hệ số khác. Trong mục này chúng ta dùng điều đó để tìm các hệ số, và thấy những hệ số nào bằng không do hình dạng của một tín hiệu.

## Tính trực giao

Lấy hai hoạ âm, $\sin m\omega t$ và $\sin n\omega t$, với $m \ne n$. Theo công thức tích của @chk:fsr-ready,
$$ \sin m\omega t\,\sin n\omega t = \tfrac{1}{2}\left[\cos(m - n)\omega t - \cos(m + n)\omega t\right] . $$
Mỗi hàm côsin ở vế phải thực hiện một số nguyên chu trình trong chu kì $T$, nên tích phân của nó trên chu kì bằng không. Tích phân của tích cũng bằng không. Nếu $m = n$, hàm côsin thứ nhất là $\cos 0 = 1$, và tích phân bằng $T/2$. Các hàm côsin và các tích hỗn hợp cũng như vậy. Với các số nguyên $m, n \ge 1$,
$$ \int_0^T \cos m\omega t\,\cos n\omega t\,\mathrm{d}t = \int_0^T \sin m\omega t\,\sin n\omega t\,\mathrm{d}t = \frac{T}{2}\,\delta_{mn} , \qquad \int_0^T \sin m\omega t\,\cos n\omega t\,\mathrm{d}t = 0 , $$ {#eq:fsr-orthogonality}
với $\delta_{mn} = 1$ nếu $m = n$ và bằng 0 nếu không. Các hoạ âm trực giao trên một chu kì. Từ này đến từ tích vô hướng của Chương 1: tích phân của một tích đóng vai trò tích vô hướng của hai tín hiệu, và hai hoạ âm khác nhau vuông góc với nhau. @fig:fsr-orthogonality cho thấy các diện tích. Tích $\sin x\,\sin 2x$, với $x = \omega t$, nằm trên trục cũng nhiều như nằm dưới trục, và các diện tích triệt tiêu nhau. Bình phương $\sin^2 x$ không bao giờ nằm dưới trục, và giá trị trung bình của nó là $1/2$.

::: figure fig:fsr-orthogonality {fig=f3-14-orthogonality width=1}
Tính trực giao dưới dạng diện tích, với $x = \omega t$ trên một chu kì. (a) $\sin x$ và $\sin 2x$ (màu xám) và tích của chúng (màu nhấn). Các diện tích trên trục (tô màu nhấn nhạt) và dưới trục (tô màu xám nhạt) bằng nhau, nên tích phân bằng không. (b) $\sin^2 x$ không bao giờ nằm dưới trục. Giá trị trung bình của nó là $1/2$ (nét đứt), và tích phân của nó trên chu kì là $\pi$.
:::

## Các công thức của các hệ số

Nhân @eq:fsr-series với $\cos m\omega t$ và lấy tích phân trên một chu kì. Theo @eq:fsr-orthogonality, mỗi số hạng của tổng cho không, trừ số hạng với $n = m$, cho $a_m T/2$. Hằng số cũng cho không, vì $\cos m\omega t$ có giá trị trung bình bằng không. Các hàm sin cũng như vậy. Vậy
$$ a_n = \frac{2}{T}\int_0^T s(t)\cos n\omega t\,\mathrm{d}t , \qquad b_n = \frac{2}{T}\int_0^T s(t)\sin n\omega t\,\mathrm{d}t . $$ {#eq:fsr-coefficients}
Với $n = 0$ công thức thứ nhất cho $a_0$, gấp đôi giá trị trung bình của $s$. Đó là lí do chuỗi có hằng số $a_0/2$: nó là giá trị trung bình của tín hiệu trên một chu kì. Mỗi khoảng có độ dài $T$ cho cùng các tích phân, chẳng hạn từ $-T/2$ tới $T/2$.

Mỗi công thức có một ý nghĩa dễ hiểu. Hệ số $b_n$ bằng hai lần giá trị trung bình của tích $s(t)\sin n\omega t$. Nếu tín hiệu lên xuống cùng nhịp với hoạ âm, tích phần lớn là dương và $b_n$ lớn. Nếu tín hiệu không có gì chung với hoạ âm, các giá trị của tích bù trừ nhau. @fig:fsr-square-products cho thấy điều này với một sóng vuông.

::: figure fig:fsr-square-products {fig=f3-14-square-products width=1}
Tích của một sóng vuông (nét đứt) có biên độ $A = 1$ với $\sin n\omega t$, trên một chu kì (màu nhấn), với diện tích được tô màu. (a) Với $n = 1$ tích không bao giờ âm. (b) Với $n = 2$ mỗi nửa chu kì có một thùy trên trục và một thùy dưới trục, và chúng triệt tiêu nhau. (c) Với $n = 3$ hai trong ba thùy của mỗi nửa chu kì triệt tiêu nhau, và còn lại một phần ba diện tích của (a).
:::

::: example ex:fsr-square-coefficients (Các hệ số của một sóng vuông)
Một sóng vuông có $s = A$ với $0 < t < T/2$ và $s = -A$ với $T/2 < t < T$. Tìm các hệ số Fourier của nó.

*Ước lượng.* Sóng bằng $+A$ khi $\sin\omega t$ dương, và bằng $-A$ khi nó âm. Vậy $b_1$ dương, và lớn hơn $A$ một chút, vì một hàm sin có biên độ $A$ nằm gọn bên trong hình vuông.

*Tích phân.* Với @eq:fsr-coefficients, và tích phân của $\sin n\omega t$, là $-\cos n\omega t/(n\omega)$,
$$ b_n = \frac{2A}{T}\left[ \int_0^{T/2} \sin n\omega t\,\mathrm{d}t - \int_{T/2}^{T} \sin n\omega t\,\mathrm{d}t \right] = \frac{2A}{n\pi}\left(1 - \cos n\pi\right) . $$
Ở đây $\omega T = 2\pi$, và $\cos n\pi$ bằng $-1$ với $n$ lẻ và $+1$ với $n$ chẵn. Vậy
$$ b_n = \begin{cases} \dfrac{4A}{n\pi} & n \text{ odd} , \\ 0 & n \text{ even} , \end{cases} \qquad s(t) = \frac{4A}{\pi}\left( \sin\omega t + \frac{1}{3}\sin 3\omega t + \frac{1}{5}\sin 5\omega t + \dots \right) . $$ {#eq:fsr-square-series}
Cùng các bước với $\cos n\omega t$ cho $a_n = 0$ với mỗi $n$. Các hệ số đầu tiên là $b_1 = 1{,}273A$, $b_3 = 0{,}424A$ và $b_5 = 0{,}255A$.

*Kiểm tra.* $b_1 = 4A/\pi = 1{,}27A$ lớn hơn $A$ một chút, như đã ước lượng. @fig:fsr-square-products cho $b_2 = 0$ và $b_3 = b_1/3$ từ các diện tích.
:::

Chuỗi này là **chuỗi sóng vuông**. Nó chỉ có các hoạ âm lẻ, và chỉ có các hàm sin. Phần tiếp theo cho thấy hình dạng của sóng cho bạn biết điều này trước khi bạn lấy tích phân.

## Tín hiệu chẵn và tín hiệu lẻ

Một tín hiệu là chẵn nếu $s(-t) = s(t)$: đồ thị của nó là ảnh gương của chính nó qua trục thẳng đứng. Nó là lẻ nếu $s(-t) = -s(t)$: một nửa vòng quay quanh gốc tọa độ giữ nguyên đồ thị của nó. @fig:fsr-even-odd cho thấy mỗi loại một tín hiệu. Các hàm côsin là chẵn và các hàm sin là lẻ. Tích của một tín hiệu chẵn và một tín hiệu lẻ là lẻ, và một tín hiệu lẻ có tích phân bằng không từ $-T/2$ tới $T/2$. Vậy:

- một tín hiệu chẵn có $b_n = 0$ với mỗi $n$, và chuỗi của nó chỉ có các hàm côsin;
- một tín hiệu lẻ có $a_n = 0$ với mỗi $n$, kể cả giá trị trung bình, và chuỗi của nó chỉ có các hàm sin.

::: figure fig:fsr-even-odd {fig=f3-14-even-odd width=1}
(a) Sóng tam giác có đỉnh tại $t = 0$ là chẵn: các điểm tại $\pm 0{,}3\,T$ có cùng độ cao. Chuỗi của nó chỉ có các hàm côsin. (b) Sóng vuông của @ex:fsr-square-coefficients là lẻ: các điểm tại $\pm 0{,}3\,T$ có các giá trị đối nhau. Chuỗi của nó chỉ có các hàm sin.
:::

Một tính đối xứng thứ ba loại bỏ các hoạ âm chẵn. Một tín hiệu có đối xứng nửa sóng nếu $s(t + T/2) = -s(t)$: nửa sau của mỗi chu kì là nửa đầu lật ngược. Hoạ âm $n$ thay đổi một thừa số $\cos n\pi = (-1)^n$ trong nửa chu kì, nên một hoạ âm chẵn không thể theo quy tắc này. Một tín hiệu có đối xứng nửa sóng chỉ có các hoạ âm lẻ. Sóng vuông và sóng tam giác có tính chất này.

Một tín hiệu chẵn hay lẻ còn tùy vào chỗ bạn đặt $t = 0$. Dời sóng vuông đi một phần tư chu kì, nó trở thành chẵn, chỉ có các hàm côsin. Các biên độ hoạ âm $A_n$ không đổi, nhưng các pha thay đổi.

## Dạng phức

Theo công thức Euler, @eq:vec-euler, $\cos\theta = (e^{i\theta} + e^{-i\theta})/2$ và $\sin\theta = (e^{i\theta} - e^{-i\theta})/(2i)$. Thay chúng vào @eq:fsr-series và gom các số hạng của mỗi hàm mũ:
$$ s(t) = \sum_{n=-\infty}^{\infty} c_n e^{in\omega t} , \qquad c_n = \frac{1}{T}\int_0^T s(t)\,e^{-in\omega t}\,\mathrm{d}t . $$ {#eq:fsr-complex-series}
Với $n \ge 1$, $c_n = (a_n - ib_n)/2$ và $c_{-n} = (a_n + ib_n)/2$, và $c_0 = a_0/2$. Với một tín hiệu thực, $c_{-n}$ là số phức liên hợp của $c_n$, và $\lvert c_n \rvert = A_n/2$. Tính trực giao của @eq:fsr-orthogonality trở thành một quy tắc: giá trị trung bình của $e^{im\omega t}e^{-in\omega t}$ trên một chu kì bằng 1 nếu $m = n$, và bằng 0 nếu không. Mỗi hoạ âm bây giờ là một cặp mũi tên quay theo hai chiều ngược nhau, như trong @fig:fsr-phasors. Tổng của chúng luôn nằm trên trục thực. Dạng phức ngắn gọn hơn, và M2, Chương 9 dùng nó cho biến đổi Fourier. Với sóng vuông nó cho $c_n = -2iA/(n\pi)$ với $n$ lẻ.

::: figure fig:fsr-phasors {fig=f3-14-phasors width=0.5}
Một hoạ âm dưới dạng hai số hạng phức. Mũi tên $c_1 e^{i\omega t}$ quay ngược chiều kim đồng hồ, và mũi tên $c_{-1}e^{-i\omega t}$ là ảnh gương của nó qua trục thực và quay theo chiều kim đồng hồ. Tổng của chúng (màu nhấn) nằm trên trục thực, $2\lvert c_1 \rvert\cos(\omega t + \arg c_1)$.
:::

::: check chk:fsr-coefficients
1. Tìm $a_0$ của một tín hiệu bằng \qty{5}{V} trong một phần tư đầu của mỗi chu kì và bằng không trong phần còn lại.
2. Tín hiệu $s(t) = t^2$ trên $-T/2 < t < T/2$, được lặp lại, là chẵn, lẻ hay không chẵn không lẻ? Những hệ số nào bằng không?
3. Một tín hiệu có $c_3 = 0{,}2 - 0{,}1i$. Tìm $a_3$, $b_3$ và biên độ hoạ âm $A_3$.
:::
