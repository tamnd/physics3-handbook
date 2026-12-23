---
title: Lời giải
source: content/F3-mathematical-methods-for-physics-i/03-integrals/solutions.md
source_hash: "6f709c30"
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
1. Các tốc độ ở các mép trái là 0; 2; 4; 6 và \qty{8}{m/s}, nên tổng là $(\qty{20}{m/s})(\qty{1.0}{s}) = \qty{20}{m}$. Chính xác, $\int_0^5 2t\,\mathrm{d}t = \qty{25}{m}$. Tốc độ tăng, nên lấy mép trái thì kết quả quá nhỏ.
2. $\int_0^\pi \sin x\,\mathrm{d}x = \bigl[-\cos x\bigr]_0^\pi = 2$, và $\int_0^{2\pi} \sin x\,\mathrm{d}x = 0$. Từ $\pi$ đến $2\pi$, hàm sin âm, và diện tích có dấu, $-2$, triệt tiêu nửa đầu.
3. $W = \bigl[3{,}0x + \tfrac43 x^3\bigr]_0^{1{,}5} = 4{,}5 + 4{,}5 = \qty{9.0}{J}$, và lực trung bình là $\qty{9.0}{J}/\qty{1.5}{m} = \qty{6.0}{N}$.
:::

::: answer chk:itg-elements
1. $I = \int_0^L x^2 (M/L)\,\mathrm{d}x = \tfrac13 ML^2$, gấp bốn lần giá trị đối với điểm giữa. Tính trung bình, khối lượng nằm xa trục hơn.
2. $M = \int_0^1 2{,}0x\,\mathrm{d}x = \qty{1.0}{kg}$ và $\int_0^1 2{,}0x^2\,\mathrm{d}x = \qty{0.667}{kg\,m}$, nên $x_\text{cm} = \qty{0.667}{m}$ tính từ đầu nhẹ.
3. Khối tâm cách đỉnh $\tfrac34 h$, nên cao hơn đáy $\tfrac14 h = \qty{3.0}{cm}$.
:::

::: answer chk:itg-techniques
1. Với $u = x^2$, tích phân là $\tfrac12\int_0^1 e^{-u}\,\mathrm{d}u = \tfrac12(1 - e^{-1}) = 0{,}3161$.
2. Lấy $u = x$, trở thành 1 khi lấy đạo hàm, và $\mathrm{d}v = \sin x\,\mathrm{d}x$, với $v = -\cos x$. Khi đó $\int_0^\pi x\sin x\,\mathrm{d}x = \bigl[-x\cos x\bigr]_0^\pi + \int_0^\pi \cos x\,\mathrm{d}x = \pi + 0 = \pi$. Cách chọn kia, $u = \sin x$, làm tích phân mới có $x^2/2$, khó hơn.
3. $\frac{\mathrm{d}}{\mathrm{d}x}(x\ln x - x) = \ln x + x \cdot \frac1x - 1 = \ln x$.
:::

::: answer chk:itg-improper
1. $\int_0^\infty e^{-t/\tau}\,\mathrm{d}t = \tau$. Hàm dưới dấu tích phân là phần hạt nhân vẫn còn ở thời điểm $t$. Mỗi hạt nhân đóng góp thời gian sống của mình vào tích phân, nên tích phân là tổng các thời gian sống chia cho $N_0$: thời gian sống trung bình, $\tau$, như trong @ex:itg-mean-life.
2. $\int_1^\infty x^{-3}\,\mathrm{d}x = 1/(3 - 1) = \tfrac12$. Tích phân thứ hai phân kì, vì $p = 0{,}9 \le 1$.
3. $W = GMm\bigl(1/R - 1/(2R)\bigr) = GMm/(2R) = \qty{3.128e7}{J}$, một nửa công để thoát ra.
:::

