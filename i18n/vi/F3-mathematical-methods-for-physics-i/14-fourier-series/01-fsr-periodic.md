---
title: Tín hiệu tuần hoàn
source: content/F3-mathematical-methods-for-physics-i/14-fourier-series/01-fsr-periodic.md
source_hash: "b1c7576f"
translator: agent
reviewed_by: ""
---

Hãy thổi sáo và giữ một nốt thật đều. Áp suất không khí gần ống sáo tăng rồi giảm theo cùng một kiểu, hàng trăm lần trong mỗi giây. Điện áp ở ổ cắm điện hay vị trí của một con lắc cũng trở về các giá trị cũ sau một khoảng thời gian cố định. Một tín hiệu như vậy gọi là tuần hoàn, và chỉ cần biết một chu kì là biết toàn bộ phần còn lại. Trong mục này ta ghép các tín hiệu tuần hoàn từ những hàm sin. Không phải hàm sin nào cũng dùng được: trong một chu kì của tín hiệu, hàm sin phải lặp lại một số nguyên lần.

## Chu kì và hoạ âm

Một tín hiệu $s(t)$ là tuần hoàn với chu kì $T$ nếu
$$ s(t + T) = s(t) \quad \text{với mỗi } t . $$ {#eq:fsr-periodic}
Khi đó nó cũng lặp lại sau $2T$, $3T$, v.v.; chu kì là khoảng thời gian ngắn nhất trong số đó. Tần số $f = 1/T$ là số lần lặp lại trong mỗi giây, tính bằng héc. Tần số góc là $\omega = 2\pi/T = 2\pi f$, tính bằng radian trên giây. Tín hiệu $\sin\omega t$ có chu kì $T$. Tín hiệu $\sin 2\omega t$ lặp lại hai lần trong thời gian $T$, nên có chu kì $T/2$, nhưng nó cũng lặp lại sau $T$. Tương tự, $\cos n\omega t$ và $\sin n\omega t$ lặp lại sau $T$ với mỗi số nguyên $n$. Đó là các hoạ âm của tần số $f$. Hoạ âm thứ nhất, $n = 1$, là hoạ âm cơ bản, và hoạ âm $n$ có tần số $nf$.

Một tổng của các hoạ âm của $f$ lặp lại sau $T$, vì mỗi số hạng đều lặp lại. @fig:fsr-two-sines a cộng một hàm sin với hoạ âm thứ hai của nó. Tổng có một dạng mới, lệch về một bên, nhưng vẫn lặp lại với chu kì $T$ của hoạ âm cơ bản. Nếu tỉ số của hai tần số không phải là tỉ số của hai số nguyên, tổng của chúng không bao giờ lặp lại một cách chính xác. Nếu tỉ số là $2 : 3$, như trong @fig:fsr-two-sines b, tổng lặp lại sau $2T$. Khi đó hai hàm sin là các hoạ âm 2 và 3 của tần số $f/2$.

::: figure fig:fsr-two-sines {fig=f3-14-two-sines width=1}
Tổng của hai hàm sin (màu xám), vẽ bằng màu nhấn. (a) $\sin\omega t + 0{,}5\cos 2\omega t$, một hoạ âm cơ bản và hoạ âm thứ hai của nó: tổng lặp lại sau mỗi chu kì $T$. (b) $\sin\omega t + \sin 1{,}5\,\omega t$: các tần số có tỉ số $2 : 3$, và tổng chỉ lặp lại sau $2T$.
:::

## Một tổng của các hoạ âm

Mỗi hoạ âm có một độ lớn và một pha. Ta có thể viết nó thành một hàm côsin và một hàm sin với hai hệ số, hoặc thành một hàm côsin duy nhất có biên độ và pha:
$$ a_n\cos n\omega t + b_n\sin n\omega t = A_n\cos(n\omega t - \varphi_n) , \qquad A_n = \sqrt{a_n^2 + b_n^2} , \qquad \tan\varphi_n = \frac{b_n}{a_n} . $$ {#eq:fsr-amplitude-phase}
Công thức của $\cos(a - b)$, @eq:vec-addition-formulas, đưa dạng này về dạng kia. Độ lớn $A_n$ là **biên độ hoạ âm** của hoạ âm $n$, và $\varphi_n$ là pha. Pha chỉ dời hoạ âm theo thời gian. Biên độ cho biết hoạ âm đó góp vào tín hiệu nhiều hay ít.

Tổng của mọi hoạ âm của $f$, cộng thêm một hằng số, là một chuỗi Fourier:
$$ s(t) = \frac{a_0}{2} + \sum_{n=1}^{\infty} \left( a_n\cos n\omega t + b_n\sin n\omega t \right) . $$ {#eq:fsr-series}
Các số $a_n$ và $b_n$ là các hệ số Fourier (math3:N8). Ta viết hằng số là $a_0/2$ để một công thức trong @sec:fsr-coefficients dùng được cho mọi $a_n$. Tổng của các số hạng tới hoạ âm $N$ là tổng riêng $S_N(t)$. Năm 1807 Fourier khẳng định rằng mọi tín hiệu tuần hoàn đều là một tổng như vậy [@fourier1822]. Tại các bước nhảy cần thận trọng với khẳng định này, như @sec:fsr-gibbs cho thấy, nhưng nó đúng với mọi tín hiệu tuần hoàn mà bạn đo được.

Đồ thị của $A_n$ theo $n$, hoặc theo tần số $nf$, là phổ vạch của tín hiệu. Mỗi hoạ âm ứng với một vạch, như ở @fig:fsr-opening b. Phổ giữ lại các biên độ và bỏ đi các pha.

## Âm thanh của một nốt nhạc

Một nốt nhạc là một sóng áp suất tuần hoàn trong không khí. Hoạ âm cơ bản quyết định độ cao mà bạn nghe thấy. Các hoạ âm còn lại tạo nên âm sắc (M2, Chương 8), nhờ đó bạn phân biệt được tiếng đàn guitar với tiếng sáo ở cùng độ cao. @fig:fsr-timbre cho thấy hai mô hình của nốt La ở \qty{220}{Hz}. Trong mô hình đàn guitar, dây được gảy tại điểm cách một đầu dây một phần năm chiều dài. Hoạ âm 5 có một nút tại đó, nên khi gảy ở đó hoạ âm này không vang lên, và hoạ âm 10 cũng vậy [@fletcher1998]. Âm thu được vẫn có nhiều hoạ âm, và dạng sóng có các đỉnh nhọn. Mô hình sáo gần như chỉ có hoạ âm cơ bản, và dạng sóng gần với một hàm sin. Hai nốt có cùng chu kì nhưng có phổ khác nhau.

::: figure fig:fsr-timbre {fig=f3-14-timbre width=1}
Hai nốt có cùng hoạ âm cơ bản, \qty{220}{Hz}, trong hai mô hình đơn giản. (a) Mô hình đàn guitar: một sợi dây được gảy tại một phần năm chiều dài, trong hai chu kì. (b) Các hoạ âm của mô hình này: biên độ hoạ âm $\lvert\sin(n\pi/5)\rvert/n$, chia cho biên độ thứ nhất, không có vạch tại 5 và 10 lần \qty{220}{Hz}. (c) Mô hình sáo, với các biên độ hoạ âm 1; 0,3 và 0,1. (d) Các hoạ âm của mô hình sáo.
:::

::: example ex:fsr-note (Các hoạ âm của một nốt nhạc)
Một cây đàn guitar chơi nốt La ở \qty{220}{Hz}. Tìm chu kì và tần số góc của nốt này. Tai bạn nghe được tới khoảng \qty{16}{kHz}. Bạn có thể nghe được bao nhiêu hoạ âm của nốt này?

*Chu kì.* $T = 1/f = 1/(\qty{220}{Hz}) = \qty{4.545}{ms}$, và $\omega = 2\pi f = \qty{1382}{rad/s}$.

*Các hoạ âm.* Hoạ âm $n$ có tần số $n \times \qty{220}{Hz}$. Hoạ âm cao nhất dưới \qty{16}{kHz} có $n = 72$, ở \qty{15.84}{kHz}. Vậy bạn có thể nghe được tới 72 hoạ âm, nếu dây tạo ra chúng. Một sợi dây được gảy tại một phần năm chiều dài không tạo ra các hoạ âm $5, 10, 15, \dots$, nên chỉ có 58 trong số 72 hoạ âm.

*Kiểm tra.* Hoạ âm 72 có chu kì $T/72 = \qty{63}{µs}$. Một bản ghi với tốc độ lấy mẫu \qty{48}{kHz} chỉ lấy 3 mẫu trong thời gian đó. Muốn giữ được một hoạ âm, bản ghi cần hơn hai mẫu trong mỗi chu kì, nên bản ghi với tốc độ bằng một nửa như thế không giữ được hoạ âm này.
:::

::: check chk:fsr-periodic
1. Một tín hiệu có chu kì \qty{2.5}{ms}. Tìm tần số cơ bản và tần số của hoạ âm thứ ba.
2. $\sin\omega t + \sin 3\omega t$ có tuần hoàn không? Còn $\sin\omega t + \sin\pi\omega t$ thì sao?
3. Viết $3\cos\omega t + 4\sin\omega t$ dưới dạng $A_1\cos(\omega t - \varphi_1)$.
:::
