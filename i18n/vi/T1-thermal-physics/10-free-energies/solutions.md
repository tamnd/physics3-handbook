---
title: "Lời giải"
source: content/T1-thermal-physics/10-free-energies/solutions.md
source_hash: "5fd489e8"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:fre-ready
1. $Q = RT\ln 2 = 8{,}314 \times 298 \times 0{,}693 = \qty{1.72}{kJ}$. $\Delta U = 0$, và $\Delta S = R\ln 2 = \qty{5.76}{J/K}$.
2. $T_0\,S_\mathrm{made} = 300 \times 2{,}0 = \qty{600}{J}$.
3. $p\,\Delta V = 100 \times 0{,}50 = \qty{50}{J}$.
4. $\mathrm{d}U = T\,\mathrm{d}S - p\,\mathrm{d}V$ và $H = U + pV$.
5. $\partial f/\partial x = 2xy$ và $\partial f/\partial y = x^2$.
:::

::: answer chk:fre-available-work
1. $W_\mathrm{max} = nRT\ln 3 = 2 \times 8{,}314 \times 300 \times 1{,}0986 = \qty{5.48}{kJ}$. Căn phòng trả tất cả, vì năng lượng của khí không đổi.
2. $T_0\,\Delta S - \Delta U = -300 + 500 = \qty{200}{J}$.
3. Không khí lấy mất $100 \times 1{,}0 = \qty{100}{J}$, nên còn \qty{100}{J} có ích.
4. Bằng không. Nó có nhiệt độ và áp suất của căn phòng, và đã nằm ở chỗ thấp nhất có thể. Năng lượng của nó lớn tới đâu thì cũng không phần nào thành công được.
5. Nước nhả nhiệt cho một vật lạnh hơn, và vật ấy được thêm nhiều entropy hơn phần nước mất. Nguyên lí nói về mọi vật cộng lại.
:::

::: answer chk:fre-helmholtz
1. $\Delta S = 600/300 = \qty{2.0}{J/K}$ và $\Delta F = 0 - 300 \times 2{,}0 = \qty{-600}{J}$.
2. Có thể, vì \qty{25}{J} nhỏ hơn \qty{40}{J}. Quá trình không thuận nghịch: \qty{15}{J} công đã bị mất.
3. $p = -\partial F/\partial V = CT/V$. Với $C = nR$ thì đây là khí lí tưởng.
4. Nó đi vào căn phòng dưới dạng nhiệt. Khối nặng nảy lên nảy xuống, khí và pit-tông có ma sát, và dao động tắt dần. Entropy của khối nặng, khí và căn phòng cộng lại tăng lên.
5. Giảm. Ở thể tích không đổi, độ dốc của $F$ theo $T$ là $-S$, mà entropy của khí thì dương.
:::

::: answer chk:fre-gibbs
1. $\Delta G = -50 - 298 \times (-0{,}100) = \qty{-20.2}{kJ}$, nên phản ứng tự chạy. $\Delta G$ đổi dấu ở $50/0{,}100 = \qty{500}{K}$. Trên nhiệt độ ấy nó không chạy.
2. (a) $F$, vì nhiệt độ và thể tích không đổi. (b) $G$, vì nhiệt độ và áp suất không đổi. (c) $U$, vì không có nhiệt trao đổi.
3. $H$ đứng giữa $S$ và $p$. Cả hai đường chéo đều đi xuôi mũi tên, nên $\mathrm{d}H = T\,\mathrm{d}S + V\,\mathrm{d}p$.
4. Theo @eq:fre-dg, đó là thể tích của nước: \qty{1.0}{L} với một kilôgam, tức \qty{100}{J} cho mỗi bar.
5. Hơi nước. Trên \qty{100}{°C} nước tự sôi và bay hơi hết, và điều gì tự xảy ra thì làm $G$ giảm.
:::

## Bài tập

::: answer exr:fre-bath
(a) \qty{12.6}{MJ}. (b) \qty{0.41}{MJ}. (c) Khoảng \qty{3}{\%}.
:::

::: solution exr:fre-bath
(a) $150 \times 4186 \times 20 = \qty{12.6}{MJ}$, bằng \qty{3.5}{kW.h} trên công tơ.