::: answer chk:itg-gaussian
1. Với $a = \tfrac12$ trong @eq:itg-gauss-a, $\sqrt{2\pi} = 2{,}5066$. Với $a = 4$, tích phân trên cả trục là $\sqrt{\pi}/2$, và một nửa là $\sqrt{\pi}/4 = 0{,}4431$.
2. Số đọc cao hơn giá trị trung bình quá một độ lệch chuẩn nằm ở một trong hai đuôi ngoài $1\sigma$: $(1 - 0{,}6827)/2 = 0{,}1587$, tức khoảng 16 phần trăm.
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
(a) $M = \int_0^L \bigl(0{,}30 + 0{,}60x^2/L^2\bigr)\mathrm{d}x = 0{,}30L + 0{,}20L = 0{,}50L = \qty{0.420}{kg}$. (b) $\int_0^L x\lambda\,\mathrm{d}x = 0{,}15L^2 + 0{,}15L^2 = 0{,}30L^2 = \qty{0.21168}{kg\,m}$, nên $x_\text{cm} = 0{,}30L^2/(0{,}50L) = 0{,}600L = \qty{0.504}{m}$ tính từ đầu tay cầm. (c) $I = \int_0^L x^2\lambda\,\mathrm{d}x = 0{,}10L^3 + 0{,}12L^3 = 0{,}22L^3 = 0{,}22 \times (\qty{0.84}{m})^3\ \mathrm{kg/m} = \qty{0.1304}{kg\,m^2}$. Một thanh đồng chất có cùng khối lượng và chiều dài có $\tfrac13 ML^2 = \qty{0.0988}{kg\,m^2}$. Cây gậy có mômen lớn hơn, vì khối lượng dồn về phía đầu xa.
:::

::: answer exr:itg-hemisphere
(a) $r = \sqrt{R^2 - z^2}$ và $\mathrm{d}m = \rho\pi(R^2 - z^2)\,\mathrm{d}z$. (b) $z_\text{cm} = \tfrac38 R$. (c) Hình nón, ở $\tfrac14$ chiều cao.
:::

::: solution exr:itg-hemisphere
(a) Đĩa ở độ cao $z$ là một lát của quả cầu, với bán kính $r = \sqrt{R^2 - z^2}$ theo định lí Pythagoras, nên $\mathrm{d}m = \rho\pi(R^2 - z^2)\,\mathrm{d}z$, với $z$ từ 0 đến $R$. (b) $M = \rho\pi(R^3 - R^3/3) = \tfrac23\rho\pi R^3$, một nửa khối lượng của quả cầu. $\int z\,\mathrm{d}m = \rho\pi(R^4/2 - R^4/4) = \tfrac14\rho\pi R^4$. Thương là $z_\text{cm} = \tfrac38 R = 0{,}375R$. (c) Hình nón đặt trên đáy có khối tâm ở $\tfrac14 h$, thấp hơn nếu tính theo tỉ lệ với chiều cao. Diện tích một lát của hình nón giảm theo $(1 - z/h)^2$, nhanh ngay từ đầu. Các lát của bán cầu gần như rộng bằng đáy trên phần đầu của chiều cao, vì $R^2 - z^2$ thay đổi chậm gần $z = 0$.
:::

::: answer exr:itg-discharge
(a) \qty{0.865}{mC}. (b) \qty{1.0}{mC}. (c) 13,5 phần trăm.
:::

::: solution exr:itg-discharge
Phần tử là $\mathrm{d}q = I\,\mathrm{d}t$. (a) $q = \int_0^{1{,}0} I_0 e^{-t/\tau}\,\mathrm{d}t = I_0\tau\bigl(1 - e^{-2}\bigr) = (\qty{1.0}{mC})(0{,}8647) = \qty{0.865}{mC}$, với $I_0\tau = (\qty{2.0e-3}{A})(\qty{0.50}{s}) = \qty{1.0e-3}{C}$. (b) Khi cận trên tăng, $e^{-T/\tau}$ tiến tới không, và tổng là $I_0\tau = \qty{1.0}{mC}$, đúng điện tích đã có trên tụ điện. (c) $e^{-2} = 0{,}135$: còn lại 13,5 phần trăm.
:::

## Các phương pháp và tích phân suy rộng

::: answer exr:itg-mean-power
(a) $\tfrac12$. (b) \qty{20}{W}. (c) $I_0/\sqrt{2} = \qty{1.41}{A}$.
:::

