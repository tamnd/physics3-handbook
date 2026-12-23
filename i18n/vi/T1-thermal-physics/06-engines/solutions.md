---
title: Lời giải
source: content/T1-thermal-physics/06-engines/solutions.md
source_hash: "b9ee8c67"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:eng-ready
1. Khí nhận \qty{300}{J} và sinh công \qty{120}{J}, nên $\Delta U = 300 - 120 = \qty{180}{J}$.
2. Trên đường đẳng nhiệt $\Delta U = 0$, nên nhiệt lượng bằng công khí sinh ra, $nRT\ln(V_\mathrm{b}/V_\mathrm{a}) = 0{,}10 \times 8{,}314 \times 400 \times \ln 3 = \qty{365}{J}$.
3. $T = 300 \times 5^{0{,}40} = \qty{571}{K}$.
4. $C_V = \tfrac52 nR = 2{,}5 \times 0{,}20 \times 8{,}314 = \qty{4.16}{J/K}$.
5. Theo chiều kim đồng hồ, khí nở ra ở áp suất cao hơn áp suất lúc bị nén, nên nó sinh công thực lên môi trường xung quanh. Công thực bằng diện tích bên trong đường đi.
:::

::: answer chk:eng-cycles
1. $W_\mathrm{out} = 2{,}0 - 1{,}5 = \qty{0.5}{kJ}$, và $\eta = 0{,}5/2{,}0 = 0{,}25$.
2. Nhà máy lấy $\qty{600}{MW}/0{,}40 = \qty{1500}{MW}$ từ nhiên liệu và nhả $1500 - 600 = \qty{900}{MW}$ vào nước làm mát.
3. Khí chỉ nở ra thì chẳng mấy chốc pit-tông chạm cuối xilanh. Muốn chạy tiếp, khí phải trở về trạng thái ban đầu, và khi đó cả đường đi là một chu trình.
4. Nguyên lí thứ nhất vẫn đúng, vì \qty{1000}{J} vào cho \qty{1000}{J} ra. Nó vi phạm nguyên lí thứ hai theo cách phát biểu của Kelvin: nó biến toàn bộ nhiệt lượng lấy từ một nguồn thành công.
:::

::: answer chk:eng-otto-diesel
1. $\eta = 1 - 8^{-0{,}40} = 0{,}565$.
2. $\eta = 1 - 8^{-2/3} = 1 - 0{,}25 = 0{,}75$.
3. $T = 290 \times 20^{0{,}40} = \qty{961}{K}$.
4. Khi không có nhiên liệu bên trong, không gì có thể bốc cháy trước cuối kì nén, nên động cơ không thể bị kích nổ. Nhiên liệu được phun vào khi không khí đã đủ nóng để đốt cháy nó.
5. Ở thể tích không đổi khí không sinh công, nên theo nguyên lí thứ nhất nhiệt lượng đi hết vào nội năng, $Q = \Delta U = C_V\,\Delta T$.
:::

::: answer chk:eng-stirling
1. $W_\mathrm{out} = nR\,(T_\mathrm{h} - T_\mathrm{c})\ln 2 = 0{,}010 \times 8{,}314 \times 100 \times 0{,}693 = \qty{5.76}{J}$.
2. $\eta = 1 - 300/400 = 0{,}25$.
3. Đường đẳng nhiệt nóng nhận $nRT_\mathrm{h}\ln 2 = \qty{23.05}{J}$, và việc làm nóng ở thể tích không đổi cần $\tfrac52 nR \times \qty{100}{K} = \qty{20.8}{J}$. Vậy $\eta = 5{,}76/(23{,}05 + 20{,}8) = 0{,}131$.
4. Công trong một vòng tỉ lệ với $T_\mathrm{h} - T_\mathrm{c}$. Khi nước nguội đi, mỗi vòng cho ít công hơn, trong khi ma sát vẫn lấy đi gần như cũ.
:::

