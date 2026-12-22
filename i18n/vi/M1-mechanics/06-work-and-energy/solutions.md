---
title: Lời giải
source: content/M1-mechanics/06-work-and-energy/solutions.md
source_hash: "56a01415"
translator: agent:m1ch06
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:work-ready
1. $\mathbf{a}\cdot\mathbf{b} = 3 \times 2 + 4 \times (-1) = 2$. Độ dài của hai vectơ là $5$ và $\sqrt5$, nên côsin bằng $2/(5\sqrt5) = 0{,}18$.
2. $\mathrm{d}(v^2)/\mathrm{d}t = 2v\,\mathrm{d}v/\mathrm{d}t$.
3. Trên đường $y = x$, tích phân bằng $\int_0^1 2x\,\mathrm{d}x = 1$. Bạn cũng có thể thấy rằng $y\,\mathrm{d}x + x\,\mathrm{d}y = \mathrm{d}(xy)$, đại lượng này đi từ 0 đến 1.
4. $F_{f,k} = \mu_k mg = 0.25 \times \qty{2.0}{kg} \times \const{g} = \qty{4.9}{N}$.
5. $v = \sqrt{2gh} = \sqrt{2 \times \const{g} \times \qty{5.0}{m}} = \qty{9.9}{m/s}$.
:::

::: answer chk:work
1. Bằng không. Hai tay bạn đẩy hộp lên trên, còn hộp chuyển động sang ngang, vuông góc với lực.
2. $W = 3 \times 2 + 4 \times (-1) = \qty{2}{J}$.
3. $W_g = -mg\,\Delta y = -\qty{70}{kg} \times \const{g} \times \qty{600}{m} = -\qty{4.1e5}{J}$, tức $-\qty{412}{kJ}$. Chiều dài của con đường không có mặt trong kết quả.
4. Diện tích dưới đồ thị gồm một hình chữ nhật và một hình tam giác: $6 \times 2 + \tfrac12 \times 6 \times 2 = \qty{18}{J}$.
:::

::: answer chk:kinetic-energy
1. Tăng 4 lần, vì $K$ tăng theo $v^2$.
2. Bằng không. Sợi dây kéo về phía tâm, vuông góc với vận tốc, và tốc độ không đổi.
3. Lực ma sát thực hiện công $-\mu_k mg\,d$, và công này bằng $-\tfrac12 mv^2$. Vậy $v = \sqrt{2\mu_k g d} = \sqrt{2 \times 0.25 \times \const{g} \times \qty{3.0}{m}} = \qty{3.8}{m/s}$.
4. $K = p^2/(2m)$. Với cùng $p$, vật nhẹ hơn có động năng gấp đôi vật nặng hơn.
:::

::: answer chk:conservative
1. Không. Công của một lực thế như nhau trên mọi đường đi giữa hai điểm.
2. $F_x = -\mathrm{d}U/\mathrm{d}x = -(12x^2 - 2)$, bằng $-\qty{10}{N}$ tại $x = \qty{1}{m}$.
3. Với gốc tại mặt sàn, $U_g = \qty{0.20}{kg} \times \const{g} \times \qty{3.0}{m} = \qty{5.9}{J}$; với gốc tại mặt bàn, $U_g = \qty{0.20}{kg} \times \const{g} \times \qty{2.2}{m} = \qty{4.3}{J}$. Quả bóng rơi \qty{2.2}{m}, nên độ biến thiên bằng $-\qty{0.20}{kg} \times \const{g} \times \qty{2.2}{m} = -\qty{4.3}{J}$ với cả hai cách chọn gốc: từ \qty{5.9}{J} xuống \qty{1.6}{J}, hoặc từ \qty{4.3}{J} xuống \qty{0}{J}.
4. Có. $U = -(x^2 + y^2)$, tính bằng jun với $x$ và $y$ tính bằng mét, cho $-\partial U/\partial x = 2x$ và $-\partial U/\partial y = 2y$. Rot bằng $0 - 0 = 0$.
:::

