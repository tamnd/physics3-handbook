---
title: Lời giải
source: content/F3-mathematical-methods-for-physics-i/13-second-order/solutions.md
source_hash: "4d7ba1b2"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:sod-ready
1. $e^{-t}(\cos 2t + i\sin 2t)$.
2. $\lvert 3 + 4i \rvert = 5$ và $\arg(3 + 4i) = \arctan(4/3) = \qty{0.9273}{rad}$; $1/(3 + 4i)$ có môđun $0{,}2$ và acgumen $\qty{-0.9273}{rad}$.
3. $X = 5$ và $\varphi = \arctan(4/3) = \qty{0.9273}{rad}$, nên $5\cos(\omega t - 0{,}9273)$.
4. $\dot x = (1 - 2t)\,e^{-2t}$ và $\ddot x = (4t - 4)\,e^{-2t}$.
5. $y = 3(1 - e^{-2t})$.
:::

::: answer chk:sod-constant-coefficients
1. $s^2 + 6s + 9 = (s + 3)^2$, một nghiệm kép $s = -3$, và $x = (C_1 + C_2 t)\,e^{-3t}$.
2. $b^2 - 4ac = 1 - 24 = -23 < 0$: một cặp nghiệm phức.
3. $\ddot x = -4\cos 2t = -4x$. Nghiệm tổng quát là $A\cos 2t + B\sin 2t$; $x(0) = A = 0$ và $\dot x(0) = 2B = 1$ cho $x = \tfrac12\sin 2t$.
4. Phương trình cho đạo hàm cấp hai từ $x$ và $\dot x$, nên phải biết cả hai lúc bắt đầu, và nghiệm tổng quát có hai hằng số cần xác định.
:::

::: answer chk:sod-damped
1. $\gamma = b/2m = \qty{4.0}{s^{-1}}$ và $\omega_0 = \sqrt{400} = \qty{20}{s^{-1}}$: cản yếu.
2. $\gamma = \ln(12/9{,}0)/\qty{0.40}{s} = \qty{0.719}{s^{-1}}$.
3. Độ tự cảm: nó cản trở sự thay đổi của dòng điện như khối lượng cản trở sự thay đổi của vận tốc, và nó dự trữ năng lượng $\tfrac12 LI^2$ như khối lượng dự trữ $\tfrac12 mv^2$.
4. $R_\mathrm{c} = 2\sqrt{L/C} = 2\sqrt{(\qty{0.10}{H})/(\qty{4.0e-5}{F})} = \qty{100}{Ω}$.
:::

::: answer chk:sod-driven
1. Phần chuyển tiếp là nghiệm của phương trình tự do, nên tốc độ tắt và tần số của nó thuộc về hệ, và chỉ có hai hằng số của nó phụ thuộc vào lúc bắt đầu. Trạng thái ổn định là một nghiệm do lực cưỡng bức xác định, không còn hằng số nào để khớp với lúc bắt đầu.
2. $\tilde x = 10/(16 + 6i) = 0{,}54795 - 0{,}20548i$, có môđun $0{,}58521$ và $\varphi = \arctan(6/16) = \qty{0.3588}{rad}$.
3. Gần như dọc theo mũi tên lực cưỡng bức, với độ dài $F_0/k$: vật đi theo lực.
4. $e^{-0{,}1t} = 0{,}01$ tại $t = \ln 100/0{,}1 = \qty{46.1}{s}$.
:::

::: answer chk:sod-resonance
1. Tại $\omega = \omega_0$, nơi phần thực của mẫu số bằng không, với mọi độ cản.
2. $Q = 50/2{,}0 = 25$, và $2\gamma = 2\pi \times \qty{2.0}{Hz}$ cho $\gamma = \qty{6.28}{s^{-1}}$.
3. Với $\gamma \ge \omega_0/\sqrt 2$, tức là $Q \le 1/\sqrt 2$, biên độ giảm từ $F_0/k$ ở mọi tần số, vì đỉnh của @sec:sod-resonance nằm ở $\sqrt{\omega_0^2 - 2\gamma^2}$, khi đó không còn là số thực.
4. $f \propto 1/\sqrt C$, nên điện dung phải giảm còn một phần tư.
:::

::: answer chk:sod-superposition
1. $2\cos(t - 0{,}1) + 0{,}5\cos(4t - 3{,}0)$.
2. Phần chuyển tiếp là nghiệm của phương trình tự do, vốn tuyến tính và thuần nhất, nên một tổng các chuyển động tự do lại là một chuyển động tự do; các giá trị ban đầu của các phần cộng lại thành các giá trị ban đầu của toàn bộ.
3. Dài hơn 1,74 phần trăm: tỉ số là 1,0174.
4. Hệ treo của màng loa cứng lên khi dao động lớn, và không khí trong một hộp kín không phải là một lò xo tuyến tính khi bị nén mạnh.
:::

## Bài tập

::: answer exr:sod-predict-check
(a) $\sqrt{A^2 + B^2} = \qty{12.756}{mm}$. (b) Tại $t = \qty{2.305}{s}$, 5,87 chu kì của lực cưỡng bức. (c) Ở \qty{16}{s^{-1}}, với \qty{12.69}{mm}, bằng 2,54 lần độ giãn tĩnh.
:::

::: solution exr:sod-predict-check
(a) @ex:sod-steady cho $X = \qty{12.692}{mm}$, $A = \qty{-11.598}{mm}$ và $B = \qty{-5.310}{mm}$, nên phần chuyển tiếp bắt đầu với $\sqrt{11{,}598^2 + 5{,}310^2} = \qty{12.756}{mm}$, gần bằng độ lớn của trạng thái ổn định.

