---
title: Lời giải
source: content/F3-mathematical-methods-for-physics-i/05-gradient/solutions.md
source_hash: "1ee34b51"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:grd-ready
1. $f'(x) = 6x - 2$, nên $f'(2) = 10$. Đạo hàm của $e^{-x^2}$ là $-2x\,e^{-x^2}$, theo quy tắc đạo hàm hàm hợp.
2. $\lvert \mathbf{a} \rvert = \sqrt{9 + 16} = 5$, $\mathbf{a} \cdot \mathbf{b} = 3$, và $\cos\theta = 3/5$, nên $\theta = 53{,}13^\circ$.
3. $\hat{\mathbf{a}} = \mathbf{a}/5 = 0{,}6\,\hat{\mathbf{x}} + 0{,}8\,\hat{\mathbf{y}}$.
4. $\Delta U = mg\,\Delta z$, với $g = \const{g}$, bằng \qty{9.81}{J} khi $m = \qty{0.50}{kg}$ và $\Delta z = \qty{2.0}{m}$.
5. $p = \qty{50}{N}/\qty{0.010}{m^2} = \qty{5000}{Pa}$.
:::

::: answer chk:grd-scalar-fields
1. $\partial T/\partial x = 6xy = \qty{12}{K/m}$ và $\partial T/\partial y = 3x^2 = \qty{3}{K/m}$. Hệ số 3 có đơn vị $\mathrm{K/m^3}$.
2. Độ dốc là $\qty{10}{m}/\qty{25}{m} = 0{,}40$.
3. Không. Tại một điểm cắt nhau, áp suất sẽ có hai giá trị, mỗi đường một giá trị. Hai đường có cùng giá trị là các phần của một đường đẳng áp.
:::

::: answer chk:grd-vector-fields
1. Các mũi tên là $\hat{\mathbf{y}}$ tại $(1, 0)$, $-\hat{\mathbf{x}}$ tại $(0, 1)$, $-\hat{\mathbf{y}}$ tại $(-1, 0)$ và $\hat{\mathbf{x}}$ tại $(0, -1)$. Mỗi mũi tên vuông góc với đường thẳng từ gốc, nên các đường sức là các đường tròn quanh gốc, chạy ngược chiều kim đồng hồ.
2. Trường giảm theo $1/r^2$, nên tại $r = 2R$ nó bằng $g/4 = \qty{2.45}{m/s^2}$.
3. Không. Các đường sức của $\mathbf{g}$ trong một căn phòng là các đường thẳng đứng, và quả bóng đi theo một parabol. Trường cho biết gia tốc của quả bóng, không phải vận tốc.
:::

::: answer chk:grd-gradient
1. $\nabla f = 2xy\,\hat{\mathbf{x}} + (x^2 + 3)\,\hat{\mathbf{y}} = 4\,\hat{\mathbf{x}} + 4\,\hat{\mathbf{y}}$, với độ dài $4\sqrt{2} = 5{,}657$.
2. $\lvert \nabla h \rvert \approx \qty{10}{m}/\qty{40}{m} = 0{,}25$, một góc $\arctan 0{,}25 = 14{,}0^\circ$.
3. $q = \lambda \lvert \nabla T \rvert = (\qty{1.0}{W/(m K)})(\qty{30}{K/m}) = \qty{30}{W/m^2}$.
:::

::: answer chk:grd-directional
1. $D_{\hat{\mathbf{u}}} f = (3 \times 3 - 4 \times 4)/5 = -1{,}4$.
2. $0{,}30\cos 60^\circ = 0{,}15$.
3. Số chỉ không thay đổi. Dọc theo một đường đồng mức, độ sâu như nhau tại mọi điểm, nên $\nabla d \cdot \mathbf{v} = 0$.
:::

::: answer chk:grd-force-potential
1. $\nabla U = (\qty{6.0}{N})\,\hat{\mathbf{x}} + (\qty{12}{N})\,\hat{\mathbf{y}}$ tại điểm đó, nên $\mathbf{F} = (\qty{-6.0}{N})\,\hat{\mathbf{x}} - (\qty{12}{N})\,\hat{\mathbf{y}}$, có độ lớn \qty{13.4}{N}.
2. Dọc theo mặt mức, $U$ không thay đổi, nên $\mathrm{d}U = \nabla U \cdot \mathrm{d}\mathbf{r} = 0$. Công của lực là $\mathbf{F} \cdot \mathrm{d}\mathbf{r} = -\mathrm{d}U = 0$.
3. Gradient của $p$ hướng về phía tây, theo chiều áp suất tăng, nên lực đẩy $-\nabla p$ hướng về phía đông, cắt ngang các đường đẳng áp.
:::

