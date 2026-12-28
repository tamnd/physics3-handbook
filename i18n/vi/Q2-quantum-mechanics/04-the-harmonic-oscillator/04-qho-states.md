---
title: Các trạng thái và chiếc lò xo
source: content/Q2-quantum-mechanics/04-the-harmonic-oscillator/04-qho-states.md
source_hash: "b3b8413b"
translator: agent
reviewed_by: ""
---

Ta đã có mọi mức và mọi hàm sóng. Chúng nói gì về một vật đang dao động? Một quả bóng trên lò xo chạy qua chạy lại, có hai điểm quay lui, và đi nhanh ở giữa. Mục này đi tìm từng điều ấy trong các trạng thái. Có điều bạn tìm thấy, có điều bị phá vỡ, còn chính chuyển động thì hình như vắng mặt.

## Các trạng thái đầu tiên

Với hệ số chuẩn hoá đứng trước, các trạng thái là
$$ \psi_n(x) = \frac{1}{\sqrt{2^n\,n!\,\sqrt\pi\,x_0}}\;H_n\!\left(\frac{x}{x_0}\right)e^{-x^2/(2x_0^2)} . $$ {#eq:qho-states}
Với $n = 0$, đây là @eq:qho-psi0. Hệ số cho mọi $n$ cần một phép tính dài hơn, và về sau trong chương nó hiện ra chỉ trong một dòng. Với $n = 1$ thì bạn làm được ngay bây giờ.

::: example ex:qho-norm (Chuẩn hoá trạng thái ở bậc thứ nhất)
Đặt $\psi_1 = N\xi\,e^{-\xi^2/2}$ với $\xi = x/x_0$. Khi đó
$$ 1 = \int_{-\infty}^{\infty}\psi_1^2\,\mathrm{d}x = N^2x_0\int_{-\infty}^{\infty}\xi^2e^{-\xi^2}\,\mathrm{d}\xi . $$
Ta đã biết tích phân này từ trạng thái thấp nhất. Mật độ của nó là $e^{-\xi^2}/\sqrt\pi$, và trung bình của $\xi^2$ ở đó là $\frac12$, theo @eq:qho-psi0. Vậy tích phân bằng $\frac12\sqrt\pi$, và
$$ N = \sqrt{\frac{2}{\sqrt\pi\,x_0}} . $$
Trong @eq:qho-states, với $n = 1$ bạn được hệ số $1/\sqrt{2\sqrt\pi\,x_0}$ nhân với $H_1 = 2\xi$. Hai kết quả là một.
:::

Bây giờ hãy nhìn năm trạng thái thấp nhất trong @fig:qho-states.

::: figure fig:qho-states {fig=q2-04-states width=1}
Năm trạng thái thấp nhất của một lò xo, mỗi trạng thái nằm trên một đường ở độ cao bằng năng lượng của nó. (a) Các hàm sóng. (b) Các mật độ. Parabol là thế năng, và ở chỗ một đường cắt parabol, quả bóng có năng lượng ấy sẽ quay lại.
:::

Mọi quy tắc của @sec:sst-shape đều có mặt. Trạng thái $n$ có $n$ nút, và các trạng thái chẵn, lẻ xen kẽ nhau. Ở giữa, thế năng thấp và bước sóng ngắn. Gần hai đầu, bước sóng dài ra, và các bướu ngoài cùng là cao nhất.

## Ra xa hơn quả bóng

Một quả bóng có năng lượng $E_n$ quay lại ở khoảng cách $A_n$, nơi toàn bộ năng lượng của nó nằm trong lò xo, $\frac12m\omega^2A_n^2 = E_n$. Vậy
$$ A_n = \sqrt{2n + 1}\;x_0 . $$ {#eq:qho-turning}
Ở trạng thái thấp nhất, nó chính là $x_0$. Trong @fig:qho-states, sóng nào cũng chạy ra ngoài parabol một chút. Có thường xuyên tìm thấy hạt ở ngoài ấy, trong các phần tô đậm của @fig:qho-tails, không?

::: example ex:qho-outside (Sáu lần thì một lần)
Ở trạng thái thấp nhất, xác suất tìm thấy hạt ở ngoài hai điểm quay lui là
$$ P_\mathrm{out} = 2\int_{x_0}^{\infty}\psi_0^2\,\mathrm{d}x = \frac{2}{\sqrt\pi}\int_1^{\infty}e^{-\xi^2}\,\mathrm{d}\xi = 1 - \operatorname{erf}(1) = 0.157 . $$
Hàm $\operatorname{erf}$, gọi là hàm sai số, là tên của tích phân này của hàm Gauss. Bảng tính nào và chương trình nào cũng có nó. Vậy cứ sáu lần đo thì có một lần hạt ở chỗ mà một quả bóng có cùng năng lượng không thể đến.
:::

::: figure fig:qho-tails {fig=q2-04-tails width=1}
(a) Mật độ $x_0\psi_0^2$ của trạng thái thấp nhất. Các phần tô đậm nằm ngoài hai điểm quay lui và chiếm 0,157 của toàn bộ. (b) Xác suất tìm thấy hạt ở ngoài hai điểm quay lui, với các trạng thái từ 0 đến 20.
:::

Một hạt như thế có động năng âm chăng? Câu hỏi này đi tìm một quả bóng ở bên trong sóng. Năng lượng $E_0$ thuộc về cả hàm sóng. Một phép đo tìm thấy hạt ở một chỗ xác định sẽ cho nó một hàm sóng mới, và cùng với đó là một năng lượng mới.

Ở các trạng thái cao hơn, hai đuôi chiếm phần nhỏ hơn, như hình (b) cho thấy. Với $n = 1$, xác suất là 0,112, và với $n = 20$ là 0,048. Nó giảm chậm, khi $n$ tăng 8 lần thì nó còn một nửa. Với một dao động mà mắt bạn thấy được, nó quá nhỏ để nhận ra.

## Trạng thái cao trông giống lò xo

Hãy chụp ảnh một quả bóng đang dao động vào một lúc ngẫu nhiên. Quả bóng ở đâu? Phần lớn các lần, bạn thấy nó ở gần hai đầu, nơi nó đi chậm.

::: derivation der:qho-classical (Bức ảnh của quả bóng)
Quả bóng chuyển động theo $x = A\sin\omega t$. Tốc độ của nó tại vị trí $x$ là $v = \omega\sqrt{A^2 - x^2}$. Nó ở trong một đoạn ngắn $\mathrm{d}x$ suốt thời gian $\mathrm{d}x/v$. Trong một chu kì $2\pi/\omega$, nó đi qua đó hai lần. Xác suất tìm thấy nó trong đoạn ấy là phần thời gian mà nó ở đó:
$$ \frac{2\,\mathrm{d}x/v}{2\pi/\omega} = \frac{\mathrm{d}x}{\pi\sqrt{A^2 - x^2}} . $$
:::

Vậy quả bóng có mật độ
$$ P(x) = \frac{1}{\pi\sqrt{A^2 - x^2}} . $$ {#eq:qho-classical}
Trạng thái thấp nhất trông như điều ngược lại. Nó cao nhất ở giữa, nơi ít tìm thấy quả bóng nhất. Bây giờ hãy nhìn trạng thái $n = 20$ trong @fig:qho-high. 21 cái bướu của nó lên xuống quanh đường cong của quả bóng. Làm nhoè hình đi một chút, và các bướu hoà vào đường cong này.

::: figure fig:qho-high {fig=q2-04-high width=1}
Mật độ của trạng thái $n = 20$, theo đơn vị $1/x_0$ (đường liền), và mật độ của một quả bóng có cùng năng lượng, @eq:qho-classical (đường đứt nét). Hai đường chấm chấm là các điểm quay lui của quả bóng, tại $\pm6{,}4\,x_0$.
:::

Ta có thể kiểm tra bằng một con số. Hãy tìm xác suất ở nửa giữa của dao động, $|x| < A/2$. Với quả bóng, nó là $\frac13$. Với $n = 20$, nó là 0,344. Ở trạng thái thấp nhất, nó là 0,52.

Còn một lò xo thật thì sao? Một gam dao động với $\qty{1}{Hz}$ và $\qty{1}{cm}$ về mỗi phía có năng lượng $\qty{2.0e-6}{J}$. Thế là $n \approx 3 \times 10^{27}$. Ở giữa, các bướu của nó sẽ cách nhau $\pi x_0^2/A \approx \qty{5e-30}{m}$. Không bức ảnh nào sẽ cho thấy chúng, và ta tìm thấy vật một gam ấy đúng ở nơi @eq:qho-classical nói.

## Không gì chuyển động, cho đến khi bạn cộng

Vẫn còn thiếu một điều. Quả bóng thì dao động, còn không trạng thái nào trong số này dao động cả. Mỗi $\psi_n$ là một trạng thái dừng. Pha của nó quay, mật độ của nó đứng yên mãi, kể cả khi $n = 20$. Một hạt có năng lượng xác định thì không dao động.

Muốn thấy chuyển động, bạn phải cộng các trạng thái có năng lượng khác nhau, như ở @sec:sst-motion. Hãy bắt đầu với một tổng bất kì $\Psi(x,0) = \sum c_n\psi_n(x)$. Mỗi phần có thừa số pha riêng $e^{-iE_nt/\hbar} = e^{-i(n + 1/2)\omega t}$. Bây giờ hãy chờ một chu kì của quả bóng, $T = 2\pi/\omega$. Khi đó thừa số là
$$ e^{-2\pi in}\,e^{-i\pi} = -1 . $$
Nó như nhau với mọi $n$. Vậy
$$ \Psi(x, t + T) = -\Psi(x, t) . $$ {#eq:qho-return}
Dấu trừ không lộ ra trong mật độ. Sau một chu kì, mọi sóng trên lò xo đều trở lại, dù lúc đầu nó có hình dạng thế nào. Điều này giải thích phần cuối của @exr:sst-spring-steps. Nó cũng nói lên một điều về quả bóng. Lò xo có cùng một chu kì cho dao động nhỏ và dao động lớn, và ở đây ta thấy lí do trong các mức: mọi bậc đều bằng nhau.

Ở nửa chu kì còn có một bất ngờ nữa. Khi đó thừa số là $-i$ với $n$ chẵn và $+i$ với $n$ lẻ. Phần chẵn và phần lẻ đã đổi dấu so với nhau, và đó là phép soi gương. Vậy $|\Psi|^2$ là ảnh gương của lúc đầu. Một bó sóng được thả ở bên phải thì sau nửa chu kì ở bên trái, đúng như một quả bóng.

Đây là dao động của quả bóng, và nó sống trong các tổng. Có tổng nào vừa dao động vừa giữ nguyên hình dạng suốt cả thời gian không? Có một tổng như thế, và về sau trong chương bạn sẽ dựng nó.

::: check chk:qho-states
1. Mật độ của một trạng thái trên lò xo có sáu bướu. Tìm $n$, năng lượng và các điểm quay lui.
2. Một người bạn nói rằng ở trạng thái $n = 3$, hạt chạy qua chạy lại, và nhanh hơn ở trạng thái $n = 1$. Sai ở đâu?
3. Một bó sóng xuất phát ở bên phải của lò xo, đứng yên. Nó ở đâu sau một phần tư, một nửa và cả một chu kì? Trong ba câu trả lời, câu nào đúng với bó sóng có hình dạng bất kì?
:::
