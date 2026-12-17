---
title: Lời giải
source: content/M1-mechanics/06-work-and-energy/solutions.md
source_hash: "108865af"
translator: agent:m1ch06
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:work-ready
1. $\mathbf{a}\cdot\mathbf{b} = 3 \times 2 + 4 \times (-1) = 2$. Độ dài của hai vectơ là $5$ và $\sqrt5$, nên côsin bằng $2/(5\sqrt5) = 0{,}18$.
2. $\mathrm{d}(v^2)/\mathrm{d}t = 2v\,\mathrm{d}v/\mathrm{d}t$.
3. Trên đường $y = x$, tích phân bằng $\int_0^1 2x\,\mathrm{d}x = 1$. Bạn cũng có thể thấy rằng $y\,\mathrm{d}x + x\,\mathrm{d}y = \mathrm{d}(xy)$, đại lượng này đi từ 0 đến 1.
4. $f_k = \mu_k mg = 0{,}25 \times 2{,}0 \times 9{,}81\,\mathrm{N} = 4{,}9\,\mathrm{N}$.
5. $v = \sqrt{2gh} = \sqrt{2 \times 9{,}81 \times 5{,}0}\,\mathrm{m/s} = 9{,}9\,\mathrm{m/s}$.
:::

::: answer chk:work
1. Bằng không. Hai tay bạn đẩy hộp lên trên, còn hộp chuyển động sang ngang, vuông góc với lực.
2. $W = 3 \times 2 + 4 \times (-1) = 2\,\mathrm{J}$.
3. $W_g = -mg\,\Delta y = -70 \times 9{,}81 \times 600\,\mathrm{J} = -4{,}1 \times 10^5\,\mathrm{J}$, tức $-412\,\mathrm{kJ}$. Chiều dài của con đường không có mặt trong kết quả.
4. Diện tích dưới đồ thị gồm một hình chữ nhật và một hình tam giác: $6 \times 2 + \tfrac12 \times 6 \times 2 = 18\,\mathrm{J}$.
:::

::: answer chk:kinetic-energy
1. Tăng 4 lần, vì $K$ tăng theo $v^2$.
2. Bằng không. Sợi dây kéo về phía tâm, vuông góc với vận tốc, và tốc độ không đổi.
3. Lực ma sát thực hiện công $-\mu_k mg\,d$, và công này bằng $-\tfrac12 mv^2$. Vậy $v = \sqrt{2\mu_k g d} = \sqrt{2 \times 0{,}25 \times 9{,}81 \times 3{,}0}\,\mathrm{m/s} = 3{,}8\,\mathrm{m/s}$.
4. $K = p^2/(2m)$. Với cùng $p$, vật nhẹ hơn có động năng gấp đôi vật nặng hơn.
:::

::: answer chk:conservative
1. Không. Công của một lực thế như nhau trên mọi đường đi giữa hai điểm.
2. $F_x = -\mathrm{d}U/\mathrm{d}x = -(12x^2 - 2)$, bằng $-10\,\mathrm{N}$ tại $x = 1\,\mathrm{m}$.
3. Với gốc tại mặt sàn, $U_g = 0{,}20 \times 9{,}81 \times 3{,}0\,\mathrm{J} = 5{,}9\,\mathrm{J}$; với gốc tại mặt bàn, $U_g = 0{,}20 \times 9{,}81 \times 2{,}2\,\mathrm{J} = 4{,}3\,\mathrm{J}$. Quả bóng rơi 2,2 m, nên độ biến thiên bằng $-0{,}20 \times 9{,}81 \times 2{,}2\,\mathrm{J} = -4{,}3\,\mathrm{J}$ với cả hai cách chọn gốc: từ 5,9 J xuống 1,6 J, hoặc từ 4,3 J xuống 0 J.
4. Có. $U = -(x^2 + y^2)$, tính bằng jun với $x$ và $y$ tính bằng mét, cho $-\partial U/\partial x = 2x$ và $-\partial U/\partial y = 2y$. Rot bằng $0 - 0 = 0$.
:::

::: answer chk:conservation
1. $h = v^2/(2g) = 2{,}0^2/(2 \times 9{,}81)\,\mathrm{m} = 0{,}20\,\mathrm{m}$.
2. $mgh - \tfrac12 mv^2 = (60 \times 9{,}81 \times 30 - \tfrac12 \times 60 \times 20^2)\,\mathrm{J} = 5{,}7\,\mathrm{kJ}$.
3. Ở điểm thấp nhất, $v^2 = 2gh = 5gR$. Hợp lực hướng lên là $F_N - mg = mv^2/R = 5mg$, nên $F_N = 6mg$.
4. Có. Một cái hộp mà bạn thả lên một băng chuyền đang chạy sẽ nhanh dần: lực ma sát của băng chuyền thực hiện công dương lên hộp. Lốp của một ô tô đang tăng tốc là một trường hợp khác.
:::

