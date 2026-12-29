---
title: Lời giải
source: content/S15-energy-momentum-and-rotation/11-rolling-and-inertia/solutions.md
source_hash: "33e059c4"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:moi-ready
1. Lực tác dụng vuông góc, nên cánh tay đòn của nó là cả đoạn \qty{0.25}{m}. Theo @eq:trq-torque, $\tau = \qty{12}{N} \times \qty{0.25}{m} = \qty{3.0}{N m}$.
2. Theo @eq:rot-speed, vành chuyển động với tốc độ $v = \qty{4.0}{rad/s} \times \qty{0.30}{m} = \qty{1.2}{m/s}$. Theo @eq:rot-tangential, gia tốc tiếp tuyến của vành là $a_t = \qty{2.0}{rad/s^2} \times \qty{0.30}{m} = \qty{0.60}{m/s^2}$.
3. Toàn bộ thế năng mà hòn đá mất đi trở thành động năng, nên $K = m g h = \qty{0.50}{kg} \times \qty{9.81}{m/s^2} \times \qty{0.80}{m} = \qty{3.92}{J}$. Khi đó $\frac{1}{2} m v^2 = m g h$ cho $v = \sqrt{2 g h} = \qty{3.96}{m/s}$.
4. Theo @eq:snd-second-law, $a = \qty{6.0}{N}/\qty{2.0}{kg} = \qty{3.0}{m/s^2}$.
5. Nghiệm dương của $x^2 = 0{,}36$ là $x = 0{,}60$. Với $3x^2 = 12$, chia cả hai vế cho 3 để được $x^2 = 4$, nên $x = 2{,}0$.
:::

::: answer chk:moi-mass-and-place
1. Theo @eq:moi-point, $I = \qty{0.20}{kg} \times (\qty{0.50}{m})^2 = \qty{0.050}{kg m^2}$.
2. Khoảng cách tăng gấp đôi, và nó được tính theo bình phương trong $m r^2$. Vì vậy mômen quán tính tăng $2^2 = 4$ lần, lên \qty{0.20}{kg m^2}.
3. Theo @eq:moi-sum, $I = 2{,}0 \times 0{,}10^2 + 1{,}0 \times 0{,}20^2 + 0{,}50 \times 0^2 = 0{,}020 + 0{,}040 + 0 = \qty{0.060}{kg m^2}$. Vật nằm trên trục không góp gì.
4. Đối với trục ở giữa, $I = \qty{0.18}{kg m^2}$, nên $\alpha = \tau/I = \qty{0.090}{N m}/\qty{0.18}{kg m^2} = \qty{0.50}{rad/s^2}$. Đối với trục ở một đầu, $I = \qty{0.36}{kg m^2}$, và gia tốc góc chỉ bằng một nửa, \qty{0.25}{rad/s^2}.
5. Cây sào dài và nhẹ giúp nhiều hơn. Khối lượng của nó nằm xa sợi dây, nên nó có mômen quán tính lớn hơn đối với sợi dây. Khi đó cùng một mômen lực gây ra gia tốc góc nhỏ hơn. Người đi trên dây có thêm thời gian để lấy lại thăng bằng.
:::

::: answer chk:moi-shapes
1. Theo @tbl:moi-shapes, $I = \frac{1}{2} m r^2 = \frac{1}{2} \times \qty{4.0}{kg} \times (\qty{0.20}{m})^2 = \qty{0.080}{kg m^2}$.
2. $I = \frac{2}{5} m r^2 = \frac{2}{5} \times \qty{6.0}{kg} \times (\qty{0.11}{m})^2 = \qty{0.02904}{kg m^2}$, khoảng \qty{0.029}{kg m^2}.
3. Đối với trung điểm, $I = \frac{1}{12} \times \qty{0.50}{kg} \times (\qty{1.2}{m})^2 = \qty{0.060}{kg m^2}$. Đối với một đầu, $I = \frac{1}{3} \times \qty{0.50}{kg} \times (\qty{1.2}{m})^2 = \qty{0.24}{kg m^2}$, lớn gấp bốn lần.
4. Với cùng $m r^2$, thứ tự của $I$ là thứ tự của $I/(m r^2)$. Vậy thứ tự là vòng (1), quả cầu rỗng thành mỏng (0,67), đĩa đặc (0,5) và quả cầu đặc (0,4).
5. $I = \frac{1}{2} m r^2$ tăng theo $r^2$, nên bán kính gấp đôi cho mômen quán tính gấp bốn. $I/(m r^2)$ vẫn bằng 0,5, vì khối lượng phân bố theo cùng một cách.
:::

