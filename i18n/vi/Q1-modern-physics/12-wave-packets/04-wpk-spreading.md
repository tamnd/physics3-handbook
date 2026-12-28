---
title: Sự nhoè của một bó sóng tự do
source: content/Q1-modern-physics/12-wave-packets/04-wpk-spreading.md
source_hash: "eb579e27"
translator: agent
reviewed_by: ""
---

Mục 1 cho bó sóng chuyển động với vận tốc nhóm và bỏ đi một số hạng của chuỗi Taylor. Chính số hạng ấy làm một bó sóng vật chất rộng ra khi chuyển động, ngay cả trong chân không, khi không có lực nào tác dụng lên nó. Mục này tìm xem nó rộng ra nhanh đến đâu, và vì sao một electron nhoè ra chỉ trong một phần nhỏ của femtô giây còn một hạt bụi thì mất cả năm.

## Mỗi số sóng có một tốc độ riêng

Trong một bó sóng tự do, sóng có số sóng $k$ ứng với một hạt có tốc độ $\hbar k/m$. Những phần của bó sóng có $k$ lớn hơn chạy lên trước, còn những phần có $k$ nhỏ hơn tụt lại sau. Không có gì làm thay đổi các biên độ $\phi(k)$, vì hạt tự do giữ nguyên động lượng, nên $\Delta p_x$ không đổi. Độ trải của vị trí thì tăng lên. Sự tăng này là **sự nhoè của bó sóng**.

Với bó sóng Gauss, tích phân @eq:wpk-packet-t tính được chính xác, vì $\omega(k) = \hbar k^2/2m$ không có số hạng nào bậc cao hơn $k^2$. Kết quả là định lí dưới đây.

