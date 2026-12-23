---
title: Ba sóng
source: content/F3-mathematical-methods-for-physics-i/14-fourier-series/03-fsr-three-waves.md
source_hash: "f1c19b27"
translator: agent
reviewed_by: ""
---

Bật tắt một công tắc theo nhịp đều, điện áp phía sau công tắc là một sóng vuông. Nạp rồi xả một tụ điện bằng dòng điện không đổi, điện áp trên tụ là một sóng tam giác. Ở một số khu vườn có ống tre hứng nước: ống đầy dần rồi lật xuống, trút hết nước trong chốc lát, và mực nước trong ống gần với một sóng răng cưa. Máy phát tín hiệu cũng có sẵn ba sóng này. Trong mục này ta tìm chuỗi của chúng, và xem mỗi chuỗi cần bao nhiêu số hạng để có một bản sao tốt. Câu trả lời phụ thuộc vào các góc và các bước nhảy của sóng.

## Sóng vuông

Chuỗi của sóng vuông là @eq:fsr-square-series. Khi bạn thêm số hạng, các tổng riêng ở @fig:fsr-opening a tiến lại gần sóng, nhưng chậm, vì các hệ số chỉ giảm theo $1/n$. Lấy $t = T/4$: tại đó sóng bằng $A$ và $\sin n\omega t$ bằng $1, -1, 1, \dots$ với $n = 1, 3, 5, \dots$. Từ chuỗi ta được
$$ A = \frac{4A}{\pi}\left(1 - \frac{1}{3} + \frac{1}{5} - \frac{1}{7} + \dots\right) , \qquad \text{nên} \qquad 1 - \frac{1}{3} + \frac{1}{5} - \dots = \frac{\pi}{4} . $$
Tổng này hội tụ, nhưng chậm: lấy 100 số hạng đầu tiên, ta vẫn lệch khỏi $\pi/4$ tới 0,3 phần trăm. Ngay tại bước nhảy, ở $t = 0$, mọi hàm sin đều bằng không, nên tổng của chuỗi bằng 0, đúng giữa $-A$ và $A$. Tại một bước nhảy, chuỗi Fourier hội tụ tới trung bình của hai giá trị ở hai bên.

## Sóng tam giác và sóng răng cưa

::: example ex:fsr-triangle (Vì sao sóng tam giác chỉ có các hoạ âm lẻ)
Sóng tam giác có đỉnh $A$ tại $t = 0$ và giảm theo một đường thẳng tới $-A$ tại $t = T/2$, như ở @fig:fsr-even-odd a. Nó có những hoạ âm nào, với độ lớn bao nhiêu?

*Tính đối xứng.* Sóng là chẵn, nên nó chỉ có các hàm côsin. Nó cũng có đối xứng nửa sóng: sau nửa chu kì, dạng sóng lặp lại nhưng lật ngược, $s(t + T/2) = -s(t)$. Vậy nó chỉ có các hoạ âm lẻ, theo @sec:fsr-coefficients. Giá trị trung bình của nó bằng không.

