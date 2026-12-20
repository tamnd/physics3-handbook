---
title: Lời giải
source: content/E1-electricity-and-magnetism/11-inductance-ac/solutions.md
source_hash: "64b23805"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lac-ready
1. Từ thông là $BA$, và chỉ $B$ thay đổi, nên suất điện động có độ lớn $A\,\mathrm{d}B/\mathrm{d}t = \qty{20e-4}{m^2} \times \qty{0.50}{T/s} = \qty{1.0e-3}{V}$, hay $\qty{1.0}{mV}$.
2. $B = \mu_0NI/\ell = \const[4]{mu_0} \times 1000 \times \qty{2.0}{A}/\qty{0.50}{m} = \qty{5.0e-3}{T}$.
3. $RC = \qty{1.0e4}{\Omega} \times \qty{1.0e-4}{F} = \qty{1.0}{s}$. Sau một hằng số thời gian, còn lại một phần $e^{-1} = 0{,}37$ của điện tích.
4. $\dot{x} = -\omega x_0\sin(\omega t)$ và $\ddot{x} = -\omega^2x_0\cos(\omega t) = -\omega^2x$. Tại $t = 0$, $x = x_0$ và $\dot{x} = 0$.
:::

::: answer chk:lac-inductance
1. Theo @eq:lac-inductor-voltage, điện áp là $\qty{25e-3}{H} \times \qty{40}{A/s} = \qty{1.0}{V}$. Dòng điện tăng, nên đầu mà nó đi vào có điện thế cao hơn.
2. Theo @eq:lac-solenoid, $L$ tăng theo $N^2$, nên tăng 4 lần.
3. Từ trường của ống dây dài là đều trên cuộn nhỏ, nên từ thông của nó qua cuộn nhỏ là một tích. Từ trường của cuộn nhỏ toả ra và thay đổi từ điểm này sang điểm khác trên các vòng của ống dây. Theo @sec:lac-energy, hai hệ số bằng nhau, nên ta tính hệ số dễ tính.
:::

::: answer chk:lac-lr
1. $\tau = L/R = \qty{2.0e-3}{H}/\qty{100}{\Omega} = \qty{2.0e-5}{s}$, hay $\qty{20}{\mu s}$.
2. $1 - e^{-t/\tau} = 0{,}95$ cho $t/\tau = \ln 20 = 3{,}0$.
3. Cuộn dây tích trữ năng lượng $\tfrac12 LI^2$ trong từ trường của nó, và dòng điện không thể dừng cho tới khi năng lượng này đã đi đâu đó. Một bóng đèn gần như không có độ tự cảm, nên dòng điện của nó có thể dừng ngay mà không còn năng lượng dư.
:::

::: answer chk:lac-energy
1. $U = \tfrac12 LI^2 = \tfrac12 \times \qty{0.20}{H} \times (\qty{3.0}{A})^2 = \qty{0.90}{J}$.
2. Năng lượng tăng theo $I^2$, nên tăng 4 lần.
3. $u_B = B^2/(2\mu_0) = (\qty{0.10}{T})^2/(2 \times \const[4]{mu_0}) = \qty{4.0e3}{J/m^3}$.
:::

::: answer chk:lac-lc
1. Năng lượng của tụ điện bằng một nửa $q_0^2/(2C)$, nên $q^2 = q_0^2/2$ và $q = q_0/\sqrt2 = 0{,}71\,q_0$.
2. Toàn bộ năng lượng nằm trong từ trường của cuộn dây. Dòng điện lớn nhất tại thời điểm đó.
3. $R = 2\sqrt{L/C} = 2\sqrt{\qty{0.050}{H}/\qty{2.0e-6}{F}} = \qty{316}{\Omega}$.
:::

## Bài tập

::: answer exr:lac-coil-design
(a) 368 vòng. (b) 387 vòng.
:::

::: solution exr:lac-coil-design
(a) Diện tích của một vòng là $A = \pi d^2/4 = \qty{7.07e-4}{m^2}$. Giải @eq:lac-solenoid theo $N$:
$$ N = \sqrt{\frac{L\ell}{\mu_0A}} = \sqrt{\frac{\qty{1.0e-3}{H} \times \qty{0.12}{m}}{\const[4]{mu_0} \times \qty{7.07e-4}{m^2}}} = 368 . $$
(b) Cuộn dây ngắn chỉ có 0,90 độ tự cảm của @eq:lac-solenoid. Độ tự cảm tăng theo $N^2$, nên số vòng phải tăng $1/\sqrt{0{,}90}$ lần, lên 387. Quấn khoảng 390 vòng, đo, và tháo bớt vòng cho tới khi máy đo chỉ $\qty{1.0}{mH}$.
:::