(b) Phần chuyển tiếp có đường bao $\qty{12.756}{mm} \times e^{-2t}$, với $t$ tính bằng giây. Nó bằng $0{,}01 X = \qty{0.12692}{mm}$ khi $e^{2t} = 12{,}756/0{,}12692 = 100{,}50$, tại $t = \ln(100{,}50)/2 = \qty{2.305}{s}$. Lực cưỡng bức có chu kì $2\pi/16 = \qty{0.3927}{s}$, nên đó là 5,87 chu kì của nó.

(c) Tại năm giây phần chuyển tiếp là $12{,}756 \times e^{-10} = \qty{5.8e-4}{mm}$, không đáng kể so với trạng thái ổn định. Vật dao động ở \qty{16}{s^{-1}} của lực cưỡng bức, không phải ở \qty{20}{s^{-1}} của riêng nó, với $X = \qty{12.69}{mm}$, bằng $12{,}69/5{,}00 = 2{,}54$ lần độ giãn tĩnh $F_0/k = (\qty{2}{m/s^2})/(\qty{400}{s^{-2}}) = \qty{5.00}{mm}$. Nửa giây đầu của hình trộn lẫn hai tần số; sự trộn lẫn tắt đi cùng với phần chuyển tiếp.
:::

::: answer exr:sod-roots-read
(a) a: $\ddot x + 2\dot x + 17x = 0$, $e^{-t}(A\cos 4t + B\sin 4t)$; b: $\ddot x + 6\dot x + 9x = 0$, $(C_1 + C_2 t)\,e^{-3t}$; c: $\ddot x + 2{,}5\dot x + x = 0$, $C_1 e^{-t/2} + C_2 e^{-2t}$. (b) Chỉ có a, ở \qty{4}{s^{-1}}. (c) b nhanh nhất, c chậm nhất.
:::

::: solution exr:sod-roots-read
(a) Hình cho a tại $-1 \pm 4i$, b là một nghiệm kép tại $-3$, và c tại $-0{,}5$ và $-2$. Một tam thức bậc hai có hệ số đầu bằng một với các nghiệm $s_1$ và $s_2$ là $(s - s_1)(s - s_2) = s^2 - (s_1 + s_2)s + s_1 s_2$. Với a, $s_1 + s_2 = -2$ và $s_1 s_2 = 1 + 16 = 17$, nên $s^2 + 2s + 17$, và theo @eq:sod-complex-roots $x = e^{-t}(A\cos 4t + B\sin 4t)$. Với b, $(s + 3)^2 = s^2 + 6s + 9$, và theo @eq:sod-double-root $x = (C_1 + C_2 t)\,e^{-3t}$. Với c, $(s + 0{,}5)(s + 2) = s^2 + 2{,}5s + 1$, và theo @eq:sod-real-roots $x = C_1 e^{-t/2} + C_2 e^{-2t}$.

(b) Chỉ có a có nghiệm nằm ngoài trục thực, nên chỉ có a dao động, với tần số góc \qty{4}{s^{-1}}, độ cao của các nghiệm của nó.

(c) Về lâu dài mỗi nghiệm giảm theo hàm mũ của nghiệm đặc trưng gần trục ảo nhất của nó: $e^{-t}$ với a, $t\,e^{-3t}$ với b và $e^{-t/2}$ với c. Thừa số $t$ của b không ngăn được $e^{-3t}$ chiếm ưu thế, nên b tắt nhanh nhất và c, với nghiệm chậm tại $-0{,}5$, chậm nhất.
:::

::: answer exr:sod-classify
(a) $\pm 3$; $C_1 e^{3t} + C_2 e^{-3t}$; tăng dần. (b) $\pm 3i$; $A\cos 3t + B\sin 3t$; dao động. (c) $-2$, nghiệm kép; $(C_1 + C_2 t)\,e^{-2t}$; tắt dần. (d) $-1 \pm 3i$; $e^{-t}(A\cos 3t + B\sin 3t)$; dao động và tắt dần. (e) $-1/2$ và $-2$; $C_1 e^{-t/2} + C_2 e^{-2t}$; tắt dần. (f) $1 \pm 2i$; $e^{t}(A\cos 2t + B\sin 2t)$; dao động và tăng dần.
:::

::: solution exr:sod-classify
Đặt $x = e^{st}$ vào mỗi phương trình và giải phương trình bậc hai.

(a) $s^2 - 9 = 0$, $s = \pm 3$. Nghiệm tổng quát $C_1 e^{3t} + C_2 e^{-3t}$ tăng dần trừ khi $C_1 = 0$: một quả bóng giữ thăng bằng trên đỉnh đồi.

(b) $s^2 + 9 = 0$, $s = \pm 3i$, nên $\gamma = 0$ trong @eq:sod-complex-roots và $x = A\cos 3t + B\sin 3t$ dao động mãi mãi.

(c) $s^2 + 4s + 4 = (s + 2)^2$, một nghiệm kép tại $-2$, và $x = (C_1 + C_2 t)\,e^{-2t}$ tắt dần mà không dao động.

(d) $s = (-2 \pm \sqrt{4 - 40})/2 = -1 \pm 3i$, và $x = e^{-t}(A\cos 3t + B\sin 3t)$ dao động bên trong một đường bao giảm dần.

(e) $2s^2 + 5s + 2 = (2s + 1)(s + 2)$, với $s = -1/2$ và $s = -2$, nên $x = C_1 e^{-t/2} + C_2 e^{-2t}$ tắt dần.

