---
title: Một chuỗi bị cắt chính xác đến đâu?
source: content/F3-mathematical-methods-for-physics-i/02-series/04-ser-error.md
source_hash: "b19b7df9"
translator: agent
reviewed_by: ""
---

Một chuỗi cắt sau vài số hạng là một phép gần đúng, và một phép gần đúng chỉ có ích khi bạn biết sai số của nó. Đến đây chương đã dùng một quy tắc kinh nghiệm: số hạng đầu tiên bị bỏ đi có độ lớn cỡ sai số. Mục này làm cho quy tắc đó chính xác, cho biết khi nào nó đúng, và áp dụng nó cho quy tắc góc nhỏ $\sin\theta \approx \theta$.

## Phần dư

Cắt chuỗi Taylor của @eq:ser-taylor tại 0 sau số hạng bậc $n$. Phần còn lại là phần dư $R_n(x)$:
$$ f(x) = f(0) + f'(0)\,x + \dots + \frac{f^{(n)}(0)}{n!}\,x^n + R_n(x) . $$
Định lí Taylor với phần dư dạng Lagrange nói rằng, với một hàm có $n + 1$ đạo hàm,
$$ R_n(x) = \frac{f^{(n+1)}(\xi)}{(n + 1)!}\,x^{n+1} $$ {#eq:ser-remainder}
với một số $\xi$ nào đó nằm giữa 0 và $x$. Phần dư có dạng của số hạng tiếp theo của chuỗi, nhưng với đạo hàm lấy tại một điểm $\xi$ chưa biết thay vì tại 0. Với $n = 0$ đây là định lí giá trị trung bình: $f(x) - f(0) = f'(\xi)\,x$. Math 3.0 chứng minh cả hai, trong math3:N1, các Chương 8 và 9.

Bạn không biết $\xi$, nhưng bạn thường biết đạo hàm có thể lớn đến đâu. Nếu $\lvert f^{(n+1)} \rvert \le M$ giữa 0 và $x$, thì
$$ \lvert R_n(x) \rvert \le \frac{M\,\lvert x \rvert^{n+1}}{(n + 1)!} . $$ {#eq:ser-remainder-bound}
Đây là một cận, không phải một ước lượng: sai số không bao giờ lớn hơn.

## Sai số của quy tắc góc nhỏ

Với $\sin\theta$, đa thức Taylor bậc 1 là $\theta$. Số hạng bậc 2 bằng không, nên $\theta$ cũng là đa thức bậc 2, và phần dư là $R_2$. Đạo hàm bậc ba của $\sin$ là $-\cos$, nằm giữa $-1$ và 1, nên $M = 1$ và
$$ \lvert \sin\theta - \theta \rvert \le \frac{\lvert \theta \rvert^3}{6} . $$ {#eq:ser-sin-bound}
Cận này đúng với mọi góc, nhỏ hay lớn. Với $\theta > 0$, phần dư $-\cos(\xi)\,\theta^3/6$ âm chừng nào $\xi < \pi/2$, nên $\sin\theta < \theta$: đường thẳng nằm trên đường sin. @fig:ser-sin-error cho thấy sai số và cận của nó. Với $\theta = 0{,}5$, sai số là $0{,}0206$ và cận là $0{,}0208$: với các góc nhỏ, cận gần bằng chính sai số.

::: figure fig:ser-sin-error {fig=f3-02-sin-error width=0.85}
Sai số $\theta - \sin\theta$ của quy tắc góc nhỏ (nét liền) theo $\theta$ từ 0 đến 1,5 rad, cùng với cận $\theta^3/6$ của @eq:ser-sin-bound (nét đứt). Với các góc nhỏ, hai đường cong trùng nhau; ở các góc lớn hơn, sai số thực nằm dưới cận. Góc $14^\circ$ của @ex:ser-one-percent được đánh dấu (màu nhấn).
:::

Trong vật lí, bạn quan tâm đến sai số tương đối, tức sai số chia cho giá trị. Với một góc nhỏ, $(\theta - \sin\theta)/\sin\theta \approx (\theta^3/6)/\theta = \theta^2/6$. Sai số tương đối tăng như bình phương của góc.

::: example ex:ser-one-percent (Góc lớn đến đâu thì còn là nhỏ?)
Với những góc nào thì $\sin\theta \approx \theta$ đúng đến 1 phần trăm?

*Bậc dẫn đầu.* Sai số tương đối vào khoảng $\theta^2/6$. Đặt $\theta^2/6 = 0{,}01$: $\theta = \sqrt{0{,}06} = 0{,}245$ rad, tức là $14{,}0^\circ$.

*Kiểm tra bằng các giá trị chính xác.* Tại $\theta = 14^\circ = 0{,}24435$ rad, $\sin\theta = 0{,}24192$, và sai số tương đối là $(0{,}24435 - 0{,}24192)/0{,}24192 = 1{,}0$ phần trăm. Giới hạn chính xác, từ một lời giải số, là $13{,}99^\circ$. Bảng cho sai số tương đối ở một vài góc:

| $\theta$ | $\theta$ (rad) | $\sin\theta$ | sai số tương đối | $\theta^2/6$ |
| --- | --- | --- | --- | --- |
| $5^\circ$ | 0,0873 | 0,0872 | 0,13 % | 0,13 % |
| $10^\circ$ | 0,1745 | 0,1736 | 0,51 % | 0,51 % |
| $14^\circ$ | 0,2443 | 0,2419 | 1,00 % | 1,00 % |
| $20^\circ$ | 0,3491 | 0,3420 | 2,06 % | 2,03 % |
| $30^\circ$ | 0,5236 | 0,5000 | 4,72 % | 4,57 % |

*Đáp số.* Đến khoảng $14^\circ$, quy tắc góc nhỏ đúng đến 1 phần trăm, và đến khoảng $4{,}4^\circ$ thì đúng đến 0,1 phần trăm. "Nhỏ" phụ thuộc vào độ chính xác bạn cần.
:::

## Số hạng đầu tiên bị bỏ đi

Quy tắc kinh nghiệm nói rằng sai số cỡ số hạng đầu tiên bị bỏ đi. @eq:ser-remainder cho thấy vì sao. Phần dư có dạng của số hạng đó, với đạo hàm tại $\xi$ thay vì tại 0. Khi $x$ nhỏ, $\xi$ gần 0 và hai đạo hàm gần nhau, nên phần dư gần với số hạng tiếp theo. Với $\sin\theta \approx \theta$, số hạng đầu tiên bị bỏ đi là $-\theta^3/6$, và tại $\theta = 0{,}5$ nó bằng $-0{,}0208$, so với sai số thực $-0{,}0206$.

Quy tắc thất bại khi số hạng tiếp theo tình cờ bằng không hoặc nhỏ, như số hạng $\theta^2$ của hàm sin. Khi đó sai số là số hạng tiếp theo khác không. Nó cũng thất bại khi các số hạng không giảm nhanh, như với $e^3$ trong @sec:ser-taylor. Khi đó nhiều số hạng có cùng độ lớn, và số hạng đầu tiên trong chúng cho biết rất ít.

Mỗi bậc của chuỗi thêm một lũy thừa của tham số nhỏ vào sai số. @fig:ser-error-orders vẽ sai số của các đa thức Taylor bậc 1, 3 và 5 của hàm sin trên các trục lôgarit. Mỗi sai số là một đường thẳng có hệ số góc $n + 2$: sai số bậc $n$ giảm như $\theta^{n+2}$, ở đây như $\theta^3$, $\theta^5$ và $\theta^7$. Giảm góc đi một nửa, và sai số của quy tắc bậc 1 giảm 8 lần, còn sai số của đa thức bậc 5 giảm 128 lần. Hệ số góc đó trên một đồ thị lôgarit là một phép thử cho một chương trình hay một phép suy dẫn: nếu nó sai, có một số hạng sai.

::: figure fig:ser-error-orders {fig=f3-02-error-orders width=0.85}
Sai số của các đa thức Taylor bậc 1, 3 và 5 của $\sin\theta$ theo $\theta$ từ 0,01 đến 1 rad, trên các trục lôgarit. Các sai số là những đường thẳng có hệ số góc 3, 5 và 7. Tại $\theta = 0{,}1$ chúng bằng $1{,}7 \times 10^{-4}$, $8{,}3 \times 10^{-8}$ và $2{,}0 \times 10^{-11}$.
:::

## Chuỗi đan dấu

Các chuỗi của $\sin$, $\cos$ và $\ln(1 + x)$ với $x > 0$ đan dấu: các số hạng của chúng đổi dấu từ số hạng này sang số hạng sau. Với một chuỗi như vậy có một cận đơn giản hơn. Nếu các số hạng đan dấu và giảm dần về không, các tổng riêng bước qua giá trị thực rồi bước lại, mỗi bước ngắn hơn bước trước (@fig:ser-alternating). Tổng nằm giữa hai tổng riêng liên tiếp bất kì. Vì vậy sai số của một tổng riêng nhỏ hơn số hạng đầu tiên bị bỏ đi, và cùng dấu với nó.

::: figure fig:ser-alternating {fig=f3-02-alternating width=0.85}
Các tổng riêng của chuỗi của $\ln(1 + x)$ tại $x = 0{,}5$ theo số số hạng, từ 1 đến 10. Các tổng bước lên trên và xuống dưới giá trị $\ln 1{,}5 = 0{,}405465$ (đường màu nhấn), và mỗi bước ngắn hơn bước trước, nên sai số nhỏ hơn số hạng tiếp theo.
:::

Với $\cos 0{,}5$, chuỗi cho $1 - 0{,}125 = 0{,}875$, và số hạng đầu tiên bị bỏ đi là $+0{,}5^4/24 = +0{,}0026$. Vậy $\cos 0{,}5$ nằm giữa $0{,}875$ và $0{,}8776$. Nó bằng $0{,}87758$. Với $\ln 1{,}5$, chuỗi $0{,}5 - 0{,}125 + 0{,}0417 - \dots$ cần 15 số hạng thì số hạng tiếp theo, $0{,}5^{16}/16 = 9{,}5 \times 10^{-7}$, mới xuống dưới $10^{-6}$, và cận cho bạn biết điều đó trước khi bạn tính.

Một chuỗi có các số hạng cùng dấu không có sự bảo đảm như vậy. Số hạng đầu tiên bị bỏ đi của $e^x$ nhỏ hơn sai số, vì tất cả các số hạng sau cộng thêm vào nó. Khi đó hãy chặn phần còn lại bằng một cấp số nhân. Với $e^{0{,}1}$, các số hạng sau $0{,}1^3/6$ mỗi số hạng nhỏ hơn một phần mười số hạng trước nó, nên tổng của chúng nhỏ hơn $\tfrac{10}{9}$ lần số hạng đầu tiên trong chúng. @exr:ser-ln-terms dùng điều này cho $\ln 2$.

::: check chk:ser-error
1. Chặn sai số của $\cos\theta \approx 1 - \theta^2/2$ bằng @eq:ser-remainder-bound. Với những góc nào thì sai số nhỏ hơn $10^{-4}$?
2. Chuỗi của $e^{-1}$ đan dấu. Bạn cần bao nhiêu số hạng để có ba chữ số sau dấu phẩy? Cho câu trả lời cùng với cận của nó.
3. Dùng số hạng đầu tiên bị bỏ đi để ước lượng sai số của $\sqrt{1{,}1} \approx 1{,}05$. Sau đó tính sai số bằng một máy tính.
:::