::: solution exr:itg-mean-power
(a) Đặt $u = \omega t$. Trên một chu kì $u$ chạy từ 0 đến $2\pi$, và bảng cho $\int_0^{2\pi}\sin^2 u\,\mathrm{d}u = \bigl[u/2 - \sin(2u)/4\bigr]_0^{2\pi} = \pi$. Giá trị trung bình trên độ rộng $2\pi$ là $\tfrac12$. (b) Công suất là $I^2 R = I_0^2 R\sin^2(\omega t)$, với giá trị trung bình $\tfrac12 I_0^2 R = \tfrac12(\qty{2.0}{A})^2(\qty{10}{\ohm}) = \qty{20}{W}$. (c) Với dòng điện không đổi $I$, công suất là $I^2 R$, nên $I = I_0/\sqrt{2} = \qty{1.41}{A}$, dòng điện hiệu dụng (căn quân phương).
:::

::: answer exr:itg-second-moment
Giá trị trung bình của $t^2$ là $2\tau^2$, và độ lệch chuẩn là $\tau$. Có 5,0 phần trăm số hạt nhân, tức một trong 20, sống từ $3\tau$ trở lên.
:::

::: solution exr:itg-second-moment
Lấy $u = t^2$ và $\mathrm{d}v = e^{-t/\tau}\,\mathrm{d}t/\tau$, với $v = -e^{-t/\tau}$. Số hạng $uv$ bằng không ở cả hai đầu, nên tích phân là $\int_0^\infty 2t\,e^{-t/\tau}\,\mathrm{d}t = 2\tau\int_0^\infty (t/\tau)\,e^{-t/\tau}\,\mathrm{d}t = 2\tau \cdot \tau = 2\tau^2$, trong đó tích phân cuối là thời gian sống trung bình của @ex:itg-mean-life. Phương sai là giá trị trung bình của $t^2$ trừ bình phương của giá trị trung bình, $2\tau^2 - \tau^2 = \tau^2$, nên độ lệch chuẩn là $\tau$, lớn bằng giá trị trung bình. Phần hạt nhân sống lâu hơn $3\tau$ là $e^{-3} = 0{,}050$. Với một phân bố chuẩn, một giá trị cao hơn giá trị trung bình hai độ lệch chuẩn khá hiếm, chỉ 2,3 phần trăm; ở đây nó không hiếm, vì phân bố mũ có đuôi dài.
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
(a) Dải tại $x$ ở cách điểm một khoảng $r = \sqrt{x^2 + d^2}$. Theo @eq:itg-line-field, trường của nó có độ lớn $\sigma\,\mathrm{d}x/(2\pi\varepsilon_0 r)$, dọc theo đường thẳng từ dải đến điểm. Thành phần dọc theo tấm triệt tiêu với thành phần của dải tại $-x$, và thành phần vuông góc với tấm bằng độ lớn nhân $d/r$: $\sigma d\,\mathrm{d}x/\bigl(2\pi\varepsilon_0(x^2 + d^2)\bigr)$. (b) Theo bảng, $\int_{-\infty}^{\infty} \mathrm{d}x/(x^2 + d^2) = \bigl[\arctan(x/d)/d\bigr]_{-\infty}^{\infty} = \pi/d$. Vậy $E = (\sigma d/(2\pi\varepsilon_0))(\pi/d) = \sigma/(2\varepsilon_0)$. Khoảng cách triệt tiêu: với cùng một góc nhìn, điểm ở xa hơn nhìn thấy một phần lớn hơn của tấm, và điều này bù cho khoảng cách. (c) $E = \qty{1.0e-6}{C/m^2}/(2 \times \const{epsilon_0}) = \qty{5.65e4}{N/C}$.
:::

::: answer exr:itg-wire-potential
\qty{206.9}{V}. Điểm ở \qty{1.0}{cm} có điện thế cao hơn.
:::

