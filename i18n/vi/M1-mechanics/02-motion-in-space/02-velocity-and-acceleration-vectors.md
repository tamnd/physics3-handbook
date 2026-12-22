---
title: Vectơ vận tốc và vectơ gia tốc
source: content/M1-mechanics/02-motion-in-space/02-velocity-and-acceleration-vectors.md
source_hash: "ae9dd25c"
translator: agent:m1ch02
reviewed_by: ""
---

Một ô tô vào khúc cua mà kim đồng hồ tốc độ vẫn đứng yên. Thế nhưng bạn cảm thấy cửa xe đẩy mình về phía trong của khúc cua: ô tô có gia tốc. Ở Chương 1, vận tốc là đạo hàm của $x(t)$, một số có dấu. Trong hai và ba chiều, ta lấy đạo hàm của vectơ vị trí $\mathbf{r}(t)$, và kết quả là một mũi tên, nên nó có thể thay đổi bằng cách đổi hướng. Mục này cho thấy vận tốc hướng dọc theo đường đi. Mục này cũng cho thấy gia tốc có hai phần: một phần làm thay đổi tốc độ và một phần làm đổi hướng vận tốc.

## Đạo hàm của một vectơ

Vận tốc trung bình trong một khoảng thời gian $\Delta t$ là độ dịch chuyển chia cho thời gian, $\Delta\mathbf{r}/\Delta t$. Nó là một vectơ dọc theo dây cung từ $\mathbf{r}(t)$ đến $\mathbf{r}(t + \Delta t)$. Để có vận tốc tại một thời điểm, ta cho khoảng thời gian ngắn dần, như ở Chương 1, rồi lấy giới hạn:

