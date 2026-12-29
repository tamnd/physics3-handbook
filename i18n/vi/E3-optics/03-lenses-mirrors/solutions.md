---
title: Lời giải
source: content/E3-optics/03-lenses-mirrors/solutions.md
source_hash: "50ba33ae"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lns-ready
1. $\sin\theta_2 = \sin 10{,}0^\circ/1{,}52 = 0{,}1142$, nên $\theta_2 = 6{,}56^\circ$. Quy tắc $\theta_2 \approx \theta_1/n$ cho $6{,}58^\circ$, chỉ lớn hơn $0{,}02^\circ$.
2. $30/1{,}333 = \qty{22.5}{cm}$.
3. Tia phản xạ đi ra dưới góc $25^\circ$ ở phía bên kia pháp tuyến, nên góc giữa hai tia là $50^\circ$.
4. $h' = 8{,}0 \times 0{,}10/40 = \qty{0.020}{m}$, tức \qty{20}{mm}. Ảnh bị lộn ngược.
5. $1/x = 1/30 - 1/40 = 1/120$, nên $x = 120$. Góc là $2{,}0/100 = 0{,}020$ rad, tức $1{,}15^\circ$.
:::

::: answer chk:lns-surface
1. Theo @eq:lns-surface-focus, $s_\mathrm{i} = 1{,}333 \times 20/0{,}333 = \qty{80}{cm}$, trong nước.
2. Trong gần đúng cận trục, độ cao $h$ bị giản ước khỏi phương trình, nên mọi tia đều cho cùng $s_\mathrm{i}$. Với góc lớn, sin nhỏ hơn góc, độ cao không giản ước được, và các tia ở ngoài cắt trục gần hơn.
3. Mặt lồi về phía ánh sáng có tâm ở bên phải, nên $R > 0$. Mặt lồi về phía ngược lại có tâm ở bên trái, nên $R < 0$.
4. Sai số vào khoảng $\theta^2/6 = 0{,}01$, nên $\theta = 0{,}245$ rad, tức khoảng $14^\circ$.
5. Mọi khoảng cách trong @ex:lns-ball đều tỉ lệ với đường kính. Vậy tiêu điểm ở sau quả cầu $2 \times 2{,}31 = \qty{4.62}{mm}$.
:::

::: answer chk:lns-thin-lens
1. $1/f = 0{,}50 \times (1/100 + 1/100) = \qty{0.010}{mm^{-1}}$, nên $f = \qty{100}{mm}$.
2. Thấu kính phân kì, có $f = 1/(-4{,}0) = -\qty{0.25}{m}$.
3. $P = 5{,}0 - 2{,}0 = 3{,}0\ \mathrm{D}$, nên $f = \qty{0.33}{m}$.
4. Tia qua tâm. Ở đó hai mặt song song với nhau, nên thấu kính tác dụng như một bản mỏng. Bản mỏng làm tia dịch đi một chút nhưng không làm tia đổi hướng.
5. Mặt Trời ở rất xa, nên ảnh của nó nằm trên mặt phẳng tiêu, cách thấu kính \qty{0.10}{m}.
:::

::: answer chk:lns-images
1. $1/s_\mathrm{i} = 1/0{,}20 - 1/0{,}30$, nên $s_\mathrm{i} = \qty{0.60}{m}$ và $m = -0{,}60/0{,}30 = -2{,}0$. Ảnh là ảnh thật và lộn ngược.
2. $1/s_\mathrm{i} = 1/0{,}20 - 1/0{,}10$, nên $s_\mathrm{i} = -\qty{0.20}{m}$ và $m = +2{,}0$. Ảnh là ảnh ảo và cùng chiều với vật.
3. Tại $s_\mathrm{o} = 2f$. Khi đó $s_\mathrm{i} = 2f$ và $m = -1$.
4. $50 \times 9{,}0 \times 10^{-3} = \qty{0.45}{mm}$.
5. Không, vì không có ánh sáng nào tới chỗ của ảnh ảo. Có. Các tia tới mắt loe ra như thể đi ra từ ảnh. Mắt hội tụ chúng như các tia từ một vật.
:::

::: answer chk:lns-mirrors
1. $f = -R/2 = \qty{0.20}{m}$. Khi đó $1/s_\mathrm{i} = 1/0{,}20 - 1/0{,}60$, nên $s_\mathrm{i} = \qty{0.30}{m}$ ở trước gương, là ảnh thật, với $m = -0{,}50$.
2. Một chùm sáng song song.
3. Với $f < 0$ và $s_\mathrm{o} > 0$, $1/s_\mathrm{i} = 1/f - 1/s_\mathrm{o}$ âm. Vậy $s_\mathrm{i} < 0$, và ảnh nằm sau gương.
4. Quả cầu là gương cầu lồi có $R = +\qty{0.10}{m}$, nên $f = -\qty{0.050}{m}$. Khi đó $1/s_\mathrm{i} = -20 - 2{,}0 = -\qty{22}{m^{-1}}$, nên $s_\mathrm{i} = -\qty{0.045}{m}$, và $m = +0{,}091$.
5. Ảnh cùng chiều và là ảnh ảo, nên $s_\mathrm{i} = -3s_\mathrm{o}$. Khi đó $1/s_\mathrm{o} - 1/(3s_\mathrm{o}) = 1/0{,}25$, cho $s_\mathrm{o} = \qty{0.17}{m}$.
:::