::: answer chk:grd-maps
1. $\partial h/\partial x = (512 - 488)/60 = 0{,}40$ và $\partial h/\partial y = (500 - 506)/60 = -0{,}10$. Độ dốc lớn nhất là $\sqrt{0{,}40^2 + 0{,}10^2} = 0{,}412$.
2. Các độ cao có sai số do làm tròn và do radar, nên hiệu giữa hai điểm kề nhau không bằng không. Độ dài $\lvert \nabla h \rvert$ không bao giờ âm, nên các sai số này cộng thêm vào độ dốc trung bình và không triệt tiêu nhau.
3. Sai số cắt cụt giảm đi 4 lần, và sai số do làm tròn tăng gấp đôi.
:::

## Trường và bản đồ

::: answer exr:grd-predict-check
(a) A: \qty{49.94}{m} và 0,2774; B: \qty{49.94}{m} và 0,1387; C: \qty{98.02}{m} và 0,0731. (b) A dốc nhất và C ít dốc nhất. (c) Thẳng về phía bắc, vuông góc với đường đồng mức. (d) $\nabla h = 0$ tại đỉnh.
:::

::: solution exr:grd-predict-check
(a) Các đạo hàm riêng là $\partial h/\partial x = -(2x/a^2)h$ và $\partial h/\partial y = -(2y/b^2)h$. Tại A, $h = h_0 e^{-0{,}6944} = \qty{49.94}{m}$ và $\nabla h = -0{,}2774\,\hat{\mathbf{y}}$. Tại B, $h = h_0 e^{-0{,}6944} = \qty{49.94}{m}$, cùng độ cao, và $\nabla h = -0{,}1387\,\hat{\mathbf{x}}$. Tại C, $h = h_0 e^{-0{,}02} = \qty{98.02}{m}$ và $\nabla h = -0{,}0327\,\hat{\mathbf{x}} - 0{,}0653\,\hat{\mathbf{y}}$, có độ dài 0,0731. (b) A dốc nhất, với góc $15{,}5^\circ$, và C ít dốc nhất, với góc $4{,}2^\circ$. A và B có cùng độ cao, nhưng A dốc gấp đôi, vì theo $y$ ngọn đồi chỉ rộng bằng một nửa: khoảng cách giữa các đường đồng mức tại A chỉ bằng một nửa. (c) $-\nabla h = 0{,}2774\,\hat{\mathbf{y}}$ hướng thẳng về phía bắc, ra xa đỉnh và vuông góc với đường đồng mức, nên nước chảy theo mũi tên vuông góc với đường đó. (d) Tại đỉnh, cả hai đạo hàm riêng đều bằng không. Bạn học sinh nói sai: đỉnh là điểm cao nhất nhưng ít dốc nhất.
:::

::: answer exr:grd-plate
(a) Các elip, dài hơn $\sqrt{2}$ lần theo $x$ so với theo $y$. (b) $\nabla T = (\qty{-10}{K/m})\,\hat{\mathbf{x}} - (\qty{20}{K/m})\,\hat{\mathbf{y}}$, có độ dài \qty{22.4}{K/m}. (c) Hợp với trục $x$ một góc $63{,}4^\circ$, lệch $18{,}4^\circ$ so với đường thẳng từ điểm nóng.
:::

::: solution exr:grd-plate
(a) Một đường đẳng nhiệt $T = T_1$ là đường cong $50x^2 + 100y^2 = 40 - T_1$, một elip quanh điểm nóng. Bán trục của nó theo $x$ bằng $\sqrt{2}$ lần bán trục theo $y$. (b) $\partial T/\partial x = -100x$ và $\partial T/\partial y = -200y$, tính bằng K/m, nên tại điểm đó $\nabla T = (\qty{-10}{K/m})\,\hat{\mathbf{x}} - (\qty{20}{K/m})\,\hat{\mathbf{y}}$, với độ dài $\sqrt{10^2 + 20^2}\ \mathrm{K/m} = \qty{22.4}{K/m}$. Nhiệt độ tại đó là \qty{38.5}{°C}. (c) Nhiệt truyền theo $-\nabla T$, hướng theo $\hat{\mathbf{x}} + 2\hat{\mathbf{y}}$, hợp với trục $x$ một góc $\arctan 2 = 63{,}4^\circ$. Đường thẳng từ điểm nóng hợp với trục $x$ một góc $45^\circ$. So với đường này, nhiệt lệch $18{,}4^\circ$ về phía trục $y$, vì dọc theo $y$ nhiệt độ giảm nhanh hơn. Hướng truyền nhiệt vuông góc với elip.
:::

::: answer exr:grd-field-lines
(b) $y = Cx^2$, và trục $y$. (c) $\nabla f = x\,\hat{\mathbf{x}} + 2y\,\hat{\mathbf{y}} = \mathbf{F}$.
:::

