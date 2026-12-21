---
title: Lời giải
source: content/F3-mathematical-methods-for-physics-i/03-integrals/solutions.md
source_hash: "f1a0056d"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:itg-ready
1. $3x^2$, $2\cos 2x$, $-3e^{-3x}$ và $1/x$.
2. $\tfrac12(\qty{0.10}{m})(\qty{20}{N}) = \qty{1.0}{N\,m}$, tức là \qty{1.0}{J}. Diện tích của một đồ thị có đơn vị bằng đơn vị của chiều cao nhân với đơn vị của đáy.
3. $W = (\qty{12}{N})(\qty{0.50}{m}) = \qty{6.0}{J}$.
4. $F = kx = (\qty{200}{N/m})(\qty{0.050}{m}) = \qty{10}{N}$.
5. $\qty{2.0}{kg}/\qty{0.50}{m} = \qty{4.0}{kg/m}$. Khối tâm ở giữa, cách mỗi đầu \qty{0.25}{m}.
:::

::: answer chk:itg-sums
1. Các tốc độ ở các mép trái là 0; 2; 4; 6 và \qty{8}{m/s}, nên tổng là $(\qty{20}{m/s})(\qty{1.0}{s}) = \qty{20}{m}$. Chính xác, $\int_0^5 2t\,\mathrm{d}t = \qty{25}{m}$. Tốc độ tăng, nên các mép trái cho quá ít.
2. $\int_0^\pi \sin x\,\mathrm{d}x = \bigl[-\cos x\bigr]_0^\pi = 2$, và $\int_0^{2\pi} \sin x\,\mathrm{d}x = 0$. Từ $\pi$ đến $2\pi$, hàm sin âm, và diện tích có dấu của nó, $-2$, triệt tiêu nửa đầu.
3. $W = \bigl[3{,}0x + \tfrac43 x^3\bigr]_0^{1{,}5} = 4{,}5 + 4{,}5 = \qty{9.0}{J}$, và lực trung bình là $\qty{9.0}{J}/\qty{1.5}{m} = \qty{6.0}{N}$.
:::

::: answer chk:itg-elements
1. $I = \int_0^L x^2 (M/L)\,\mathrm{d}x = \tfrac13 ML^2$, gấp bốn lần giá trị đối với điểm giữa. Tính trung bình, khối lượng nằm xa trục hơn.
2. $M = \int_0^1 2{,}0x\,\mathrm{d}x = \qty{1.0}{kg}$ và $\int_0^1 2{,}0x^2\,\mathrm{d}x = \qty{0.667}{kg\,m}$, nên $x_\text{cm} = \qty{0.667}{m}$ tính từ đầu nhẹ.
3. Khối tâm cách đỉnh $\tfrac34 h$, nên cao hơn đáy $\tfrac14 h = \qty{3.0}{cm}$.
:::

::: answer chk:itg-techniques
1. Với $u = x^2$, tích phân là $\tfrac12\int_0^1 e^{-u}\,\mathrm{d}u = \tfrac12(1 - e^{-1}) = 0{,}3161$.
2. Lấy $u = x$, trở thành 1 khi lấy đạo hàm, và $\mathrm{d}v = \sin x\,\mathrm{d}x$, với $v = -\cos x$. Khi đó $\int_0^\pi x\sin x\,\mathrm{d}x = \bigl[-x\cos x\bigr]_0^\pi + \int_0^\pi \cos x\,\mathrm{d}x = \pi + 0 = \pi$. Cách chọn kia, $u = \sin x$, cho $x^2/2$ trong tích phân mới, khó hơn.
3. $\frac{\mathrm{d}}{\mathrm{d}x}(x\ln x - x) = \ln x + x \cdot \frac1x - 1 = \ln x$.
:::