::: answer chk:eng-carnot
1. $\eta_\mathrm{C} = 1 - 300/600 = 0{,}50$.
2. $\eta_\mathrm{C} = 1 - 293{,}15/373{,}15 = 0{,}214$.
3. Theo @eq:eng-carnot-ratio, $Q_\mathrm{c} = 1000 \times 300/500 = \qty{600}{J}$, nên $W_\mathrm{out} = \qty{400}{J}$.
4. Nguồn nóng nóng hơn cho $1 - 300/510 = 0{,}412$. Nguồn lạnh lạnh hơn cho $1 - 290/500 = 0{,}420$. Nguồn lạnh lạnh hơn thắng. Cả hai thay đổi đều tác động lên tỉ số $T_\mathrm{c}/T_\mathrm{h}$, và \qty{10}{K} là một phần lớn hơn của \qty{300}{K} so với của \qty{500}{K}.
:::

::: answer chk:eng-real
1. $\eta = 3412{,}14/9000 = 0{,}379$.
2. $\eta_\mathrm{C} = 1 - 300/900 = 0{,}667$, và $\eta_\mathrm{CA} = 1 - \sqrt{1/3} = 0{,}423$.
3. $\eta = 0{,}40 + 0{,}35 \times 0{,}60 = 0{,}61$.
4. Nó nhận nhiệt khi không có độ chênh nhiệt độ giữa nguồn và khí, mà qua độ chênh bằng không thì nhiệt chảy chậm vô cùng. Vì thế mỗi chu trình kéo dài vô hạn.
:::

::: answer chk:eng-stirling-lab
1. $f = 0{,}0544 \times 30 - 0{,}43 = 1{,}20$ vòng mỗi giây.
2. Một vòng trong \qty{20}{s} ứng với $0{,}05$ vòng mỗi giây. Quay video trong \qty{40}{s} thì sai số giảm một nửa.
3. Độ chênh nhiệt độ lấy từ hai đầu dò, và mỗi đầu dò có thể lệch tới \qty{0.5}{K}. Hai độ lệch ấy đi thẳng vào $\Delta T$, và phép thử trong cùng một cốc nước đo được chúng.
4. Không khí trong phòng, qua tấm trên, là nguồn nóng. Nước đá là nguồn lạnh.
:::

## Bài tập

::: answer exr:eng-diagram
(a) \qty{300}{J}. (b) 0,25. (c) \qty{12}{kW}, và \qty{36}{kW} nhiệt lượng nhả cho nguồn lạnh.
:::

::: solution exr:eng-diagram
(a) Theo @eq:eng-first-law, $W_\mathrm{out} = 1200 - 900 = \qty{300}{J}$. (b) Theo @eq:eng-efficiency, $\eta = 300/1200 = 0{,}25$. (c) Mỗi giây động cơ chạy 40 chu trình, nên công suất là $40 \times \qty{300}{J}$ mỗi giây, tức \qty{12}{kW}. Nó nhả $40 \times \qty{900}{J}$, tức \qty{36}{kW}, cho nguồn lạnh.
:::

::: answer exr:eng-car-budget
(a) \qty{57}{kW}. (b) \qty{14}{kW} công và \qty{43}{kW} nhiệt. (c) Vào không khí và lốp xe, và cuối cùng tất cả thành nhiệt.
:::

::: solution exr:eng-car-budget
(a) Ở \qty{100}{km/h}, xe đi \qty{100}{km} mất một giờ, nên nó đốt \qty{6.0}{L} trong \qty{3600}{s}. Công suất của nhiên liệu là $6{,}0 \times \qty{34}{MJ}/\qty{3600}{s} = \qty{57}{kW}$. (b) Công suất sinh công là $0{,}25 \times 57 = \qty{14}{kW}$, phần còn lại, \qty{43}{kW}, thoát ra dưới dạng nhiệt qua két nước làm mát và ống xả. (c) Khi xe chạy đều trên đường bằng, công dùng để rẽ không khí và làm lốp biến dạng. Không khí và mặt đường ấm lên, nên cuối cùng toàn bộ năng lượng của nhiên liệu thành nhiệt.
:::

::: answer exr:eng-inventors
(a) Nguyên lí thứ nhất. (b) Có, nhưng hiệu suất 0,40 của nó vượt giới hạn 0,25. (c) Lời khẳng định thứ hai.
:::