::: answer chk:conservation
1. $h = v^2/(2g) = (\qty{2.0}{m/s})^2/(2 \times \const{g}) = \qty{0.20}{m}$.
2. $mgh - \tfrac12 mv^2 = \qty{60}{kg} \times \const{g} \times \qty{30}{m} - \tfrac12 \times \qty{60}{kg} \times (\qty{20}{m/s})^2 = \qty{5.7}{kJ}$.
3. Ở điểm thấp nhất, $v^2 = 2gh = 5gR$. Hợp lực hướng lên là $F_N - mg = mv^2/R = 5mg$, nên $F_N = 6mg$.
4. Có. Một cái hộp mà bạn thả lên một băng chuyền đang chạy sẽ nhanh dần: lực ma sát của băng chuyền thực hiện công dương lên hộp. Một ô tô đang tăng tốc thì khác. Mặt đường đẩy lốp tại chỗ lốp không trượt, nên lực ma sát này không thực hiện công, và năng lượng đến từ nhiên liệu (@sec:energy-of-systems).
:::

::: answer chk:energy-diagrams
1. Tốc độ lớn nhất ở đáy hố thế, nơi $U$ nhỏ nhất và khoảng cách từ đường cong lên đến đường $E_1$ lớn nhất. Lực lớn nhất ở chỗ đường cong dốc nhất giữa $x_1$ và $x_2$, và lực bằng không ở đáy hố.
2. $U'(x) = kx - cx^3 = 0$ tại $x = 0$ và $x = \pm\sqrt{k/c}$. $U''(x) = k - 3cx^2$ bằng $k > 0$ tại $x = 0$, nên đó là cân bằng bền, và bằng $-2k < 0$ tại $x = \pm\sqrt{k/c}$, nên đó là các cân bằng không bền.
3. $\omega = \sqrt{U''(x_0)/m}$. Khối lượng gấp đôi thì $\omega$ giảm $\sqrt2$ lần. Độ cong $U''$ gấp đôi thì $\omega$ tăng $\sqrt2$ lần.
4. Ở gần một điểm quay lui, $E - U$ tăng tỉ lệ với khoảng cách $u$ tính từ điểm đó, nên hàm dưới dấu tích phân biến đổi như $1/\sqrt u$, và $\int_0 \mathrm{d}u/\sqrt u$ hữu hạn.
:::

::: answer chk:power
1. $P = mgv = \qty{500}{kg} \times \const{g} \times \qty{0.40}{m/s} = \qty{2.0}{kW}$.
2. Công suất để thắng lực cản của không khí tăng theo $v^3$, tức tăng 8 lần. Công suất để thắng lực cản lăn tăng theo $v$, tức tăng 2 lần.
3. Bằng không. Phản lực pháp tuyến vuông góc với vận tốc, nên $\mathbf{F}_N\cdot\mathbf{v} = 0$.
4. Động cơ tiêu thụ $\qty{400}{W}/0{,}80 = \qty{500}{W}$. \qty{100}{W} còn lại biến thành nội năng, và động cơ nóng lên.
:::

::: answer chk:energy-of-systems
1. Không. Hai tay cô đẩy vào bức tường, và bức tường không dịch chuyển. Động năng của cô đến từ năng lượng hóa học trong các cơ của cô.
2. Khối tâm đứng yên, nên $K_\mathrm{cm} = 0$ và $K_\text{rel} = K = 2 \times \tfrac12 \times 2{,}0 \times 3{,}0^2\,\mathrm{J} = \qty{18}{J}$. Một va chạm có thể biến cả \qty{18}{J} thành nội năng, nếu hai quả bóng dính vào nhau và dừng lại.
3. Trọng lượng, lực của ghế lên mông và lực của sàn lên bàn chân. Các điểm mà ghế và sàn đẩy lên không dịch chuyển, nên các lực này không thực hiện công. Trọng lượng thực hiện công âm, $-mg\,\Delta y$, khi khối tâm đi lên.
4. Không có ngoại lực nào tác dụng lên hệ đó, nên $W_\text{ext} = 0$. Thế năng giảm, còn động năng của vật và nội năng của vật và mặt dốc tăng, với $\Delta K + \Delta U + \Delta E_\text{int} = 0$.
:::

## Bài tập

::: answer exr:force-at-angle
(a) \qty{2.0}{kJ}. (b) $-\qty{2.0}{kJ}$. (c) Cả hai đều bằng không.
:::

