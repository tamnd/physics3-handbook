---
title: Mạch bậc hai
source: content/E2-electronics/02-signals-in-time-and-frequency/04-sig-second-order.md
source_hash: "4f0c2249"
translator: agent
reviewed_by: ""
---

Một bộ lọc RC chỉ có một tần số gãy và một độ dốc, và hệ số khuếch đại của nó không bao giờ vượt quá 1. Một cuộn cảm cùng một tụ điện làm được nhiều hơn thế. Chúng cộng hưởng, như @sec:lac-ac đã cho thấy, nên một mạch gồm cả hai có thể chọn ra một dải tần, hoặc cắt phía trên tần số gãy với độ dốc gấp đôi mạch RC, hoặc dao động ngân lên khi bị một bước nhảy tác động. Mục này lấy mạch RLC nối tiếp của E1 và đọc các hiệu điện thế của nó như tín hiệu ra của các bộ lọc. Phương trình của nó có đạo hàm bậc hai, nên đây là các bộ lọc *bậc hai*.

::: figure fig:sig-rlc-circuits {fig=e2-02-rlc-circuits width=0.9}
Một mạch RLC nối tiếp, hai bộ lọc. (a) Tín hiệu ra lấy trên điện trở: một bộ lọc thông dải, cho qua các tần số gần $f_0$. (b) Tín hiệu ra lấy trên tụ điện: một bộ lọc thông thấp, có một đỉnh gần $f_0$ khi $Q$ lớn. Trong cả hai mạch, nguồn đẩy cùng một dòng điện qua $R$, $L$ và $C$.
:::

## Bộ lọc thông dải

Hãy cấp cho mạch nối tiếp một tín hiệu hình sin và lấy tín hiệu ra trên điện trở, như ở @fig:sig-rlc-circuits(a). Dòng điện lớn nhất khi cộng hưởng, $\omega_0 = 1/\sqrt{LC}$, nên tín hiệu ra cũng vậy.

