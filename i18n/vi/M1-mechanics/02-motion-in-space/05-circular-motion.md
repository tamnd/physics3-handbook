---
title: Chuyển động tròn đều
source: content/M1-mechanics/02-motion-in-space/05-circular-motion.md
source_hash: "df4af1ad"
translator: agent:m1ch02
reviewed_by: ""
---

Một chiếc rổ quay rau quay đều, nên một lá rau ở thành rổ giữ nguyên tốc độ. Vậy mà gia tốc của nó có thể lớn gấp nhiều lần gia tốc của một hòn đá rơi, vì hướng của vận tốc thay đổi liên tục. Điều này cũng đúng với một điểm trên bánh xe đang quay, và gần đúng với Mặt Trăng trên quỹ đạo của nó. @sec:velocity-and-acceleration-vectors đã tìm gia tốc này dưới dạng $a_\perp = v^2/\rho$. Mục này tìm lại nó từ chính đường tròn, với một hệ tọa độ hợp với đường tròn. Sau đó ta xét trường hợp tốc độ thay đổi.

## Tọa độ cực trong mặt phẳng {#sec:polar-coordinates}

Khi một vật chuyển động trên đường tròn, $x$ và $y$ đều thay đổi, nhưng khoảng cách đến tâm thì không. Hệ tọa độ dùng khoảng cách này làm cho phép tính ngắn gọn. Đặt gốc tọa độ ở tâm đường tròn và các trục $x$, $y$ trong mặt phẳng của nó. Một điểm $P$ của mặt phẳng có khoảng cách $r = \lvert\mathbf{r}\rvert$ đến gốc và góc $\theta$ tính từ trục $x$, đo ngược chiều kim đồng hồ. Đây là các [tọa độ cực]{.idx} của nó trong mặt phẳng, và