(f) $s = (2 \pm \sqrt{4 - 20})/2 = 1 \pm 2i$, và $x = e^{t}(A\cos 2t + B\sin 2t)$ dao động bên trong một đường bao tăng dần: một độ cản âm, cấp thêm năng lượng vào.
:::

::: answer exr:sod-door
(a) $\theta = 1{,}2(1 + 2t)\,e^{-2t}$, cách vị trí đóng không quá \qty{0.01}{rad} tại $t = \qty{3.42}{s}$. (b) $\theta = 1{,}2928\,e^{-0{,}5359t} - 0{,}0928\,e^{-7{,}4641t}$, tại $t = \qty{9.07}{s}$. (c) Nghiệm chậm $-\gamma + \sqrt{\gamma^2 - \omega_0^2}$ tiến gần tới không khi $\gamma$ tăng.
:::

::: solution exr:sod-door
(a) Với $\gamma = \omega_0 = \qty{2.0}{s^{-1}}$ nghiệm $-2$ là nghiệm kép, và $\theta = (C_1 + C_2 t)\,e^{-2t}$. Khi đó $\theta(0) = C_1 = 1{,}2$, và $\dot\theta(0) = C_2 - 2C_1 = 0$ cho $C_2 = 2{,}4$, nên $\theta = 1{,}2(1 + 2t)\,e^{-2t}$ với $t$ tính bằng giây. Điều kiện $1{,}2(1 + 2t)\,e^{-2t} = 0{,}01$ không có nghiệm dạng đóng; phương pháp chia đôi theo $t$ cho $t = \qty{3.424}{s}$.

(b) Với $\gamma = \qty{4.0}{s^{-1}}$ các nghiệm là $-4 \pm \sqrt{16 - 4} = -4 \pm 3{,}4641$, tức là $s_1 = -0{,}5359$ và $s_2 = -7{,}4641$. Các điều kiện $C_1 + C_2 = 1{,}2$ và $s_1 C_1 + s_2 C_2 = 0$ cho $C_1 = 1{,}2\,s_2/(s_2 - s_1) = 1{,}2928$ và $C_2 = -0{,}0928$. Phần nhanh đã tắt từ lâu trước khi cửa đóng, nên $1{,}2928\,e^{-0{,}5359t} = 0{,}01$ cho $t = \ln(129{,}28)/0{,}5359 = \qty{9.073}{s}$, và phương pháp chia đôi trên toàn bộ nghiệm xác nhận điều này.

(c) Nghiệm chậm $-\gamma + \sqrt{\gamma^2 - \omega_0^2}$ gần bằng $-\omega_0^2/(2\gamma)$ khi $\gamma \gg \omega_0$, nên nó tiến gần tới không khi độ cản tăng: một bộ cản cứng giữ cánh cửa lại ở mọi góc. Mức đặt tới hạn là sự trở về nhanh nhất mà không vượt qua khung cửa.
:::

::: answer exr:sod-decay-record
(a) \qty{4.0}{s} cho năm chu kì, $T_\mathrm{d} = \qty{0.80}{s}$. (b) \qty{50}{mm} và \qty{12.3}{mm}, $\delta = 0{,}280$, $\gamma = \qty{0.350}{s^{-1}}$. (c) $\omega_0 = \qty{7.862}{s^{-1}}$, $k = \qty{30.9}{N/m}$, $b = \qty{0.350}{kg/s}$, $Q = 11{,}2$.
:::

::: solution exr:sod-decay-record
(a) Đỉnh thứ nhất ở $t = 0$ và đỉnh thứ sáu ở $t = \qty{4.0}{s}$, năm chu kì sau, nên $T_\mathrm{d} = \qty{0.80}{s}$ và $\omega_\mathrm{d} = 2\pi/T_\mathrm{d} = \qty{7.854}{s^{-1}}$. Đọc qua năm chu kì chia sai số đọc cho năm.

(b) Đỉnh thứ nhất cao \qty{50}{mm} và đỉnh thứ sáu \qty{12.3}{mm}. Theo @eq:sod-decrement qua năm chu kì, $5\delta = \ln(50/12{,}3) = 1{,}40$, nên $\delta = 0{,}280$ và $\gamma = \delta/T_\mathrm{d} = \qty{0.350}{s^{-1}}$.

(c) $\omega_0 = \sqrt{\omega_\mathrm{d}^2 + \gamma^2} = \sqrt{61{,}685 + 0{,}1225} = \qty{7.862}{s^{-1}}$, nên $k = m\omega_0^2 = (\qty{0.50}{kg})(\qty{61.81}{s^{-2}}) = \qty{30.9}{N/m}$, $b = 2m\gamma = \qty{0.350}{kg/s}$ và $Q = \omega_0/(2\gamma) = 11{,}2$. Độ cản làm tần số thay đổi chưa tới một phần nghìn.
:::

::: answer exr:sod-worn
(a) $\gamma = \qty{1.129}{s^{-1}}$, $\omega_\mathrm{d} = \qty{7.732}{s^{-1}}$, $Q = 3{,}46$, tỉ số đỉnh 0,399. (b) 1,21 chu kì trước khi mòn, 2,51 sau khi mòn. (c) $\omega_\mathrm{d}/\omega_0$ đi từ 0,957 lên 0,990.
:::