::: answer exr:lac-coax
(a) $B = \mu_0I/(2\pi r)$ giữa dây và ống, và $B = 0$ bên ngoài ống. (b) $\Phi_B = (\mu_0I\ell/2\pi)\ln(b/a)$. (c) $\qty{2.51e-7}{H/m}$, hay $\qty{0.251}{\mu H/m}$.
:::

::: solution exr:lac-coax
(a) Do tính đối xứng, các đường sức là những vòng tròn quanh trục. Một vòng tròn bán kính $r$ nằm giữa $a$ và $b$ bao quanh dòng điện $I$ của dây, nên định luật Ampère cho $2\pi rB = \mu_0I$ và $B = \mu_0I/(2\pi r)$. Một vòng tròn bên ngoài ống bao quanh $I$ và $-I$, nên $B = 0$ ở đó.

(b) Chia dải thành các dải mỏng bề rộng $\mathrm{d}r$ và chiều dài $\ell$. Từ trường vuông góc với mỗi dải mỏng, nên
$$ \Phi_B = \int_a^b \frac{\mu_0I}{2\pi r}\,\ell\,\mathrm{d}r = \frac{\mu_0I\ell}{2\pi}\ln\frac{b}{a} . $$
(c) Dòng điện đi dọc theo dây và quay về dọc theo ống, nên mạch là một vòng, và dải là mặt của vòng đó. Theo @eq:lac-inductance, $L/\ell = (\mu_0/2\pi)\ln(b/a)$. Với $\mu_0/2\pi = \qty{2.0e-7}{H/m}$ và $\ln 3{,}5 = 1{,}253$, $L/\ell = \qty{2.51e-7}{H/m}$.
:::

::: answer exr:lac-series-coils
(a) Xem lời giải. (b) $M = \qty{3.0}{mH}$ và $L_1 + L_2 = \qty{12.0}{mH}$.
:::

::: solution exr:lac-series-coils
(a) Suất điện động của cuộn 1 có một phần do dòng điện của chính nó và một phần do dòng điện của cuộn 2: $-L_1\,\mathrm{d}I/\mathrm{d}t - M\,\mathrm{d}I/\mathrm{d}t$ khi các từ thông cộng vào nhau. Cuộn 2 có $-L_2\,\mathrm{d}I/\mathrm{d}t - M\,\mathrm{d}I/\mathrm{d}t$. Tổng là $-(L_1 + L_2 + 2M)\,\mathrm{d}I/\mathrm{d}t$, suất điện động của một cuộn $L_1 + L_2 + 2M$. Khi cuộn 2 bị đảo đầu, từ thông của mỗi cuộn qua cuộn kia đổi dấu, và cả hai số hạng $M$ đổi dấu.

(b) $L_1 + L_2 + 2M = \qty{18.0}{mH}$ và $L_1 + L_2 - 2M = \qty{6.0}{mH}$. Hiệu của chúng là $4M = \qty{12.0}{mH}$, nên $M = \qty{3.0}{mH}$. Trung bình của chúng là $L_1 + L_2 = \qty{12.0}{mH}$. Đây là một cách thường dùng để đo $M$ bằng một máy đo chỉ đọc được $L$.
:::

::: answer exr:lac-toroid-ratio
(a) $\qty{15.25}{\mu H}$. (b) $\qty{15.24}{\mu H}$. (c) 0,08 %, khi $b - a$ nhỏ hơn nhiều so với $a$.
:::

::: solution exr:lac-toroid-ratio
(a) $\ln(b/a) = \ln 1{,}1 = 0{,}0953$, và
$$ L = \frac{\mu_0N^2h}{2\pi}\ln\frac{b}{a} = \qty{2.0e-7}{H/m} \times 400^2 \times \qty{0.0050}{m} \times 0.0953 = \qty{1.525e-5}{H} . $$
(b) Tiết diện là $A = h(b - a) = \qty{2.5e-5}{m^2}$ và chiều dài là $2\pi r = \qty{0.330}{m}$, nên $L = \mu_0N^2A/(2\pi r) = \qty{1.524e-5}{H}$.

