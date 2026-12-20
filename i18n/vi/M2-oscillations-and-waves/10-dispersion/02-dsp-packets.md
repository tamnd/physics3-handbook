---
title: Bó sóng và sự loe rộng
source: content/M2-oscillations-and-waves/10-dispersion/02-dsp-packets.md
source_hash: "51adb1a8"
translator: agent:m1ch13
reviewed_by: ""
---

Hai sóng cho một chuỗi nhóm sóng kéo dài vô tận. Một xung thực là một nhóm duy nhất: một loạt sóng ngắn, hai bên là mặt nước lặng hoặc sợi dây đứng yên. Một nhóm duy nhất cần nhiều sóng có số sóng nằm trong một dải, như Chương 9 đã thấy với một đoạn âm ngắn. Mục này dựng một nhóm như vậy, theo dõi nó khi nó chuyển động, và tìm xem nó loe rộng nhanh đến đâu.

## Bó sóng là tổng của các sóng {#sec:dsp-packet-sum}

::: definition def:dsp-wave-packet (Bó sóng)
Một **bó sóng** là một sóng có biên độ chỉ lớn trong một vùng không gian giới hạn. Nó là tổng của các sóng điều hòa có số sóng nằm trong một dải quanh một số sóng trung tâm $k_0$.
:::