::: solution exr:sod-worn
(a) Chiếc xe có $m = \qty{350}{kg}$, $k = \qty{21368}{N/m}$ và $\omega_0 = \qty{7.8135}{s^{-1}}$, và hệ số cản của nó giảm từ \qty{1580.9}{kg/s} xuống \qty{790.45}{kg/s}. Khi đó $\gamma = b/2m = \qty{1.1292}{s^{-1}}$, $\omega_\mathrm{d} = \sqrt{7{,}8135^2 - 1{,}1292^2} = \qty{7.7315}{s^{-1}}$, $T_\mathrm{d} = \qty{0.8127}{s}$, $Q = 7{,}8135/2{,}2584 = 3{,}46$, và $\delta = \gamma T_\mathrm{d} = 0{,}9177$, nên mỗi đỉnh bằng $e^{-0{,}9177} = 0{,}399$ đỉnh trước, so với 0,150 khi còn mới.

(b) Giảm còn một phần mười mất $\ln 10/\delta$ chu kì: $2{,}3026/1{,}8971 = 1{,}21$ khi còn mới và $2{,}3026/0{,}9177 = 2{,}51$ khi đã mòn. Chiếc xe bị mòn nảy lâu gấp khoảng hai lần.

(c) $\omega_\mathrm{d}/\omega_0 = \sqrt{1 - (\gamma/\omega_0)^2}$, và $(\gamma/\omega_0)^2$ nhỏ trong cả hai trường hợp: $0{,}0835$ khi mới và $0{,}0209$ khi mòn. Tỉ số đi từ 0,957 lên 0,990, và chu kì từ \qty{0.840}{s} xuống \qty{0.813}{s}, trong khi độ tắt dần mỗi chu kì thay đổi hơn hai lần.
:::

::: answer exr:sod-ring-trace
(a) $T_\mathrm{d} = \qty{0.30}{ms}$; biên độ giảm một nửa trong \qty{0.90}{ms}. (b) $\omega_\mathrm{d} = \qty{20944}{s^{-1}}$, $\gamma = \qty{770}{s^{-1}}$, $\omega_0 = \qty{20958}{s^{-1}}$. (c) $C = \qty{0.103}{\micro F}$, $R = \qty{33.9}{Ω}$, $Q = 13{,}6$; với $\omega_0 = \omega_\mathrm{d}$, $C$ lớn hơn 0,14 phần trăm.
:::

::: solution exr:sod-ring-trace
(a) Bảy chu kì lấp đầy \qty{2.1}{ms}, nên $T_\mathrm{d} = \qty{0.30}{ms}$. Các đỉnh giảm từ \qty{2.0}{V} xuống \qty{1.0}{V} trong ba chu kì, \qty{0.90}{ms}, và xuống \qty{0.5}{V} trong sáu chu kì.

(b) $\omega_\mathrm{d} = 2\pi/T_\mathrm{d} = \qty{20944}{s^{-1}}$. Đường bao $e^{-\gamma t}$ giảm một nửa trong \qty{0.90}{ms}, nên $\gamma = \ln 2/(\qty{0.90}{ms}) = \qty{770.2}{s^{-1}}$. Khi đó $\omega_0 = \sqrt{\omega_\mathrm{d}^2 + \gamma^2} = \qty{20958}{s^{-1}}$.

(c) Theo @eq:sod-rlc-constants, $C = 1/(L\omega_0^2) = 1/((\qty{0.022}{H})(\qty{4.3924e8}{s^{-2}})) = \qty{1.035e-7}{F}$, khoảng \qty{0.103}{\micro F}; $R = 2L\gamma = \qty{33.9}{Ω}$; và $Q = \omega_0/(2\gamma) = 13{,}6$. Lấy $\omega_0 = \omega_\mathrm{d}$ làm $C$ lớn hơn một thừa số $(\omega_0/\omega_\mathrm{d})^2 = 1{,}00135$, nhỏ hơn sai số khi đọc chu kì từ đồ thị.
:::

::: answer exr:sod-energy-q
(a) Trung bình của $\tfrac12 m\dot x^2 + \tfrac12 kx^2$ trên một chu kì là $\tfrac12 ka^2 e^{-2\gamma t}$ khi $\gamma \ll \omega_0$. (b) $1 - e^{-2\gamma T_\mathrm{d}} \approx 2\gamma T_\mathrm{d} \approx 2\pi/Q$. (c) Âm thoa: $4{,}5444 \times 10^{-4}$ chính xác và $4{,}5455 \times 10^{-4}$ theo quy tắc; mạch: 0,603 chính xác và 0,921 theo quy tắc. Quy tắc không đúng khi $Q$ không lớn.
:::

::: hint exr:sod-energy-q
Viết $x = a\,e^{-\gamma t}\cos(\omega_\mathrm{d} t - \alpha)$, và coi $e^{-\gamma t}$ là hằng số trong một chu kì khi $\gamma T_\mathrm{d}$ nhỏ. Với (b), dùng $e^{-u} \approx 1 - u$ khi $u$ nhỏ.
:::

::: solution exr:sod-energy-q
(a) Lấy $x = a\,e^{-\gamma t}\cos\psi$ với $\psi = \omega_\mathrm{d} t - \alpha$. Khi đó $\dot x = -a\,e^{-\gamma t}(\gamma\cos\psi + \omega_\mathrm{d}\sin\psi)$. Khi $\gamma \ll \omega_0$, bỏ $\gamma$ so với $\omega_\mathrm{d}$ và lấy $\omega_\mathrm{d} \approx \omega_0$. Năng lượng khi đó là $\tfrac12 m a^2 \omega_0^2 e^{-2\gamma t}\sin^2\psi + \tfrac12 k a^2 e^{-2\gamma t}\cos^2\psi = \tfrac12 k a^2 e^{-2\gamma t}$, vì $m\omega_0^2 = k$. Các số hạng bị bỏ có độ lớn cỡ $\gamma/\omega_0$ và dao động theo $2\psi$, nên trung bình của chúng trên một chu kì là nhỏ, và năng lượng trung bình giảm theo $e^{-2\gamma t}$, nhanh gấp đôi biên độ.