(c) Chúng khác nhau 0,08 %. Với một vòng xuyến mỏng, $\ln(b/a)$ gần bằng $(b - a)/r$, và từ trường gần như đều trên mặt cắt. Công thức đơn giản là tốt khi bề rộng $b - a$ của vòng xuyến nhỏ so với bán kính của nó.
:::

::: answer exr:lac-lr-basic
(a) $\qty{3.0}{ms}$. (b) $\qty{0.30}{A}$. (c) $\qty{0.26}{A}$. (d) $\qty{1.6}{V}$.
:::

::: solution exr:lac-lr-basic
(a) $\tau = L/R = \qty{0.12}{H}/\qty{40}{\Omega} = \qty{3.0e-3}{s}$.

(b) $I_\mathrm{f} = \mathcal{E}/R = \qty{12}{V}/\qty{40}{\Omega} = \qty{0.30}{A}$.

(c) $t/\tau = 2$, nên theo @eq:lac-lr-rise $I = \qty{0.30}{A} \times (1 - e^{-2}) = \qty{0.30}{A} \times 0{,}865 = \qty{0.26}{A}$.

(d) Điện trở chiếm $IR = \qty{0.259}{A} \times \qty{40}{\Omega} = \qty{10.4}{V}$, nên độ tự cảm có $\qty{12}{V} - \qty{10.4}{V} = \qty{1.6}{V}$. Một cách khác: $L\,\mathrm{d}I/\mathrm{d}t = \mathcal{E}e^{-t/\tau} = \qty{12}{V} \times e^{-2} = \qty{1.6}{V}$.
:::

::: answer exr:lac-lr-record
(a) Có, trong phạm vi tản mát của dữ liệu. (b) $\tau = \qty{6.0}{ms}$. (c) $L = \qty{0.30}{H}$.
:::

::: solution exr:lac-lr-record
(a) Theo @eq:lac-lr-fall, $\ln(I/\mathrm{mA}) = \ln(I_0/\mathrm{mA}) - t/\tau$, một đường thẳng theo $t$. Các giá trị của $\ln(I/\mathrm{mA})$ đi từ 4,62 tại $t = 0$ tới 1,28 tại $t = \qty{20}{ms}$, và chúng nằm trên một đường thẳng với sai lệch khoảng 0,02.

(b) Khớp một đường thẳng với mười một điểm cho độ dốc $-0{,}1666$ trên một mili giây, nên $\tau = \qty{6.0}{ms}$. Hai điểm của đường thẳng cho gần như cùng kết quả: từ $t = 0$ tới $t = \qty{12}{ms}$, $\tau = \qty{12}{ms}/\ln(101{,}4/13{,}7) = \qty{6.0}{ms}$.

(c) $\tau = L/R$, nên $L = R\tau = \qty{50}{\Omega} \times \qty{6.0e-3}{s} = \qty{0.30}{H}$.
:::

::: answer exr:lac-switch
(a) $\qty{0.225}{A}$ ngay sau khi đóng, $\qty{0.90}{A}$ một thời gian dài sau đó. (b) $\qty{26.7}{ms}$. (c) $\qty{27}{V}$, với $\tau = \qty{6.7}{ms}$.
:::

::: solution exr:lac-switch
(a) Ngay sau khi $S$ đóng, cuộn dây chưa có dòng điện, nên dòng điện của pin đi qua $R_1$ và $R_2$ mắc nối tiếp: $I = \qty{9.0}{V}/\qty{40}{\Omega} = \qty{0.225}{A}$. Một thời gian dài sau đó, dòng điện của cuộn dây không đổi, nên cuộn dây không có điện áp và nó nối tắt $R_2$: $I = \qty{9.0}{V}/\qty{10}{\Omega} = \qty{0.90}{A}$, và toàn bộ dòng điện đi qua cuộn dây.

(b) Nhìn từ cuộn dây, phần còn lại của mạch có điện trở $R_1R_2/(R_1 + R_2) = \qty{7.5}{\Omega}$, nên $\tau = \qty{0.20}{H}/\qty{7.5}{\Omega} = \qty{26.7}{ms}$.