::: answer chk:itg-improper
1. $\int_0^\infty e^{-t/\tau}\,\mathrm{d}t = \tau$. Hàm dưới dấu tích phân là phần hạt nhân vẫn còn ở thời điểm $t$. Mỗi hạt nhân thêm thời gian sống của chính nó vào tích phân, nên tích phân là tổng các thời gian sống chia cho $N_0$: thời gian sống trung bình, $\tau$, như trong @ex:itg-mean-life.
2. $\int_1^\infty x^{-3}\,\mathrm{d}x = 1/(3 - 1) = \tfrac12$. Tích phân thứ hai phân kì, vì $p = 0{,}9 \le 1$.
3. $W = GMm\bigl(1/R - 1/(2R)\bigr) = GMm/(2R) = \qty{3.128e7}{J}$, một nửa công để thoát ra.
:::

::: answer chk:itg-gaussian
1. Với $a = \tfrac12$ trong @eq:itg-gauss-a, $\sqrt{2\pi} = 2{,}5066$. Với $a = 4$, cả trục cho $\sqrt{\pi}/2$, và một nửa của nó là $\sqrt{\pi}/4 = 0{,}4431$.
2. Một số đọc cao quá hơn một độ lệch chuẩn nằm trong một cái đuôi bên ngoài $1\sigma$: $(1 - 0{,}6827)/2 = 0{,}1587$, tức khoảng 16 phần trăm.
3. $v_\text{p}$ tăng theo $\sqrt{T}$, nên tăng 2 lần. Ở cùng một nhiệt độ, $v_\text{p}$ tỉ lệ với $1/\sqrt{m}$, nên $\mathrm{H_2}$ nhanh hơn, gấp $\sqrt{28{,}0134/2{,}01588} = 3{,}73$ lần.
:::

::: answer chk:itg-numerical
1. $T = 0{,}5\bigl(\tfrac12 \times 0 + 0{,}25 + \tfrac12 \times 1\bigr) = 0{,}375$, lớn quá 0,042. $S = \tfrac{0{,}5}{3}(0 + 4 \times 0{,}25 + 1) = 0{,}3333$, đúng bằng $\tfrac13$. Quy tắc Simpson đặt một parabol qua ba điểm của đường cong, và đường cong $x^2$ chính là parabol đó.
2. Sai số tỉ lệ với $h^2$, nên để sai số nhỏ đi một trăm lần cần một bước nhỏ hơn mười lần: 0,01.
3. $T = \qty{10}{s} \times (0 + 12 + 20 + 24 + 12{,}5)\ \mathrm{m/s} = \qty{685}{m}$. $S = \tfrac{10}{3}\ \mathrm{s} \times (0 + 48 + 40 + 96 + 25)\ \mathrm{m/s} = \qty{696.7}{m}$.
:::

## Đại lượng toàn phần và phần tử

::: answer exr:itg-predict-check
(b) (A) \qty{1.333}{J}, (B) \qty{1.000}{J} và (C) \qty{0.667}{J}.
:::

::: solution exr:itg-predict-check
(a) Tại $x = 0$ cả ba bằng không, và tại $x = x_1$ cả ba bằng $F_1$. (b) Với (A), đặt $s = 1 - x/x_1$, nên $\mathrm{d}x = -x_1\,\mathrm{d}s$ và $s$ chạy từ 1 đến 0: $W_A = F_1 x_1 \int_0^1 (1 - s^2)\,\mathrm{d}s = \tfrac23 F_1 x_1 = \qty{1.333}{J}$. Với (B), $W_B = \tfrac12 F_1 x_1 = \qty{1.000}{J}$, và với (C), $W_C = F_1 x_1 \int_0^1 s^2\,\mathrm{d}s = \tfrac13 F_1 x_1 = \qty{0.667}{J}$. Lực tăng nhanh lúc đầu cần gấp đôi công của lực tăng chậm. Không lực nào cần \qty{2.0}{J} như học sinh nói. (c) $W_A + W_C = F_1 x_1 = \qty{2.0}{J}$. Đường cong (A) là đường cong (C) quay $180^\circ$ quanh tâm của hình chữ nhật có chiều cao $F_1$ và chiều rộng $x_1$: $F_A(x) = F_1 - F_C(x_1 - x)$. Vậy diện tích dưới (A) bằng diện tích trên (C), và hai diện tích đó lấp đầy hình chữ nhật.
:::