(b) Trong một chu kì năng lượng giảm đi một thừa số $e^{-2\gamma T_\mathrm{d}}$, nên phần bị mất là $1 - e^{-2\gamma T_\mathrm{d}}$. Với $u = 2\gamma T_\mathrm{d}$ nhỏ, phần này gần bằng $u$, và với $T_\mathrm{d} \approx 2\pi/\omega_0$ và $\gamma = \omega_0/(2Q)$ nó bằng $2\gamma(2\pi/\omega_0) = 2\pi/Q$.

(c) Âm thoa có $Q = 13823$. Với $\omega_\mathrm{d}/\omega_0 = \sqrt{1 - 1/(4Q^2)}$, $u = 2\pi/(Q\sqrt{1 - 1/(4Q^2)}) = 4{,}5455 \times 10^{-4}$, và $1 - e^{-u} = 4{,}5444 \times 10^{-4}$, so với $2\pi/Q = 4{,}5455 \times 10^{-4}$: quy tắc đúng tới 0,02 phần trăm. Mạch có $T_\mathrm{d} = 2\pi/9877 = \qty{0.63614}{ms}$ và $u = 2(725{,}7)(6{,}3614 \times 10^{-4}) = 0{,}92330$, nên nó mất $1 - e^{-0{,}92330} = 0{,}603$ năng lượng trong mỗi chu kì. Với $\omega_0 = \sqrt{9877^2 + 725{,}7^2} = \qty{9903.6}{s^{-1}}$ và $Q = 6{,}82$, quy tắc cho $2\pi/Q = 0{,}921$, quá cao: $u$ không nhỏ, và $e^{-u} \approx 1 - u$ không còn đúng. Quy tắc dành cho các hệ ngân trong nhiều chu kì.
:::

::: answer exr:sod-slow-fast
$0{,}1\,\omega_0$: $1{,}0099$, $\varphi = \qty{0.0202}{rad}$. $\omega_0$: $5$, $\varphi = \pi/2$. $10\,\omega_0$: $0{,}010099$, $\varphi = \pi - \qty{0.0202}{rad} = \qty{3.1214}{rad}$. Số hạng lò xo, số hạng cản và số hạng khối lượng lần lượt chiếm ưu thế.
:::

::: solution exr:sod-slow-fast
Chia tử số và mẫu số của @eq:sod-steady-state cho $\omega_0^2$ và viết $r = \omega/\omega_0$ và $2\gamma\omega/\omega_0^2 = r/Q$:
$$ \frac{X}{F_0/k} = \frac{1}{\sqrt{(1 - r^2)^2 + (r/Q)^2}} , \qquad \tan\varphi = \frac{r/Q}{1 - r^2} . $$

Với $r = 0{,}1$: $1 - r^2 = 0{,}99$ và $r/Q = 0{,}02$, nên $X k/F_0 = 1/\sqrt{0{,}9801 + 0{,}0004} = 1{,}0099$ và $\varphi = \arctan(0{,}02/0{,}99) = \qty{0.0202}{rad}$. Số hạng lò xo chiếm ưu thế, và vật đi theo lực với độ giãn tĩnh.

Với $r = 1$: $1 - r^2 = 0$ và $r/Q = 0{,}2$, nên $X k/F_0 = 5 = Q$ và $\varphi = \pi/2$. Chỉ còn lại số hạng cản.

Với $r = 10$: $1 - r^2 = -99$ và $r/Q = 2$, nên $X k/F_0 = 1/\sqrt{9801 + 4} = 0{,}010099$, gần bằng $1/r^2$, và $\varphi$ nằm ở góc phần tư thứ hai, $\pi - \arctan(2/99) = \qty{3.1214}{rad}$. Số hạng khối lượng chiếm ưu thế, và vật chuyển động ngược với lực.
:::

::: answer exr:sod-from-rest
(a) $\tilde x = 4/(8 + 6i) = 0{,}32 - 0{,}24i$, $x_\mathrm{p} = 0{,}32\cos 3t + 0{,}24\sin 3t$, $X = 0{,}40$, $\varphi = \qty{0.6435}{rad}$. (b) $A = -0{,}32$, $B = -0{,}26$. (c) $x(1) = -0{,}1336$, với $-0{,}2829$ từ trạng thái ổn định và $0{,}1493$ từ phần chuyển tiếp. (d) Tại $t = 4{,}64$.
:::

::: solution exr:sod-from-rest
(a) Phương trình có $2\gamma = 2$, $\omega_0^2 = 17$ và $\omega = 3$, nên $\gamma = 1$ và $\omega_\mathrm{d} = \sqrt{17 - 1} = 4$. Theo @eq:sod-complex-amplitude, $\tilde x = 4/(17 - 9 + 6i) = 4(8 - 6i)/100 = 0{,}32 - 0{,}24i$. Môđun của nó là $X = 4/\sqrt{100} = 0{,}40$ và $\varphi = \arctan(6/8) = \qty{0.6435}{rad}$. Phần thực của $\tilde x\,e^{3it}$ là $x_\mathrm{p} = 0{,}32\cos 3t + 0{,}24\sin 3t$.

(b) Theo @eq:sod-general-driven, $x = x_\mathrm{p} + e^{-t}(A\cos 4t + B\sin 4t)$. Tại $t = 0$: $x(0) = 0{,}32 + A = 0$, nên $A = -0{,}32$. Vận tốc là $\dot x(0) = 3(0{,}24) + (-A + 4B) = 0{,}72 + 0{,}32 + 4B = 0$, nên $B = -0{,}26$.

