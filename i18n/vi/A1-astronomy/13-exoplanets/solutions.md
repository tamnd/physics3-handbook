---
title: Lời giải
source: content/A1-astronomy/13-exoplanets/solutions.md
source_hash: a5cf1d72
translator: agent:m1ch08
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:exo-ready
1. $P^2 = a^3/M = 1/2$, nên $P = 0.707$ năm.
2. $v = c\, \Delta\lambda/\lambda = \qty{2.998e8}{m/s} \times 0.0010/656.28 = \qty{457}{m/s}$, rời xa ta.
3. Các khoảng cách tỉ lệ nghịch với các khối lượng, nên ngôi sao nặng hơn cách khối tâm $\qty{9}{au} \times 1/3 = \qty{3}{au}$.
4. $L/L_\odot = (0.5)^2 \times (4000/5772)^4 = 0.25 \times 0.231 = 0.0577$.
5. $\qty{1361}{W/m^2}/1.52^2 = \qty{589}{W/m^2}$.
:::

::: answer chk:exo-wobble
1. $K$ tăng theo khối lượng của hành tinh, nên $10 \times \qty{0.089}{m/s} = \qty{0.89}{m/s}$.
2. $K$ tỉ lệ với $P^{-1/3}$, nên hành tinh có chu kì 4 ngày làm ngôi sao dao động nhanh hơn $100^{1/3} = 4.64$ lần.
3. $m = 2\,M_\mathrm{J}/\sin \qty{30}{°} = 4\,M_\mathrm{J}$.
4. Vạch phổ không được đo trong một điểm ảnh. Hình dạng của nó trải trên nhiều điểm ảnh, nên tâm của nó có thể tìm được tới một phần nhỏ của điểm ảnh. Rồi độ dịch của hàng nghìn vạch được lấy trung bình, và máy quang phổ được giữ trong chân không ở nhiệt độ ổn định để nó không bị trôi.
:::

::: answer chk:exo-transits
1. $\delta = (2 \times \qty{6.371e6}{m}/(0.5 \times \qty{6.957e8}{m}))^2 = 0.0366^2 = 0.00134$, tức 0,13 phần trăm.
2. $p = \qty{6.957e8}{m}/(0.09 \times \qty{1.496e11}{m}) = 0.052$, khoảng 1 trên 19. Với một hành tinh nhỏ, $T_{14} \approx P R_\star/(\pi a) = 240\,\mathrm{h} \times 0.052/\pi = 3.9$ giờ.
3. Rìa của ngôi sao tối hơn phần giữa. Lần sụt có đáy tròn, và ở giữa nó sâu hơn $k^2$. Một phép khớp bỏ qua điều này sẽ cho một hành tinh quá lớn.
4. Độ sâu cho $k = R_\mathrm{p}/R_\star = 0.10$, nên bạn cần bán kính của ngôi sao, chẳng hạn từ khoảng cách và độ trưng của nó. Bạn cũng cần khối lượng của hành tinh, từ vận tốc xuyên tâm.
:::

## Bài tập

::: answer exr:exo-read-curve
(a) $P = \qty{12.6}{d}$, $K = \qty{38}{m/s}$. (b) $134\,M_\oplus$, tức $0.42\,M_\mathrm{J}$. (c) $\qty{0.104}{au}$.
:::

::: solution exr:exo-read-curve
(a) Đường cong lặp lại sau 12,6 ngày và dao động $\qty{38}{m/s}$ về mỗi phía. (b) $M = 0.95 \times \qty{1.989e30}{kg} = \qty{1.89e30}{kg}$ và $P = \qty{1.089e6}{s}$. Theo @eq:exo-min-mass, $m \sin i = \qty{38}{m/s} \times (\qty{1.089e6}{s}/(2\pi \times \qty{6.674e-11}{N.m^2/kg^2}))^{1/3} \times (\qty{1.89e30}{kg})^{2/3} = \qty{7.98e26}{kg}$. Tức là $134\,M_\oplus$, hay $0.42\,M_\mathrm{J}$. (c) $P = \qty{0.0345}{yr}$, nên $a^3 = 0.95 \times 0.0345^2$ và $a = \qty{0.104}{au}$.
:::