::: solution exr:grd-field-lines
(a) Các mũi tên là $\hat{\mathbf{x}}$ tại $(1, 0)$, $\hat{\mathbf{x}} + 2\hat{\mathbf{y}}$ tại $(1, 1)$, $2\hat{\mathbf{y}}$ tại $(0, 1)$ và $-\hat{\mathbf{x}} + 2\hat{\mathbf{y}}$ tại $(-1, 1)$. Tất cả đều hướng ra xa gốc. (b) $\mathrm{d}y/\mathrm{d}x = 2y/x$, nên $\mathrm{d}y/y = 2\,\mathrm{d}x/x$, và $\ln\lvert y \rvert = 2\ln\lvert x \rvert + \text{hằng số}$, suy ra $y = Cx^2$. Trường hợp $C = 0$ là trục $x$. Trên trục $y$, $F_x = 0$, và đường sức chính là trục đó. (c) $\partial f/\partial x = x$ và $\partial f/\partial y = 2y$, nên $\nabla f = \mathbf{F}$. Tại $(1, 1)$, đường sức $y = x^2$ có hướng $\hat{\mathbf{x}} + 2\hat{\mathbf{y}}$. Đường mức $\tfrac12 x^2 + y^2 = \tfrac32$ có hệ số góc $\mathrm{d}y/\mathrm{d}x = -x/(2y) = -\tfrac12$ tại đó, tức hướng $2\hat{\mathbf{x}} - \hat{\mathbf{y}}$. Tích vô hướng $(1)(2) + (2)(-1)$ bằng không.
:::

## Gradient

::: answer exr:grd-radial
(a) $\nabla r = \hat{\mathbf{r}}$. (b) $\mathbf{F} = -U'(r)\,\hat{\mathbf{r}}$. (c) $r = 2^{1/6}\sigma = \qty{0.382}{nm}$; lực đẩy ở các khoảng cách ngắn hơn.
:::

::: solution exr:grd-radial
(a) $\partial r/\partial x = \tfrac12(x^2 + y^2 + z^2)^{-1/2}(2x) = x/r$, và tương tự cho $y$ và $z$, nên $\nabla r = \mathbf{r}/r = \hat{\mathbf{r}}$. Các mặt mức của $r$ là các mặt cầu quanh gốc, nên gradient hướng thẳng ra ngoài, và cứ đi ra xa một mét thì $r$ tăng \qty{1}{m}, nên độ dài của gradient bằng 1. (b) Theo quy tắc đạo hàm hàm hợp, $\partial U/\partial x = U'(r)\,\partial r/\partial x$, nên $\nabla U = U'(r)\,\nabla r = U'(r)\,\hat{\mathbf{r}}$ và $\mathbf{F} = -U'(r)\,\hat{\mathbf{r}}$. Với $U = -GMm/r$, $U' = GMm/r^2$ và $\mathbf{F} = -(GMm/r^2)\,\hat{\mathbf{r}}$, như trong @eq:grd-gravity-force. (c) $U'(r) = 4\varepsilon\bigl(-12\sigma^{12}/r^{13} + 6\sigma^6/r^7\bigr)$, bằng không khi $r^6 = 2\sigma^6$, tại $r = 2^{1/6}\sigma = 1{,}1225 \times \qty{0.34}{nm} = \qty{0.382}{nm}$. Ở các khoảng cách ngắn hơn, số hạng đầu lớn hơn, $U' < 0$, và $\mathbf{F} = -U'\,\hat{\mathbf{r}}$ hướng ra ngoài: một lực đẩy. Ở các khoảng cách dài hơn, các nguyên tử hút nhau.
:::

::: answer exr:grd-ellipse
(a) $\nabla f = \hat{\mathbf{x}} + 2\hat{\mathbf{y}}$. (b) $(2\hat{\mathbf{x}} - \hat{\mathbf{y}})/\sqrt{5}$. (c) Theo $-(\hat{\mathbf{x}} + 2\hat{\mathbf{y}})/\sqrt{5}$.
:::

::: solution exr:grd-ellipse
(a) $\nabla f = (x/2)\,\hat{\mathbf{x}} + 2y\,\hat{\mathbf{y}} = \hat{\mathbf{x}} + 2\hat{\mathbf{y}}$ tại $(2, 1)$. (b) Một vectơ vuông góc với $\nabla f$ là $2\hat{\mathbf{x}} - \hat{\mathbf{y}}$, có độ dài $\sqrt{5}$, nên $\hat{\mathbf{t}} = (0{,}894;\ -0{,}447)$. Khi đó $\hat{\mathbf{t}} \cdot \nabla f = (0{,}894)(1) + (-0{,}447)(2) = 0$. (c) Viên bi bắt đầu lăn theo hướng dốc xuống nhanh nhất, $-\nabla f$, với vectơ đơn vị $(-0{,}447;\ -0{,}894)$. Hướng này không chỉ vào tâm của cái bát, vốn nằm theo $(-0{,}894;\ -0{,}447)$ tính từ điểm đó: cái bát dốc hơn theo $y$.
:::

