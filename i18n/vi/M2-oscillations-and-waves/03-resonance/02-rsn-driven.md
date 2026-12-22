---
title: Dao động tử cưỡng bức
source: content/M2-oscillations-and-waves/03-resonance/02-rsn-driven.md
source_hash: "66bf11e9"
translator: agent
reviewed_by: ""
---

Hãy treo một chiếc đai ốc nặng vào dây chun, cầm đầu trên và đưa tay lên xuống theo một nhịp bất kì. Sau lúc đầu lộn xộn, đai ốc chuyển động theo nhịp của tay bạn, không theo nhịp của riêng nó. Còn nó đi xa đến đâu lại là chuyện khác, vì điều đó phụ thuộc vào nhịp bạn đã chọn. Để biết phụ thuộc thế nào, ta đẩy dao động tử tắt dần của Chương 2 bằng một lực biến thiên qua lại với tần số do ta chọn. Hàm mũ phức của Chương 2 biến bài toán thành phép chia hai số phức.

## Phương trình chuyển động

@fig:rsn-driven-model cho thấy mô hình. Vật, lò xo và bộ giảm chấn vẫn như trong @fig:dmp-dashpot-fbd. Một động cơ quay một bánh xe với tần số góc $\omega$, và một thanh nối từ một chốt trên bánh xe đẩy và kéo vật bằng lực $F_0\cos\omega t$. Tần số $\omega$ của động cơ là do ta chọn, và nó không nhất thiết bằng tần số riêng $\omega_0$ của dao động tử.

::: figure fig:rsn-driven-model {fig=m2-03-driven-model width=1}
(a) Dao động tử tắt dần của @fig:dmp-dashpot-fbd, được một động cơ đẩy và kéo bằng lực $F_0\cos\omega t$. (b) Giản đồ lực dọc theo mặt bàn tại một thời điểm khi $x > 0$, $v > 0$ và lực cưỡng bức đẩy sang phải.
:::

