---
title: Công suất và độ rộng của một cộng hưởng
source: content/M2-oscillations-and-waves/03-resonance/04-rsn-power.md
source_hash: "8d426eb1"
translator: agent
reviewed_by: ""
---

Vặn núm một chiếc radio cũ, bạn nghe rõ một đài trong khi các đài bên cạnh im lặng. Một dao động tử có thể chọn tần số của nó sắc nét đến đâu? Để độ sắc nét ấy thành một con số, ta theo dõi năng lượng. Một dao động tử cưỡng bức ở trạng thái ổn định không nhận thêm cũng không mất năng lượng sau mỗi chu kì. Bao nhiêu năng lượng lực cưỡng bức đưa vào thì lực cản lấy ra bấy nhiêu. Trong mục này, ta tìm lượng năng lượng đó, và từ đó tìm độ rộng của cộng hưởng.

## Công suất trung bình

::: derivation der:rsn-mean-power (Công suất trung bình của lực cưỡng bức)
Lực cưỡng bức sinh công với tốc độ $P = Fv$. Ở trạng thái ổn định $x = A\cos(\omega t - \delta)$, nên $v = -\omega A\sin(\omega t - \delta)$. Khai triển sin của một hiệu:
$$ P = -F_0\omega A\cos\omega t\left(\sin\omega t\cos\delta - \cos\omega t\sin\delta\right) . $$
Trong một chu kì, giá trị trung bình của $\cos\omega t\sin\omega t$ là 0 và của $\cos^2\omega t$ là $\tfrac12$, nên
$$ \langle P\rangle = \tfrac12F_0\omega A\sin\delta . $$ {#eq:rsn-power-lag}
Chỉ phần chuyển động trễ sau lực một phần tư chu kì, tức là cùng pha với vận tốc, mới lấy năng lượng từ lực cưỡng bức. Phần cùng pha với lực nhận năng lượng trong một nửa chu kì và trả lại nó trong nửa kia. Dưới và trên cộng hưởng, $\sin\delta$ nhỏ, và lực cưỡng bức chủ yếu đẩy lò xo hay khối lượng qua lại mà không sinh công thực.

Trong @fig:rsn-phasor, cạnh lực cản của tam giác là $\gamma\omega A$ và cạnh lực là $F_0/m$, nên $\sin\delta = m\gamma\omega A/F_0$. Khi đó @eq:rsn-power-lag trở thành $\langle P\rangle = \tfrac12m\gamma\omega^2A^2 = \tfrac12b\omega^2A^2$. Đây là giá trị trung bình của $bv^2$, tốc độ mà lực cản biến năng lượng thành nhiệt (@eq:dmp-energy-rate). Công suất vào bằng công suất ra, và điều đó phải như vậy. Với $A$ từ @eq:rsn-amplitude,
$$ \langle P\rangle = \frac{F_0^2}{2m}\,\frac{\gamma\omega^2}{(\omega_0^2 - \omega^2)^2 + \gamma^2\omega^2} . $$ {#eq:rsn-power}
:::

::: lean der:rsn-mean-power
Lean kiểm tra phép suy ra này với $\gamma \ne 0$, $\omega \ne 0$ và $m \ne 0$, và với mọi $F_0$ và $\omega_0$. Nó lấy trạng thái ổn định $x = \operatorname{Re}(\tilde{x}e^{i\omega t})$, với $\tilde{x}$ từ @eq:rsn-complex-amplitude, và công suất $F_0\cos\omega t\,\dot x$. Với tích phân của Mathlib trong một chu kì từ một thời điểm đầu $t_0$ bất kì, nó chỉ ra rằng công suất trung bình là @eq:rsn-power. Lean cũng kiểm tra @der:rsn-half-power với $\gamma > 0$ và $\omega_0 \ne 0$. Nó chỉ ra rằng hai giá trị $\omega_\pm$ của @eq:rsn-half-power đều dương, $\omega_+$ là một nghiệm của $\omega^2 - \gamma\omega - \omega_0^2 = 0$ và $\omega_-$ là một nghiệm của $\omega^2 + \gamma\omega - \omega_0^2 = 0$, và mỗi nghiệm của hai phương trình bậc hai đó có $(\omega_0^2 - \omega^2)^2 = \gamma^2\omega^2$. Nó cũng chỉ ra $\omega_+ - \omega_- = \gamma$ và $\omega_+\omega_- = \omega_0^2$.
:::

Chia cả tử và mẫu cho $\omega^2$. Mẫu số trở thành $(\omega_0^2/\omega - \omega)^2 + \gamma^2$, nhỏ nhất, bằng $\gamma^2$, đúng tại $\omega = \omega_0$. Vậy công suất đạt đỉnh tại tần số riêng với mọi $Q$, với
$$ P_\mathrm{max} = \frac{F_0^2}{2m\gamma} = \frac{F_0^2}{2b} . $$ {#eq:rsn-power-max}
Lực cản càng nhỏ thì đỉnh càng cao. Một lực cưỡng bức ở $\omega_0$ cung cấp năng lượng cho dao động tử cho tới khi biên độ của nó đủ lớn để lực cản lấy đi công suất đó, và với $b$ nhỏ thì cần một biên độ lớn.

## Các điểm nửa công suất

::: derivation der:rsn-half-power (Các tần số nửa công suất)
@fig:rsn-power vẽ $\langle P\rangle/P_\mathrm{max}$ với $Q = 5$. Theo @eq:rsn-power, tỉ số này là
$$ \frac{\langle P\rangle}{P_\mathrm{max}} = \frac{\gamma^2\omega^2}{(\omega_0^2 - \omega^2)^2 + \gamma^2\omega^2} , $$
và nó bằng $\tfrac12$ khi $(\omega_0^2 - \omega^2)^2 = \gamma^2\omega^2$, tức là khi $\omega_0^2 - \omega^2 = \pm\gamma\omega$. Mỗi dấu cho phương trình bậc hai $\omega^2 \pm \gamma\omega - \omega_0^2 = 0$, có một nghiệm dương:
$$ \omega_\pm = \sqrt{\omega_0^2 + \frac{\gamma^2}{4}} \pm \frac{\gamma}{2} . $$ {#eq:rsn-half-power}
Các căn bậc hai triệt tiêu nhau trong hiệu, nên độ rộng toàn phần của đường cong công suất ở nửa độ cao của nó là
$$ \Delta\omega = \omega_+ - \omega_- = \gamma = \frac{\omega_0}{Q} . $$ {#eq:rsn-width}
:::

Kết quả này chính xác, với mọi $Q$. Tại hai điểm đó $\tan\delta = \gamma\omega/(\omega_0^2 - \omega^2) = \pm1$, nên độ trễ là $45^\circ$ ở $\omega_-$ và $135^\circ$ ở $\omega_+$, hai chấm của @fig:rsn-lag.

::: figure fig:rsn-power {fig=m2-03-power width=1}
Công suất trung bình mà lực cưỡng bức truyền cho vật, theo đơn vị giá trị đỉnh $P_\mathrm{max} = F_0^2/2b$ của nó, theo $\omega/\omega_0$ với $Q = 5$. Đỉnh nằm đúng tại $\omega_0$. Công suất bằng một nửa giá trị đỉnh ở $\omega_- = 0{,}905\,\omega_0$ và $\omega_+ = 1{,}105\,\omega_0$, nơi độ trễ là $45^\circ$ và $135^\circ$. Hai điểm này cách nhau $\gamma = \omega_0/Q$.
:::

::: definition def:rsn-width (Độ rộng của một cộng hưởng)
**Độ rộng cộng hưởng** là độ rộng toàn phần $\Delta\omega$ của đường cong [công suất trung bình]{.idx key="công suất!trung bình, của dao động tử cưỡng bức"} theo tần số cưỡng bức, đo giữa hai điểm mà tại đó công suất bằng một nửa giá trị đỉnh. Với một dao động tử có lực cản bậc nhất, nó bằng $\Delta\omega = \gamma = \omega_0/Q$, nên
$$ Q = \frac{\omega_0}{\Delta\omega} = \frac{f_0}{\Delta f} . $$ {#eq:rsn-q-width}
:::

Điều này cho một cách thứ hai để đo $Q$. Chương 2 đo nó từ dao động tắt dần tự do, bằng cách đếm số lần dao động. Ở đây ta cưỡng bức dao động tử ở một dải tần số, tìm đỉnh công suất của nó và [hai điểm mà tại đó công suất lớn bằng một nửa]{.idx key="điểm nửa công suất"}, rồi chia. Hai cách phải cho cùng kết quả, vì cả hai đều đo cùng một $\gamma$. Bài thực hành của chương này làm cả hai cách với một chiếc li rượu thủy tinh.

E1, Chương 11, đã tìm ra cùng độ rộng đó cho một mạch RLC nối tiếp, $\Delta\omega = R/L = \omega_0/Q$. Chương đó viết $\gamma$ cho $R/2L$, tốc độ giảm của biên độ, và các điểm nửa công suất của nó có dạng $\sqrt{\omega_0^2 + \gamma^2} \pm \gamma$. $\gamma$ của ta là tốc độ giảm của năng lượng, lớn gấp đôi, nên hai dạng là như nhau.

## Đường Lorentz

Gần một cộng hưởng nhọn, chỉ các tần số gần $\omega_0$ là quan trọng. Viết $\omega_0^2 - \omega^2 = (\omega_0 + \omega)(\omega_0 - \omega) \approx 2\omega_0(\omega_0 - \omega)$ và $\gamma\omega \approx \gamma\omega_0$. Khi đó
$$ \frac{\langle P\rangle}{P_\mathrm{max}} \approx \frac{(\gamma/2)^2}{(\omega - \omega_0)^2 + (\gamma/2)^2} . $$ {#eq:rsn-lorentzian}
Một đường cong có dạng này là một **đường Lorentz**. Nó đối xứng quanh $\omega_0$, giảm còn một nửa ở $\omega_0 \pm \gamma/2$, và ở xa đỉnh nó giảm theo $1/(\omega - \omega_0)^2$. Cùng dạng này mô tả một [vạch phổ]{.idx} của nguyên tử và đáp ứng của một mạch điều hưởng. @fig:rsn-lorentzian so sánh nó với đường cong chính xác. Với $Q = 10$, khó phân biệt hai đường; với $Q = 2$, đường chính xác nghiêng về bên phải, vì công suất giảm về không tại $\omega = 0$ nhưng chỉ giảm chậm ở tần số cao.

::: figure fig:rsn-lorentzian {fig=m2-03-lorentzian width=1}
Đường cong công suất chính xác của @eq:rsn-power (nét liền) và đường Lorentz của @eq:rsn-lorentzian (nét đứt). (a) Với $Q = 2$, hai đường khác nhau thấy rõ ở xa đỉnh. (b) Với $Q = 10$, chúng gần như trùng nhau. Chú ý thang khác nhau của hai trục tần số.
:::

## Độ rộng của đường cong biên độ

Độ rộng của @eq:rsn-width là độ rộng của đường cong công suất. Ta cũng có thể đo độ rộng của đường cong biên độ giữa hai điểm mà tại đó $A$ bằng $1/\sqrt{2}$ giá trị đỉnh, vì công suất tỉ lệ với $A^2$ nhân $\omega^2$. Với một cộng hưởng nhọn, thừa số $\omega^2$ hầu như không đổi trong phạm vi của đỉnh, và hai độ rộng trùng nhau. Với một cộng hưởng rộng thì không, như @fig:rsn-width cho thấy. Dưới $Q = 1{,}31$, biên độ không bao giờ giảm tới $1/\sqrt{2}$ giá trị đỉnh ở phía tần số thấp, vì nó bắt đầu ở $F_0/k$, lớn hơn mức đó, và độ rộng này không xác định. Độ rộng công suất là chính xác với mọi $Q$, nên ta dùng nó để định nghĩa $Q$.

::: figure fig:rsn-width {fig=m2-03-width width=0.8}
Độ rộng toàn phần của một cộng hưởng, theo đơn vị $\omega_0$, theo $1/Q$. Độ rộng của đường cong công suất ở nửa đỉnh đúng bằng $\gamma = \omega_0/Q$ (đường liền). Độ rộng của đường cong biên độ ở $1/\sqrt{2}$ đỉnh (nét đứt) trùng với nó khi $Q$ lớn và tăng nhanh hơn khi $Q$ nhỏ. Nó kết thúc ở $Q = 1{,}31$, nơi phía tần số thấp của đường cong biên độ không còn giảm tới mức đó.
:::

::: example ex:rsn-quartz (Âm thoa thạch anh của đồng hồ)
Một chiếc [đồng hồ thạch anh]{.idx} giữ nhịp thời gian bằng một [âm thoa thạch anh]{.idx} nhỏ có $f_0 = \qty{32768}{Hz}$, tức là $2^{15}$ héc, nên 15 lần chia đôi tần số cho một tiếng tích mỗi giây. [Blaauwgeers]{.idx key="Blaauwgeers, R."} và cộng sự đã đo cộng hưởng của các âm thoa như vậy [@blaauwgeers2007]. Trong chân không của vỏ kín, một âm thoa ở nhiệt độ phòng có độ rộng khoảng $\Delta f = \qty{1.2}{Hz}$. Khi vỏ được mở ra không khí trong phòng, độ rộng tăng lên khoảng $\qty{4.3}{Hz}$. Tìm $Q$ trong mỗi trường hợp, và thời gian $1/\gamma$ để năng lượng của âm thoa tự do giảm đi $e$ lần.

Theo @eq:rsn-q-width, $Q = 32768/1{,}2 = 2{,}7\times10^4$ trong chân không và $32768/4{,}3 = 7600$ trong không khí. Tốc độ giảm của năng lượng là $\gamma = \Delta\omega = 2\pi\Delta f$. Vậy $1/\gamma = 1/(2\pi\times\qty{1.2}{Hz}) = \qty{0.13}{s}$ trong chân không, và $\qty{37}{ms}$ trong không khí. Một cộng hưởng nhọn là điều một chiếc đồng hồ cần: âm thoa chỉ đáp lại một dải tần số hẹp quanh tần số của nó, và mạch của đồng hồ chạy theo đúng tần số ấy. Không khí lấy đi phần lớn năng lượng, vì thế âm thoa được đặt trong một vỏ kín đã hút hết không khí.
:::

::: simulation sim:rsn-driven (Một dao động tử cưỡng bức) {sim=driven}
Chương trình tích phân phương trình chuyển động bằng phương pháp Runge-Kutta bậc 4, với 200 bước trong mỗi chu kì, từ trạng thái nghỉ. Với mỗi tần số cưỡng bức, nó chạy cho tới khi quá trình quá độ đã tắt, rồi tìm biên độ, độ trễ và công suất trung bình của trạng thái ổn định. Chúng khớp với @eq:rsn-scaled và @eq:rsn-power tới vài phần trong $10^7$ phần. Chương trình tìm các điểm nửa công suất, và khoảng cách giữa chúng bằng $\omega_0/Q$ với mỗi $Q$. Bạn đặt $Q$ và tần số cưỡng bức, và thấy các đường cong đáp ứng của mục này và sự bắt đầu của chuyển động trong @sec:rsn-transients.
:::

::: check chk:rsn-power
1. Một lực cưỡng bức ở $\omega_0$ truyền cho một dao động tử công suất trung bình $\qty{2.0}{W}$. Hệ số cản tăng gấp đôi trong khi lực cưỡng bức không đổi. Công suất mới ở $\omega_0$ là bao nhiêu?
2. Một dao động tử có $f_0 = \qty{440}{Hz}$ và $Q = 200$. Giữa hai tần số nào thì nó nhận hơn một nửa công suất đỉnh?
3. Tại điểm nửa công suất $\omega_-$, biên độ nhỏ hơn giá trị của nó ở $\omega_0$ bao nhiêu lần, khi $Q$ lớn?
:::