::: answer chk:lns-matrices
1. Tính bằng milimét, $\mathsf{T}(30)$ có các hàng $(1, 30)$ và $(0, 1)$. $\mathsf{L}(-100)$ có các hàng $(1, 0)$ và $(0{,}01, 1)$, vì $-1/f = +\qty{0.01}{mm^{-1}}$.
2. Độ cao vẫn là \qty{2}{mm}. Góc trở thành $0{,}01 - 2/50 = -0{,}03$, nên tia giờ đi xuống về phía trục.
3. Ánh sáng gặp bộ phận thứ nhất trước, nên ma trận của nó phải tác dụng lên tia trước. Ma trận tác dụng lên cột ở bên phải nó, nên bộ phận thứ nhất đứng sát tia, ở bên phải.
4. $1/f = 1/100 + 1/100 - 100/(100 \times 100) = \qty{0.01}{mm^{-1}}$, nên $f = \qty{100}{mm}$.
5. $M_{12}$. Khi đó độ cao trên màn không phụ thuộc vào góc. Vậy mọi tia từ một điểm của vật gặp nhau tại một điểm trên màn.
:::

::: answer chk:lns-aberrations
1. $\sin\theta_1 = 0{,}400$, nên $\theta_1 = 23{,}58^\circ$, và $\sin\theta_2 = 0{,}2632$, nên $\theta_2 = 15{,}26^\circ$. Khi đó $z = 2{,}0/\sin 16{,}64^\circ = \qty{6.98}{mm}$ tính từ tâm, tức ở sau quả cầu \qty{1.98}{mm}. Điểm đó gần hơn tiêu điểm cận trục \qty{0.33}{mm}, sát với luật $h^2$, $4 \times \qty{0.080}{mm}$.
2. Bán kính vết mờ tăng theo $h^3$, nên giảm $2^3 = 8$ lần.
3. Thủy tinh có chiết suất với ánh sáng lam lớn hơn với ánh sáng đỏ. Độ tụ của thấu kính tăng theo $n - 1$, nên thấu kính mạnh hơn với ánh sáng lam.
4. $\Delta f = f/V_\mathrm{d} = 200/50 = \qty{4.0}{mm}$.
5. Thủy tinh crown, ít tách màu hơn, làm thấu kính hội tụ. Thấu kính flint phân kì triệt tiêu màu của thấu kính crown, nhưng cũng triệt tiêu một phần độ tụ của nó. Vì vậy thấu kính crown phải mạnh hơn cả cặp, $P_1 = PV_1/(V_1 - V_2) > P$.
:::

::: answer chk:lns-torch-lab
1. Đồ thị $s_\mathrm{i}$ theo $s_\mathrm{o}$ là hypebol, khó kiểm tra hình dạng bằng mắt. Đồ thị các nghịch đảo là đường thẳng có hệ số góc $-1$, dễ khớp và dễ kiểm tra. Nó cắt cả hai trục tại $1/f$.
2. Đường thẳng cắt trục ngang tại chỗ $1/s_\mathrm{i} = 0$, ở $1/s_\mathrm{o}$ gần $9{,}9\ \mathrm{m}^{-1}$. Khi đó vật ở tiêu điểm, và ảnh ở xa vô cùng.
3. Số đọc ở $s_\mathrm{o} = \qty{200}{mm}$, với $s_\mathrm{i} = \qty{204}{mm}$ và $m = -1{,}02$. Vật ở gần $2f$.
4. Cái cây không ở xa vô cùng. Công thức thấu kính mỏng đặt ảnh của nó ở $101{,}8 \times 6000/(6000 - 101{,}8) = \qty{103.6}{mm}$, xa hơn mặt phẳng tiêu khoảng \qty{1.8}{mm}.
5. $43{,}3 \times 6{,}9/24 = \qty{12.4}{mm}$.
:::

## Bài tập

::: answer exr:lns-fish-bowl
(a) $s_\mathrm{i} = -\qty{4.09}{cm}$: ảnh ảo ở trong thành bể \qty{4.09}{cm}. (b) $m = 1{,}09$, lớn hơn 9 phần trăm. (c) $s_\mathrm{i} = -\qty{15}{cm}$, ngay chỗ con cá, với $m = 1{,}333$.
:::

::: solution exr:lns-fish-bowl
(a) Ánh sáng đi từ con cá tới mắt. Tâm bể nằm về phía con cá, bên trái thành bể. Vậy $R = -\qty{15}{cm}$, với $n_1 = 1{,}333$, $n_2 = 1$ và $s_\mathrm{o} = \qty{5.0}{cm}$. @eq:lns-surface cho
$$ \frac{1}{s_\mathrm{i}} = \frac{1 - 1.333}{-15} - \frac{1.333}{5.0} = 0.0222 - 0.2666 = -\qty{0.2444}{cm^{-1}} , $$
nên $s_\mathrm{i} = -\qty{4.09}{cm}$. Ảnh là ảnh ảo, ở trong thành bể \qty{4.09}{cm}, gần bạn hơn con cá một chút.

(b) $m = -1{,}333 \times (-4{,}09)/(1 \times 5{,}0) = 1{,}09$. Con cá trông lớn hơn 9 phần trăm.

(c) Với $s_\mathrm{o} = \qty{15}{cm}$, $1/s_\mathrm{i} = 0{,}0222 - 0{,}0889 = -\qty{0.0667}{cm^{-1}}$, nên $s_\mathrm{i} = -\qty{15}{cm}$. Ảnh ở tâm, đúng chỗ con cá, và $m = 1{,}333 \times 15/15 = 1{,}333$. Các tia từ tâm gặp thành bể theo pháp tuyến và không bị bẻ, nên vị trí giữ nguyên. Nhưng con cá trông lớn hơn một phần ba.
:::

::: answer exr:lns-glass-rod
(a) $s_\mathrm{i} = \qty{12.0}{cm}$, ảnh thật ở trong thanh. (b) $s_\mathrm{i} = -\qty{18.0}{cm}$, ảnh ảo ở trong nước. (c) $m = -1{,}0$ trong không khí và $m = +2{,}0$ dưới nước.
:::