::: definition def:rsn-driven-oscillator (Dao động tử cưỡng bức)
**Dao động tử cưỡng bức** là một dao động tử tắt dần chịu thêm một lực biến đổi theo một hàm cho trước của thời gian. Với lực $F_0\cos\omega t$, định luật 2 Newton cho
$$ m\ddot{x} + b\dot{x} + kx = F_0\cos\omega t , $$ {#eq:rsn-equation}
hay, khi chia cho $m$, với $\gamma = b/m$ và $\omega_0 = \sqrt{k/m}$ như trong Chương 2,
$$ \ddot{x} + \gamma\dot{x} + \omega_0^2x = \frac{F_0}{m}\cos\omega t . $$ {#eq:rsn-standard}
Lực này gọi là lực cưỡng bức, $\omega$ là [tần số cưỡng bức]{.idx} và $F_0$ là [biên độ của lực cưỡng bức]{.idx key="biên độ cưỡng bức"}.
:::

Phương trình vẫn tuyến tính, nhưng không còn thuần nhất: $x = 0$ không phải là nghiệm, vì lực làm vật chuyển động ngay cả khi nó bắt đầu từ trạng thái nghỉ. Ta chỉ cần hai tính chất của phương trình tuyến tính (math3:N4). Nếu $x_\mathrm{p}$ là một nghiệm của @eq:rsn-equation và $x_\mathrm{h}$ là một nghiệm bất kì của phương trình tự do của Chương 2, @eq:dmp-equation, thì $x_\mathrm{p} + x_\mathrm{h}$ lại là một nghiệm của @eq:rsn-equation. Và mọi nghiệm đều có dạng này, vì hiệu của hai nghiệm của @eq:rsn-equation là nghiệm của phương trình tự do. Vậy ta chỉ cần một nghiệm của phương trình cưỡng bức; các chuyển động tự do của Chương 2 cho phần còn lại.

## Biên độ phức

Lực cưỡng bức là phần thực của $F_0e^{i\omega t}$. Hãy giải phương trình với lực phức, rồi lấy phần thực ở cuối. Phần thực của một nghiệm là nghiệm của phương trình thực, vì các hệ số $m$, $b$ và $k$ là số thực.

::: derivation der:rsn-complex-amplitude (Biên độ phức)
Thử $z = \tilde{x}e^{i\omega t}$, với $\tilde{x}$ là một hằng số phức, trong
$$ \ddot{z} + \gamma\dot{z} + \omega_0^2z = \frac{F_0}{m}e^{i\omega t} . $$
Mỗi lần lấy đạo hàm nhân $z$ với $i\omega$, nên $\dot{z} = i\omega z$ và $\ddot{z} = -\omega^2z$, và
$$ \left(\omega_0^2 - \omega^2 + i\gamma\omega\right)\tilde{x}\,e^{i\omega t} = \frac{F_0}{m}e^{i\omega t} . $$
Hàm mũ được giản ước, và phương trình đúng tại mọi thời điểm khi và chỉ khi
$$ \tilde{x} = \frac{F_0/m}{\omega_0^2 - \omega^2 + i\gamma\omega} . $$ {#eq:rsn-complex-amplitude}
Khi đó $x_\mathrm{p} = \operatorname{Re}\left(\tilde{x}e^{i\omega t}\right)$ là nghiệm của @eq:rsn-standard.
:::

::: lean der:rsn-complex-amplitude
Lean kiểm tra phép suy ra này với $\gamma \ne 0$ và $\omega \ne 0$, và với mọi $F_0$, $\omega_0$ và $m$ thực. Nó chỉ ra rằng $\omega_0^2 - \omega^2 + i\gamma\omega \ne 0$, và một số phức $\tilde{x}$ thỏa mãn phương trình không có hàm mũ khi và chỉ khi nó là @eq:rsn-complex-amplitude. Nó cũng chỉ ra rằng $x_\mathrm{p} = \operatorname{Re}(\tilde{x}e^{i\omega t})$ là nghiệm của @eq:rsn-standard tại mọi thời điểm, và $|\tilde{x}| = |F_0/m|/\sqrt{(\omega_0^2 - \omega^2)^2 + \gamma^2\omega^2}$.
:::

Hằng số $\tilde{x}$ là [biên độ phức]{.idx} của chuyển động. Nó chứa hai số thực. Hãy viết nó dưới dạng cực là $\tilde{x} = Ae^{-i\delta}$, với $A \ge 0$. Khi đó
$$ x_\mathrm{p} = \operatorname{Re}\left(Ae^{-i\delta}e^{i\omega t}\right) = A\cos(\omega t - \delta) . $$
Vật chuyển động với tần số của lực cưỡng bức, không phải với tần số của riêng nó. Biên độ $A$ của nó là độ lớn của $\tilde{x}$, và $\delta$ là góc mà chuyển động trễ sau lực. E1, Chương 11, đã giải mạch RLC có nguồn xoay chiều theo cùng cách này, với [tổng trở]{.idx} $Z$ của mạch ở mẫu số.

Độ lớn của một thương là thương của các độ lớn, và góc của một thương là hiệu của các góc. Tử số $F_0/m$ là số thực dương. Mẫu số có phần thực $\omega_0^2 - \omega^2$ và phần ảo $\gamma\omega > 0$, nên góc $\delta$ của nó nằm giữa 0 và $\pi$. Từ đó
$$ A = \frac{F_0/m}{\sqrt{(\omega_0^2 - \omega^2)^2 + \gamma^2\omega^2}} $$ {#eq:rsn-amplitude}
và
$$ \tan\delta = \frac{\gamma\omega}{\omega_0^2 - \omega^2} , \qquad 0 \le \delta \le \pi . $$ {#eq:rsn-lag}
Góc $\delta$ là **độ trễ pha** của chuyển động: chuyển động đạt mỗi cực đại sau lực một khoảng thời gian $\delta/\omega$. Khi $\omega > \omega_0$, tang âm và $\delta$ nằm giữa $\pi/2$ và $\pi$.

## Trạng thái ổn định và quá trình quá độ

Nghiệm đầy đủ là $x_\mathrm{p}$ cộng với một chuyển động tự do của Chương 2, có hai hằng số được xác định bởi điều kiện ban đầu:
$$ x(t) = A\cos(\omega t - \delta) + Ce^{-\gamma t/2}\cos(\omega_\mathrm{d}t - \varphi) , $$ {#eq:rsn-general}
khi tắt dần yếu. Số hạng thứ hai tắt dần theo $e^{-\gamma t/2}$, bất kể chuyển động bắt đầu ra sao. Số hạng thứ nhất còn lại chừng nào lực cưỡng bức còn tác dụng. Chuyển động còn lại sau khi phần ban đầu đã tắt là **trạng thái ổn định**, và phần tắt đi là **quá trình quá độ**. Trạng thái ổn định không phụ thuộc vào việc chuyển động đã bắt đầu thế nào: cùng một lực cưỡng bức cho cùng $A$ và $\delta$ từ mọi điều kiện ban đầu. @sec:rsn-transients theo dõi quá trình quá độ; cho tới đó, ta nghiên cứu trạng thái ổn định.

## Phương trình như một tam giác khép kín

Với $z = \tilde{x}e^{i\omega t}$, ba số hạng của @eq:rsn-standard trở thành ba số phức nhân với $\tilde{x}$: số hạng lò xo $\omega_0^2\tilde{x}$, số hạng lực cản $i\gamma\omega\tilde{x}$ và số hạng quán tính $-\omega^2\tilde{x}$. Tổng của chúng là lực $F_0/m$. Hãy vẽ chúng thành các mũi tên nối đuôi nhau, như trong @fig:rsn-phasor. Mũi tên lò xo hướng theo $\tilde{x}$, mũi tên quán tính hướng ngược lại, và mũi tên lực cản đi trước một phần tư vòng. Mũi tên từ điểm đầu tới đầu mũi tên cuối cùng là lực, và góc của nó so với $\tilde{x}$ là độ trễ $\delta$.

::: figure fig:rsn-phasor {fig=m2-03-phasor width=1}
Phương trình chuyển động trong mặt phẳng phức, tính trên một đơn vị biên độ, với $\tilde{x}$ dọc theo trục thực và $Q = 2$. Số hạng lò xo $\omega_0^2\tilde{x}$, số hạng quán tính $-\omega^2\tilde{x}$ và số hạng lực cản $i\gamma\omega\tilde{x}$, nối đuôi nhau, cộng lại thành lực $F_0/m$, sớm pha hơn $\tilde{x}$ một góc $\delta$. (a) Dưới cộng hưởng, số hạng lò xo lớn hơn số hạng quán tính, và $\delta = 48^\circ$. (b) Trên cộng hưởng, số hạng quán tính lớn hơn, và $\delta = 132^\circ$.
:::

Nhìn hình vẽ, bạn đọc được ngay nghiệm. Các mũi tên của lò xo và của quán tính nằm trên một đường thẳng và triệt tiêu nhau một phần. Phần còn lại của chúng, $(\omega_0^2 - \omega^2)\tilde{x}$, và mũi tên lực cản $\gamma\omega\tilde{x}$ tạo thành hai cạnh góc vuông của một tam giác vuông có cạnh huyền là lực. Định lí Pythagoras cho @eq:rsn-amplitude. Tại $\omega = \omega_0$, lò xo và quán tính triệt tiêu nhau hoàn toàn. Khi đó chỉ mình mũi tên lực cản phải bằng lực, và $\delta = \pi/2$.

## Đơn vị độ giãn tĩnh

Một lực $F_0$ giữ yên làm lò xo giãn một đoạn $F_0/k$. Hãy đo biên độ theo đơn vị [độ giãn tĩnh]{.idx} này, và đo tần số theo đơn vị $\omega_0$, với $u = \omega/\omega_0$. Vì $F_0/m = \omega_0^2F_0/k$ và $\gamma = \omega_0/Q$, @eq:rsn-amplitude và @eq:rsn-lag trở thành
$$ \frac{A}{F_0/k} = \frac{1}{\sqrt{(1 - u^2)^2 + u^2/Q^2}} , \qquad \tan\delta = \frac{u/Q}{1 - u^2} . $$ {#eq:rsn-scaled}
Chỉ có $u$ và $Q$ xuất hiện. Mọi dao động tử cưỡng bức có cùng $Q$, dù là một cây cầu, một tinh thể thạch anh hay một chiếc ô tô trên lò xo của nó, đều có cùng các đường cong theo các đơn vị này.

::: example ex:rsn-near-resonance (Một vật được cưỡng bức gần cộng hưởng)
Một vật $\qty{0.50}{kg}$ gắn vào lò xo có $k = \qty{20}{N/m}$ có $Q = 10$. Một động cơ tác dụng lên nó lực cưỡng bức có $F_0 = \qty{0.10}{N}$ ở $\omega = 1{,}1\,\omega_0$. Tìm biên độ và độ trễ của trạng thái ổn định.

Với $k = \qty{20}{N/m}$ và $m = \qty{0.50}{kg}$, tần số riêng là $\omega_0 = \sqrt{k/m} = \qty{6.32}{rad/s}$, nên $\omega = \qty{6.96}{rad/s}$. Độ giãn tĩnh là $F_0/k = \qty{5.0}{mm}$. Với $u = 1{,}1$, $1 - u^2 = -0{,}21$ và $u/Q = 0{,}11$, nên theo @eq:rsn-scaled
$$ \frac{A}{F_0/k} = \frac{1}{\sqrt{0.0441 + 0.0121}} = 4.22 , \qquad A = 4.22 \times \qty{5.0}{mm} = \qty{21}{mm} . $$
Tang của độ trễ là $0{,}11/(-0{,}21) = -0{,}524$, và $\delta$ nằm giữa $90^\circ$ và $180^\circ$, nên $\delta = 180^\circ - 27{,}6^\circ = 152^\circ$. Vật dịch chuyển xa gấp bốn lần độ giãn tĩnh, và gần như ngược pha với lực: nó ở bên trái khi lực đẩy sang phải lớn nhất.
:::

::: check chk:rsn-driven
1. Chứng tỏ rằng $z = \tilde{x}e^{i\omega t}$ có $\dot{z} = i\omega z$, và $\tilde{x}$ của @eq:rsn-complex-amplitude có đơn vị độ dài.
2. Với $Q = 4$, tìm $A/(F_0/k)$ và $\delta$ ở $\omega = 0{,}5\,\omega_0$, $\omega_0$ và $2\omega_0$.
3. Một lực cưỡng bức được bật lên khi vật đang đứng yên. Sau khi phần ban đầu đã tắt, chuyển động có phụ thuộc vào việc vật bắt đầu từ trạng thái nghỉ hay đang chuyển động không?
:::