::: solution exr:force-at-angle
(a) $W_T = F_T\,d\cos\theta = 60 \times 40 \times \cos 35^\circ\,\mathrm{J} = \qty{2.0}{kJ}$ (\qty{1966}{J}).

(b) Vận tốc không đổi, nên $\Delta K = 0$ và công toàn phần bằng không. Trọng lượng và phản lực pháp tuyến không thực hiện công, nên $W_f = -W_T = -\qty{2.0}{kJ}$.

(c) Cả hai đều bằng không. Hai lực này có phương thẳng đứng, còn độ dịch chuyển nằm ngang.
:::

::: answer exr:bridge-throw
\qty{20}{m/s} (\qty{20.4}{m/s}) trong cả ba trường hợp.
:::

::: solution exr:bridge-throw
Chỉ có trọng lượng thực hiện công, nên $\tfrac12 mv^2 = \tfrac12 mv_0^2 + mgh$ trong cả ba trường hợp, và $v = \sqrt{v_0^2 + 2gh} = \sqrt{(\qty{5.0}{m/s})^2 + 2 \times \const{g} \times \qty{20}{m}} = \qty{20}{m/s}$ (\qty{20.4}{m/s}).

Đáp số như nhau cho (a), (b) và (c). Hướng ném làm thay đổi thời gian rơi và chỗ hòn đá rơi xuống, nhưng không làm thay đổi tốc độ của nó. Một hòn đá ném lên sẽ rơi trở lại qua tay bạn với tốc độ \qty{5.0}{m/s}, hướng xuống.
:::

::: answer exr:spring-energy-ratio
(a) 500 N/m. (b) \qty{0.90}{J}. (c) \qty{0.80}{J}.
:::

::: solution exr:spring-energy-ratio
(a) $k = 2U/x^2 = 2 \times 0{,}10/0{,}020^2\,\mathrm{N/m} = \qty{500}{N/m}$.

(b) $U$ tăng theo $x^2$, nên độ giãn gấp ba thì năng lượng tích trữ gấp chín: \qty{0.90}{J}.

(c) $W = \qty{0.90}{J} - \qty{0.10}{J} = \qty{0.80}{J}$.
:::

::: answer exr:stopping-distance
(a) \qty{13}{m}, \qty{28}{m} và \qty{84}{m}. (b) Ở \qty{30}{km/h}, xe dừng lại sau \qty{13}{m}, kịp lúc. Ở \qty{50}{km/h}, xe đến chỗ em nhỏ với tốc độ khoảng \qty{10}{m/s}, tức \qty{38}{km/h}.
:::

::: solution exr:stopping-distance
(a) Trong thời gian phản ứng, xe đi được $v\,t_r$; sau đó xe phanh trên quãng đường $v^2/(2\mu g)$.

| $v$ | phản ứng | phanh | dừng xe |
| --- | --- | --- | --- |
| 30 km/h (8,33 m/s) | 8,3 m | 5,1 m | 13 m |
| 50 km/h (13,9 m/s) | 13,9 m | 14,0 m | 28 m |
| 100 km/h (27,8 m/s) | 27,8 m | 56,2 m | 84 m |

(b) Ở \qty{30}{km/h}, xe dừng lại sau \qty{13}{m}, trước chỗ em nhỏ. Ở \qty{50}{km/h}, xe đi được \qty{13.9}{m} trước khi phanh tác dụng, nên chỉ còn \qty{6.1}{m} để phanh. Khi đó $v^2 = v_0^2 - 2\mu g \times \qty{6.1}{m} = (192{,}9 - 83{,}9)\,\mathrm{m^2/s^2}$, và $v = \qty{10}{m/s}$, khoảng \qty{38}{km/h}.
:::

::: answer exr:incline-work
$W_F = \qty{326}{J}$, $W_g = -\qty{187}{J}$, $W_N = 0$, $W_f = -\qty{110}{J}$. Công toàn phần bằng \qty{29}{J}, và $v = \qty{2.0}{m/s}$.
:::

::: solution exr:incline-work
Dùng giản đồ lực trên @fig:exr-incline-work(b). Độ dịch chuyển bằng \qty{3.0}{m} dọc theo mặt dốc.