$$ \mathbf{v} = \dot{\mathbf{r}} = \lim_{\Delta t \to 0} \frac{\mathbf{r}(t + \Delta t) - \mathbf{r}(t)}{\Delta t}. $$ {#eq:velocity-vector}

Tương tự, gia tốc là đạo hàm của vận tốc, $\mathbf{a} = \dot{\mathbf{v}} = \ddot{\mathbf{r}}$. Giới hạn của các mũi tên có vẻ khó tính, nhưng chỉ cần làm việc với các thành phần là xong.

::: proposition prop:vector-derivative (Đạo hàm của một vectơ, theo từng thành phần)
Cho $\mathbf{r}(t) = x(t)\,\hat{\mathbf{x}} + y(t)\,\hat{\mathbf{y}} + z(t)\,\hat{\mathbf{z}}$, trong đó các vectơ đơn vị cố định và $x$, $y$ và $z$ là các hàm khả vi của $t$. Khi đó $\mathbf{r}$ khả vi, và

$$ \dot{\mathbf{r}} = \dot{x}\,\hat{\mathbf{x}} + \dot{y}\,\hat{\mathbf{y}} + \dot{z}\,\hat{\mathbf{z}}. $$ {#eq:derivative-components}
:::

::: proof
Phân thức trong @eq:velocity-vector có các thành phần $(x(t + \Delta t) - x(t))/\Delta t$ và tương tự cho $y$ và $z$, vì các vectơ đơn vị không thay đổi. Một vectơ dần tới giới hạn khi từng thành phần của nó dần tới giới hạn, vì độ dài của hiệu không lớn hơn tổng độ lớn các hiệu thành phần. Mỗi phân thức thành phần dần tới đạo hàm $\dot{x}$, $\dot{y}$ hoặc $\dot{z}$.
:::

::: lean prop:vector-derivative
Lean kiểm tra mệnh đề này tại một thời điểm $t$. Nếu $x$, $y$ và $z$ có các đạo hàm $\dot x$, $\dot y$ và $\dot z$ tại $t$, thì $\mathbf{r}$ có đạo hàm @eq:derivative-components tại $t$. Ba vectơ chỉ cần cố định. Trong Lean, chúng có thể là ba vectơ cố định bất kì của một không gian định chuẩn thực, nên chúng không cần có độ dài 1 hay vuông góc với nhau.
:::

Vậy $v_x = \dot{x}$, $v_y = \dot{y}$, $v_z = \dot{z}$, và tương tự $a_x = \dot{v}_x = \ddot{x}$, v.v. Một chuyển động trong không gian là ba chuyển động thẳng, mỗi chuyển động dọc theo một trục, và bạn đã biết cách giải từng chuyển động đó. Mệnh đề này cần các vectơ đơn vị cố định. Ở @sec:circular-motion, các vectơ đơn vị quay cùng với vật, và khi đó đạo hàm của chúng góp thêm các số hạng mới.

## Vận tốc tiếp tuyến với đường đi

@fig:velocity-tangent cho thấy dây cung $\Delta\mathbf{r}$ với ba giá trị của $\Delta t$. Khi $\Delta t$ nhỏ dần, điểm thứ hai trượt dọc theo đường đi về phía điểm thứ nhất, và dây cung quay dần về phía [tiếp tuyến]{.idx sub="của một đường đi"}. Do đó vận tốc nằm trên tiếp tuyến của đường đi, và hướng theo chiều chuyển động. Độ lớn của nó là tốc độ. Trong một thời gian ngắn $\mathrm{d}t$, vật đi được quãng đường $\mathrm{d}s$ dọc theo đường đi. Dây cung và cung dài bằng nhau đến bậc một, nên

$$ v = \lvert\mathbf{v}\rvert = \frac{\mathrm{d}s}{\mathrm{d}t}. $$ {#eq:speed-arc}

::: figure fig:velocity-tangent {fig=m1-02-velocity-tangent width=0.8}
Các dây cung $\Delta\mathbf{r}$ từ $\mathbf{r}(t)$ đến $\mathbf{r}(t + \Delta t)$ với ba khoảng thời gian ngày càng ngắn. Chúng quay dần về phía tiếp tuyến, và giới hạn của chúng, chia cho $\Delta t$, là vận tốc $\mathbf{v}$, nằm dọc theo tiếp tuyến.
:::

## Gia tốc dọc theo và vuông góc với đường đi

Trên đường thẳng, gia tốc làm thay đổi tốc độ. Trên đường cong, nó còn có thể làm thay đổi hướng. Ô tô vào khúc cua với tốc độ không đổi $\qty{20}{m/s}$ có vận tốc đổi hướng, nên nó có gia tốc, mặc dù tốc độ không đổi. Để tách hai tác dụng này, ta viết vận tốc bằng độ lớn của nó nhân với một vectơ đơn vị $\hat{\mathbf{t}}$ dọc theo tiếp tuyến, $\mathbf{v} = v\,\hat{\mathbf{t}}$. Độ lớn có thể thay đổi, và hướng cũng có thể thay đổi. Để mô tả sự đổi hướng, ta cần một đại lượng cho biết đường đi cong gấp đến mức nào.

::: definition def:radius-of-curvature (Bán kính cong)
Tại một điểm của một đường đi trơn, đường tròn khớp nhất với đường đi có tâm nằm ở phía trong của khúc cong, trên pháp tuyến của đường đi. **Bán kính cong** $\rho$ là bán kính của đường tròn này. Khi hướng của tiếp tuyến quay một góc nhỏ $\mathrm{d}\psi$ trên độ dài cung $\mathrm{d}s$, thì $\rho = \mathrm{d}s/\mathrm{d}\psi$.
:::

Một đường thẳng có $\rho = \infty$, và một đường tròn bán kính $R$ có $\rho = R$ tại mọi điểm. @fig:curvature-circle cho thấy một đường đi có bán kính cong nhỏ ở chỗ nó cong gấp và bán kính cong lớn ở chỗ nó cong thoải. Trong chương này, $\rho$ không có chỉ số dưới là bán kính cong, còn $\rho_\text{air}$ ở @sec:projectiles-in-air là khối lượng riêng của không khí. Từ Chương 4 trở đi, $\rho$ là khối lượng riêng. Vectơ đơn vị $\hat{\mathbf{n}}$ là pháp tuyến của đường đi, hướng từ điểm đó về tâm của đường tròn.

::: figure fig:curvature-circle {fig=m1-02-curvature-circle width=0.8}
Đường tròn khớp nhất với đường đi tại hai điểm. Ở chỗ đường đi cong gấp, đường tròn nhỏ, $\rho_1 = 2$ đơn vị; ở chỗ nó cong thoải, đường tròn lớn, $\rho_2 = 4{,}2$ đơn vị. Mỗi tâm nằm ở phía trong của khúc cong.
:::

::: proposition prop:tangent-normal-acceleration (Các phần của gia tốc)
Cho một vật chuyển động trên một đường đi trơn với tốc độ $v(t)$, và cho $\rho$ là bán kính cong tại vị trí của nó. Khi đó

$$ \mathbf{a} = \frac{\mathrm{d}v}{\mathrm{d}t}\,\hat{\mathbf{t}} + \frac{v^2}{\rho}\,\hat{\mathbf{n}}, \qquad a_\parallel = \frac{\mathrm{d}v}{\mathrm{d}t}, \qquad a_\perp = \frac{v^2}{\rho}. $$ {#eq:acceleration-parts}
:::

::: proof
Lấy đạo hàm của $\mathbf{v} = v\,\hat{\mathbf{t}}$ theo quy tắc đạo hàm của tích: $\mathbf{a} = \dot{v}\,\hat{\mathbf{t}} + v\,\dot{\hat{\mathbf{t}}}$. Vectơ $\hat{\mathbf{t}}$ luôn có độ dài 1, nên $\hat{\mathbf{t}} \cdot \hat{\mathbf{t}} = 1$. Đạo hàm của phương trình này là $2\,\hat{\mathbf{t}} \cdot \dot{\hat{\mathbf{t}}} = 0$, nên $\dot{\hat{\mathbf{t}}}$ vuông góc với $\hat{\mathbf{t}}$. Nó hướng về phía trong của khúc cong, dọc theo $\hat{\mathbf{n}}$, vì tiếp tuyến quay về phía đó. Trong thời gian $\mathrm{d}t$, tiếp tuyến quay một góc $\mathrm{d}\psi = \mathrm{d}s/\rho = v\,\mathrm{d}t/\rho$, và một vectơ đơn vị quay một góc nhỏ $\mathrm{d}\psi$ thì thay đổi một mũi tên có độ dài $\mathrm{d}\psi$. Vậy $\lvert\dot{\hat{\mathbf{t}}}\rvert = v/\rho$ và $v\,\dot{\hat{\mathbf{t}}} = (v^2/\rho)\,\hat{\mathbf{n}}$.
:::

::: lean prop:tangent-normal-acceleration
Lean kiểm tra bước của quy tắc đạo hàm tích và góc vuông. Nó lấy một vectơ tiếp tuyến $\hat{\mathbf{t}}$ có độ dài 1 tại mọi thời điểm, một tốc độ $v$ có đạo hàm $\dot v$, và sự quay của tiếp tuyến $\dot{\hat{\mathbf{t}}} = (v/\rho)\,\hat{\mathbf{n}}$. Từ đó nó chỉ ra @eq:acceleration-parts và $\hat{\mathbf{t}} \cdot \dot{\hat{\mathbf{t}}} = 0$. Sự quay của tiếp tuyến là một giả thiết trong Lean; chứng minh ở trên suy ra nó từ bán kính cong.
:::

Mỗi phần có một tác dụng. Phần dọc theo đường đi, $a_\parallel$, làm thay đổi tốc độ. Nó dương khi vật nhanh dần và âm khi vật chậm dần. Phần vuông góc với đường đi, $a_\perp$, làm đổi hướng vận tốc. Nó không bao giờ âm, và nó hướng về phía trong của khúc cong. Một vật chuyển động với tốc độ không đổi trên đường cong có $a_\parallel = 0$ và $a_\perp = v^2/\rho > 0$: nó có gia tốc. Với đường tròn, $\rho$ là bán kính, và @sec:circular-motion tìm lại $a_\perp = v^2/r$ theo một cách khác.

::: example ex:car-on-bend (Một ô tô nhanh dần trên khúc cua)
Một ô tô vào một khúc cua có bán kính cong $\rho = \qty{80}{m}$. Tại một thời điểm, tốc độ của nó là $v = \qty{20}{m/s}$, và nó tăng tốc với $\qty{1.5}{m/s^2}$. Tìm gia tốc của nó.

Phần $a_\parallel$ dọc theo đường đi cho biết ô tô nhanh lên với gia tốc bao nhiêu, $\qty{1.5}{m/s^2}$. Phần $a_\perp$ vuông góc với đường đi là $v^2/\rho = \qty{5.0}{m/s^2}$.

Hai phần vuông góc với nhau, nên $a = \sqrt{a_\parallel^2 + a_\perp^2}$, tức là $\sqrt{(\qty{1.5}{m/s^2})^2 + (\qty{5.0}{m/s^2})^2} = \qty{5.2}{m/s^2}$. Gia tốc hợp với vận tốc một góc $\arctan(5{,}0/1{,}5) = 73^\circ$, về phía trong của khúc cua, như trên @fig:acceleration-split. Phần lớn gia tốc làm ô tô đổi hướng; một phần nhỏ làm nó nhanh lên.
:::

::: figure fig:acceleration-split {fig=m1-02-acceleration-split width=0.6}
Ô tô ở @ex:car-on-bend. Gia tốc $\mathbf{a}$ tách thành $a_\parallel$ dọc theo vận tốc và $a_\perp$ hướng về tâm cong, ở khoảng cách $\rho$. Các mũi tên gia tốc được vẽ theo tỉ lệ.
:::

## Một đường đi trong không gian

::: example ex:helix-ramp (Một ô tô trên dốc xoắn)
Một ô tô chạy đều lên dốc xoắn của một bãi đỗ xe. Vị trí của nó là

$$ \mathbf{r}(t) = R\cos(\omega t)\,\hat{\mathbf{x}} + R\sin(\omega t)\,\hat{\mathbf{y}} + ct\,\hat{\mathbf{z}}, $$

với $R = \qty{12}{m}$, một vòng trong $\qty{20}{s}$ nên $\omega = 2\pi/(\qty{20}{s}) = \qty{0.314}{rad/s}$, và mỗi vòng lên cao $\qty{3.0}{m}$, nên $c = \qty{0.15}{m/s}$. Tìm vận tốc, tốc độ, gia tốc và bán kính cong.

Theo @prop:vector-derivative, lấy đạo hàm từng thành phần, với quy tắc đạo hàm của hàm hợp:

$$ \mathbf{v} = -R\omega\sin(\omega t)\,\hat{\mathbf{x}} + R\omega\cos(\omega t)\,\hat{\mathbf{y}} + c\,\hat{\mathbf{z}}, \qquad \mathbf{a} = -R\omega^2\cos(\omega t)\,\hat{\mathbf{x}} - R\omega^2\sin(\omega t)\,\hat{\mathbf{y}}. $$

Tốc độ là $v = \sqrt{R^2\omega^2 + c^2} = \qty{3.77}{m/s}$, như nhau tại mọi thời điểm. Gia tốc nằm ngang và hướng về trục của dốc. Độ lớn của nó là $R\omega^2 = \qty{1.18}{m/s^2}$. Tốc độ không đổi, nên $a_\parallel = 0$ và toàn bộ $\mathbf{a}$ là $a_\perp$. Khi đó @eq:acceleration-parts cho $\rho = v^2/a = (R^2\omega^2 + c^2)/(R\omega^2) = \qty{12.02}{m}$.

Đường đi cong ít hơn một chút so với đường tròn bán kính $\qty{12}{m}$ ngay bên dưới, vì ô tô còn đi lên. @fig:helix-ramp cho thấy hai vectơ.
:::

::: figure fig:helix-ramp {fig=m1-02-helix-ramp width=0.5}
Dốc xoắn ở @ex:helix-ramp. Vận tốc $\mathbf{v}$ nằm dọc theo đường xoắn ốc. Gia tốc $\mathbf{a}$ nằm ngang và hướng về trục, ở khoảng cách $R$.
:::

::: pitfall
Vận tốc nằm dọc theo đường đi; gia tốc nói chung thì không. Đừng vẽ $\mathbf{a}$ dọc theo đường đi theo thói quen. Trên một đường cong, $\mathbf{a}$ luôn có một phần hướng về phía trong của khúc cong, và chỉ $a_\parallel$ nằm dọc theo đường đi.
:::

::: check chk:velocity-and-acceleration-vectors
1. Một vật có $\mathbf{r}(t) = (3{,}0\,t)\,\hat{\mathbf{x}} + (12\,t - 4{,}9\,t^2)\,\hat{\mathbf{y}}$ tính bằng mét, với $t$ tính bằng giây. Tìm $\mathbf{v}$ và $\mathbf{a}$ tại $t = \qty{1.0}{s}$.
2. Một người đi xe đạp chạy đều với tốc độ $\qty{8.0}{m/s}$ trên một đường cong có bán kính cong $\qty{20}{m}$. Tìm $a_\parallel$ và $a_\perp$.
3. Một đoàn tàu hãm phanh trên đường ray thẳng. Trong $a_\parallel$ và $a_\perp$, cái nào bằng không, và cái còn lại có dấu gì?
:::