## Bài tập

::: solution exr:force-at-angle
(a) $W_T = F_T\,d\cos\theta = 60 \times 40 \times \cos 35^\circ\,\mathrm{J} = 2{,}0\,\mathrm{kJ}$ (1966 J).

(b) Vận tốc không đổi, nên $\Delta K = 0$ và công toàn phần bằng không. Trọng lượng và phản lực pháp tuyến không thực hiện công, nên $W_f = -W_T = -2{,}0\,\mathrm{kJ}$.

(c) Cả hai đều bằng không. Hai lực này có phương thẳng đứng, còn độ dịch chuyển nằm ngang.
:::

::: solution exr:bridge-throw
Chỉ có trọng lượng thực hiện công, nên $\tfrac12 mv^2 = \tfrac12 mv_0^2 + mgh$ trong cả ba trường hợp, và $v = \sqrt{v_0^2 + 2gh} = \sqrt{5{,}0^2 + 2 \times 9{,}81 \times 20}\,\mathrm{m/s} = 20\,\mathrm{m/s}$ (20,4 m/s).

Đáp số như nhau cho (a), (b) và (c). Hướng ném làm thay đổi thời gian rơi và chỗ hòn đá rơi xuống, nhưng không làm thay đổi tốc độ của nó. Một hòn đá ném lên sẽ rơi trở lại qua tay bạn với tốc độ 5,0 m/s, hướng xuống.
:::

::: solution exr:spring-energy-ratio
(a) $k = 2U/x^2 = 2 \times 0{,}10/0{,}020^2\,\mathrm{N/m} = 500\,\mathrm{N/m}$.

(b) $U$ tăng theo $x^2$, nên độ dãn gấp ba thì năng lượng tích trữ gấp chín: 0,90 J.

(c) $W = 0{,}90\,\mathrm{J} - 0{,}10\,\mathrm{J} = 0{,}80\,\mathrm{J}$.
:::

::: solution exr:stopping-distance
(a) Trong thời gian phản ứng, xe đi được $v\,t_r$; sau đó xe phanh trên quãng đường $v^2/(2\mu g)$.

| $v$ | phản ứng | phanh | dừng xe |
| --- | --- | --- | --- |
| 30 km/h (8,33 m/s) | 8,3 m | 5,1 m | 13 m |
| 50 km/h (13,9 m/s) | 13,9 m | 14,0 m | 28 m |
| 100 km/h (27,8 m/s) | 27,8 m | 56,2 m | 84 m |

(b) Ở 30 km/h, xe dừng lại sau 13 m, trước chỗ em nhỏ. Ở 50 km/h, xe đi được 13,9 m trước khi phanh tác dụng, nên chỉ còn 6,1 m để phanh. Khi đó $v^2 = v_0^2 - 2\mu g \times 6{,}1\,\mathrm{m} = (192{,}9 - 83{,}9)\,\mathrm{m^2/s^2}$, và $v = 10\,\mathrm{m/s}$, khoảng 38 km/h.
:::

::: solution exr:incline-work
Dùng giản đồ lực trên @fig:exr-incline-work(b). Độ dịch chuyển bằng 3,0 m dọc theo mặt dốc.

- Lực đẩy: $W_F = F d\cos 25^\circ = 120 \times 3{,}0 \times 0{,}906\,\mathrm{J} = 326\,\mathrm{J}$.
- Trọng lượng: $W_g = -mg\,\Delta y = -15 \times 9{,}81 \times 3{,}0 \sin 25^\circ\,\mathrm{J} = -187\,\mathrm{J}$.
- Phản lực pháp tuyến không thực hiện công. Độ lớn của nó suy ra từ các lực vuông góc với mặt dốc: $F_N = mg\cos 25^\circ + F\sin 25^\circ = (133{,}4 + 50{,}7)\,\mathrm{N} = 184\,\mathrm{N}$.
- Lực ma sát: $W_f = -\mu_k F_N d = -0{,}20 \times 184 \times 3{,}0\,\mathrm{J} = -110\,\mathrm{J}$.

Công toàn phần là $326 - 187 - 110 = 29\,\mathrm{J}$, và $v = \sqrt{2W_\text{net}/m} = \sqrt{2 \times 29{,}3/15}\,\mathrm{m/s} = 2{,}0\,\mathrm{m/s}$. Lực đẩy ép thùng vào mặt dốc, nên nó cũng làm tăng lực ma sát.
:::