::: answer exr:grd-window
(a) \qty{32.8}{W/m^2}. (b) Kính: \qty{32.8}{K/m} và \qty{0.131}{K}; không khí: \qty{1311}{K/m} và \qty{15.74}{K}. (c) \qty{4000}{W/m^2}, lớn hơn khoảng 120 lần.
:::

::: solution exr:grd-window
(a) Trong một lớp có độ dày $L$, mật độ dòng nhiệt là $q = \lambda\,\Delta T/L$, nên mỗi lớp có độ giảm $\Delta T = qL/\lambda$. Các độ giảm cộng lại bằng \qty{16}{K}: $q\bigl(2 \times 0{,}004/1{,}0 + 0{,}012/0{,}025\bigr)\ \mathrm{m^2 K/W} = \qty{16}{K}$, cho $q = \qty{16}{K}/(\qty{0.488}{m^2\,K/W}) = \qty{32.8}{W/m^2}$. (b) Trong kính, $\lvert \nabla T \rvert = q/\lambda = \qty{32.8}{K/m}$, một độ giảm \qty{0.131}{K} qua mỗi tấm. Trong không khí, $\lvert \nabla T \rvert = \qty{1311}{K/m}$, một độ giảm \qty{15.74}{K}. Gradient lớn ở nơi $\lambda$ nhỏ, nên gần như chỉ có lớp không khí là cản nhiệt. (c) Với riêng một tấm kính, $q = (\qty{1.0}{W/(m K)})(\qty{16}{K})/(\qty{0.004}{m}) = \qty{4000}{W/m^2}$. Một tấm kính thật mất ít nhiệt hơn nhiều, vì ở cả hai mặt đều có một màng không khí tĩnh, mỏng, và phần lớn độ giảm nhiệt độ nằm ở hai màng này. Tổng nhiệt trở của chúng gần bằng $\qty{0.17}{m^2\,K/W}$, nên mức mất nhiệt gần bằng $\qty{16}{K}/(\qty{0.17}{m^2\,K/W}) \approx \qty{90}{W/m^2}$ với một tấm kính. Khe của cửa sổ kép là một màng thứ ba giữa hai tấm kính.
:::

## Hướng, lực và bản đồ thật

::: answer exr:grd-ski
(a) 0,50, $26{,}6^\circ$, theo hướng $(0{,}6;\ 0{,}8)$. (b) $-0{,}30$. (c) $-0{,}433$. (d) Theo $\pm(0{,}8\,\hat{\mathbf{x}} - 0{,}6\,\hat{\mathbf{y}})$.
:::

::: solution exr:grd-ski
(a) $\lvert \nabla h \rvert = \sqrt{0{,}30^2 + 0{,}40^2} = 0{,}50$, một góc $\arctan 0{,}50 = 26{,}6^\circ$. Đường dốc nhất chạy theo $-\nabla h = 0{,}30\,\hat{\mathbf{x}} + 0{,}40\,\hat{\mathbf{y}}$, với vectơ đơn vị $(0{,}6;\ 0{,}8)$, về phía đông bắc, lệch $36{,}9^\circ$ về phía đông so với hướng bắc. (b) $\hat{\mathbf{x}} \cdot \nabla h = -0{,}30$: trên đường trượt về phía đông, cứ mỗi mét độ cao giảm \qty{0.30}{m}. (c) Đường trượt hợp với $-\nabla h$ một góc $30^\circ$, nên độ dốc của nó là $-0{,}50\cos 30^\circ = -0{,}433$. (d) Một đường trượt nằm ngang vuông góc với $\nabla h$, theo $\pm(0{,}8\,\hat{\mathbf{x}} - 0{,}6\,\hat{\mathbf{y}})$, dọc theo các đường đồng mức.
:::

::: answer exr:grd-trail
(a) $76{,}8^\circ$. (b) Khoảng \qty{3.75}{km} lối đi, và \qty{908}{m} dọc theo đường dốc nhất. (c) Khoảng 19 đoạn, nên khoảng 18 khúc quanh gấp.
:::