::: solution exr:itg-wire-potential
$\lambda/(2\pi\varepsilon_0) = \qty{5.0e-9}{C/m}/(2\pi \times \const{epsilon_0}) = \qty{89.876}{V}$, và $\ln(10/1{,}0) = 2{,}3026$, nên $V(\qty{1.0}{cm}) - V(\qty{10}{cm}) = \qty{206.9}{V}$. Hiệu này dương: điện trường của một sợi dây tích điện dương hướng ra xa dây, và điện thế giảm dọc theo chiều của trường. Đáp số chỉ phụ thuộc vào tỉ số của các khoảng cách, không phụ thuộc vào chiều dài của sợi dây.
:::

::: answer exr:itg-rod-gravity
(a) $F = GmM/\bigl(d(d + L)\bigr)$. (c) $GmM/(2d^2)$ so với $GmM/(2{,}25d^2)$: thanh hút mạnh hơn 12,5 phần trăm.
:::

::: solution exr:itg-rod-gravity
(a) Phần tử có khối lượng $(M/L)\,\mathrm{d}x$ ở khoảng cách $x$, và hút vật về phía nó, dọc theo trục, với lực $Gm(M/L)\,\mathrm{d}x/x^2$. Mọi phần tử đều hút về cùng một phía, nên các lực hút cộng lại: $F = (GmM/L)\int_d^{d+L} \mathrm{d}x/x^2 = (GmM/L)\bigl(1/d - 1/(d + L)\bigr) = GmM/\bigl(d(d + L)\bigr)$. (b) Khi $d$ lớn hơn nhiều so với $L$, $d + L$ gần bằng $d$, và $F$ tiến tới $GmM/d^2$, lực hút của một chất điểm. (c) Với $L = d$, $F = GmM/(2d^2) = 0{,}500\,GmM/d^2$. Một chất điểm ở giữa thanh, cách $1{,}5d$, hút với lực $GmM/(2{,}25d^2) = 0{,}444\,GmM/d^2$. Thanh hút mạnh gấp $2{,}25/2 = 1{,}125$ lần. Đồ thị $1/x^2$ cong lên, nên so với một chất điểm ở giữa, phần tăng thêm của nửa gần lớn hơn phần hụt đi của nửa xa.
:::

::: answer exr:itg-gas-work
(a) $W = p_1 V_1 \ln 2 = \qty{70.2}{J}$.
:::

::: solution exr:itg-gas-work
(a) Với $p = p_1 V_1/V$, $W = p_1 V_1\int_{V_1}^{2V_1} \mathrm{d}V/V = p_1 V_1 \ln 2$. Ở đây $p_1 V_1 = \const{atm} \times \qty{1.00e-3}{m^3} = \qty{101.325}{J}$, nên $W = \qty{101.325}{J} \times 0{,}6931 = \qty{70.2}{J}$. (b) Áp suất giảm khi chất khí giãn nở, tới $p_1/2$ ở cuối. Tích $p_1(V_2 - V_1) = \qty{101.3}{J}$ dùng áp suất ban đầu trên toàn bộ quá trình giãn nở, như thể áp suất không thay đổi.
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

::: answer exr:itg-mean-deviation
(b) $\sigma\sqrt{2/\pi} = 0{,}798\sigma$. (c) $\sigma = \qty{0.050}{s}$.
:::

::: solution exr:itg-mean-deviation
(a) $p(x)$ như nhau ở $\mu + y$ và ở $\mu - y$, và $\lvert x - \mu \rvert$ cũng vậy, nên giá trị trung bình là $2\int_\mu^\infty (x - \mu)\,p(x)\,\mathrm{d}x$. (b) Với $u = (x - \mu)^2$, $\mathrm{d}u = 2(x - \mu)\,\mathrm{d}x$, và $u$ chạy từ 0 đến vô cùng. Giá trị trung bình trở thành $\frac{1}{\sigma\sqrt{2\pi}}\int_0^\infty e^{-u/(2\sigma^2)}\,\mathrm{d}u = \frac{2\sigma^2}{\sigma\sqrt{2\pi}} = \sigma\sqrt{2/\pi}$. (c) $\sigma = \qty{0.040}{s}/0{,}798 = \qty{0.050}{s}$. Khoảng cách trung bình nhỏ hơn $\sigma$. Độ lệch chuẩn được tính từ bình phương của các khoảng cách, nên các số đọc ở xa có trọng số lớn hơn.
:::