::: solution exr:eng-inventors
(a) Động cơ thứ nhất cho ra $1000 + 100 = \qty{1100}{J}$ khi chỉ nhận vào \qty{1000}{J}, tức là nó tạo ra năng lượng, trái với nguyên lí thứ nhất. (b) Động cơ thứ hai cho ra $400 + 600 = \qty{1000}{J}$, nên nguyên lí thứ nhất được thoả mãn. Hiệu suất của nó là $400/1000 = 0{,}40$, nhưng theo @eq:eng-limit, không động cơ nào chạy giữa \qty{400}{K} và \qty{300}{K} vượt được $1 - 300/400 = 0{,}25$. (c) Lời khẳng định thứ hai chỉ bác bỏ được bằng nguyên lí thứ hai. Chương này coi nguyên lí ấy là giả thiết, và Chương 7 dùng nó để chứng minh định lí Carnot.
:::

::: answer exr:eng-watt-duty
(a) 0,0105 và 0,032. (b) Khoảng 3 lần. (c) Khoảng 3,4 triệu pao-bộ cho mỗi pao.
:::

::: solution exr:eng-watt-duty
(a) Một pao than toả ra $0{,}4536 \times \qty{30}{MJ} = \qty{13.61}{MJ}$. Với lượng than ấy, máy Newcomen sinh công $105000 \times \qty{1.356}{J} = \qty{0.1424}{MJ}$, nên $\eta = 0{,}1424/13{,}61 = 0{,}0105$. Máy của Watt sinh $320000 \times \qty{1.356}{J} = \qty{0.434}{MJ}$, nên $\eta = 0{,}032$. (b) $320/105 = 3{,}0$. (c) Với mỗi pao than, nhà máy biến $0{,}34 \times \qty{13.61}{MJ} = \qty{4.63}{MJ}$ thành công, tức $4{,}63 \times 10^6/1{,}356 = 3{,}4$ triệu pao-bộ.
:::

::: answer exr:eng-otto-table
(a) 0,512, 0,565 và 0,630. (b) 0,065. (c) 0,464 và 0,525.
:::

::: solution exr:eng-otto-table
(a) Theo @eq:eng-otto, $1 - 6^{-0{,}40} = 0{,}512$, $1 - 8^{-0{,}40} = 0{,}565$ và $1 - 12^{-0{,}40} = 0{,}630$. (b) $0{,}630 - 0{,}565 = 0{,}065$, tăng thêm một phần chín. (c) Với $\gamma = 1{,}3$, $1 - 8^{-0{,}30} = 0{,}464$ và $1 - 12^{-0{,}30} = 0{,}525$. $\gamma$ thấp hơn làm khí nóng lên ít hơn khi bị nén, và mỗi giá trị giảm khoảng 0,1.
:::

::: answer exr:eng-otto-states
(a) \qty{722}{K} và \qty{2.17}{MPa}. (b) \qty{5.40}{MPa}; \qty{747}{K} và \qty{249}{kPa}. (c) Cả hai cách đều cho 0,585.
:::

::: solution exr:eng-otto-states
(a) $T_2 = 300 \times 9^{0{,}40} = \qty{722}{K}$, và $p_2 = 100 \times 9^{1{,}40} = \qty{2167}{kPa}$. (b) Ở thể tích không đổi, áp suất tăng theo nhiệt độ, $p_3 = 2167 \times 1800/722 = \qty{5400}{kPa}$. Kì sinh công chia nhiệt độ cho $9^{0{,}40} = 2{,}408$, nên $T_4 = \qty{747}{K}$ và $p_4 = 5400/9^{1{,}40} = \qty{249}{kPa}$. (c) $1 - (747 - 300)/(1800 - 722) = 1 - 447/1078 = 0{,}585$, và $1 - 9^{-0{,}40} = 0{,}585$.
:::

::: answer exr:eng-knock
(a) \qty{735}{K}, \qty{804}{K} và \qty{865}{K}. (b) Hỗn hợp nóng hơn khi kết thúc kì nén, gần hơn với nhiệt độ mà nó tự bốc cháy. (c) Sự nén nhân nhiệt độ lên, nên lúc đầu nguội hơn thì lúc cuối cũng nguội hơn.
:::

