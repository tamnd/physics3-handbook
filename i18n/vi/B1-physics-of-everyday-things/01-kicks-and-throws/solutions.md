---
title: Lời giải
source: content/B1-physics-of-everyday-things/01-kicks-and-throws/solutions.md
source_hash: "5a2b2695"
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

::: answer chk:kck-spinning-paths
1. $\hat z \times \vec v = (-v_y, v_x, 0)$, nên số hạng Magnus là $(v/R)\,(-v_y, v_x, 0)$. Nó không có thành phần thẳng đứng, và nó làm quả bóng rẽ sang bên trái của chuyển động.
2. Với RK4, sai số giảm $2^4 = 16$ lần khi bước được chia đôi. Khi đó giá trị thứ hai có sai số $(\qty{40.130}{m} - \qty{40.112}{m})/15 = \qty{0.0012}{m}$.
3. $\theta = e^{10/75{,}4} - 1 = \qty{0.142}{rad}$, tức là $\qty{8.1}{°}$. Đường tròn cho $10/75{,}4 = \qty{0.133}{rad}$, tức là $\qty{7.6}{°}$.
:::

::: answer chk:kck-sports
1. Khi không có không khí, đường đi ở một tốc độ cho trước là một parabol vẫn còn cao ở khung thành: nó chỉ có thể qua hàng rào và ở dưới xà ngang trong một dải góc hẹp. Lực cản làm quả bóng chậm lại sau hàng rào, nên đường đi của nó cong xuống sớm hơn, và một dải góc rộng hơn qua được hàng rào và rơi xuống dưới xà ngang.
2. Độ lượn tăng theo $l^2$, nên $y = \qty{0.5}{m} \times (20/15)^2 = \qty{0.89}{m}$.
3. $v^2 + 2gh = \qty{100}{m^2/s^2} + 2 \times \const{g} \times \qty{2.0}{m} = \qty{139.2}{m^2/s^2}$, và $\tan\theta^* = 10/11{,}80 = 0{,}8475$, nên $\theta^* = \qty{40.3}{°}$.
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
(a) $1/R = \rho k r \omega A/(2mv)$. (b) $1/R = e^{x/L_\mathrm{D}}/R_\mathrm{k}$, với $R_\mathrm{k}$ là bán kính lúc bắt đầu. (c) $y = (L_\mathrm{D}^2/R_\mathrm{k})(e^{x/L_\mathrm{D}} - 1 - x/L_\mathrm{D})$. (d) $\qty{4.64}{m}$, nhiều hơn $\qty{4.14}{m}$ 12 phần trăm.
:::

::: hint exr:kck-tightening
Thay $C_\mathrm{L} = k r\omega/v$ vào @eq:kck-curve-radius. Với (c), lấy tích phân $e^{x/L_\mathrm{D}}/R_\mathrm{k}$ hai lần và xác định hai hằng số tại $x = 0$.
:::

::: answer exr:kck-rk4-simpson
(a) $a_2 = a_3 = f(t_n + h/2)$, và các trọng số cho quy tắc Simpson. (b) Nó cho $h$, $h^2/2$, $h^3/3$ và $h^4/4$, các diện tích chính xác. (c) $h^5/120$, lớn hơn giá trị đúng. (d) Sai số tổng tăng theo $h^4$, độ dốc 4 của đường RK4.
:::

::: solution exr:kck-rk4-simpson
(a) Độ dốc không phụ thuộc vào $v$, nên $a_2 = f(t_n + h/2)$ và $a_3 = f(t_n + h/2)$ là cùng một số, dù mỗi giá trị đạt được với tốc độ nào. Khi đó $a_1 + 2a_2 + 2a_3 + a_4 = f(t_n) + 4 f(t_n + h/2) + f(t_n + h)$, và @eq:kck-rk4 trở thành quy tắc Simpson. (b) Với $t_n = 0$, quy tắc Simpson cho $(h/6)\,[f(0) + 4f(h/2) + f(h)]$. Với $f = 1$ giá trị này là $(h/6) \times 6 = h$. Với $f = t$ nó là $(h/6)(2h + h) = h^2/2$. Với $f = t^2$ nó là $(h/6)(h^2 + h^2) = h^3/3$. Với $f = t^3$ nó là $(h/6)(h^3/2 + h^3) = h^4/4$. Đây là các tích phân từ $0$ đến $h$, nên quy tắc đúng chính xác với mọi đa thức bậc ba. (c) Với $f = t^4$ quy tắc cho $(h/6)(h^4/4 + h^4) = 5h^5/24$, còn tích phân là $h^5/5$. Sai số là $5h^5/24 - h^5/5 = h^5/120$. (d) Mỗi bước có một sai số cỡ $h^5$, và có $T/h$ bước, nên sai số tổng cỡ $T h^4$. Chia đôi $h$ làm nó giảm 16 lần. Trên các trục logarit của @fig:kck-step-error đây là một đường có độ dốc 4, như đường RK4 cho thấy.
:::