::: answer exr:itg-rope
0,135 phần trăm, khoảng 1 trên 740.
:::

::: solution exr:itg-rope
Một sợi dây đứt nếu tải làm đứt dây nhỏ hơn \qty{9.6}{kN}, tức là $(12{,}0 - 9{,}6)/0{,}80 = 3{,}0$ độ lệch chuẩn dưới giá trị trung bình. Diện tích ngoài $\pm 3\sigma$ là $1 - \operatorname{erf}(3/\sqrt{2}) = 1 - 0{,}99730 = 0{,}00270$, chia đều cho hai đuôi. Chỉ các dây ở đuôi thấp bị đứt, nên tỉ lệ là $0{,}00135$, khoảng 1 trên 740. Các dây ở đuôi cao bền hơn mức trung bình, và cú rơi không làm chúng đứt.
:::

::: answer exr:itg-air-half
\qty{5.50}{km}.
:::

::: solution exr:itg-air-half
Một nửa áp suất ở mực nước biển là $\const{atm}/2 = \qty{50662.5}{Pa}$. Giữa hai hàng, $z = \qty{5}{km} + \qty{1}{km} \times (54048{,}3 - 50662{,}5)/(54048{,}3 - 47217{,}6) = \qty{5}{km} + \qty{1}{km} \times 0{,}4957 = \qty{5.50}{km}$. Theo @fig:itg-air-column b, lập từ tích phân của khối lượng riêng, một nửa khối lượng nằm dưới \qty{5.5}{km}, nên hai cách khớp nhau. Ở đây áp suất giảm khoảng 13 phần trăm mỗi kilômét, nên dùng đường thẳng giữa hai hàng là đủ tốt.
:::

::: answer exr:itg-pendulum
(b) $K = 1{,}84124$ với 2 dải và $1{,}85378$ với 4 dải. (c) Chu kì dài hơn 18,0 phần trăm.
:::

::: hint exr:itg-pendulum
Với (a), cho $k$ tiến tới không. Với (b), hàm dưới dấu tích phân tại $\varphi = 0$, $\pi/8$, $\pi/4$, $3\pi/8$ và $\pi/2$ bằng 1; 1,03875; 1,15470; 1,32080 và 1,41421; sai số của quy tắc Simpson giảm 16 lần khi bước giảm một nửa. Với (c), so sánh $K$ với giá trị khi dao động hẹp.
:::

::: solution exr:itg-pendulum
(a) Với một biên độ nhỏ, $k = \sin(\theta_0/2) \to 0$, hàm dưới dấu tích phân tiến tới 1, $K \to \pi/2$ và $T \to 4\sqrt{L/g}\,\pi/2 = 2\pi\sqrt{L/g}$, đúng chu kì của vật lí phổ thông. (b) Với $k^2 = \sin^2 45^\circ = \tfrac12$, hàm dưới dấu tích phân là $1/\sqrt{1 - \tfrac12\sin^2\varphi}$. Với 2 dải, $h = \pi/4$ và các giá trị 1; 1,1547005 và 1,4142136, nên $K \approx (\pi/12)(1 + 4{,}6188022 + 1{,}4142136) = 1{,}8412392$. Với 4 dải, $h = \pi/8$, và $K \approx (\pi/24)(1 + 4{,}1550135 + 2{,}3094011 + 5{,}2832124 + 1{,}4142136) = 1{,}8537806$. Sai số của quy tắc Simpson giảm 16 lần khi bước giảm một nửa, nên sai số của kết quả thứ hai vào khoảng $(1{,}8537806 - 1{,}8412392)/15 = 0{,}0008$; $K$ nằm gần 1,854, và một chương trình cho 1,8540747, nên sai số thực là $-0{,}0003$. Ước lượng này hơi quá tay, vì với 2 dải, sai số chưa giảm đúng theo lũy thừa của $h$. (c) $T/T_0 = K/(\pi/2) = 1{,}8540747/1{,}5707963 = 1{,}1803$: chu kì dài hơn 18,0 phần trăm so với dao động hẹp. Khi dao động rộng, con lắc chuyển động chậm ở gần biên, nơi hàm dưới dấu tích phân lớn nhất.
:::

