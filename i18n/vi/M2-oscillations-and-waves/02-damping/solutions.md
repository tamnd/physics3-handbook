---
title: Lời giải
source: content/M2-oscillations-and-waves/02-damping/solutions.md
source_hash: "49e7b96a"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dmp-ready
1. $\omega_0 = \sqrt{k/m} = \sqrt{\qty{20}{N/m}/\qty{0.50}{kg}} = \qty{6.3}{rad/s}$, và $T = 2\pi/\omega_0 = \qty{0.99}{s}$.
2. $b = F/v$ có đơn vị $\unit{N}/(\unit{m/s}) = \unit{N s/m} = \unit{kg/s}$.
3. $e^{(-1 + 2i)t} = e^{-t}e^{2it} = e^{-t}(\cos 2t + i\sin 2t)$. Phần thực của nó là $e^{-t}\cos 2t$.
4. $y = y_0e^{-t/\tau}$, và $y = y_0/e$ tại $t = \tau$.
:::

::: answer chk:dmp-decay
1. $0{,}90^5 = 0{,}59$.
2. $\mathrm{Re} = \rho vd/\eta = \qty{1.2}{kg/m^3} \times \qty{0.3}{m/s} \times \qty{0.02}{m}/\qty{1.8e-5}{Pa s} = 400$. Giá trị này nằm giữa hai định luật. Theo tỉ số của M1, Chương 4, lực cản bậc hai bằng $C_\mathrm{D}\mathrm{Re}/24 \approx 8$ lần lực cản bậc nhất, nên định luật bậc hai gần đúng hơn.
3. Một tỉ lệ lớn hơn. Hệ số góc của $\ln A$ theo số thứ tự lần đưa bằng trừ tỉ lệ mất đi trong mỗi lần đưa, và nó tăng khi xích đu chậm dần. Một trục quay cọ xát làm như vậy, vì nó lấy gần như cùng một năng lượng trong mỗi lần đưa, bất kể biên độ.
:::

::: answer chk:dmp-equation
1. $\omega_0 = \sqrt{\qty{80}{N/m}/\qty{0.20}{kg}} = \qty{20}{rad/s}$, $\gamma = \qty{0.40}{kg/s}/\qty{0.20}{kg} = \qty{2.0}{1/s}$, và $\omega_\mathrm{d} = \sqrt{400 - 1}\,\unit{rad/s} = \qty{19.97}{rad/s}$.
2. $b$ có đơn vị kg/s và $m$ có đơn vị kg, nên $b/m$ có đơn vị $\unit{1/s}$.
3. Phần thực của các nghiệm là $-\gamma/2 = \qty{-0.5}{1/s}$, nên $\gamma = \qty{1.0}{1/s}$. Phần ảo là $\omega_\mathrm{d} = \qty{3.0}{rad/s}$. Khi đó $\omega_0 = \sqrt{\omega_\mathrm{d}^2 + \gamma^2/4} = \sqrt{9{,}25}\,\unit{rad/s} = \qty{3.04}{rad/s}$.
:::

::: answer chk:dmp-regimes
1. $b_\mathrm{c} = 2\sqrt{km} = 2\sqrt{\qty{50}{N/m} \times \qty{2.0}{kg}} = \qty{20}{kg/s}$.
2. $s_\pm = -13 \pm \sqrt{169 - 100} = -13 \pm \sqrt{69}$, nên $s_+ = \qty{-4.7}{1/s}$ và $s_- = \qty{-21.3}{1/s}$. Tốc độ chậm là $\qty{4.7}{1/s}$, trong khi $\omega_0^2/\gamma = \qty{3.8}{1/s}$. Ở đây quy tắc chỉ gần đúng thô, vì $\gamma$ chỉ bằng 2,6 lần $\omega_0$.
3. Đóng van lại. Một rãnh hẹp hơn cho độ tắt dần lớn hơn, và cú sập là dấu hiệu của tắt dần yếu.
:::

::: answer chk:dmp-energy-q
1. $Q = \omega_0/\gamma = 200$, và $\tau = 1/\gamma = \qty{2.0}{s}$.
2. $Q \approx 2\pi E/\Delta E = 2\pi/0{,}01 = 630$.
3. $\Lambda = \ln(5{,}0/4{,}0) = 0{,}22$, và $Q \approx \pi/\Lambda = 14$.
:::

