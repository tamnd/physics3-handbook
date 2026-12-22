---
title: Xung và vạch
source: content/F4-mathematical-methods-for-physics-ii/03-fourier-transform/02-ftr-pulses.md
source_hash: "06f820cd"
translator: agent
reviewed_by: ""
---

Ba xung bao quát phần lớn những gì vật lí cần: xung chữ nhật, một tín hiệu được bật lên rồi tắt đi; hàm Gauss, quả chuông trơn của một xung laser hay của một bó sóng; và hàm mũ tắt dần, ánh sáng của một nguyên tử sau khi nó bị kích thích. Biến đổi của một xung, đọc như lượng và pha của mỗi tần số mà xung chứa, là **phổ của xung**. Mục này tính ba phổ đó, và tìm thấy trong mỗi phổ cùng một sự đánh đổi giữa độ dài của xung và bề rộng của phổ của nó.

## Xung chữ nhật và hàm sinc

Một xung chữ nhật có độ cao $1$ và độ dài $\tau$, có tâm tại $t = 0$, có biến đổi đã tìm trong @ex:ftr-pulse-train,
$$ \tilde{f}(\omega) = \frac{2\sin(\omega\tau/2)}{\omega} = \tau\,\operatorname{sinc}\frac{\omega\tau}{2} , \qquad \operatorname{sinc}x = \frac{\sin x}{x} . $$ {#eq:ftr-rect}
Một số sách viết $\operatorname{sinc}x$ cho $\sin(\pi x)/(\pi x)$; cuốn sách này giữ dạng không có $\pi$. Tại $\omega = 0$ biến đổi bằng $\tau$, diện tích của xung, vì ở đó $e^{-i\omega t} = 1$. Nó giảm về không lần đầu tại $\omega\tau/2 = \pi$, tức tại tần số $1/\tau$, và lại bằng không tại mỗi bội nguyên của $1/\tau$. Giữa các không điểm nó dao động với các thùy giảm như $1/\omega$. Sự giảm này chậm vì xung chữ nhật nhảy bậc ở các mép của nó: một bước nhảy cần các tần số cao để dựng nên, và một xung trơn hơn có phổ giảm nhanh hơn.

Thùy chính giữa, từ $-2\pi/\tau$ tới $2\pi/\tau$, có bề rộng tỉ lệ nghịch với $\tau$. Giảm độ dài của xung đi một nửa thì phổ của nó rộng gấp đôi.

::: example ex:ftr-rectangle (Biến đổi của một xung chữ nhật 1 ms)
Một điện áp \qty{1.0}{V} được bật trong \qty{1.0}{ms}. Tìm biến đổi của nó tại $\omega = 0$, các tần số nơi biến đổi bằng không, và vị trí và độ lớn của thùy bên thứ nhất.

*Ước lượng.* Diện tích của xung là $\qty{1.0}{V} \times \qty{1.0}{ms} = \qty{1.0e-3}{V s}$, đó là $\tilde{f}(0)$. Phổ sẽ trải tới một tần số cỡ $1/\tau = \qty{1}{kHz}$.

*Lời giải.* Theo @eq:ftr-rect với $\tau = \qty{1.0}{ms}$, $\tilde{f}(0) = \qty{1.0e-3}{V s}$. Các không điểm nằm tại $\omega\tau/2 = n\pi$, tức tại các tần số $\omega/2\pi = n/\tau$: \qty{1}{kHz}, \qty{2}{kHz}, \qty{3}{kHz} và cứ thế, với $n \ne 0$. Các cực trị của $\sin x/x$ nằm ở nơi đạo hàm $(x\cos x - \sin x)/x^2$ của nó bằng không, tại $\tan x = x$. Nghiệm đầu tiên sau $0$ là $x = 4{,}493409$, tại đó $\sin x/x = -0{,}217234$. Vậy thùy bên thứ nhất nằm tại $\omega/2\pi = x/(\pi\tau) = \qty{1.430}{kHz}$, giữa hai không điểm đầu tiên nhưng không ở chính giữa, và giá trị của nó bằng $-0{,}217234$ lần đỉnh, $\qty{-2.17e-4}{V s}$. Trong $|\tilde{f}|^2$, đại lượng đo năng lượng trong một dải, thùy này chứa $0{,}047190$ của đỉnh, thấp hơn đỉnh $13{,}3$ đêxiben.

*Kiểm tra.* Theo phép nghịch đảo @eq:ftr-inverse tại $t = 0$, $(1/2\pi)\int\tau\operatorname{sinc}(\omega\tau/2)\,\mathrm{d}\omega$ phải cho độ cao $1$. Với $x = \omega\tau/2$ nó bằng $(1/2\pi)\,\tau\,(2/\tau)\int\sin x/x\,\mathrm{d}x = (1/\pi) \times \pi = 1$, với $\int_{-\infty}^{\infty}\sin x/x\,\mathrm{d}x = \pi$ (@exr:ftr-sinc-integral).
:::

::: figure fig:ftr-rect-sinc {fig=f4-03-rect-sinc width=1}
Xung của @ex:ftr-rectangle. (a) Một điện áp \qty{1.0}{V} trong \qty{1.0}{ms}, từ $t = \qty{-0.5}{ms}$ tới \qty{0.5}{ms}. (b) Biến đổi $\tilde{f}$ của nó, tính bằng \unit{ms} nhân \unit{V}, theo tần số $\omega/2\pi$ từ \qty{-4}{kHz} tới \qty{4}{kHz}: đỉnh $1{,}0$ tại $0$, các không điểm tại các bội nguyên của \qty{1}{kHz} (các chấm rỗng), và các thùy bên thứ nhất tại $\pm\qty{1.430}{kHz}$ với giá trị $-0{,}217$ (các chấm).
:::

## Hàm Gauss

Xung Gauss $f(t) = e^{-t^2/2\sigma^2}$ không có mép và không có thùy. Đó là dạng của một xung laser, của một bó sóng, và của độ tản mát của một phép đo. Biến đổi của nó lại là một hàm Gauss, và việc tính nó cho thấy một bước của Chương 2: một tích phân dọc trục thực được dời sang một đường thẳng song song.

::: example ex:ftr-gaussian (Biến đổi của một hàm Gauss, từng bước)
Tính biến đổi của $f(t) = e^{-t^2/2\sigma^2}$, và cho giá trị của nó tại $\omega = 0$ và tại $\omega = 1/\sigma$ với $\sigma = \qty{1.0}{ms}$.

*Ước lượng.* Xung rộng khoảng $2\sigma$, nên phổ của nó sẽ rộng khoảng $1/\sigma$ theo $\omega$. Tại $\omega = 0$ biến đổi là diện tích dưới xung, lớn hơn $2\sigma$ một chút.

*Lời giải.* Viết hai số mũ thành một và đưa về dạng bình phương đủ theo $t$:
$$ -\frac{t^2}{2\sigma^2} - i\omega t = -\frac{(t + i\sigma^2\omega)^2}{2\sigma^2} - \frac{\sigma^2\omega^2}{2} . $$
Số hạng cuối không phụ thuộc $t$ và ra khỏi tích phân:
$$ \tilde{f}(\omega) = e^{-\sigma^2\omega^2/2}\int_{-\infty}^{\infty}e^{-(t + i\sigma^2\omega)^2/2\sigma^2}\,\mathrm{d}t . $$
Với $z = t + i\sigma^2\omega$ tích phân chạy dọc đường thẳng $\operatorname{Im}z = \sigma^2\omega$, song song với trục thực. Hàm $e^{-z^2/2\sigma^2}$ giải tích trên toàn mặt phẳng, nên tích phân của nó quanh hình chữ nhật của @fig:ftr-gauss-path bằng không theo định lí Cauchy của @sec:ctr-paths. Trên hai cạnh ngắn, tại $\operatorname{Re}z = \pm R$, độ lớn của nó là $e^{-(R^2 - \sigma^4\omega^2)/2\sigma^2}$, tiến về không khi $R$ tăng, trong khi các cạnh giữ nguyên độ dài. Vậy tích phân dọc đường thẳng đã dời bằng tích phân dọc trục thực, tức tích phân Gauss (math3:N2):
$$ \int_{-\infty}^{\infty}e^{-x^2/2\sigma^2}\,\mathrm{d}x = \sigma\sqrt{2\pi} . $$
Do đó
$$ \tilde{f}(\omega) = \sigma\sqrt{2\pi}\,e^{-\sigma^2\omega^2/2} . $$ {#eq:ftr-gaussian}
Với $\sigma = \qty{1.0}{ms}$, $\tilde{f}(0) = \qty{2.506628}{ms}$. Tại $\omega = 1/\sigma = \qty{1000}{rad/s}$ biến đổi đã giảm theo thừa số $e^{-1/2} = 0{,}606531$, còn \qty{1.520347}{ms}.

*Kiểm tra.* Phép nghịch đảo @eq:ftr-inverse tại $t = 0$ là $(1/2\pi)\int\sigma\sqrt{2\pi}\,e^{-\sigma^2\omega^2/2}\,\mathrm{d}\omega = (1/2\pi)\,\sigma\sqrt{2\pi} \times \sqrt{2\pi}/\sigma = 1 = f(0)$.
:::

::: figure fig:ftr-gauss-path {fig=f4-03-gauss-path width=1}
Biến đổi của một hàm Gauss. (a) Mặt phẳng của $z = t + i\sigma^2\omega$ với $\sigma^2\omega = 1$: trục thực từ $-R$ tới $R$ và đường thẳng đã dời $\operatorname{Im}z = 1$ đi ngược lại (màu nhấn), nối với nhau bằng hai cạnh ngắn tại $\operatorname{Re}z = \pm R$ (nét đứt), với $R = 3$. Hàm $e^{-z^2/2}$ không có cực điểm, và tích phân quanh hình chữ nhật bằng không. (b) Xung $e^{-t^2/2\sigma^2}$ theo $t/\sigma$ (màu mực) và biến đổi của nó $\tilde{f}/(\sigma\sqrt{2\pi}) = e^{-\sigma^2\omega^2/2}$ theo $\sigma\omega$ (màu nhấn, nét đứt): cùng một quả chuông, nên hai đường cong nằm chồng lên nhau. Cả hai giảm còn $e^{-1/2} = 0{,}607$ của đỉnh tại $1$ (các chấm).
:::

Bề rộng của biến đổi là $1/\sigma$ khi bề rộng của xung là $\sigma$. Một xung \qty{1}{ms} có phổ rộng khoảng \qty{1000}{rad/s}, một xung \qty{1}{\mu s} có phổ rộng khoảng \qty{1e6}{rad/s}. Tích của hai bề rộng không phụ thuộc $\sigma$; @sec:ftr-widths tìm được rằng đó là tích nhỏ nhất mà một xung có thể có.

## Hàm mũ tắt dần và vạch Lorentz

Một nguyên tử bị kích thích tại $t = 0$ phát ra một sóng dao động với tần số $\omega_0$ của dịch chuyển của nó và tắt dần khi nguyên tử trở về trạng thái cơ bản. Viết sóng đó là
$$ f(t) = e^{-\gamma t}\,e^{i\omega_0 t} \quad \text{for } t \ge 0 , \qquad f(t) = 0 \quad \text{for } t < 0 , $$
với tốc độ tắt dần $\gamma$ của biên độ. Biến đổi của nó là tích phân của một hàm mũ:
$$ \tilde{f}(\omega) = \int_0^\infty e^{-(\gamma + i(\omega - \omega_0))t}\,\mathrm{d}t = \frac{1}{\gamma + i(\omega - \omega_0)} . $$ {#eq:ftr-decay}
Năng lượng mà sóng mang ở mỗi tần số biến thiên như
$$ |\tilde{f}(\omega)|^2 = \frac{1}{\gamma^2 + (\omega - \omega_0)^2} , $$ {#eq:ftr-lorentzian}
một vạch Lorentz có tâm tại $\omega_0$, dạng đã gặp trong @sec:ctr-residues. Nó giảm còn một nửa đỉnh tại $\omega - \omega_0 = \pm\gamma$, nên bề rộng toàn phần tại nửa cực đại của nó là $2\gamma$. Một sóng thực $e^{-\gamma t}\cos\omega_0 t$ có hai vạch như vậy, tại $\pm\omega_0$; với một nguyên tử, $\omega_0$ lớn gấp nhiều triệu lần $\gamma$, và hai vạch không chồng lên nhau.

::: figure fig:ftr-exp-lorentz {fig=f4-03-exp-lorentz width=1}
Một sự phân rã và vạch của nó. (a) Phần thực $e^{-\gamma t}\cos\omega_0 t$ của một sóng tắt dần (màu mực) nằm trong đường bao $\pm e^{-\gamma t}$ của nó (nét đứt), với $\omega_0 = 20\gamma$, theo $\gamma t$ từ $-1$ tới $5$; sóng bằng không trước $t = 0$. (b) Phổ năng lượng $|\tilde{f}|^2$ của nó, tính theo đơn vị đỉnh $1/\gamma^2$ của nó, theo $(\omega - \omega_0)/\gamma$ (màu nhấn): một hàm Lorentz có nửa cực đại tại $\pm 1$ (các chấm), nên bề rộng toàn phần của nó là $2\gamma$.
:::

Biến đổi @eq:ftr-decay là đáp ứng của Chương 2 ở một chỗ mới. Như một hàm của $\omega$ phức, nó có một cực điểm, tại $\omega = \omega_0 + i\gamma$, trong nửa mặt phẳng trên, và nó giải tích trong nửa mặt phẳng dưới, vì $f$ bằng không trước $t = 0$ (@sec:ctr-response). Phép biến đổi ngược @eq:ftr-inverse có thể tính bằng thặng dư: với $t > 0$ thừa số $e^{i\omega t}$ nhỏ trong nửa mặt phẳng trên, đường đi khép ở đó quanh cực điểm, và thặng dư trả lại $e^{-\gamma t}e^{i\omega_0 t}$; với $t < 0$ đường đi khép ở phía dưới, không quanh cực điểm nào, và cho không.

## Bề rộng của một vạch và thời gian sống của một trạng thái

Năng lượng của sóng biến thiên như $|f|^2 = e^{-2\gamma t}$, nên nó tắt dần với tốc độ $A = 2\gamma$, và trạng thái kích thích sống một thời gian trung bình $1/A$. Bề rộng toàn phần của vạch theo tần số góc là $2\gamma = A$:
$$ \Delta\omega_{1/2} = A = \frac{1}{\text{life of the state}} . $$ {#eq:ftr-natural-width}
Một trạng thái sống lâu cho một vạch hẹp, và một trạng thái phân rã nhanh cho một vạch rộng. Bề rộng này, chỉ do sự phân rã quyết định và không do gì khác, là bề rộng tự nhiên của vạch. Các đèn khí cho các vạch rộng hơn, vì các nguyên tử chuyển động làm dịch tần số theo hiệu ứng Doppler và các va chạm cắt ngắn các sóng (@exr:ftr-doppler).

::: example ex:ftr-sodium (Bề rộng của vạch D của natri)
Vạch D2 màu vàng của natri có bước sóng \qty{588.995}{nm}, và cơ sở dữ liệu NIST cho tốc độ $A = \qty{6.16e7}{s^{-1}}$ của sự phân rã của trạng thái trên của nó [@kramida2026]. Tìm thời gian sống của trạng thái, bề rộng tự nhiên của vạch theo tần số và theo bước sóng, và tỉ số giữa tần số của vạch và bề rộng của nó.

*Ước lượng.* Thời gian sống là $1/A$, gần $\qty{1.6e-8}{s}$. Bề rộng theo tần số thông thường là $A/2\pi$, khoảng \qty{1e7}{Hz}, so với tần số của ánh sáng gần $\const{c}/\lambda \approx \qty{5e14}{Hz}$.

*Lời giải.* Trạng thái sống $1/A = \qty{16.23}{ns}$. Theo @eq:ftr-natural-width vạch có bề rộng toàn phần $\Delta\omega_{1/2} = \qty{6.16e7}{rad/s}$, nên theo tần số $\nu = \omega/2\pi$
$$ \Delta\nu_{1/2} = \frac{A}{2\pi} = \qty{9.80}{MHz} . $$
Tần số của vạch là $\nu_0 = \const{c}/\lambda = \qty{5.0899e14}{Hz}$, và một thay đổi nhỏ của tần số làm bước sóng thay đổi một lượng $\Delta\lambda = \lambda^2\Delta\nu/\const{c}$, nên
$$ \Delta\lambda_{1/2} = \frac{(\qty{588.995e-9}{m})^2 \times \qty{9.804e6}{Hz}}{\qty{2.998e8}{m/s}} = \qty{1.13e-14}{m} = \qty{1.13e-5}{nm} . $$
Tỉ số $\nu_0/\Delta\nu_{1/2}$ bằng $5{,}19 \times 10^7$: ánh sáng dao động khoảng năm mươi triệu lần trong thời gian sống của trạng thái.

*Kiểm tra.* Tích của bề rộng toàn phần theo tần số góc và thời gian sống là $\qty{6.16e7}{s^{-1}} \times \qty{16.23}{ns} = 1{,}00$, như @eq:ftr-natural-width đòi hỏi.
:::

::: check chk:ftr-pulses
1. Một xung chữ nhật có độ cao \qty{2.0}{V} kéo dài \qty{0.50}{ms}. Tìm $\tilde{f}(0)$ và tần số đầu tiên nơi $\tilde{f}$ bằng không.
2. Hai xung Gauss có $\sigma = \qty{1}{ns}$ và $\sigma = \qty{4}{ns}$. So sánh bề rộng các biến đổi của chúng.
3. Tìm biến đổi của $e^{-\gamma t}$ với $t \ge 0$ (và bằng không trước đó) tại $\omega = \gamma$, và độ lớn của nó.
4. Một trạng thái sống \qty{3.2}{ns}. Bề rộng toàn phần tại nửa cực đại của vạch của nó bằng bao nhiêu, tính bằng rad/s và bằng MHz?
:::