::: answer chk:moi-second-law
1. Theo @eq:moi-second-law, $\alpha = \qty{0.60}{N m}/\qty{0.040}{kg m^2} = \qty{15}{rad/s^2}$.
2. Mômen quán tính gấp đôi thì gia tốc góc chỉ bằng một nửa, \qty{7.5}{rad/s^2}.
3. $I = \frac{1}{2} \times \qty{2.0}{kg} \times (\qty{0.10}{m})^2 = \qty{0.010}{kg m^2}$. Lấy chiều quay của bánh xe là dương. Mômen của lực ma sát ngược với chiều quay, nên $\alpha = \qty{-0.050}{N m}/\qty{0.010}{kg m^2} = \qty{-5.0}{rad/s^2}$, và bánh xe quay chậm dần.
4. Vật tăng tốc hướng xuống, nên hợp lực tác dụng lên nó hướng xuống. Vì vậy trọng lượng $m g$ của nó phải lớn hơn lực căng $F_T$.
5. Vòng có $I = m R^2 = \qty{1.0}{kg} \times (\qty{0.10}{m})^2 = \qty{0.010}{kg m^2}$, nên $I/R^2 = \qty{1.0}{kg}$. Theo @eq:moi-pulley, $a = 0{,}20 \times \qty{9.81}{m/s^2}/(0{,}20 + 1{,}0) = \qty{1.64}{m/s^2}$. Giá trị này nhỏ hơn \qty{2.80}{m/s^2}, vì vòng có toàn bộ khối lượng ở vành.
:::

::: answer chk:moi-rolling
1. Theo @eq:moi-rolling, $\omega = v/r = \qty{6.0}{m/s}/\qty{0.30}{m} = \qty{20}{rad/s}$. Điểm ở đỉnh chuyển động với tốc độ $2v = \qty{12}{m/s}$.
2. Theo @eq:moi-krot, $K_\text{rot} = \frac{1}{2} \times \qty{0.020}{kg m^2} \times (\qty{10}{rad/s})^2 = \qty{1.0}{J}$.
3. Quả cầu rỗng thành mỏng có $I/(m r^2) = 2/3$. Theo @eq:moi-rolling-speed, $v = \sqrt{2 \times \qty{9.81}{m/s^2} \times \qty{0.50}{m}/(1 + 2/3)} = \qty{2.43}{m/s}$.
4. Quả cầu thắng, vì tỉ số $I/(m r^2)$ của nó là 0,4, nhỏ hơn tỉ số 0,5 của trụ. Khối lượng gấp đôi không thay đổi gì, vì khối lượng triệt tiêu trong @eq:moi-slope-a. Chỉ cách khối lượng phân bố là có ảnh hưởng.
5. Với $I/(m r^2) = 1$, phần quay bằng phần của chuyển động của tâm. Vì vậy một nửa động năng là động năng quay.
:::

::: answer chk:moi-race-lab
1. Nhấc thước lên thì cả hai vật xuất phát cùng một lúc. Khi đó cuộc đua cho thứ tự mà không cần đồng hồ, và sai lệch lúc xuất phát như nhau với cả hai vật.
2. Theo @eq:moi-lab-ratio, $I/(m r^2) = \qty{9.81}{m/s^2} \times 0{,}100 \times (\qty{1.95}{s})^2/(2 \times \qty{1.20}{m}) - 1 = 1{,}55 - 1 = 0{,}55$. Giá trị này hơi lớn hơn 0,5 của trụ đặc.
3. Một khung hình kéo dài $1/30$ giây, tức \qty{0.033}{s}. Lúc xuất phát và lúc về đích đều có thể lệch một khung hình, nên một thời gian có thể lệch tới \qty{0.07}{s}.
4. Như với vòng dày, $I/(m r^2) = \frac{1}{2}(1 + (38/60)^2) = \frac{1}{2}(1 + 0{,}401) = 0{,}70$. Giá trị này nhỏ hơn 0,9 của lon rỗng, nên cuộn băng dính thắng lon rỗng.
5. Vật và tấm ván hơi bị ép lại ở chỗ chúng chạm nhau, và không khí cản vật, mạnh nhất với lon rỗng nhẹ. Cả hai mất mát này đều làm mỗi thời gian dài hơn một chút. Trong lon đầy, đồ uống cũng quay một chút.
:::