::: answer chk:dmp-friction-laws
1. Các điểm quay lui giảm $\qty{1.4}{cm}$ sau mỗi nửa lần dao động, nên điểm tiếp theo cách vị trí cân bằng $\qty{7.8}{cm}$, và $x_\mathrm{f} = \qty{1.4}{cm}/2 = \qty{0.7}{cm}$.
2. Lần giảm một nửa thứ nhất kéo dài $t_1 = \qty{30}{s}$ và lần thứ hai $2t_1 = \qty{60}{s}$, nên biên độ còn một phần tư sau $\qty{90}{s}$.
3. Lực cản tuyến tính. Trên một khoảng biên độ gấp 5 lần, ma sát khô hoặc lực cản bậc hai sẽ làm đường thẳng cong tới mức nhìn thấy được.
:::

## Bài tập

::: answer exr:dmp-swing-count
(a) $\Lambda = 0{,}051$ và $Q = 61$. (b) Sau khoảng 14 lần đưa (13,5). (c) 9,8 %.
:::

::: solution exr:dmp-swing-count
(a) Mỗi lần đưa giữ lại $0{,}950$ biên độ của lần trước, nên $\Lambda = \ln(1/0{,}950) = 0{,}0513$, và theo @eq:dmp-log-decrement thì $Q \approx \pi/\Lambda = 61$.

(b) Sau $n$ lần đưa, biên độ bằng $0{,}950^n$ lần biên độ ban đầu. Nó bằng $\tfrac12$ khi $n = \ln 2/\Lambda = 13{,}5$.

(c) Năng lượng tỉ lệ với bình phương biên độ, nên mỗi lần đưa giữ lại $0{,}950^2 = 0{,}9025$ năng lượng và mất 9,8 %. @eq:dmp-q-energy cho $2\pi/Q = 10{,}3\,\%$, lớn hơn khoảng $\pi/Q$ lần chính nó, như @sec:dmp-energy-q đã nói.
:::

::: answer exr:dmp-units
(a) $b$: kg/s; $\gamma$: $\unit{1/s}$. (b) $Q$ không có đơn vị. (c) $\sqrt{km}$ có đơn vị kg/s.
:::

::: solution exr:dmp-units
(a) Mỗi số hạng của @eq:dmp-equation là một lực. Vậy $b\dot{x}$ có đơn vị N, và $b$ có đơn vị $\unit{N}/(\unit{m/s}) = \unit{kg\,m\,s^{-2}}\,\unit{s/m} = \unit{kg/s}$. Khi đó $\gamma = b/m$ có đơn vị $(\unit{kg/s})/\unit{kg} = \unit{1/s}$.

(b) $\omega_0$ có đơn vị rad/s, tức là $\unit{1/s}$, vì radian là tỉ số của hai độ dài. Vậy $\omega_0/\gamma$ không có đơn vị.

(c) $k$ có đơn vị $\unit{N/m} = \unit{kg/s^2}$, nên $km$ có đơn vị $\unit{kg^2/s^2}$, và căn bậc hai của nó có đơn vị kg/s, đơn vị của $b$. Thừa số 2 không có đơn vị.
:::

::: answer exr:dmp-trace
(a) $x_0 = \qty{4.0}{cm}$; cực đại thứ tư là $\qty{1.40}{cm}$ tại $t = \qty{2.00}{s}$; $T_\mathrm{d} = \qty{0.500}{s}$. (b) $\Lambda = 0{,}262$ và $Q = 12{,}0$. (c) $\gamma = \qty{1.05}{1/s}$.
:::

::: solution exr:dmp-trace
(a) Bản ghi bắt đầu tại cực đại đầu tiên của nó, $x_0 = \qty{4.0}{cm}$ tại $t = 0$, vì vật bắt đầu từ trạng thái nghỉ. Cực đại thứ tư sau đó ở $t = \qty{2.00}{s}$, nên $T_\mathrm{d} = \qty{2.00}{s}/4 = \qty{0.500}{s}$.

