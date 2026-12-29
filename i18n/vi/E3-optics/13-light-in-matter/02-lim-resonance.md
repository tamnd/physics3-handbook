---
title: Tán sắc và hấp thụ gần cộng hưởng
source: content/E3-optics/13-light-in-matter/02-lim-resonance.md
source_hash: "89343e78"
translator: agent
reviewed_by: ""
---

Ở xa cộng hưởng, electron gắn với lò xo dao động đồng bộ với trường, và vật trong suốt. Gần cộng hưởng, biên độ dao động tăng lên và trễ pha, và electron lấy năng lượng của sóng. Khi đó chiết suất và ánh sáng ra sao? Mục này giữ lại sự tắt dần, tìm ra rằng chiết suất trở thành một số phức, rồi đọc ý nghĩa của cả hai phần của nó.

## Hai phần của độ cảm điện

Gần cộng hưởng, số hạng $\mathrm{i}\gamma\omega$ trong @eq:lim-chi trở nên đáng kể, và $\chi$ là số phức. Nhân cả tử và mẫu của nó với $\omega_0^2 - \omega^2 - \mathrm{i}\gamma\omega$, số phức liên hợp của mẫu. Mẫu số trở thành số thực
$$ D = \left(\omega_0^2 - \omega^2\right)^2 + \gamma^2\omega^2 , $$
cũng chính là $D$ của M2 (@eq:rsn-amplitude). Viết $\chi = \chi' - \mathrm{i}\chi''$, với $\chi'$ và $\chi''$ là số thực. Khi đó
$$ \chi' = \frac{\omega_\mathrm{p}^2\left(\omega_0^2 - \omega^2\right)}{D} , \qquad \chi'' = \frac{\omega_\mathrm{p}^2\,\gamma\omega}{D} . $$ {#eq:lim-chi-parts}
Phần thực $\chi'$ là phần của vectơ phân cực dao động đồng bộ với trường, hoặc ngược pha với trường. Nó đổi dấu ở cộng hưởng. Phần $\chi''$ là phần trễ một phần tư chu kì so với trường. Nó dương ở mọi tần số, và chỉ lớn khi gần $\omega_0$.

## Chiết suất phức