::: answer exr:itg-strips-curve
Tổng trái \qty{0.4375}{J}, tổng phải \qty{0.9375}{J}, giá trị chính xác \qty{0.6667}{J}. Trung bình của hai tổng, \qty{0.6875}{J}, lớn quá \qty{0.0208}{J}.
:::

::: solution exr:itg-strips-curve
Với $\Delta x = \qty{0.025}{m}$, các lực ở các mép trái là $F_1(0, \tfrac1{16}, \tfrac4{16}, \tfrac9{16})$, cộng lại bằng $\tfrac{14}{16}F_1 = \qty{17.5}{N}$; nhân với $\Delta x$ được \qty{0.4375}{J}. Các mép phải cho $\tfrac{30}{16}F_1 = \qty{37.5}{N}$ và \qty{0.9375}{J}. Lực tăng, nên giá trị chính xác \qty{0.6667}{J} nằm ở giữa. Trung bình của hai tổng là quy tắc hình thang của @sec:itg-numerical. Đường cong cong lên, nên mỗi dây cung nằm trên nó, và trung bình quá lớn. @eq:itg-rule-errors với $f'' = 2F_1/x_1^2 = \qty{4000}{N/m^2}$ cho sai số $(\qty{0.10}{m})(\qty{0.025}{m})^2(\qty{4000}{N/m^2})/12 = \qty{0.0208}{J}$, đúng bằng sai số tìm được, vì $f''$ không đổi.
:::

::: answer exr:itg-bat
(a) \qty{0.420}{kg}. (b) \qty{0.504}{m}, tức là $0{,}600L$. (c) \qty{0.1304}{kg\,m^2}.
:::

::: solution exr:itg-bat
(a) $M = \int_0^L \bigl(0{,}30 + 0{,}60x^2/L^2\bigr)\mathrm{d}x = 0{,}30L + 0{,}20L = 0{,}50L = \qty{0.420}{kg}$. (b) $\int_0^L x\lambda\,\mathrm{d}x = 0{,}15L^2 + 0{,}15L^2 = 0{,}30L^2 = \qty{0.21168}{kg\,m}$, nên $x_\text{cm} = 0{,}30L^2/(0{,}50L) = 0{,}600L = \qty{0.504}{m}$ tính từ đầu tay cầm. (c) $I = \int_0^L x^2\lambda\,\mathrm{d}x = 0{,}10L^3 + 0{,}12L^3 = 0{,}22L^3 = 0{,}22 \times (\qty{0.84}{m})^3\ \mathrm{kg/m} = \qty{0.1304}{kg\,m^2}$. Một thanh đồng chất có cùng khối lượng và chiều dài có $\tfrac13 ML^2 = \qty{0.0988}{kg\,m^2}$. Cây gậy có mômen lớn hơn, vì khối lượng của nó dồn về phía đầu xa.
:::

::: answer exr:itg-hemisphere
(a) $r = \sqrt{R^2 - z^2}$ và $\mathrm{d}m = \rho\pi(R^2 - z^2)\,\mathrm{d}z$. (b) $z_\text{cm} = \tfrac38 R$. (c) Hình nón, ở $\tfrac14$ chiều cao của nó.
:::

::: solution exr:itg-hemisphere
(a) Đĩa ở độ cao $z$ là một lát của quả cầu, với bán kính $r = \sqrt{R^2 - z^2}$ theo định lí Pythagoras, nên $\mathrm{d}m = \rho\pi(R^2 - z^2)\,\mathrm{d}z$, với $z$ từ 0 đến $R$. (b) $M = \rho\pi(R^3 - R^3/3) = \tfrac23\rho\pi R^3$, một nửa khối lượng của quả cầu. $\int z\,\mathrm{d}m = \rho\pi(R^4/2 - R^4/4) = \tfrac14\rho\pi R^4$. Thương là $z_\text{cm} = \tfrac38 R = 0{,}375R$. (c) Hình nón đặt trên đáy có khối tâm ở $\tfrac14 h$, thấp hơn tính theo phần chiều cao. Diện tích một lát của hình nón giảm theo $(1 - z/h)^2$, nhanh ngay từ đầu. Các lát của bán cầu gần như rộng bằng đáy trên phần đầu của chiều cao, vì $R^2 - z^2$ thay đổi chậm gần $z = 0$.
:::