::: solution exr:eng-knock
(a) $T_2 = 320\,r^{0{,}40}$ cho \qty{735}{K} với $r = 8$, \qty{804}{K} với $r = 10$ và \qty{865}{K} với $r = 12$. (b) $r$ lớn hơn làm hỗn hợp nóng hơn trước khi có tia lửa. Sau đó ngọn lửa còn nén và làm nóng thêm phần chưa cháy. Nếu phần ấy đủ nóng, nó tự bốc cháy cùng một lúc. (c) Nhiệt độ cuối tỉ lệ với nhiệt độ đầu, nên với $r = 10$, lúc đầu thấp hơn \qty{20}{K} thì ở cuối kì nén thấp hơn khoảng \qty{50}{K}. Vì lẽ đó, nhiều động cơ tăng áp làm mát không khí nạp.
:::

::: hint exr:eng-diesel-derive
Dùng $C_p = \gamma C_V$ cho nhiệt lượng nhận vào ở áp suất không đổi. Nhiệt độ sau khi nhận nhiệt là $T_3 = \rho T_2$, và đường đoạn nhiệt cuối đi từ $V_3 = \rho V_1/r$ tới $V_1$.
:::

::: answer exr:eng-diesel-derive
$Q_\mathrm{h} = \gamma C_V (T_3 - T_2)$, $Q_\mathrm{c} = C_V (T_4 - T_1)$, $T_2 = T_1 r^{\gamma-1}$, $T_3 = \rho T_1 r^{\gamma-1}$, $T_4 = \rho^\gamma T_1$, từ đó suy ra @eq:eng-diesel.
:::

::: answer exr:eng-diesel-numbers
(a) \qty{300}{K}, \qty{994}{K}, \qty{2486}{K} và \qty{1082}{K}. (b) 0,625. (c) 0,698 và 0,602.
:::

::: solution exr:eng-diesel-numbers
(a) $T_2 = 300 \times 20^{0{,}40} = \qty{994}{K}$, $T_3 = 2{,}5\,T_2 = \qty{2486}{K}$ và $T_4 = 2{,}5^{1{,}40} \times 300 = \qty{1082}{K}$. (b) Theo @eq:eng-diesel, $\eta = 1 - 20^{-0{,}40} \times (2{,}5^{1{,}40} - 1)/(1{,}40 \times 1{,}5) = 1 - 0{,}3017 \times 1{,}2414 = 0{,}625$. Tính theo $1 - (T_4 - T_1)/(\gamma(T_3 - T_2))$ cũng ra như vậy. (c) Chu trình Otto cho 0,698 ở $r = 20$ và 0,602 ở $r = 10$. Động cơ diesel thua chu trình Otto có cùng tỉ số nén, nhưng nó thắng động cơ xăng mà nó phải cạnh tranh.
:::

::: answer exr:eng-stirling-air
(a) \qty{137}{J}. (b) \qty{274}{J} và 0,50. (c) 0,234.
:::

::: solution exr:eng-stirling-air
(a) Theo @eq:eng-stirling-work, $W_\mathrm{out} = 0{,}050 \times 8{,}314 \times 300 \times \ln 3 = \qty{137}{J}$. (b) Đường đẳng nhiệt nóng nhận $nRT_\mathrm{h}\ln 3 = \qty{274}{J}$, nên $\eta = 137/274 = 0{,}50$, đúng giá trị Carnot $1 - 300/600$. (c) Việc làm nóng ở thể tích không đổi cần thêm $\tfrac52 \times 0{,}050 \times 8{,}314 \times 300 = \qty{312}{J}$, nên $\eta = 137/(274 + 312) = 0{,}234$, chưa tới một nửa.
:::

::: answer exr:eng-regenerator
(a) Cả hai nhiệt lượng đều bằng $C_V(T_\mathrm{h} - T_\mathrm{c})$. (b) Hai nhiệt lượng sẽ khác nhau. (c) Mỗi lớp lưới phải gặp khí ở nhiệt độ gần bằng nhiệt độ của chính nó.
:::