(b) Bốn chu kì nhân biên độ với $e^{-4\Lambda}$, nên
$$ \Lambda = \frac14\ln\frac{\qty{4.0}{cm}}{\qty{1.40}{cm}} = 0.262 , \qquad Q \approx \frac{\pi}{\Lambda} = 12.0 . $$
Tỉ số của cực đại đầu và cực đại thứ tư dùng nhiều phần của bản ghi hơn tỉ số của hai cực đại kề nhau, và nó chính xác hơn.

(c) Theo @eq:dmp-log-decrement, $\gamma = 2\Lambda/T_\mathrm{d} = 2 \times 0{,}262/\qty{0.500}{s} = \qty{1.05}{1/s}$.
:::

::: answer exr:dmp-roots
A: $\gamma = \qty{2.0}{1/s}$, $\omega_0 = \qty{6.1}{rad/s}$, tắt dần yếu, $Q = 3{,}0$. B: $\gamma = \qty{8.0}{1/s}$, $\omega_0 = \qty{4.0}{rad/s}$, tắt dần tới hạn, $Q = 0{,}50$. C: $\gamma = \qty{17}{1/s}$, $\omega_0 = \qty{4.0}{rad/s}$, tắt dần mạnh, $Q = 0{,}24$.
:::

::: solution exr:dmp-roots
Phương trình đặc trưng là $(s - s_+)(s - s_-) = s^2 - (s_+ + s_-)s + s_+s_- = 0$, nên $\gamma = -(s_+ + s_-)$ và $\omega_0^2 = s_+s_-$.

A: $s = (-1{,}0 \pm 6{,}0i)\,\unit{1/s}$, nên $\gamma = \qty{2.0}{1/s}$ và $\omega_0^2 = 1 + 36 = \qty{37}{1/s^2}$, $\omega_0 = \qty{6.1}{rad/s}$. Các nghiệm là số phức, nên sự tắt dần là yếu, và $Q = 6{,}08/2{,}0 = 3{,}0$.

B: nghiệm kép $\qty{-4.0}{1/s}$ cho $\gamma = \qty{8.0}{1/s}$ và $\omega_0 = \qty{4.0}{rad/s}$. Khi đó $\gamma = 2\omega_0$: tắt dần tới hạn, với $Q = 0{,}50$.

C: $\gamma = 1 + 16 = \qty{17}{1/s}$ và $\omega_0^2 = 1 \times 16 = \qty{16}{1/s^2}$, nên $\omega_0 = \qty{4.0}{rad/s}$. Khi đó $\gamma > 2\omega_0$: tắt dần mạnh, với $Q = 4{,}0/17 = 0{,}24$. Nghiệm chậm, $\qty{-1.0}{1/s}$, gần với $-\omega_0^2/\gamma = \qty{-0.94}{1/s}$.
:::

::: answer exr:dmp-shift
$Q = 3{,}6$. Phép gần đúng cho $Q = 3{,}5$.
:::

::: solution exr:dmp-shift
Chu kì dài hơn $\omega_0/\omega_\mathrm{d} = 1/\sqrt{1 - 1/4Q^2}$ lần, vì $\gamma/\omega_0 = 1/Q$. Cho nó bằng 1,010: $1 - 1/4Q^2 = 1/1{,}010^2 = 0{,}9803$, nên $1/4Q^2 = 0{,}0197$ và $Q = 3{,}56$. @eq:dmp-shift nói rằng chu kì dài hơn khoảng $1/8Q^2$. Cho đại lượng này bằng 0,010 thì được $Q = 3{,}54$, gần với giá trị chính xác. Ngay cả với $Q$ thấp tới 4, sự tắt dần làm chu kì thay đổi ít hơn 1 %.
:::

::: answer exr:dmp-critical-check
(a) $C = x_0$ và $D = v_0 + \omega_0x_0$. (b) Xem lời giải. (c) Tại $t = 1/\omega_0$.
:::

::: solution exr:dmp-critical-check
(a) Tại $t = 0$, $x = C$, nên $C = x_0$. Vận tốc là $\dot{x} = (D - \omega_0C - \omega_0Dt)e^{-\omega_0t}$, bằng $D - \omega_0C$ tại $t = 0$. Vậy $D = v_0 + \omega_0x_0$.

