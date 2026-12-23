---
title: Trở về thời gian
source: content/F4-mathematical-methods-for-physics-ii/05-laplace/03-lpl-partial-fractions.md
source_hash: "b4f92a0a"
translator: agent
reviewed_by: ""
---

Phần đại số của @sec:lpl-derivatives kết thúc bằng phân thức theo $s$, nhưng ta muốn điện áp theo thời gian. Đáp số hiếm khi đúng là một dòng của bảng. Nó là tỉ số của hai đa thức, $F(s) = P(s)/Q(s)$, với $Q$ có bậc cao hơn $P$. Làm sao đưa nó trở về? Ta tách nó thành các phân thức đơn giản, mỗi phân thức là một dòng của bảng, rồi đọc ngược từng cái.

## Cực đơn

Giả sử $Q$ có các nghiệm phân biệt $p_1$, $p_2$, $\ldots$, $p_n$, là các cực của $F$. Khi đó $F$ là tổng của các phân thức đơn giản, mỗi cực một phân thức, và mỗi phân thức là một hàm mũ theo thời gian:
$$ F(s) = \sum_{k = 1}^{n}\frac{A_k}{s - p_k} , \qquad f(t) = \sum_{k = 1}^{n} A_k\,e^{p_k t} . $$ {#eq:lpl-fractions}
Tìm hệ số $A_k$ thế nào? Nhân $F$ với $s - p_k$ và cho $s$ tiến tới $p_k$. Mọi phân thức khác triệt tiêu ở đó, chỉ còn lại $A_k$:
$$ A_k = \lim_{s \to p_k}(s - p_k)\,F(s) = \frac{P(p_k)}{Q'(p_k)} . $$ {#eq:lpl-cover-up}
Trong thực hành, lấy ngón tay che thừa số $s - p_k$ ở mẫu số và đặt $s = p_k$ vào phần còn lại. Đây là quy tắc che. Chẳng hạn,
$$ \frac{1}{(s + 1)(s + 3)} = \frac{1/2}{s + 1} - \frac{1/2}{s + 3} , $$
vì phép che tại $s = -1$ cho $1/(-1 + 3) = 1/2$, còn tại $s = -3$ cho $1/(-3 + 1) = -1/2$. Tín hiệu là $\tfrac{1}{2}\bigl(e^{-t} - e^{-3t}\bigr)$. Để kiểm tra, nó bắt đầu từ $0$, vì hai phân thức triệt tiêu nhau ở đó.

Quy tắc này có mới không? @eq:lpl-cover-up là thặng dư của $F$ tại $p_k$, theo quy tắc $g/h'$ của Chương 2 đi kèm @eq:ctr-residue. Thật ra cả phép nghịch đảo là tổng các thặng dư. Tích phân nghịch đảo chạy lên theo đường thẳng đứng nằm bên phải mọi cực:
$$ f(t) = \frac{1}{2\pi i}\int_{c - i\infty}^{c + i\infty} F(s)\,e^{st}\,\mathrm{d}s . $$ {#eq:lpl-inverse}
Với $t > 0$, ta khép đường thẳng bằng cung lớn về bên trái, như trong Chương 2. Theo định lí thặng dư, $f(t)$ là tổng các thặng dư của $F(s)\,e^{st}$ tại các cực. Tổng đó chính là @eq:lpl-fractions. Chứng minh @eq:lpl-inverse có trong math3:N4. Ở đây quy tắc che làm phần việc.

## Cực lặp

Nếu một nghiệm của $Q$ lặp lại thì sao? Nghiệm kép tại $s = p$ cần hai phân thức, $A/(s - p)$ và $B/(s - p)^2$. Theo @ex:lpl-t-exp, bảng cho $t\,e^{pt}$ ứng với phân thức thứ hai. Lấy
$$ \frac{1}{s\,(s + 1)^2} = \frac{A}{s} + \frac{B}{s + 1} + \frac{C}{(s + 1)^2} . $$
Phép che cho $A = 1$ tại $s = 0$. Che cả bình phương $(s + 1)^2$ và đặt $s = -1$: ta được $C = 1/(-1) = -1$. Hệ số còn lại là một đạo hàm, như quy tắc @eq:ctr-residue-order cho cực bậc hai. Lấy đạo hàm phần còn lại sau khi che, $1/s$, và đặt $s = -1$: ta được $B = -1/s^2 = -1$. Vậy
$$ \frac{1}{s\,(s + 1)^2} = \frac{1}{s} - \frac{1}{s + 1} - \frac{1}{(s + 1)^2} , \qquad f(t) = 1 - e^{-t} - t\,e^{-t} . $$
Nó bắt đầu từ $0$ với độ dốc bằng không, vì độ dốc là $t\,e^{-t}$.

Cực bậc $m$ cho các số hạng $e^{pt}$, $t\,e^{pt}$, cho tới $t^{m - 1}e^{pt}/(m - 1)!$, theo @eq:lpl-power và @eq:lpl-s-shift. @fig:lpl-repeated vẽ chúng với $p = -1$. Lũy thừa của $t$ làm đỉnh đến muộn hơn nhưng không chặn được sự tắt dần, vì $e^{-t}$ thắng mọi lũy thừa.

::: figure fig:lpl-repeated {fig=f4-05-repeated width=1}
Các mode của cực tại $s = -1$ bậc một, hai và ba: $e^{-t}$ (nét liền), $t\,e^{-t}$ (nét đứt) và $t^2 e^{-t}/2$ (nét chấm). Các đỉnh nằm tại $t = 0$, $1$ và $2$, với độ cao $1$, $1/e = 0{,}368$ và $2/e^2 = 0{,}271$. Cả ba đều tắt dần.
:::

## Cực phức

Phương trình của mạch điện có hệ số thực. Vì thế các nghiệm phức của $Q$ đi thành cặp $p$ và $\bar{p}$, và hệ số của chúng cũng liên hợp, $A$ và $\bar{A}$. Hai hàm mũ cộng lại thành dao động thực:
$$ A\,e^{pt} + \bar{A}\,e^{\bar{p}t} = 2|A|\,e^{\sigma t}\cos(\omega t + \arg A) , \qquad p = \sigma + i\omega . $$ {#eq:lpl-pair}
Có cách thứ hai, thường ngắn hơn. Đưa về bình phương đủ, $(s - \sigma)^2 + \omega^2$, rồi đọc các dòng tắt dần của bảng. Ví dụ sau làm cả hai cách.

::: example ex:lpl-rlc-step (Đáp ứng bậc thang của mạch ở đầu chương)
Mạch của @fig:lpl-opening có $R = \qty{200}{\Omega}$, $L = \qty{100}{mH}$ và $C = \qty{1.0}{\mu F}$, đang đứng yên. Tại $t = 0$, khóa nối nguồn $V_0 = \qty{5.0}{V}$. Tìm điện áp $v_C(t)$ trên tụ, giá trị đỉnh và thời điểm đạt đỉnh.

*Ước lượng.* Như trong @sec:lpl-derivatives, $\alpha = \qty{1000}{s^{-1}}$ và $\omega_\mathrm{d} = \qty{3000}{s^{-1}}$. Điện áp phải kết thúc ở \qty{5}{V}, nên lúc đầu nó thấp hơn mức cuối \qty{5}{V} và dao động quanh mức ấy. Đỉnh đầu tiên đến sau nửa chu kì, tại $\pi/\omega_\mathrm{d} \approx \qty{1}{ms}$. Khi ấy dao động chỉ còn cỡ $e^{-1}$ biên độ ban đầu, nên đỉnh gần $5 + 5/e \approx \qty{6.8}{V}$.

*Lời giải.* Khi bật nguồn, vế phải của @eq:lpl-rlc có thêm $\omega_0^2 V_0$. Tụ bắt đầu rỗng và đứng yên, nên các giá trị ban đầu triệt tiêu, và
$$ V(s) = \frac{V_0\,\omega_0^2}{s\,\bigl(s^2 + 2\alpha s + \omega_0^2\bigr)} . $$
Các cực là $0$ và $-\alpha \pm i\omega_\mathrm{d} = (-1000 \pm 3000i)\,\unit{s^{-1}}$. Phép che tại $s = 0$ cho $V_0\omega_0^2/\omega_0^2 = V_0$. Trừ đi $V_0/s$ và quy đồng phần còn lại. Tử số thành $V_0\bigl[\omega_0^2 - (s^2 + 2\alpha s + \omega_0^2)\bigr]$, và một thừa số $s$ giản ước:
$$ V(s) = \frac{V_0}{s} - V_0\,\frac{(s + \alpha) + \alpha}{(s + \alpha)^2 + \omega_\mathrm{d}^2} . $$ {#eq:lpl-rlc-step}
Bảng cho lại
$$ v_C(t) = V_0\Bigl[1 - e^{-\alpha t}\Bigl(\cos\omega_\mathrm{d}t + \frac{\alpha}{\omega_\mathrm{d}}\sin\omega_\mathrm{d}t\Bigr)\Bigr] , \qquad \frac{\alpha}{\omega_\mathrm{d}} = \frac{1}{3} . $$
Độ dốc của $v_C$ là $V_0\,(\omega_0^2/\omega_\mathrm{d})\,e^{-\alpha t}\sin\omega_\mathrm{d}t$, triệt tiêu lần đầu sau $t = 0$ khi $\omega_\mathrm{d}t = \pi$. Vậy đỉnh đến lúc $t = \pi/\omega_\mathrm{d} = \qty{1.0472}{ms}$, và tại đó $v_C = V_0\bigl(1 + e^{-\pi/3}\bigr) = 5 \times 1{,}35092 = \qty{6.7546}{V}$.

Nếu dùng thặng dư, phép che tại $p = -1000 + 3000i$ cho $A = V_0\omega_0^2/\bigl(p\,(p - \bar{p})\bigr) = (-2{,}5 + 0{,}8333i)\,\unit{V}$. Rồi @eq:lpl-pair cho dao động $\qty{5.2705}{V}\,e^{-\alpha t}\cos(\omega_\mathrm{d}t + 2{,}8198)$, cùng một hàm.

*Kiểm tra.* Tại $t = 0$, $v_C = V_0(1 - 1) = 0$, và độ dốc bằng $0$, đúng với tụ đứng yên sau cuộn cảm. Dao động tính từ thặng dư bắt đầu tại $5{,}2705\cos 2{,}8198 = \qty{-5.0000}{V}$, triệt tiêu mức cuối. Đỉnh \qty{6.75}{V} lúc \qty{1.05}{ms} khớp với ước lượng và với @fig:lpl-opening.
:::

@fig:lpl-fractions cho thấy đáp số là tổng các phân thức. Cực tại $s = 0$ cho mức \qty{5}{V}. Cặp cực cho dao động bắt đầu tại \qty{-5}{V} rồi tắt dần. Tổng của chúng bắt đầu từ không, vượt quá rồi ổn định.

::: figure fig:lpl-fractions {fig=f4-05-fractions width=1}
Đáp ứng bậc thang của @ex:lpl-rlc-step dưới dạng tổng các phân thức. Cực tại $s = 0$ cho mức \qty{5}{V} (nét đứt). Cặp cực tại $-1000 \pm 3000i$ trên giây cho dao động $-5e^{-\alpha t}(\cos\omega_\mathrm{d}t + \tfrac{1}{3}\sin\omega_\mathrm{d}t)$ vôn (nét liền), bắt đầu tại \qty{-5}{V}. Tổng của chúng (màu nhấn) bắt đầu từ không, đạt đỉnh \qty{6.75}{V} và ổn định ở \qty{5}{V}.
:::

## Mỗi cực là một mode

Các phân thức còn nói điều tổng quát hơn. Mỗi cực đơn $p = \sigma + i\omega$ cho số hạng $e^{pt}$ theo thời gian, và vị trí của cực trên mặt phẳng là hình dạng của số hạng. Phần thực $\sigma$ là tốc độ lớn dần, hoặc tắt dần nếu nó âm. Độ cao $\omega$ là tần số góc. @fig:lpl-modes vẽ sáu trường hợp. Cực trên nửa âm của trục thực là sự tắt dần, còn cặp cực bên trái trục ảo là dao động tắt dần. Cặp cực trên trục dao động mãi, còn cực bên phải thì lớn dần.

::: figure fig:lpl-modes {fig=f4-05-modes width=1}
Mỗi cực là một mode. (a) Sáu cực hay cặp cực trong mặt phẳng $s$. Đó là 1 tại $-1$, 2 tại $0$, 3 tại $0{,}3$, 4 tại $-0{,}3 \pm 2i$, 5 tại $\pm 2i$ và 6 tại $0{,}15 \pm 2i$. Mỗi đơn vị trên trục thực được vẽ dài gấp bốn lần trên trục ảo. (b) Mode của mỗi cực, với $t$ từ $0$ đến $10$, mỗi mode co giãn cho vừa ô: $e^{-t}$, $1$, $e^{0{,}3t}$, $e^{-0{,}3t}\cos 2t$, $\cos 2t$ và $e^{0{,}15t}\cos 2t$.
:::

Các thặng dư quyết định độ lớn của mỗi mode, và chúng phụ thuộc vào đầu vào và các giá trị ban đầu. Các cực quyết định hình dạng, và chúng phụ thuộc vào hệ. Về sau, cực xa nhất về bên phải thắng, vì hàm mũ ứng với nó tắt chậm nhất hay lớn nhanh nhất. Trong @ex:lpl-rlc-step, đó là cực tại $s = 0$, tức mức cuối.

::: check chk:lpl-partial-fractions
1. Tìm tín hiệu có biến đổi $1/\bigl((s + 2)(s + 5)\bigr)$.
2. Tìm tín hiệu có biến đổi $3/(s + 4)^2$.
3. Một đáp ứng có các cực tại $-2$, $-1 \pm 5i$ và $-6$. Những cực nào quyết định chuyển động về sau, và chuyển động ấy trông thế nào?
:::