(b) Một kilôgam có \qty{2.73}{kJ}, nên bồn nước có $150 \times 2{,}73 = \qty{410}{kJ}$.

(c) $0{,}410/12{,}6 = 0{,}033$, tức khoảng \qty{3}{\%}. Bình đun đã biến \qty{12.6}{MJ} công thành nhiệt ở \qty{40}{°C}. Như thế \qty{97}{\%} của công đã mất, dù không mất một jun năng lượng nào.
:::

::: answer exr:fre-which-work
(a) Có. (b) Không. (c) Có. (d) Có, một ít. (e) Có.
:::

::: solution exr:fre-which-work
(a) Có. Nước đá lạnh hơn căn phòng, nên một động cơ chạy được giữa căn phòng và nước đá.

(b) Không. Nó có nhiệt độ và áp suất của căn phòng.

(c) Có. Không khí trong phòng đẩy được một pit-tông vào khoảng trống.

(d) Có, một ít. Lớp cao su ép không khí, nên áp suất của nó cao hơn trong phòng. Hãy cho nó thoát ra qua một tuabin nhỏ.

(e) Có. Thả nó xuống bằng một sợi dây làm quay một bánh xe. Ở đây nhiệt độ của nó không có vai trò gì. Năng lượng của độ cao là công đang chờ sẵn.
:::

::: answer exr:fre-scuba
(a) \qty{1.03}{MJ}, tức \qty{1.3}{km}. (b) Khoảng 94 viên. (c) Mất hơn một nửa: còn lại \qty{434}{kJ}.
:::

::: solution exr:fre-scuba
(a) Nhiều người đoán vài chục mét. Theo @ex:fre-three-boxes, với $pV = \qty{240}{kJ}$,
$$ W_\mathrm{av} = 240 \times 5.298 - 199 \times 1.2 = 1271.6 - 238.8 = \qty{1033}{kJ} . $$
Trọng lượng của thợ lặn là $80 \times 9{,}81 = \qty{785}{N}$, nên độ cao là $1033/0{,}785 = \qty{1.3}{km}$.

(b) $1033/11 = 94$ viên pin.

(c) Ở \qty{100}{bar} thì $pV = \qty{120}{kJ}$, và $W_\mathrm{av} = 120 \times 4{,}605 - 118{,}8 = \qty{434}{kJ}$. Đó là \qty{42}{\%} giá trị ban đầu. Một nửa số phân tử đã đi mất, và mỗi phân tử còn lại có nhiều chỗ hơn trước, nên cho được ít hơn.
:::

::: hint exr:fre-lukewarm
(a) Dùng $\ln(1 + u) \approx u - u^2/2$ khi $u$ nhỏ. (d) Chia kết quả của (a) cho $C\,\Delta T$.
:::

::: answer exr:fre-lukewarm
(b) \qty{2.86}{kJ}, lớn hơn \qty{5}{\%}. (d) $\Delta T/(2T_0)$, bằng một nửa hiệu suất của động cơ Carnot khi $\Delta T$ nhỏ.
:::

::: solution exr:fre-lukewarm
(a) Với $u = \Delta T/T_0$, biểu thức trong ngoặc là $\Delta T - T_0(u - u^2/2) = \Delta T - \Delta T + (\Delta T)^2/(2T_0)$. Nhân với $C$.

(b) $4186 \times 20^2/(2 \times 293{,}15) = \qty{2.86}{kJ}$. Giá trị đúng là \qty{2.73}{kJ}, nên ở đây công thức cho kết quả lớn hơn \qty{5}{\%}.

(c) $\Delta T$ xuất hiện dưới dạng bình phương, nên dấu của nó không quan trọng. Với vật lạnh, căn phòng là phía nóng của động cơ.

(d) Tỉ phần là $\Delta T/(2T_0) = 0{,}034$ với nước ở \qty{40}{°C}. Một động cơ Carnot nhận nhiệt ở $T$ không đổi có hiệu suất $\Delta T/T$, bằng 0,064. Nhưng nước nguội dần trong lúc động cơ chạy. Hiệu suất tụt từ giá trị ấy về không, và trung bình vào khoảng một nửa.
:::

::: answer exr:fre-two-moles
(a) $\Delta U = 0$; $\Delta S = \qty{18.3}{J/K}$; $\Delta F = \qty{-5.48}{kJ}$. (b) \qty{5.48}{kJ}. (c) \qty{4.9}{J/K}.
:::