(c) $x_\mathrm{p}(1) = 0{,}32\cos 3 + 0{,}24\sin 3 = -0{,}31680 + 0{,}03387 = -0{,}28293$, và phần chuyển tiếp là $e^{-1}(-0{,}32\cos 4 - 0{,}26\sin 4) = 0{,}367879 \times (0{,}20917 + 0{,}19677) = 0{,}14934$. Cộng lại $x(1) = -0{,}13359$. Sau một giây phần chuyển tiếp vẫn còn triệt tiêu một nửa trạng thái ổn định.

(d) Phần chuyển tiếp có biên độ $\sqrt{0{,}32^2 + 0{,}26^2} = 0{,}41231$ nhân với $e^{-t}$, và nó bằng $0{,}01 \times 0{,}40$ khi $e^t = 103{,}08$, tại $t = 4{,}64$.
:::

::: answer exr:sod-lag-read
(a) \qty{2.5}{ms} trên \qty{20}{ms}, nên $\varphi = \pi/4$. (b) Thấp hơn. (c) $\omega/\omega_0 = 0{,}9050$, $f_0 = \qty{55.2}{Hz}$, $X = 3{,}91\,F_0/k$.
:::

::: solution exr:sod-lag-read
(a) Chu kì là $1/(\qty{50}{Hz}) = \qty{20}{ms}$, và mỗi đỉnh của vị trí đến sau đỉnh của lực \qty{2.5}{ms}, một phần tám chu kì. Vậy $\varphi = 2\pi/8 = \pi/4$.

(b) Độ trễ pha nhỏ hơn $\pi/2$, nên theo @fig:sod-resonance tần số cưỡng bức thấp hơn $\omega_0$.

(c) Với $r = \omega/\omega_0$, @eq:sod-steady-state cho $\tan\varphi = (r/Q)/(1 - r^2) = 1$, nên $r^2 + r/Q - 1 = 0$ và $r = (-0{,}2 + \sqrt{0{,}04 + 4})/2 = 0{,}90499$, nghiệm dương. Khi đó $f_0 = \qty{50}{Hz}/0{,}90499 = \qty{55.25}{Hz}$. Vì $1 - r^2 = r/Q = 0{,}18100$, biên độ là $X k/F_0 = 1/(\sqrt 2 \times 0{,}18100) = 3{,}91$.
:::

::: answer exr:sod-curve-read
(a) \qty{2.50}{Hz}, \qty{12.0}{mW}, \qty{2.35}{Hz} và \qty{2.66}{Hz}. (b) $Q = 8{,}1$, $\gamma = \qty{0.97}{s^{-1}}$. (c) $F_0 = \qty{0.137}{N}$.
:::

::: solution exr:sod-curve-read
(a) Đỉnh nằm ở \qty{2.50}{Hz} với \qty{12.0}{mW}. Đường cong cắt \qty{6.0}{mW} tại \qty{2.35}{Hz} và \qty{2.66}{Hz}.

(b) Độ rộng là $\Delta f = \qty{0.31}{Hz}$, nên theo @eq:sod-width $Q = f_0/\Delta f = 2{,}50/0{,}31 = 8{,}1$, và $2\gamma = 2\pi\Delta f$ cho $\gamma = \pi \times \qty{0.31}{Hz} = \qty{0.97}{s^{-1}}$. Đường cong được vẽ với $Q = 8$, độ rộng \qty{0.3125}{Hz} và $\gamma = \qty{0.9817}{s^{-1}}$.

(c) Tại đỉnh $P = F_0^2/(4m\gamma)$, nên $F_0 = \sqrt{4m\gamma P} = \sqrt{4(\qty{0.40}{kg})(\qty{0.97}{s^{-1}})(\qty{0.0120}{W})} = \qty{0.137}{N}$.
:::

::: answer exr:sod-washer
(a) $f_0 = \qty{5.03}{Hz}$. (b) \qty{0.500}{mm} tại $f_0$ và \qty{0.133}{mm} tại \qty{20}{Hz}. (c) \qty{0.50}{m/s^2} và \qty{2.10}{m/s^2}: chuyển động lớn hơn tại $f_0$, sự rung lắc mạnh hơn tại \qty{20}{Hz}.
:::

::: solution exr:sod-washer
(a) $\omega_0 = \sqrt{k/M} = \sqrt{1000} = \qty{31.623}{s^{-1}}$, nên $f_0 = \qty{5.033}{Hz}$, và $\gamma = \omega_0/(2Q) = \qty{3.953}{s^{-1}}$.

(b) Tại $\omega_0$ lực có biên độ $(\qty{0.010}{kg.m})(\qty{1000}{s^{-2}}) = \qty{10}{N}$, và đáp ứng bằng $Q$ lần độ giãn tĩnh của nó: $X = 4 \times (\qty{10}{N})/(\qty{8.0e4}{N/m}) = \qty{0.500}{mm}$. Tại 1200 vòng một phút, \qty{20}{Hz}, $\omega = \qty{125.66}{s^{-1}}$ và lực là $0{,}010\,\omega^2 = \qty{157.9}{N}$, lớn hơn mười sáu lần. Nhưng theo @eq:sod-steady-state, $X = (F_0/M)/\sqrt{(\omega_0^2 - \omega^2)^2 + 4\gamma^2\omega^2} = (\qty{1.974}{m/s^2})/\sqrt{14791^2 + 993{,}5^2}\,\unit{s^{-2}} = \qty{0.133}{mm}$. Số hạng khối lượng chiếm ưu thế ở tốc độ cao.