## Các bài toán có số liệu và nhiều bước hơn

::: answer exr:itg-braking
(a) \qty{17.55}{m}. (b) \qty{17.57}{m}. (c) \qty{16.0}{m}.
:::

::: solution exr:itg-braking
Quãng đường là $\int v\,\mathrm{d}t$, với bước $h = \qty{0.5}{s}$ và 8 dải. (a) Theo @eq:itg-trapezoid, $(\qty{0.5}{s})(4{,}0 + 7{,}3 + 6{,}5 + 5{,}6 + 4{,}6 + 3{,}5 + 2{,}4 + 1{,}2 + 0)\ \mathrm{m/s} = (\qty{0.5}{s})(\qty{35.1}{m/s}) = \qty{17.55}{m}$. (b) Theo @eq:itg-simpson, $(\qty{0.5}{s}/3)\bigl(8{,}0 + 4 \times 17{,}6 + 2 \times 13{,}5 + 0\bigr)\ \mathrm{m/s} = \qty{17.57}{m}$, trong đó 17,6 là tổng các số đọc thứ lẻ và 13,5 là tổng các số đọc thứ chẵn ở bên trong. Hai quy tắc khớp nhau tới \qty{0.02}{m}, nên bước đủ ngắn. (c) Khi giảm tốc đều, tốc độ trung bình là \qty{4.0}{m/s} trong \qty{4.0}{s}, nên quãng đường là \qty{16.0}{m}. Mọi số đọc giữa số đọc đầu và số đọc cuối đều nằm trên đường thẳng của @fig:itg-exr-braking, chẳng hạn \qty{7.3}{m/s} so với \qty{7.0}{m/s} sau \qty{0.5}{s}. Người đi xe đạp lúc đầu phanh nhẹ, về cuối phanh mạnh hơn, và phần diện tích thêm chính là \qty{1.6}{m} đi thêm.
:::

::: answer exr:itg-lab-heat
(a) 78,9 phần trăm. (b) \qty{0.038}{K}. (c) \qty{0.76}{K}, đủ để cảm thấy.
:::

::: solution exr:itg-lab-heat
(a) $W_\text{out}/W_\text{in} = \qty{1.3597}{J}/\qty{1.7226}{J} = 0{,}789$. (b) $\Delta T = \qty{0.3630}{J}/\bigl((\qty{0.0050}{kg})(\qty{1900}{J/(kg K)})\bigr) = \qty{0.3630}{J}/(\qty{9.5}{J/K}) = \qty{0.038}{K}$. (c) Sau hai mươi chu trình, dây ấm lên $20 \times \qty{0.0382}{K} = \qty{0.76}{K}$, trên mức \qty{0.5}{K} mà bạn cảm thấy được, nếu các chu trình đủ nhanh để ít nhiệt thoát ra.
:::

::: answer exr:itg-lab-uncertainty
(a) Số đọc ở tải lớn nhất. (b) \qty{0.0091}{J}. (c) \qty{0.016}{J}: không cải thiện.
:::

::: solution exr:itg-lab-uncertainty
(a) Số đọc ở tải lớn nhất có trọng số $F_8 - h/2 = \qty{14.715}{N}$, các số đọc khác chỉ có \qty{1.962}{N} hoặc nhỏ hơn. Lí do là số đọc này xác định cả hình chữ nhật $F_8 x_8$, mà ta lấy trừ đi diện tích đến trục lực. (b) $\sigma_W = (\qty{0.001}{m})\sqrt{(14{,}715 \times 0{,}5)^2 + 7 \times 1{,}962^2 + 0{,}981^2}\ \mathrm{N} = (\qty{0.001}{m})\sqrt{54{,}13 + 26{,}95 + 0{,}96}\ \mathrm{N} = \qty{0.0091}{J}$. (c) Với $h = \qty{0.981}{N}$, trọng số ở tải lớn nhất là $15{,}696 - 0{,}4905 = \qty{15.2055}{N}$, 15 trọng số bên trong là \qty{0.981}{N}, và $\sigma_W = (\qty{0.001}{m})\sqrt{231{,}21 + 15 \times 0{,}962 + 0{,}24}\ \mathrm{N} = \qty{0.016}{J}$, như trước. Đọc chính xác hơn ở tải lớn nhất thì có ích. Các bước nhỏ hơn chỉ làm giảm sai số của quy tắc, mà theo @sec:itg-rubber-band-lab, sai số này vốn đã nhỏ hơn sai số của các số đọc.
:::