::: solution exr:grd-trail
(a) Theo @eq:grd-switchback, $\cos\theta = 0{,}08/0{,}35 = 0{,}2286$, nên $\theta = 76{,}8^\circ$. (b) Cứ mỗi mét, lối đi lên cao \qty{0.08}{m}, nên cần $\qty{300}{m}/0{,}08 = \qty{3750}{m}$ để lên cao \qty{300}{m}. Đường dốc nhất lên cao \qty{300}{m} trên $\qty{300}{m}/0{,}35 = \qty{857}{m}$ trên bản đồ, và chiều dài của nó dọc theo mặt đất là $\sqrt{857^2 + 300^2}\ \mathrm{m} = \qty{908}{m}$. (c) $\qty{3750}{m}/\qty{200}{m} = 18{,}75$, nên có khoảng 19 đoạn. Giữa hai đoạn liền nhau là một chỗ quay đầu, tức khoảng 18 khúc quanh gấp. Lối đi dài gấp khoảng bốn lần đường dốc nhất: đó là cái giá của một độ dốc đi bộ được.
:::

::: answer exr:grd-ship
\qty{8.49e-4}{K/s}, tức là \qty{3.05}{K} mỗi giờ.
:::

::: solution exr:grd-ship
Gradient hướng về phía bắc, với $\lvert \nabla T \rvert = \qty{2.0}{K}/\qty{10}{km} = \qty{2.0e-4}{K/m}$. Vận tốc có thành phần $(\qty{6.0}{m/s})\cos 45^\circ = \qty{4.243}{m/s}$ về phía bắc, và thành phần về phía đông của nó không làm thay đổi số đọc. Theo @eq:grd-rate-path, $\mathrm{d}T/\mathrm{d}t = (\qty{2.0e-4}{K/m})(\qty{4.243}{m/s}) = \qty{8.49e-4}{K/s}$. Nhân với \qty{3600}{s}, kết quả là \qty{3.05}{K} mỗi giờ.
:::

::: answer exr:grd-gravity-height
(b) \qty{32.1}{km}. (c) Có: $mgz$ chỉ lớn hơn giá trị đúng 0,17 phần trăm.
:::

::: solution exr:grd-gravity-height
(a) Tại $r = R + z$, trường có độ lớn $GM/(R + z)^2 = (GM/R^2)\,R^2/(R + z)^2 = g\,R^2/(R + z)^2$. (b) $R^2/(R + z)^2 = 0{,}99$ cho $1 + z/R = 0{,}99^{-1/2} = 1{,}005038$, nên $z = 0{,}005038R = \qty{32.1}{km}$. (c) Độ thay đổi chính xác của $U$ từ mặt đất đến độ cao $z$ là $GMm\bigl(1/R - 1/(R + z)\bigr) = mgz\,R/(R + z)$. Ở \qty{11}{km}, $R/(R + z) = 0{,}99828$, nên $mgz$ lớn hơn giá trị đúng 0,17 phần trăm, còn cách xa giới hạn 1 phần trăm.
:::

::: answer exr:grd-weather-map
(a) \qty{1.6e-3}{Pa/m}. (b) \qty{1.6e-3}{N} trên mỗi mét khối, và \qty{1.33e-3}{m/s^2}. (c) \qty{14.4}{m/s}.
:::

::: solution exr:grd-weather-map
(a) $\lvert \nabla p \rvert = \qty{400}{Pa}/\qty{250}{km} = \qty{1.6e-3}{Pa/m}$. (b) Theo @eq:grd-pressure-force, lực đẩy lên \qty{1}{m^3} là \qty{1.6e-3}{N}, cắt ngang các đường đẳng áp về phía áp suất thấp. Chia cho khối lượng \qty{1.2}{kg} của mét khối đó, ta được $a = \qty{1.33e-3}{m/s^2}$. (c) Sau \qty{10800}{s}, $v = at = \qty{14.4}{m/s}$. Một cơn gió thật \qty{10}{m/s} thổi gần như dọc theo các đường đẳng áp không mạnh lên, nên phải có lực khác cân bằng với lực đẩy của áp suất. Do Trái Đất quay, không khí chuyển động chịu một lực vuông góc với đường đi, và ma sát với mặt biển thì ngược chiều chuyển động. Hai lực này cùng nhau cân bằng lực đẩy.
:::

::: answer exr:grd-pool
(a) \qty{998}{kg/m^3}. (b) Tỉ số bằng 816 cho cả hai.
:::

::: solution exr:grd-pool
(a) $\lvert \partial p/\partial z \rvert = \qty{9790}{Pa/m} = \rho g$, nên $\rho = \qty{9790}{Pa/m}/g = \qty{998}{kg/m^3}$. (b) Không khí của @ex:grd-air-density có $\lvert \partial p/\partial z \rvert = \qty{12}{Pa/m}$, và $9790/12 = 816$. Cả hai chất lưu đều tuân theo $\partial p/\partial z = -\rho g$ với cùng $g$, nên tỉ số của các gradient bằng tỉ số của các khối lượng riêng, $998/1{,}223 = 816$.
:::