::: answer exr:kck-wall-height
(a) $z = Tx - ux^2$. (b) $v_x \le \qty{25.3}{m/s}$. (c) $\theta = \qty{16.1}{°}$, $v_0 = \qty{26.4}{m/s}$, và $\qty{0.99}{s}$. (d) $\qty{2.13}{m}$ ở hàng rào và $\qty{3.48}{m}$ ở vạch cầu môn, trên xà ngang.
:::

::: solution exr:kck-wall-height
(a) Với $t = x/v_x$, $z = x\tan\theta - g x^2/(2v_x^2) = Tx - ux^2$. (b) Qua hàng rào, $9{,}15\,T - 83{,}72\,u \ge 2{,}0$, và dưới xà ngang, $25\,T - 625\,u \le 2{,}44$, với các độ dài tính bằng mét. Nhân bất đẳng thức thứ nhất với $25/9{,}15$: $25\,T \ge 5{,}464 + 228{,}8\,u$. Cả hai chỉ đúng khi $5{,}464 + 228{,}8\,u \le 2{,}44 + 625\,u$, nên $u \ge \qty{7.633e-3}{m^{-1}}$. Khi đó $v_x^2 = g/(2u) \le \qty{642.4}{m^2/s^2}$, và $v_x \le \qty{25.3}{m/s}$. (c) Ở $v_x$ lớn nhất cả hai điều kiện đều là đẳng thức: $u = \qty{7.633e-3}{m^{-1}}$ và $T = (2{,}0 + 83{,}72\,u)/9{,}15 = 0{,}2884$, nên $\theta = \qty{16.1}{°}$ và $v_0 = v_x/\cos\theta = \qty{26.4}{m/s}$. Quả bóng tới vạch cầu môn sau $\qty{25}{m}/(\qty{25.3}{m/s}) = \qty{0.99}{s}$. (d) Ở đây $T = 0{,}2867$ và $v_x = \qty{28.84}{m/s}$, nên $u = \qty{5.896e-3}{m^{-1}}$. Ở hàng rào $z = \qty{2.624}{m} - \qty{0.494}{m} = \qty{2.13}{m}$, và ở vạch cầu môn $z = \qty{7.169}{m} - \qty{3.685}{m} = \qty{3.48}{m}$, trên xà ngang. Khi không có không khí, một cú sút nhanh qua được hàng rào thì cũng đi trên xà ngang. Lực cản làm quả bóng chậm lại sau hàng rào và làm đường đi của nó cong xuống. Vì vậy khi có không khí, cú sút với $\qty{25}{m/s}$ của @sec:kck-sports đi qua trong một dải góc nâng rộng hơn khoảng 12 lần so với khi không có không khí.
:::

::: answer exr:kck-net-clear
(a) $\qty{89.8}{m/s}$; quả bóng rơi cách $\qty{40.5}{m}$, ra ngoài sân. (b) $\qty{52.6}{m/s}$; quả bóng ở độ cao $\qty{0.750}{m}$ tại lưới, dưới mép trên của lưới. (c) Không. Người chơi phải đánh hướng lên, hoặc dùng thêm xoáy xuôi.
:::

::: solution exr:kck-net-clear
(a) Quả bóng được phép rơi $\qty{1.0}{m} - \qty{0.914}{m} = \qty{0.086}{m}$ trước lưới. Việc này mất $t = \sqrt{2 \times \qty{0.086}{m}/\const{g}} = \qty{0.1324}{s}$, nên $v = \qty{11.89}{m}/\qty{0.1324}{s} = \qty{89.8}{m/s}$. Cú rơi $\qty{1.0}{m}$ xuống mặt sân mất $\sqrt{2 \times \qty{1.0}{m}/\const{g}} = \qty{0.4516}{s}$. Quãng rơi tăng theo bình phương của khoảng cách, nên quả bóng rơi ở $\qty{11.89}{m} \times \sqrt{\qty{1.0}{m}/\qty{0.086}{m}} = \qty{40.5}{m}$, xa ngoài cuối sân. (b) Để rơi trong $\qty{23.77}{m}$, $v \le \qty{23.77}{m}/\qty{0.4516}{s} = \qty{52.6}{m/s}$. Ở tốc độ này quả bóng đã rơi $(11{,}89/23{,}77)^2 \times \qty{1.0}{m} = \qty{0.250}{m}$ tại lưới, nên nó ở độ cao $\qty{0.750}{m}$, dưới mép trên của lưới. (c) Với $\qty{40}{m/s}$ quả bóng chạm lưới ở độ cao $\qty{0.567}{m}$. Một cú đánh nằm ngang cần ít nhất $\qty{89.8}{m/s}$ để qua lưới và nhiều nhất $\qty{52.6}{m/s}$ để rơi trong sân, nên không có cú đánh nằm ngang nào được. Người chơi phải đánh quả bóng hướng lên, như các cú đánh của @fig:kck-tennis ở 5 và $\qty{9}{°}$, để quả bóng lên qua lưới rồi rơi vào sân. Xoáy xuôi làm đường đi cong xuống và cho phép cú đánh rời vợt ở một góc cao hơn.
:::