::: answer exr:itg-richardson
(a) $T_2 = 1{,}57080$ và $T_4 = 1{,}89612$, với các sai số $-0{,}42920$ và $-0{,}10388$, tỉ số 4,13. (b) $(4T_4 - T_2)/3 = 2{,}00456$.
:::

::: solution exr:itg-richardson
(a) Với $h = \pi/2$, $T_2 = (\pi/2)(0 + 1 + 0) = 1{,}57080$. Với $h = \pi/4$, $T_4 = (\pi/4)(0{,}70711 + 1 + 0{,}70711) = 1{,}89612$. Các sai số là $-0{,}42920$ và $-0{,}10388$, và tỉ số của chúng là 4,13, gần với 4: chia đôi bước thì sai số giảm khoảng 4 lần. (b) Nếu $T_2 \approx I + 4Ch^2$ và $T_4 \approx I + Ch^2$, thì $4T_4 - T_2 \approx 3I$, nên $I \approx (4T_4 - T_2)/3 = (7{,}58448 - 1{,}57080)/3 = 2{,}00456$. Sai số, 0,0046, nhỏ hơn 23 lần sai số của $T_4$, từ cùng năm giá trị của hàm. (c) Với bước $h$ của $T_4$, $T_4 = h(\tfrac12 f_0 + f_1 + f_2 + f_3 + \tfrac12 f_4)$ và $T_2 = 2h(\tfrac12 f_0 + f_2 + \tfrac12 f_4)$. Khi đó $4T_4 - T_2 = h(f_0 + 4f_1 + 2f_2 + 4f_3 + f_4)$, và chia cho 3 ta được @eq:itg-simpson với 4 dải.
:::

::: answer exr:itg-monte-carlo
(a) $4\sqrt{p(1 - p)/N} = 1{,}642/\sqrt{N}$, với $p = \pi/4$. (b) $2{,}7 \times 10^6$ điểm. (c) 13 dải.
:::

::: hint exr:itg-monte-carlo
Mỗi điểm rơi vào trong với xác suất $p = \pi/4$, độc lập với các điểm khác. Khi đó số điểm nằm trong có giá trị trung bình $Np$ và phương sai $Np(1 - p)$. Với (c), giải $1/(6n^2) = 0{,}001$ để tìm $n$, và làm tròn lên.
:::

::: solution exr:itg-monte-carlo
(a) Ước lượng là $4K/N$, trong đó $K$ là số điểm nằm trong. Độ lệch chuẩn của nó là $(4/N)\sqrt{Np(1 - p)} = 4\sqrt{p(1 - p)/N}$. Với $p = 0{,}785398$, $p(1 - p) = 0{,}168548$, và độ lệch chuẩn là $1{,}642/\sqrt{N}$. Với $N = 1000$ nó là 0,052. (b) $N = (1{,}642/0{,}001)^2 = 2{,}7 \times 10^6$. (c) $n^2 \ge 1/0{,}006 = 166{,}7$, nên $n \ge 12{,}9$, và 13 dải, với 14 giá trị của hàm, cho sai số $1/(6 \times 169) = 0{,}00099$. Để đạt cùng độ chính xác, việc lấy mẫu cần số giá trị của hàm nhiều gấp khoảng 200000 lần. Với một biến, dùng lưới tốt hơn hẳn. Lấy mẫu chỉ có lợi khi có nhiều biến: sai số vẫn giảm theo $1/\sqrt{N}$, còn lưới cần $n$ điểm dọc theo mỗi biến.
:::
