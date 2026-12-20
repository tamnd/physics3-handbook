---
title: Lời giải
source: content/E1-electricity-and-magnetism/11-inductance-ac/solutions.md
source_hash: "9b1ba509"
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

::: answer chk:lac-ac
1. Điện kháng của một cuộn dây tỉ lệ với $\omega$, nên nó bằng $4 \times \qty{40}{\Omega} = \qty{160}{\Omega}$. Điện kháng của một tụ điện tỉ lệ với $1/\omega$, nên nó bằng $\qty{40}{\Omega}/4 = \qty{10}{\Omega}$.
2. Dưới tần số cộng hưởng $1/(\omega C) > \omega L$, nên $X < 0$ và $\varphi < 0$: dòng điện sớm pha so với nguồn.
3. Tần số cộng hưởng $1/\sqrt{LC}$ không chứa $R$, nên nó không đổi. Độ rộng dải $R/L$ tăng gấp đôi, và dòng điện cực đại $V_0/R$ giảm còn một nửa.
:::

::: answer chk:lac-power
1. $I_\mathrm{rms} = P/V_\mathrm{rms} = \qty{2000}{W}/\qty{230}{V} = \qty{8.7}{A}$, và biên độ lớn gấp $\sqrt{2}$ lần, $\qty{12}{A}$.
2. Điện áp của cuộn dây sớm pha hơn dòng điện một phần tư chu kì, nên $p = VI$ dương trong một phần tư chu kì và âm trong phần tư kế tiếp. Cuộn dây tích năng lượng trong từ trường của nó rồi trả lại, và trung bình của $p$ bằng không.
3. $P = V_\mathrm{rms}I_\mathrm{rms}\cos\varphi = \qty{120}{V}\times\qty{2.0}{A}\times0.50 = \qty{120}{W}$. Với $\cos\varphi = 0{,}50$, $\varphi = 60^\circ$, và công suất phản kháng là $\qty{240}{V.A}\times\sin 60^\circ = \qty{210}{V.A}$.
:::

::: answer chk:lac-lab
1. Dòng điện của cuộn sơ cấp quyết định cả hai điện áp: $V_1$ và $V_2$ đều tỉ lệ với nó. Tỉ số của chúng phụ thuộc vào số vòng, sự liên kết và các thành phần của $Z_1$, không phụ thuộc vào dòng điện.
2. Nhỏ hơn. Từ trường của một chiếc đinh tỏa ra khỏi hai bên của nó, nên các vòng nằm bên cạnh nhận ít từ thông của cuộn sơ cấp hơn các vòng quấn chồng lên nó. Một $k$ nhỏ hơn cho một hệ số góc nhỏ hơn.
3. Điện áp trên cặp phần tử bằng phần $Z/(Z + R_\mathrm{f})$ của điện áp của điện thoại. Nếu $R_\mathrm{f}$ nhỏ so với $|Z|$, phần đó sẽ gần bằng 1 ở mọi tần số, và sẽ không thấy đỉnh nào. Với $\qty{10}{\mu F}$ ở $\qty{200}{Hz}$, $|Z|$ vào khoảng $\qty{6}{\Omega}$, nên $\qty{1.0}{k\Omega}$ là lớn.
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

::: answer exr:lac-reactance-match
(a) $\qty{318}{Hz}$, khi cả hai đều bằng $\qty{50}{\Omega}$. (b) $X_L = \qty{100}{\Omega}$ và $X_C = \qty{25}{\Omega}$: cặp phần tử hoạt động như một cuộn dây.
:::

::: solution exr:lac-reactance-match
(a) $\omega L = 1/(\omega C)$ cho $\omega = 1/\sqrt{LC} = 1/\sqrt{\qty{25e-3}{H}\times\qty{1.0e-5}{F}} = \qty{2000}{rad/s}$, nên $f = \qty{318}{Hz}$. Tại đó $X_L = \omega L = \qty{2000}{rad/s}\times\qty{25e-3}{H} = \qty{50}{\Omega}$, và $X_C$ cũng vậy.

(b) Ở tần số gấp đôi, $X_L$ tăng gấp đôi thành $\qty{100}{\Omega}$ và $X_C$ giảm một nửa còn $\qty{25}{\Omega}$. Điện kháng tổng $X = X_L - X_C = \qty{75}{\Omega}$ dương, nên cặp phần tử hoạt động như một cuộn dây $X/\omega = \qty{18.8}{mH}$.
:::

::: answer exr:lac-voltmeters
(a) $\qty{10}{V}$. (b) 0,60. (c) Cao hơn.
:::

::: solution exr:lac-voltmeters
(a) Điện áp của điện trở cùng pha với dòng điện, còn điện áp của cuộn dây và của tụ điện sớm pha và trễ pha một phần tư chu kì. Vậy phasor của cuộn dây và của tụ điện ngược hướng nhau, vuông góc với phasor của điện trở. Các giá trị hiệu dụng cộng với nhau theo cùng cách: $V = \sqrt{(\qty{6.0}{V})^2 + (\qty{15}{V} - \qty{7.0}{V})^2} = \qty{10}{V}$.

