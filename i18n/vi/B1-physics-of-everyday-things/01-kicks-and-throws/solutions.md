---
title: Lời giải
source: content/B1-physics-of-everyday-things/01-kicks-and-throws/solutions.md
source_hash: "8bbcefea"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:kck-ready
1. $R_0 = v_0^2/g = (\qty{20}{m/s})^2/\const{g} = \qty{40.8}{m}$.
2. Ở tốc độ giới hạn, lực cản bằng trọng lượng: $\qty{0.43}{kg} \times \const{g} = \qty{4.22}{N}$.
3. $\hat x \times \hat y = \hat z$ và $\hat z \times \hat x = \hat y$.
4. $v = v_0 e^{-x/L}$.
5. $a = v^2/r = (\qty{10}{m/s})^2/\qty{50}{m} = \qty{2.0}{m/s^2}$, hướng về tâm của đường tròn.
:::

::: answer chk:kck-flight
1. Với cú đánh ngắn, $(10/32{,}4)^2 = 0{,}095$, nhỏ hơn $0{,}13$: mô hình không có không khí đúng tới khoảng 7 phần trăm. Với cú phát bóng, $(70/32{,}4)^2 = 4{,}7$, và mô hình không còn đúng. Cả hai đáp án dùng giá trị mô hình $C_\mathrm{D} = 0{,}5$ của M1.
2. $v_t$ tăng theo $\sqrt m$, nên quả bóng nặng hơn có tốc độ giới hạn gấp đôi.
3. Ở đỉnh, quả bóng chỉ chuyển động theo phương ngang, và tốc độ của nó nhỏ nhất ở đó. Lực cản tăng theo $v^2$, nên nó nhỏ nhất ở đỉnh.
:::

::: answer chk:kck-drag
1. $A = \qty{3.42e-3}{m^2}$ và $L_\mathrm{D} = \qty{55.5}{m}$. Trên $\qty{24}{m}$, quả bóng giữ $e^{-24/55{,}5} = 0{,}65$ tốc độ của nó.
2. $\mathrm{Re} = \qty{1.47e5}{}$, dưới dải từ $\qty{2.2e5}{}$ đến $\qty{3.0e5}{}$: quả bóng ở dưới khủng hoảng.
3. Một bề mặt nhám làm lớp biên chảy rối ở một số Reynolds thấp hơn. Nó chỉ làm giảm lực cản giữa khủng hoảng của quả bóng nhám và khủng hoảng của quả bóng nhẵn. Dưới cả hai khủng hoảng, hai lớp biên đều chảy tầng, và trên cả hai thì chúng đều chảy rối; ở đó độ nhám chỉ thêm ma sát.
:::

::: answer chk:kck-magnus
1. Hướng xuống. Với chuyển động dọc theo $x$ và $z$ hướng lên, xoáy xuôi có $\vec\omega$ dọc theo $+y$, và $\hat y \times \hat x = -\hat z$.
2. $R = L_\mathrm{D}\,C_\mathrm{D}/C_\mathrm{L} = \qty{40}{m} \times 0.5/0.25 = \qty{80}{m}$.
3. $y \approx (\qty{12}{m})^2/(2 \times \qty{60}{m}) = \qty{1.2}{m}$. Đường tròn cho $\qty{1.21}{m}$.
:::

## Bài tập

::: answer exr:kck-womens-shot
(a) $v_t = \qty{129}{m/s}$ và $(v/v_t)^2 = 0{,}0102$. (b) Khoảng 0,8 phần trăm. (c) Có.
:::

::: solution exr:kck-womens-shot
(a) $A = \pi (\qty{0.10}{m})^2/4 = \qty{7.85e-3}{m^2}$. Khi đó $v_t = \sqrt{2 \times \qty{4.0}{kg} \times \const{g}/(\qty{1.2}{kg/m^3} \times 0.5 \times \qty{7.85e-3}{m^2})} = \qty{129}{m/s}$, và $(13/129)^2 = 0{,}0102$. (b) Ở $\qty{45}{°}$, phần mất khoảng $0{,}78 \times 0{,}0102 = 0{,}0080$, tức là 0,8 phần trăm. (c) Tỉ số nhỏ hơn $0{,}13$ rất nhiều, nên mô hình không có không khí đúng tới hơn 1 phần trăm. Độ cao lúc thả quan trọng hơn không khí nhiều.
:::

::: answer exr:kck-volleyball
(a) $L_\mathrm{D} = \qty{26.0}{m}$ và $v_t = \qty{16.0}{m/s}$. (b) $\qty{10.0}{m/s}$. (c) $(v/v_t)^2 = 1{,}57$; không.
:::