::: derivation der:sig-bandpass (Bộ lọc thông dải RLC)
Tổng trở của mạch vòng là $Z = R + \mathrm{i}(\omega L - 1/(\omega C))$ (@eq:lac-z-series). Như ở @der:lac-width, đặt $x = \omega/\omega_0$ và dùng $\omega_0L = QR$ từ @eq:lac-q; khi đó $\omega L - 1/(\omega C) = QR(x - 1/x)$. Tín hiệu ra là $R\hat{I}$ và tín hiệu vào là $Z\hat{I}$, nên
$$ H(\omega) = \frac{R}{Z} = \frac{1}{1 + \mathrm{i}Q\left(x - 1/x\right)} . $$ {#eq:sig-bandpass}
Độ lớn của nó chính là đường cộng hưởng của @eq:lac-resonance. Tại $x = 1$, $H = 1$. Ở chỗ $Q(x - 1/x) = \pm1$, hệ số khuếch đại bằng $1/\sqrt{2}$ và độ lệch pha bằng $\mp45^\circ$; đó là các điểm nửa công suất của @eq:lac-half-power, và khoảng cách giữa chúng là bề rộng dải thông $\Delta\omega = \omega_0/Q$ của @eq:lac-bandwidth. Ở xa phía dưới $\omega_0$, số hạng $-\mathrm{i}Q/x$ trội hơn và $\lvert H\rvert \approx x/Q$; ở xa phía trên, $\lvert H\rvert \approx 1/(Qx)$.
:::

Mạng của @eq:sig-bandpass là một **bộ lọc thông dải**: nó cho qua một dải rộng $\Delta f = f_0/Q$ quanh $f_0$ và cắt ở cả hai phía, với độ dốc $20$ dB mỗi đêcac khi ở xa tâm. Bộ lọc thông dải ở @sec:sig-bode, ghép từ hai tầng RC, có đỉnh phẳng giữa hai tần số gãy cách xa nhau. Bộ lọc thông dải RLC có đỉnh tròn, và bề rộng của nó do $Q$ quyết định: $Q$ lớn cho dải hẹp. Một máy thu thanh chọn một đài giữa rất nhiều đài nhờ một bộ lọc thông dải có $Q$ lớn, như mạch cộng hưởng ở @ex:lac-radio của E1 đã làm.

::: example ex:sig-bandpass (Bộ lọc thông dải của bài thực hành)
*Bài toán.* Một cuộn cảm $\qty{10}{mH}$, một tụ điện $\qty{100}{nF}$ và một điện trở $\qty{100}{Ω}$ mắc nối tiếp, tín hiệu ra lấy trên điện trở. Tìm tần số trung tâm, hệ số phẩm chất, bề rộng dải thông và hai tần số nửa công suất. Hệ số khuếch đại tại tần số gấp đôi tần số trung tâm là bao nhiêu?

*Lời giải.* $LC = \qty{1.0e-9}{s^2}$, nên $\omega_0 = \qty{31623}{rad/s}$ và $f_0 = \omega_0/(2\pi) = \qty{5033}{Hz}$. Theo @eq:lac-q, $Q = \omega_0L/R = \qty{316.2}{Ω}/\qty{100}{Ω} = 3{,}16$. Bề rộng dải thông là $\Delta f = f_0/Q = \qty{1592}{Hz}$. Với $\gamma = R/(2L) = \qty{5000}{s^{-1}}$, @eq:lac-half-power cho $\omega_\pm = \qty{32016}{rad/s} \pm \qty{5000}{rad/s}$, nên $f_- = \qty{4300}{Hz}$ và $f_+ = \qty{5891}{Hz}$. Tại $x = 2$, $Q(x - 1/x) = 3{,}162 \times 1{,}5 = 4{,}743$, và hệ số khuếch đại là $1/\sqrt{1 + 22{,}5} = 0{,}206$, tức $-13{,}7$ dB.

*Kiểm tra.* $f_+ - f_- = \qty{1591}{Hz}$, đúng bằng bề rộng dải thông trong phạm vi làm tròn, và $\sqrt{f_+f_-} = \qty{5033}{Hz} = f_0$: hai điểm nửa công suất nằm cân đối hai bên tâm trên trục logarit, như ở @fig:sig-rlc-gain(a). Bài thực hành của chương này đo chính bộ lọc đó.
:::

## Bộ lọc thông thấp bậc hai

Bây giờ hãy lấy tín hiệu ra trên tụ điện, @fig:sig-rlc-circuits(b). Ở tần số thấp, tụ điện nhận gần hết hiệu điện thế; ở tần số cao, cuộn cảm nhận phần đó.

::: derivation der:sig-lowpass2 (Bộ lọc thông thấp RLC)
Hiệu điện thế trên tụ điện là $\hat{I}/(\mathrm{i}\omega C)$, và $1/(\omega C) = QR/x$, nên
$$ H(\omega) = \frac{1}{\mathrm{i}\omega C\,Z} = \frac{1}{1 - x^2 + \mathrm{i}x/Q} . $$ {#eq:sig-lowpass2}
Tại $x = 1$ phần thực triệt tiêu, $H = -\mathrm{i}Q$: hệ số khuếch đại bằng $Q$ và độ lệch pha bằng $-90^\circ$, đúng như @eq:lac-vc-res. Ở xa phía trên, $x^2$ trội hơn, $\lvert H\rvert \approx 1/x^2$, và độ lệch pha tiến về $-180^\circ$. Bình phương hệ số khuếch đại là $1/\left((1 - x^2)^2 + x^2/Q^2\right)$; mẫu số nhỏ nhất tại $x^2 = 1 - 1/(2Q^2)$, nên chỉ có đỉnh khi $Q > 1/\sqrt{2}$, và tại đó
$$ \lvert H\rvert_\text{max} = \frac{Q}{\sqrt{1 - 1/(4Q^2)}} . $$ {#eq:sig-peak}
:::

Thừa số $1/x^2$ là hai thừa số $\omega$, nên ở xa phía trên tần số gãy, hệ số khuếch đại của @eq:sig-lowpass2 giảm $40$ dB mỗi đêcac, nhanh gấp đôi mạch RC. Đường phác bằng các đoạn thẳng nằm ngang ở $0$ dB đến $f_0$ và đi xuống $40$ dB mỗi đêcac phía trên đó. Gần tần số gãy, đường thật lệch khỏi đường phác một lượng $20\log_{10}Q$, lệch lên khi $Q > 1$ và lệch xuống khi $Q < 1$. Với $Q = 1/\sqrt{2}$ thì hoàn toàn không có đỉnh, và hệ số khuếch đại tại $f_0$ là $-3{,}0$ dB, giống một tần số gãy bậc một: đây là đáp ứng phẳng nhất, gọi là bộ lọc *Butterworth*, theo tên nhà vật lí người Anh Stephen Butterworth, người mô tả nó năm 1930.

::: figure fig:sig-rlc-gain {fig=e2-02-rlc-gain width=1}
Đồ thị Bode của hệ số khuếch đại của hai bộ lọc ở @fig:sig-rlc-circuits với $L = \qty{10}{mH}$ và $C = \qty{100}{nF}$, nên $f_0 = \qty{5.03}{kHz}$, ứng với $R = \qty{100}{Ω}$ ($Q = 3{,}16$, nét liền), $\qty{316}{Ω}$ ($Q = 1{,}00$, nét màu) và $\qty{1000}{Ω}$ ($Q = 0{,}316$, nét đứt). (a) Bộ lọc thông dải: đỉnh luôn ở $0$ dB, và hẹp hơn khi $Q$ lớn hơn. Vạch ngang đánh dấu bề rộng dải thông $\qty{1592}{Hz}$ ứng với $Q = 3{,}16$. (b) Bộ lọc thông thấp: một đỉnh $+10{,}1$ dB gần $f_0$ khi $Q = 3{,}16$, và ở xa phía trên thì giảm $40$ dB mỗi đêcac, với mọi $R$.
:::

Với các linh kiện ở @ex:sig-bandpass, bộ lọc thông thấp có $\lvert H\rvert = Q = 3{,}16$ tại $f_0$, tức $+10{,}0$ dB. Theo @eq:sig-peak, đỉnh của nó bằng $3{,}20$, tức $+10{,}1$ dB, tại $x^2 = 0{,}95$, ứng với $\qty{4905}{Hz}$. Một bộ lọc có hệ số khuếch đại bằng ba không phải là một bộ khuếch đại: nó không thể cho ra công suất lớn hơn công suất nó nhận vào. Hiệu điện thế dồn lên trên tụ điện vì năng lượng dao động qua lại giữa tụ điện và cuộn cảm, và nguồn bù thêm năng lượng trong mỗi chu kì. Một bộ lọc thông thấp có $Q$ lớn thường là một khiếm khuyết. Một bộ lọc loa hay đầu vào của một mạch đo mà có đỉnh sẽ khuếch đại riêng một dải tần và làm méo màu tín hiệu.

## Đáp ứng bậc thang: tắt dần và dao động ngân

::: figure fig:sig-rlc-step {fig=e2-02-rlc-step width=1}
Hiệu điện thế trên tụ điện trong mạch ở @fig:sig-rlc-circuits(b) sau khi nguồn nhảy từ $\qty{0}{V}$ lên $\qty{1}{V}$ tại $t = 0$, với các linh kiện và ba điện trở của @fig:sig-rlc-gain. Với $Q = 3{,}16$ (nét liền), nó vọt lố lên $\qty{1.60}{V}$ và dao động ngân với chu kì $\qty{201}{\mu s}$; với $Q = 1{,}00$ (nét màu), nó vọt lố lên $\qty{1.16}{V}$; với $Q = 0{,}316$ (nét đứt), nó tăng chậm mà không vọt lố.
:::

Bây giờ cho nguồn nhảy từ $0$ lên $V_0$ tại $t = 0$, khi mạch đang ở trạng thái nghỉ. Điện tích tuân theo @eq:lac-rlc-ode của E1 với $V_0$ ở vế phải, và hiệu điện thế trên tụ điện đi từ $0$ đến $V_0$ theo một trong ba cách mà E1 đã tìm ra cho mạch dao động tự do. Với $\gamma = R/(2L)$ và $\omega_\mathrm{d} = \sqrt{\omega_0^2 - \gamma^2}$, trường hợp tắt dần yếu $\gamma < \omega_0$ cho
$$ V_C(t) = V_0\left[1 - \mathrm{e}^{-\gamma t}\left(\cos\omega_\mathrm{d}t + \frac{\gamma}{\omega_\mathrm{d}}\sin\omega_\mathrm{d}t\right)\right] , $$ {#eq:sig-step2}
bắt đầu từ $0$ với tiếp tuyến nằm ngang, vì cuộn cảm không cho dòng điện nhảy vọt. Hiệu điện thế đạt cực đại đầu tiên tại $t = \pi/\omega_\mathrm{d}$, sau nửa chu kì, với giá trị $V_0\left(1 + \mathrm{e}^{-\pi\gamma/\omega_\mathrm{d}}\right)$.

Với ba điện trở của @fig:sig-rlc-step:

- $R = \qty{100}{Ω}$, $Q = 3{,}16$. Ở đây $\gamma = \qty{5000}{s^{-1}}$ và $\omega_\mathrm{d} = \qty{31225}{rad/s}$, nên độ vọt lố bằng $\mathrm{e}^{-0{,}503} = 0{,}605$ của bước nhảy, và dao động ngân có chu kì $2\pi/\omega_\mathrm{d} = \qty{201}{\mu s}$. Biên độ của nó giảm $\mathrm{e}$ lần sau $1/\gamma = \qty{200}{\mu s}$, khoảng một chu kì.
- $R = \qty{316}{Ω}$, $Q = 1{,}00$. Độ vọt lố bằng $0{,}163$ của bước nhảy, và sau lần dao động đầu tiên thì khó còn thấy dao động ngân.
- $R = \qty{1000}{Ω}$, $Q = 0{,}316$. Lúc này $\gamma = \qty{50000}{s^{-1}}$ lớn hơn $\omega_0$, và @eq:lac-rlc-roots cho hai nghiệm thực, $s = \qty{-11270}{s^{-1}}$ và $s = \qty{-88730}{s^{-1}}$. Thành phần nhanh tắt trước, và hiệu điện thế tăng chậm đến $V_0$ với hằng số thời gian chậm $\qty{88.7}{\mu s}$, không vọt lố.

Trường hợp tới hạn là $R = 2\sqrt{L/C} = \qty{632}{Ω}$, $Q = 0{,}5$: tăng nhanh nhất mà không vọt lố.

Hai bức tranh kể cùng một câu chuyện. Một đỉnh cao và hẹp trong đáp ứng tần số đi kèm với một dao động ngân kéo dài trong đáp ứng bậc thang, và cả hai đều được đo bằng $Q$. Sau $Q$ chu kì, tức thời gian $2\pi Q/\omega_0 = \pi/\gamma$, dao động ngân giảm theo thừa số $\mathrm{e}^{-\pi}$, còn khoảng 4 %, nên có một quy tắc thô để đọc $Q$ trên máy hiện sóng: đếm số lần dao động cho đến khi dao động ngân khó còn thấy. Một mạch có $Q = 3$ ngân khoảng ba lần, như trên @fig:sig-rlc-step, còn một tinh thể thạch anh có $Q = 10^5$ ngân cả trăm nghìn lần. Một mục sau sẽ làm cho mối liên hệ giữa hai bức tranh trở nên chính xác đối với mạch RC.

::: check chk:sig-second-order
1. Một cuộn cảm $\qty{1.0}{mH}$, một tụ điện $\qty{10}{nF}$ và một điện trở $\qty{50}{Ω}$ tạo thành một bộ lọc thông dải nối tiếp. Tìm $f_0$, $Q$ và bề rộng dải thông $\Delta f$.
2. Cũng các linh kiện đó tạo thành một bộ lọc thông thấp với tín hiệu ra lấy trên tụ điện. Hệ số khuếch đại tính theo đêxiben của nó tại $f_0$ là bao nhiêu, và ở xa phía trên $f_0$ hệ số khuếch đại giảm với độ dốc nào?
3. Điện trở nào làm mạch ở @ex:sig-bandpass tắt dần tới hạn, và khi đó $Q$ bằng bao nhiêu?
4. Đáp ứng bậc thang của một bộ lọc dao động ngân với chu kì $\qty{0.10}{ms}$ và gần như tắt hẳn sau khoảng mười lần dao động. Hãy ước lượng $f_0$ và $Q$.
:::