## Bài tập

::: answer exr:moi-three-masses
(a) \qty{0.224}{kg m^2}; (b) \qty{0.080}{kg m^2}; (c) quanh trục đi qua A, khó hơn 2,8 lần.
:::

::: solution exr:moi-three-masses
Mỗi vật góp $m r^2$, trong đó $r$ là khoảng cách từ vật tới trục, @eq:moi-sum.

(a) Vật ở A nằm trên trục và không góp gì. Vật ở B cách trục \qty{0.40}{m}, còn vật ở C cách trục \qty{0.80}{m}. Vậy $I_A = 0{,}60 \times 0{,}40^2 + 0{,}20 \times 0{,}80^2 = 0{,}096 + 0{,}128 = \qty{0.224}{kg m^2}$.

(b) Bây giờ vật ở B không góp gì, còn các vật ở A và C đều cách trục \qty{0.40}{m}. Vậy $I_B = 0{,}30 \times 0{,}40^2 + 0{,}20 \times 0{,}40^2 = 0{,}048 + 0{,}032 = \qty{0.080}{kg m^2}$.

(c) Quanh trục đi qua A, thanh khó quay hơn, theo thừa số $0{,}224/0{,}080 = 2{,}8$. Với trục qua A, vật nặng ở B và vật ở C đều ở xa trục. Kiểm tra: cả hai giá trị đều nhỏ hơn $\qty{1.1}{kg} \times (\qty{0.80}{m})^2$, giá trị lớn nhất mà các vật này có thể cho.
:::

::: answer exr:moi-sliding-weights
(a) \qty{0.0080}{kg m^2} và \qty{25}{rad/s^2}; (b) \qty{0.20}{kg m^2} và \qty{1.0}{rad/s^2}; (c) cách xếp có các quả nặng ở hai đầu; (d) khoảng cách được tính theo bình phương trong $m r^2$.
:::

::: solution exr:moi-sliding-weights
(a) Mỗi quả nặng cách trục \qty{0.10}{m}, nên $I = 2 \times \qty{0.40}{kg} \times (\qty{0.10}{m})^2 = \qty{0.0080}{kg m^2}$. Theo @eq:moi-second-law, $\alpha = \qty{0.20}{N m}/\qty{0.0080}{kg m^2} = \qty{25}{rad/s^2}$, ngược chiều kim đồng hồ khi nhìn từ trên xuống.

(b) Các quả nặng được giữ ở hai đầu, nên thanh là vật rắn, và $I$ không đổi trong lúc động cơ làm thanh quay. Bây giờ $I = 2 \times \qty{0.40}{kg} \times (\qty{0.50}{m})^2 = \qty{0.20}{kg m^2}$, và $\alpha = \qty{0.20}{N m}/\qty{0.20}{kg m^2} = \qty{1.0}{rad/s^2}$.

(c) Khi các quả nặng ở hai đầu, mômen quán tính lớn hơn. Khi đó cùng một mômen lực gây ra gia tốc góc nhỏ hơn, nên cách xếp này khó quay hơn.

(d) Mỗi quả nặng góp $m r^2$, và $r$ được tính theo bình phương. Khoảng cách gấp năm cho mômen quán tính gấp $5^2 = 25$, dù khối lượng vẫn như cũ.
:::

::: answer exr:moi-table-bodies
(a) \qty{0.25}{kg m^2}; (b) \qty{0.0035}{kg m^2}; (c) \qty{0.0125}{kg m^2} đối với trung điểm và \qty{0.050}{kg m^2} đối với một đầu.
:::

::: solution exr:moi-table-bodies
(a) Với đĩa đặc, $I = \frac{1}{2} m r^2 = \frac{1}{2} \times \qty{8.0}{kg} \times (\qty{0.25}{m})^2 = \qty{0.25}{kg m^2}$.

(b) Với quả cầu rỗng thành mỏng, $I = \frac{2}{3} m r^2 = \frac{2}{3} \times \qty{0.43}{kg} \times (\qty{0.11}{m})^2 = \qty{0.00347}{kg m^2}$, khoảng \qty{0.0035}{kg m^2}.

(c) Đối với trung điểm, $I = \frac{1}{12} m L^2 = \frac{1}{12} \times \qty{0.15}{kg} \times (\qty{1.00}{m})^2 = \qty{0.0125}{kg m^2}$. Đối với một đầu, $I = \frac{1}{3} m L^2 = \qty{0.050}{kg m^2}$, lớn gấp bốn lần. Kiểm tra: quả bóng đá nhẹ và nhỏ có mômen quán tính nhỏ nhất, còn bàn xoay gốm nặng và rộng có mômen quán tính lớn nhất.
:::