Bó sóng dễ tính nhất có dạng một đường hình chuông, một [hàm Gauss]{.idx key="bó sóng!dạng Gauss"}. Tại $t = 0$, với độ cao đỉnh $y_0$, nó là
$$ y(x, 0) = y_0e^{-x^2/w^2}\cos(k_0x). $$ {#eq:dsp-gauss-packet}
Hàm cosin là sóng mang, có bước sóng $2\pi/k_0$. Thừa số Gauss là đường bao. Đỉnh của nó ở $x = 0$, và tại $x = \pm w$ nó đã giảm còn $1/e = 0{,}37$ giá trị cực đại. Vậy $w$ là nửa độ rộng của đường bao ở mức $1/e$. Cuốn sách này dùng độ rộng này cho mọi bó sóng.

Bó sóng là tổng của các sóng điều hòa $\cos(kx)$, với biên độ $A(k)$ cho mỗi số sóng. Chương 9 đã viết một tổng như vậy bằng các hàm mũ phức, và ở đây tổng trở thành một tích phân theo $k$:
$$ y(x, 0) = \mathrm{Re}\int_{-\infty}^{\infty} A(k)\,e^{ikx}\,\mathrm{d}k, \qquad A(k) = \frac{y_0w}{2\sqrt{\pi}}\,e^{-(k - k_0)^2w^2/4}. $$ {#eq:dsp-gauss-spectrum}
Các biên độ cũng tạo thành một hàm Gauss, có tâm tại $k_0$. @der:dsp-packet-spreading dưới đây tính tích phân này; tại $t = 0$ nó cho lại @eq:dsp-gauss-packet. @fig:dsp-packet-sum cộng chín sóng như vậy bằng tay và cho thấy tổng của chúng đã gần với bó sóng.

::: figure fig:dsp-packet-sum {fig=m2-10-packet-sum width=1}
Một bó sóng dựng từ chín sóng. (a) Biên độ của các sóng theo hàm Gauss ở @eq:dsp-gauss-spectrum. (b) Chín sóng, mỗi sóng với biên độ của nó, và tổng của chúng. Các sóng cùng pha gần $x = 0$ và lệch pha ở xa hơn. Đường bao nét đứt là bó sóng gồm tất cả các số sóng trong dải.
:::

Biên độ $A(k)$ giảm còn $1/e$ giá trị cực đại tại $k - k_0 = \pm 2/w$. Vậy dải số sóng có nửa độ rộng $2/w$, và tích của hai nửa độ rộng là
$$ w \times \frac{2}{w} = 2, $$
dù bó sóng rộng bao nhiêu. Một bó sóng ngắn cần một dải số sóng rộng, và một dải hẹp cho một bó sóng dài, như @fig:dsp-packet-widths. Đây là quy tắc ở Chương 9 cho một đoạn âm ngắn, thời gian kéo dài nhân với độ rộng của phổ vào cỡ một, nay theo không gian. Con số chính xác phụ thuộc vào cách đo các độ rộng; với các nửa độ rộng ở mức $1/e$, nó bằng 2.

::: figure fig:dsp-packet-widths {fig=m2-10-packet-widths width=1}
(a) Đường bao của ba bó sóng Gauss với $w = 0{,}5$ (chấm chấm), 1 (liền) và 2 (nét đứt). (b) Biên độ $A(k)$ của chính các bó sóng đó, giảm còn $1/e$ tại $k - k_0 = \pm 2/w$. Bó sóng hẹp nhất có dải rộng nhất.
:::

Bây giờ cho mỗi sóng chuyển động. Sóng có số sóng $k$ có tần số góc $\omega(k)$ cho bởi hệ thức tán sắc, nên tại thời điểm $t$ nó là $\mathrm{Re}\,e^{i(kx - \omega(k)t)}$. Đây là liên hợp phức của dạng $e^{i(\omega t - kx)}$ ở Chương 6. Phần thực như nhau, và vật lí lượng tử (Q1) dùng dạng này cho bó sóng, nên ở đây ta dùng nó. Bó sóng là
$$ y(x, t) = \mathrm{Re}\int_{-\infty}^{\infty} A(k)\,e^{i(kx - \omega(k)t)}\,\mathrm{d}k. $$ {#eq:dsp-packet}
Toàn bộ câu hỏi của mục này là @eq:dsp-packet thay đổi thế nào khi $t$ tăng.

## Đỉnh của bó sóng chuyển động với vận tốc nhóm {#sec:dsp-packet-peak}

Các biên độ chỉ lớn khi $k$ gần $k_0$. Gần $k_0$, hãy viết hệ thức tán sắc thành [chuỗi Taylor]{.idx} (math3:N1):
$$ \omega(k) \approx \omega(k_0) + v_\mathrm{g}\,(k - k_0) + \tfrac{1}{2}\,\omega''\,(k - k_0)^2, $$ {#eq:dsp-taylor}
trong đó $v_\mathrm{g}$ và $\omega'' = \mathrm{d}^2\omega/\mathrm{d}k^2$ lấy tại $k_0$. @fig:dsp-taylor vẽ đường cong và hai phép gần đúng đầu tiên của nó.

::: figure fig:dsp-taylor {fig=m2-10-taylor width=0.7}
Hệ thức của nước sâu $\omega = \sqrt{gk}$ gần $k_0$. Tiếp tuyến (bậc nhất) chỉ bám theo đường cong ở gần $k_0$; parabol (bậc hai) bám theo nó trên cả dải tô màu của một bó sóng. Số hạng bậc nhất làm bó sóng chuyển động, và số hạng bậc hai làm nó loe rộng.
:::

Chỉ giữ số hạng bậc nhất. Đặt $q = k - k_0$ trong @eq:dsp-packet. Khi đó $kx - \omega(k)t = k_0x - \omega(k_0)t + q\,(x - v_\mathrm{g}t)$, và thừa số $e^{i(k_0x - \omega(k_0)t)}$ không phụ thuộc vào $q$, nên nó ra ngoài tích phân:
$$ y(x, t) \approx \mathrm{Re}\left[e^{i(k_0x - \omega(k_0)t)}\int_{-\infty}^{\infty} A(k_0 + q)\,e^{iq(x - v_\mathrm{g}t)}\,\mathrm{d}q\right]. $$
Tích phân là đường bao tại $t = 0$, nhưng với $x - v_\mathrm{g}t$ thay cho $x$. Vậy đường bao giữ nguyên hình dạng và chuyển động với tốc độ $v_\mathrm{g}$, trong khi các đỉnh của sóng mang chuyển động với vận tốc pha $\omega(k_0)/k_0$. Đây lại là kết quả của @sec:dsp-phase-group, nay cho một bó sóng duy nhất: đỉnh của nó chuyển động với vận tốc nhóm. @fig:dsp-packet-move vẽ bó sóng tại ba thời điểm.

::: figure fig:dsp-packet-move {fig=m2-10-packet-move width=1 interactive=dsp-packet}
Một bó sóng Gauss tại ba thời điểm cách đều nhau, tính như tổng của 801 sóng. Các đường thẳng đứng chuyển động với tốc độ $v_\mathrm{g}$. (a) Một môi trường không có tán sắc, $\omega = vk$, với $v$ bằng vận tốc nhóm ở (b): bó sóng giữ nguyên hình dạng. (b) Nước sâu: đỉnh chuyển động với tốc độ $v_\mathrm{g}$ như vậy, nhưng bó sóng rộng ra và thấp xuống. Hãy nhìn các sóng bên trong bó sóng đã rộng ra: chúng dài hơn ở phía trước so với phía sau. Trên trang web, bạn chọn hệ thức tán sắc và độ rộng, và bó sóng chuyển động và loe rộng.
:::

## Độ rộng tăng lên {#sec:dsp-packet-width}

Số hạng bậc hai của @eq:dsp-taylor làm thay đổi hình dạng của đường bao. Với một bó sóng Gauss, có thể tính chính xác tích phân với số hạng này, và kết quả cho thấy độ rộng tăng như thế nào. Gọi $w_0$ là độ rộng tại $t = 0$.

::: derivation der:dsp-packet-spreading (Độ rộng của một bó sóng Gauss)
Dùng @eq:dsp-taylor với cả ba số hạng và $q = k - k_0$. Pha của mỗi sóng là
$$ kx - \omega(k)t = k_0x - \omega(k_0)t + q\,(x - v_\mathrm{g}t) - \tfrac{1}{2}\,\omega''t\,q^2. $$
Thay biểu thức này và $A(k)$ ở @eq:dsp-gauss-spectrum, với $w = w_0$, vào @eq:dsp-packet, rồi đưa thừa số không phụ thuộc vào $q$ ra ngoài. Với $\xi = x - v_\mathrm{g}t$, khoảng cách tới tâm đang chuyển động,
$$ y = \mathrm{Re}\left[e^{i(k_0x - \omega(k_0)t)}\,\frac{y_0w_0}{2\sqrt{\pi}}\int_{-\infty}^{\infty} e^{-\alpha q^2 + iq\xi}\,\mathrm{d}q\right], \qquad \alpha = \frac{w_0^2 + 2i\omega''t}{4}. $$
Hai số hạng chứa $q^2$ đã được gộp lại thành $\alpha q^2$. Tích phân là một tích phân Gauss:
$$ \int_{-\infty}^{\infty} e^{-\alpha q^2 + iq\xi}\,\mathrm{d}q = \sqrt{\frac{\pi}{\alpha}}\;e^{-\xi^2/(4\alpha)}. $$
Kết quả quen thuộc này vẫn đúng khi $\alpha$ là số phức, miễn là phần thực của $\alpha$ dương, như ở đây. Thừa số phía trước trở thành $(y_0w_0/(2\sqrt{\pi}))\sqrt{4\pi/(w_0^2 + 2i\omega''t)}$, nên
$$ y = \mathrm{Re}\left[e^{i(k_0x - \omega(k_0)t)}\,\frac{y_0w_0}{\sqrt{w_0^2 + 2i\omega''t}}\,\exp\left(-\frac{\xi^2}{w_0^2 + 2i\omega''t}\right)\right]. $$
Tại $t = 0$ biểu thức này là @eq:dsp-gauss-packet, điều đó kiểm tra lại các biên độ ở @eq:dsp-gauss-spectrum. Đường bao là độ lớn của số phức trong ngoặc. Độ lớn của $e^{z}$ là $e^{\mathrm{Re}\,z}$, và
$$ \mathrm{Re}\,\frac{1}{w_0^2 + 2i\omega''t} = \frac{w_0^2}{w_0^4 + 4\omega''^2t^2}. $$
Vậy đường bao là một hàm Gauss $e^{-\xi^2/w^2}$ với
$$ w^2 = \frac{w_0^4 + 4\omega''^2t^2}{w_0^2}, \qquad\text{that is}\qquad w(t) = w_0\sqrt{1 + \left(\frac{t}{t_\mathrm{s}}\right)^2}, \quad t_\mathrm{s} = \frac{w_0^2}{2|\omega''|}. $$ {#eq:dsp-packet-width}
Độ lớn của $w_0^2 + 2i\omega''t$ là $\sqrt{w_0^4 + 4\omega''^2t^2} = w_0w$, nên độ cao của đường bao tại tâm là $y_0w_0/\sqrt{w_0w} = y_0\sqrt{w_0/w}$.
:::

Hãy đọc @eq:dsp-packet-width.

- Bó sóng chỉ loe rộng do $\omega''$, độ cong của đồ thị $\omega(k)$. Thời gian $t_\mathrm{s}$ cho thang đo: khi $t \ll t_\mathrm{s}$ độ rộng hầu như không đổi, tại $t = t_\mathrm{s}$ nó bằng $\sqrt{2}\,w_0$, và tại $t = \sqrt{3}\,t_\mathrm{s}$ nó đã tăng gấp đôi.
- Khi $t \gg t_\mathrm{s}$, độ rộng tăng tỉ lệ với thời gian, $w \approx 2|\omega''|t/w_0$. Điều này có một ý nghĩa đơn giản. Dải số sóng có nửa độ rộng $2/w_0$, nên các vận tốc nhóm trong bó sóng khác $v_\mathrm{g}$ tới khoảng $|\omega''| \times 2/w_0$. Sau một thời gian dài, mỗi phần của bó sóng đã chuyển động với vận tốc nhóm riêng của nó, và các phần trải ra trên một đoạn $2|\omega''|t/w_0$.
- Một bó sóng hẹp có dải rộng, nên nó loe rộng nhanh hơn: $t_\mathrm{s}$ tăng theo $w_0^2$. Về sau, bó sóng lúc đầu hẹp nhất lại là bó rộng nhất.
- Độ cao giảm theo $\sqrt{w_0/w}$, nên bình phương độ cao nhân với độ rộng không đổi. Năng lượng của bó sóng không mất đi; cùng một năng lượng trải ra trên một đoạn dài hơn.

Mô phỏng `packet` (sims/M2/packet) kiểm tra @eq:dsp-packet-width mà không dùng chuỗi Taylor. Nó cho một bó sóng Gauss chuyển động với $\omega(k)$ chính xác của bốn môi trường, mỗi môi trường được đổi thang sao cho $k_0 = 1$ và $\omega(k_0) = 1$, và với $w_0 = 14{,}1$, hơn hai bước sóng một chút. Sau thời gian 200, khoảng 32 chu kì, độ rộng đã tăng theo hệ số 2,688 trên một sợi dây cứng, trong khi @eq:dsp-packet-width cho 2,693, và theo hệ số 1,121 trên nước sâu, trong khi công thức cho 1,118. Tâm của bó sóng chuyển động với trung bình của vận tốc nhóm trên cả dải, và trung bình này khác $v_\mathrm{g}$ tại $k_0$ nhiều nhất 0,2 phần trăm.

## Bao lâu thì một bó sóng loe rộng {#sec:dsp-spreading-time}

::: example ex:dsp-swell-spread (Một nhóm sóng lừng loe rộng)
Một nhóm sóng lừng có chu kì $T = \qty{10}{s}$ đi qua vùng nước sâu. Lúc đầu nhóm sóng có độ rộng $w_0 = \qty{1.0}{km}$. Dùng hệ thức của nước sâu $\omega^2 = gk$, mà @sec:dsp-water phát biểu. (a) Tìm thời gian loe rộng $t_\mathrm{s}$. (b) Sau bao lâu nhóm sóng tăng gấp đôi độ rộng, và trong thời gian đó nó đi được bao xa? (c) Độ rộng của nó là bao nhiêu khi nó tới một bờ biển cách \qty{3000}{km}? @fig:dsp-spreading vẽ độ rộng theo thời gian với ba độ rộng ban đầu.

*Ước lượng.* Như ở @sec:dsp-phase-group, $\omega = 2\pi/T = \qty{0.628}{rad/s}$, $k_0 = \omega^2/g = \qty{0.04024}{rad/m}$ và $v_\mathrm{g} = \omega/(2k_0) = \qty{7.81}{m/s}$. Dải số sóng là $k_0 \pm 2/w_0 = k_0 \pm \qty{0.0020}{rad/m}$. Với $v_\mathrm{g} = \tfrac{1}{2}\sqrt{g/k}$, vận tốc nhóm ở hai mép của dải là \qty{8.01}{m/s} và \qty{7.62}{m/s}, chênh nhau \qty{0.39}{m/s}. Với tốc độ đó, hai phần của nhóm sóng tách xa nhau một đoạn $w_0$ trong khoảng $\qty{1000}{m}/(\qty{0.39}{m/s}) \approx \qty{2600}{s}$. Vậy độ rộng sẽ thay đổi sau một hoặc hai giờ.

*Lời giải.* (a) Từ $\omega = \sqrt{gk}$, $\mathrm{d}\omega/\mathrm{d}k = \tfrac{1}{2}g^{1/2}k^{-1/2}$ và $\omega'' = -\tfrac{1}{4}g^{1/2}k^{-3/2}$. Tại $k_0$,
<!-- phb:allow N001 phb does not read |omega''|; the chain is checked by hand: 97.0 m^2/s and 5160 s -->
$$ |\omega''| = \frac{1}{4}\sqrt{g}\,k_0^{-3/2} = \qty{97.0}{m^2/s}, \qquad t_\mathrm{s} = \frac{w_0^2}{2|\omega''|} = \frac{(\qty{1000}{m})^2}{2 \times \qty{97.0}{m^2/s}} = \qty{5160}{s} = \qty{1.43}{h}. $$
(b) Độ rộng tăng gấp đôi tại $t = \sqrt{3}\,t_\mathrm{s} = \qty{2.48}{h}$. Trong thời gian đó nhóm sóng đi được $v_\mathrm{g}t = \qty{7.81}{m/s} \times \qty{8930}{s} = \qty{69.7}{km}$.

(c) Nhóm sóng tới bờ biển sau $t = \qty{3000}{km}/(\qty{7.81}{m/s}) = \qty{3.84e5}{s} = \qty{107}{h}$, tức là khoảng 75 lần $t_\mathrm{s}$. Khi đó @eq:dsp-packet-width cho $w \approx w_0 \times 75 = \qty{75}{km}$. Một nhóm sóng lừng ngắn trở thành một đoàn sóng dài, với các sóng dài hơn ở phía trước. @sec:dsp-swell-wake dùng thứ tự này để tìm khoảng cách tới một cơn bão.
:::

::: figure fig:dsp-spreading {fig=m2-10-spreading width=0.8}
Độ rộng của một nhóm sóng lừng chu kì \qty{10}{s} theo thời gian, từ @eq:dsp-packet-width, với ba độ rộng ban đầu. Chấm tròn đánh dấu $t_\mathrm{s}$ với $w_0 = \qty{1}{km}$, và đường chấm chấm là đường tiệm cận về sau của nó, $2|\omega''|t/w_0$. Nhóm sóng hẹp nhất bắt đầu loe rộng sớm nhất, sau đó rộng ra nhanh nhất.
:::

## Không tán sắc thì không loe rộng {#sec:dsp-no-spreading}

Trên một sợi dây, $\omega = vk$. Khi đó $\omega'' = 0$, thời gian $t_\mathrm{s}$ là vô hạn, và @eq:dsp-packet-width nói rằng độ rộng không bao giờ thay đổi. Thực ra kết quả này không cần đến dạng Gauss hay chuỗi Taylor.

::: derivation der:dsp-no-dispersion (Một môi trường không có tán sắc)
Cho $\omega(k) = vk$ với mọi $k$, với $v$ là một hằng số. Với mọi $k \ne 0$,
$$ v_\mathrm{p} = \frac{vk}{k} = v, \qquad v_\mathrm{g} = \frac{\mathrm{d}(vk)}{\mathrm{d}k} = v, $$
nên vận tốc nhóm và vận tốc pha bằng nhau. Thay $\omega(k) = vk$ vào @eq:dsp-packet. Khi đó $kx - \omega(k)t = k(x - vt)$, và
$$ y(x, t) = \mathrm{Re}\int_{-\infty}^{\infty} A(k)\,e^{ik(x - vt)}\,\mathrm{d}k = y(x - vt, 0). $$
Một sóng có hình dạng bất kì chuyển động với tốc độ $v$ và giữ nguyên chính xác hình dạng của nó.
:::

::: lean der:dsp-no-dispersion
Lean kiểm tra ba bước cho $\omega(k) = vk$ với mọi $v$ thực: $vk/k = v$ với $k \ne 0$, đạo hàm của $vk$ là $v$, và $y(x, t) = y(x - vt, 0)$ tại mọi $x$ và $t$. Nó lấy $y$ như trong @eq:dsp-packet, phần thực của tích phân theo $k$ của $A(k)\,e^{i(kx - \omega(k)t)}$, với mọi hàm phức $A$. Lean không cần điều kiện nào cho $A$, vì hai hàm dưới dấu tích phân bằng nhau tại mọi $k$.
:::

@fig:dsp-packet-move (a) vẽ trường hợp này. Một xung trên sợi dây tới đầu kia với đúng hình dạng nó có lúc đầu, và đó là lí do một môi trường không có tán sắc có thể mang tín hiệu đi xa. Điều ngược lại cũng đúng: khi đồ thị của $\omega(k)$ uốn cong gần $k_0$, $\omega'' \ne 0$ và mọi bó sóng đều loe rộng trong một thời gian cỡ $t_\mathrm{s}$. Một đồ thị thẳng không đi qua gốc tọa độ là một trường hợp đặc biệt. Khi đó $\omega'' = 0$ và đường bao giữ nguyên hình dạng, nhưng $v_\mathrm{p} \ne v_\mathrm{g}$, nên các đỉnh sóng vẫn trượt qua đường bao.

::: check chk:dsp-packets
1. Hai bó sóng trên nước sâu có cùng $k_0$. Một bó lúc đầu rộng \qty{1}{km} và bó kia rộng \qty{2}{km}. Bó nào có thời gian loe rộng dài hơn, và dài hơn bao nhiêu lần?
2. Một bó sóng Gauss đi được \qty{30}{m} dọc theo một sợi dây đồng chất không có hạt. Độ rộng của nó thay đổi thế nào?
3. Một bó sóng trên chuỗi hạt có số sóng trung tâm $k_0 = \pi/a$. Đỉnh của nó có chuyển động không? Nó có loe rộng không?
:::