::: answer exr:grd-hill-grid
(a) $\nabla h = 0{,}22\,\hat{\mathbf{x}} + 0{,}46\,\hat{\mathbf{y}}$. (b) 0,510, một góc $27{,}0^\circ$; đường dốc nhất chạy lệch $25{,}6^\circ$ về phía tây so với hướng nam. (c) 0,16 và 0,28, với trung bình 0,22.
:::

::: solution exr:grd-hill-grid
(a) $\partial h/\partial x \approx (141 - 130)/50 = 0{,}22$ và $\partial h/\partial y \approx (148 - 125)/50 = 0{,}46$. (b) $\lvert \nabla h \rvert = \sqrt{0{,}22^2 + 0{,}46^2} = 0{,}510$, một góc $27{,}0^\circ$. Gradient hướng lệch $\arctan(0{,}22/0{,}46) = 25{,}6^\circ$ về phía đông so với hướng bắc, và đường dốc nhất theo chiều ngược lại, lệch $25{,}6^\circ$ về phía tây so với hướng nam. (c) Sai phân tiến là $(141 - 137)/25 = 0{,}16$ và sai phân lùi là $(137 - 130)/25 = 0{,}28$. Trung bình của chúng là $(141 - 130)/50 = 0{,}22$, tức sai phân trung tâm, với mọi độ cao. Hai sai phân khác nhau vì càng về phía đông, độ dốc theo $x$ càng nhỏ: mặt đất cong.
:::

::: answer exr:grd-saddle
(b) Các đường thẳng $y = x$ và $y = -x$. (c) Các đường dốc nhất là $xy = \text{hằng số}$; nước ở $y = \qty{10}{m}$.
:::

::: hint exr:grd-saddle
Với (a), hãy xét độ cao dọc theo trục $x$ và dọc theo trục $y$. Với (c), hãy viết các thành phần của $-\nabla h$, và dùng $\mathrm{d}y/\mathrm{d}x = (-\nabla h)_y/(-\nabla h)_x$ dọc theo một đường dốc nhất, như với một đường sức trong @exr:grd-field-lines.
:::

::: solution exr:grd-saddle
(a) $\nabla h = 2c\,(x\,\hat{\mathbf{x}} - y\,\hat{\mathbf{y}})$, bằng không tại chỗ giữa. Dọc theo trục $x$, độ cao là $h_0 + cx^2$, tăng ở cả hai phía về phía các đỉnh. Dọc theo trục $y$, nó là $h_0 - cy^2$, giảm ở cả hai phía xuống các thung lũng. Vậy chỗ giữa là điểm thấp nhất của sống núi và điểm cao nhất của thung lũng, một con đèo. (b) Đường đồng mức đi qua chỗ giữa có $h = h_0$, nên $x^2 = y^2$: hai đường thẳng $y = \pm x$, cắt nhau tại đó. (c) $-\nabla h = 2c\,(-x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}})$, nên dọc theo một đường dốc nhất $\mathrm{d}y/\mathrm{d}x = -y/x$. Khi đó $\mathrm{d}y/y = -\mathrm{d}x/x$, và $xy$ là một hằng số. Từ $(\qty{100}{m}, \qty{1}{m})$, hằng số là \qty{100}{m^2}. Khi $y$ còn nhỏ, nước chảy về phía $x$ giảm, tức về phía đèo. Khi $x$ giảm, $y = \qty{100}{m^2}/x$ tăng, và nước rẽ vào thung lũng theo $+y$. Tại $x = \qty{10}{m}$, nó ở $y = \qty{10}{m}$, và sau đó nó chảy ra xa đèo dọc theo thung lũng.
:::

::: answer exr:grd-srtm-step
(a) 0,4565; 0,4471; 0,3935; 0,4559 và 0,2954. (b) 1,7357; 1,0428; 0,7757; 0,6778 và 0,5658. (d) Ba điểm liền nhau ở \qty{773}{m}.
:::

::: hint exr:grd-srtm-step
Bỏ qua các dòng của tệp bắt đầu bằng `#`. Các hàng tăng dần về phía nam, nên từ hàng $r$ đi $k$ bước về phía bắc thì đến hàng $r - k$. Dùng $2k\,\Delta x$ và $2k\,\Delta y$ trong @eq:grd-central-gradient, với $\Delta x = \qty{30.280}{m}$ và $\Delta y = \qty{30.887}{m}$.
:::

