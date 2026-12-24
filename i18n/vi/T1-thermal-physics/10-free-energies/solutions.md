---
title: "Lời giải"
source: content/T1-thermal-physics/10-free-energies/solutions.md
source_hash: "62da4012"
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

::: answer chk:fre-cells
1. Điện tích là $2{,}0 \times 3600 = \qty{7200}{C}$, nên công là $7200 \times 1{,}2 = \qty{8.6}{kJ}$.
2. Khi mắc nối tiếp, electron qua cả hai viên pin, nên có hai phản ứng lần lượt đẩy nó. Khi mắc song song, nó chỉ qua một trong hai viên. Điện áp đếm số phản ứng trên đường đi của một electron.
3. Mọi thứ đếm được đều gấp đôi: $\Delta G = \qty{-474.2}{kJ}$ và $z = 4$. Điện áp vẫn là \qty{1.23}{V}.
4. Độ dốc của $\mathcal{E}$ âm, nên $\Delta S < 0$, và $T\,\Delta S$ cũng âm. Viên pin toả nhiệt ra phòng.
5. Bằng không. Phản ứng đã dừng, $G$ ở mức thấp nhất, và điện áp bằng không.
:::

::: answer chk:fre-cell-lab
1. Trên dây dẫn có dòng điện, một phần điện áp bị mất. Hai sợi dây riêng gần như không có dòng điện, nên chúng đưa tới đúng điện áp của điện trở. Nếu đo cả dây của đế pin, bạn tính luôn phần mất trên những sợi dây ấy.
2. Chương trình coi mỗi điện áp lớn bằng $5{,}00/4{,}75 = 1{,}053$ lần giá trị thật. Công tỉ lệ với bình phương điện áp, nên kết quả lớn hơn \qty{11}{\%}.
3. $1{,}426^2/10{,}1 \times 3600 = \qty{725}{J}$, tức khoảng \qty{0.72}{kJ}.
4. Một viên pin cho \qty{11.2}{kJ}, tức \qty{0.0031}{kW.h}. Vậy cần khoảng 320 viên, giá chừng 160 euro. Đắt gấp khoảng năm trăm lần điện ở ổ cắm.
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

::: answer exr:fre-cup
(a) Khoảng 8. (b) Khoảng 5. (c) Khoảng \qty{0.5}{MJ/kg}, một phần sáu mươi so với bơ.
:::

::: solution exr:fre-cup
(a) Nước nhận $0{,}25 \times 4186 \times 80 = \qty{84}{kJ}$. Vậy là $84/11 = 7{,}6$, tức 8 viên, nếu không mất chút nhiệt nào. Thực tế phải nhiều hơn, vì cái cốc và không khí cũng ấm lên.

(b) $15 \times 3600 = \qty{54}{kJ}$, và $54/11 = 4{,}9$, nên khoảng 5 viên.

(c) $11/0{,}023 = \qty{480}{kJ/kg}$, tức khoảng \qty{0.5}{MJ/kg}. Bơ có nhiều gấp sáu mươi lần. Một lí do là bơ lấy oxi từ không khí, còn viên pin phải mang oxi theo trong lớp bột đen.
:::

::: answer exr:fre-daniell
(a) \qty{-212.2}{kJ/mol}, \qty{1.10}{V}. (b) \qty{6.1}{kJ}. (c) Tăng \qty{1.1}{mV}.
:::

::: solution exr:fre-daniell
(a) $T\,\Delta S = 298{,}15 \times (-20{,}3) = \qty{-6.1}{kJ/mol}$, nên $\Delta G = -218{,}3 + 6{,}1 = \qty{-212.2}{kJ/mol}$. Điện áp là $212\,200/(2 \times 96\,485) = \qty{1.10}{V}$.

(b) Cứ mỗi mol kẽm, nhiệt lượng $-T\,\Delta S = \qty{6.1}{kJ}$ toả ra phòng. \qty{212.2}{kJ} kia đi theo dây dẫn.

(c) Độ dốc là $\Delta S/(zF_\mathrm{c}) = -20{,}3/192\,970 = \qty{-1.05e-4}{V/K}$. Khi nhiệt độ thay đổi \qty{-10}{K}, điện áp tăng \qty{1.1}{mV}, một phần nghìn giá trị của nó.
:::

::: answer exr:fre-recharge
(a) Đưa vào \qty{11.2}{kJ}, lấy ra \qty{8.3}{kJ}. (b) \qty{2.9}{kJ} đã thành nhiệt.
:::

::: solution exr:fre-recharge
(a) Đưa vào: $2{,}2 \times 3600 \times 1{,}42 = \qty{11.2}{kJ}$. Lấy ra: $1{,}9 \times 3600 \times 1{,}22 = \qty{8.3}{kJ}$. Khoảng ba phần tư quay trở lại.

(b) \qty{2.9}{kJ} thiếu đi đã làm ấm viên pin, phần lớn là trong lúc sạc. Một phần điện tích không làm phản ứng quay đầu mà tách nước ra. Về sau nước hình thành trở lại và toả nhiệt.