::: answer exr:itg-discharge
(a) \qty{0.865}{mC}. (b) \qty{1.0}{mC}. (c) 13,5 phần trăm.
:::

::: solution exr:itg-discharge
Phần tử là $\mathrm{d}q = I\,\mathrm{d}t$. (a) $q = \int_0^{1{,}0} I_0 e^{-t/\tau}\,\mathrm{d}t = I_0\tau\bigl(1 - e^{-2}\bigr) = (\qty{1.0}{mC})(0{,}8647) = \qty{0.865}{mC}$, với $I_0\tau = (\qty{2.0e-3}{A})(\qty{0.50}{s}) = \qty{1.0e-3}{C}$. (b) Khi cận trên tăng, $e^{-T/\tau}$ tiến tới không, và tổng là $I_0\tau = \qty{1.0}{mC}$, đúng điện tích đã có trên tụ điện. (c) $e^{-2} = 0{,}135$: 13,5 phần trăm vẫn còn đó.
:::

## Các phương pháp và tích phân suy rộng

::: answer exr:itg-mean-power
(a) $\tfrac12$. (b) \qty{20}{W}. (c) $I_0/\sqrt{2} = \qty{1.41}{A}$.
:::

::: solution exr:itg-mean-power
(a) Đặt $u = \omega t$. Trên một chu kì $u$ chạy từ 0 đến $2\pi$, và bảng cho $\int_0^{2\pi}\sin^2 u\,\mathrm{d}u = \bigl[u/2 - \sin(2u)/4\bigr]_0^{2\pi} = \pi$. Giá trị trung bình trên độ rộng $2\pi$ là $\tfrac12$. (b) Công suất là $I^2 R = I_0^2 R\sin^2(\omega t)$, với giá trị trung bình $\tfrac12 I_0^2 R = \tfrac12(\qty{2.0}{A})^2(\qty{10}{\ohm}) = \qty{20}{W}$. (c) Một dòng điện không đổi $I$ cho $I^2 R$, nên $I = I_0/\sqrt{2} = \qty{1.41}{A}$, dòng điện hiệu dụng (căn quân phương).
:::

::: answer exr:itg-second-moment
Giá trị trung bình của $t^2$ là $2\tau^2$, và độ lệch chuẩn là $\tau$. Một thời gian sống từ $3\tau$ trở lên xảy ra với 5,0 phần trăm số hạt nhân, một trong 20.
:::

::: solution exr:itg-second-moment
Lấy $u = t^2$ và $\mathrm{d}v = e^{-t/\tau}\,\mathrm{d}t/\tau$, với $v = -e^{-t/\tau}$. Số hạng $uv$ bằng không ở cả hai đầu, nên tích phân là $\int_0^\infty 2t\,e^{-t/\tau}\,\mathrm{d}t = 2\tau\int_0^\infty (t/\tau)\,e^{-t/\tau}\,\mathrm{d}t = 2\tau \cdot \tau = 2\tau^2$, với thời gian sống trung bình của @ex:itg-mean-life cho tích phân cuối. Phương sai là giá trị trung bình của $t^2$ trừ bình phương của giá trị trung bình, $2\tau^2 - \tau^2 = \tau^2$, nên độ lệch chuẩn là $\tau$, lớn bằng giá trị trung bình. Phần hạt nhân sống lâu hơn $3\tau$ là $e^{-3} = 0{,}050$. Với một phân bố chuẩn, một giá trị cao hơn giá trị trung bình hai độ lệch chuẩn sẽ hiếm, ở mức 2,3 phần trăm; cái đuôi dài của hàm mũ làm cho nó trở nên thường gặp.
:::

::: answer exr:itg-moon-escape
(a) \qty{2376}{m/s}. (b) \qty{1832}{m/s}.
:::