::: solution exr:grd-srtm-step
(a) Tại điểm thứ nhất, với $k = 1$, các độ cao là \qty{838}{m}, \qty{815}{m}, \qty{817}{m} và \qty{833}{m} (bắc, nam, đông và tây), như trong @ex:grd-srtm-slope. Với $k = 16$, chúng là \qty{943}{m}, \qty{655}{m}, \qty{695}{m} và \qty{742}{m}. Các giá trị của $\lvert \nabla h \rvert$ với $k = 1, 2, 4, 8$ và 16 là 0,4565; 0,4471; 0,3935; 0,4559 và 0,2954. (b) Tại điểm thứ hai, với $k = 1$, các độ cao là \qty{687}{m}, \qty{692}{m}, \qty{668}{m} và \qty{773}{m}, và $\lvert \nabla h \rvert$ giảm từ 1,7357 qua 1,0428; 0,7757 và 0,6778 xuống 0,5658. (c) Tại điểm thứ nhất, các bước từ 1 đến 8 khớp nhau trong khoảng 0,06, bằng cỡ của nhiễu. Với $k = 16$, khuôn sai phân trải gần \qty{1}{km}, vượt qua đỉnh đồi về phía bắc, và sai số cắt cụt trở thành sai số chính: độ dốc tính được nhỏ hơn nhiều so với thực tế. Ở đây nên dùng bước 1 hoặc 2 điểm, và độ dốc gần 0,45. Tại điểm thứ hai, giá trị với $k = 1$ là do một bước nhảy lớn \qty{105}{m} giữa hai điểm kề ở phía tây và phía đông, cách nhau \qty{61}{m}. Các giá trị giảm nhanh khi $k$ tăng. Đó là dấu hiệu của sai số ở một vài độ cao, chứ không phải của mặt đất cong. Bước 2 đến 4 điểm, với độ dốc gần 0,8 đến 1,0, cho ước lượng tốt hơn. (d) Ba điểm ở phía tây của điểm thứ hai trên cùng hàng đều có độ cao \qty{773}{m}. Đây là một bậc phẳng trên một sườn dốc giảm khoảng \qty{20}{m} từ điểm này sang điểm kế tiếp. Một mảng phẳng có các độ cao bằng nhau trên sườn dốc thì nhiều khả năng là lỗi dữ liệu hơn là một gờ đá thật. Đó có thể là một chỗ thiếu số liệu mà những người lập lưới đã lấp vào. Muốn biết chắc, cần một bức ảnh hoặc một chuyến đi đến tận nơi.
:::

## Bài thực hành cầu thang bộ

::: answer exr:grd-lab-fit
(a) \qty{0.267}{Pa} mỗi phút. (b) $S = \qty{-11.71(3)}{Pa/m}$, với $p_0 = \qty{101239.4(3)}{Pa}$. (c) $\rho = \qty{1.194(8)}{kg/m^3}$. (d) $S = \qty{-11.53}{Pa/m}$ và $\rho = \qty{1.176}{kg/m^3}$, nhỏ đi 1,5 phần trăm.
:::

::: solution exr:grd-lab-fit
(a) Số đọc ở tầng trệt lớn hơn $\qty{101242.7}{Pa} - \qty{101239.5}{Pa} = \qty{3.2}{Pa}$ sau \qty{12}{min}, nên độ trôi là \qty{0.267}{Pa} mỗi phút. Trừ $0{,}267\,t$ pascal, với $t$ tính bằng phút, và làm tròn đến \qty{0.1}{Pa}: các số đọc đã hiệu chỉnh là các số trong bảng. (b) Các độ cao có giá trị trung bình $\bar{z} = \qty{7.5}{m}$ và $\sum (z_i - \bar{z})^2 = \qty{157.5}{m^2}$. Hệ số góc là $S = \sum (z_i - \bar{z})(p_i - \bar{p})/\sum (z_i - \bar{z})^2 = \qty{-11.711}{Pa/m}$, và đường thẳng đi qua $(\bar{z}, \bar{p})$, nên $p_0 = \bar{p} - S\bar{z} = \qty{101239.4}{Pa}$. Các phần dư là 0,11, $-0{,}35$, $-0{,}02$, 0,22, 0,45 và $-0{,}41$ pascal. Với bốn bậc tự do, độ phân tán của chúng là $s = \sqrt{\sum r_i^2/4} = \qty{0.37}{Pa}$, và $u(S) = s/\sqrt{\qty{157.5}{m^2}} = \qty{0.030}{Pa/m}$. (c) Với $g = \const{g}$, $\rho = \qty{11.711}{Pa/m}/g = \qty{1.194}{kg/m^3}$. Hệ số góc góp 0,25 phần trăm. Bậc cao \qty{0.1667}{m}, biết chính xác đến \qty{1}{mm}, góp 0,6 phần trăm, vì mọi độ cao là số bậc nhân với độ cao một bậc. Gộp lại, $\sqrt{0{,}25^2 + 0{,}6^2} = 0{,}65$ phần trăm, nên $\rho = \qty{1.194(8)}{kg/m^3}$. (d) Từ các số đọc thô, ta được $S = \qty{-11.53}{Pa/m}$ và $\rho = \qty{1.176}{kg/m^3}$. Độ trôi nâng mỗi số đọc lên $0{,}267\,t$, và các chiếu nghỉ cao hơn được đọc muộn hơn, nên đầu trên của đường thẳng được nâng lên và đường thẳng bớt dốc.
:::