- Lực đẩy: $W_F = F d\cos 25^\circ = 120 \times 3{,}0 \times \qty{0.906}{J} = \qty{326}{J}$.
- Trọng lượng: $W_g = -mg\,\Delta y = -\qty{15}{kg} \times \const{g} \times \qty{3.0}{m} \times \sin 25^\circ = -\qty{187}{J}$.
- Phản lực pháp tuyến không thực hiện công. Độ lớn của nó suy ra từ các lực vuông góc với mặt dốc: $F_N = mg\cos 25^\circ + F\sin 25^\circ = (133{,}4 + 50{,}7)\,\mathrm{N} = \qty{184}{N}$.
- Lực ma sát: $W_f = -\mu_k F_N d = -0{,}20 \times 184 \times \qty{3.0}{J} = -\qty{110}{J}$.

Công toàn phần là $326 - 187 - 110 = \qty{29}{J}$, và $v = \sqrt{2W_\text{net}/m} = \sqrt{2 \times 29{,}3/15}\,\mathrm{m/s} = \qty{2.0}{m/s}$. Lực đẩy ép thùng vào mặt dốc, nên nó cũng làm tăng lực ma sát.
:::

::: answer exr:sprinter-energy
$K \approx \qty{6}{kJ}$ (\qty{5760}{J}), tức \qty{1.4}{kcal}. Các cơ dùng khoảng \qty{5.5}{kcal} năng lượng thức ăn cho động năng đó, khoảng 5 phần trăm của một quả chuối.
:::

::: solution exr:sprinter-energy
$K = \tfrac12 \times 80 \times 12^2\,\mathrm{J} = \qty{5760}{J}$, khoảng \qty{6}{kJ}, tức \qty{1.4}{kcal}. Vì chỉ một phần tư năng lượng thức ăn được biến thành công, các cơ dùng khoảng \qty{5.5}{kcal}. Đó là khoảng 5 phần trăm của một quả chuối. Phần lớn năng lượng thức ăn của một lần chạy như vậy biến thành nhiệt trong các cơ, và thành công của từng sải chân, mà hai chân phải thực hiện lặp đi lặp lại.
:::

::: answer exr:block-spring-rough
(a) \qty{2.3}{m/s}. (b) \qty{0.16}{m} quá chiều dài tự nhiên.
:::

::: solution exr:block-spring-rough
(a) Từ $x = -\qty{0.20}{m}$ đến $x = 0$, lò xo nhả ra $\tfrac12 kx_0^2 = \tfrac12 \times 80 \times 0{,}20^2\,\mathrm{J} = \qty{1.60}{J}$, và lực ma sát lấy đi $\mu_k mg\,x_0 = 0.30 \times \qty{0.50}{kg} \times \const{g} \times \qty{0.20}{m} = \qty{0.294}{J}$. Vậy $K = \qty{1.31}{J}$ và $v = \sqrt{2K/m} = \qty{2.3}{m/s}$.

(b) Giả sử vật dừng lại tại $x_1$, đã đi quá vị trí ứng với chiều dài tự nhiên. Giữa hai lần dừng, $\tfrac12 kx_0^2 - \tfrac12 kx_1^2 = \mu_k mg\,(x_0 + x_1)$. Chia cho $x_0 + x_1$: $x_0 - x_1 = 2\mu_k mg/k = \qty{0.037}{m}$, nên $x_1 = \qty{0.16}{m}$. Mỗi nửa dao động làm biên độ giảm cùng một lượng \qty{3.7}{cm}.
:::

::: answer exr:pendulum-peg
Dây vẫn căng ở đỉnh của đường tròn nhỏ khi $r \le \tfrac25 L$, tức là $d \ge \tfrac35 L$.
:::

::: solution exr:pendulum-peg
Chọn gốc của $U_g$ tại điểm thấp nhất. Quả nặng xuất phát từ trạng thái nghỉ ở độ cao $L$. Đỉnh của đường tròn nhỏ ở độ cao $2r$. Năng lượng cho $v^2 = 2g(L - 2r)$ tại đó. Dây vẫn căng ở đỉnh nếu chỉ một mình trọng lượng không vượt quá lực cần thiết cho chuyển động tròn, $mv^2/r \ge mg$, như với vòng nhào lộn của @ex:loop-least-height. Vậy $2g(L - 2r) \ge gr$, hay $r \le \tfrac25 L$. Với $r = L - d$, điều kiện này là $d \ge \tfrac35 L$.
:::