Khi $\chi$ là số phức, $\sqrt{1 + \chi}$ cũng là số phức. Viết nó dưới dạng **chiết suất phức**
$$ \tilde{n} = \sqrt{1 + \chi} = n - \mathrm{i}\kappa , $$ {#eq:lim-complex-index}
với $n$ và $\kappa$ là số thực. Phần thực $n$ là chiết suất của các chương trước. Phần ảo, mang dấu trừ, là hệ số tắt $\kappa$. Ở Chương 1, chữ $\kappa$ chỉ hằng số điện môi. Từ đây trở đi nó chỉ hệ số tắt, như trong E4 và F4 (@eq:ctr-index).

::: derivation der:lim-n-kappa (Hai phần của chiết suất)
Bình phương @eq:lim-complex-index: $(n - \mathrm{i}\kappa)^2 = n^2 - \kappa^2 - 2\mathrm{i}n\kappa$. Biểu thức này bằng $1 + \chi' - \mathrm{i}\chi''$. Hai số phức bằng nhau khi phần thực bằng nhau và phần ảo bằng nhau:
$$ n^2 - \kappa^2 = 1 + \chi' , \qquad 2n\kappa = \chi'' . $$ {#eq:lim-n-kappa}
:::

$\kappa$ tác động lên sóng như thế nào? Một sóng truyền dọc theo $z$ trong vật chiết suất $n$ có dạng $\tilde{E}_0\,\mathrm{e}^{\mathrm{i}(\omega t - nk_0z)}$, với $k_0 = \omega/c = 2\pi/\lambda$ là số sóng trong chân không. Thay $n$ bằng $\tilde{n}$. Số mũ trở thành $\mathrm{i}\omega t - \mathrm{i}nk_0z - \kappa k_0z$, nên
$$ E = \tilde{E}_0\,\mathrm{e}^{-\kappa k_0z}\,\mathrm{e}^{\mathrm{i}(\omega t - nk_0z)} . $$ {#eq:lim-damped-wave}
Thừa số thứ hai là sóng của các chương trước, với tốc độ $c/n$. Thừa số thứ nhất làm biên độ giảm dần theo độ sâu (@fig:lim-decay). Biên độ giảm còn $1/\mathrm{e}$ sau độ sâu $1/(\kappa k_0) = \lambda/(2\pi\kappa)$.

Độ rọi năng lượng tỉ lệ với bình phương biên độ, nên nó giảm theo $\mathrm{e}^{-2\kappa k_0z}$. Viết hàm này dưới dạng $\mathrm{e}^{-\alpha_\mathrm{a}z}$, với hệ số hấp thụ
$$ \alpha_\mathrm{a} = 2\kappa k_0 = \frac{4\pi\kappa}{\lambda} . $$ {#eq:lim-alpha}
Độ rọi năng lượng giảm còn $1/\mathrm{e}$ sau độ sâu $1/\alpha_\mathrm{a}$. Trong cả hai công thức, $\lambda$ là bước sóng trong chân không.

::: figure fig:lim-decay {fig=e3-13-decay width=1}
Một sóng trong vật hấp thụ có $n = 1{,}5$ và $\kappa = 0{,}05$, theo @eq:lim-damped-wave. Trường tại một thời điểm được vẽ theo độ sâu, tính bằng đơn vị bước sóng trong chân không $\lambda$. Đường bao của nó (nét đứt) giảm còn $1/\mathrm{e}$ sau $\lambda/(2\pi\kappa) = 3{,}2\lambda$. Các đỉnh sóng cách nhau $\lambda/n$, như trong vật trong suốt.
:::

Những sách viết sóng dưới dạng $\mathrm{e}^{-\mathrm{i}\omega t}$, như Jackson [@jackson1999], viết $\tilde{n} = n + \mathrm{i}\kappa$. Vật lí vẫn như nhau, và trong cả hai cách viết, $\kappa$ đều dương trong vật hấp thụ.

## Chất khí loãng gần vạch phổ

Trong chất khí, $|\chi|$ nhỏ, kể cả ở vạch. Khi đó $\sqrt{1 + \chi} \approx 1 + \chi/2$, và @eq:lim-complex-index cho
$$ n - 1 = \frac{\chi'}{2} , \qquad \kappa = \frac{\chi''}{2} . $$ {#eq:lim-dilute}
Hệ thức thứ nhất chính là @eq:lim-dilute-index của lớp mỏng. Bây giờ xét sát vạch, nơi $\omega$ chỉ khác $\omega_0$ một phần nhỏ. Gọi hiệu đó là $\Delta = \omega_0 - \omega$, dương ở phía đỏ của vạch.

::: derivation der:lim-line (Chiết suất gần một vạch)
Phân tích $\omega_0^2 - \omega^2 = (\omega_0 - \omega)(\omega_0 + \omega)$. Sát vạch, $\omega_0 + \omega \approx 2\omega_0$, nên $\omega_0^2 - \omega^2 \approx 2\omega_0\Delta$. Trong số hạng tắt dần, $\gamma\omega \approx \gamma\omega_0$. Vậy
$$ D \approx 4\omega_0^2\Delta^2 + \gamma^2\omega_0^2 = \omega_0^2\left(4\Delta^2 + \gamma^2\right) . $$
Thay các biểu thức này vào @eq:lim-chi-parts, rồi chia đôi kết quả như @eq:lim-dilute:
$$ \kappa = \frac{\omega_\mathrm{p}^2}{2\omega_0}\,\frac{\gamma}{4\Delta^2 + \gamma^2} , \qquad n - 1 = \frac{\omega_\mathrm{p}^2}{\omega_0}\,\frac{\Delta}{4\Delta^2 + \gamma^2} . $$
Tại vạch, $\Delta = 0$, hệ số tắt có giá trị lớn nhất, $\kappa_\mathrm{max} = \omega_\mathrm{p}^2/(2\omega_0\gamma)$. Viết theo giá trị này,
$$ \kappa = \kappa_\mathrm{max}\,\frac{\gamma^2}{4\Delta^2 + \gamma^2} , \qquad n - 1 = \kappa_\mathrm{max}\,\frac{2\gamma\Delta}{4\Delta^2 + \gamma^2} . $$ {#eq:lim-line}
:::

@fig:lim-line vẽ cả hai. Hệ số tắt có dạng Lorentz, cũng là dạng của đường cong công suất ở M2 (@eq:rsn-lorentzian). Nó giảm còn một nửa giá trị đỉnh tại $\Delta = \pm\gamma/2$, nên độ rộng toàn phần ở nửa chiều cao bằng $\gamma$, như trong @eq:rsn-width.

Chiết suất có dạng khác. Đạo hàm của $\Delta/(4\Delta^2 + \gamma^2)$ theo $\Delta$ là $(\gamma^2 - 4\Delta^2)/(4\Delta^2 + \gamma^2)^2$. Đạo hàm này bằng không tại $\Delta = \pm\gamma/2$, nên các cực trị nằm ở đó. Tại đó @eq:lim-line cho $n - 1 = \pm\kappa_\mathrm{max}/2$. Ở phía đỏ của vạch chiết suất được nâng lên, còn ở phía lam nó bị hạ xuống.

::: figure fig:lim-line {fig=e3-13-line width=1}
Chiết suất và hệ số tắt gần một vạch của chất khí loãng, theo @eq:lim-line. Trục ngang là $(\omega - \omega_0)/\gamma$, nên phía đỏ của vạch nằm bên trái. Cả hai đại lượng tính theo đơn vị $\kappa_\mathrm{max}$. Hệ số tắt (nét đứt) có dạng Lorentz với độ rộng toàn phần $\gamma$. Chiết suất trừ 1 (nét liền) có các cực trị $\pm\kappa_\mathrm{max}/2$ tại các điểm nửa chiều cao của đường hấp thụ. Giữa hai điểm đó (vùng tô), $n$ giảm khi $\omega$ tăng.
:::

Ở xa vạch, $n$ tăng theo tần số. Đó là **tán sắc thường**, trường hợp của thủy tinh trong vùng nhìn thấy và của @der:lim-index-grows. Giữa $\Delta = \gamma/2$ và $\Delta = -\gamma/2$, chiết suất giảm khi tần số tăng. Đó là **tán sắc dị thường**. Dải của nó trùng đúng với dải trong đó $\kappa$ lớn hơn một nửa giá trị đỉnh. Vì vậy tán sắc dị thường chỉ xảy ra ở nơi vật hấp thụ mạnh, và đó là lí do hiếm khi thấy được nó.

Bây giờ hãy trả lời câu hỏi của @fig:lim-predict. Ánh sáng hơi lệch về phía đỏ của vạch gặp chiết suất lớn hơn chiết suất của chất khí ở xa vạch. Nó bị lệch nhiều hơn phần còn lại của quang phổ. Ánh sáng hơi lệch về phía lam gặp chiết suất nhỏ hơn 1, nên nó bị lệch về phía ngược lại, hướng về đỉnh lăng kính. Trên màn, các màu ở hai bên vạch bị đẩy ra xa theo hai chiều ngược nhau. Ánh sáng đúng ở vạch bị chất khí hấp thụ.

::: example ex:lim-gas-line (Một chất khí mẫu có vạch vàng)
Một chất khí mẫu có $N_\mathrm{e} = \qty{1.0e20}{m^{-3}}$ electron tham gia vào một vạch duy nhất ở $\lambda_0 = \qty{589.0}{nm}$, với hệ số tắt dần $\gamma = \qty{1.0e10}{s^{-1}}$. Tìm $\kappa_\mathrm{max}$, độ sâu mà sau đó độ rọi năng lượng giảm còn $1/\mathrm{e}$ tại vạch, và giá trị lớn nhất của $n - 1$. Sau đó tìm $n - 1$ và $\kappa$ cho ánh sáng lệch \qty{1}{nm} về phía đỏ của vạch.

*Lời giải.* Các hằng số của chất khí là
$$ \omega_\mathrm{p}^2 = \frac{N_\mathrm{e}e^2}{\varepsilon_0m_\mathrm{e}} = \qty{3.18e23}{s^{-2}} , \qquad \omega_0 = \frac{2\pi c}{\lambda_0} = \qty{3.198e15}{s^{-1}} . $$
Tại vạch
$$ \kappa_\mathrm{max} = \frac{\omega_\mathrm{p}^2}{2\omega_0\gamma} = 4.98 \times 10^{-3} . $$
Theo @eq:lim-alpha, độ rọi năng lượng giảm còn $1/\mathrm{e}$ sau $1/\alpha_\mathrm{a} = \lambda_0/(4\pi\kappa_\mathrm{max}) = \qty{9.4}{\mu m}$. Giá trị lớn nhất của $n - 1$ là $\kappa_\mathrm{max}/2 = 2{,}49 \times 10^{-3}$.

Tính theo bước sóng, độ rộng toàn phần $\gamma$ của vạch là $\lambda_0^2\gamma/(2\pi c) = \qty{0.0018}{nm}$. Ánh sáng ở $\lambda = \qty{590.0}{nm}$ có $\Delta = \omega_0 - 2\pi c/\lambda = \qty{5.42e12}{s^{-1}}$, gấp hơn năm trăm lần $\gamma$. Khi đó $4\Delta^2$ lớn hơn nhiều so với $\gamma^2$, và @eq:lim-line cho
$$ n - 1 \approx \frac{\omega_\mathrm{p}^2}{4\omega_0\Delta} = 4.6 \times 10^{-6} , \qquad \kappa \approx \kappa_\mathrm{max}\,\frac{\gamma^2}{4\Delta^2} = 4.2 \times 10^{-9} . $$
Với ánh sáng này, độ rọi năng lượng chỉ giảm còn $1/\mathrm{e}$ sau $\lambda/(4\pi\kappa) = \qty{11}{m}$.

*Kiểm tra.* Ở xa vạch, $n - 1$ giảm theo $1/\Delta$, còn $\kappa$ giảm theo $1/\Delta^2$. Vì vậy ở cách vạch \qty{1}{nm}, chất khí trong suốt trên quãng dài hàng mét, trong khi $n - 1$ vẫn bằng khoảng hai phần nghìn giá trị lớn nhất của nó.
:::

Ví dụ cho thấy vì sao một vật trong suốt vẫn có thể làm lệch ánh sáng. Ở xa cộng hưởng, sự hấp thụ mất đi nhanh hơn nhiều so với độ thay đổi của chiết suất. Trong vùng nhìn thấy, thủy tinh ở xa mọi cộng hưởng của nó, nên nó trong suốt, nhưng vẫn có $n - 1 \approx 0{,}5$.

## Vật đặc {#sec:lim-dense}

Trong chất rắn hay chất lỏng, $\chi$ không nhỏ, và @eq:lim-dilute không còn đúng. Khi đó hãy giải chính xác @eq:lim-n-kappa. Bình phương hai phương trình rồi cộng lại. Vế trái cho $(n^2 - \kappa^2)^2 + 4n^2\kappa^2 = (n^2 + \kappa^2)^2$, nên
$$ n^2 + \kappa^2 = \sqrt{\left(1 + \chi'\right)^2 + \chi''^2} . $$
Cộng $n^2 - \kappa^2 = 1 + \chi'$ vào biểu thức này, rồi trừ nó đi, và chia đôi:
$$ n^2 = \frac{\sqrt{\left(1 + \chi'\right)^2 + \chi''^2} + 1 + \chi'}{2} , \qquad \kappa^2 = \frac{\sqrt{\left(1 + \chi'\right)^2 + \chi''^2} - 1 - \chi'}{2} . $$ {#eq:lim-dense}

@fig:lim-complex-index vẽ $n$ và $\kappa$ cho một cộng hưởng mạnh và rộng. Dạng đồ thị giống dạng của vạch trong chất khí loãng, nhưng bị lệch về một phía. Chiết suất lên cao hơn hẳn 1 dưới cộng hưởng và xuống thấp hơn hẳn 1 trên cộng hưởng. Hệ số tắt đạt đỉnh hơi cao hơn $\omega_0$ một chút. Trên cộng hưởng có một dải trong đó $1 + \chi' < 0$. Ở đó $n$ nhỏ và $\kappa$ lớn, nên vật phản xạ phần lớn ánh sáng, như @eq:frs-normal-rt đã làm với chiết suất thực. Với chiết suất phức, độ phản xạ khi ánh sáng từ không khí tới vuông góc trở thành $R = |(\tilde{n} - 1)/(\tilde{n} + 1)|^2$.

::: figure fig:lim-complex-index {fig=e3-13-complex-index width=1 interactive=lim-oscillator}
Một vật đặc có một cộng hưởng, $\omega_\mathrm{p} = 0{,}6\,\omega_0$ và $\gamma = 0{,}1\,\omega_0$, theo @eq:lim-dense. (a) Chiết suất $n$ (nét liền) và hệ số tắt $\kappa$ (nét đứt). Ở xa phía dưới cộng hưởng, $n = \sqrt{1{,}36} = 1{,}17$. Chiết suất tăng tới 1,80 ở $0{,}96\,\omega_0$ và giảm còn 0,42 ở $1{,}14\,\omega_0$, còn $\kappa$ đạt đỉnh 1,28 gần $1{,}02\,\omega_0$. (b) Độ phản xạ khi ánh sáng từ không khí tới vuông góc. Nó tăng từ 0,01 lên 0,32 trong dải nằm trên cộng hưởng. Trong hình động, hãy thay đổi $\omega_\mathrm{p}$ và $\gamma$ để thấy dải phản xạ rộng ra và các đỉnh nhọn lên.
:::

Khi $\gamma$ tiến tới không, dải này trải từ $\omega_0$ đến $\sqrt{\omega_0^2 + \omega_\mathrm{p}^2}$, tức dải xám của @fig:lim-n-squared. Ở đó $\tilde{n}$ là số thuần ảo, và một bài tập sẽ chỉ ra rằng toàn bộ ánh sáng bị phản xạ. Khi có tắt dần, dải này chỉ phản xạ một phần ánh sáng, phần còn lại bị hấp thụ ở gần bề mặt.

## Hấp thụ và tán sắc luôn đi cùng nhau

Electron chỉ lấy năng lượng của sóng qua phần dao động trễ một phần tư chu kì so với trường. M2 đã tìm công suất trung bình mà một dao động tử cưỡng bức nhận từ lực cưỡng bức (@eq:rsn-power). Với biên độ lực $eE_0$ và $N_\mathrm{e}$ electron trên một đơn vị thể tích, công suất trung bình bị hấp thụ trên một đơn vị thể tích là
$$ p = N_\mathrm{e}\,\frac{e^2E_0^2}{2m_\mathrm{e}}\,\frac{\gamma\omega^2}{D} = \frac{1}{2}\varepsilon_0\omega E_0^2\,\frac{\omega_\mathrm{p}^2\gamma\omega}{D} = \frac{1}{2}\varepsilon_0\omega\chi''E_0^2 . $$ {#eq:lim-absorbed}
Bước thứ hai dùng $N_\mathrm{e}e^2/m_\mathrm{e} = \varepsilon_0\omega_\mathrm{p}^2$ từ @eq:lim-chi, và bước thứ ba dùng @eq:lim-chi-parts. Vậy $\chi''$ đo sự hấp thụ, cũng như $\chi'$ đo độ lệch của tia sáng.

Cả hai phần đều đến từ một hàm duy nhất $\chi(\omega)$, nên chúng ràng buộc với nhau. F4 chỉ ra rằng ràng buộc này đúng với mọi vật, không chỉ với electron gắn với lò xo. Các hệ thức Kramers-Kronig cho $\chi'$ ở mỗi tần số từ $\chi''$ ở mọi tần số (@sec:ctr-kramers-kronig). Một vật làm lệch ánh sáng ở một tần số nào đó thì phải hấp thụ ở một tần số khác. Thủy tinh trong suốt trong vùng nhìn thấy, nhưng chiết suất của nó ở đó bằng 1,5 vì nó hấp thụ trong vùng tử ngoại và vùng hồng ngoại.

@fig:lim-window ghép các phần lại cho một loại thủy tinh thật. Trong cửa sổ giữa các cộng hưởng tử ngoại và hồng ngoại, chiết suất giảm chậm theo bước sóng. Đó là tán sắc thường, và nó tạo ra các màu của lăng kính. Ở mỗi mép cửa sổ có một dải hấp thụ, với tán sắc dị thường bên trong. Mép ở phía tử ngoại góp phần giúp kính cửa sổ chặn phần lớn tia tử ngoại gây bỏng da. @sec:lim-prism-lab đo cửa sổ này bằng lăng kính, và @sec:lim-absorption bằng định luật Beer-Lambert.

::: figure fig:lim-window {fig=e3-13-window width=1}
Thủy tinh nằm giữa các cộng hưởng của nó. Chiết suất của N-BK7 (nét liền) và hệ số tắt của nó (nét đứt) theo bước sóng trên trục logarit, từ ba số hạng của công thức SCHOTT. Mỗi số hạng được thêm tắt dần để vẽ các cộng hưởng, ở \qty{77}{nm}, \qty{141}{nm} và \qty{10.2}{\mu m}. Độ lớn của tắt dần được chọn cho hình vẽ, và gần các cộng hưởng các đường cong chỉ là mô hình. Giữa các cộng hưởng, trong khoảng mà SCHOTT đã đo (có đánh dấu), chiết suất khớp với công thức đo được trong phạm vi 0,003. Vùng nhìn thấy (tô màu) nằm trong một cửa sổ rộng của tán sắc thường.
:::

::: check chk:lim-resonance
1. Một vật có $\kappa = 1{,}0 \times 10^{-3}$ ở \qty{500}{nm}. Sau độ sâu bao nhiêu thì độ rọi năng lượng giảm còn $1/\mathrm{e}$?
2. Một vạch khí có độ rộng toàn phần $\gamma$. Tán sắc dị thường xảy ra trên dải tần số nào?
3. Thủy tinh hầu như không hấp thụ ánh sáng nhìn thấy. Vì sao chiết suất của nó trong vùng nhìn thấy không gần bằng 1?
4. Trong @ex:lim-gas-line, $n - 1$ và $\kappa$ thay đổi theo những hệ số nào khi ánh sáng dời từ cách vạch \qty{1}{nm} ra cách vạch \qty{2}{nm}?
:::
