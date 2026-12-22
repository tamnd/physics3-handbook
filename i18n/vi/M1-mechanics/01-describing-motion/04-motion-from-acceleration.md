---
title: Chuyển động từ gia tốc
source: content/M1-mechanics/01-describing-motion/04-motion-from-acceleration.md
source_hash: "7c64c0f3"
translator: agent:m1ch01
reviewed_by: ""
---

Cảm biến của điện thoại đo gia tốc, nhưng điều bạn muốn biết là điện thoại đã đi đến đâu. Từ đầu chương đến giờ ta đi theo chiều ngược lại: từ vị trí đến vận tốc ở @sec:velocity, rồi từ vận tốc đến gia tốc ở @sec:acceleration. Mỗi bước ấy là một đạo hàm, nên mỗi bước quay về là một tích phân. Để quay về, ta còn cần hai số mà cảm biến không cho được, đó là vận tốc và vị trí lúc bắt đầu.

## Vận tốc từ gia tốc {#sec:velocity-from-acceleration}

Giả sử bạn biết gia tốc tại mọi thời điểm. Vận tốc thay đổi bao nhiêu? Trong một khoảng thời gian ngắn $\Delta t$, gia tốc gần như chưa kịp thay đổi, nên vận tốc thay đổi khoảng $a\,\Delta t$. Hãy chia khoảng từ $0$ đến $t$ thành $N$ bước như thế, mỗi bước dài $\Delta t = t/N$, rồi cộng độ biến thiên của tất cả các bước. Tổng $\sum_k a(t_k)\,\Delta t$ là một tổng Riemann, và khi $N$ tăng, nó tiến tới một tích phân (math3:N1, Chương 10):
$$ v(t) = v(0) + \int_0^t a(t')\,\mathrm{d}t'. $$ {#eq:velocity-from-acceleration}
Dấu phẩy trên $t'$ đánh dấu biến lấy tích phân, để nó không lẫn với cận trên $t$. Định lí cơ bản của giải tích (math3:N1, Chương 11) nói rằng đạo hàm của vế phải là $a(t)$, nên công thức này làm ngược lại @eq:acceleration. Đơn vị khớp nhau: $\mathrm{m/s^2}$ nhân $\mathrm{s}$ là $\mathrm{m/s}$.

Tích phân này là diện tích dưới đồ thị $a$-$t$ từ $0$ đến $t$, trong đó phần nằm dưới trục $t$ được tính là âm. Nhưng diện tích ấy chỉ là độ biến thiên của vận tốc, chưa phải là vận tốc. Một ô tô đứng yên và một ô tô chạy đều \qty{100}{km/h} đều có $a = 0$ tại mọi thời điểm, nên hai bản ghi giống hệt nhau. Vì thế không bản ghi gia tốc nào cho được $v(0)$, và bạn phải biết vận tốc tại một thời điểm nào đó từ một nguồn khác.

## Vị trí từ vận tốc {#sec:position-from-velocity}

Trong một khoảng thời gian ngắn, vị trí thay đổi khoảng $v\,\Delta t$, nên cũng bằng cách lấy tổng như trên, ta đi từ vận tốc đến vị trí:
$$ x(t) = x(0) + \int_0^t v(t')\,\mathrm{d}t'. $$ {#eq:position-from-velocity}
Vậy độ dịch chuyển từ $0$ đến $t$ là diện tích dưới đồ thị $v$-$t$. Khi $v < 0$, chất điểm đi lùi, nên phần diện tích dưới trục được tính là âm. Còn với quãng đường đi được thì phần nào cũng phải tính là dương, nên ta lấy tích phân của tốc độ, $\int_0^t \lvert v \rvert\,\mathrm{d}t'$. @fig:area-under-vt vẽ các diện tích này cho chiếc xe ở @ex:cart.

::: figure fig:area-under-vt {fig=m1-01-area-under-vt width=0.85}
Vận tốc của chiếc xe ở @ex:cart. Ba diện tích giữa đồ thị và trục $t$ là $+\qty{8}{m}$, $-\qty{8}{m}$ và $+\qty{8}{m}$. Tổng của chúng, \qty{8}{m}, là độ dịch chuyển trong \qty{8}{s}. Tổng độ lớn của chúng, \qty{24}{m}, là quãng đường đi được.
:::

Hãy kiểm tra diện tích đầu tiên bằng công thức của chiếc xe. Từ $v(t) = 0{,}75\,t^2 - 6\,t + 9$, tích phân từ 0 đến \qty{2}{s} là $0{,}25 \times 8 - 3 \times 4 + 9 \times 2 = \qty{8}{m}$. Đó chính là $x(\qty{2}{s}) - x(0)$, đúng như @eq:position-from-velocity.

## Gia tốc không đổi {#sec:constant-acceleration}

Quả bóng đang rơi và ô tô đang phanh gấp có một điểm chung: gia tốc của chúng gần như không đổi theo thời gian. Với chuyển động có **gia tốc không đổi** như vậy, hai tích phân trên tính rất dễ. Chúng cho ta [ba phương trình]{.idx key="gia tốc không đổi!các phương trình"} mà bạn đã gặp ở trường phổ thông.

::: derivation der:constant-acceleration (Các phương trình của chuyển động có gia tốc không đổi)
Cho $a$ không đổi, và gọi $v_0$ và $x_0$ là vận tốc và vị trí tại $t = 0$. Từ @eq:velocity-from-acceleration, $v(t) = v_0 + \int_0^t a\,\mathrm{d}t' = v_0 + a t$. Thay kết quả này vào @eq:position-from-velocity: $x(t) = x_0 + \int_0^t (v_0 + a t')\,\mathrm{d}t' = x_0 + v_0 t + \tfrac12 a t^2$. Lấy $t = (v - v_0)/a$ từ kết quả thứ nhất và thay vào kết quả thứ hai: $x - x_0 = v_0 (v - v_0)/a + (v - v_0)^2/(2a)$. Quy đồng mẫu số $2a$, các số hạng chứa $v_0 v$ triệt tiêu, và phần còn lại là phương trình thứ ba:
$$ v = v_0 + a t, $$ {#eq:const-a-velocity}
$$ x = x_0 + v_0 t + \tfrac12 a t^2, $$ {#eq:const-a-position}
$$ v^2 = v_0^2 + 2 a (x - x_0). $$ {#eq:const-a-speed}
Mỗi số hạng của mỗi phương trình có đơn vị của vế trái: $\mathrm{m/s}$, $\mathrm{m}$ và $\mathrm{m^2/s^2}$.
:::

::: lean der:constant-acceleration
Lean kiểm tra ba phương trình cho một chất điểm chuyển động trên một đường thẳng với vị trí $x(t)$, vận tốc $v(t)$ với $\dot x = v$ tại mỗi thời điểm, và gia tốc không đổi $\dot v = a$. Chứng minh của nó không dùng tích phân. Một hàm có đạo hàm bằng không tại mọi thời điểm thì không đổi, theo định lí giá trị trung bình, và $v - at$ và $x - v_0 t - \tfrac12 a t^2$ có đạo hàm bằng không. Lean không chia cho $a$, nên @eq:const-a-speed cũng đúng khi $a = 0$.
:::

Ta cũng thấy được kết quả này trên đồ thị mà không cần tích phân. Khi $a$ không đổi, đồ thị $v$-$t$ là một đường thẳng. Diện tích dưới nó từ $0$ đến $t$ gồm một hình chữ nhật cao $v_0$ và một tam giác cao $a t$, như trên @fig:constant-a-derivation. Hai phần này có diện tích $v_0 t$ và $\tfrac12 a t^2$, cộng lại đúng bằng độ dịch chuyển trong @eq:const-a-position. Hình này còn cho thấy vận tốc trung bình là $\tfrac12 (v_0 + v)$, tức giá trị ở chính giữa khoảng thời gian. Điều này chỉ đúng khi $a$ không đổi.

::: figure fig:constant-a-derivation {fig=m1-01-constant-a-derivation width=0.75}
Đồ thị $v$-$t$ của chuyển động có gia tốc không đổi là một đường thẳng từ $v_0$ đến $v_0 + a t$. Diện tích dưới nó gồm hình chữ nhật $v_0 t$ và tam giác $\tfrac12 a t^2$, bằng độ dịch chuyển $x - x_0$.
:::

Có dùng được các phương trình này cho cuộc đua của Bolt không? Không, vì chúng chỉ đúng khi $a$ không đổi. Gia tốc của anh giảm từ khoảng $\qty{6}{m/s^2}$ về không trong vài giây (@fig:bolt-acceleration), nên không có một cặp $v_0$ và $a$ nào mô tả được cả cuộc đua. Nhưng nhiều chuyển động có những đoạn mà $a$ không đổi, và khi đó ta dùng các phương trình cho từng đoạn, như trong ví dụ sau.

::: example ex:braking (Quãng đường dừng của ô tô)
Một ô tô chạy \qty{50}{km/h} trên đường khô. Người lái thấy một em bé trên đường, phản ứng sau \qty{1.0}{s} rồi phanh với gia tốc $-\qty{7.0}{m/s^2}$. Ô tô đi được bao xa trước khi dừng?

Tốc độ là $\qty{50}{km/h} = \qty{13.9}{m/s}$. Trong thời gian phản ứng, vận tốc không đổi, và ô tô đi được $\qty{13.9}{m/s} \times \qty{1.0}{s} = \qty{13.9}{m}$. Trong lúc phanh, gia tốc không đổi. Thay $v = 0$ vào @eq:const-a-speed: $x - x_0 = v_0^2 / (2 \times \qty{7.0}{m/s^2}) = \qty{13.8}{m}$. Thời gian phanh là $v_0 / (\qty{7.0}{m/s^2}) = \qty{1.98}{s}$. Quãng đường dừng là $\qty{13.9}{m} + \qty{13.8}{m} = \qty{27.7}{m}$, và ô tô dừng \qty{3.0}{s} sau khi người lái thấy em bé.

Ở \qty{60}{km/h}, tức \qty{16.7}{m/s}, quãng đường phản ứng là \qty{16.7}{m} và quãng đường phanh là \qty{19.8}{m}, tổng cộng \qty{36.5}{m}. Quãng đường phanh tăng theo bình phương của tốc độ. @fig:braking-vt cho thấy hai quãng đường dưới dạng diện tích.
:::

::: figure fig:braking-vt {fig=m1-01-braking-vt width=0.8}
Vận tốc của ô tô ở @ex:braking. Hình chữ nhật là quãng đường trong thời gian phản ứng, \qty{13.9}{m}, và tam giác là quãng đường phanh, \qty{13.8}{m}. Đường nét đứt là cùng chiếc xe ở \qty{60}{km/h}: cả hai diện tích đều tăng.
:::

## Gia tốc thay đổi {#sec:changing-acceleration}

Nếu gia tốc lúc nào cũng thay đổi thì sao? Ba phương trình trên không dùng được nữa, nhưng hai tích phân thì vẫn đúng, với mọi $a(t)$. Hãy xét một điện thoại nằm trên một cái bàn rung qua rung lại. Gia tốc của nó là $a(t) = a_0 \cos \omega t$, với $a_0 = \qty{2.0}{m/s^2}$ và $\omega = 2\pi\ \mathrm{rad/s}$, tức mỗi giây một lần rung. Điện thoại bắt đầu từ trạng thái nghỉ tại $x = 0$. Khi đó
$$ v(t) = \int_0^t a_0 \cos \omega t'\,\mathrm{d}t' = \frac{a_0}{\omega} \sin \omega t, \qquad x(t) = \int_0^t \frac{a_0}{\omega} \sin \omega t'\,\mathrm{d}t' = \frac{a_0}{\omega^2} \left( 1 - \cos \omega t \right). $$
Vậy vận tốc dao động trong khoảng $\pm a_0/\omega = \pm 0{,}32\ \mathrm{m/s}$. Vị trí dao động giữa $0$ và $2a_0/\omega^2 = \qty{10.1}{cm}$, nên điện thoại không bao giờ đi xa. @fig:changing-acceleration vẽ cả ba đồ thị. Kiểm tra đơn vị: $a_0/\omega$ có đơn vị $(\mathrm{m/s^2})/(\mathrm{1/s}) = \mathrm{m/s}$.

::: figure fig:changing-acceleration {fig=m1-01-changing-acceleration width=0.85}
Một điện thoại trên bàn rung, bắt đầu từ trạng thái nghỉ. Gia tốc là $a_0 \cos \omega t$, vận tốc là $(a_0/\omega) \sin \omega t$ và vị trí là $(a_0/\omega^2)(1 - \cos \omega t)$. Mỗi đồ thị là diện tích dưới đồ thị nằm dưới nó, đọc từ dưới lên. Đường nét đứt ở đồ thị trên cùng là vị trí tính với $v(0) = \qty{0.05}{m/s}$ thay vì không, và nó trôi dần ra xa.
:::

Ở đây các giá trị ban đầu cũng quan trọng. Giả sử bạn lấy nhầm $v(0) = \qty{0.05}{m/s}$, một sai số trông có vẻ nhỏ. Khi đó @eq:position-from-velocity cộng thêm $\qty{0.05}{m/s} \times t$ vào mỗi vị trí, nên sau \qty{10}{s} vị trí tính được lệch \qty{50}{cm} so với vị trí thật. Độ lệch này gấp năm lần cả khoảng dao động thật của điện thoại. Một sai số nhỏ lúc bắt đầu lấy tích phân không nhỏ mãi, và @sec:sensor-data sẽ gặp lại hiệu ứng này trong mọi bản ghi của điện thoại.

::: check chk:motion-from-acceleration
1. Một chất điểm bắt đầu từ trạng thái nghỉ tại $x = 0$ với gia tốc $a = 6t$, trong đó $a$ tính bằng $\mathrm{m/s^2}$ và $t$ tính bằng giây. Tìm $v(t)$ và $x(t)$, và giá trị của chúng tại \qty{2}{s}.
2. Một đoàn tàu đang chạy \qty{20}{m/s} thì phanh với gia tốc $-\qty{0.50}{m/s^2}$. Tàu mất bao lâu để dừng, và đi được bao xa?
3. Một thang máy bắt đầu từ trạng thái nghỉ, tăng tốc đến \qty{6}{m/s} trong \qty{3}{s} với gia tốc không đổi, chuyển động với \qty{6}{m/s} trong \qty{4}{s} rồi dừng lại trong \qty{2}{s} với gia tốc không đổi. Vẽ đồ thị $v$-$t$ của nó và tìm quãng đường nó đi được.
4. Từ @eq:const-a-position, chứng tỏ rằng vận tốc trung bình từ $0$ đến $t$ là $\tfrac12 (v_0 + v)$ khi $a$ không đổi.
:::