::: answer exr:moi-bicycle-wheel
(a) Khoảng \qty{0.13}{kg m^2}; (b) khoảng \qty{0.0076}{kg m^2}; (c) khoảng 6 phần trăm, nên ước lượng ở câu (a) là hợp lí.
:::

::: solution exr:moi-bicycle-wheel
(a) Coi là một vòng mỏng, vành và lốp cho $I \approx m r^2 = \qty{1.2}{kg} \times (\qty{0.33}{m})^2 = \qty{0.13}{kg m^2}$.

(b) Mỗi nan hoa là một thanh quay quanh một đầu, với $I = \frac{1}{3} m L^2$. 36 nan hoa cho $36 \times \frac{1}{3} \times \qty{0.0070}{kg} \times (\qty{0.30}{m})^2 = \qty{0.0076}{kg m^2}$.

(c) Các nan hoa thêm vào $0{,}0076/0{,}13$, khoảng 6 phần trăm, nên cả bánh xe có khoảng \qty{0.14}{kg m^2}. Khối lượng các nan hoa vào khoảng một phần năm khối lượng của vành, nhưng phần lớn khối lượng của chúng ở gần trục hơn. Moay ơ ở sát trục quay và còn góp ít hơn nữa. Vì vậy ước lượng bằng vòng mỏng ở câu (a) là hợp lí, chỉ hơi nhỏ một chút.
:::

::: answer exr:moi-roundabout
(a) \qty{225}{kg m^2} và \qty{90}{N m}; (b) \qty{0.40}{rad/s^2}; (c) \qty{5.6}{s}; (d) \qty{2.24}{rad/s}, ngược chiều kim đồng hồ khi nhìn từ trên xuống, và \qty{3.4}{m/s}.
:::

::: solution exr:moi-roundabout
(a) Theo @tbl:moi-shapes, $I = \frac{1}{2} m r^2 = \frac{1}{2} \times \qty{200}{kg} \times (\qty{1.5}{m})^2 = \qty{225}{kg m^2}$. Lực đẩy hướng dọc theo vành, vuông góc với bán kính, nên cánh tay đòn của nó là \qty{1.5}{m}. Mômen của lực đẩy là $\tau = \qty{60}{N} \times \qty{1.5}{m} = \qty{90}{N m}$, dương vì nó tác dụng ngược chiều kim đồng hồ.

(b) Theo @eq:moi-second-law, $\alpha = \qty{90}{N m}/\qty{225}{kg m^2} = \qty{0.40}{rad/s^2}$.

(c) Một vòng là $2\pi$ rad. Xuất phát từ trạng thái nghỉ, @eq:rot-theta-t cho $2\pi = \frac{1}{2}\alpha t^2$, nên $t = \sqrt{4\pi/\alpha} = \sqrt{12{,}6/0{,}40}\ \mathrm{s} = \qty{5.6}{s}$.

(d) Theo @eq:rot-omega-t, $\omega = \alpha t = \qty{0.40}{rad/s^2} \times \qty{5.60}{s} = \qty{2.24}{rad/s}$. Theo @eq:rot-speed, vành chuyển động với tốc độ $v = \omega r = \qty{2.24}{rad/s} \times \qty{1.5}{m} = \qty{3.4}{m/s}$. Vì vậy lúc cuối người đẩy phải chạy nhanh. Kiểm tra: @eq:rot-omega2 cho $\omega^2 = 2 \times 0{,}40 \times 2\pi = 5{,}03$, nên lại có $\omega = \qty{2.24}{rad/s}$.
:::

::: answer exr:moi-wheel-data
(b) \qty{2.54e-3}{kg m^2}; \qty{2.47e-3}{kg m^2} và \qty{2.52e-3}{kg m^2}, với giá trị trung bình \qty{2.5e-3}{kg m^2}; (c) 2,6 lần; (d) khoảng \qty{2.8}{m/s^2}.
:::

::: solution exr:moi-wheel-data
(a) @eq:moi-pulley cho $m g = (m + I/R^2)\,a$. Chia cả hai vế cho $a$, ta được $m g/a = m + I/R^2$. Vậy $I/R^2 = m(g/a - 1)$, và $I = m R^2 (g/a - 1)$.