(b) $\cos\varphi = V_R/V = 6{,}0/10 = 0{,}60$.

(c) $V_L = I X_L$ và $V_C = I X_C$ với cùng một dòng điện, nên $X_L > X_C$. Điện kháng của cuộn dây lớn hơn khi tần số cao hơn tần số cộng hưởng.
:::

::: answer exr:lac-scope
(a) $\qty{2.0}{V}$ và $\qty{40}{mA}$, nên $|Z| = \qty{50}{\Omega}$. (b) $45^\circ$, và dòng điện trễ pha. (c) $R = \qty{35}{\Omega}$ và $L = \qty{11}{mH}$.
:::

::: solution exr:lac-scope
(a) Điện áp dao động giữa $\pm\qty{2.0}{V}$ và dòng điện giữa $\pm\qty{40}{mA}$, nên $|Z| = V_0/I_0 = \qty{2.0}{V}/\qty{0.040}{A} = \qty{50}{\Omega}$.

(b) Chu kì ở $\qty{500}{Hz}$ là $\qty{2.0}{ms}$. Dòng điện đạt đỉnh $\qty{0.25}{ms}$ sau điện áp, tức một phần tám chu kì, nên $\varphi = 360^\circ/8 = 45^\circ$. Dòng điện tới sau, nên nó trễ pha, đúng như trong một cuộn dây.

(c) $R = |Z|\cos\varphi = \qty{35.4}{\Omega}$ và $X_L = |Z|\sin\varphi = \qty{35.4}{\Omega}$. Khi đó $L = X_L/\omega = \qty{35.4}{\Omega}/(2\pi\times\qty{500}{Hz}) = \qty{11}{mH}$.
:::

::: answer exr:lac-filter
(a) Xem lời giải. (b) $\qty{995}{Hz}$. (c) 0,099: bộ lọc cho tần số thấp đi qua và chặn tần số cao.
:::

::: solution exr:lac-filter
(a) Cùng một dòng điện chạy qua $R$ và $C$, nên $\hat{V}_\mathrm{in} = \hat{I}(R + 1/(i\omega C))$ và $\hat{V}_\mathrm{out} = \hat{I}/(i\omega C)$. Tỉ số là $1/(1 + i\omega RC)$, và độ lớn của nó là $1/\sqrt{1 + (\omega RC)^2}$.

(b) Tỉ số bằng $1/\sqrt{2}$ khi $\omega RC = 1$, nên $f = 1/(2\pi RC) = 1/(2\pi\times\qty{1600}{\Omega}\times\qty{1.0e-7}{F}) = \qty{995}{Hz}$.

(c) Ở $\qty{10}{kHz}$, $\omega RC = 10{,}05$, và tỉ số là $1/\sqrt{1 + 101} = 0{,}099$. Bộ lọc cho các tín hiệu thấp hơn nhiều so với $\qty{1}{kHz}$ đi qua và chặn các tín hiệu cao hơn nhiều: nó là một bộ lọc thông thấp.
:::

::: answer exr:lac-station
(a) 0,68. (b) $Q = 97$.
:::

::: solution exr:lac-station
(a) Với $x = 1009/1000$, $x - 1/x = 1{,}009 - 0{,}99108 = 0{,}01792$. Khi đó $Q(x - 1/x) = 1{,}075$, và @eq:lac-resonance cho $1/\sqrt{1 + 1{,}075^2} = 0{,}68$.

(b) Phần đó bằng một nửa khi $1 + Q^2(x - 1/x)^2 = 4$, nên $Q = \sqrt{3}/0{,}01792 = 97$.
:::

::: answer exr:lac-rms-shapes
(a) $V_0$. (b) $V_0/\sqrt{3} = 0{,}577\,V_0$. (c) $1{,}11\,V_0$, cao hơn 11 phần trăm.
:::

::: solution exr:lac-rms-shapes
(a) $V^2 = V_0^2$ ở mọi thời điểm, nên trung bình bình phương là $V_0^2$ và giá trị hiệu dụng là $V_0$.

(b) Trong một lần tăng, $V$ đi đều từ $-V_0$ tới $V_0$, nên với $u = V/V_0$, trung bình của $u^2$ là $\tfrac12\int_{-1}^{1}u^2\,\mathrm{d}u = 1/3$. Lần giảm cho cùng kết quả. Vậy $V_\mathrm{rms} = V_0/\sqrt{3}$.

(c) Trung bình của $|V|$ là $V_0$, nên đồng hồ chỉ $1{,}11\,V_0$, cao hơn 11 phần trăm so với giá trị hiệu dụng thật $V_0$. Một đồng hồ ghi "true RMS" tính trung bình bình phương, và không mắc sai số này.
:::

