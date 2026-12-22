---
title: Ba sóng
source: content/F3-mathematical-methods-for-physics-i/14-fourier-series/03-fsr-three-waves.md
source_hash: "225119cb"
translator: agent
reviewed_by: ""
---

Ba sóng tuần hoàn xuất hiện nhiều lần trong phòng thí nghiệm. Đó là sóng vuông của một công tắc, sóng tam giác của một lần nạp và xả đều, và sóng răng cưa của một đoạn dốc chậm với một lần quay về nhanh. Trong mục này chúng ta tìm chuỗi của chúng, và so sánh ba chuỗi tiến tới sóng của chúng nhanh thế nào. Câu trả lời phụ thuộc vào các góc và các bước nhảy của sóng.

## Sóng vuông

Chuỗi của sóng vuông là @eq:fsr-square-series. Các tổng riêng của nó trong @fig:fsr-opening a tiến gần tới sóng khi bạn thêm số hạng, nhưng chậm, vì các hệ số chỉ giảm theo $1/n$. Đặt $t = T/4$, tại đó sóng bằng $A$ và $\sin n\omega t$ bằng $1, -1, 1, \dots$ với $n = 1, 3, 5, \dots$. Chuỗi cho
$$ A = \frac{4A}{\pi}\left(1 - \frac{1}{3} + \frac{1}{5} - \frac{1}{7} + \dots\right) , \qquad \text{so} \qquad 1 - \frac{1}{3} + \frac{1}{5} - \dots = \frac{\pi}{4} . $$
Tổng này hội tụ, nhưng chậm: 100 số hạng đầu tiên chỉ cho $\pi/4$ với sai số 0,3 phần trăm. Tại chính bước nhảy, tại $t = 0$, mỗi hàm sin bằng không, nên chuỗi cho 0. Đó là điểm giữa của bước nhảy, giữa $-A$ và $A$. Tại một bước nhảy, một chuỗi Fourier hội tụ tới giá trị trung bình của các giá trị ở hai bên.

## Sóng tam giác và sóng răng cưa

::: example ex:fsr-triangle (Vì sao sóng tam giác chỉ có các hoạ âm lẻ)
Sóng tam giác có đỉnh $A$ tại $t = 0$ và giảm theo một đường thẳng tới $-A$ tại $t = T/2$, như trong @fig:fsr-even-odd a. Nó có những hoạ âm nào, và chúng lớn bao nhiêu?

*Tính đối xứng.* Sóng là chẵn, nên nó chỉ có các hàm côsin. Nó cũng có đối xứng nửa sóng: nửa chu kì sau, nó có cùng hình dạng nhưng lật ngược, $s(t + T/2) = -s(t)$. Vậy nó chỉ có các hoạ âm lẻ, theo @sec:fsr-coefficients. Giá trị trung bình của nó bằng không.