(b) Với \qty{0.10}{kg}, $g/a = 9{,}81/0{,}88 = 11{,}15$. Khi đó $I = \qty{0.10}{kg} \times (\qty{0.050}{m})^2 \times 10{,}15 = \qty{2.54e-3}{kg m^2}$. Theo cùng cách, vật \qty{0.20}{kg} cho $g/a = 5{,}95$ và $I = \qty{2.47e-3}{kg m^2}$. Vật \qty{0.30}{kg} cho $g/a = 4{,}36$ và $I = \qty{2.52e-3}{kg m^2}$. Giá trị trung bình là \qty{2.51e-3}{kg m^2}, khoảng \qty{2.5e-3}{kg m^2}. Ba giá trị khớp nhau trong khoảng 3 phần trăm, nên mô hình của @eq:moi-pulley phù hợp với các số đọc.

(c) Gia tốc tăng từ 0,88 lên \qty{2.25}{m/s^2}, tức là tăng gấp 2,6 lần. Trọng lượng $m g$ tăng gấp ba, nhưng nó cũng phải làm bánh xe tăng tốc. Bánh xe đóng vai trò một khối lượng thêm $I/R^2 = \qty{1.0}{kg}$ không đổi. Vì vậy toàn bộ khối lượng cần làm tăng tốc tăng ít hơn nhiều so với ba lần. Trên @fig:moi-exr-wheel-data, các điểm nằm dưới đường nét đứt.

(d) Với $I/R^2 = \qty{1.00}{kg}$, @eq:moi-pulley cho $a = 0{,}40 \times \qty{9.81}{m/s^2}/(0{,}40 + 1{,}00) = \qty{2.79}{m/s^2}$, khoảng \qty{2.8}{m/s^2}.
:::

::: answer exr:moi-bowling-ball
(a) \qty{2.90}{m/s} và \qty{26.4}{rad/s}; (b) \qty{41.2}{J}, gồm \qty{29.4}{J} cho chuyển động của tâm và \qty{11.8}{J} cho chuyển động quay; (c) 0,286 với quả bóng; 0,333 với đĩa và 0,500 với vòng; thứ tự là vòng, đĩa, quả bóng.
:::

::: solution exr:moi-bowling-ball
(a) Quả cầu đặc có $I/(m r^2) = 0{,}4$. Theo @eq:moi-rolling-speed, $v = \sqrt{2 \times \qty{9.81}{m/s^2} \times \qty{0.60}{m}/1{,}4} = \qty{2.90}{m/s}$. Theo @eq:moi-rolling, $\omega = v/r = \qty{2.90}{m/s}/\qty{0.11}{m} = \qty{26.4}{rad/s}$.

(b) Cơ năng được bảo toàn, nên $K = m g h = \qty{7.0}{kg} \times \qty{9.81}{m/s^2} \times \qty{0.60}{m} = \qty{41.2}{J}$. Chuyển động của tâm có $\frac{1}{2} m v^2 = \frac{1}{2} \times \qty{7.0}{kg} \times (\qty{2.90}{m/s})^2 = \qty{29.4}{J}$. Quả bóng có $I = 0{,}4 \times \qty{7.0}{kg} \times (\qty{0.11}{m})^2 = \qty{0.0339}{kg m^2}$. Vậy theo @eq:moi-krot, $K_\text{rot} = \frac{1}{2} \times \qty{0.0339}{kg m^2} \times (\qty{26.4}{rad/s})^2 = \qty{11.8}{J}$. Kiểm tra: $29{,}4 + 11{,}8 = \qty{41.2}{J}$.

(c) Phần quay bằng $I/(m r^2)$ nhân với phần của tâm. Vì vậy tỉ lệ của nó trong toàn bộ động năng là $I/(m r^2)$ chia cho $1 + I/(m r^2)$. Quả bóng có $0{,}4/1{,}4 = 0{,}286$, đĩa có $0{,}5/1{,}5 = 0{,}333$, còn vòng có $1/2 = 0{,}500$. Vòng dành tỉ lệ lớn nhất cho chuyển động quay, tiếp theo là đĩa, rồi đến quả bóng.
:::

::: answer exr:moi-pipe-race
(a) $1 + I/(m r^2) \ge 1$, nên $a \le g\sin\theta$, và dấu bằng chỉ xảy ra khi $I = 0$; (b) trụ đặc \qty{0.910}{m/s^2} và \qty{2.10}{s}, ống \qty{0.683}{m/s^2} và \qty{2.42}{s}; (c) \qty{1.50}{m}; (d) tỉ lệ bằng 0,75 với mọi tấm ván.
:::