(c) Ở điện áp lúc nghỉ, chẳng có gì chạy theo chiều nào. Muốn đẩy dòng điện đi ngược, bộ sạc còn phải trả cho phần công bị mất bên trong viên pin.

(d) Bao nhiêu electron rời viên pin ở đầu này thì bấy nhiêu đi vào ở đầu kia. Bộ sạc sinh công lên chúng, và công ấy đưa các chất trở về như cũ.
:::

::: answer exr:fre-button
(a) \qty{-320.4}{kJ/mol}, \qty{1.66}{V}. (b) \qty{0.79}{g}. (c) \qty{0.19}{g}; nặng thêm. (d) Khoảng \qty{75}{\%}.
:::

::: solution exr:fre-button
(a) Oxi là nguyên tố, nên entanpi của nó tính bằng không, và $\Delta H = \qty{-350.5}{kJ/mol}$. Entropy biến thiên $43{,}2 - 41{,}63 - 205{,}15/2 = \qty{-101.0}{J/(mol.K)}$. Vậy $\Delta G = -350{,}5 + 298{,}15 \times 0{,}1010 = \qty{-320.4}{kJ/mol}$, và $\mathcal{E} = 320\,400/(2 \times 96\,485) = \qty{1.66}{V}$.

(b) Điện tích là $0{,}650 \times 3600 = \qty{2340}{C}$. Nó ứng với $2340/(2 \times 96\,485) = \qty{0.01213}{mol}$ kẽm, tức $0{,}01213 \times 65{,}38 = \qty{0.79}{g}$.

(c) Mỗi mol kẽm cần nửa mol oxi, \qty{16.0}{g}. Vậy viên pin hít vào $0{,}01213 \times 16{,}0 = \qty{0.19}{g}$ và nặng thêm đúng chừng ấy. Đây là loại pin mà bạn có thể dùng một cái cân tốt để biết còn nhiều hay ít.

(d) $1{,}25/1{,}66 = 0{,}75$.

(e) Trong viên pin kiềm, phần lớn chỗ là bột đen, mà bột ấy chỉ để mang oxi. Viên pin cúc áo lấy oxi từ bên ngoài, nên gần như toàn bộ chỗ của nó dành cho kẽm.
:::

::: answer exr:fre-weston
(a) \qty{1.01807}{V}, \qty{-50.1}{\micro V/K}. (b) \qty{-196.5}{kJ/mol}, \qty{-9.67}{J/(mol.K)}, \qty{-199.3}{kJ/mol}. (c) Năm phần mười triệu.
:::

::: solution exr:fre-weston
(a) Ở \qty{25}{°C}, độ chênh là \qty{5}{K}. Số hạng thứ hai là $40{,}6 \times 5 = \qty{203}{\micro V}$, số hạng thứ ba là $0{,}95 \times 25 = \qty{24}{\micro V}$, nên $\mathcal{E} = 1{,}01830 - 0{,}00023 = \qty{1.01807}{V}$. Độ dốc là $-40{,}6 - 2 \times 0{,}95 \times 5 = \qty{-50.1}{\micro V/K}$.

(b) $\Delta G = -2 \times 96\,485 \times 1{,}01807 = \qty{-196.46}{kJ/mol}$. Theo @eq:fre-cell-slope, $\Delta S = 2 \times 96\,485 \times (-50{,}1 \times 10^{-6}) = \qty{-9.67}{J/(mol.K)}$. Khi đó $T\,\Delta S = \qty{-2.88}{kJ/mol}$, và $\Delta H = \Delta G + T\,\Delta S = -196{,}46 - 2{,}88 = \qty{-199.3}{kJ/mol}$.

(c) Điện áp thay đổi $50{,}1 \times 0{,}01 = \qty{0.50}{\micro V}$ trên khoảng \qty{1}{V}, tức năm phần mười triệu. Vì thế người ta mới giữ các bể ổn định đến vậy.

(d) Điện áp cho $\Delta G$, độ dốc của nó cho $\Delta S$. Hai thứ gộp lại cho $\Delta H$. Một vôn kế và một nhiệt kế đã làm thay việc của nhiệt lượng kế.
:::

::: answer exr:fre-inner
(b) 0,97 và \qty{0.21}{W}; 0,77 và \qty{1.3}{W}; 0,50 và \qty{1.9}{W}.
:::

::: solution exr:fre-inner
(a) Dòng điện là $I = \mathcal{E}/(R + r)$. Với điện tích $q$, phản ứng cho $q\mathcal{E}$, còn tải nhận $qIR = q\mathcal{E}\,R/(R + r)$. Phần ấy là $R/(R + r)$.

(b) Với \qty{10}{Ω}, phần ấy là $10/10{,}3 = 0{,}97$, dòng điện là \qty{0.146}{A}, và công suất là $0{,}146^2 \times 10 = \qty{0.21}{W}$. Với \qty{1.0}{Ω}, đó là 0,77; \qty{1.15}{A} và \qty{1.3}{W}. Với \qty{0.30}{Ω}, đó là 0,50; \qty{2.5}{A} và \qty{1.9}{W}.