::: answer exr:chain-off-table
$v = \sqrt{g\,(L^2 - a^2)/L} = \qty{3.1}{m/s}$, dù khối lượng của sợi xích bằng bao nhiêu.
:::

::: solution exr:chain-off-table
Gọi khối lượng của sợi xích là $M$. Lúc đầu, phần buông thõng có khối lượng $Ma/L$, và khối tâm của nó ở dưới mặt bàn một khoảng $a/2$: $U_0 = -Mga^2/(2L)$. Lúc cuối, cả sợi xích buông thõng, với khối tâm ở dưới mặt bàn một khoảng $L/2$: $U_1 = -MgL/2$. Mặt bàn nhẵn, nên $\tfrac12 Mv^2 = U_0 - U_1 = Mg(L^2 - a^2)/(2L)$, và
$$ v = \sqrt{\frac{g\,(L^2 - a^2)}{L}} = \sqrt{\frac{\const{g} \times (\qty{1.0}{m^2} - \qty{0.04}{m^2})}{\qty{1.0}{m}}} = \qty{3.1}{m/s} . $$
Khối lượng của sợi xích không có mặt trong kết quả.
:::

::: answer exr:coaster-friction-start
$h = \qty{13.9}{m}$, cao hơn \qty{1.4}{m} so với khi không có ma sát.
:::

::: solution exr:coaster-friction-start
Ở đỉnh vòng, đoàn tàu cần $v^2 \ge gR$. Nó đã mất một phần mười của $mgh$, nên $0{,}90\,mgh = mg(2R) + \tfrac12 mgR$, và $h = 2{,}5R/0{,}90 = \qty{13.9}{m}$. Độ cao này lớn hơn \qty{1.4}{m} so với \qty{12.5}{m} khi không có ma sát. Một đoàn tàu thật thì dài, nên không phải toa nào cũng qua đỉnh với tốc độ của khối tâm đoàn tàu. Các nhà thiết kế cũng muốn có một khoảng dự phòng: ở đỉnh vòng, người ngồi trên tàu phải cảm thấy bị ép vào ghế, chứ không chỉ được giữ ở đó.
:::

::: answer exr:curl-free-potential
Cả hai đạo hàm đều cho kết quả đúng: $-\partial U/\partial x = F_x$ và $-\partial U/\partial y = F_y$. Với $\mathbf{F}_1$, $U = -cxy$.
:::

::: hint exr:curl-free-potential
Lấy đạo hàm của $U$ theo $y$ trước: chỉ tích phân thứ hai phụ thuộc vào $y$, và định lí cơ bản của giải tích cho $-\partial U/\partial y = F_y(x, y)$. Với $x$, lấy đạo hàm dưới dấu tích phân thứ hai, dùng $\partial F_y/\partial x = \partial F_x/\partial y$, rồi lấy tích phân theo $t$ từ 0 đến $y$. Các số hạng cộng lại thành $F_x(x, y)$. Với $\mathbf{F}_1$, bạn được $U = 0 - \int_0^y cx\,\mathrm{d}t = -cxy$, như trong chương.
:::

::: answer exr:lift-power
(a) \qty{490}{W}. (b) \qty{700}{W}. (c) \qty{12}{s} và \qty{8.4}{kJ}, trong đó \qty{5.9}{kJ} đi vào việc nâng vật lên cao.
:::

::: solution exr:lift-power
(a) $P = Fv = mgv = \qty{50}{kg} \times \const{g} \times \qty{1.0}{m/s} = \qty{4.9e2}{W}$ (\qty{490.5}{W}).

(b) $P_\text{in} = \qty{490.5}{W}/0{,}70 = \qty{7.0e2}{W}$.

(c) Thang máy cần $\qty{12}{m}/(\qty{1.0}{m/s}) = \qty{12}{s}$. Động cơ dùng $\qty{700.7}{W} \times \qty{12}{s} = \qty{8.4}{kJ}$, trong đó $mgh = \qty{5.9}{kJ}$ đi vào việc nâng vật lên cao.
:::