::: hint exr:moi-pipe-race
Với câu (c) và (d), cả hai vật cùng bắt đầu từ trạng thái nghỉ. Vì vậy ở mọi thời điểm, chúng đã lăn trong cùng một khoảng thời gian, và mỗi quãng đường là $\frac{1}{2} a t^2$.
:::

::: solution exr:moi-pipe-race
(a) Mômen quán tính không bao giờ âm, còn $m r^2$ dương. Vì vậy $1 + I/(m r^2) \ge 1$, và @eq:moi-slope-a cho $a \le g\sin\theta$. Hai gia tốc chỉ bằng nhau khi $I = 0$, với một khối trượt không ma sát và không quay. Mọi vật lăn đều dành một phần năng lượng cho chuyển động quay, nên tăng tốc chậm hơn.

(b) Góc đo bằng độ, nên $\sin 8{,}0° = 0{,}1392$ và $g\sin\theta = \qty{1.365}{m/s^2}$. Trụ đặc có $I/(m r^2) = 0{,}5$, nên $a = 1{,}365/1{,}5 = \qty{0.910}{m/s^2}$. Ống thành mỏng có tỉ số bằng 1, nên $a = 1{,}365/2 = \qty{0.683}{m/s^2}$. Với $t = \sqrt{2L/a}$, trụ mất $\sqrt{4{,}0/0{,}910}\ \mathrm{s} = \qty{2.10}{s}$, còn ống mất $\sqrt{4{,}0/0{,}683}\ \mathrm{s} = \qty{2.42}{s}$. Trụ thắng, sớm hơn \qty{0.32}{s}.

(c) Trụ tới chân ván ở thời điểm $t^2 = 2L/a_\text{cyl}$. Khi đó ống đã lăn được $d = \frac{1}{2} a_\text{pipe} t^2 = L\,a_\text{pipe}/a_\text{cyl} = \qty{2.0}{m} \times 0{,}75 = \qty{1.50}{m}$. Nó vẫn còn cách chân ván \qty{0.50}{m}.

(d) Từ câu (c), $d/L = a_\text{pipe}/a_\text{cyl}$. Theo @eq:moi-slope-a, $g\sin\theta$ triệt tiêu trong tỉ số này, và $d/L = (1 + 0{,}5)/(1 + 1) = 0{,}75$. Vậy tỉ lệ này chỉ phụ thuộc vào $I/(m r^2)$ của hai vật, không phụ thuộc vào chiều dài hay góc nghiêng của tấm ván.
:::

::: answer exr:moi-lab-frames
(a) \qty{0.0083}{s}; (b) 240 khung hình; (c) \qty{0.017}{s}, tức khoảng 0,8 phần trăm của \qty{2.0}{s}.
:::

::: solution exr:moi-lab-frames
(a) Một khung hình kéo dài $1/120$ giây, tức \qty{0.0083}{s}. Đây là một phần tư của \qty{0.033}{s}, thời gian của một khung hình ở 30 khung hình mỗi giây.

(b) Video có $120 \times 2{,}0 = 240$ khung hình trong lần chạy \qty{2.0}{s}.

(c) Lúc xuất phát và lúc về đích đều có thể lệch một khung hình, nên một thời gian có thể lệch $2 \times \qty{0.0083}{s} = \qty{0.017}{s}$. So với lần chạy, mức lệch này là $0{,}017/2{,}0 = 0{,}008$, tức khoảng 0,8 phần trăm.
:::

::: answer exr:moi-lab-hollow-ball
(a) \qty{2.17}{s}; (b) \qty{2.20}{s} và 0,71, hơi lớn hơn 0,67 của bảng; (c) khoảng \qty{0.19}{m}.
:::

::: solution exr:moi-lab-hollow-ball
(a) Theo @tbl:moi-shapes, quả cầu rỗng thành mỏng có $I/(m r^2) = 2/3$. Với $g\sin\theta = \qty{9.81}{m/s^2} \times 0{,}0867 = \qty{0.850}{m/s^2}$, @eq:moi-slope-a cho $a = 0{,}850/(1 + 2/3) = \qty{0.510}{m/s^2}$. Xuất phát từ trạng thái nghỉ, $d = \frac{1}{2} a t^2$, nên $t = \sqrt{2 \times \qty{1.20}{m}/\qty{0.510}{m/s^2}} = \qty{2.17}{s}$.