::: answer exr:exo-saturn
(a) $\qty{2.75}{m/s}$. (b) Khoảng $\qty{15.2}{m/s}$. (c) 19,85 năm. (d) Ít nhất một vòng quỹ đạo của Sao Thổ, khoảng 30 năm, và tốt hơn là 60 năm.
:::

::: solution exr:exo-saturn
(a) Theo @eq:exo-barycentre, $a_\star = (5.683 \times 10^{26}/1.990 \times 10^{30}) \times 9.537 \times \qty{1.496e11}{m} = \qty{4.07e8}{m}$. Với $P = 29.46 \times \qty{3.156e7}{s} = \qty{9.30e8}{s}$, $K = 2\pi a_\star/P = \qty{2.75}{m/s}$. (b) Khi cả hai cùng kéo Mặt Trời về một phía, $12.5 + 2.75 = \qty{15.2}{m/s}$. (c) $1/P_\mathrm{syn} = 1/11.86 - 1/29.46$, nên $P_\mathrm{syn} = 19.85$ năm. (d) Để tìm ra Sao Thổ phải thấy ít nhất một vòng quỹ đạo của nó, khoảng 30 năm. Hai vòng cho thấy kiểu dao động lặp lại.
:::

::: answer exr:exo-proxima
(a) $1.07\,M_\oplus$. (b) $\qty{0.0486}{au}$. (c) 0,66 lần thông lượng Trái Đất nhận.
:::

::: solution exr:exo-proxima
(a) $M = \qty{2.43e29}{kg}$ và $P = \qty{9.67e5}{s}$. Theo @eq:exo-min-mass, $m \sin i = \qty{1.24}{m/s} \times (\qty{9.67e5}{s}/(2\pi G))^{1/3} \times (\qty{2.43e29}{kg})^{2/3} = \qty{6.37e24}{kg} = 1.07\,M_\oplus$. (b) $P = \qty{0.03064}{yr}$, nên $a^3 = 0.122 \times 0.03064^2$ và $a = \qty{0.0486}{au}$. (c) $F/F_\oplus = 0.00155/0.0486^2 = 0.66$. Khối lượng thật của nó chưa biết, vì $\sin i$ chưa biết.
:::

::: answer exr:exo-read-transit
(a) 0,5 phần trăm và 5,4 ngày. (b) $6.2\,R_\oplus$. (c) $\qty{0.0571}{au}$. (d) 2,9 giờ.
:::

::: solution exr:exo-read-transit
(a) Thông lượng giảm xuống 0,995, và các lần sụt cách nhau 5,4 ngày. (b) $k = \sqrt{0.005} = 0.07071$, nên $R_\mathrm{p} = 0.07071 \times 0.80 \times \qty{6.957e8}{m} = \qty{3.94e7}{m} = 6.2\,R_\oplus$. (c) $P = \qty{0.01478}{yr}$, nên $a^3 = 0.85 \times 0.01478^2$ và $a = \qty{0.0571}{au} = \qty{8.54e9}{m}$. (d) Với $b = 0$, $T_{14} = P R_\star (1 + k)/(\pi a) = 129.6\,\mathrm{h} \times \qty{5.57e8}{m} \times 1.0707/(\pi \times \qty{8.54e9}{m}) = 2.9$ giờ, gần bằng bề rộng của các lần sụt.
:::

::: answer exr:exo-red-dwarf
(a) $8.4 \times 10^{-5}$ với Mặt Trời và 0,59 phần trăm với TRAPPIST-1. (b) 0,018, gấp bốn lần 0,0047 của Trái Đất. (c) Lần sụt sâu hơn 70 lần, và xác suất đi qua cao hơn, với nhiều lần đi qua trong một năm.
:::

::: solution exr:exo-red-dwarf
(a) $(R_\oplus/R_\odot)^2 = (6.371/695.7)^2 = 8.4 \times 10^{-5}$. Với TRAPPIST-1, chia cho $0.119^2$ để được $0.0059$. (b) $p = 0.119 \times \qty{6.957e8}{m}/(0.03 \times \qty{1.496e11}{m}) = 0.018$, so với $R_\odot/\qty{1}{au} = 0.0047$ của Trái Đất, lớn hơn khoảng bốn lần. (c) Lần sụt sâu hơn $1/0.119^2 = 70$ lần, nên nó nổi hẳn lên trên nhiễu. Hành tinh đi qua thường xuyên hơn, cứ vài ngày một lần thay vì mỗi năm một lần, và với xác suất cao hơn. Khối lượng nhỏ của ngôi sao cũng làm dao động của nó lớn hơn, để kiểm tra bằng vận tốc xuyên tâm.
:::