(c) Khi $S$ mở, dòng điện của cuộn dây, $\qty{0.90}{A}$, không thể nhảy vọt. Đường đi duy nhất của nó là vòng qua $R_2$, nên $R_2$ có điện áp $\qty{0.90}{A} \times \qty{30}{\Omega} = \qty{27}{V}$, gấp ba lần điện áp của pin. Vòng mạch gồm $L$ và $R_2$ có $\tau = L/R_2 = \qty{6.7}{ms}$. Điện áp có thể lớn hơn $\mathcal{E}$ vì lúc này cuộn dây đóng vai trò nguồn: nó giữ dòng điện của nó, dù điện trở trên đường đi lớn đến đâu.
:::

::: answer exr:lac-lamps-open
(a) Vòng mạch gồm cuộn dây, bóng đèn A, bóng đèn B và điện trở. (b) $\qty{0.30}{A}$, theo chiều ngược với dòng điện của nó trước đó. (c) $\qty{0.25}{s}$. Không: bóng đèn B mờ dần trong một phần của giây.
:::

::: solution exr:lac-lamps-open
(a) Khoá mở cắt pin ra khỏi mạch. Nhánh A và nhánh B bây giờ tạo thành một vòng mạch kín.

(b) Dòng điện của cuộn dây không thể nhảy vọt, nên nó giữ ở $\qty{0.30}{A}$ trong một khoảnh khắc. Nó đi vòng quanh mạch và quay về qua nhánh B. Trong nhánh B, nó chạy theo chiều ngược với dòng điện mà pin đã đẩy, với cùng độ lớn.

(c) Vòng mạch có $L = \qty{15}{H}$ và điện trở $\qty{30}{\Omega} + \qty{30}{\Omega} = \qty{60}{\Omega}$, nên $\tau = L/R = \qty{0.25}{s}$. Bóng đèn B không tắt ngay. Nó sáng như trước trong một khoảnh khắc rồi mờ dần trong một khoảng thời gian cỡ $\qty{0.25}{s}$. Henry đã thấy cùng hiệu ứng đó dưới dạng tia lửa điện khi ông ngắt mạch của mình [@henry1832].
:::

::: answer exr:lac-relay-spark
(a) Khoảng $\qty{2e3}{V}$. (b) $\tau = \qty{0.42}{ms}$, nên dòng điện tắt dần trong vài mili giây.
:::

::: hint exr:lac-relay-spark
(a) Dùng phương pháp của @est:lac-spark: năng lượng $\tfrac12 LI^2$ của cuộn dây đi vào điện dung, $\tfrac12 CV^2$. (b) Khi có điốt, dòng điện đi vòng qua điốt và cuộn dây, và điện trở của vòng mạch là điện trở của cuộn dây. Dùng @eq:lac-lr-fall.
:::

::: answer exr:lac-energy-compare
Tụ điện: $\qty{0.13}{J}$ so với $\qty{0.10}{J}$.
:::

::: solution exr:lac-energy-compare
Cuộn dây tích trữ $\tfrac12 LI^2 = \tfrac12 \times \qty{0.20}{H} \times (\qty{1.0}{A})^2 = \qty{0.10}{J}$, theo @eq:lac-inductor-energy. Tụ điện tích trữ $\tfrac12 CV^2 = \tfrac12 \times \qty{1.0e-4}{F} \times (\qty{50}{V})^2 = \qty{0.125}{J}$ (Chương 5). Tụ điện tích trữ nhiều hơn một chút.
:::

::: answer exr:lac-energy-coax
(a) $U = (\mu_0I^2\ell/4\pi)\ln(b/a)$. (b) $L/\ell = (\mu_0/2\pi)\ln(b/a)$, giống như trong @exr:lac-coax. (c) $\qty{1.25e-5}{J/m}$.
:::

::: hint exr:lac-energy-coax
(a) Dùng từ trường của @exr:lac-coax. Chia khoảng không gian giữa $a$ và $b$ thành các ống mỏng bán kính $r$, bề dày $\mathrm{d}r$ và chiều dài $\ell$. Mỗi ống có thể tích $2\pi r\ell\,\mathrm{d}r$, và $u_B$ như nhau trên nó. (c) $\mu_0/4\pi = \qty{1.0e-7}{H/m}$.
:::

::: answer exr:lac-m-bound
(a) $\qty{6.0}{mH}$. (b) $\qty{14}{mJ}$. (c) Có, nhỏ hơn $\qty{6.0}{mJ}$.
:::

::: solution exr:lac-m-bound
(a) Theo @eq:lac-m-bound, $M \le \sqrt{L_1L_2} = \sqrt{\qty{4.0}{mH} \times \qty{9.0}{mH}} = \qty{6.0}{mH}$.

