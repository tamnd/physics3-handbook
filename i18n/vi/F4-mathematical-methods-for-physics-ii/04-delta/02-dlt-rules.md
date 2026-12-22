---
title: Các quy tắc của hàm delta
source: content/F4-mathematical-methods-for-physics-ii/04-delta/02-dlt-rules.md
source_hash: "28219142"
translator: agent
reviewed_by: ""
---

Tính toán với hàm delta thế nào khi nó nằm trong các hàm khác, khi đối số của nó bị giãn hay bị uốn, hay khi nó ở trong ba chiều? Mỗi cách dùng như thế có một quy tắc, và mọi quy tắc đều suy ra từ một ý. Thay hàm delta bằng xung hẹp có diện tích $1$, làm phép tính vi tích phân thông thường, rồi cho bề rộng co lại. Mục này tìm các quy tắc mà phần còn lại của chương cần.

## Giãn đối số

$\delta(2x)$ là gì? Xung $\delta_\varepsilon(2x)$ là xung $\delta_\varepsilon(x)$ bị ép còn nửa bề rộng với cùng độ cao, nên có diện tích $1/2$. Ở giới hạn $\delta(2x) = \tfrac{1}{2}\delta(x)$, và với mọi hằng số $a \ne 0$
$$ \delta(ax) = \frac{\delta(x)}{|a|} . $$ {#eq:dlt-scale}
Chứng minh là một phép đổi biến. Với $u = ax$ và $a > 0$, $\int f(x)\,\delta(ax)\,\mathrm{d}x = \int f(u/a)\,\delta(u)\,\mathrm{d}u/a = f(0)/a$. Với $a < 0$ hai cận đổi chỗ, biến $1/a$ thành $1/|a|$. Vậy hàm delta là hàm chẵn, $\delta(-x) = \delta(x)$.

Quy tắc này quan trọng với đơn vị. Cú hích tại $t = 0$ là $J\,\delta(t)$. Đo bằng mili giây thì $t = \qty{1}{ms} \times \tau$ với $\tau$ là số thuần túy, và $\delta(t) = \delta(\tau)/\qty{1}{ms}$. Hàm delta theo thời gian nhận thêm nghịch đảo của đơn vị thời gian, như @sec:dlt-impulse đã thấy.

## Hàm delta của một hàm

Hàm delta của một hàm, $\delta(g(x))$, áp đặt điều kiện $g(x) = 0$ bên trong tích phân, chẳng hạn năng lượng cố định hay thời điểm tới cố định. Nó bằng không trừ ở nơi $g = 0$. Gần không điểm đơn $x_i$, $g(x) \approx g'(x_i)(x - x_i)$, và @eq:dlt-scale cho hàm delta tại $x_i$ với trọng số $1/|g'(x_i)|$. Cộng các không điểm lại,
$$ \delta(g(x)) = \sum_i \frac{\delta(x - x_i)}{|g'(x_i)|} , $$ {#eq:dlt-composite}
trong đó tổng chạy qua các không điểm đơn của $g$. Không điểm mà tại đó $g'$ cũng bằng không, như với $g = x^2$, không cho trọng số hữu hạn, và quy tắc không áp dụng được.

::: example ex:dlt-square (Hàm delta của $x^2 - a^2$)
Chứng tỏ $\int f(x)\,\delta(x^2 - a^2)\,\mathrm{d}x = [f(a) + f(-a)]/2|a|$ với $a \ne 0$, rồi tính nó với $f(x) = e^{-x/4}$ và $a = 2$.

*Ước lượng.* Hàm delta nằm tại hai không điểm $x = \pm 2$. Ở đó độ dốc của $x^2 - 4$ là $\pm 4$, nên mỗi không điểm mang trọng số $1/4$. Các giá trị $f(\pm 2) = e^{\mp 1/2}$ gần $0{,}6$ và $1{,}6$, nên tích phân sẽ gần $(0{,}6 + 1{,}6)/4 \approx 0{,}55$.

*Lời giải.* Hàm $g(x) = x^2 - a^2$ có các không điểm $x = a$ và $x = -a$, với $g'(\pm a) = \pm 2a$. Theo @eq:dlt-composite, $\delta(x^2 - a^2) = [\delta(x - a) + \delta(x + a)]/2|a|$. Quy tắc chọn lọc @eq:dlt-sift cho $[f(a) + f(-a)]/2|a|$. Với $f = e^{-x/4}$ và $a = 2$, kết quả là $(e^{-1/2} + e^{1/2})/4 = \cosh(1/2)/2 = 0{,}563813$.

*Kiểm tra.* Thay hàm delta bằng xung Gauss $\delta_\varepsilon$ của @eq:dlt-families với bề rộng $\varepsilon$ theo biến $g$. Tích phân số cho $0{,}566734$ với $\varepsilon = 0{,}5$, $0{,}564266$ với $\varepsilon = 0{,}2$ và $0{,}563841$ với $\varepsilon = 0{,}05$, tiến về giá trị đúng (@fig:dlt-delta-of-g).
:::

::: figure fig:dlt-delta-of-g {fig=f4-04-delta-of-g width=1}
Hàm delta của một hàm. (a) Hàm $g(x) = x^2 - 4$ (màu mực), với các không điểm tại $\pm 2$ và độ dốc $\pm 4$ tại đó (các tiếp tuyến nét đứt). (b) Xung $\delta_\varepsilon(g(x))$ với $\varepsilon = 0{,}5$ (màu nhấn): hai bướu tại $x = \pm 2$, mỗi bướu có diện tích $0{,}2515$, gần trọng số $1/|g'| = 1/4$ của @eq:dlt-composite.
:::

## Hàm bậc thang và đạo hàm của nó

Hàm bậc thang đơn vị, hay hàm Heaviside, là
$$ \Theta(x) = \begin{cases} 0 , & x < 0 , \\ 1 , & x > 0 . \end{cases} $$ {#eq:dlt-step}
Nó bật điện áp, khởi động đồng hồ, và đánh dấu mép của bản tích điện. Giá trị tại $x = 0$ không quan trọng trong tích phân. Tại chỗ nhảy có đạo hàm không? Theo nghĩa thông thường thì không, nhưng tích phân của hàm delta cho hàm bậc thang:
$$ \int_{-\infty}^{x}\delta(u)\,\mathrm{d}u = \Theta(x) , \qquad \Theta'(x) = \delta(x) . $$ {#eq:dlt-step-derivative}
Các xung hẹp cho thấy điều đó. Diện tích tích lũy của xung Gauss $\delta_\varepsilon$ là bậc thang trơn tăng từ $0$ đến $1$ trên bề rộng $\varepsilon$. Độ dốc của nó chính là $\delta_\varepsilon$ (@fig:dlt-step). Khi $\varepsilon$ co lại, bậc thang trơn tiến về $\Theta$ và độ dốc của nó tiến về $\delta$.

::: figure fig:dlt-step {fig=f4-04-step width=1}
Hàm bậc thang và đạo hàm của nó. (a) Các bậc thang trơn, tức diện tích tích lũy của xung Gauss $\delta_\varepsilon$, với $\varepsilon = 0{,}4$, $0{,}15$ và $0{,}05$, cùng hàm bậc thang $\Theta$ (màu mực). (b) Độ dốc của chúng, chính là các xung $\delta_\varepsilon$, có các đỉnh $0{,}997$, $2{,}660$ và $7{,}979$. Mỗi xung có diện tích $1$, bằng độ cao của bước nhảy.
:::

Vậy hàm có bước nhảy thì đạo hàm của nó chứa hàm delta, với trọng số là độ lớn của bước nhảy. Vật khối lượng $m$ đang đứng yên nhận cú hích $J$ tại $t_0$ có tốc độ $v(t) = (J/m)\,\Theta(t - t_0)$. Gia tốc khi đó là $(J/m)\,\delta(t - t_0)$, và định luật Newton $m\dot{v} = J\,\delta(t - t_0)$ lại chính là @eq:dlt-kick. Dòng điện $I$ trong cuộn cảm bị ngắt tức thì tại $t = 0$ cho điện áp $-L\,\mathrm{d}I/\mathrm{d}t = LI\,\delta(t)$, là hàm delta có trọng số $LI$. Vì thế công tắc tóe lửa khi mở ra.

## Hàm delta trong ba chiều

Một điểm trong không gian cần một hàm delta cho mỗi tọa độ. Trong tọa độ Descartes
$$ \delta^3(\mathbf{r} - \mathbf{r}_0) = \delta(x - x_0)\,\delta(y - y_0)\,\delta(z - z_0) , \qquad \int f(\mathbf{r})\,\delta^3(\mathbf{r} - \mathbf{r}_0)\,\mathrm{d}V = f(\mathbf{r}_0) , $$ {#eq:dlt-3d}
với đơn vị \unit{m^{-3}}. Tích phân thể tích của $\delta^3$ trên mọi miền chứa $\mathbf{r}_0$ bằng $1$.

Trong tọa độ cong, phần tử thể tích mang các hệ số tỉ lệ (F3, Chương 9), và hàm delta phải chia cho chúng để tích phân vẫn bằng $1$. Trong tọa độ trụ $(s, \varphi, z)$, với $\mathrm{d}V = s\,\mathrm{d}s\,\mathrm{d}\varphi\,\mathrm{d}z$,
$$ \delta^3(\mathbf{r} - \mathbf{r}_0) = \frac{\delta(s - s_0)\,\delta(\varphi - \varphi_0)\,\delta(z - z_0)}{s_0} . $$ {#eq:dlt-cylindrical}
Trong tọa độ cầu, với $\mathrm{d}V = r^2\sin\theta\,\mathrm{d}r\,\mathrm{d}\theta\,\mathrm{d}\varphi$, số chia là $r_0^2\sin\theta_0$. Hàm delta tại chính gốc tọa độ thì tròn đều, và tốt nhất nên viết là $\delta^3(\mathbf{r})$ rồi dùng trong tích phân thể tích; @sec:dlt-point-sources làm điều đó.

::: check chk:dlt-rules
1. Tính $\int_{-\infty}^{\infty}x^2\,\delta(3x - 6)\,\mathrm{d}x$.
2. Viết $\delta(\sin x)$ với $0 < x < 2\pi$ dưới dạng tổng các hàm delta.
3. Đạo hàm của $f(x) = x\,\Theta(x)$ là gì, và đạo hàm cấp hai của nó là gì?
:::