::: answer exr:read-energy-diagram
(a) Cân bằng bền tại \qty{1.5}{m} và \qty{4.5}{m}, cân bằng không bền tại \qty{3.0}{m}, cân bằng phiếm định với $x \ge \qty{6.5}{m}$. (b) Các điểm quay lui ở \qty{3.6}{m} và \qty{5.5}{m}; tốc độ lớn nhất là \qty{1.4}{m/s}, tại \qty{4.5}{m}. (c) Nhiều hơn \qty{4.0}{J} một chút. (d) Chuyển động bị giới hạn, qua lại giữa \qty{0.4}{m} và \qty{6.0}{m}.
:::

::: solution exr:read-energy-diagram
(a) Độ dốc của $U$ bằng không tại $x = \qty{1.5}{m}$ và $x = \qty{4.5}{m}$. Đó là hai cực tiểu, nên là hai vị trí cân bằng bền. Độ dốc cũng bằng không tại $x = \qty{3.0}{m}$. Đó là một cực đại, nên là vị trí cân bằng không bền. Với $x \ge \qty{6.5}{m}$, đường cong nằm ngang, và mọi điểm ở đó là vị trí cân bằng phiếm định.

(b) Đường $E = \qty{2.0}{J}$ cắt đường cong tại $x = \qty{3.6}{m}$ và $x = \qty{5.5}{m}$. Đó là các điểm quay lui. Tốc độ lớn nhất ở đáy hố, tại $x = \qty{4.5}{m}$, nơi $U = 0$: $v = \sqrt{2(E - U)/m} = \sqrt{2 \times 2{,}0/2{,}0}\,\mathrm{m/s} = \qty{1.4}{m/s}$.

(c) Vật phải leo lên đoạn phẳng, nơi $U = \qty{4.0}{J}$. Với đúng $E = \qty{4.0}{J}$, vật đến ngày càng gần $x = \qty{6.5}{m}$ nhưng không bao giờ tới nơi. Vậy vật cần nhiều hơn \qty{4.0}{J} một chút.

(d) Ngọn đồi tại $x = \qty{3.0}{m}$ có $U = \qty{3.0}{J}$, nhỏ hơn \qty{3.5}{J}, nên vật vượt qua nó. Vật quay lui tại $x = \qty{6.0}{m}$, nơi $U = \qty{3.5}{J}$ trên đoạn dốc lên ở bên phải. Sau đó vật lại vượt qua ngọn đồi, rồi quay lui tại $x = \qty{0.4}{m}$ trên sườn dốc bên trái. Chuyển động bị giới hạn, qua lại giữa \qty{0.4}{m} và \qty{6.0}{m}, và vật chậm lại mỗi lần vượt qua ngọn đồi.
:::

::: answer exr:quartic-well
(a) $x = \pm 0{,}71\,\mathrm{m}$. (b) $T \propto 1/A$; ở đây $T = \qty{2.6}{s}$. (c) Không, vì $U''(0) = 0$. Chu kì tăng không giới hạn khi biên độ dần tới không.
:::

::: solution exr:quartic-well
(a) Tại các điểm quay lui, $cx^4 = E$, nên $x = \pm(E/c)^{1/4} = \pm(\qty{0.25}{m^4})^{1/4} = \pm 0{,}71\,\mathrm{m}$.

(b) Với $E = cA^4$ và $x = Au$, căn thức trong @eq:period-integral là $\sqrt{2c(A^4 - A^4u^4)/m} = A^2\sqrt{2c/m}\,\sqrt{1 - u^4}$, và $\mathrm{d}x = A\,\mathrm{d}u$. Vậy
$$ T = \frac{2}{A}\sqrt{\frac{m}{2c}}\int_{-1}^{1}\frac{\mathrm{d}u}{\sqrt{1 - u^4}} , $$
và tích phân là một số thuần túy, bằng 2,62. Chu kì tỉ lệ với $1/A$. Ở đây $T = 2 \times 0{,}354 \times 2{,}62/0{,}707\,\mathrm{s} = \qty{2.6}{s}$.

(c) Không. $U''(0) = 0$, nên @eq:small-oscillation cho $\omega = 0$. Đáy hố phẳng hơn mọi parabol, và lực ở gần đáy yếu hơn lực của mọi lò xo. Khi $A$ dần tới không, chu kì tăng không giới hạn, theo $1/A$.
:::