::: answer exr:grd-lab-floors
(a) \qty{0.47}{Pa/m}, tức 4,0 phần trăm của $\rho g$. (b) Bốn tầng: \qty{0.105}{Pa/m}, tức 0,9 phần trăm. (c) Sai số của độ cao bậc như nhau ở mọi tầng.
:::

::: solution exr:grd-lab-floors
(a) Hai số đọc ở 0 và \qty{3.0}{m} có $\bar{z} = \qty{1.5}{m}$ và $\sum (z_i - \bar{z})^2 = \qty{4.5}{m^2}$, nên hệ số góc có độ bất định $\qty{1}{Pa}/\sqrt{\qty{4.5}{m^2}} = \qty{0.47}{Pa/m}$. Đó là 4,0 phần trăm của \qty{11.8}{Pa/m}. (b) Để đạt 1 phần trăm, độ bất định của hệ số góc phải là $\qty{0.118}{Pa/m}$, nên $\sum (z_i - \bar{z})^2 \ge \qty{72}{m^2}$. Với ba tầng, ở 0, 3, 6 và \qty{9}{m}, tổng là \qty{45}{m^2}, và độ bất định là \qty{0.149}{Pa/m}, tức 1,3 phần trăm. Với bốn tầng, lên đến \qty{12}{m}, tổng là \qty{90}{m^2} và độ bất định là \qty{0.105}{Pa/m}, tức 0,9 phần trăm. Vậy bạn cần bốn tầng, và bài thực hành dùng năm tầng để có dư cho độ trôi. (c) Mọi độ cao là số bậc nhân với độ cao của một bậc. Một sai số \qty{1}{mm} trên \qty{167}{mm} làm mọi độ cao cùng lớn hơn hoặc cùng nhỏ hơn 0,6 phần trăm, và hệ số góc thay đổi cùng một lượng. Sai số này không triệt tiêu khi lấy trung bình qua các tầng. Muốn giảm sai số này, phải đo bậc thang tốt hơn, chẳng hạn dùng thước dây đo độ cao của cả một nhịp cầu thang.
:::

::: answer exr:grd-lab-elevator
(a) \qty{17.6}{Pa/s}. (b) \qty{0.008}{m/s}, tức 0,5 phần trăm. (c) \qty{1.4}{Pa}, lớn hơn nhiễu; trên \qty{15}{m} độ cong là \qty{0.04}{Pa}, quá nhỏ để thấy.
:::

::: solution exr:grd-lab-elevator
(a) Theo @eq:grd-rate-path, $\mathrm{d}p/\mathrm{d}t = \mathbf{v} \cdot \nabla p = v\,\partial p/\partial z = -\rho g v$. Với $g = \const{g}$, $\rho g = \qty{11.71}{Pa/m}$, và số đọc giảm $\qty{11.71}{Pa/m} \times \qty{1.5}{m/s} = \qty{17.6}{Pa/s}$. (b) 11 thời điểm, từ 0 đến \qty{10}{s}, có giá trị trung bình \qty{5}{s} và $\sum (t_i - \bar{t})^2 = \qty{110}{s^2}$. Hệ số góc của $p$ theo $t$ có độ bất định $\qty{1}{Pa}/\sqrt{\qty{110}{s^2}} = \qty{0.095}{Pa/s}$, và $v = -(\mathrm{d}p/\mathrm{d}t)/(\rho g)$ có độ bất định $\qty{0.095}{Pa/s}/\qty{11.71}{Pa/m} = \qty{0.008}{m/s}$, tức 0,5 phần trăm của \qty{1.5}{m/s}. Khí áp kế đo tốc độ thang máy khá tốt. (c) Với $z \ll H$, $p = p_0 \bigl(1 - z/H + z^2/(2H^2) - \dots\bigr)$. Đường thẳng qua các số đọc ở 0 và $L$ thay số hạng $z^2/(2H^2)$ bằng $Lz/(2H^2)$. Tại $z = L/2$, hai giá trị chênh nhau $p_0 L^2/(8H^2)$. Với $L = \qty{90}{m}$, giá trị này là $\qty{101240}{Pa} \times (\qty{90}{m})^2/\bigl(8\,(\qty{8580}{m})^2\bigr) = \qty{1.4}{Pa}$, lớn hơn sai số của một số đọc, nên một phép khớp qua nhiều tầng của tòa tháp thấy được độ cong. Còn với $L = \qty{15}{m}$, nó nhỏ hơn 36 lần, \qty{0.04}{Pa}, thấp hơn nhiều so với nhiễu \qty{0.6}{Pa}, nên đường thẳng của bài thực hành là đúng.
:::