::: solution exr:eng-regenerator
(a) Ở thể tích không đổi khí không sinh công, nên nhiệt lượng của nó bằng $C_V$ nhân với độ biến thiên nhiệt độ. Cả hai bước đều đi giữa $T_\mathrm{c}$ và $T_\mathrm{h}$, và với khí lí tưởng $C_V$ chỉ phụ thuộc vào nhiệt độ. Vậy nhiệt lượng nhả ra ở $V_\mathrm{max}$ bằng nhiệt lượng nhận vào ở $V_\mathrm{min}$. (b) Nếu $C_V$ ở một thể tích lớn hơn, hai nhiệt lượng sẽ khác nhau, và cuối mỗi vòng bộ hồi nhiệt sẽ thừa hoặc thiếu nhiệt. (c) Khí nóng gặp một tấm lưới chỉ có một nhiệt độ ở giữa thì nhả nhiệt qua một độ chênh lớn, và không bao giờ làm khí lạnh nóng trở lại tới $T_\mathrm{h}$ được. Với tấm lưới nóng ở một đầu và lạnh ở đầu kia, mỗi lớp gặp khí ở nhiệt độ gần bằng nhiệt độ của chính nó, nên nhiệt quay lại đúng đường nó đã đến.
:::

::: answer exr:eng-carnot-steps
(a) \qty{17.9}{L} và \qty{7.17}{L}. (b) \qty{762}{J}, \qty{457}{J} và \qty{305}{J}. (c) \qty{831}{J} và \qty{-831}{J}.
:::

::: solution exr:eng-carnot-steps
(a) Trên đường đoạn nhiệt $TV^{\gamma - 1}$ không đổi, nên mỗi đường đoạn nhiệt nhân thể tích với $(500/300)^{2{,}5} = 3{,}586$. Khi đó $V_\mathrm{C} = 5{,}0 \times 3{,}586 = \qty{17.9}{L}$ và $V_\mathrm{D} = 2{,}0 \times 3{,}586 = \qty{7.17}{L}$. (b) $Q_\mathrm{h} = nRT_\mathrm{h}\ln(5{,}0/2{,}0) = 0{,}200 \times 8{,}314 \times 500 \times 0{,}916 = \qty{762}{J}$ và $Q_\mathrm{c} = nRT_\mathrm{c}\ln(V_\mathrm{C}/V_\mathrm{D}) = \qty{457}{J}$, nên $W_\mathrm{out} = \qty{305}{J}$ và $\eta = 0{,}40 = 1 - 300/500$. (c) Trên đường đoạn nhiệt $Q = 0$, nên công khí sinh ra bằng độ giảm của $U$, $C_V\,(T_\mathrm{h} - T_\mathrm{c}) = 2{,}5 \times 0{,}200 \times 8{,}314 \times 200 = \qty{831}{J}$ từ B sang C. Từ D sang A, khí nóng lên đúng \qty{200}{K} ấy, nên nó sinh công \qty{-831}{J}. Hai công triệt tiêu nhau, và công thực chỉ đến từ các đường đẳng nhiệt.
:::

::: answer exr:eng-carnot-hotter
(a) \qty{400}{K}. (b) \qty{600}{K}. (c) \qty{0}{K}, điều mà không nguồn nào có được.
:::

::: solution exr:eng-carnot-hotter
(a) Từ @eq:eng-carnot, $T_\mathrm{h} = T_\mathrm{c}/(1 - \eta) = 300/0{,}75 = \qty{400}{K}$. (b) $300/0{,}50 = \qty{600}{K}$. (c) $\eta = 1$ đòi hỏi $T_\mathrm{c}/T_\mathrm{h} = 0$, tức nguồn lạnh ở độ không tuyệt đối. Không vật nào làm lạnh được tới đó, nên không động cơ nào đạt $\eta = 1$.
:::

::: answer exr:eng-ocean
(a) 0,067 và 0,034. (b) \qty{3.3}{GW} vào và \qty{3.2}{GW} ra. (c) Lưu lượng nước phải cực lớn.
:::

::: solution exr:eng-ocean
(a) $\eta_\mathrm{C} = 1 - 278{,}15/298{,}15 = 0{,}067$, và $\eta_\mathrm{CA} = 1 - \sqrt{278{,}15/298{,}15} = 0{,}034$. (b) Nhiệt lượng vào là $\qty{100}{MW}/0{,}03 = \qty{3.3}{GW}$, và $3{,}33 - 0{,}10 = \qty{3.2}{GW}$ đi vào nước sâu. (c) Nếu nước sâu ấm lên \qty{3}{K}, nó phải chảy với lưu lượng $3{,}2 \times 10^9/(4186 \times 3) = \qty{2.5e5}{kg/s}$, một dòng sông khoảng \qty{250}{m^3} mỗi giây bơm lên từ đáy sâu. Máy bơm và đường ống tốn kém hơn số tiền mà nhiệt lượng không mất tiền tiết kiệm được.
:::