::: solution exr:lns-glass-rod
(a) Trong không khí, $n_1 = 1$, $n_2 = 1{,}50$ và $R = +\qty{2.0}{cm}$. Khi đó $1/8{,}0 + 1{,}50/s_\mathrm{i} = 0{,}50/2{,}0 = 0{,}25$, nên $1{,}50/s_\mathrm{i} = 0{,}125$ và $s_\mathrm{i} = \qty{12.0}{cm}$. Ảnh là ảnh thật, ở trong thanh.

(b) Dưới nước, $n_1 = 1{,}333$. Khi đó $1{,}333/8{,}0 + 1{,}50/s_\mathrm{i} = 0{,}167/2{,}0 = 0{,}0835$, nên $1{,}50/s_\mathrm{i} = 0{,}0835 - 0{,}1666 = -0{,}0831$ và $s_\mathrm{i} = -\qty{18.0}{cm}$. Ảnh là ảnh ảo, ở trước đầu thanh \qty{18.0}{cm}, trong nước.

(c) Trong không khí, $m = -(1 \times 12{,}0)/(1{,}50 \times 8{,}0) = -1{,}0$, ảnh thật và lộn ngược. Dưới nước, $m = -1{,}333 \times (-18{,}0)/(1{,}50 \times 8{,}0) = +2{,}0$, ảnh ảo và cùng chiều. Nước làm mất phần lớn độ bẻ tia ở mặt phân cách.
:::

::: answer exr:lns-bead
(a) Ở sau hạt \qty{0.23}{mm}. (b) Ở sau giọt \qty{2.0}{mm}. (c) Ở khoảng tiêu điểm, cách thủy tinh \qty{0.23}{mm}.
:::

::: solution exr:lns-bead
(a) Tiêu điểm cách tâm $1{,}52 \times 1{,}0/(4 \times 0{,}52) = \qty{0.731}{mm}$, nên nằm sau hạt $0{,}731 - 0{,}50 = \qty{0.23}{mm}$.

(b) Với giọt nước, tiêu điểm cách tâm $1{,}333 \times 4{,}0/(4 \times 0{,}333) = \qty{4.0}{mm}$, tức ở sau giọt \qty{2.0}{mm}.

(c) Đảo chiều các tia. Ánh sáng từ một điểm tại tiêu điểm ló ra khỏi hạt thành chùm song song. Mắt hội tụ ánh sáng song song mà không phải điều tiết. Vì vậy vật phải đặt ở khoảng tiêu điểm, cách thủy tinh \qty{0.23}{mm}. Thấu kính tiêu cự ngắn như vậy làm vật nhỏ chiếm một góc lớn ở mắt. Chương 4 tìm số bội giác.
:::

::: answer exr:lns-ball-formula
(a) Tiêu điểm cách tâm $nD/\big(4(n - 1)\big)$. (b) $s_\mathrm{i} = D(2 - n)/\big(4(n - 1)\big)$, bằng \qty{2.31}{mm} với quả cầu của @ex:lns-ball; khi $n > 2$ nó âm, và ánh sáng ló ra như từ một điểm trong quả cầu.
:::

::: solution exr:lns-ball-formula
(a) Tại mặt trước, $n_1 = 1$, $n_2 = n$ và $R = D/2$. Các tia song song hội tụ về điểm $s_1 = nD/\big(2(n - 1)\big)$ ở sau mặt trước. Với mặt sau, điểm này là vật tại
$$ s_\mathrm{o} = D - \frac{nD}{2(n - 1)} = \frac{D(n - 2)}{2(n - 1)} , $$
với $n_1 = n$, $n_2 = 1$ và $R = -D/2$. Khi đó @eq:lns-surface cho
$$ \frac{1}{s_\mathrm{i}} = \frac{2(n - 1)}{D} - \frac{2n(n - 1)}{D(n - 2)} = \frac{2(n - 1)}{D}\cdot\frac{-2}{n - 2} = \frac{4(n - 1)}{D(2 - n)} . $$
Vậy $s_\mathrm{i} = D(2 - n)/\big(4(n - 1)\big)$ ở sau mặt sau, và khoảng cách từ tâm là
$$ \frac{D}{2} + \frac{D(2 - n)}{4(n - 1)} = \frac{2D(n - 1) + D(2 - n)}{4(n - 1)} = \frac{nD}{4(n - 1)} . $$

(b) $s_\mathrm{i} = D(2 - n)/\big(4(n - 1)\big)$. Với $n = 1{,}52$ và $D = \qty{10}{mm}$, giá trị này là \qty{2.31}{mm}, như trong @ex:lns-ball. Với $n > 2$, $s_\mathrm{i} < 0$. Khi đó riêng mặt trước đã đưa các tia cắt nhau bên trong quả cầu, tại $nD/\big(2(n - 1)\big) < D$. Các tia loe ra trở lại và rời mặt sau vẫn loe ra, như thể đi ra từ một điểm bên trong quả cầu.
:::

::: hint exr:lns-ball-formula
Mặt trước có $R = D/2$ và tạo ảnh tại $nD/\big(2(n - 1)\big)$. Với mặt sau, có $R = -D/2$, ảnh đó là vật ảo tại $s_\mathrm{o} = D - nD/\big(2(n - 1)\big)$.
:::

::: answer exr:lns-lens-flip
(a) $f = \qty{48.0}{mm}$ và $P = 20{,}8\ \mathrm{D}$. (b) $f = \qty{48.0}{mm}$, như cũ.
:::

::: solution exr:lns-lens-flip
(a) $1/f = 0{,}50 \times (1/40 + 1/60) = \qty{0.02083}{mm^{-1}}$, nên $f = \qty{48.0}{mm}$ và $P = 1/\qty{0.0480}{m} = 20{,}8\ \mathrm{D}$.