::: solution exr:fre-two-moles
(a) $\Delta U = 0$ khi nhiệt độ không đổi. $\Delta S = 2 \times 8{,}314 \times \ln 3 = \qty{18.27}{J/K}$, nên $\Delta F = -300 \times 18{,}27 = \qty{-5.48}{kJ}$.

(b) Nhiều nhất là $-\Delta F = \qty{5.48}{kJ}$.

(c) Công bị mất là $5{,}48 - 4{,}0 = \qty{1.48}{kJ}$, nên $S_\mathrm{made} = 1480/300 = \qty{4.9}{J/K}$.
:::

::: answer exr:fre-wall
(b) $x = 1/3$, và ở đó hai áp suất bằng nhau. (c) \qty{421}{J}.
:::

::: solution exr:fre-wall
(a) Năng lượng của khí lí tưởng không đổi khi giữ $T$. Các entropy là $R\ln x$ và $2R\ln(1 - x)$, cộng những số hạng không chứa $x$. Vậy $F = -T(S_1 + S_2)$ có dạng đã cho.

(b) $\mathrm{d}F/\mathrm{d}x = -RT\left[1/x - 2/(1 - x)\right]$ bằng không khi $1 - x = 2x$, nên $x = 1/3$. Khi đó một mol có một phần ba thể tích, còn hai mol có hai phần ba. Mỗi mol ở hai bên có cùng thể tích, nên áp suất bằng nhau.

(c) Khi vách ở chính giữa, giá trị trong ngoặc là $3\ln\tfrac12 = -2{,}0794$. Ở $x = 1/3$ nó là $\ln\tfrac13 + 2\ln\tfrac23 = -1{,}0986 - 0{,}8109 = -1{,}9095$. Vậy $F$ giảm $8{,}314 \times 298{,}15 \times 0{,}1699 = \qty{421}{J}$. Một thanh đẩy gắn vào vách đã có thể lấy phần này ra làm công. Vách trượt rồi va đập thì mất tất cả vào căn phòng.
:::

::: answer exr:fre-light
(a) $S = \tfrac43 aT^3V$ và $p = \tfrac13 aT^4$. (b) $U = aT^4V$. (d) $U$ tăng gấp đôi, còn $p$ giữ nguyên.
:::

::: solution exr:fre-light
(a) $S = -\partial F/\partial T = \tfrac43 aT^3V$, và $p = -\partial F/\partial V = \tfrac13 aT^4$.

(b) $U = F + TS = -\tfrac13 aT^4V + \tfrac43 aT^4V = aT^4V$.

(c) $U/(3V) = \tfrac13 aT^4 = p$.

(d) Phần thể tích mới được ánh sáng từ thành hộp lấp đầy, nên $U$ tăng gấp đôi, còn áp suất chỉ phụ thuộc $T$. Khí lí tưởng thì giữ nguyên $U$, và áp suất của nó giảm một nửa. Ánh sáng làm được thế vì có thêm bao nhiêu chỗ thì thành hộp phát thêm bấy nhiêu ánh sáng. Còn số phân tử của chất khí thì cố định.
:::

::: answer exr:fre-potential
(a) $H$. (b) $G$. (c) $U$. (d) $F$.
:::

::: solution exr:fre-potential
(a) $H$. Khí gas cháy ở áp suất của không khí và không sinh công có ích, nên nhiệt lượng nó cấp là $-\Delta H$.

(b) $G$. Pin làm việc ở nhiệt độ của phòng và áp suất của không khí, và công có ích của nó là công điện.

(c) $U$. Không có nhiệt trao đổi, nên mọi công đều lấy từ năng lượng của khí.

(d) $F$. Nhiệt độ là nhiệt độ của bể nước. Thể tích không đổi, nên không mất công cho không khí, và có thể lấy được toàn bộ $-\Delta F$.
:::

::: answer exr:fre-diamond
(a) \qty{+2.9}{kJ}: than chì bền. (c) \qty{1.5}{GPa}. (d) Khoảng \qty{50}{km}.
:::