::: answer exr:car-power-100
(a) $F_D = \qty{301}{N}$, $F_r = \qty{147}{N}$. (b) \qty{12}{kW}. (c) 4,4 lít. (d) Công suất tăng 1,9 lần, lượng nhiên liệu cho mỗi kilômét tăng 1,46 lần.
:::

::: solution exr:car-power-100
(a) Ở $v = \qty{27.8}{m/s}$, lực cản của không khí là $F_D = \tfrac12 \times 0{,}65 \times 1{,}2 \times 27{,}8^2\,\mathrm{N} = \qty{301}{N}$. Lực cản lăn là $F_r = 0.010 \times \qty{1500}{kg} \times \const{g} = \qty{147}{N}$.

(b) $P = (F_D + F_r)\,v = \qty{448}{N} \times \qty{27.8}{m/s} = \qty{12}{kW}$ (\qty{12.4}{kW}).

(c) Trên \qty{100}{km}, các lực này lấy đi $\qty{448}{N} \times 10^5\,\mathrm{m} = \qty{44.8}{MJ}$. Nhiên liệu phải cung cấp $44{,}8/0{,}30 = \qty{149}{MJ}$, tức $149/34 = 4{,}4$ lít.

(d) Ở \qty{130}{km/h}, lực cản của không khí tăng lên \qty{509}{N} và công suất tăng lên \qty{23.7}{kW}, tức gấp 1,9 lần. Lượng nhiên liệu cho mỗi kilômét tăng theo lực, gấp 1,46 lần.
:::

::: answer exr:small-oscillation-derivation
(a) $m\ddot x = -U''(x_0)(x - x_0)$ đến bậc nhất, nên $\omega = \sqrt{U''(x_0)/m}$. (b) $\omega = \sqrt{2U_0/(mb^2)}$. (c) $\omega = \sqrt{g/L}$.
:::

::: solution exr:small-oscillation-derivation
(a) Định lí Taylor cho $U'$ quanh $x_0$ cho $U'(x) = U'(x_0) + U''(x_0)(x - x_0) + \tfrac12 U'''(\xi)(x - x_0)^2$ với một $\xi$ nào đó nằm giữa $x_0$ và $x$. Tại một cực tiểu, $U'(x_0) = 0$. Vậy $m\ddot x = -U''(x_0)(x - x_0)$ cộng với một số hạng bậc hai. Đó là phương trình của một lò xo với $k = U''(x_0)$, và $\omega = \sqrt{U''(x_0)/m}$.

(b) Với $x$ nhỏ, $1/(1 + x^2/b^2) \approx 1 - x^2/b^2$, nên $U \approx -U_0 + U_0x^2/b^2$, và $U''(0) = 2U_0/b^2$. Khi đó $\omega = \sqrt{2U_0/(mb^2)}$.

(c) Năng lượng $\tfrac12 mL^2\dot\theta^2 + mgL(1 - \cos\theta)$ không đổi. Đạo hàm của nó theo thời gian là $mL^2\dot\theta\ddot\theta + mgL\sin\theta\,\dot\theta = 0$, nên $mL^2\ddot\theta = -mgL\sin\theta \approx -mgL\,\theta$. Đây là phương trình lò xo với $mL^2$ thay cho $m$ và $U''(0) = mgL$ thay cho $k$, nên $\omega = \sqrt{mgL/(mL^2)} = \sqrt{g/L}$.
:::

::: answer exr:crash-pulse-data
(a) \qty{0.74}{m}, tại \qty{74}{ms}. (b) $22g$ theo thời gian, $17g$ theo quãng đường. (c) $\qty{134}{m/s^2}$, tức $14g$. (d) Khoảng \qty{580}{kN}, tức $35g$.
:::

::: solution exr:crash-pulse-data
(a) Tốc độ bằng không tại \qty{74}{ms}, và khi đó khoang xe đã đi được $x_\text{max} = \qty{0.74}{m}$.