(b) Mặt bán kính \qty{60}{mm} giờ đứng trước và lồi về phía ánh sáng, nên $R_1 = +\qty{60}{mm}$. Mặt bán kính \qty{40}{mm} lồi về phía ngược lại, nên $R_2 = -\qty{40}{mm}$. Khi đó $1/f = 0{,}50 \times (1/60 + 1/40)$, cùng tổng như trước, và $f = \qty{48.0}{mm}$.
:::

::: answer exr:lns-reading-glasses
(a) $f = \qty{0.40}{m}$. (b) $s_\mathrm{i} = -\qty{0.67}{m}$, ảnh ảo, cùng chiều và lớn gấp 2,7 lần. (c) Mắt nhìn ảnh, và ảnh nằm xa hơn điểm gần nhất mà mắt này nhìn rõ được.
:::

::: solution exr:lns-reading-glasses
(a) $f = 1/2{,}5 = \qty{0.40}{m}$.

(b) $1/s_\mathrm{i} = 2{,}5 - 1/0{,}25 = -\qty{1.5}{m^{-1}}$, nên $s_\mathrm{i} = -\qty{0.67}{m}$. Ảnh là ảnh ảo, ở phía cuốn sách, cách kính \qty{0.67}{m}, cùng chiều và lớn gấp $0{,}67/0{,}25 = 2{,}7$ lần.

(c) Mắt nhìn ảnh chứ không nhìn cuốn sách. Ảnh ở \qty{0.67}{m}, xa hơn điểm gần nhất mà mắt này nhìn rõ được, nên mắt thấy trang sách rõ nét.
:::

::: answer exr:lns-water-lens
(a) $f = \qty{371}{mm}$. (b) Nước lấy đi phần lớn độ tụ của mặt trước của mắt; kính lặn giữ không khí ở trước mắt.
:::

::: solution exr:lns-water-lens
(a) Trong không khí, thấu kính có $(n - 1) = 0{,}52$. Dưới nước, thừa số là $1{,}52/1{,}333 - 1 = 0{,}140$. Các bán kính giữ nguyên, nên $f$ tăng $0{,}52/0{,}140$ lần: $f = 100 \times 0{,}52/0{,}140 = \qty{371}{mm}$.

(b) Mắt hội tụ phần lớn ở mặt trước, giữa không khí và mắt. Chiết suất của mắt gần bằng chiết suất của nước. Vì vậy dưới nước, mặt này hầu như không bẻ ánh sáng. Mắt mất phần lớn độ tụ, và ảnh rơi xa phía sau màng lưới. Kính lặn giữ không khí ở trước mắt. Mặt kính phẳng không hội tụ, nên mắt làm việc như trong không khí.
:::

::: answer exr:lns-newton
(a) $x_\mathrm{o}x_\mathrm{i} = f^2$. (b) $m = -f/x_\mathrm{o} = -x_\mathrm{i}/f$. (c) $x_\mathrm{i} = \qty{2.6}{mm}$ ở sau $F'$.
:::

::: solution exr:lns-newton
(a) Thay $s_\mathrm{o} = x_\mathrm{o} + f$ và $s_\mathrm{i} = x_\mathrm{i} + f$ vào công thức thấu kính mỏng rồi nhân với $f(x_\mathrm{o} + f)(x_\mathrm{i} + f)$:
$$ f(x_\mathrm{i} + f) + f(x_\mathrm{o} + f) = (x_\mathrm{o} + f)(x_\mathrm{i} + f) . $$
Các số hạng $fx_\mathrm{o}$ và $fx_\mathrm{i}$ triệt tiêu, một số hạng $f^2$ cũng triệt tiêu, còn lại $x_\mathrm{o}x_\mathrm{i} = f^2$.

(b) Với $x_\mathrm{i} = f^2/x_\mathrm{o}$, $s_\mathrm{i} = f(x_\mathrm{o} + f)/x_\mathrm{o}$, nên $m = -s_\mathrm{i}/s_\mathrm{o} = -f/x_\mathrm{o}$. Vì $f/x_\mathrm{o} = x_\mathrm{i}/f$, ta cũng có $m = -x_\mathrm{i}/f$.

(c) $x_\mathrm{o} = 1000 - 50 = \qty{950}{mm}$, nên $x_\mathrm{i} = 50^2/950 = \qty{2.6}{mm}$ ở sau $F'$.
:::

::: answer exr:lns-phone-close
(a) $s_\mathrm{i} = \qty{4.439}{mm}$, nên thấu kính dịch \qty{0.189}{mm}. (b) $m = -0{,}0444$, và ảnh rộng \qty{1.02}{mm}. (c) Gấp 31 lần độ dịch khi chụp người ở \qty{3.0}{m}.
:::

::: solution exr:lns-phone-close
(a) $1/s_\mathrm{i} = 1/4{,}25 - 1/100$, nên $s_\mathrm{i} = \qty{4.439}{mm}$. Thấu kính phải dịch ra xa cảm biến \qty{0.189}{mm}.

(b) $m = -4{,}439/100 = -0{,}0444$, và ảnh của đồng xu rộng $23 \times 0{,}0444 = \qty{1.02}{mm}$.

(c) Với người ở \qty{3.0}{m}, thấu kính dịch \qty{6.0}{\micro m} (@ex:lns-phone), nên ảnh chụp cận cảnh cần độ dịch lớn gấp 31 lần. Điện thoại dùng một động cơ nhỏ để dịch thấu kính.
:::

::: answer exr:lns-projector-design
(a) $m = -83{,}3$. (b) $s_\mathrm{o} = \qty{60.0}{mm}$ và $f = \qty{59.3}{mm}$. (c) Ra xa thấu kính.
:::

::: solution exr:lns-projector-design
(a) $m = -2000/24 = -83{,}3$.

(b) $s_\mathrm{i} = \qty{5000}{mm}$, nên $s_\mathrm{o} = 5000/83{,}3 = \qty{60.0}{mm}$. Khi đó $1/f = 1/60{,}0 + 1/5000$, và $f = \qty{59.3}{mm}$.