(c) Gia tốc của nóc máy có biên độ $X\omega^2$: $(\qty{0.500}{mm})(\qty{1000}{s^{-2}}) = \qty{0.50}{m/s^2}$ tại $f_0$, và $(\qty{0.1332}{mm})(\qty{15791}{s^{-2}}) = \qty{2.10}{m/s^2}$ tại \qty{20}{Hz}. Chuyển động lớn nhất khi lồng giặt đi qua $f_0$ trên đường tăng tốc, nhưng chiếc điện thoại cảm thấy rung mạnh gấp bốn lần ở tốc độ tối đa, nơi lực đã tăng theo $\omega^2$ còn đáp ứng chỉ giảm theo $1/\omega^2$. Cả hai đều nhỏ hơn $g$, nên chiếc điện thoại rung trên nóc máy mà không bị nảy lên.
:::

::: answer exr:sod-beats
(a) $x = (\cos 18t - \cos 20t)/76 = \sin t\,\sin 19t/38$, tính bằng mét. (b) $1/38 = \qty{0.0263}{m}$ gần $t = \pi/2 + n\pi$; đứng yên tại $t = n\pi$. (c) Chuyển động trở thành $t\sin(\omega_0 t)/(2\omega_0)$ theo đơn vị $F_0/m$, tăng không giới hạn. (d) Dao động ổn định ở \qty{18}{s^{-1}}, biên độ \qty{0.0132}{m}.
:::

::: hint exr:sod-beats
Khi không có cản, phần tự do là $A\cos 20t + B\sin 20t$ và trạng thái ổn định là $\cos 18t/(\omega_0^2 - \omega^2)$. Với (a), dùng $\cos a - \cos b = 2\sin\tfrac{a + b}{2}\sin\tfrac{b - a}{2}$.
:::

::: solution exr:sod-beats
(a) Với $\gamma = 0$ trạng thái ổn định là $x_\mathrm{p} = \cos 18t/(400 - 324) = \cos 18t/76$, cùng pha với lực cưỡng bức. Phần tự do là $A\cos 20t + B\sin 20t$. Từ trạng thái nghỉ, $A = -1/76$ và $20B = 0$, nên $x = (\cos 18t - \cos 20t)/76$. Theo gợi ý, $\cos 18t - \cos 20t = 2\sin 19t\,\sin t$, và $x = \sin t\,\sin 19t/38$: một dao động nhanh ở \qty{19}{s^{-1}} bên trong đường bao chậm $\lvert\sin t\rvert/38$.

(b) Đường bao lớn nhất, $1/38 = \qty{0.0263}{m}$, tại $t = \pi/2 + n\pi$, và bằng không tại $t = n\pi$, cứ mỗi \qty{3.14}{s}, như hình cho thấy. Đây là hiện tượng phách: phần chuyển tiếp và trạng thái ổn định, ở các tần số gần nhau, lúc cùng nhịp lúc lệch nhịp, và dao động đến rồi đi với chu kì phách $2\pi/(\omega_0 - \omega) = \qty{3.14}{s}$, thời gian giữa hai lần lặng.

(c) Khi $\omega$ tiến gần $\omega_0$ các phách dài hơn và cao hơn. Ở giới hạn, $(\cos\omega t - \cos\omega_0 t)/(\omega_0^2 - \omega^2)$ là một tỉ số của hai số gia, và nó tiến tới $t\sin(\omega_0 t)/(2\omega_0)$, theo đơn vị $F_0/m$. Dao động này lớn dần tỉ lệ với thời gian, đó là trường hợp không cản của @mis:sod-infinite.

(d) Một độ cản nhỏ làm phần chuyển tiếp tắt với tốc độ $\gamma$. Các phách mờ dần, và sau vài lần $1/\gamma$ chỉ còn lại trạng thái ổn định, ở tần số cưỡng bức \qty{18}{s^{-1}} với biên độ gần $1/76 = \qty{0.0132}{m}$, một nửa độ cao của phách lớn nhất.
:::

::: answer exr:sod-nine
(a) 0,555 tại \qty{1009}{kHz} và 0,550 tại \qty{991}{kHz}. (b) $Q \ge 167{,}4$. (c) \qty{5.97}{kHz}; một âm cách sóng mang \qty{4.5}{kHz} giữ lại 0,31 công suất của nó.
:::

::: solution exr:sod-nine
(a) Theo @eq:sod-power, chia cho giá trị đỉnh $F_0^2/(4m\gamma)$, phần công suất đỉnh tại $f$ là
$$ \frac{P}{P_\mathrm{max}} = \frac{1}{1 + Q^2\,(f_0/f - f/f_0)^2} . $$
Tại \qty{1009}{kHz}, $f_0/f - f/f_0 = -0{,}017920$, $Q^2(\dots)^2 = 0{,}8028$ và phần đó là 0,555. Tại \qty{991}{kHz}, $0{,}018082$ cho 0,550.

(b) Một phần mười cần $Q\,\lvert f_0/f - f/f_0 \rvert = 3$. Đài bên cạnh phía trên, gần hơn theo cách đo này, cần $Q = 3/0{,}017920 = 167{,}4$; đài phía dưới cần 165,9. Vậy $Q \ge 167{,}4$.

