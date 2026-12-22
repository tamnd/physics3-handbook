---
title: Tín hiệu tuần hoàn
source: content/F3-mathematical-methods-for-physics-i/14-fourier-series/01-fsr-periodic.md
source_hash: "1803a4d6"
translator: agent
reviewed_by: ""
---

Một tín hiệu là tuần hoàn nếu nó lặp lại. Hiệu điện thế của một ổ cắm điện lưới, áp suất của không khí gần một ống sáo và vị trí của một con lắc đều trở về cùng các giá trị sau một khoảng thời gian cố định. Trong mục này chúng ta mô tả một tín hiệu như vậy bằng chu kì của nó, và dựng các tín hiệu tuần hoàn từ các hàm sin có tần số là bội nguyên của một tần số.

## Chu kì và hoạ âm

Một tín hiệu $s(t)$ là tuần hoàn với chu kì $T$ nếu
$$ s(t + T) = s(t) \quad \text{for each } t . $$ {#eq:fsr-periodic}
Khi đó nó cũng lặp lại sau $2T$, $3T$ và cứ thế. Chu kì là khoảng thời gian ngắn nhất như vậy. Tần số là $f = 1/T$, số lần lặp lại trong mỗi giây, tính bằng héc. Tần số góc là $\omega = 2\pi/T = 2\pi f$, tính bằng radian trên giây. Tín hiệu $\sin\omega t$ có chu kì $T$. Tín hiệu $\sin 2\omega t$ lặp lại hai lần trong thời gian $T$, nên nó có chu kì $T/2$, nhưng nó cũng lặp lại sau $T$. Theo cùng cách đó, $\cos n\omega t$ và $\sin n\omega t$ lặp lại sau $T$ với mỗi số nguyên $n$. Đó là các hoạ âm của tần số $f$. Hoạ âm thứ nhất, $n = 1$, là hoạ âm cơ bản, và hoạ âm $n$ có tần số $nf$.

Một tổng của các hoạ âm của $f$ lặp lại sau $T$, vì mỗi số hạng đều lặp lại. @fig:fsr-two-sines a cộng một hàm sin với hoạ âm thứ hai của nó. Tổng có một hình dạng mới, lệch về một bên, nhưng nó lặp lại với chu kì $T$ của hoạ âm cơ bản. Nếu hai tần số không có tỉ số của hai số nguyên, tổng của chúng không bao giờ lặp lại đúng. Nếu tỉ số là $2 : 3$, như trong @fig:fsr-two-sines b, tổng lặp lại sau $2T$. Khi đó hai hàm sin là các hoạ âm 2 và 3 của tần số $f/2$.

::: figure fig:fsr-two-sines {fig=f3-14-two-sines width=1}
Tổng của hai hàm sin (màu xám), vẽ bằng màu nhấn. (a) $\sin\omega t + 0{,}5\cos 2\omega t$, một hoạ âm cơ bản và hoạ âm thứ hai của nó: tổng lặp lại sau mỗi chu kì $T$. (b) $\sin\omega t + \sin 1{,}5\,\omega t$: các tần số có tỉ số $2 : 3$, và tổng chỉ lặp lại sau $2T$.
:::

## Một tổng của các hoạ âm

Mỗi hoạ âm có một độ lớn và một pha. Chúng ta có thể viết nó dưới dạng một hàm côsin và một hàm sin với hai hệ số, hoặc dưới dạng một hàm côsin với biên độ và pha riêng của nó:
$$ a_n\cos n\omega t + b_n\sin n\omega t = A_n\cos(n\omega t - \varphi_n) , \qquad A_n = \sqrt{a_n^2 + b_n^2} , \qquad \tan\varphi_n = \frac{b_n}{a_n} . $$ {#eq:fsr-amplitude-phase}
Hai dạng là như nhau theo công thức của $\cos(a - b)$, @eq:vec-addition-formulas. Độ lớn $A_n$ là **biên độ hoạ âm** của hoạ âm $n$, và $\varphi_n$ là pha của nó. Pha chỉ dời hoạ âm theo thời gian. Biên độ cho biết tín hiệu có bao nhiêu hoạ âm đó.

Một tổng của mọi hoạ âm của $f$, cùng với một hằng số, là một chuỗi Fourier:
$$ s(t) = \frac{a_0}{2} + \sum_{n=1}^{\infty} \left( a_n\cos n\omega t + b_n\sin n\omega t \right) . $$ {#eq:fsr-series}
Các số $a_n$ và $b_n$ là các hệ số Fourier (math3:N8). Chúng ta viết hằng số là $a_0/2$, để một công thức cho mọi $a_n$ trong @sec:fsr-coefficients. Tổng của các số hạng tới hoạ âm $N$ là tổng riêng $S_N(t)$. Năm 1807 Fourier khẳng định rằng mỗi tín hiệu tuần hoàn là một tổng như vậy [@fourier1822]. Khẳng định này cần thận trọng tại các bước nhảy, như @sec:fsr-gibbs cho thấy, nhưng nó đúng với mỗi tín hiệu mà bạn đo được.

Đồ thị của $A_n$ theo $n$, hoặc theo tần số $nf$, là phổ vạch của tín hiệu. Nó có một vạch tại mỗi hoạ âm, như trong @fig:fsr-opening b. Phổ giữ các biên độ và bỏ các pha.

## Âm thanh của một nốt nhạc

Một nốt của một nhạc cụ là một sóng áp suất tuần hoàn trong không khí. Hoạ âm cơ bản của nó đặt độ cao mà bạn nghe thấy. Các hoạ âm của nó đặt màu sắc của âm thanh, tức là âm sắc (M2, Chương 8), cho phép phân biệt một cây đàn ghita với một ống sáo ở cùng độ cao. @fig:fsr-timbre cho thấy hai mô hình của nốt La ở \qty{220}{Hz}. Trong mô hình đàn ghita, dây được gảy tại một phần năm chiều dài của nó. Một cú gảy tại điểm đó không cho chuyển động nào theo hình dạng của hoạ âm 5, vốn có một nút ở đó, và không cho chuyển động nào theo hoạ âm 10 [@fletcher1998]. Âm thanh của nó có nhiều hoạ âm, và dạng sóng của nó có các đỉnh nhọn. Mô hình ống sáo gần như chỉ có hoạ âm cơ bản, và dạng sóng của nó gần với một hàm sin. Hai nốt có cùng chu kì, nhưng có phổ khác nhau.

::: figure fig:fsr-timbre {fig=f3-14-timbre width=1}
Hai nốt có cùng hoạ âm cơ bản, \qty{220}{Hz}, trong hai mô hình đơn giản. (a) Một mô hình đàn ghita: một sợi dây được gảy tại một phần năm chiều dài của nó, trong hai chu kì. (b) Các hoạ âm của nó: các biên độ hoạ âm $\lvert\sin(n\pi/5)\rvert/n$, chia cho biên độ thứ nhất, không có vạch tại 5 và 10 lần \qty{220}{Hz}. (c) Một mô hình ống sáo, với các biên độ hoạ âm 1; 0,3 và 0,1. (d) Các hoạ âm của nó.
:::

::: example ex:fsr-note (Các hoạ âm của một nốt nhạc)
Một cây đàn ghita chơi nốt La ở \qty{220}{Hz}. Tìm chu kì và tần số góc của nó. Tai bạn nghe được tới khoảng \qty{16}{kHz}. Bạn có thể nghe được bao nhiêu hoạ âm của nốt này?

*Chu kì.* $T = 1/f = 1/(\qty{220}{Hz}) = \qty{4.545}{ms}$, và $\omega = 2\pi f = \qty{1382}{rad/s}$.

*Các hoạ âm.* Hoạ âm $n$ có tần số $n \times \qty{220}{Hz}$. Hoạ âm cao nhất dưới \qty{16}{kHz} có $n = 72$, ở \qty{15.84}{kHz}. Vậy bạn có thể nghe tới 72 hoạ âm, nếu dây tạo ra chúng. Một sợi dây được gảy tại một phần năm chiều dài của nó không tạo ra các hoạ âm $5, 10, 15, \dots$, nên có 58 trong số 72 hoạ âm.

*Kiểm tra.* Hoạ âm 72 có chu kì $T/72 = \qty{63}{µs}$. Một bản ghi với tốc độ lấy mẫu \qty{48}{kHz} chỉ lấy 3 mẫu trong thời gian đó. Một bản ghi với tốc độ thấp hơn không thể giữ hoạ âm này.
:::

::: check chk:fsr-periodic
1. Một tín hiệu có chu kì \qty{2.5}{ms}. Tìm tần số cơ bản của nó và tần số của hoạ âm thứ ba của nó.
2. $\sin\omega t + \sin 3\omega t$ có tuần hoàn không? Còn $\sin\omega t + \sin\pi\omega t$ thì sao?
3. Viết $3\cos\omega t + 4\sin\omega t$ dưới dạng $A_1\cos(\omega t - \varphi_1)$.
:::