(c) Màn gần hơn có $s_\mathrm{i}$ nhỏ hơn, nên $1/s_\mathrm{o} = 1/f - 1/s_\mathrm{i}$ nhỏ hơn và $s_\mathrm{o}$ lớn hơn. Tấm tạo ảnh phải dịch ra xa thấu kính.
:::

::: answer exr:lns-bessel
(a) $s_\mathrm{o}^2 - Ls_\mathrm{o} + fL = 0$, chỉ có nghiệm thực khi $L \ge 4f$. (b) $f = (L^2 - d^2)/(4L)$. (c) $d = \qty{223.6}{mm}$; thấu kính ở \qty{138.2}{mm} hoặc \qty{361.8}{mm}, với $m = -2{,}62$ và $m = -0{,}382$, có tích bằng 1,00.
:::

::: solution exr:lns-bessel
(a) Với $s_\mathrm{i} = L - s_\mathrm{o}$,
$$ \frac{1}{s_\mathrm{o}} + \frac{1}{L - s_\mathrm{o}} = \frac{1}{f} , \qquad \text{nên} \qquad s_\mathrm{o}^2 - Ls_\mathrm{o} + fL = 0 . $$
Các nghiệm chỉ là số thực nếu $L^2 - 4fL \ge 0$, tức $L \ge 4f$.

(b) Các nghiệm là $s_\mathrm{o} = (L \pm d)/2$ với $d = \sqrt{L^2 - 4fL}$, và $d$ là hiệu của chúng. Khi đó $d^2 = L^2 - 4fL$, nên $f = (L^2 - d^2)/(4L)$.

(c) $d = \sqrt{500^2 - 4 \times 100 \times 500} = \qty{223.6}{mm}$. Thấu kính cách vật $s_\mathrm{o} = \qty{138.2}{mm}$ hoặc \qty{361.8}{mm}. Ở vị trí thứ nhất $m = -361{,}8/138{,}2 = -2{,}62$, và ở vị trí thứ hai $m = -138{,}2/361{,}8 = -0{,}382$. Tích bằng $1{,}00$, vì hai khoảng cách vật lần lượt là khoảng cách ảnh của nhau.
:::

::: hint exr:lns-bessel
Thay $s_\mathrm{i} = L - s_\mathrm{o}$ vào công thức thấu kính mỏng. Bạn được một phương trình bậc hai đối với $s_\mathrm{o}$, phương trình này chỉ có nghiệm thực nếu biệt thức không âm.
:::

::: answer exr:lns-spoon
(a) $s_\mathrm{i} = \qty{1.58}{cm}$ và $m = -0{,}053$, ảnh thật và lộn ngược. (b) $s_\mathrm{i} = -\qty{1.43}{cm}$ và $m = +0{,}048$, ảnh ảo và cùng chiều. (c) Mỗi ảnh khoảng 5 phần trăm khuôn mặt; một ảnh lộn ngược, một ảnh cùng chiều.
:::

::: solution exr:lns-spoon
(a) Mặt trong là gương cầu lõm có $f = \qty{1.5}{cm}$. Khi đó $1/s_\mathrm{i} = 1/1{,}5 - 1/30$, nên $s_\mathrm{i} = \qty{1.58}{cm}$ ở trước thìa, và $m = -1{,}58/30 = -0{,}053$. Ảnh là ảnh thật và lộn ngược.

(b) Mặt lưng là gương cầu lồi có $f = -\qty{1.5}{cm}$. Khi đó $1/s_\mathrm{i} = -1/1{,}5 - 1/30$, nên $s_\mathrm{i} = -\qty{1.43}{cm}$, ở sau thìa, và $m = +0{,}048$. Ảnh là ảnh ảo và cùng chiều.

(c) Hai ảnh gần như cùng độ lớn, khoảng 5 phần trăm khuôn mặt. Một ảnh lộn ngược, còn ảnh kia cùng chiều.
:::

::: answer exr:lns-mirror-surface
(a) $1/s_\mathrm{o} + 1/s_\mathrm{i} = -2/R$, nên $f = -R/2$. (b) $s_\mathrm{i} = -s_\mathrm{o}$ và $m = +1$.
:::

::: solution exr:lns-mirror-surface
(a) Với $n_2 = -n_1$ và $-s_\mathrm{i}$ ở chỗ của $s_\mathrm{i}$, @eq:lns-surface trở thành
$$ \frac{n_1}{s_\mathrm{o}} + \frac{-n_1}{-s_\mathrm{i}} = \frac{-n_1 - n_1}{R} , \qquad \text{nên} \qquad \frac{1}{s_\mathrm{o}} + \frac{1}{s_\mathrm{i}} = -\frac{2}{R} . $$
Đây là @eq:lns-mirror với $f = -R/2$.

(b) Với $R \to \infty$, vế phải bằng không, nên $s_\mathrm{i} = -s_\mathrm{o}$ và $m = +1$. Ảnh là ảnh ảo, ở sau gương xa bằng vật ở trước gương, cùng chiều và cùng độ lớn, như ở Chương 2.
:::

::: answer exr:lns-dentist
(a) $s_\mathrm{i} = -\qty{3.0}{cm}$. (b) $f = \qty{3.0}{cm}$, bán kính \qty{6.0}{cm}. (c) $s_\mathrm{i} = -\qty{15}{cm}$ và $m = +6{,}0$.
:::

::: solution exr:lns-dentist
(a) Ảnh cùng chiều và lớn gấp đôi có $m = +2{,}0$, nên $s_\mathrm{i} = -2{,}0 \times 1{,}5 = -\qty{3.0}{cm}$, ở sau gương.