::: solution exr:kck-volleyball
(a) $A = \pi (\qty{0.21}{m})^2/4 = \qty{0.03464}{m^2}$, nên $L_\mathrm{D} = 2 \times \qty{0.27}{kg}/(\qty{1.2}{kg/m^3} \times 0.5 \times \qty{0.03464}{m^2}) = \qty{25.98}{m}$, và $v_t = \sqrt{g L_\mathrm{D}} = \qty{15.96}{m/s}$ theo @eq:kck-drag-length-vt. (b) Theo @eq:kck-speed-decay, $v = \qty{20}{m/s} \times e^{-18/25{,}98} = \qty{10.0}{m/s}$: quả bóng mất một nửa tốc độ của nó trên sân. (c) $(20/15{,}96)^2 = 1{,}57$, lớn hơn $0{,}13$ rất nhiều. Lực cản lớn hơn trọng lượng lúc phát bóng, và mô hình không có không khí không còn đúng.
:::

::: answer exr:kck-linear-decay
(a) $\mathrm{d}v/\mathrm{d}x = -b/m$. (b) $v = v_0 - bx/m$; quả bóng dừng ở $x = m v_0/b$. (c) Với lực cản bậc hai, $v$ luôn dương với mọi $x$, nên quả bóng không bao giờ dừng trên một đường nằm ngang.
:::

::: solution exr:kck-linear-decay
(a) Định luật thứ hai của Newton dọc theo đường đi là $m\,\mathrm{d}v/\mathrm{d}t = -bv$. Với $\mathrm{d}v/\mathrm{d}t = v\,\mathrm{d}v/\mathrm{d}x$, nó trở thành $mv\,\mathrm{d}v/\mathrm{d}x = -bv$, nên $\mathrm{d}v/\mathrm{d}x = -b/m$. (b) Hệ số góc không đổi, nên $v = v_0 - bx/m$, và $v = 0$ tại $x = m v_0/b$. (c) Với lực cản bậc hai, $v = v_0 e^{-x/L_\mathrm{D}}$ dương với mọi $x$: tốc độ giảm cùng một hệ số trên mỗi độ dài cản, và không bao giờ bằng không. Không mô hình nào đúng trên toàn bộ khoảng. Khi quả bóng chậm lại, số Reynolds của nó giảm, và dưới $\mathrm{Re}$ gần 1 lực cản trở thành tuyến tính (M1, @mod:drag). Định luật bậc hai mô tả phần nhanh của đường bay, và định luật tuyến tính mô tả phần cuối, chậm.
:::

::: answer exr:kck-crisis-speeds
(a) $\qty{131}{m/s}$, $\qty{43.8}{m/s}$ và $\qty{13.1}{m/s}$. (b) Không quả nào ở các tốc độ của bảng; quả bóng bãi biển chỉ khi nó được ném nhanh hơn $\qty{13.1}{m/s}$. (c) $C_\mathrm{D}$ của nó lúc đầu thấp và nhảy lên khi quả bóng chậm xuống dưới khoảng $\qty{13}{m/s}$.
:::

::: solution exr:kck-crisis-speeds
(a) $v = \mathrm{Re}\,\eta/(\rho d)$. Với $d = \qty{0.040}{m}$, $v = \qty{3.5e5}{} \times \qty{1.8e-5}{Pa.s}/(\qty{1.2}{kg/m^3} \times \qty{0.040}{m}) = \qty{131}{m/s}$. Với $\qty{0.12}{m}$ nó là $\qty{43.8}{m/s}$, và với $\qty{0.40}{m}$ nó là $\qty{13.1}{m/s}$. (b) Quả bóng bàn ở $\qty{10}{m/s}$ và quả tạ ở $\qty{13}{m/s}$ ở xa dưới khủng hoảng. Quả bóng bãi biển ở $\qty{8}{m/s}$ cũng ở dưới khủng hoảng, nhưng một cú ném mạnh đưa nó lên trên $\qty{13.1}{m/s}$. (c) Ở $\qty{16}{m/s}$, quả bóng ở trên khủng hoảng, với một $C_\mathrm{D}$ thấp, gần 0,1 trên đường cong của @fig:kck-drag-crisis. Độ dài cản của nó ngắn, nên nó chậm lại nhanh. Khi tốc độ của nó giảm xuống dưới khoảng $\qty{13}{m/s}$, $C_\mathrm{D}$ tăng về phía 0,4, và quả bóng chậm lại còn nhanh hơn. Mô hình của @eq:kck-speed-decay với một $C_\mathrm{D}$ không mô tả được đường bay này; một mô hình lấy $C_\mathrm{D}$ từ số Reynolds ở mỗi bước thì mô tả được.
:::

::: answer exr:kck-altitude
(a) $L_\mathrm{D} = R = \qty{92.3}{m}$. (b) $\qty{3.38}{m}$, so với $\qty{4.14}{m}$ ở mực nước biển. (c) Khoảng $\qty{0.76}{m}$, về phía đường thẳng của cú sút.
:::