::: solution exr:fre-diamond
(a) $\Delta S = 2{,}38 - 5{,}74 = \qty{-3.36}{J/K}$, nên $\Delta G = 1{,}9 + 298{,}15 \times 0{,}00336 = \qty{2.9}{kJ}$. Nó dương, nên ở \qty{1}{bar} than chì bền. Kim cương có thể giảm $G$ bằng cách biến thành than chì.

(b) Dấu của $\Delta G$ cho biết biến đổi đi theo chiều nào, chứ không cho biết nhanh hay chậm. Các nguyên tử trong kim cương liên kết rất chặt. Ở nhiệt độ phòng, chờ hết tuổi của Trái Đất cũng chưa thấy gì xảy ra.

(c) Ở nhiệt độ không đổi, $\mathrm{d}(\Delta G) = \Delta V\,\mathrm{d}p$, với $\Delta V = 3{,}417 - 5{,}298 = \qty{-1.881}{cm^3}$. Vậy $\Delta G$ bằng không khi áp suất đã tăng thêm
$$ \Delta p = \frac{\qty{2902}{J}}{\qty{1.881e-6}{m^3}} = \qty{1.54}{GPa} , $$
khoảng mười lăm nghìn lần áp suất của không khí. Kim cương xếp nguyên tử khít hơn, nên áp suất ủng hộ nó.

(d) $1{,}54/0{,}03 = \qty{51}{km}$. Trong đá nóng, số hạng $-T\,\Delta S$ lớn hơn, nên kim cương cần áp suất cao hơn nữa. Chúng đến từ độ sâu hơn \qty{150}{km}.
:::

::: hint exr:fre-vapour
(b) Ở nhiệt độ không đổi, $\mathrm{d}G = V\,\mathrm{d}p$, và $V = RT/p$. (c) Hạ áp suất của hơi cho tới khi $G$ của nó giảm một lượng bằng $\Delta G$ ở (a).
:::

::: answer exr:fre-vapour
(a) \qty{+8.55}{kJ}; không. (c) \qty{3.2}{kPa}. (d) \qty{370}{K}, tức \qty{97}{°C}.
:::

::: solution exr:fre-vapour
(a) $\Delta G = 44{,}00 - 298{,}15 \times 0{,}1189 = \qty{8.55}{kJ}$. Nó dương, nên hơi ở \qty{1}{bar} sẽ ngưng thành nước.

(b) $G_2 - G_1 = \int_{p_1}^{p_2} V\,\mathrm{d}p = \int_{p_1}^{p_2} (RT/p)\,\mathrm{d}p = RT\ln(p_2/p_1)$.

(c) Năng lượng Gibbs của hơi phải giảm \qty{8.55}{kJ}. Vậy $\ln(p/p_1) = -8550/(8{,}314 \times 298{,}15) = -3{,}449$, và $p = 0{,}0318 \times 100 = \qty{3.2}{kPa}$. Đó là áp suất của hơi nằm trên mặt nước ở \qty{25}{°C}. Không khí trong phòng chứa ít hơi hơn thế, nên quần áo phơi mới khô.

(d) $T = 44{,}00/0{,}1189 = \qty{370}{K} = \qty{97}{°C}$. Ở \qty{1}{bar} nước sôi tại \qty{99.6}{°C}. Sai khác nhỏ thôi, dù trên đường đi $\Delta H$ và $\Delta S$ có thay đổi một chút.
:::

::: answer exr:fre-spring-transform
(a) Lực kéo. (b) $g = -m^2/(2k)$.
:::

::: solution exr:fre-spring-transform
(a) $m = \mathrm{d}f/\mathrm{d}x = kx$ là lực mà bạn kéo.

(b) $x = m/k$, nên $g = f - mx = m^2/(2k) - m^2/k = -m^2/(2k)$.

(c) $\mathrm{d}g/\mathrm{d}m = -m/k = -x$.

(d) Vật nặng kéo với lực $m$ và treo thấp hơn một đoạn $x$, nên năng lượng của nó là $-mx$. Cộng với lò xo, ta được $f - mx = g$. Entanpi cũng có dạng ấy: ở đó tải ép vào, nên năng lượng của nó mang dấu cộng.

(e) $x' = -m/k$, và $g - mx' = -m^2/(2k) + m^2/k = m^2/(2k)$. Với $m = kx$, đó là $\tfrac12 kx^2$, đúng năng lượng ban đầu.
:::