::: answer exr:lac-real-transformer
(a) $\qty{52.9}{W}$ vào cuộn sơ cấp và $\qty{50.6}{W}$ trong bóng đèn. (b) 95,7 phần trăm, và $\qty{2.3}{W}$ nhiệt. (c) Sự làm nóng dây đồng tăng theo bình phương dòng điện. Dòng điện Foucault và từ trễ gần như không đổi.
:::

::: solution exr:lac-real-transformer
(a) Công suất trung bình vào cuộn sơ cấp là $P_1 = V_1I_1\cos\varphi = \qty{230}{V}\times\qty{0.250}{A}\times0{,}92 = \qty{52.9}{W}$. Bóng đèn là một điện trở, nên dòng điện của nó cùng pha với điện áp, và nó nhận $P_2 = \qty{11.5}{V}\times\qty{4.40}{A} = \qty{50.6}{W}$.

(b) Hiệu suất là $P_2/P_1 = \qty{50.6}{W}/\qty{52.9}{W} = 0{,}957$, tức là 95,7 phần trăm. Phần còn lại, $\qty{52.9}{W} - \qty{50.6}{W} = \qty{2.3}{W}$, làm nóng các cuộn dây và lõi.

(c) Hao phí trong dây đồng là $RI^2$ ở mỗi cuộn, nên nó tăng theo bình phương dòng điện của bóng đèn. Dòng điện Foucault và từ trễ sinh ra từ từ thông biến thiên trong lõi. Điện áp lưới quyết định từ thông này, vì $V_1 \approx N_1\,\mathrm{d}\Phi/\mathrm{d}t$, nên các hao phí này gần như không đổi khi bóng đèn bật hay tắt. Vì thế một bộ sạc cắm vào ổ điện mà không nối với gì vẫn hơi ấm lên.
:::

::: answer exr:lac-lab-mutual
(a) Xem lời giải. (b) $\qty{2.27}{mH}$. (c) $\qty{83.3}{mV}$, cao hơn số đo 0,2 phần trăm.
:::

::: solution exr:lac-lab-mutual
(a) Một dòng điện $I_1$ cho mỗi vòng của cuộn sơ cấp từ thông $\Phi_1 = L_1I_1/N_1$. Khi đó mỗi vòng của cuộn thứ cấp có $k\Phi_1$, nên cuộn thứ cấp có từ thông $N_2k\Phi_1 = kN_2L_1I_1/N_1$, và $M = kN_2L_1/N_1$. Với $L_2 = (N_2/N_1)^2L_1$, $\sqrt{L_1L_2} = N_2L_1/N_1$, nên $M = k\sqrt{L_1L_2}$.

(b) $M = 0{,}955\times\sqrt{\qty{1.19}{mH}\times\qty{4.74}{mH}} = \qty{2.27}{mH}$.

(c) Suất điện động là $\omega MI = 2\pi\times\qty{400}{Hz}\times\qty{2.27e-3}{H}\times\qty{14.60e-3}{A} = \qty{83.3}{mV}$. Số đo là $\qty{83.1}{mV}$. Hai giá trị khớp nhau, như phải thế: $k$ được tìm từ chính các số đo này, nên đây là một phép kiểm tra số học, không phải một phép thử mới.
:::

::: answer exr:lac-lab-tune
(a) $\qty{5.34}{\mu F}$. (b) $\qty{21.3}{\mu F}$.
:::

::: solution exr:lac-lab-tune
(a) Từ $f_0 = 1/(2\pi\sqrt{LC})$, $C = 1/(4\pi^2f_0^2L) = 1/(4\pi^2\times(\qty{1000}{Hz})^2\times\qty{4.74e-3}{H}) = \qty{5.34}{\mu F}$.

(b) Với $L_1 = \qty{1.19e-3}{H}$, $C = \qty{21.3}{\mu F}$, gấp bốn lần, vì $L_1$ bằng một phần tư $L_2$.
:::

::: answer exr:lac-parallel-peak
(a) $Z = (r + i\omega L)/(1 - \omega^2LC + i\omega rC)$. (b) Xem gợi ý. (c) $\qty{192}{\Omega}$, và 0,16 điện áp của điện thoại.
:::

::: hint exr:lac-parallel-peak
(a) Cộng các nghịch đảo: $1/Z = 1/(r + i\omega L) + i\omega C$. (b) Tại $\omega_0$, $1 - \omega_0^2LC = 0$, nên $Z = (r + i\omega_0L)/(i\omega_0rC)$. Khi $\omega_0L \gg r$, tử số gần bằng $i\omega_0L$. (c) $L/(rC) = \qty{4.74e-3}{H}/(\qty{2.4}{\Omega}\times\qty{10.3e-6}{F})$. Phần đó là $Z/(Z + R_\mathrm{f})$. Lần chạy mô phỏng của bài thực hành cho cùng phần đó tại đỉnh của nó.
:::