*Các hệ số.* Độ dốc của sóng là $-4A/T$ trên $0 < t < T/2$ và $+4A/T$ trên $-T/2 < t < 0$. Độ dốc này là một sóng vuông có biên độ $4A/T$, lật ngược, với chuỗi @eq:fsr-square-series. Đạo hàm của $a_n\cos n\omega t$ là $-n\omega\,a_n\sin n\omega t$. Cho nó bằng hoạ âm $n$ của độ dốc, $-(4A/T)(4/(n\pi))\sin n\omega t$, với $\omega T = 2\pi$:
$$ a_n = \frac{8A}{n^2\pi^2} \quad (n \text{ odd}) , \qquad s(t) = \frac{8A}{\pi^2}\left(\cos\omega t + \frac{1}{9}\cos 3\omega t + \frac{1}{25}\cos 5\omega t + \dots\right) . $$ {#eq:fsr-triangle-series}

*Kiểm tra.* Tại $t = 0$ mỗi hàm côsin bằng 1, và sóng bằng $A$. Vậy $1 + 1/9 + 1/25 + \dots = \pi^2/8 = 1{,}2337$. Ba số hạng đầu tiên cho 1,1511, đã sai lệch dưới 7 phần trăm. @exr:fsr-triangle-direct tìm $a_n$ trực tiếp từ @eq:fsr-coefficients.
:::

Sóng răng cưa tăng theo một đường thẳng từ $-A$ tới $A$ trong một chu kì rồi nhảy về: $s = 2At/T$ trên $-T/2 < t < T/2$. Nó là lẻ, nên nó chỉ có các hàm sin. Nó không có đối xứng nửa sóng, nên nó có mọi hoạ âm. Tích phân từng phần (@exr:fsr-sawtooth) cho
$$ b_n = (-1)^{n+1}\,\frac{2A}{n\pi} , \qquad s(t) = \frac{2A}{\pi}\left(\sin\omega t - \frac{1}{2}\sin 2\omega t + \frac{1}{3}\sin 3\omega t - \dots\right) . $$ {#eq:fsr-sawtooth-series}
@fig:fsr-three-waves cho thấy ba sóng với các tổng riêng $S_1$ và $S_9$.

::: figure fig:fsr-three-waves {fig=f3-14-three-waves width=1}
Ba sóng (màu xám) với chỉ hoạ âm thứ nhất (nét đứt) và tổng riêng $S_9$ (màu nhấn), trong một chu kì rưỡi. (a) Sóng vuông và (c) sóng răng cưa có bước nhảy, và các tổng giữ lại các gợn sóng và một độ vọt lố tại mỗi bước nhảy. (b) Sóng tam giác có các góc nhưng không có bước nhảy, và $S_9$ cách nó không quá $0{,}04\,A$ ở mọi nơi.
:::

## Góc, bước nhảy và tốc độ hội tụ

Ba chuỗi giảm với các tốc độ khác nhau. Sóng vuông và sóng răng cưa có các hệ số cỡ $1/n$, sóng tam giác cỡ $1/n^2$. Trên một đồ thị log-log, một lũy thừa của $n$ là một đường thẳng, và độ dốc của nó là số mũ. @fig:fsr-decay a cho thấy các độ dốc $-1$ và $-2$. Tốc độ đến từ hình dạng:

- một tín hiệu có một bước nhảy có các hệ số giảm theo $1/n$;
- một tín hiệu không có bước nhảy nhưng có một góc, tức là một bước nhảy của độ dốc, có các hệ số giảm theo $1/n^2$;
- mỗi bậc trơn thêm cho thêm một lũy thừa của $1/n$. Một tín hiệu không có góc trong bất kì đạo hàm nào, như một tổng của vài hàm sin, có các hệ số giảm nhanh hơn mọi lũy thừa.

Lí do là lí do của @ex:fsr-triangle. Đạo hàm của một tín hiệu có các hệ số lớn hơn $n\omega$ lần. Độ dốc của sóng tam giác là một sóng vuông, với $1/n$ của nó, nên sóng tam giác có $1/n^2$.

::: figure fig:fsr-decay {fig=f3-14-decay width=1}
Các chuỗi hội tụ nhanh thế nào, trên các trục log-log. (a) Độ lớn $\sqrt{a_n^2 + b_n^2}$ của các hệ số theo $n$: sóng vuông (xanh lam) và sóng răng cưa (xanh lục) giảm theo $1/n$, sóng tam giác (cam) theo $1/n^2$. (b) Sai số hiệu dụng của $S_N$, tính theo tỉ lệ của giá trị hiệu dụng của sóng, từ @eq:fsr-parseval: nó giảm theo $N^{-1/2}$ với hai sóng có bước nhảy, và theo $N^{-3/2}$ với sóng tam giác.
:::

Sai số của một tổng riêng giảm theo cùng kiểu tốc độ. Lấy sai số hiệu dụng, căn bậc hai của giá trị trung bình của $(s - S_N)^2$ trên một chu kì. @sec:fsr-power tìm nó từ các hệ số mà tổng bỏ ra ngoài. Với sóng vuông nó bằng 20 phần trăm giá trị hiệu dụng của sóng tại $N = 9$ và 6,4 phần trăm tại $N = 99$: một trăm số hạng cho độ chính xác kém. Với sóng tam giác nó bằng 1,3 phần trăm tại $N = 9$ và 0,041 phần trăm tại $N = 99$. Một tín hiệu từ một mạch điện thật không có bước nhảy thật, nhưng một bậc thay đổi nhanh cần nhiều hoạ âm. Các hoạ âm trên dải thông của một bộ khuếch đại bị mất, và bậc thay đổi ra bị tròn đi, với các gợn sóng, như trong @sec:fsr-gibbs.

::: check chk:fsr-three-waves
1. Dùng @eq:fsr-triangle-series để tìm $S_3$ của sóng tam giác tại $t = 0$ với $A = 1$, và sai số của nó.
2. Một tín hiệu có các hệ số $b_n = 1/n^3$. Nó có bước nhảy không? Có góc không?
3. Sóng răng cưa được dời xuống một lượng $A$, để nó tăng từ $-2A$ tới 0. Hệ số nào thay đổi?
:::