::: answer exr:kck-reverse-swing
(a) Dòng chảy rời phía đường may trước, và vùng xoáy lệch về phía đường may. (b) Về phía nhẵn: lượn ngược. (c) $\qty{0.226}{m}$ về phía nhẵn, so với $\qty{0.679}{m}$ về phía đường may.
:::

::: solution exr:kck-reverse-swing
(a) Chấm ở phía đường may gần phía trước hơn, nên dòng chảy rời phía đó trước. Vùng xoáy rời quả bóng giữa hai chấm, nên nó bị lệch về phía đường may. (b) Không khí trong vùng xoáy bị đẩy về phía đường may, nên theo định luật thứ ba quả bóng bị đẩy theo chiều ngược lại, về phía nhẵn. Đây là lượn ngược, ngược với @fig:kck-cricket. (c) Theo @eq:kck-swing với $\rho A/(4m) = \qty{7.83e-3}{m^{-1}}$ từ @sec:kck-sports, $y = \qty{7.83e-3}{m^{-1}} \times (-0{,}1) \times (\qty{17}{m})^2 = \qty{-0.226}{m}$, về phía nhẵn. Với $C_\mathrm{S} = 0{,}3$, $y = \qty{0.679}{m}$ về phía đường may, lớn gấp ba lần.
:::

::: answer exr:kck-swing-drag
(a) $\mathrm{d}v_x/\mathrm{d}t = -(v/L_\mathrm{D})\,v_x - (v/R)\,v_y$ và $\mathrm{d}v_y/\mathrm{d}t = -(v/L_\mathrm{D})\,v_y + (v/R)\,v_x$. (c) Một đường tròn bán kính $R$; khi $p$ nhỏ, $y = x^2/(2R)$, tức là @eq:kck-swing. (d) $C_\mathrm{S}$ phụ thuộc vào số Reynolds, nên nó thay đổi khi quả bóng chậm lại.
:::

::: hint exr:kck-swing-drag
Vectơ đơn vị vuông góc với $\vec v$, hướng về $+y$, là $(-v_y, v_x)/v$. Với (b), dùng $\mathrm{d}p/\mathrm{d}t = (v_x\,\mathrm{d}v_y/\mathrm{d}t - v_y\,\mathrm{d}v_x/\mathrm{d}t)/v_x^2$; hai số hạng lực cản triệt tiêu nhau. Sau đó chia cho $v_x = \mathrm{d}x/\mathrm{d}t$, và dùng $v/v_x = \sqrt{1 + p^2}$. Với (c), so sánh với độ cong $y''/(1 + y'^2)^{3/2}$ của một đường cong $y(x)$. Với (d), xem dấu của $C_\mathrm{S}$ ở hai bên của số Reynolds tới hạn.
:::

::: answer exr:kck-lab-sidespin
(a) $R = \qty{17.2}{m}$. (b) $y = \qty{0.262}{m} \pm \qty{0.005}{m}$. (c) Đường tròn cho $\qty{0.264}{m}$, nhiều hơn 0,8 phần trăm. (d) $L_\mathrm{D} = \qty{8.66}{m}$ và $v/v_0 = 0{,}707$; độ dịch lớn hơn.
:::

::: solution exr:kck-lab-sidespin
Với bản ghi mẫu, $m = \qty{0.010}{kg}$ và $A = \qty{3.848e-3}{m^2}$. (a) Theo @eq:kck-curve-radius, $R = 2 \times \qty{0.010}{kg}/(\qty{1.2}{kg/m^3} \times 0{,}252 \times \qty{3.848e-3}{m^2}) = \qty{17.19}{m}$. (b) Theo @eq:kck-shift, $y = (\qty{3}{m})^2/(2 \times \qty{17.19}{m}) = \qty{0.262}{m}$. Độ dịch tỉ lệ với $C_\mathrm{L}$, nên độ bất định tương đối của nó là $0{,}005/0{,}252 = 2{,}0$ phần trăm, và $y = \qty{0.262}{m} \pm \qty{0.005}{m}$. (c) Đường tròn cho $R - \sqrt{R^2 - x^2} = \qty{0.264}{m}$, nhiều hơn 0,8 phần trăm, nằm trong giới hạn 6 phần trăm của @sec:kck-magnus với $x < R/3$. (d) Theo @eq:kck-drag-length, $L_\mathrm{D} = 2 \times \qty{0.010}{kg}/(\qty{1.2}{kg/m^3} \times 0{,}5 \times \qty{3.848e-3}{m^2}) = \qty{8.66}{m}$, nên theo @eq:kck-speed-decay quả bóng giữ $e^{-3/8{,}66} = 0{,}707$ tốc độ của nó trên $\qty{3}{m}$. Ở một độ xoáy cố định, $S = \omega r/v$ tăng khi quả bóng chậm lại, nên $C_\mathrm{L}$ tăng và $R$ giảm, và độ dịch lớn hơn $\qty{0.262}{m}$, như với đường xoắn ốc của @sec:kck-spinning-paths. Với quả bóng nhẹ này, tốc độ giảm gần một phần ba, nên hiệu ứng không nhỏ.
:::