(b) Hàm mũ không bao giờ bằng không, nên $x = 0$ chỉ khi $C + Dt = 0$, tại $t = -x_0/D$. Thời điểm này dương chỉ khi $D < 0$, tức là $v_0 < -\omega_0x_0$. Vậy chuyển động đi qua số không nhiều nhất một lần, và chỉ khi nó bị ném về phía số không đủ nhanh.

(c) $D = -2\omega_0x_0 + \omega_0x_0 = -\omega_0x_0$, nên cánh cửa tới khung tại $t = x_0/(\omega_0x_0) = 1/\omega_0$. Vận tốc của nó ở đó là $D\,e^{-1} = -\omega_0x_0/e$, nên nó đập vào khung. Một bộ đóng cửa chỉnh ở tắt dần tới hạn vẫn làm sập một cánh cửa bị đẩy mạnh.
:::

::: answer exr:dmp-bounce
(a) Vọt lố $0{,}25\,x_0$, $T_\mathrm{d} = \qty{0.90}{s}$. (b) $\gamma = \qty{6.2}{1/s}$, $\omega_0 = \qty{7.6}{rad/s}$, $b/b_\mathrm{c} = 0{,}40$. (c) $k = \qty{2.0e4}{N/m}$, $b = \qty{2.2e3}{kg/s}$. (d) Không.
:::

::: solution exr:dmp-bounce
(a) Thân xe hạ xuống tới $-0{,}25\,x_0$ tại $t = \qty{0.45}{s}$, nửa chu kì sau khi thả, nên $T_\mathrm{d} = \qty{0.90}{s}$.

(b) Khi bắt đầu từ trạng thái nghỉ, các điểm quay lui đến sau mỗi nửa chu kì, @sec:dmp-equation, và mỗi điểm bằng $e^{-\gamma T_\mathrm{d}/4}$ lần điểm trước, với dấu ngược lại. Vậy $e^{-\gamma T_\mathrm{d}/4} = 0{,}25$, và
$$ \gamma = \frac{4\ln 4}{T_\mathrm{d}} = \frac{5.55}{\qty{0.90}{s}} = \qty{6.2}{1/s} . $$
Với $\omega_\mathrm{d} = 2\pi/T_\mathrm{d} = \qty{6.98}{rad/s}$, @eq:dmp-omega-d cho $\omega_0 = \sqrt{\omega_\mathrm{d}^2 + \gamma^2/4} = \qty{7.6}{rad/s}$, và $b/b_\mathrm{c} = \gamma/2\omega_0 = 0{,}40$.

(c) $k = m\omega_0^2 = \qty{350}{kg} \times (\qty{7.63}{rad/s})^2 = \qty{2.0e4}{N/m}$ và $b = m\gamma = \qty{350}{kg} \times \qty{6.16}{1/s} = \qty{2.2e3}{kg/s}$.

(d) Tỉ số tắt dần 0,40 lớn hơn giá trị 0,3 của một chiếc ô tô con điển hình, và lớn hơn nhiều so với 0,1 của một bộ giảm xóc đã mòn [@slaski2011]. Bộ giảm xóc còn tốt.
:::

::: answer exr:dmp-meter
(a) $\qty{0.46}{s}$. (b) $\gamma = \qty{20}{1/s}$, ổn định trong $\qty{0.29}{s}$, tiết kiệm được $\qty{0.18}{s}$. (c) Xem gợi ý.
:::

::: hint exr:dmp-meter
Dùng $\omega_0 = 2\pi f_0$ và hàng 2 % trong bảng của @sec:dmp-regimes. Với câu (c), hãy nhìn @fig:dmp-return-time ở bên trái điểm cực tiểu một chút. Độ tắt dần của một cây kim thật không được biết chính xác, và nó thay đổi khi dầu nóng lên.
:::

::: answer exr:dmp-cross
(a) và (b) Xem gợi ý. (c) Chỉ có $v_0 = -3\omega_0x_0$ đi qua số không, tại $t = 0{,}86/\omega_0$.
:::