(c) Độ rộng là $f_0/Q = \qty{5.97}{kHz}$, nhỏ hơn dải \qty{9}{kHz} của đài. Một âm cao hơn sóng mang \qty{4.5}{kHz} giữ lại $1/(1 + 167{,}4^2 \times 0{,}008980^2) = 0{,}307$ công suất của nó, và một âm thấp hơn giữ lại 0,305: các nốt cao bị cắt bớt. Một mạch cộng hưởng duy nhất không thể vừa nhận trọn một đài vừa chặn các đài bên cạnh, và vì vậy một máy thu tốt dùng nhiều mạch.
:::

::: answer exr:sod-square
(a) $\sin t$: \qty{0.12498}{m}, \qty{0.0187}{rad}; $\tfrac13\sin 3t$: \qty{0.7407}{m}, $\pi/2$; $\tfrac15\sin 5t$: \qty{0.01249}{m}, \qty{3.0948}{rad}. (b) Số hạng thứ hai, gấp 5,93 lần số hạng thứ nhất. (c) Gần như một hàm $-\cos 3t$ thuần.
:::

::: solution exr:sod-square
(a) $Q = 20$ cho $\gamma = 3/40 = \qty{0.075}{s^{-1}}$, và với $m = \qty{1}{kg}$ mỗi số hạng $F\sin\omega t$, phần thực của $-iF\,e^{i\omega t}$, cho đáp ứng $X\sin(\omega t - \varphi)$ với cùng $X$ và $\varphi$ như với $F\cos\omega t$, và theo @eq:sod-complex-amplitude $\tilde x = F/(9 - \omega^2 + 0{,}15i\omega)$, tính bằng mét. Với $\omega = 1$: $1/(8 + 0{,}15i)$, môđun $0{,}12498$ và độ trễ pha $\arctan(0{,}15/8) = \qty{0.0187}{rad}$. Với $\omega = 3$: $(1/3)/(0{,}45i)$, môđun $0{,}7407$ và độ trễ pha $\pi/2$. Với $\omega = 5$: $(1/5)/(-16 + 0{,}75i)$, môđun $0{,}012486$ và độ trễ pha $\pi - \arctan(0{,}75/16) = \qty{3.0948}{rad}$.

(b) Số hạng ở $3t$ là lực cưỡng bức yếu thứ hai, nhưng cho chuyển động lớn nhất: gấp $0{,}7407/0{,}12498 = 5{,}93$ lần số hạng thứ nhất, và 59 lần số hạng thứ ba.

(c) Trạng thái ổn định là $0{,}12498\sin(t - 0{,}0187) - 0{,}7407\cos 3t + 0{,}0125\sin(5t - 3{,}0948)$, gần như một hàm $-\cos 3t$ thuần với một gợn sóng bằng một phần sáu độ lớn của nó ở tần số \qty{1}{s^{-1}}. Dao động tử chọn số hạng của chuỗi ở tần số riêng của nó, như bộ dò đài chọn một đài.
:::

::: answer exr:sod-lab-resistor
(a) $\gamma = \qty{2593}{s^{-1}}$, $\omega_0 = \qty{10027}{s^{-1}}$, $\omega_\mathrm{d} = \qty{9686}{s^{-1}}$, $Q = 1{,}93$. (b) Một thừa số 0,431; ba cực trị. (c) Khoảng \qty{1973}{Ω}.
:::

::: hint exr:sod-lab-resistor
So sánh phương trình đặc trưng với $s^2 + 2\gamma s + \omega_0^2 = 0$. Với (c), viết $u = R/(2L)$ và $a = 1/(2R_\mathrm{d}C)$; điều kiện $\gamma = \omega_0$ trở thành $(u + a)^2 = 1/(LC) + 4au$.
:::

::: solution exr:sod-lab-resistor
(a) Vòng mạch bây giờ có $R = 470 + 38 = \qty{508}{Ω}$. Khi đó $2\gamma = R/L + 1/(R_\mathrm{d}C)$ cho $\gamma = 2540 + 53{,}19 = \qty{2593.2}{s^{-1}}$, và $\omega_0^2 = (1 + 508/94000)/(LC) = \qty{1.005404e8}{s^{-2}}$ cho $\omega_0 = \qty{10027.0}{s^{-1}}$. Vậy $\omega_\mathrm{d} = \sqrt{\omega_0^2 - \gamma^2} = \qty{9685.9}{s^{-1}}$ và $Q = \omega_0/(2\gamma) = 1{,}93$.

(b) Các cực trị của $e^{-\gamma t}\cos(\omega_\mathrm{d} t - \alpha)$ đến sau mỗi nửa chu kì, $\pi/\omega_\mathrm{d}$, và mỗi cực trị bằng $e^{-\gamma\pi/\omega_\mathrm{d}} = e^{-0{,}8411} = 0{,}431$ cực trị trước. Từ \qty{2.1}{V}: 0,906; 0,391 và \qty{0.168}{V}, nên chỉ có ba cực trị cách giá trị cuối hơn \qty{0.20}{V}, quá ít để khớp tốt $\gamma$.

(c) Theo gợi ý, $u^2 + 2au + a^2 = 1/(LC) + 4au$, tức là $(u - a)^2 = 1/(LC)$, nên $u = a + 1/\sqrt{LC} = 53{,}19 + 10000 = \qty{10053.2}{s^{-1}}$ và $R = 2Lu = \qty{2010.6}{Ω}$ cho vòng mạch. Trừ đi cuộn dây, điện trở là \qty{1972.6}{Ω}, gần giá trị chuẩn \qty{2.0}{kΩ}, giá trị này cho một mạch hơi cản mạnh. Nếu không có bộ chia, đáp số sẽ là $2\sqrt{L/C} - 38 = \qty{1962}{Ω}$.
:::