::: solution exr:itg-moon-escape
(a) $v_\text{esc} = \sqrt{2GM/R} = \sqrt{2 \times \qty{4.9028e12}{m^3/s^2}/\qty{1.7374e6}{m}} = \sqrt{\qty{5.6438e6}{m^2/s^2}} = \qty{2376}{m/s}$, khoảng một phần năm tốc độ đối với Trái Đất. (b) Tàu thăm dò mất động năng $GMm/R = \tfrac12 m v_\text{esc}^2$ trên đường đi ra, theo @eq:itg-escape-work. Vậy $\tfrac12 v_\infty^2 = \tfrac12 v^2 - \tfrac12 v_\text{esc}^2$, và $v_\infty = \sqrt{(\qty{3000}{m/s})^2 - \qty{5.6438e6}{m^2/s^2}} = \sqrt{\qty{3.3562e6}{m^2/s^2}} = \qty{1832}{m/s}$.
:::

::: answer exr:itg-sheet
(b) $E = \sigma/(2\varepsilon_0)$. (c) \qty{5.65e4}{N/C}.
:::

::: solution exr:itg-sheet
(a) Dải tại $x$ ở cách điểm một khoảng $r = \sqrt{x^2 + d^2}$. Theo @eq:itg-line-field, trường của nó có độ lớn $\sigma\,\mathrm{d}x/(2\pi\varepsilon_0 r)$, dọc theo đường thẳng từ dải đến điểm. Thành phần dọc theo tấm triệt tiêu với thành phần của dải tại $-x$, và thành phần vuông góc với tấm bằng độ lớn nhân $d/r$: $\sigma d\,\mathrm{d}x/\bigl(2\pi\varepsilon_0(x^2 + d^2)\bigr)$. (b) Theo bảng, $\int_{-\infty}^{\infty} \mathrm{d}x/(x^2 + d^2) = \bigl[\arctan(x/d)/d\bigr]_{-\infty}^{\infty} = \pi/d$. Vậy $E = (\sigma d/(2\pi\varepsilon_0))(\pi/d) = \sigma/(2\varepsilon_0)$. Khoảng cách triệt tiêu: một điểm ở xa hơn nhìn thấy nhiều phần của tấm hơn dưới một góc cho trước, và điều này bù cho khoảng cách. (c) $E = \qty{1.0e-6}{C/m^2}/(2 \times \const{epsilon_0}) = \qty{5.65e4}{N/C}$.
:::

::: answer exr:itg-wire-potential
\qty{206.9}{V}. Điểm ở \qty{1.0}{cm} có điện thế cao hơn.
:::

::: solution exr:itg-wire-potential
$\lambda/(2\pi\varepsilon_0) = \qty{5.0e-9}{C/m}/(2\pi \times \const{epsilon_0}) = \qty{89.876}{V}$, và $\ln(10/1{,}0) = 2{,}3026$, nên $V(\qty{1.0}{cm}) - V(\qty{10}{cm}) = \qty{206.9}{V}$. Hiệu này dương: trường của một sợi dây tích điện dương hướng ra xa nó, và điện thế giảm dọc theo trường. Đáp số phụ thuộc vào tỉ số của các khoảng cách chứ không phụ thuộc vào sợi dây kéo dài bao xa.
:::

## Hàm Gauss và máy tính

::: answer exr:itg-resistors
18,2 phần trăm nằm bên ngoài. Độ lệch chuẩn phải bằng \qty{0.67}{\ohm} hoặc nhỏ hơn.
:::

::: solution exr:itg-resistors
Khoảng ghi trên hộp là $\qty{100}{\ohm} \pm \qty{2.0}{\ohm}$, tức là $\pm k\sigma$ với $k = 2{,}0/1{,}5 = 1{,}333$. Theo @eq:itg-erf, phần nằm bên trong là $\operatorname{erf}(1{,}333/\sqrt{2}) = \operatorname{erf}(0{,}9428) = 0{,}8176$, nên $0{,}1824$, tức 18,2 phần trăm, nằm bên ngoài. Để 99,73 phần trăm nằm bên trong, \qty{2.0}{\ohm} phải bằng ba độ lệch chuẩn: $\sigma = \qty{0.67}{\ohm}$.
:::