::: solution exr:kck-altitude
(a) Cả hai độ dài tỉ lệ nghịch với $\rho$, nên $L_\mathrm{D} = R = \qty{75.4}{m} \times 1.2/0.98 = \qty{92.33}{m}$. (b) Theo @eq:kck-shift, $y = (\qty{25}{m})^2/(2 \times \qty{92.33}{m}) = \qty{3.38}{m}$. (c) Quả bóng cong ít hơn $\qty{4.14}{m} - \qty{3.38}{m} = \qty{0.76}{m}$ so với điều cầu thủ chờ đợi, nên nó đi qua xa hơn $\qty{0.76}{m}$ về phía đường của cú sút. Trong không khí loãng, một quả bóng cũng giữ được nhiều tốc độ hơn.
:::

::: answer exr:kck-spin-direction
(a) $\hat\omega = (0; -0{,}6; 0{,}8)$ và $\hat\omega \times \hat v = (0; 0{,}8; 0{,}6)$. (b) Phần $-30$ dọc theo $y$ là xoáy ngược; phần $40$ dọc theo $z$ làm quả bóng rẽ sang trái. (c) Sang trái và lên trên; phần hướng lên bằng 0,6 của lực.
:::

::: solution exr:kck-spin-direction
(a) $|\vec\omega| = \sqrt{30^2 + 40^2}\ \mathrm{rad/s} = \qty{50}{rad/s}$, nên $\hat\omega = (0; -0{,}6; 0{,}8)$, và $\hat v = (1; 0; 0)$. Tích có hướng là $(\omega_y v_z - \omega_z v_y;\ \omega_z v_x - \omega_x v_z;\ \omega_x v_y - \omega_y v_x) = (0; 0{,}8; 0{,}6)$. (b) Thành phần xoáy dọc theo $-y$ làm đỉnh quả bóng chuyển động về phía sau: đây là xoáy ngược, và $(-\hat y) \times \hat x = \hat z$ nâng quả bóng lên. Thành phần xoáy dọc theo $+z$ làm mặt trước của quả bóng quay sang trái, và $\hat z \times \hat x = \hat y$ đẩy nó sang trái. (c) Lực có hướng $(0; 0{,}8; 0{,}6)$: 0,8 độ lớn của nó tác dụng sang trái và 0,6 tác dụng lên trên. Trục quay vuông góc với $\vec v$, nên $|\hat\omega \times \hat v| = 1$.
:::

::: answer exr:kck-topspin
(a) $R = \qty{11.9}{m}$. (b) $\qty{0.314}{m}$. (c) $\qty{0.368}{m}$. (d) Xoáy xuôi kéo một quả bóng nhanh xuống mặt bàn.
:::

::: solution exr:kck-topspin
(a) $A = \qty{1.2566e-3}{m^2}$, nên $R = 2 \times \qty{0.0027}{kg}/(\qty{1.2}{kg/m^3} \times 0.3 \times \qty{1.2566e-3}{m^2}) = \qty{11.94}{m}$. (b) $y = (\qty{2.74}{m})^2/(2 \times \qty{11.94}{m}) = \qty{0.314}{m}$, hướng xuống, vì xoáy xuôi đẩy quả bóng xuống. Đường tròn cho $\qty{0.319}{m}$. (c) Thời gian đi qua bàn là $\qty{2.74}{m}/(\qty{10}{m/s}) = \qty{0.274}{s}$, và trọng lực cho $\tfrac12 g t^2 = \qty{0.368}{m}$. (d) Lực Magnus làm độ rơi gần gấp đôi. Một quả bóng được đánh mạnh và thẳng sẽ bay qua khỏi cuối bàn; với xoáy xuôi, nó cong xuống và rơi trên bàn.
:::

::: answer exr:kck-bend-aim
(a) $R = \qty{66.7}{m}$ và $C_\mathrm{L} = 0{,}283$. (b) Đường tròn cho $\qty{3.07}{m}$, nhiều hơn 2 phần trăm. (c) $S$ gần 0,2, khoảng 7 vòng một giây.
:::

::: hint exr:kck-bend-aim
Giải @eq:kck-shift để tìm $R$, rồi @eq:kck-curve-radius để tìm $C_\mathrm{L}$. Với (c), vẽ một đường thẳng qua hai giá trị ống khí động của @sec:kck-magnus, $C_\mathrm{L} \approx 0{,}1$ ở $S = 0{,}1$ và $0{,}25$ ở $S \approx 0{,}18$, và đọc $S$ ở $C_\mathrm{L}$ của bạn. Khi đó $\omega = Sv/r$.
:::

::: answer exr:kck-tightening
(a) $1/R = \rho k r \omega A/(2mv)$. (b) $1/R = e^{x/L_\mathrm{D}}/R_0$, với $R_0$ là bán kính lúc bắt đầu. (c) $y = (L_\mathrm{D}^2/R_0)(e^{x/L_\mathrm{D}} - 1 - x/L_\mathrm{D})$. (d) $\qty{4.64}{m}$, nhiều hơn $\qty{4.14}{m}$ 12 phần trăm.
:::

::: hint exr:kck-tightening
Thay $C_\mathrm{L} = k r\omega/v$ vào @eq:kck-curve-radius. Với (c), lấy tích phân $e^{x/L_\mathrm{D}}/R_0$ hai lần và xác định hai hằng số tại $x = 0$.
:::