(b) $1/f = 1/1{,}5 - 1/3{,}0 = \qty{0.333}{cm^{-1}}$, nên $f = \qty{3.0}{cm}$ và $R = -2f = -\qty{6.0}{cm}$. Bán kính là \qty{6.0}{cm}.

(c) $1/s_\mathrm{i} = 1/3{,}0 - 1/2{,}5 = -\qty{0.0667}{cm^{-1}}$, nên $s_\mathrm{i} = -\qty{15}{cm}$ và $m = +6{,}0$. Ảnh cùng chiều và lớn gấp sáu lần. Gần $F$, ảnh lớn lên rất nhanh.
:::

::: answer exr:lns-gap-lens
(a) Ma trận có các hàng $(0{,}375; 50)$ và $(-0{,}0125; 1)$, tính bằng milimét. (b) $h_2 = \qty{1.5}{mm}$ và $\alpha_2 = -0{,}050$. (c) Tia gặp trục ở sau thấu kính \qty{80}{mm}, tại $F'$.
:::

::: solution exr:lns-gap-lens
(a) Ánh sáng gặp thấu kính trước, nên ma trận của thấu kính đứng bên phải:
$$ \mathsf{T}(50)\,\mathsf{L}(80) = \begin{pmatrix} 1 & 50 \\ 0 & 1 \end{pmatrix} \begin{pmatrix} 1 & 0 \\ -1/80 & 1 \end{pmatrix} = \begin{pmatrix} 0.375 & 50 \\ -0.0125 & 1 \end{pmatrix} , $$
với độ dài tính bằng milimét.

(b) Với $h_1 = \qty{4.0}{mm}$ và $\alpha_1 = 0$, tia kết thúc ở $h_2 = 0{,}375 \times 4{,}0 = \qty{1.5}{mm}$ với $\alpha_2 = -0{,}0125 \times 4{,}0 = -0{,}050$.

(c) Tia hạ xuống \qty{1.5}{mm} với độ dốc $0{,}050$, nên gặp trục sau thêm \qty{30}{mm}. Điểm đó ở sau thấu kính \qty{80}{mm}, tức tại $F'$, đúng như phải thế.
:::

::: answer exr:lns-order
(a) $\mathsf{T}(50)\,\mathsf{L}(100)$ có đường chéo $0{,}5$ và $1$, còn $\mathsf{L}(100)\,\mathsf{T}(50)$ có $1$ và $0{,}5$. (b) Tích thứ nhất là thấu kính rồi khoảng không khí; tích thứ hai là khoảng không khí rồi thấu kính. Tia ở \qty{2}{mm} ló ra ở \qty{1}{mm} và ở \qty{2}{mm}.
:::

::: solution exr:lns-order
(a) Tính bằng milimét,
$$ \mathsf{T}(50)\,\mathsf{L}(100) = \begin{pmatrix} 0.5 & 50 \\ -0.01 & 1 \end{pmatrix} , \qquad \mathsf{L}(100)\,\mathsf{T}(50) = \begin{pmatrix} 1 & 50 \\ -0.01 & 0.5 \end{pmatrix} . $$
Hai tích khác nhau ở các phần tử trên đường chéo.

(b) $\mathsf{T}(50)\,\mathsf{L}(100)$ biểu diễn ánh sáng gặp thấu kính rồi đi qua \qty{50}{mm} không khí. $\mathsf{L}(100)\,\mathsf{T}(50)$ biểu diễn ánh sáng đi qua \qty{50}{mm} không khí rồi gặp thấu kính. Tia song song ở \qty{2}{mm} rời hệ thứ nhất ở \qty{1}{mm} và rời hệ thứ hai ở \qty{2}{mm}.
:::

::: answer exr:lns-telephoto
(a) $f = \qty{250}{mm}$. (b) Ở sau thấu kính thứ hai \qty{100}{mm}. (c) $H'$ nằm trước thấu kính thứ hai \qty{150}{mm}, ở ngoài vật kính. (d) \qty{130}{mm}, khoảng một nửa tiêu cự.
:::

::: solution exr:lns-telephoto
(a) @eq:lns-two-lenses cho $1/f = 1/50 + 1/(-25) - 30/\big(50 \times (-25)\big) = 0{,}020 - 0{,}040 + 0{,}024 = \qty{0.004}{mm^{-1}}$, nên $f = \qty{250}{mm}$.

(b) Tia song song rời thấu kính thứ hai ở độ cao $M_{11}h = (1 - 30/50)h = 0{,}40h$, với góc $-h/f$. Tia gặp trục sau thấu kính thứ hai $0{,}40f = \qty{100}{mm}$. Tính qua từng thấu kính cho cùng kết quả. Riêng thấu kính thứ nhất hội tụ tia ở sau thấu kính thứ hai \qty{20}{mm}. Đó là vật ảo với $s_\mathrm{o} = -\qty{20}{mm}$. Khi đó $1/s_\mathrm{i} = -1/25 + 1/20 = \qty{0.010}{mm^{-1}}$, nên $s_\mathrm{i} = \qty{100}{mm}$.

