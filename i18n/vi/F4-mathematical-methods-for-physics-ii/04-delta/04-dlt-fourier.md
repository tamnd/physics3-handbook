---
title: Hàm delta và phép biến đổi
source: content/F4-mathematical-methods-for-physics-ii/04-delta/04-dlt-fourier.md
source_hash: "6227976e"
translator: agent
reviewed_by: ""
---

Tiếng tách có phổ như thế nào? Tiếng tách là âm thanh ngắn nhất có thể, và Chương 3 nói xung ngắn nhất có phổ rộng nhất. Ở giới hạn, tiếng tách là hàm delta, nên phổ của nó phải rộng hết mức. Mục này chứng tỏ phổ đó phẳng, và tìm xem khi nào cú gõ thật đủ ngắn để được coi là tiếng tách. Sau đó mục này đảo ngược quy tắc, để phổ phẳng cho lại hàm delta.

## Phổ phẳng của hàm delta

Biến đổi @eq:ftr-transform của cú hích $J\,\delta(t)$ suy ra từ quy tắc chọn lọc @eq:dlt-sift với $f = e^{-i\omega t}$:
$$ \int_{-\infty}^{\infty} J\,\delta(t)\,e^{-i\omega t}\,\mathrm{d}t = J . $$ {#eq:dlt-flat}
Phổ như nhau ở mọi tần số, giống ánh sáng trắng chứa mọi màu. Cú hích tại thời điểm $t_0$ có phổ $J\,e^{-i\omega t_0}$, theo quy tắc dịch @eq:ftr-shift: cùng độ lớn ở mọi tần số, với pha xoay dần.

Cú đẩy thật dài $\tau$ chỉ có phổ phẳng tới các tần số cỡ $1/\tau$. Dưới các tần số đó, mọi phần của cú đẩy tới gần như cùng pha, và biến đổi gần bằng diện tích $J$. Trên các tần số đó, các pha trải ra khắp vòng tròn và biến đổi giảm xuống. Vậy cú đẩy được coi là cú hích khi $\tau$ ngắn so với chu kì của các chuyển động mà vật có thể thực hiện.

::: example ex:dlt-click (Khi nào cú gõ là tiếng tách?)
Các cú gõ của @ex:dlt-tap có xung lượng $J = \qty{0.010}{N s}$ và dạng nửa hình sin. Đầu tẩy kéo dài $\tau = \qty{1.0}{ms}$, còn đầu chì $\tau = \qty{0.10}{ms}$. Phổ của mỗi cú phẳng trong phạm vi $1\,\%$ tới tần số nào? Tại \qty{880}{Hz}, nốt của chiếc ly, mỗi cú cho bao nhiêu phần của $J$?

*Ước lượng.* Phổ phẳng tới một phần nào đó của $1/\tau$. Đó là vài trăm héc với đầu tẩy và vài kilôhéc với đầu chì. Chiếc ly ở \qty{880}{Hz} sẽ nghe đầu chì như tiếng tách, còn đầu tẩy thì không.

*Lời giải.* Lực $F_0\sin(\pi t/\tau)$ với $0 < t < \tau$, trong đó $F_0 = \pi J/2\tau$, có biến đổi
$$ \tilde{F}(\omega) = J\,\frac{\pi^2\cos(\omega\tau/2)}{\pi^2 - \omega^2\tau^2}\,e^{-i\omega\tau/2} , $$
bằng $J$ tại $\omega = 0$ và có không điểm đầu tiên tại $\omega\tau = 3\pi$, tức tần số $1{,}5/\tau$. Giải số $|\tilde{F}|/J = 0{,}99$ cho $\omega\tau = 0{,}6510$, nên phổ phẳng trong phạm vi $1\,\%$ tới $0{,}6510/2\pi\tau$: \qty{103.6}{Hz} với đầu tẩy và \qty{1036}{Hz} với đầu chì. Tại \qty{880}{Hz}, thừa số $|\tilde{F}|/J$ là $0{,}443$ với đầu tẩy và $0{,}993$ với đầu chì.

*Kiểm tra.* Cú gõ bằng đầu chì ngắn hơn mười lần, nên mọi tần số tăng mười lần, như quy tắc co giãn @eq:ftr-scaling nói. Đầu tẩy đẩy nốt của chiếc ly chưa bằng nửa đầu chì. Cú gõ mềm nghe đục vì nó khởi các nốt cao yếu ớt (@fig:dlt-click).
:::

::: figure fig:dlt-click {fig=f4-04-click width=1 interactive=click}
Phổ phẳng của xung hẹp. (a) Các cú gõ có xung lượng \qty{0.010}{N s} dạng nửa hình sin, dài \qty{1.0}{ms}, \qty{0.30}{ms} và \qty{0.10}{ms}, với các đỉnh \qty{15.7}{N}, \qty{52.4}{N} và \qty{157}{N}. (b) Độ lớn phổ $|\tilde{F}|$ của chúng tính bằng \unit{mN s} theo tần số tới \qty{5}{kHz}. Cú gõ càng ngắn thì phổ càng giữ phẳng xa ở mức \qty{10}{mN s}. Đường nét đứt đánh dấu \qty{880}{Hz}, nơi ba cú cho $0{,}443$, $0{,}936$ và $0{,}993$ của $J$. Trong hình động, thanh trượt đặt độ dài của cú gõ.
:::

## Phổ phẳng cho hàm delta

Đảo ngược quy tắc. Nếu biến đổi của $\delta(t)$ là $1$ thì biến đổi ngược @eq:ftr-inverse của $1$ phải là $\delta(t)$:
$$ \frac{1}{2\pi}\int_{-\infty}^{\infty} e^{i\omega t}\,\mathrm{d}\omega = \delta(t) , \qquad \int_{-\infty}^{\infty} e^{ikx}\,\mathrm{d}k = 2\pi\,\delta(x) . $$ {#eq:dlt-plane-waves}
Tích phân này không hội tụ theo nghĩa thông thường, vì $e^{ikx}$ không tắt dần. Cắt nó tại $|k| < K$. Kết quả là $2\sin(Kx)/x$, hàm sinc có đỉnh $2K$, các không điểm cách nhau $\pi/K$ và diện tích $2\pi$ với mọi $K$ (@fig:dlt-sinc). Khi $K$ tăng, đỉnh cao lên và hẹp lại còn diện tích giữ nguyên, nên tích phân bị cắt là $2\pi$ nhân một xung hẹp có diện tích $1$. Các gợn không thấp đi, nhưng dao động ngày càng nhanh, và tích phân của chúng với hàm trơn tiến về không.

::: figure fig:dlt-sinc {fig=f4-04-sinc width=1}
Phổ phẳng cho hàm delta. (a) Tích phân bị cắt $\int_{-K}^{K}e^{ikx}\,\mathrm{d}k = 2\sin(Kx)/x$ với $K = 5$, $10$ và $20$, có các đỉnh $10$, $20$ và $40$. (b) Diện tích tích lũy của nó từ $-\infty$ đến $x$, theo đơn vị $2\pi$. Mỗi đường tăng từ $0$ đến $1$ kèm các gợn, càng dốc khi $K$ càng lớn.
:::

@eq:dlt-plane-waves nói rằng các sóng phẳng với mọi số sóng, cộng với trọng số bằng nhau, triệt tiêu nhau ở mọi nơi trừ một điểm. Nó cho biến đổi của các tín hiệu không bao giờ dứt. Âm thuần $e^{i\omega_0 t}$ có biến đổi $2\pi\,\delta(\omega - \omega_0)$, còn hàm cosin có
$$ \cos\omega_0 t \quad\longrightarrow\quad \pi\,\delta(\omega - \omega_0) + \pi\,\delta(\omega + \omega_0) . $$ {#eq:dlt-cosine}
Vạch phổ là hàm delta, giới hạn của các đỉnh hẹp của những đoạn sóng ngày càng dài ở Chương 3. Hằng số $1$ có biến đổi $2\pi\,\delta(\omega)$, dồn hết vào tần số không. Cũng tích phân đó cho thấy các sóng phẳng có tần số khác nhau trực giao với nhau: $\int e^{i(\omega - \omega')t}\,\mathrm{d}t = 2\pi\,\delta(\omega - \omega')$.

## Hàm lược

Dãy cú hích, cứ mỗi $T_\mathrm{s}$ một cú, là hàm lược:
$$ \sum_{n = -\infty}^{\infty}\delta(t - nT_\mathrm{s}) = \frac{1}{T_\mathrm{s}}\sum_{m = -\infty}^{\infty}e^{im\omega_\mathrm{s}t} , \qquad \omega_\mathrm{s} = \frac{2\pi}{T_\mathrm{s}} . $$ {#eq:dlt-comb}
Vế phải là chuỗi Fourier của hàm lược (F3, Chương 14). Hàm lược có chu kì $T_\mathrm{s}$, và trong một chu kì nó chứa một hàm delta, nên mọi hệ số đều bằng $(1/T_\mathrm{s})\int\delta(t)\,e^{-im\omega_\mathrm{s}t}\,\mathrm{d}t = 1/T_\mathrm{s}$. Mỗi số hạng của chuỗi có biến đổi $2\pi\,\delta(\omega - m\omega_\mathrm{s})$, nên biến đổi của hàm lược là
$$ \sum_{n}\delta(t - nT_\mathrm{s}) \quad\longrightarrow\quad \omega_\mathrm{s}\sum_{m}\delta(\omega - m\omega_\mathrm{s}) . $$ {#eq:dlt-comb-transform}
Hàm lược theo thời gian là hàm lược theo tần số. Các răng cách nhau $T_\mathrm{s}$ theo thời gian cho các răng cách nhau $2\pi/T_\mathrm{s}$ theo tần số: các cú hích càng sát nhau thì các vạch càng xa nhau (@fig:dlt-comb).

::: figure fig:dlt-comb {fig=f4-04-comb width=1}
Hàm lược và biến đổi của nó. (a) Các cú hích cứ mỗi $T_\mathrm{s}$ một cú (mũi tên cao $1$), theo $t/T_\mathrm{s}$. (b) Biến đổi của chúng: các vạch có trọng số $\omega_\mathrm{s} = 2\pi/T_\mathrm{s}$ tại các bội của $\omega_\mathrm{s}$, theo $\omega/\omega_\mathrm{s}$. (c) và (d) Như trên với các cú hích cách nhau gấp đôi: các vạch sát nhau gấp đôi và yếu bằng một nửa.
:::

Hàm lược giải thích việc lấy mẫu. Các mẫu của $f$ ở các bước $T_\mathrm{s}$ là tích $f(t)\sum_n\delta(t - nT_\mathrm{s}) = \sum_n f(nT_\mathrm{s})\,\delta(t - nT_\mathrm{s})$. Tích theo thời gian là tích chập của các biến đổi chia $2\pi$, bản sao đối ngẫu của @eq:ftr-convolution-rule. Tích chập $\tilde{f}$ với hàm lược @eq:dlt-comb-transform đặt một bản sao của $\tilde{f}$ tại mỗi răng:
$$ \int\sum_n f(nT_\mathrm{s})\,\delta(t - nT_\mathrm{s})\,e^{-i\omega t}\,\mathrm{d}t = \frac{1}{2\pi}\,\omega_\mathrm{s}\sum_m\tilde{f}(\omega - m\omega_\mathrm{s}) = \frac{1}{T_\mathrm{s}}\sum_m\tilde{f}(\omega - m\omega_\mathrm{s}) . $$
Nhân với $T_\mathrm{s}$, đây là @eq:ftr-copies của Chương 3, giờ tìm được trong một dòng: các bản sao của phổ là các răng của hàm lược.

::: check chk:dlt-fourier
1. Biến đổi của $\delta(t - \qty{2}{ms})$ là gì, và độ lớn tại \qty{1}{kHz} là bao nhiêu?
2. Biến đổi của $\sin\omega_0 t$ là gì?
3. Hàm lược có các răng cách nhau \qty{0.50}{ms}. Các vạch của biến đổi cách nhau bao nhiêu héc?
:::