::: answer exr:exo-kepler-count
(a) Khoảng 140. (b) Khoảng 210. (c) Bốn. (d) Khó: một lần đi qua chỉ cao hơn nhiễu khoảng 4 lần.
:::

::: solution exr:exo-kepler-count
(a) $p = \qty{6.957e8}{m}/(0.05 \times \qty{1.496e11}{m}) = 0.093$, nên $150\,000 \times 0.01 \times 0.093 = 140$. (b) $p = 0.0047$, nên $150\,000 \times 0.30 \times 0.0047 = 210$. (c) Hành tinh đi qua mỗi năm một lần, nên bốn lần, hoặc ba lần nếu lần đầu rơi ngay trước lúc bắt đầu. (d) Độ sâu là $84$ phần triệu, trong 13 giờ. Qua 13 giờ độ tản giảm còn $30/\sqrt{13/6} = 20$ phần triệu, nên một lần đi qua chỉ cao hơn nhiễu khoảng 4 lần. Như thế quá yếu để tin. Kepler đòi ba lần đi qua, gộp lại thì cao hơn nhiễu khoảng 7 lần.
:::

::: answer exr:exo-star-density
(a) $a/R_\star = 10.1$. (b) $\qty{2150}{kg/m^3}$, gấp 1,5 lần của Mặt Trời. (c) Một sao lùn lớp K.
:::

::: solution exr:exo-star-density
(a) Với $b = 0$, @eq:exo-duration cho $a/R_\star = P (1 + k)/(\pi T_{14}) = 72\,\mathrm{h} \times 1.10/(\pi \times 2.5\,\mathrm{h}) = 10.1$. (b) $P = \qty{2.592e5}{s}$, nên $\rho_\star = 3\pi \times 10.08^3/(\qty{6.674e-11}{N.m^2/kg^2} \times (\qty{2.592e5}{s})^2) = \qty{2150}{kg/m^3}$, tức gấp 1,5 lần của Mặt Trời. (c) Các sao lùn nhỏ hơn Mặt Trời thì đặc hơn nó, còn một sao khổng lồ có khối lượng riêng thấp hơn hàng nghìn lần. Ngôi sao là một sao lùn lớp K.
:::

::: answer exr:exo-program
(a) 0,0100. (b) 0,0125, gấp 1,25 lần $k^2$. (c) 2,252 giờ, so với 2,246 giờ từ @eq:exo-duration.
:::

::: hint exr:exo-program
Đặt hành tinh ở khoảng cách $z$ từ tâm ngôi sao, theo đơn vị $R_\star$. Một ô vuông ở $(x, y)$ trên hành tinh nằm ở khoảng cách $r^2 = (z + x)^2 + y^2$ từ tâm, với $\cos\theta = \sqrt{1 - r^2}$. Với (c), lấy $z = (a/R_\star) \sqrt{\sin^2\phi + \cos^2 i\, \cos^2\phi}$ với $\phi = 2\pi t/P$ và $\cos i = b R_\star/a$.
:::

::: solution exr:exo-program
(a) Với 400 ô vuông trên bề ngang hành tinh và $u = 0$, chương trình cho độ sâu 0,0100 ở $z = 0.5$, bằng $k^2$. (b) Với $u = 0.6$, độ sáng trung bình của ngôi sao là $1 - 0.6/3 = 0.8$, và điểm giữa có độ sáng 1. Chương trình cho 0,01248, gần với $k^2/0.8 = 0.0125$. Nó nhỏ hơn một chút, vì hành tinh cũng che những điểm cách xa điểm giữa đúng. (c) Tăng dần $t$ cho đến khi $z = 1 + k = 1.1$. Chương trình tìm được $T_{14} = \qty{2.252}{h}$. Công thức cho $(\qty{72}{h}/(10\pi)) \times \sqrt{1.1^2 - 0.5^2} = \qty{2.246}{h}$. Nó coi đường đi là thẳng, còn đường đi thật hơi cong, nên công thức hụt 0,3 phần trăm.
:::