(b) Thời gian trung bình là $(2{,}20 + 2{,}23 + 2{,}17)/3 = \qty{2.20}{s}$. Khi đó @eq:moi-lab-ratio cho $I/(m r^2) = 0{,}850 \times 2{,}20^2/(2 \times 1{,}20) - 1 = 0{,}71$. Giá trị này lớn hơn 0,67 của bảng khoảng 7 phần trăm. Quả bóng chỉ có khối lượng \qty{20}{g}, nên lực cản của không khí làm nó chậm lại, như với lon rỗng ở @sec:moi-race-lab. Lực cản lăn nhỏ cũng làm mỗi thời gian dài hơn một chút.

(c) Quả cầu đặc có $a = 0{,}850/1{,}4 = \qty{0.607}{m/s^2}$. Hai quả lăn trong cùng một thời gian, nên quãng đường của chúng tỉ lệ với gia tốc. Khi quả cầu đặc lăn được \qty{1.20}{m}, quả bóng rỗng lăn được $\qty{1.20}{m} \times 0{,}510/0{,}607 = \qty{1.01}{m}$. Vậy nó ở sau khoảng \qty{0.19}{m}.
:::

::: answer exr:moi-lab-tape
(a) 0,74 với cuộn mới và 0,93 với cuộn cũ; (b) \qty{2.22}{s} và \qty{2.33}{s}; (c) \qty{2.32}{s}. Hai thời gian chênh nhau chưa tới một khung hình, nên video không phân biệt được chúng.
:::

::: solution exr:moi-lab-tape
(a) Với vòng dày, $I/(m r^2) = \frac{1}{2}(1 + r_\text{in}^2/r^2)$, với bán kính ngoài $r$, như ở @sec:moi-race-lab. Cuộn mới cho $\frac{1}{2}(1 + (38/55)^2) = \frac{1}{2}(1 + 0{,}477) = 0{,}74$. Cuộn cũ cho $\frac{1}{2}(1 + (38/41)^2) = \frac{1}{2}(1 + 0{,}859) = 0{,}93$. Phần lớn băng dính của cuộn cũ ở gần bán kính ngoài, nên cuộn cũ gần giống một vòng mỏng.

(b) Theo @eq:moi-slope-a, cuộn mới có $a = 0{,}850/1{,}74 = \qty{0.489}{m/s^2}$. Khi đó $t = \sqrt{2 \times 1{,}20/0{,}489}\ \mathrm{s} = \qty{2.22}{s}$. Cuộn cũ có $a = 0{,}850/1{,}93 = \qty{0.441}{m/s^2}$ và $t = \qty{2.33}{s}$.

(c) Lon rỗng có $a = 0{,}850/1{,}9 = \qty{0.447}{m/s^2}$ và $t = \qty{2.32}{s}$. Nó đi trước cuộn cũ khoảng \qty{0.02}{s}. Mức này nhỏ hơn một khung hình \qty{0.033}{s}, và một thời gian có thể lệch tới \qty{0.07}{s}. Vậy video không phân biệt được cuộn cũ với lon rỗng.
:::

::: answer exr:moi-lab-errors
(a) Xem lời giải; (b) $k = 1{,}06$, và nó tăng khoảng 0,05; (c) $k$ tăng 0,032. (d) Sai số của thời gian ảnh hưởng gấp đôi.
:::

::: hint exr:moi-lab-errors
Viết @eq:moi-lab-ratio dưới dạng $1 + k = g\sin\theta\, t^2/(2 d)$. Khi $t$ thay đổi một chút theo tỉ lệ $\Delta t/t$, $t^2$ thay đổi khoảng gấp đôi tỉ lệ đó.
:::

::: solution exr:moi-lab-errors
(a) Từ @eq:moi-lab-ratio, $1 + k = g\sin\theta\, t^2/(2 d)$, nên $1 + k$ tăng tỉ lệ với $t^2$. Khi $t$ tăng tới $t + \Delta t$, bình phương tăng tới $t^2 + 2t\Delta t + (\Delta t)^2$. Với $\Delta t$ nhỏ, số hạng cuối rất nhỏ, nên $t^2$ tăng theo tỉ lệ $2\Delta t/t$. Khi đó $1 + k$ tăng theo cùng tỉ lệ, và $k$ tăng khoảng $(1 + k) \times 2\Delta t/t$.