$$ x = r\cos\theta, \qquad y = r\sin\theta. $$ {#eq:polar-to-cartesian}

Tại $P$, ta dùng hai vectơ đơn vị. [Vectơ đơn vị xuyên tâm]{.idx key="vectơ đơn vị!xuyên tâm"} $\hat{\mathbf{r}}$ hướng ra xa gốc. [Vectơ đơn vị góc]{.idx key="vectơ đơn vị!góc"} $\hat{\boldsymbol{\theta}}$ hướng theo chiều mà $P$ di chuyển khi $\theta$ tăng và $r$ giữ nguyên. Viết theo các thành phần,

$$ \hat{\mathbf{r}} = \cos\theta\,\hat{\mathbf{x}} + \sin\theta\,\hat{\mathbf{y}}, \qquad \hat{\boldsymbol{\theta}} = -\sin\theta\,\hat{\mathbf{x}} + \cos\theta\,\hat{\mathbf{y}}. $$ {#eq:polar-unit-vectors}

Mỗi vectơ có độ dài 1, và tích vô hướng của chúng là $-\cos\theta\sin\theta + \sin\theta\cos\theta = 0$, nên chúng vuông góc với nhau. Vectơ vị trí là $\mathbf{r} = r\,\hat{\mathbf{r}}$, như trong @fig:polar-unit-vectors.

::: figure fig:polar-unit-vectors {fig=m1-02-polar-unit-vectors width=0.6}
Các tọa độ cực $r$ và $\theta$ của một điểm $P$. Tại $P$, vectơ đơn vị $\hat{\mathbf{r}}$ hướng ra xa gốc và $\hat{\boldsymbol{\theta}}$ hướng về phía $\theta$ lớn hơn. Các vectơ đơn vị $\hat{\mathbf{x}}$ và $\hat{\mathbf{y}}$ như nhau tại mọi điểm; $\hat{\mathbf{r}}$ và $\hat{\boldsymbol{\theta}}$ thì không.
:::

## Các vectơ đơn vị quay {#sec:turning-unit-vectors}

Các vectơ $\hat{\mathbf{x}}$ và $\hat{\mathbf{y}}$ cố định. Các vectơ $\hat{\mathbf{r}}$ và $\hat{\boldsymbol{\theta}}$ phụ thuộc vào $\theta$, nên chúng quay khi một vật chuyển động quanh gốc. Đó là cái giá của hệ tọa độ gọn này: khi lấy đạo hàm, các vectơ đơn vị cũng có đạo hàm.

::: proposition prop:polar-unit-derivatives (Đạo hàm của các vectơ đơn vị cực)
Nếu góc $\theta(t)$ của một điểm chuyển động thay đổi theo thời gian, thì

$$ \frac{\mathrm{d}\hat{\mathbf{r}}}{\mathrm{d}t} = \dot{\theta}\,\hat{\boldsymbol{\theta}}, \qquad \frac{\mathrm{d}\hat{\boldsymbol{\theta}}}{\mathrm{d}t} = -\dot{\theta}\,\hat{\mathbf{r}}. $$ {#eq:polar-unit-derivatives}
:::

::: proof
Lấy đạo hàm @eq:polar-unit-vectors theo từng thành phần, như @prop:vector-derivative cho phép, với quy tắc đạo hàm hàm hợp. Khi đó $\mathrm{d}\hat{\mathbf{r}}/\mathrm{d}t = \dot{\theta}\,(-\sin\theta\,\hat{\mathbf{x}} + \cos\theta\,\hat{\mathbf{y}}) = \dot{\theta}\,\hat{\boldsymbol{\theta}}$, và $\mathrm{d}\hat{\boldsymbol{\theta}}/\mathrm{d}t = \dot{\theta}\,(-\cos\theta\,\hat{\mathbf{x}} - \sin\theta\,\hat{\mathbf{y}}) = -\dot{\theta}\,\hat{\mathbf{r}}$.
:::

Bạn cũng có thể thấy kết quả này trên hình. Một vectơ đơn vị không thể thay đổi độ dài, nên độ biến thiên của nó vuông góc với chính nó. Trong một thời gian ngắn $\mathrm{d}t$, vectơ $\hat{\mathbf{r}}$ quay một góc $\mathrm{d}\theta$, và ngọn của nó dịch đi một khoảng $1 \times \mathrm{d}\theta$ theo hướng của $\hat{\boldsymbol{\theta}}$. Vectơ $\hat{\boldsymbol{\theta}}$ quay cùng một góc, và ngọn của nó dịch theo hướng $-\hat{\mathbf{r}}$. @fig:unit-vector-derivative cho thấy hai vectơ đơn vị tại bốn vị trí trên một đường tròn.

::: figure fig:unit-vector-derivative {fig=m1-02-unit-vector-derivative interactive=unit-vector-derivative width=0.75}
Một vật chuyển động ngược chiều kim đồng hồ trên một đường tròn với tốc độ không đổi. Tại bốn vị trí, hình cho $\hat{\mathbf{r}}$ và $\hat{\boldsymbol{\theta}}$ (màu xám), vận tốc $\mathbf{v}$ dọc theo $\hat{\boldsymbol{\theta}}$, và gia tốc $\mathbf{a}$ dọc theo $-\hat{\mathbf{r}}$. Cả bốn vectơ quay cùng với vật. Trong sách trực tuyến, bạn di chuyển vật quanh đường tròn.
:::

Với @eq:polar-unit-derivatives, vận tốc của mọi chuyển động trong một mặt phẳng suy ra từ $\mathbf{r} = r\,\hat{\mathbf{r}}$ và quy tắc đạo hàm của tích:

$$ \mathbf{v} = \dot{r}\,\hat{\mathbf{r}} + r\dot{\theta}\,\hat{\boldsymbol{\theta}}. $$ {#eq:velocity-polar}

Phần thứ nhất làm thay đổi khoảng cách đến gốc, và phần thứ hai làm vectơ vị trí quay quanh gốc. Chương 12 dùng công thức này cho quỹ đạo của các hành tinh, và @exr:polar-acceleration tìm gia tốc theo cùng cách.

## Chuyển động tròn đều {#sec:uniform-circular-motion}

::: definition def:uniform-circular-motion (Chuyển động tròn đều)
**Chuyển động tròn đều** là chuyển động của một vật trên một đường tròn với tốc độ không đổi.
:::

::: definition def:angular-velocity (Vận tốc góc)
Một vật chuyển động trên một đường tròn quanh một trục, và $\theta$ là góc của nó quanh trục. **Vận tốc góc** của nó là $\omega = \dot{\theta}$, tính bằng radian trên giây. Vectơ vận tốc góc $\boldsymbol{\omega}$ có độ lớn $\lvert\dot{\theta}\rvert$ và hướng dọc theo trục. Chiều của nó theo quy tắc bàn tay phải: khi các ngón tay phải của bạn khum theo chiều chuyển động, ngón cái chỉ theo $\boldsymbol{\omega}$.
:::

Với một chuyển động ngược chiều kim đồng hồ trong mặt phẳng $xy$, $\boldsymbol{\omega} = \omega\,\hat{\mathbf{z}}$. Trong chuyển động tròn đều, $\omega$ không đổi, và $\theta = \theta_0 + \omega t$. Vật đi hết một vòng trong [chu kì]{.idx} $T = 2\pi/\omega$. Số vòng trong mỗi giây là [tần số]{.idx} $f = 1/T = \omega/(2\pi)$, tính bằng héc (Hz). Trên một đường tròn bán kính $r$, khoảng cách $r$ không đổi, nên @eq:velocity-polar cho $\mathbf{v} = r\omega\,\hat{\boldsymbol{\theta}}$ và tốc độ $v = \omega r$ mà bạn đã gặp ở trường phổ thông. Dưới dạng vectơ, $\mathbf{v} = \boldsymbol{\omega} \times \mathbf{r}$, khi gốc là tâm đường tròn.

::: derivation der:centripetal-acceleration (Gia tốc của chuyển động tròn đều)
Một vật chuyển động trên một đường tròn bán kính $r$ quanh gốc với $\omega$ không đổi. Vận tốc của nó là $\mathbf{v} = r\omega\,\hat{\boldsymbol{\theta}}$, với $r$ và $\omega$ không đổi. Theo @eq:polar-unit-derivatives, $\mathbf{a} = r\omega\,\mathrm{d}\hat{\boldsymbol{\theta}}/\mathrm{d}t = -r\omega^2\,\hat{\mathbf{r}}$. Với $\mathbf{r} = r\,\hat{\mathbf{r}}$ và $v = \omega r$, đây là

$$ \mathbf{a} = -\omega^2\,\mathbf{r}, \qquad a = \omega^2 r = \frac{v^2}{r}. $$ {#eq:centripetal-acceleration}
:::

::: definition def:centripetal-acceleration (Gia tốc hướng tâm)
Gia tốc $-\omega^2\,\mathbf{r}$ của chuyển động tròn đều là **gia tốc hướng tâm**. Nó hướng từ vật đến tâm đường tròn, và độ lớn của nó là $v^2/r$.
:::

Tên tiếng Anh "centripetal" đến từ tiếng Latinh, nghĩa là "tìm về tâm". Kết quả này khớp với @eq:acceleration-parts: tốc độ không đổi, nên $a_\parallel = 0$, và một đường tròn bán kính $r$ có bán kính cong $\rho = r$ tại mọi điểm, nên $a_\perp = v^2/r$.

## Tam giác vận tốc {#sec:velocity-triangle}

Bạn cũng có thể tìm $v^2/r$ mà không cần vectơ đơn vị. Trong một thời gian ngắn $\Delta t$, vật quay một góc $\Delta\theta = \omega\,\Delta t$ quanh tâm. Vận tốc của nó có độ dài không đổi $v$ và luôn vuông góc với bán kính, nên nó cũng quay một góc $\Delta\theta$. Đặt hai vận tốc chung gốc, như trong @fig:circular-velocity-triangle. Chúng tạo thành một tam giác cân với góc $\Delta\theta$ giữa hai cạnh bằng nhau, nên độ biến thiên vận tốc có độ lớn $\lvert\Delta\mathbf{v}\rvert = 2v\sin(\Delta\theta/2)$. Với $\Delta\theta$ nhỏ, giá trị này là $v\,\Delta\theta$. Khi đó

$$ a = \lim_{\Delta t \to 0}\frac{\lvert\Delta\mathbf{v}\rvert}{\Delta t} = v\,\frac{\mathrm{d}\theta}{\mathrm{d}t} = v\omega = \frac{v^2}{r}. $$ {#eq:velocity-triangle}

Khi $\Delta t \to 0$, đáy của tam giác trở nên vuông góc với vận tốc, và $\Delta\mathbf{v}$ hướng về tâm. [Huygens]{.idx} và Newton đã tìm ra $v^2/r$ vào thế kỉ mười bảy bằng những lập luận từ hình học của đường tròn (xem phần ghi chú).

::: figure fig:circular-velocity-triangle {fig=m1-02-circular-velocity-triangle width=0.9}
Bên trái: một vật trên một đường tròn ở hai thời điểm cách nhau $\Delta t$, với các vận tốc $\mathbf{v}_1$ và $\mathbf{v}_2$ có cùng độ dài. Bên phải: hai vận tốc đặt chung gốc. Góc giữa chúng là $\Delta\theta$, bằng góc ở tâm, và $\Delta\mathbf{v}$ hướng về tâm đường tròn.
:::

::: example ex:salad-spinner-rim (Vành của một rổ quay rau)
Rổ bên trong của một rổ quay rau có bán kính $r = \qty{0.11}{m}$ và quay 10 vòng mỗi giây, $f = \qty{10}{Hz}$. Tìm tốc độ và gia tốc của một lá rau ở vành giỏ.

Vận tốc góc là $\omega = 2\pi f = \qty{62.83}{rad/s}$. Tốc độ là $v = \omega r = \qty{6.91}{m/s}$. Gia tốc là $a = \omega^2 r = \qty{434}{m/s^2}$, khoảng 44 lần $g$. Nó hướng về trục của rổ. Các giọt nước trên lá cần gia tốc này để tiếp tục chuyển động tròn, nhưng lá rau không truyền được cho chúng gia tốc lớn như vậy, nên chúng văng ra. Chương 3 giải thích vì sao. @lab:salad-spinner đo $a$ theo $\omega$ với một chiếc điện thoại trong rổ.
:::

::: example ex:moon-acceleration (Gia tốc của Mặt Trăng)
Mặt Trăng chuyển động quanh Trái Đất trên một quỹ đạo gần tròn bán kính $r = \qty{3.844e8}{m}$, và nó đi hết một vòng trong 27,3217 ngày [@williams2024]. Tìm gia tốc của nó.

Chu kì là $T = 27{,}3217 \times \qty{86400}{s} = \qty{2.3606e6}{s}$, nên $\omega = 2\pi/T = \qty{2.6617e-6}{rad/s}$. Khi đó $a = \omega^2 r = \qty{2.723e-3}{m/s^2}$. Giá trị này là $g/3602$. Mặt Trăng ở cách khoảng 60 lần bán kính Trái Đất, và $60^2 = 3600$. Chương 11 cho thấy đây không phải là một sự trùng hợp.
:::

## Chuyển động tròn với tốc độ thay đổi {#sec:changing-speed}

Một ô tô phanh trên vòng xuyến vẫn chuyển động trên đường tròn, nhưng không còn chuyển động đều nữa. Giả sử vật vẫn ở trên đường tròn bán kính $r$, còn tốc độ của nó thay đổi. Nó chuyển động ngược chiều kim đồng hồ, nên $\dot{\theta} > 0$ và $v = r\dot{\theta}$. Lấy đạo hàm $\mathbf{v} = r\dot{\theta}\,\hat{\boldsymbol{\theta}}$ với quy tắc đạo hàm của tích và @eq:polar-unit-derivatives:

$$ \mathbf{a} = r\ddot{\theta}\,\hat{\boldsymbol{\theta}} - r\dot{\theta}^2\,\hat{\mathbf{r}} = \frac{\mathrm{d}v}{\mathrm{d}t}\,\hat{\boldsymbol{\theta}} - \frac{v^2}{r}\,\hat{\mathbf{r}}. $$ {#eq:circular-acceleration}

Phần dọc theo $\hat{\boldsymbol{\theta}}$, tức là theo hướng chuyển động, làm thay đổi tốc độ. Phần dọc theo $-\hat{\mathbf{r}}$ làm đổi hướng vận tốc. Đây là $a_\parallel$ và $a_\perp$ của @eq:acceleration-parts, với $\hat{\mathbf{t}} = \hat{\boldsymbol{\theta}}$, $\hat{\mathbf{n}} = -\hat{\mathbf{r}}$ và $\rho = r$. Khi tốc độ thay đổi, gia tốc không còn hướng về tâm, như @fig:circular-changing-speed cho thấy.

::: figure fig:circular-changing-speed {fig=m1-02-circular-changing-speed width=0.6}
Một vật nhanh dần trên một đường tròn bán kính $\qty{20}{m}$. Ở $\qty{10}{m/s}$, với $\mathrm{d}v/\mathrm{d}t = \qty{3.0}{m/s^2}$, gia tốc có phần $\qty{5.0}{m/s^2}$ hướng về tâm và phần $\qty{3.0}{m/s^2}$ dọc theo chuyển động. Độ lớn của nó là $\qty{5.8}{m/s^2}$, lệch 31° về phía trước so với bán kính. Các mũi tên được vẽ theo tỉ lệ.
:::

::: pitfall
"Đều" nghĩa là tốc độ không đổi, chứ không phải vận tốc không đổi. Một vật chuyển động tròn đều có gia tốc tại mọi thời điểm, hướng về tâm. Chỉ một vật đứng yên hoặc chuyển động thẳng với tốc độ không đổi mới có $\mathbf{a} = 0$.
:::

::: check chk:circular-motion
1. Một bánh xe quay 3,0 vòng mỗi giây. Tìm $\omega$ và $T$.
2. Hai điểm của một đĩa đang quay ở cách trục $\qty{5}{cm}$ và $\qty{10}{cm}$. So sánh tốc độ và gia tốc của chúng.
3. Một ô tô đi quanh một vòng xuyến ngược chiều kim đồng hồ và chậm dần. Vẽ hướng của $\hat{\mathbf{r}}$, $\hat{\boldsymbol{\theta}}$, $\mathbf{v}$ và $\mathbf{a}$.
:::