::: hint exr:dmp-cross
Viết $x = C_+e^{s_+t} + C_-e^{s_-t}$. Khi đó $x = 0$ ở chỗ $e^{(s_+ - s_-)t} = -C_-/C_+$, và vế trái tăng đều từ 1 tại $t = 0$. Tìm $C_\pm$ từ $x_0$ và $v_0$, rồi hỏi khi nào $-C_-/C_+ > 1$. Với $\gamma = 3\omega_0$, các nghiệm là $-0{,}382\,\omega_0$ và $-2{,}618\,\omega_0$.
:::

::: answer exr:dmp-energy-rate
(a), (b) và (c): xem lời giải.
:::

::: solution exr:dmp-energy-rate
(a) Lực cản là $-b\dot{x}$ và vận tốc là $\dot{x}$, nên công suất của nó là $(-b\dot{x})\dot{x} = -b\dot{x}^2$. Đây là @eq:dmp-energy-rate.

(b) Với $\dot{x} = -\omega_0A\sin(\omega_0t - \varphi)$, trung bình của $\sin^2$ trong một chu kì là $\tfrac12$, nên trung bình của $b\dot{x}^2$ là $\tfrac12 b\omega_0^2A^2$. Với $\omega_0^2 = k/m$, giá trị này là $(b/m)\tfrac12 kA^2 = \gamma E$.

(c) Trong một chu kì $T = 2\pi/\omega_0$, năng lượng mất đi là $\gamma E \times 2\pi/\omega_0 = 2\pi E/Q$, vì $Q = \omega_0/\gamma$. Đây là @eq:dmp-q-energy.
:::

::: answer exr:dmp-tuning-fork
(a) $\gamma = \qty{0.69}{1/s}$, $\tau = \qty{1.4}{s}$, $Q = 4{,}0 \times 10^3$. (b) Giảm 1000 lần.
:::

::: solution exr:dmp-tuning-fork
(a) $e^{-\gamma t} = 10^{-6}$ tại $t = \qty{20}{s}$, nên $\gamma = \ln 10^6/\qty{20}{s} = 13{,}8/\qty{20}{s} = \qty{0.69}{1/s}$, và $\tau = 1/\gamma = \qty{1.4}{s}$. Khi đó $Q = \omega_0/\gamma = 2\pi \times \qty{440}{Hz}/\qty{0.691}{1/s} = 4{,}0 \times 10^3$.

(b) Năng lượng tỉ lệ với bình phương biên độ, nên biên độ giảm $\sqrt{10^6} = 1000$ lần.
:::

::: answer exr:dmp-ligo
(a) $\tau = \qty{6.4e5}{s} = 7{,}4$ ngày. (b) 5,1 ngày, khoảng $2 \times 10^8$ chu kì. (c) Nó chỉ mất $3 \times 10^{-9}$ năng lượng trong mỗi chu kì.
:::

::: solution exr:dmp-ligo
(a) $\tau = Q/\omega_0 = 2 \times 10^9/(2\pi \times \qty{500}{Hz}) = \qty{6.4e5}{s}$. Một ngày là $\qty{86400}{s}$, nên $\tau = 7{,}4$ ngày.

(b) $e^{-t/\tau} = \tfrac12$ tại $t = \tau\ln 2 = \qty{4.4e5}{s} = 5{,}1$ ngày. Trong thời gian đó, sợi thực hiện $\qty{500}{Hz} \times \qty{4.4e5}{s} = 2{,}2 \times 10^8$ chu kì.

(c) Theo @eq:dmp-q-energy, sợi chỉ mất $2\pi/Q = 3 \times 10^{-9}$ năng lượng trong mỗi chu kì. Trận động đất truyền năng lượng cho nó trong vài giây, còn sợi cần nhiều ngày để trả lại năng lượng đó. Vì lí do này, các máy dò LIGO cố ý làm tắt dần hai mode dây đàn vĩ cầm thấp nhất của mỗi sợi trong khi quan sát [@cumming2020].
:::

::: answer exr:dmp-coulomb-record
(a) 8,0; 6,5; 5,1; 3,6; 2,1 và 0,64 cm, lần lượt ở hai phía: mỗi điểm thấp hơn điểm trước \qty{1.47}{cm}. (b) $x_\mathrm{f} = \qty{0.74}{cm}$ và $\mu_k = 0{,}030$. (c) Tại $\qty{0.64}{cm}$ ở phía đối diện với chỗ thả, sau năm nửa lần dao động, lúc $t = \qty{2.5}{s}$. (d) $T = \qty{0.99}{s}$.
:::