::: answer exr:eng-heat-rates
(a) 0,340, 0,453, 0,327 và 0,311. (b) Chu trình hỗn hợp, than, hạt nhân, tuabin khí. (c) Tuabin khí thải bỏ khí xả nóng mà chu trình hỗn hợp tận dụng.
:::

::: solution exr:eng-heat-rates
(a) Hiệu suất bằng 3412,14 chia cho suất tiêu hao nhiệt. Ta được $3412{,}14/10040 = 0{,}340$ với than, $0{,}453$ với chu trình hỗn hợp, $0{,}327$ với hạt nhân và $0{,}311$ với tuabin khí. (b) Chu trình hỗn hợp tốt nhất, sau đó là than, hạt nhân và tuabin khí chạy riêng. (c) Tuabin khí chạy riêng thải khí xả ra không khí ở vài trăm độ, nên $T_\mathrm{c}$ của nó cao. Chu trình hỗn hợp dùng khí xả ấy để tạo hơi nước, theo @eq:eng-combined, và nhả nhiệt vào không khí hay dòng sông ở gần nhiệt độ phòng.
:::

::: answer exr:eng-combined-three
(a) 0,585. (b) 0,333. (c) Phần nhiệt thoát qua cả hai chu trình bằng tích của các phần mà mỗi chu trình để lọt qua.
:::

::: solution exr:eng-combined-three
(a) $0{,}38 + 0{,}33 \times 0{,}62 = 0{,}585$. (b) $0{,}60 = 0{,}40 + 0{,}60\,\eta_2$ cho $\eta_2 = 0{,}20/0{,}60 = 0{,}333$. (c) $(1 - \eta_1)(1 - \eta_2) = 1 - \eta_1 - \eta_2 + \eta_1\eta_2 = 1 - \eta$. Tuabin khí để lọt qua phần $1 - \eta_1$ của nhiệt lượng, và chu trình hơi nước để lọt qua phần $1 - \eta_2$ của phần ấy. Vậy phần hoàn toàn không thành công là tích của hai phần.
:::

::: hint exr:eng-ca-derive
Nhiệt lượng ra bằng $(1 - \eta)$ lần nhiệt lượng vào. Viết cả hai tốc độ theo $u = 1 - \eta$, và cho chúng có đúng tỉ số ấy. Bạn sẽ được $T_1 = (uT_\mathrm{h} + T_\mathrm{c})/(2u)$.
:::

::: answer exr:eng-ca-derive
$P$ lớn nhất khi $u = \sqrt{T_\mathrm{c}/T_\mathrm{h}}$, nên $\eta = 1 - \sqrt{T_\mathrm{c}/T_\mathrm{h}}$.
:::

::: answer exr:eng-ca-stations
(a) 0,644 và 0,404, 0,480 và 0,279, 0,325 và 0,178, như trong bảng. (b) 0,664 và 0,421. (c) Gần giới hạn Curzon-Ahlborn hơn.
:::

::: solution exr:eng-ca-stations
(a) West Thurrock: $1 - 298{,}15/838{,}15 = 0{,}644$ và $1 - \sqrt{298{,}15/838{,}15} = 0{,}404$. CANDU: $1 - 298{,}15/573{,}15 = 0{,}480$ và $0{,}279$. Larderello: $1 - 353{,}15/523{,}15 = 0{,}325$ và $0{,}178$. (b) Với $T_\mathrm{h} = \qty{873}{K}$ và $T_\mathrm{c} = \qty{293}{K}$, $\eta_\mathrm{C} = 0{,}664$ và $\eta_\mathrm{CA} = 0{,}421$. (c) 0,45 cao hơn giới hạn Curzon-Ahlborn 0,03 và thấp hơn giới hạn Carnot 0,21. Nhà máy hiện đại vượt mô hình đơn giản một chút, nhờ bộ trao đổi nhiệt lớn và hơi nước được nung nóng lại giữa chừng khi đi qua tuabin.
:::