(b) Theo thời gian, $v_0/t = 15{,}86/0{,}074\,\mathrm{m/s^2} = \qty{214}{m/s^2} = 22g$. Theo quãng đường, $v_0^2/(2x_\text{max}) = 15{,}86^2/1{,}48\,\mathrm{m/s^2} = \qty{170}{m/s^2} = 17g$. Lực không phải là không đổi: nó đạt đỉnh muộn, khi xe đã chậm. Một chiếc xe chậm đi được ít quãng đường. Vì thế lực lớn lúc cuối có trọng số nhỏ hơn trong trung bình theo quãng đường so với trong trung bình theo thời gian.

(c) Người lái dừng lại từ \qty{15.86}{m/s} trên quãng đường $0{,}74 + 0{,}20 = \qty{0.94}{m}$. Vậy gia tốc trung bình của cô trên quãng đường đó là $15{,}86^2/(2 \times 0{,}94)\,\mathrm{m/s^2} = \qty{134}{m/s^2}$, tức $14g$. Dây an toàn và túi khí làm dài thêm quãng đường dừng và làm giảm lực tác dụng lên cô.

(d) Cùng một năng lượng, \qty{216}{kJ}, phải được hấp thụ trên một nửa quãng đường, nên lực trung bình tăng gấp đôi, lên khoảng \qty{580}{kN}, tức $35g$ đối với khoang xe.
:::

::: answer exr:pendulum-period-amplitude
(b) 1,0019; 1,0174; 1,0732; 1,1803 và 1,7622. (c) Vào khoảng $23^\circ$. (d) Chuỗi chính xác đến 0,03 phần trăm ở $30^\circ$ và thấp hơn 2 phần trăm ở $90^\circ$.
:::

::: solution exr:pendulum-period-amplitude
(a) Với $\sin(\theta/2) = k\sin\varphi$, ta có $\tfrac12\cos(\theta/2)\,\mathrm{d}\theta = k\cos\varphi\,\mathrm{d}\varphi$, và $\cos\theta - \cos\theta_0 = 2(k^2 - \sin^2(\theta/2)) = 2k^2\cos^2\varphi$. Khi đó $\mathrm{d}\theta/\sqrt{\cos\theta - \cos\theta_0} = \sqrt2\,\mathrm{d}\varphi/\cos(\theta/2) = \sqrt2\,\mathrm{d}\varphi/\sqrt{1 - k^2\sin^2\varphi}$. Thừa số $4\sqrt{L/(2g)} \times \sqrt2$ bằng $4\sqrt{L/g}$. Khi $\theta$ đi từ 0 đến $\theta_0$, $\varphi$ đi từ 0 đến $\pi/2$.

(b) Tỉ số $T/(2\pi\sqrt{L/g})$ bằng 1,0019; 1,0174; 1,0732; 1,1803 và 1,7622. Đó là các điểm trên @fig:quadrature-period.

(c) Vào khoảng $23^\circ$.

(d) Chuỗi cho 1,0019; 1,0171; 1,0685; 1,1542 và 1,4284. Chuỗi chính xác đến 0,03 phần trăm ở $30^\circ$, và thấp hơn 2 phần trăm ở $90^\circ$.
:::

::: answer exr:bead-hoop
(a) $\theta = 0$, $\theta = 180^\circ$, và $\cos\theta_0 = g/(\Omega^2R)$ khi $\Omega^2R > g$. (c) $\omega^2 = g/R - \Omega^2$ quanh điểm thấp nhất, $\omega^2 = \Omega^2\sin^2\theta_0$ quanh $\theta_0$.
:::

::: hint exr:bead-hoop
$U_\text{eff}'(\theta) = mR\sin\theta\,(g - \Omega^2R\cos\theta)$, bằng không tại $\theta = 0$, tại $\theta = 180^\circ$ và, khi $\Omega^2R > g$, tại $\cos\theta_0 = g/(\Omega^2R)$. Khi đó $U_\text{eff}''(0) = mR(g - \Omega^2R)$ và $U_\text{eff}''(\theta_0) = m\Omega^2R^2\sin^2\theta_0$. "Khối lượng" của chuyển động theo $\theta$ là $mR^2$, nên @eq:small-oscillation cho $\omega^2 = g/R - \Omega^2$ quanh điểm thấp nhất và $\omega^2 = \Omega^2\sin^2\theta_0$ quanh $\theta_0$.
:::