*Các hệ số.* Độ dốc của sóng là $-4A/T$ trên $0 < t < T/2$ và $+4A/T$ trên $-T/2 < t < 0$. Độ dốc này là một sóng vuông có biên độ $4A/T$, lật ngược, có chuỗi @eq:fsr-square-series. Đạo hàm của $a_n\cos n\omega t$ là $-n\omega\,a_n\sin n\omega t$. Đặt đạo hàm này bằng hoạ âm $n$ của độ dốc, $-(4A/T)(4/(n\pi))\sin n\omega t$, với $\omega T = 2\pi$:
$$ a_n = \frac{8A}{n^2\pi^2} \quad (n \text{ lẻ}) , \qquad s(t) = \frac{8A}{\pi^2}\left(\cos\omega t + \frac{1}{9}\cos 3\omega t + \frac{1}{25}\cos 5\omega t + \dots\right) . $$ {#eq:fsr-triangle-series}

*Kiểm tra.* Tại $t = 0$ mỗi hàm côsin bằng 1, và sóng bằng $A$. Vậy $1 + 1/9 + 1/25 + \dots = \pi^2/8 = 1{,}2337$. Ba số hạng đầu tiên cộng lại được 1,1511, chỉ còn lệch chưa tới 7 phần trăm. @exr:fsr-triangle-direct tìm $a_n$ trực tiếp từ @eq:fsr-coefficients.
:::

Sóng răng cưa tăng theo một đường thẳng từ $-A$ tới $A$ trong một chu kì rồi nhảy về: $s = 2At/T$ trên $-T/2 < t < T/2$. Sóng này là lẻ, nên chỉ có các hàm sin. Nó không có đối xứng nửa sóng, nên có đủ mọi hoạ âm. Lấy tích phân từng phần (@exr:fsr-sawtooth), ta được
$$ b_n = (-1)^{n+1}\,\frac{2A}{n\pi} , \qquad s(t) = \frac{2A}{\pi}\left(\sin\omega t - \frac{1}{2}\sin 2\omega t + \frac{1}{3}\sin 3\omega t - \dots\right) . $$ {#eq:fsr-sawtooth-series}
@fig:fsr-three-waves cho thấy ba sóng với các tổng riêng $S_1$ và $S_9$.

::: figure fig:fsr-three-waves {fig=f3-14-three-waves width=1}
Ba sóng (màu xám), hoạ âm thứ nhất của mỗi sóng (nét đứt) và tổng riêng $S_9$ (màu nhấn), trong một chu kì rưỡi. (a) Sóng vuông và (c) sóng răng cưa có bước nhảy, và các tổng vẫn còn gợn sóng và vọt lố tại mỗi bước nhảy. (b) Sóng tam giác có các góc nhưng không có bước nhảy, và $S_9$ cách nó không quá $0{,}04\,A$ ở mọi nơi.
:::

## Góc, bước nhảy và tốc độ hội tụ

Ba chuỗi giảm với các tốc độ khác nhau. Sóng vuông và sóng răng cưa có các hệ số cỡ $1/n$, sóng tam giác cỡ $1/n^2$. Trên một đồ thị log-log, một lũy thừa của $n$ là một đường thẳng, và độ dốc của đường thẳng là số mũ. @fig:fsr-decay a cho thấy các độ dốc $-1$ và $-2$. Nhìn dạng sóng, bạn biết được tốc độ giảm:

- một tín hiệu có một bước nhảy có các hệ số giảm theo $1/n$;
- một tín hiệu không có bước nhảy nhưng có một góc, tức là một bước nhảy của độ dốc, có các hệ số giảm theo $1/n^2$;
- cứ trơn thêm một bậc, các hệ số lại giảm thêm một lũy thừa của $1/n$. Một tín hiệu mà mọi đạo hàm đều không có góc, như một tổng của vài hàm sin, có các hệ số giảm nhanh hơn mọi lũy thừa.

Bạn đã gặp lí do ở @ex:fsr-triangle. Khi lấy đạo hàm của một tín hiệu, hoạ âm $n$ được nhân thêm $n\omega$. Độ dốc của sóng tam giác là một sóng vuông, có các hệ số giảm theo $1/n$, nên hệ số của chính sóng tam giác giảm theo $1/n^2$.

::: figure fig:fsr-decay {fig=f3-14-decay width=1}
Tốc độ hội tụ của các chuỗi, trên trục log-log. (a) Độ lớn $\sqrt{a_n^2 + b_n^2}$ của các hệ số theo $n$: sóng vuông (xanh lam) và sóng răng cưa (xanh lục) giảm theo $1/n$, sóng tam giác (cam) theo $1/n^2$. (b) Sai số hiệu dụng của $S_N$, so với giá trị hiệu dụng của sóng, từ @eq:fsr-parseval: nó giảm theo $N^{-1/2}$ với hai sóng có bước nhảy, và theo $N^{-3/2}$ với sóng tam giác.
:::

Dạng sóng cũng quyết định sai số của một tổng riêng giảm nhanh hay chậm. Xét sai số hiệu dụng, tức căn bậc hai của giá trị trung bình của $(s - S_N)^2$ trong một chu kì. @sec:fsr-power tính nó từ các hệ số mà tổng bỏ ra ngoài. Với sóng vuông, sai số này bằng 20 phần trăm giá trị hiệu dụng của sóng khi $N = 9$ và 6,4 phần trăm khi $N = 99$: lấy cả trăm số hạng mà độ chính xác vẫn kém. Với sóng tam giác, nó bằng 1,3 phần trăm khi $N = 9$ và 0,041 phần trăm khi $N = 99$. Một mạch điện thật không tạo ra bước nhảy tức thời, nhưng một bậc thay đổi nhanh vẫn cần nhiều hoạ âm. Bộ khuếch đại làm mất các hoạ âm nằm trên dải thông, nên bậc ở đầu ra bớt dốc, thường kèm theo gợn sóng, như ở @sec:fsr-gibbs.

::: check chk:fsr-three-waves
1. Dùng @eq:fsr-triangle-series để tìm $S_3$ của sóng tam giác tại $t = 0$ với $A = 1$, và sai số của nó.
2. Một tín hiệu có các hệ số $b_n = 1/n^3$. Nó có bước nhảy không? Có góc không?
3. Sóng răng cưa được dời xuống một lượng $A$, để nó tăng từ $-2A$ tới 0. Hệ số nào thay đổi?
:::