::: solution exr:dmp-coulomb-record
(a) Các điểm quay lui đọc từ bản ghi cách vị trí cân bằng 8,0; 6,5; 5,1; 3,6; 2,1 và 0,64 cm. Các hiệu đều gần \qty{1.47}{cm}, như @eq:dmp-coulomb-step dự đoán.

(b) Mỗi nửa lần dao động bớt đi $2x_\mathrm{f}$, nên $x_\mathrm{f} = \qty{1.47}{cm}/2 = \qty{0.74}{cm}$. Khi đó $F_\mathrm{f} = kx_\mathrm{f} = \qty{8.0}{N/m} \times \qty{0.0074}{m} = \qty{0.059}{N}$, và $\mu_k = F_\mathrm{f}/mg = \qty{0.059}{N}/(\qty{0.20}{kg} \times \const{g}) = 0{,}030$.

(c) Điểm quay lui thứ năm cách vị trí cân bằng \qty{0.64}{cm}, ở trong vùng chết $|x| \le \qty{0.74}{cm}$, nên khối dừng lại ở đó. Sau một số lẻ nửa lần dao động, nó ở phía đối diện với chỗ thả. Mỗi nửa lần dao động kéo dài $T/2$, nên nó dừng lúc $t = 2{,}5T = \qty{2.5}{s}$.

(d) Ma sát khô không làm thay đổi chu kì, nên $T = 2\pi\sqrt{m/k} = 2\pi\sqrt{\qty{0.20}{kg}/\qty{8.0}{N/m}} = \qty{0.99}{s}$. Trên bản ghi, năm nửa lần dao động kéo dài \qty{2.5}{s}.
:::

::: answer exr:dmp-which-law
(a) Bản ghi 1: ma sát khô. Bản ghi 2: lực cản bậc hai. Bản ghi 3: lực cản tuyến tính. (b) Bản ghi 1 mất $\qty{2.0}{mm}$ mỗi giây; bản ghi 2 có $\kappa = \qty{0.50}{1/(m s)}$; bản ghi 3 có $\gamma = \qty{0.071}{1/s}$. (c) Bản ghi 1, vào khoảng \qty{50}{s}.
:::

::: solution exr:dmp-which-law
(a) Bản ghi 1 giảm \qty{20}{mm} sau mỗi \qty{10}{s}, một lượng như nhau, nên nó thẳng trên đồ thị của $A$: ma sát khô. Bản ghi 3 giữ lại 0,70 biên độ sau mỗi \qty{10}{s}, một tỉ lệ như nhau, nên $\ln A$ thẳng: lực cản tuyến tính. Với bản ghi 2, $1/A$ bằng 10,0; 15,0; 20,0; 25,0 và 30,0 trên mét, một đường thẳng: lực cản bậc hai.

(b) Bản ghi 1: $\mathrm{d}A/\mathrm{d}t = \qty{-20}{mm}/\qty{10}{s} = \qty{-2.0}{mm/s}$. Bản ghi 2: theo @eq:dmp-quadratic-envelope, $\kappa$ là hệ số góc của $1/A$, $\kappa = (\qty{5.0}{1/m})/\qty{10}{s} = \qty{0.50}{1/(m s)}$. Bản ghi 3: $e^{-\gamma \times \qty{10}{s}/2} = 0{,}70$, nên $\gamma = 2\ln(1/0{,}70)/\qty{10}{s} = \qty{0.071}{1/s}$.

(c) Chỉ có ma sát khô dừng lại sau một thời gian hữu hạn. Với \qty{2.0}{mm/s}, bản ghi 1 tới vùng chết của nó vào khoảng \qty{50}{s}. Hai bản ghi kia cứ nhỏ dần mãi; sau một phút, bản ghi 2 ở \qty{25}{mm} và bản ghi 3 ở \qty{12}{mm}.
:::

