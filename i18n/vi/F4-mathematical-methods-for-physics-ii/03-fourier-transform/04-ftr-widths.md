---
title: Độ rộng và băng thông
source: content/F4-mathematical-methods-for-physics-ii/03-fourier-transform/04-ftr-widths.md
source_hash: "cb0b7c0b"
translator: agent
reviewed_by: ""
---

Mỗi xung của @sec:ftr-pulses đều cho thấy cùng một sự đánh đổi: xung càng ngắn, phổ của nó càng rộng. Mục này gán một con số cho sự đánh đổi đó. Nó định nghĩa bề rộng của một xung và của phổ của nó theo một cách dùng được cho mọi dạng xung, chỉ ra rằng tích của chúng không bao giờ nhỏ hơn một nửa, và tìm băng thông mà một laser cần để tạo ra một xung mười femtô giây.

## Các bề rộng căn quân phương

Một xung trải năng lượng $|f|^2$ của nó theo thời gian. Hãy xem $|f|^2/\int|f|^2\,\mathrm{d}t$ như một phân bố, như F2 xem độ tản mát của các phép đo. Trung bình $\bar{t}$ của nó là tâm của xung, và độ tản mát căn quân phương của nó là bề rộng của xung:
$$ \Delta t^2 = \frac{\int(t - \bar{t})^2|f(t)|^2\,\mathrm{d}t}{\int|f(t)|^2\,\mathrm{d}t} , \qquad \Delta\omega^2 = \frac{\int(\omega - \bar{\omega})^2|\tilde{f}(\omega)|^2\,\mathrm{d}\omega}{\int|\tilde{f}(\omega)|^2\,\mathrm{d}\omega} . $$ {#eq:ftr-rms-widths}
Bề rộng $\Delta\omega$ của phổ được định nghĩa theo cùng cách từ phổ năng lượng, với $\bar{\omega}$ là tâm của nó. Với một xung thực, $|\tilde{f}|$ là hàm chẵn, theo @eq:ftr-real, nên $\bar{\omega} = 0$.

Với hàm Gauss $e^{-t^2/2\sigma^2}$, năng lượng $|f|^2 = e^{-t^2/\sigma^2}$ là một phân bố Gauss có độ tản mát $\sigma/\sqrt{2}$, và $|\tilde{f}|^2 \propto e^{-\sigma^2\omega^2}$ theo @eq:ftr-gaussian, có độ tản mát $1/(\sigma\sqrt{2})$:
$$ \Delta t = \frac{\sigma}{\sqrt{2}} , \qquad \Delta\omega = \frac{1}{\sigma\sqrt{2}} , \qquad \Delta t\,\Delta\omega = \frac{1}{2} . $$ {#eq:ftr-gaussian-widths}
Tích này không phụ thuộc $\sigma$ (@fig:ftr-gauss-widths).

::: figure fig:ftr-gauss-widths {fig=f4-03-gauss-widths width=1 interactive=width}
Ba xung Gauss và phổ của chúng. (a) Các xung $e^{-t^2/2\sigma^2}$ với $\sigma = 0{,}5$ (màu nhấn), $1$ (màu mực) và $2$ (nét đứt), tính theo đơn vị một thời gian $t_1$, theo $t/t_1$. (b) Các biến đổi của chúng chia cho $\sqrt{2\pi}\,t_1$, theo $\omega t_1$: xung ngắn nhất có phổ thấp nhất và rộng nhất. Các thanh bên dưới mỗi đường cong đánh dấu $\pm\Delta t$ và $\pm\Delta\omega$: $\Delta t = 0{,}354$, $0{,}707$ và $1{,}414$, và $\Delta\omega = 1{,}414$, $0{,}707$ và $0{,}354$, nên tích bằng $0{,}5$ với mỗi xung. Trong hình động, thanh trượt đặt $\sigma$.
:::

## Quy tắc độ rộng

Với một xung có tâm tại $t = 0$ và phổ có tâm tại $\omega = 0$, quy tắc đạo hàm @eq:ftr-derivative và đồng nhất thức Parseval @eq:ftr-parseval cho bề rộng của phổ từ chính xung đó. Biến đổi của $f'$ là $i\omega\tilde{f}$, nên
$$ \int\omega^2|\tilde{f}|^2\,\mathrm{d}\omega = 2\pi\int|f'(t)|^2\,\mathrm{d}t , \qquad \Delta\omega^2 = \frac{\int|f'|^2\,\mathrm{d}t}{\int|f|^2\,\mathrm{d}t} . $$ {#eq:ftr-width-from-derivative}
Một xung thay đổi nhanh có phổ rộng. Bây giờ lấy một $f$ thực, và viết $E = \int f^2\,\mathrm{d}t$. Lấy tích phân từng phần, với $f^2$ tiến về không nhanh hơn $1/t$ ở cả hai đầu:
$$ \int t\,f f'\,\mathrm{d}t = \frac{1}{2}\int t\,\frac{\mathrm{d}(f^2)}{\mathrm{d}t}\,\mathrm{d}t = -\frac{1}{2}\int f^2\,\mathrm{d}t = -\frac{E}{2} . $$
Bất đẳng thức Cauchy-Schwarz cho tích phân (math3:N7) nói rằng $\bigl(\int gh\,\mathrm{d}t\bigr)^2 \le \int g^2\,\mathrm{d}t\int h^2\,\mathrm{d}t$. Với $g = tf$ và $h = f'$,
$$ \frac{E^2}{4} \le \int t^2 f^2\,\mathrm{d}t \int f'^2\,\mathrm{d}t = E\,\Delta t^2 \times E\,\Delta\omega^2 , $$
nên
$$ \Delta t\,\Delta\omega \ge \frac{1}{2} . $$ {#eq:ftr-width-rule}
Đây là quy tắc độ rộng. Chứng minh cho một $f$ phức, với các tâm bất kì, đi theo cùng cách (math3:N8). Bất đẳng thức Cauchy-Schwarz chỉ trở thành đẳng thức khi $h$ là một bội của $g$, tức chỉ khi $f' = -ctf$ với một hằng số $c > 0$, có nghiệm là hàm Gauss $e^{-ct^2/2}$. Hàm Gauss là dạng duy nhất có tích nhỏ nhất. Mọi xung khác phải trả nhiều băng thông hơn cho cùng một độ dài.

Đại lượng **tích thời gian và băng thông** $\Delta t\,\Delta\omega$ là một con số thuộc về dạng của một xung chứ không thuộc về độ dài của nó: giãn xung theo thời gian làm hai bề rộng thay đổi theo các thừa số nghịch đảo nhau, theo @eq:ftr-scaling. @fig:ftr-width-products so sánh bốn dạng có cùng $\Delta t$. Xung tam giác có tích $\sqrt{3/10} = 0{,}548$ (@exr:ftr-triangle-width), xung bình phương cosin $0{,}513$, và hàm mũ hai phía $e^{-|t|/\tau}$ có $1/\sqrt{2} = 0{,}707$, vì đỉnh nhọn của nó cần các tần số cao. Xung chữ nhật không có tích hữu hạn: phổ của nó chỉ giảm như $1/\omega$, nên $\omega^2|\tilde{f}|^2$ hoàn toàn không giảm và tích phân cho $\Delta\omega$ tăng không giới hạn. Bề rộng của một phổ có đuôi dài nên đo bằng nửa cực đại hoặc bằng không điểm đầu tiên thì tốt hơn, và mỗi cách đo như vậy có hằng số riêng thay cho $1/2$.

::: figure fig:ftr-width-products {fig=f4-03-width-products width=1}
Bốn dạng xung có cùng bề rộng $\Delta t = 1$ theo một đơn vị thời gian nào đó. (a) Hàm Gauss (màu mực), xung bình phương cosin $\cos^2(\pi t/2a)$ trên $|t| < a$ (màu nhấn), xung tam giác (nét đứt) và hàm mũ hai phía (nét chấm), mỗi xung có độ cao $1$. (b) Các phổ năng lượng $|\tilde{f}|^2$ của chúng, mỗi phổ chia cho giá trị của nó tại $0$, theo $\omega$ tính bằng đơn vị nghịch đảo: hàm mũ có đỉnh nhọn nhất và đuôi dài nhất, còn hàm Gauss có độ tản mát nhỏ nhất. (c) Các tích $\Delta t\,\Delta\omega$ dưới dạng các thanh, mỗi thanh có tên ở phía trên và giá trị, $0{,}500$, $0{,}513$, $0{,}548$ hoặc $0{,}707$, ở đầu thanh, cùng cận $1/2$ (nét đứt).
:::

## Băng thông của một xung ngắn

Quy tắc độ rộng là một quy tắc của kĩ thuật. Một xung có độ dài $\Delta t$ cần một dải ít nhất $1/(2\Delta t)$ theo tần số góc, bất kể cái gì tạo ra nó: một laser, một bộ khuếch đại hay một máy phát vô tuyến. Các laser và bảng thông số của chúng cho các bề rộng toàn phần tại nửa cực đại của cường độ theo thời gian và của phổ theo tần số thông thường. Với một xung Gauss, nửa cực đại của $|f|^2 = e^{-t^2/\sigma^2}$ nằm tại $t = \pm\sigma\sqrt{\ln 2}$, và nửa cực đại của $|\tilde{f}|^2 \propto e^{-\sigma^2\omega^2}$ nằm tại $\omega = \pm\sqrt{\ln 2}/\sigma$. Tích của hai bề rộng toàn phần, theo thời gian và theo $\nu = \omega/2\pi$, là
$$ \Delta t_{1/2}\,\Delta\nu_{1/2} = 2\sigma\sqrt{\ln 2} \times \frac{2\sqrt{\ln 2}}{2\pi\sigma} = \frac{2\ln 2}{\pi} = 0.441 . $$ {#eq:ftr-fwhm-product}
Một xung có tích đạt giá trị này được gọi là bị giới hạn bởi biến đổi của nó: không xung nào ngắn hơn vừa với phổ của nó.

::: example ex:ftr-laser-pulse (Băng thông của một xung laser 10 fs)
Một laser titan-sapphire tạo ra các xung Gauss có cường độ với bề rộng toàn phần \qty{10}{fs} tại nửa cực đại, ở bước sóng trung tâm \qty{800}{nm}. Tìm bề rộng toàn phần nhỏ nhất của phổ theo tần số và theo bước sóng, và so sánh nó với tần số trung tâm.

*Ước lượng.* Băng thông vào khoảng $1/\qty{10}{fs} = \qty{1e14}{Hz}$, giảm theo thừa số $0{,}44$: cỡ \qty{40}{THz}. Ánh sáng dao động với tần số $\const{c}/\lambda$, gần \qty{375}{THz}, nên dải này vào khoảng một phần mười của sóng mang.

*Lời giải.* Theo @eq:ftr-fwhm-product,
$$ \Delta\nu_{1/2} = \frac{0.441271}{\qty{10e-15}{s}} = \qty{44.13}{THz} . $$
Tần số trung tâm là $\nu_0 = \const{c}/\lambda = \qty{374.74}{THz}$, nên dải bằng $11{,}8\,\%$ của nó. Theo bước sóng,
$$ \Delta\lambda_{1/2} \approx \frac{\lambda^2\,\Delta\nu_{1/2}}{\const{c}} = \frac{(\qty{800e-9}{m})^2 \times \qty{44.13e12}{Hz}}{\qty{2.998e8}{m/s}} = \qty{94.2}{nm} . $$
Xung trải trên các màu từ đỏ tới hồng ngoại gần. Theo các bề rộng căn quân phương của @eq:ftr-rms-widths, $\sigma = \qty{10}{fs}/(2\sqrt{\ln 2}) = \qty{6.006}{fs}$, $\Delta t = \sigma/\sqrt{2} = \qty{4.247}{fs}$, và $\Delta\omega = 1/(2\Delta t) = \qty{1.177e14}{rad/s}$.

*Kiểm tra.* Xung chứa $\nu_0 \times \qty{10}{fs} = 3{,}7$ chu kì của ánh sáng bên trong nửa cực đại của nó. Một xung chỉ gồm vài chu kì phải chứa một dải màu rộng: một dải $11{,}8\,\%$ vào khoảng $1/3{,}7$ của sóng mang, giảm theo thừa số $0{,}441$.
:::

::: figure fig:ftr-laser-pulse {fig=f4-03-laser-pulse width=1}
Xung của @ex:ftr-laser-pulse. (a) Điện trường của một xung Gauss có bề rộng toàn phần \qty{10}{fs} của cường độ ở bước sóng \qty{800}{nm}, chia cho đỉnh của nó (màu nhấn), và đường bao của nó (nét đứt), theo thời gian từ \qty{-20}{fs} tới \qty{20}{fs}. (b) Phổ $|\tilde{f}|^2$ của nó chia cho đỉnh của nó theo bước sóng từ \qty{650}{nm} tới \qty{1000}{nm}; nửa cực đại nằm tại \qty{756}{nm} và \qty{850}{nm} (các chấm).
:::

## Nhìn trước tới cơ học lượng tử

Trong không gian, cùng quy tắc đó đúng cho một hàm $f(x)$ và biến đổi $\tilde{f}(k)$ của nó: $\Delta x\,\Delta k \ge 1/2$. Cơ học lượng tử viết trạng thái của một hạt trên một đường thẳng là một sóng $\psi(x)$, có biến đổi $\tilde{\psi}(k)$ cho độ tản mát của các số sóng của nó, và gắn động lượng với số sóng bằng $p = \hbar k$. Quy tắc trở thành hệ thức Heisenberg $\Delta x\,\Delta p \ge \hbar/2$, mà Q2 suy ra và sử dụng. Vật lí của hệ thức là sự đánh đổi của mục này: một đoàn sóng ngắn phải được dựng từ nhiều số sóng. Quy ước dấu theo thời gian của Q2 khác với quy ước của cuốn sách này, như @sec:ftr-series-to-transform giải thích, nhưng các bề rộng, vốn đến từ $|\tilde{f}|^2$, như nhau trong cả hai.

::: check chk:ftr-widths
1. Một xung Gauss có $\Delta t = \qty{2.0}{ps}$. $\Delta\omega$ nhỏ nhất mà nó có thể có là bao nhiêu, và nó có đạt được giá trị đó không?
2. Một xung có $\Delta t = \qty{1.0}{ms}$ và $\Delta\omega = \qty{300}{rad/s}$. Điều đó có thể xảy ra không?
3. Vì sao một xung chữ nhật không có băng thông căn quân phương hữu hạn?
4. Một xung laser Gauss có phổ rộng \qty{10}{THz} tại nửa cực đại. Bề rộng toàn phần tại nửa cực đại ngắn nhất của cường độ của nó là bao nhiêu?
:::