::: answer exr:eng-lab-power
(a) \qty{32.4}{mJ} và \qty{74}{mW}; \qty{20.6}{mJ} và \qty{27}{mW}; \qty{10.6}{mJ} và \qty{5.3}{mW}. (b) Cả công của một vòng lẫn số vòng mỗi giây đều giảm. (c) Khoảng \qty{5.0}{mJ}.
:::

::: solution exr:eng-lab-power
(a) Ở $t = 0$, $\Delta T = \qty{50.25}{K}$, nên công của một vòng là $32{,}2 \times 50{,}25/50 = \qty{32.4}{mJ}$, và với 2,30 vòng mỗi giây thì công suất là \qty{74}{mW}. Ở \qty{20}{min}, $\Delta T = \qty{32.06}{K}$ cho \qty{20.6}{mJ}, và với 1,30 vòng mỗi giây thì được \qty{27}{mW}. Ở \qty{50}{min}, \qty{16.44}{K} cho \qty{10.6}{mJ} và \qty{5.3}{mW}. (b) Công của một vòng giảm theo $\Delta T$, và theo @eq:eng-lab-line, tốc độ quay cũng vậy. Công suất là tích của hai đại lượng này, nên giảm gần như theo $\Delta T\,(\Delta T - \Delta T_0)$. (c) Ở điểm dừng hẳn, công của một vòng vừa đủ bù ma sát khô, nên ma sát ấy lấy đi $32{,}2 \times 7{,}8/50 = \qty{5.0}{mJ}$ mỗi vòng.
:::

::: solution exr:eng-cycle-program
(a) Gói `examples/T1/cycle` làm phần (a) và (b), và các phép kiểm thử của nó kiểm tra các con số dưới đây. `Adiabat` cộng công theo quy tắc hình thang. Còn `Otto` thì cộng công trên hai đường đoạn nhiệt và tìm các nhiệt lượng từ $C_V = nR/(\gamma - 1)$.

```go file=examples/T1/cycle/cycle.go region=otto
// Adiabat returns the work that the gas does as it goes from va to vb
// on the adiabat through (v0, p0), by the trapezoid rule with k steps.
func Adiabat(p0, v0, va, vb float64, k int) float64 {
    p := func(v float64) float64 { return p0 * math.Pow(v0/v, Gamma) }
    h := (vb - va) / float64(k)
    w := 0.5 * (p(va) + p(vb))
    for i := 1; i < k; i++ {
        w += p(va + float64(i)*h)
    }
    return w * h
}

// Otto takes the gas round the cycle with k steps on each adiabat, and
// returns the work out, the heat in and the heat out, each in J.
func Otto(k int) (w, qh, qc float64) {
    n := P1 * V1 / (R * T1)
    cv := n * R / (Gamma - 1)
    v2 := V1 / Ratio
    t2 := T1 * math.Pow(Ratio, Gamma-1)
    t4 := T3 / math.Pow(Ratio, Gamma-1)
    p3 := n * R * T3 / v2
    w = Adiabat(P1, V1, V1, v2, k) + Adiabat(p3, v2, v2, V1, k)
    qh = cv * (T3 - t2)
    qc = cv * (t4 - T1)
    return w, qh, qc
}
```

(b) Các nhiệt lượng là $Q_\mathrm{h} = \qty{727.68}{J}$ và $Q_\mathrm{c} = \qty{289.69}{J}$, nên $Q_\mathrm{h} - Q_\mathrm{c} = \qty{437.99}{J}$. Với $k = 100$, chương trình tìm được $W_\mathrm{out} = \qty{438.26}{J}$ và $\eta = 0{,}60227$. Với $k = 1000$, nó tìm được \qty{437.99}{J} và $\eta = 0{,}601897$, so với $1 - 10^{-0{,}40} = 0{,}601893$ theo @eq:eng-otto. (c) Sai số của công giảm từ \qty{0.27}{J} xuống \qty{0.0027}{J}, tức giảm 100 lần. Quy tắc hình thang có sai số giảm theo $1/k^2$.
:::

::: answer exr:eng-cycle-program
(b) $W_\mathrm{out} = \qty{438.26}{J}$ với $k = 100$ và \qty{437.99}{J} với $k = 1000$, so với $Q_\mathrm{h} - Q_\mathrm{c} = \qty{437.99}{J}$; $\eta = 0{,}601897$ so với 0,601893. (c) Giảm 100 lần.
:::