(b) $\tfrac12 L_1I_1^2 = \qty{2.0}{mJ}$, $\tfrac12 L_2I_2^2 = \qty{18}{mJ}$, và $MI_1I_2 = \qty{3.0}{mH} \times \qty{1.0}{A} \times (\qty{-2.0}{A}) = \qty{-6.0}{mJ}$. Tổng là $\qty{14}{mJ}$.

(c) Mỗi cuộn dây, khi cuộn kia không có dòng điện, tích trữ $\tfrac12 LI^2$, và hai cuộn cộng lại cho $\qty{20}{mJ}$. Các dòng điện có dấu ngược nhau, nên từ trường của hai cuộn dây hướng ngược nhau ở chỗ chúng chồng lên nhau. Ở đó từ trường tổng yếu hơn, và $u_B$ tăng theo $B^2$, nên năng lượng tổng nhỏ hơn tổng các năng lượng.
:::

::: answer exr:lac-lc-basic
(a) $\qty{15.9}{kHz}$. (b) $\qty{50}{mA}$. (c) $\qty{2.5}{\mu J}$.
:::

::: solution exr:lac-lc-basic
(a) $LC = \qty{2.0e-3}{H} \times \qty{5.0e-8}{F} = \qty{1.0e-10}{s^2}$, nên $\omega_0 = 1/\sqrt{LC} = \qty{1.0e5}{rad/s}$ và $f = \omega_0/2\pi = \qty{15.9}{kHz}$.

(b) Điện tích là $q_0 = CV = \qty{5.0e-7}{C}$, và dòng điện lớn nhất là $q_0\omega_0 = \qty{5.0e-2}{A}$.

(c) $U = \tfrac12 CV^2 = \qty{2.5e-6}{J}$. Kiểm tra bằng cuộn dây: $\tfrac12 LI_\mathrm{max}^2 = \tfrac12 \times \qty{2.0e-3}{H} \times (\qty{0.050}{A})^2 = \qty{2.5e-6}{J}$.
:::

::: answer exr:lac-ring
(a) $\qty{446}{s^-1}$. (b) 14,1. (c) $\qty{13.5}{mH}$. (d) $\qty{12.0}{\Omega}$.
:::

::: solution exr:lac-ring
(a) Các đỉnh cách nhau một chu kì $T = \qty{0.50}{ms}$, và biên độ giảm theo $e^{-\gamma t}$. Vậy $e^{-\gamma T} = 0{,}80$, và $\gamma = \ln(1{,}25)/T = 0{,}2231/\qty{5.0e-4}{s} = \qty{446}{s^-1}$.

(b) Tần số góc của dao động là $\omega_\mathrm{d} = 2\pi/T = \qty{1.257e4}{rad/s}$. Khi đó $\omega_0 = \sqrt{\omega_\mathrm{d}^2 + \gamma^2} = \qty{1.257e4}{rad/s}$: sự tắt dần làm nó thay đổi chưa tới 0,1 %. $Q = \omega_0/(2\gamma) = 14{,}1$.

(c) $L = 1/(\omega_0^2C) = 1/((\qty{1.257e4}{rad/s})^2 \times \qty{4.7e-7}{F}) = \qty{1.35e-2}{H}$.

(d) $R = 2\gamma L = 2 \times \qty{446}{s^-1} \times \qty{1.35e-2}{H} = \qty{12.0}{\Omega}$.
:::

::: answer exr:lac-critical
(a) Xem gợi ý. (b) $A = q_0$ và $B = \omega_0q_0$. (c) $\qty{0.66}{ms}$, so với $\qty{46}{ms}$ của đường bao với $R = \qty{2.0}{\Omega}$.
:::

::: hint exr:lac-critical
(a) Chia @eq:lac-rlc-ode cho $L$ và đặt $\gamma = \omega_0$: $\ddot{q} + 2\omega_0\dot{q} + \omega_0^2q = 0$. Tính $\dot{q}$ và $\ddot{q}$, và gom các số hạng không có $t$ và các số hạng có $t$. Mỗi nhóm phải bằng không. (b) Tại $t = 0$, $q = A$ và $\dot{q} = B - \omega_0A$. (c) Giải $(1 + x)e^{-x} = 0{,}01$ theo $x = \omega_0t$ bằng cách thử: $x$ nằm giữa 6 và 7. Đường bao giảm xuống 1 phần trăm khi $\gamma t = \ln 100$.
:::