(b) Với \qty{2.41}{s}, $k = 0{,}850 \times 2{,}41^2/(2 \times 1{,}20) - 1 = 2{,}057 - 1 = 1{,}06$. Với \qty{2.44}{s}, $k = 0{,}850 \times 2{,}44^2/2{,}40 - 1 = 1{,}11$. Vậy $k$ tăng khoảng 0,05. Quy tắc ở câu (a) cho $2{,}06 \times 2 \times 0{,}03/2{,}41 = 0{,}05$, như nhau.

(c) Vì $\sin\theta = h/L$, giá trị $g\sin\theta$ tăng tỉ lệ với $h$. Độ cao \qty{132}{mm} lớn hơn \qty{130}{mm} 1,5 phần trăm. Vậy $1 + k$ tăng từ 2,057 lên $2{,}057 \times 132/130 = 2{,}089$, và $k$ tăng 0,032, lên 1,09.

(d) Theo câu (a), sai lệch 1 phần trăm ở thời gian làm $1 + k$ thay đổi 2 phần trăm. Theo câu (c), sai lệch 1 phần trăm ở độ cao chỉ làm $1 + k$ thay đổi 1 phần trăm. Vậy sai số của thời gian ảnh hưởng gấp đôi, vì thời gian có mặt dưới dạng bình phương.
:::

::: answer exr:moi-mis-tyre
(a) \qty{66.7}{rad/s}; (b) \qty{40}{m/s} ở đỉnh và bằng không ở đáy; (c) \qty{28.3}{m/s}; (d) đáy, phía trước, đỉnh. Hành khách đã sai.
:::

::: solution exr:moi-mis-tyre
(a) Theo @eq:moi-rolling, $\omega = v/r = \qty{20}{m/s}/\qty{0.30}{m} = \qty{66.7}{rad/s}$.

(b) Ở @fig:moi-rolling-wheel, chuyển động quay cho mỗi điểm trên vành tốc độ $\omega r = v$, còn tâm thêm vào $v$ hướng về phía trước. Ở đỉnh, cả hai đều hướng về phía trước, nên đỉnh chuyển động với tốc độ $2v = \qty{40}{m/s}$. Ở đáy, chúng ngược hướng nhau và triệt tiêu, nên điểm ở đáy đứng yên tức thời.

(c) Hai vận tốc của điểm ở phía trước vuông góc với nhau. Vì vậy tốc độ của nó là $\sqrt{(\qty{20}{m/s})^2 + (\qty{20}{m/s})^2} = \qty{28.3}{m/s}$, hướng về phía trước và xuống dưới, nghiêng 45°.

(d) Thứ tự là đáy với tốc độ bằng không, phía trước với \qty{28.3}{m/s} và đỉnh với \qty{40}{m/s}. Hành khách đã nghĩ ngược lại. Điểm ở đáy không cọ xát dọc mặt đường, vì nó đứng yên đúng lúc chạm đường.
:::

::: answer exr:moi-mis-energy
(a) \qty{0.90}{J} và \qty{1.26}{J}; (b) \qty{0.459}{m} và \qty{0.642}{m}; (c) \qty{0.642}{m}; phần thêm \qty{0.36}{J} là động năng quay.
:::

::: solution exr:moi-mis-energy
(a) Học sinh dùng $\frac{1}{2} m v^2 = \frac{1}{2} \times \qty{0.20}{kg} \times (\qty{3.0}{m/s})^2 = \qty{0.90}{J}$. Quả cầu đặc có $I/(m r^2) = 0{,}4$, nên chuyển động quay của nó thêm $0{,}4 \times \qty{0.90}{J} = \qty{0.36}{J}$. Động năng thật là $K = \qty{1.26}{J}$, như ở @sec:moi-rolling.

(b) Ở điểm cao nhất, toàn bộ động năng đã chuyển thành thế năng, $m g h$. Năng lượng của học sinh cho $h = \qty{0.90}{J}/(\qty{0.20}{kg} \times \qty{9.81}{m/s^2}) = \qty{0.459}{m}$. Năng lượng thật cho $h = \qty{1.26}{J}/\qty{1.962}{N} = \qty{0.642}{m}$.

(c) Quả cầu lên tới \qty{0.642}{m}. Khi lên dốc, nó chậm lại và cũng quay chậm dần. Vì vậy động năng quay \qty{0.36}{J} của nó cũng chuyển thành độ cao.
:::