::: answer exr:dmp-quadratic-halving
(a) Xem lời giải. (b) \qty{510}{s}, rồi thêm \qty{1030}{s}. (c) \qty{630}{s} cho mỗi lần giảm một nửa. Lực cản bậc hai thắng ở biên độ lớn, còn lực cản tuyến tính thắng ở biên độ nhỏ.
:::

::: solution exr:dmp-quadratic-halving
(a) Theo @eq:dmp-quadratic-envelope, $1/A$ tăng thêm $\kappa$ mỗi giây. Để đi từ $A$ xuống $A/2$, $1/A$ phải tăng thêm $1/A$, việc này cần thời gian $1/(\kappa A)$. Lần giảm một nửa thứ nhất, từ $A_0$, kéo dài $t_1 = 1/(\kappa A_0)$. Lần tiếp theo bắt đầu từ $A_0/2$ và kéo dài $2t_1$, lần sau nữa $4t_1$, và cứ thế.

(b) $t_1 = 1/(\qty{0.013}{1/(m s)} \times \qty{0.15}{m}) = \qty{510}{s}$. Lần giảm một nửa tiếp theo, xuống \qty{3.75}{cm}, kéo dài $2t_1 = \qty{1030}{s}$.

(c) Sự mất mát tuyến tính làm $A$ giảm theo $e^{-\gamma t/2}$, nên mỗi lần giảm một nửa kéo dài $\ln 2/(\gamma/2) = 0{,}693/\qty{0.0011}{1/s} = \qty{630}{s}$, bất kể biên độ. Ở \qty{15}{cm}, sự mất mát bậc hai làm biên độ giảm một nửa sớm hơn, nên nó thắng. Hai tốc độ bằng nhau khi $\kappa A = \gamma/2$, tại $A = \qty{8.5}{cm}$. Dưới mức đó, sự mất mát tuyến tính thắng.
:::

::: answer exr:dmp-coulomb-period
(a), (b) và (c): xem lời giải.
:::

::: solution exr:dmp-coulomb-period
(a) Trong một nửa lần dao động, lực ma sát có hướng không đổi, và @eq:dmp-coulomb-force là phương trình của dao động tử tự do quanh tâm $\pm x_\mathrm{f}$. Khối đi từ trạng thái nghỉ ở một điểm quay lui tới trạng thái nghỉ ở điểm tiếp theo, tức là nửa chu kì của dao động tử đó, kéo dài $\pi/\omega_0$ với mọi biên độ.

(b) Theo @eq:dmp-coulomb-step, mỗi nửa lần dao động bớt $2F_\mathrm{f}/k$ khỏi điểm quay lui trong thời gian $\pi/\omega_0$. Do đó các điểm quay lui ở mỗi phía giảm với tốc độ $(2F_\mathrm{f}/k)/(\pi/\omega_0) = 2F_\mathrm{f}\omega_0/\pi k$, và chúng nằm trên hai đường thẳng có hệ số góc $\mp 2F_\mathrm{f}\omega_0/\pi k$, một ở trên và một ở dưới trục.

(c) Trong một chu kì, khối trượt khoảng $4A$, và ma sát lấy đi $4F_\mathrm{f}A$. Với $E = \tfrac12 kA^2$ và $x_\mathrm{f} = F_\mathrm{f}/k$, $2\pi E/\Delta E = 2\pi \times \tfrac12 kA^2/(4kx_\mathrm{f}A) = \pi A/4x_\mathrm{f}$. Nó tăng theo biên độ, như @sec:dmp-friction-laws đã tìm ra.
:::

::: answer exr:dmp-heavy-light
$Q \approx 16$; nó dao động trong khoảng 30 s.
:::

::: solution exr:dmp-heavy-light
Cùng một lực cản lên một vật khối lượng $m$ cho hệ số tắt dần $b/m$, hoặc $\kappa = 4B\omega_0/3\pi m$ với lực cản bậc hai. Hai chai có cùng $\omega_0$, vì chu kì của con lắc không phụ thuộc vào khối lượng của nó. Vậy $Q$ tỉ lệ với $m$, và chai rỗng có $Q \approx 620 \times \qty{0.025}{kg}/\qty{0.95}{kg} \approx 16$. Sau $Q$ chu kì, biên độ giảm còn $e^{-\pi} = 4$ phần trăm (@sec:dmp-energy-q), nên nó dao động khoảng 16 chu kì \qty{2.0}{s}, tức nửa phút. Đây là ước lượng của @mis:dmp-heavy-bob.
:::