(c) Theo @eq:lns-principal-planes, $\overline{L_2H'} = -f d/f_1 = -250 \times 30/50 = -\qty{150}{mm}$. Mặt phẳng $H'$ nằm trước thấu kính thứ hai \qty{150}{mm}, tức trước thấu kính thứ nhất \qty{120}{mm}, ở ngoài ống kính. Nó cách $F'$ \qty{250}{mm}, đúng như phải thế.

(d) Từ thấu kính thứ nhất tới tiêu điểm dài $30 + 100 = \qty{130}{mm}$, cỡ một nửa tiêu cự \qty{250}{mm}. Đó chính là ưu điểm của ống kính tele.
:::

::: answer exr:lns-det-one
(a) $n_1/n_2$. (b) $(1/n) \times 1 \times n = 1$. (c) $M_{22} = 1/M_{11}$, nên ảnh lớn gấp $m$ lần thì các tia tới nó thoải hơn $m$ lần.
:::

::: solution exr:lns-det-one
(a) $\mathsf{S}$ có số không ở góc trên bên phải, nên định thức là tích các phần tử trên đường chéo, $1 \times n_1/n_2$.

(b) Mặt thứ nhất có định thức $1/n$, khoảng trong thủy tinh có định thức 1, và mặt thứ hai có định thức $n/1$. Định thức của một tích bằng tích các định thức, nên thấu kính dày có định thức $(1/n) \times 1 \times n = 1$.

(c) Định thức là $M_{11}M_{22} - M_{12}M_{21} = 1$. Với $M_{12} = 0$, ta có $M_{11}M_{22} = 1$, nên $M_{22} = 1/M_{11}$. Tia từ chân vật, với $h_1 = 0$, tới ảnh với $\alpha_2 = M_{22}\alpha_1 = \alpha_1/M_{11}$. Vậy ảnh lớn gấp $m$ lần thì các tia tới nó thoải hơn $m$ lần.
:::

::: answer exr:lns-ball-matrix
(a) Tích của mặt sau, khoảng $2R$ và mặt trước. (b) Cả hai phần tử trên đường chéo bằng $(2 - n)/n$, và $f = nR/\big(2(n - 1)\big) = nD/\big(4(n - 1)\big)$, với định thức bằng 1. (c) Cả hai mặt phẳng chính đi qua tâm.
:::

::: solution exr:lns-ball-matrix
(a) Đặt $a = (n - 1)/(nR)$. Theo @eq:lns-surface-matrix, mặt trước, từ không khí vào thủy tinh với bán kính $R$, có ma trận với $-a$ và $1/n$ ở hàng dưới. Mặt sau, từ thủy tinh ra không khí với bán kính $-R$, có $-(1 - n)/(-R) = -(n - 1)/R$ và $n$ ở hàng dưới. Ma trận của quả cầu là
$$ \mathsf{M} = \begin{pmatrix} 1 & 0 \\ -(n - 1)/R & n \end{pmatrix} \begin{pmatrix} 1 & 2R \\ 0 & 1 \end{pmatrix} \begin{pmatrix} 1 & 0 \\ -a & 1/n \end{pmatrix} . $$

(b) Hai ma trận bên phải cho $\begin{pmatrix} 1 - 2Ra & 2R/n \\ -a & 1/n \end{pmatrix}$, với $1 - 2Ra = (2 - n)/n$. Khi đó
$$ \mathsf{M} = \begin{pmatrix} (2 - n)/n & 2R/n \\ -2(n - 1)/(nR) & (2 - n)/n \end{pmatrix} . $$
Theo @eq:lns-system-focal, $f = -1/M_{21} = nR/\big(2(n - 1)\big)$. Với $R = D/2$, đó là $nD/\big(4(n - 1)\big)$, như trong @ex:lns-ball. Định thức là $(2 - n)^2/n^2 + 4(n - 1)/n^2 = 1$.

(c) Tia song song rời đỉnh sau ở độ cao $M_{11}h$ với góc $-h/f$. Vậy tia gặp trục ở sau đỉnh sau $M_{11}f$. Mặt phẳng $H'$ nằm trước điểm đó một khoảng $f$, tức cách đỉnh sau $f(M_{11} - 1) = f \times 2(1 - n)/n = -R$. Đó chính là tâm. Quả cầu nhìn từ hai phía như nhau, nên $H$ cũng nằm ở tâm.
:::

::: hint exr:lns-ball-matrix
Nhân hai ma trận bên phải trước. Với câu (c), tìm chỗ tia đi vào song song với trục gặp trục, rồi lùi lại một khoảng $f$.
:::

::: answer exr:lns-lsa-scale
(a) \qty{0.320}{mm} và \qty{1.28}{mm}. (b) Thấp hơn 1,2 phần trăm ở \qty{2.0}{mm} và 9,5 phần trăm ở \qty{4.0}{mm}.
:::

::: solution exr:lns-lsa-scale
(a) Luật $h^2$ cho $0{,}080 \times 4 = \qty{0.320}{mm}$ ở \qty{2.0}{mm} và $0{,}080 \times 16 = \qty{1.28}{mm}$ ở \qty{4.0}{mm}.

(b) Ở \qty{2.0}{mm}, luật cho kết quả thấp hơn $0{,}004/0{,}324 = 1{,}2$ phần trăm. Ở \qty{4.0}{mm}, luật thấp hơn $0{,}135/1{,}415 = 9{,}5$ phần trăm. Luật đúng tốt ở độ cao nhỏ và sai ở rìa quả cầu, nơi các số hạng bậc $h^4$ lớn dần.
:::

::: answer exr:lns-water-drop
(a) Ở sau giọt nước \qty{2.00}{mm}. (b) $z = \qty{3.12}{mm}$ tính từ tâm, tức ở sau giọt nước \qty{1.12}{mm}. (c) Các tia cắt trục ở sau giọt nước từ \qty{1.1}{mm} tới \qty{2.0}{mm}, không nằm trên lá. Vì vậy ánh sáng tại mặt lá không tập trung nhiều.
:::

::: solution exr:lns-water-drop
(a) Tiêu điểm cách tâm $nD/\big(4(n - 1)\big) = 1{,}333 \times 4{,}0/(4 \times 0{,}333) = \qty{4.00}{mm}$, tức ở sau giọt nước \qty{2.00}{mm}.

(b) $\sin\theta_1 = 1{,}5/2{,}0 = 0{,}750$, nên $\theta_1 = 48{,}59^\circ$. $\sin\theta_2 = 0{,}750/1{,}333 = 0{,}5626$, nên $\theta_2 = 34{,}24^\circ$. Tia cắt trục ở góc $2(\theta_1 - \theta_2) = 28{,}70^\circ$, nên $z = 1{,}5/\sin 28{,}70^\circ = 1{,}5/0{,}4802 = \qty{3.12}{mm}$ tính từ tâm. Điểm đó ở sau giọt nước \qty{1.12}{mm}.

(c) Giọt nước nằm trên lá, nên lá ở ngay mặt sau giọt nước. Các tia cắt trục ở sau giọt nước trong khoảng từ \qty{1.1}{mm} tới \qty{2.0}{mm}. Tại mặt lá, ánh sáng còn trải trên phần lớn bề rộng giọt nước, nên không tập trung nhiều. Giọt nước được giữ cao hơn mặt lá, chẳng hạn nhờ lông tơ trên lá, có thể đưa tiêu điểm xuống đúng mặt lá.
:::

::: answer exr:lns-achromat-design
(a) $P_1 = +11{,}57\ \mathrm{D}$ và $P_2 = -6{,}57\ \mathrm{D}$, nên $f_1 = \qty{86.5}{mm}$ và $f_2 = -\qty{152.3}{mm}$. (b) $R = \qty{89.4}{mm}$. (c) $R_2 = -\qty{1.67}{m}$, gần như phẳng.
:::

::: solution exr:lns-achromat-design
(a) $P = 1/(\qty{0.200}{m}) = 5{,}00\ \mathrm{D}$ và $V_1 - V_2 = 27{,}74$. Theo @eq:lns-achromat, $P_1 = 5{,}00 \times 64{,}17/27{,}74 = +11{,}57\ \mathrm{D}$ và $P_2 = -5{,}00 \times 36{,}43/27{,}74 = -6{,}57\ \mathrm{D}$. Các tiêu cự là $f_1 = \qty{86.5}{mm}$ và $f_2 = -\qty{152.3}{mm}$.

(b) Với hai mặt bằng nhau, $R_1 = R$ và $R_2 = -R$, @eq:lns-lensmaker cho $P_1 = 2(n - 1)/R$. Vậy, với $P_1$ chưa làm tròn, $R = 2 \times 0{,}5168/(\qty{11.566}{m^{-1}}) = \qty{89.4}{mm}$.

(c) Mặt thứ nhất của thấu kính flint có bán kính $-\qty{89.4}{mm}$. @eq:lns-lensmaker cho $1/R_2 = 1/R_1 - P_2/(n - 1) = -11{,}19 + 6{,}57/0{,}62005 = -0{,}60\ \mathrm{m}^{-1}$. Vậy $R_2 = -\qty{1.67}{m}$, và mặt cuối gần như phẳng.
:::

::: answer exr:lns-stop-down
(a) Giảm 8 lần. (b) Dài gấp bốn. (c) $\Delta f$ giữ nguyên, nhưng các viền màu ở chỗ hội tụ tốt nhất hẹp đi một nửa.
:::

::: solution exr:lns-stop-down
(a) Bán kính chùm tia giảm một nửa. Vết mờ do quang sai cầu tăng theo lập phương của bán kính, nên giảm $2^3 = 8$ lần.

(b) Diện tích khẩu độ giảm 4 lần, và ánh sáng cũng vậy. Thời gian phơi sáng phải dài gấp bốn để được cùng một bức ảnh.

(c) Độ chênh $\Delta f = f/V_\mathrm{d}$ giữa tiêu điểm lam và tiêu điểm đỏ không đổi, vì nó chỉ phụ thuộc thấu kính. Nhưng các nón sáng hẹp đi một nửa, nên viền màu ở chỗ nét nhất cũng hẹp đi một nửa.
:::

::: answer exr:lns-lab-intercepts
(a) $f = \qty{101.1}{mm}$. (b) Hệ số góc khác $-1$ ít hơn sai số của nó; bài thực hành cố định nó ở $-1$ và báo cáo $f = \qty{101.8}{mm} \pm \qty{0.2}{mm}$. (c) Ảnh cao \qty{20.9}{mm} ở \qty{150}{mm} và \qty{1.70}{mm} ở \qty{700}{mm}, cả hai đều lộn ngược.
:::

::: solution exr:lns-lab-intercepts
(a) Đường thẳng $1/s_\mathrm{i} = 9{,}78 - 0{,}989/s_\mathrm{o}$, tính bằng $\mathrm{m}^{-1}$, bằng không tại $1/s_\mathrm{o} = 9{,}78/0{,}989 = 9{,}89\ \mathrm{m}^{-1}$. Điều này cho $f = \qty{101.1}{mm}$.

(b) Hai giao điểm chỉ bằng nhau khi hệ số góc là $-1$. Hệ số góc khớp được khác $-1$ ít hơn sai số của nó. Vậy chênh lệch giữa \qty{102.3}{mm} và \qty{101.1}{mm} đến từ sự phân tán của số đọc. Bài thực hành cố định hệ số góc ở $-1$, như lí thuyết nói, và báo cáo $f = \qty{101.8}{mm} \pm \qty{0.2}{mm}$, nằm giữa hai giá trị.

(c) Ở $s_\mathrm{o} = \qty{150}{mm}$, $m = -314/150 = -2{,}09$, nên ảnh cao \qty{20.9}{mm} và lộn ngược. Ở $s_\mathrm{o} = \qty{700}{mm}$, $m = -119/700 = -0{,}170$, nên ảnh cao \qty{1.70}{mm}.
:::

::: answer exr:lns-exif
(a) \qty{9.6}{mm}. (b) \qty{2.8}{mm}.
:::

::: solution exr:lns-exif
(a) Đường chéo là $43{,}3 \times 5{,}1/23 = \qty{9.6}{mm}$.

(b) Đường kính khẩu độ là $5{,}1/1{,}8 = \qty{2.8}{mm}$.
:::