::: theorem thm:wpk-spreading (Độ rộng của một bó sóng Gauss tự do) {lean="none: a target for the free particle of Physlib when it exists; the algebra matches eq:dsp-packet-width of M2"}
Một hạt tự do khối lượng $m$, chuyển động chậm so với ánh sáng, bắt đầu tại $t = 0$ ở bó sóng Gauss @eq:wpk-gauss-x. Độ rộng ban đầu của nó là $\sigma_0$ và số sóng trung bình là $k_0$. Tại thời điểm $t$, mật độ $|\psi|^2$ của nó là một hàm Gauss có tâm tại $x = \hbar k_0t/m$ và độ lệch chuẩn
$$
\sigma(t) = \sigma_0\sqrt{1 + \left(\frac{t}{\tau}\right)^2}, \qquad \tau = \frac{2m\sigma_0^2}{\hbar}.
$$ {#eq:wpk-spreading}
Mật độ $|\phi|^2$ không thay đổi, và $\Delta k = 1/(2\sigma_0)$ ở mọi thời điểm.
:::

M2 đã tìm ra cùng định luật này cho mọi bó sóng có đường $\omega(k)$ cong (@eq:dsp-packet-width). Độ rộng $w$ ở đó là nửa bề rộng của đường bao tại độ cao bằng $1/e$ độ cao cực đại. Theo ngôn ngữ của chương này, đó là $2\sigma$. Với $w_0 = 2\sigma_0$ và $\omega'' = \hbar/m$, thời gian $t_\mathrm{s} = w_0^2/(2\omega'')$ của M2 chính là $\tau$ của @eq:wpk-spreading. Với sóng vật chất, kết quả này là chính xác, không chỉ là một hiệu chỉnh bậc nhất.

Bó sóng trên @fig:wpk-spreading bắt đầu ở trạng thái đứng yên, với $k_0 = 0$. Nó giữ nguyên tâm và rộng dần ra. Đến $t = 3\tau$, nó rộng gấp $\sqrt{10} = 3{,}16$ lần và thấp đi cũng chừng ấy lần, vì diện tích của nó luôn bằng 1.

::: figure fig:wpk-spreading {fig=q1-12-spreading width=1 interactive=wpk-spread}
Một bó sóng Gauss tự do bắt đầu ở trạng thái đứng yên với độ rộng $\sigma_0$, vẽ tại các thời điểm 0; $\tau$; $2\tau$; $3\tau$ và $4\tau$, với $\tau = 2m\sigma_0^2/\hbar$. Độ rộng tăng theo $\sigma_0\sqrt{1 + (t/\tau)^2}$, còn độ cao giảm theo cùng tỉ lệ, nên diện tích dưới mỗi đường bằng 1.
:::

Ở các thời điểm muộn, $t \gg \tau$, @eq:wpk-spreading trở thành
$$
\sigma(t) \approx \frac{\hbar t}{2m\sigma_0} = \frac{\Delta p_x}{m}\,t.
$$ {#eq:wpk-late}
Đây là độ trải của tốc độ nhân với thời gian, giống như một đoàn người chạy xuất phát cùng lúc với tốc độ hơi khác nhau. Xuất phát hẹp nghĩa là tốc độ trải rộng, nên bó sóng càng hẹp thì càng nhoè nhanh. Nén $\sigma_0$ đi mười lần thì độ rộng ở thời điểm muộn tăng nhanh gấp mười lần.

Tại $t = 0$, hàm Gauss có tích nhỏ nhất, $\Delta x\,\Delta p_x = \hbar/2$. Về sau, tích bằng $(\hbar/2)\sqrt{1 + (t/\tau)^2}$, lớn hơn giới hạn. Độ trải của động lượng vẫn như cũ. Nhưng lúc này bó sóng có các phần nhanh ở phía trước và các phần chậm ở phía sau, nên vị trí và động lượng liên hệ với nhau. Cho một bó sóng như thế chạy ngược thời gian thì nó hẹp lại tới độ rộng nhỏ nhất, rồi lại nhoè ra.

## Thời gian để rộng gấp đôi

Bó sóng rộng gấp đôi lúc đầu khi $1 + (t/\tau)^2 = 4$, nên thời gian để rộng gấp đôi là
$$
t_2 = \sqrt{3}\,\tau = \frac{2\sqrt{3}\,m\sigma_0^2}{\hbar}.
$$ {#eq:wpk-doubling}
Nó tỉ lệ với khối lượng và với bình phương độ rộng ban đầu. Một vật nặng hơn một nghìn lần, ở trong một bó sóng rộng hơn một nghìn lần, cần thời gian dài hơn $10^9$ lần để rộng gấp đôi.

::: example ex:wpk-doubling (Một electron và một hạt bụi)
Tìm thời gian để rộng gấp đôi của hai bó sóng. (a) Một electron bắt đầu với $\sigma_0 = \qty{0.10}{nm}$. (b) Một hạt bụi khối lượng $\qty{1.0e-15}{kg}$ bắt đầu với $\sigma_0 = \qty{1.0}{\micro m}$. Một hạt cỡ $\qty{1}{\micro m}$, với khối lượng riêng $\qty{2000}{kg/m^3}$ của đá, có khối lượng xấp xỉ như vậy.

(a) Với electron,
$$
\tau = \frac{2 \times \qty{9.109e-31}{kg} \times (\qty{1.0e-10}{m})^2}{\qty{1.0546e-34}{J.s}} = \qty{1.73e-16}{s},
$$
nên $t_2 = \sqrt{3}\,\tau = \qty{3.0e-16}{s}$, một phần ba femtô giây. Một electron được thả tự do trong một vùng cỡ nguyên tử sẽ trải ra gấp đôi kích thước đó trong lúc ánh sáng đi được $\qty{90}{nm}$.

(b) Với hạt bụi, $\tau = 2 \times \qty{1.0e-15}{kg} \times (\qty{1.0e-6}{m})^2/\hbar = \qty{1.90e7}{s}$, và $t_2 = \qty{3.28e7}{s}$, khoảng một năm. Khối lượng lớn hơn $1{,}1 \times 10^{15}$ lần và $\sigma_0^2$ lớn hơn $10^8$ lần, nên thời gian dài hơn khoảng $10^{23}$ lần.
:::

Một năm đủ ngắn để ta phải hỏi vì sao không ai thấy hạt bụi nhoè ra. Một hạt bụi trong không khí bị khoảng $10^{16}$ phân tử khí va vào mỗi giây. Mỗi cú va chạm cho môi trường xung quanh biết hạt bụi ở đâu, và bó sóng không bao giờ có thời gian để nhoè ra. Trong chân không hoàn hảo, hạt bụi vẫn mang nhiệt. Ở nhiệt độ phòng, chuyển động nhiệt làm tốc độ của nó theo một trục trải ra cỡ $\sqrt{k_\mathrm{B}T/m} = \qty{2.0}{mm/s}$. Con số đó gấp khoảng $4 \times 10^{10}$ lần độ trải lượng tử $\hbar/(2m\sigma_0) = \qty{5.3e-14}{m/s}$. @fig:wpk-sigma-time đặt electron và hạt bụi trên cùng một cặp trục logarit.

::: figure fig:wpk-sigma-time {fig=q1-12-sigma-time width=1}
Độ rộng $\sigma(t)$ theo @eq:wpk-spreading của một electron với $\sigma_0 = \qty{0.1}{nm}$ và của một hạt bụi $\qty{1e-15}{kg}$ với $\sigma_0 = \qty{1}{\micro m}$, trên các trục logarit. Mỗi đường nằm ngang cho đến khoảng thời gian $\tau$ của nó, rồi tăng tỉ lệ với $t$, @eq:wpk-late. Các chấm đánh dấu thời gian để rộng gấp đôi, $\qty{3.0e-16}{s}$ và $\qty{3.3e7}{s}$.
:::

## Những bó sóng giữ nguyên hình dạng

Ánh sáng trong chân không có $\omega = ck$ và $\omega'' = 0$. Mọi sóng phẳng của nó đều chuyển động với tốc độ $c$, và một xung sáng giữ nguyên hình dạng mãi mãi (@sec:dsp-no-spreading). Một xung sáng ngắn trong thuỷ tinh thì có nhoè ra, vì trong thuỷ tinh đường $\omega(k)$ bị cong. Các xung trong sợi quang nhoè ra vì lí do này, và các kĩ sư khắc phục nó bằng một đoạn sợi uốn cong $\omega(k)$ theo chiều ngược lại. Sự nhoè của bó sóng electron có cùng nguyên nhân, đó là đường cong $\omega = \hbar k^2/2m$. Với một hạt tự do có khối lượng, không thể tắt được hiện tượng này.

Theo phương ngang, sự nhoè của bó sóng chính là sự nhiễu xạ của Chương 11. Một bó sóng rời khỏi một khe hẹp sẽ trải rộng trên màn, như @sec:wpk-heisenberg đã tìm ra. Dọc theo đường đi, sự nhoè chỉ làm thời điểm đến kém chắc chắn hơn. Mỗi bó sóng vẫn chứa một electron, và electron ấy được tìm thấy tại một chỗ.

::: check chk:wpk-spreading
1. Tìm $\tau$ của một bó sóng electron với $\sigma_0 = \qty{1.0}{nm}$.
2. Độ rộng ban đầu của một bó sóng tăng gấp đôi. Thời gian để rộng gấp đôi của nó thay đổi bao nhiêu lần?
3. Một bó sóng tự do nhoè ra theo $x$. Vì sao độ trải động lượng của nó không đổi?
:::