::: solution exr:sprinter-energy
$K = \tfrac12 \times 80 \times 12^2\,\mathrm{J} = 5760\,\mathrm{J}$, khoảng 6 kJ, tức 1,4 kcal. Vì chỉ một phần tư năng lượng thức ăn được biến thành công, các cơ dùng khoảng 5,5 kcal. Đó là khoảng 5 phần trăm của một quả chuối. Phần lớn năng lượng thức ăn của một lần chạy nước rút biến thành nhiệt trong các cơ, và thành công của từng sải chân, mà hai chân phải thực hiện lặp đi lặp lại.
:::

::: solution exr:block-spring-rough
(a) Từ $x = -0{,}20\,\mathrm{m}$ đến $x = 0$, lò xo nhả ra $\tfrac12 kx_0^2 = \tfrac12 \times 80 \times 0{,}20^2\,\mathrm{J} = 1{,}60\,\mathrm{J}$, và lực ma sát lấy đi $\mu_k mg\,x_0 = 0{,}30 \times 0{,}50 \times 9{,}81 \times 0{,}20\,\mathrm{J} = 0{,}294\,\mathrm{J}$. Vậy $K = 1{,}31\,\mathrm{J}$ và $v = \sqrt{2K/m} = 2{,}3\,\mathrm{m/s}$.

(b) Giả sử vật dừng lại tại $x_1$, đã đi quá vị trí ứng với chiều dài tự nhiên. Giữa hai lần dừng, $\tfrac12 kx_0^2 - \tfrac12 kx_1^2 = \mu_k mg\,(x_0 + x_1)$. Chia cho $x_0 + x_1$: $x_0 - x_1 = 2\mu_k mg/k = 0{,}037\,\mathrm{m}$, nên $x_1 = 0{,}16\,\mathrm{m}$. Mỗi nửa dao động làm biên độ giảm cùng một lượng 3,7 cm.
:::

::: solution exr:pendulum-peg
Chọn gốc của $U_g$ tại điểm thấp nhất. Quả nặng xuất phát từ trạng thái nghỉ ở độ cao $L$. Đỉnh của đường tròn nhỏ ở độ cao $2r$. Năng lượng cho $v^2 = 2g(L - 2r)$ tại đó. Dây vẫn căng ở đỉnh nếu chỉ một mình trọng lượng không vượt quá lực cần thiết cho chuyển động tròn, $mv^2/r \ge mg$, như với vòng nhào lộn của @ex:loop-least-height. Vậy $2g(L - 2r) \ge gr$, hay $r \le \tfrac25 L$. Với $r = L - d$, điều kiện này là $d \ge \tfrac35 L$.
:::

::: solution exr:chain-off-table
Gọi khối lượng của sợi xích là $M$. Lúc đầu, phần buông thõng có khối lượng $Ma/L$, và khối tâm của nó ở dưới mặt bàn một khoảng $a/2$: $U_0 = -Mga^2/(2L)$. Lúc cuối, cả sợi xích buông thõng, với khối tâm ở dưới mặt bàn một khoảng $L/2$: $U_1 = -MgL/2$. Mặt bàn nhẵn, nên $\tfrac12 Mv^2 = U_0 - U_1 = Mg(L^2 - a^2)/(2L)$, và
$$ v = \sqrt{\frac{g\,(L^2 - a^2)}{L}} = \sqrt{\frac{9.81 \times (1.0 - 0.04)}{1.0}}\,\mathrm{m/s} = 3.1\,\mathrm{m/s} . $$
Khối lượng của sợi xích không có mặt trong kết quả.
:::

::: solution exr:coaster-friction-start
Ở đỉnh vòng, đoàn tàu cần $v^2 \ge gR$. Nó đã mất một phần mười của $mgh$, nên $0{,}90\,mgh = mg(2R) + \tfrac12 mgR$, và $h = 2{,}5R/0{,}90 = 13{,}9\,\mathrm{m}$. Độ cao này lớn hơn 1,4 m so với 12,5 m khi không có ma sát. Một đoàn tàu thật thì dài, nên không phải toa nào cũng qua đỉnh với tốc độ của khối tâm đoàn tàu. Các nhà thiết kế cũng muốn có một khoảng dự phòng: ở đỉnh vòng, người ngồi trên tàu phải cảm thấy bị ép vào ghế, chứ không chỉ được giữ ở đó.
:::

::: hint exr:curl-free-potential
Lấy đạo hàm của $U$ theo $y$ trước: chỉ tích phân thứ hai phụ thuộc vào $y$, và định lí cơ bản của giải tích cho $-\partial U/\partial y = F_y(x, y)$. Với $x$, lấy đạo hàm dưới dấu tích phân thứ hai, dùng $\partial F_y/\partial x = \partial F_x/\partial y$, rồi lấy tích phân theo $t$ từ 0 đến $y$. Các số hạng cộng lại thành $F_x(x, y)$. Với $\mathbf{F}_1$, bạn được $U = 0 - \int_0^y cx\,\mathrm{d}t = -cxy$, như trong chương.
:::