(c) Một nửa công sẽ làm nóng chính viên pin. Chiếc đèn sáng chưa tới một giờ, và nóng tới mức không cầm được. Muốn dùng pin cho tốt, tải phải có điện trở lớn hơn điện trở của pin rất nhiều.

(d) $R$ tiến tới không, và phần ấy cũng vậy. Toàn bộ $-\Delta G$ thành nhiệt trong viên pin, y như trong cốc kín.
:::

::: hint exr:fre-engine-limit
(b) So sánh $T_0/T_\mathrm{h}$ với $T_0\,\Delta S/\Delta H$. (d) Hỏi xem khí cháy toả nhiệt ở những nhiệt độ nào trong lúc nguội đi, và khi nào hơi nước ngưng thành nước.
:::

::: answer exr:fre-engine-limit
(b) Kể từ $T_\mathrm{h} = \Delta H/\Delta S$, với hiđro là \qty{1750}{K}. (c) Bằng không.
:::

::: solution exr:fre-engine-limit
(a) Chia $\Delta G = \Delta H - T_0\,\Delta S$ cho $\Delta H$.

(b) Động cơ có giới hạn $1 - T_0/T_\mathrm{h}$. Nó cao hơn nếu $T_0/T_\mathrm{h} < T_0\,\Delta S/\Delta H$, tức là nếu $T_\mathrm{h} > \Delta H/\Delta S$. Với hiđro, đó là $285\,800/163{,}3 = \qty{1750}{K}$.

(c) Tại $T_\mathrm{h} = \Delta H/\Delta S$, năng lượng Gibbs $\Delta H - T_\mathrm{h}\,\Delta S$ bằng không. Với $\Delta H$ và $\Delta S$ không đổi, ở đó phản ứng chẳng còn gì thúc đẩy, và cao hơn nữa thì nước tự tách ra. Vậy không ngọn lửa nào của phản ứng này giữ được một vật nóng hơn thế.

(d) Ngọn lửa nóng hơn \qty{1750}{K}, vì nước thật trong ngọn lửa là hơi, và với hơi thì $\Delta S$ nhỏ hơn nhiều. Nhưng khi đó nhiệt không toả ra hết ở \qty{2400}{K}. Khí cháy nguội dần trên đường qua động cơ, và phần lớn nhiệt của nó đến ở những nhiệt độ thấp hơn. \qty{15}{\%} cuối cùng chỉ đến khi hơi ngưng thành nước, dưới \qty{100}{°C}. Tính từng phần theo đúng nhiệt độ của nó thì tổng vẫn dưới $-\Delta G$. Không con đường nào từ cùng điểm đầu tới cùng điểm cuối cho được nhiều hơn.
:::

::: hint exr:fre-pressure
(b) Một mol hiđro ở áp suất $p$ có năng lượng Gibbs nhiều hơn ở \qty{1}{bar} một lượng $RT\ln(p/\qty{1}{bar})$. Vậy phản ứng có nhiều hơn để cho. (d) Một mol nước cần nửa mol oxi. (e) Bây giờ phản ứng là gì, và năng lượng của khí lí tưởng thay đổi thế nào theo áp suất?
:::

::: answer exr:fre-pressure
(a) Hầu như không đổi. (c) \qty{59}{mV}. (d) \qty{10}{mV}. (e) Có, \qty{59}{mV}; từ nhiệt của căn phòng.
:::

::: solution exr:fre-pressure
(a) Nó tăng \qty{5}{\%}. Lôgarit biến thừa số một trăm thành một bước nhỏ.

(b) Các chất ban đầu có thêm $RT\ln(p/\qty{1}{bar})$ năng lượng Gibbs cho mỗi mol, nên $-\Delta G$ lớn thêm chừng ấy. Chia cho $zF_\mathrm{c} = 2F_\mathrm{c}$.

(c) $RT/(2F_\mathrm{c}) = 8{,}314 \times 298{,}15/192\,970 = \qty{12.85}{mV}$, và $\ln 100 = 4{,}605$. Tích là \qty{59}{mV}, cộng thêm vào \qty{1.23}{V}.

(d) Năng lượng Gibbs của nửa mol oxi ở \qty{0.21}{bar} khác đi một lượng $\tfrac12RT\ln 0{,}21$. Lượng này âm, nên điện áp giảm $\tfrac12 \times 12{,}85 \times 1{,}561 = \qty{10}{mV}$.

(e) Hiđro đi từ \qty{100}{bar} sang \qty{1}{bar}, và $\Delta G = -RT\ln 100$. Nó để electron lại ở một bên và nhận electron ở bên kia, nên điện áp là \qty{59}{mV}. Năng lượng của khí lí tưởng không phụ thuộc áp suất. Vậy toàn bộ công đến từ nhiệt của căn phòng, y như ở @ex:fre-gas-work. Viên pin này là một xilanh có pit-tông, làm bằng một tấm màng và hai bản.
:::