::: answer exr:itg-helium
\qty{1116.4}{m/s}, gấp 2,646 lần tốc độ của nitơ.
:::

::: solution exr:itg-helium
$m = 4{,}002602 \times \const{m_u} = \qty{6.64648e-27}{kg}$, và $v_\text{p} = \sqrt{2 \times \const{k_B} \times \qty{300}{K}/\qty{6.64648e-27}{kg}} = \qty{1116.4}{m/s}$. Tốc độ tỉ lệ với $1/\sqrt{m}$, nên tỉ số là $\sqrt{28{,}0134/4{,}002602} = 2{,}6455$, và $2{,}6455 \times \qty{422.0}{m/s} = \qty{1116.4}{m/s}$.
:::

::: answer exr:itg-air-half
\qty{5.50}{km}.
:::

::: solution exr:itg-air-half
Một nửa áp suất ở mực nước biển là $\const{atm}/2 = \qty{50662.5}{Pa}$. Giữa hai hàng, $z = \qty{5}{km} + \qty{1}{km} \times (54048{,}3 - 50662{,}5)/(54048{,}3 - 47217{,}6) = \qty{5}{km} + \qty{1}{km} \times 0{,}4957 = \qty{5.50}{km}$. @fig:itg-air-column b cho một nửa khối lượng nằm dưới \qty{5.5}{km} từ tích phân của khối lượng riêng, nên hai cách khớp nhau. Ở đây áp suất giảm khoảng 13 phần trăm mỗi kilômét, nên đường thẳng giữa hai hàng là một chỉ dẫn tốt.
:::

::: answer exr:itg-pendulum
(b) $K = 1{,}84124$ với 2 dải và $1{,}85378$ với 4 dải. (c) Chu kì dài hơn 18,0 phần trăm.
:::

::: hint exr:itg-pendulum
Với (a), cho $k$ tiến tới không. Với (b), hàm dưới dấu tích phân tại $\varphi = 0$, $\pi/8$, $\pi/4$, $3\pi/8$ và $\pi/2$ bằng 1; 1,03875; 1,15470; 1,32080 và 1,41421; sai số của quy tắc Simpson giảm 16 lần khi bước giảm một nửa. Với (c), so sánh $K$ với giá trị của nó cho một dao động nhỏ.
:::

::: solution exr:itg-pendulum
(a) Với một biên độ nhỏ, $k = \sin(\theta_0/2) \to 0$, hàm dưới dấu tích phân tiến tới 1, $K \to \pi/2$ và $T \to 4\sqrt{L/g}\,\pi/2 = 2\pi\sqrt{L/g}$, đúng chu kì của vật lí phổ thông. (b) Với $k^2 = \sin^2 45^\circ = \tfrac12$, hàm dưới dấu tích phân là $1/\sqrt{1 - \tfrac12\sin^2\varphi}$. Với 2 dải, $h = \pi/4$ và các giá trị 1; 1,1547005 và 1,4142136, nên $K \approx (\pi/12)(1 + 4{,}6188022 + 1{,}4142136) = 1{,}8412392$. Với 4 dải, $h = \pi/8$, và $K \approx (\pi/24)(1 + 4{,}1550135 + 2{,}3094011 + 5{,}2832124 + 1{,}4142136) = 1{,}8537806$. Sai số của quy tắc Simpson giảm 16 lần khi bước giảm một nửa, nên sai số của kết quả thứ hai vào khoảng $(1{,}8537806 - 1{,}8412392)/15 = 0{,}0008$; $K$ nằm gần 1,854, và một chương trình cho 1,8540747, nên sai số thực là $-0{,}0003$. Ước lượng hơi bi quan, vì 2 dải là quá ít để các luỹ thừa của $h$ đúng. (c) $T/T_0 = K/(\pi/2) = 1{,}8540747/1{,}5707963 = 1{,}1803$: chu kì dài hơn 18,0 phần trăm so với một dao động nhỏ. Con lắc chuyển động chậm gần đỉnh của một dao động lớn, nơi hàm dưới dấu tích phân lớn nhất.
:::