::: answer exr:dmp-lab-q
(a) $\Lambda = 0{,}00499$ và $Q = 630$, với sai số khoảng 13. (b) $Q = 566$ từ lần đưa 0 và 50, và 709 từ lần đưa 50 và 100. (c) Xem lời giải.
:::

::: solution exr:dmp-lab-q
(a) $\Lambda = \ln(150{,}7/91{,}5)/100 = 0{,}00499$, và $Q = \pi/\Lambda = 630$. Sai số của $\ln A$ là $0{,}8/A$, nên sai số của hiệu hai lôga là $\sqrt{(0{,}8/150{,}7)^2 + (0{,}8/91{,}5)^2} = 0{,}0102$. Chia cho 100 lần đưa, $\Lambda$ có sai số 0,00010, tức 2 phần trăm, và $Q$ có sai số 13.

(b) Lần đưa 0 và 50: $\Lambda = \ln(150{,}7/114{,}2)/50 = 0{,}00555$ và $Q = 566$. Lần đưa 50 và 100: $\Lambda = \ln(114{,}2/91{,}5)/50 = 0{,}00443$ và $Q = 709$. Sai số của chúng là 3 và 5 phần trăm.

(c) Giá trị từ hai đầu khớp với phép khớp, $Q \approx 620$, trong phạm vi sai số của nó. Hai nửa chênh nhau nhiều hơn hẳn sai số của chúng, như phép khớp hai nửa trong @sec:dmp-decay-lab, cho 573 và 663. Hai điểm chỉ dùng hai trong 101 số đọc, nên chúng kém chính xác hơn phép khớp. Chúng còn che giấu hình dạng: một cặp điểm bao giờ cũng nằm trên một đường thẳng nào đó, và chỉ các điểm ở giữa mới cho thấy chỗ võng.
:::

::: answer exr:dmp-lab-water-period
(a) $m_\mathrm{a} = \qty{0.34}{kg}$, tức $0{,}68\,\rho V$, nằm giữa giá trị của quả cầu, 0,5, và của hình trụ dài, 1. (b) Khoảng \qty{2.32}{s}. (c) Xem gợi ý.
:::

::: hint exr:dmp-lab-water-period
Giải @eq:dmp-lab-period theo $m_\mathrm{a}$, với $\rho V = \qty{0.50}{kg}$. Ở (b), khối lượng kèm theo giữ nguyên, vì nó phụ thuộc vào hình dạng và thể tích của chai chứ không phụ thuộc vào thứ ở bên trong. Ở (c), so sánh $m_\mathrm{a}$ và $\rho V$ với $m$ trong @eq:dmp-lab-period, và nhớ rằng không khí loãng hơn nước 800 lần.
:::

::: answer exr:dmp-lab-mixed
(a) Xem gợi ý. (b) Đường thẳng $\Lambda \approx 0{,}0013 + (\qty{3.1e-5}{1/mm})\bar{A}$ cho $\gamma/2 \approx \qty{0.0007}{1/s}$ và $\kappa \approx \qty{0.016}{1/(m s)}$, với sai số chuẩn khoảng $\qty{0.0004}{1/s}$ và $\qty{0.003}{1/(m s)}$. (c) $C_\mathrm{D} \approx 1{,}4 \pm 0{,}3$, trong phạm vi sai số của giá trị 1,2 từ hai nửa.
:::

::: hint exr:dmp-lab-mixed
Trong một khối lần đưa, biên độ thay đổi ít, nên tốc độ tắt dần $\gamma/2 + \kappa A$ gần bằng giá trị tại $\bar{A}$, và giảm lượng của một lần đưa bằng tốc độ đó nhân với $T$. Tung độ gốc của đường thẳng tại $\bar{A} = 0$ cho $\gamma T/2$, và hệ số góc của nó cho $\kappa T$. Về sai số, hãy để ý xem đường thẳng phải kéo dài ngược lại bao xa mới tới $\bar{A} = 0$, và khoảng biến thiên của $\bar{A}$ nhỏ tới mức nào.
:::
