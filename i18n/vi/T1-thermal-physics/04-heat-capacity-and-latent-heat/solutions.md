---
title: Lời giải
source: content/T1-thermal-physics/04-heat-capacity-and-latent-heat/solutions.md
source_hash: "01c99785"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cal-ready
1. Theo nguyên lí thứ nhất, $\Delta U = Q + W = 500 + 200 = \qty{700}{J}$.
2. $W = -p\,\Delta V = -\qty{100e3}{Pa} \times \qty{1.0e-3}{m^3} = \qty{-100}{J}$. Khí sinh công \qty{100}{J} lên môi trường xung quanh.
3. Heli là khí đơn nguyên tử, nên $U = \tfrac32 nRT = 1{,}5 \times 2{,}0 \times 8{,}314 \times 300 = \qty{7.48}{kJ}$.
4. $E = Pt = 1500 \times 240 = \qty{360}{kJ}$.
5. $n = 54/27{,}0 = \qty{2.00}{mol}$.
:::

::: answer chk:cal-heat-capacity
1. Theo @eq:cal-specific, $Q = 2{,}0 \times 4186 \times 50 = \qty{419}{kJ}$.
2. $\Delta T = Q/(mc) = 23000/(1{,}2 \times 385) = \qty{49.8}{K}$, khoảng \qty{50}{K}.
3. Theo @eq:cal-molar, $C_\mathrm{m} = 0{,}02698 \times 897 = \qty{24.2}{J/(mol.K)}$. Giá trị này thấp hơn $3R = \qty{24.9}{J/(mol.K)}$ khoảng \qty{3}{\%}.
4. Cốc trà nóng hơn. Thế nhưng khi nguội về nhiệt độ phòng, nó chỉ toả ra $0{,}25 \times 4186 \times 60 = \qty{63}{kJ}$, còn bồn tắm toả ra $150 \times 4186 \times 20 = \qty{12.6}{MJ}$, gấp hai trăm lần.
:::

::: answer chk:cal-calorimetry
1. Cả hai vật đều là nước, nên $c$ bị giản ước trong @eq:cal-mixture: $T_\mathrm{f} = (0{,}50 \times 80 + 0{,}30 \times 20)/0{,}80 = \qty{57.5}{°C}$.
2. $c = 0{,}40 \times 4186 \times 3{,}6/(0{,}20 \times 76{,}4) = \qty{394}{J/(kg.K)}$. Giá trị này gần với đồng, \qty{385}{J/(kg.K)}, hoặc đồng thau.
3. $C_\mathrm{cal} = 0{,}15 \times 449 = \qty{67.4}{J/K}$, và $67{,}4/4186 = \qty{0.016}{kg}$, nên chiếc cốc tương đương \qty{16}{g} nước.
4. Làm tăng. $T_\mathrm{f}$ đã hiệu chỉnh cao hơn, nên nước thu nhiều nhiệt hơn và khối kim loại giảm ít kelvin hơn. Trong @fig:cal-cooling, giá trị tăng từ \qty{827}{J/(kg.K)} lên \qty{890}{J/(kg.K)}.
:::

::: answer chk:cal-cp-cv
1. $C_V = \tfrac32 \times 2{,}0 \times 8{,}314 = \qty{24.9}{J/K}$ và $C_p = \tfrac52 \times 2{,}0 \times 8{,}314 = \qty{41.6}{J/K}$.
2. Ở thể tích không đổi, $Q = \tfrac52 \times 8{,}314 \times 20 = \qty{416}{J}$. Ở áp suất không đổi, $Q = \tfrac72 \times 8{,}314 \times 20 = \qty{582}{J}$. Phần chênh \qty{166}{J} bằng $nR\,\Delta T$, là công nâng pit-tông.
3. $37{,}524 - 29{,}018 = \qty{8.506}{J/(mol.K)}$, cao hơn $R$ khoảng \qty{2.3}{\%}. Cacbon điôxit ở \qty{1}{atm} hơi lệch khỏi khí lí tưởng.
4. Theo @eq:cal-adiabat-temp với $\gamma = 5/3$, $T_2 = 300 \times 3^{2/3} = \qty{624}{K}$.
:::

::: answer chk:cal-latent-heat
1. $Q = mL_\mathrm{f} = 0{,}50 \times \qty{334}{kJ/kg} = \qty{167}{kJ}$.
2. Trong \qty{180}{s}, ấm cấp $2000 \times 180 = \qty{360}{kJ}$. Nhiệt lượng ấy làm sôi cạn $360/2256 = \qty{0.160}{kg}$, tức \qty{160}{g} nước.
3. Nhiệt độ vẫn ở \qty{100}{°C}. Phần nhiệt thêm biến nhiều nước thành hơi hơn mỗi giây, nên nước cạn nhanh hơn.
4. Trà toả nhiệt làm tan nước đá rồi làm nước từ đá ấm lên: $0{,}30 \times 4186 \times (80 - \theta) = 0{,}020 \times 334\,000 + 0{,}020 \times 4186 \times \theta$. Từ đó $\theta = \qty{70.0}{°C}$.
5. Khi sôi, mỗi phân tử phải rời xa mọi phân tử bên cạnh, còn khi nóng chảy nó vẫn chạm chúng. Hơi nước còn đẩy lùi không khí khi nở ra, thực hiện công khoảng \qty{170}{kJ} cho mỗi kilôgam, còn khi nóng chảy công này rất nhỏ.
:::

::: answer chk:cal-dulong-petit
1. $C_\mathrm{m} = 0{,}02698 \times 897 = \qty{24.2}{J/(mol.K)}$, tức $0{,}97 \times 3R$.
2. $c = 3R/M = 24{,}94/0{,}19697 = \qty{127}{J/(kg.K)}$. Các bảng cho \qty{129}{J/(kg.K)}.
3. $c = 24{,}94/127{,}6 = \qty{0.1955}{J/(g.K)}$, tức $0{,}1955/4{,}186 = 0{,}0467$ lần của nước. Giá trị 0,0912 của họ cao gấp 1,95 lần, đúng bằng hệ số mà khối lượng của họ bị thấp đi.
4. $0{,}3740/0{,}0314 = 11{,}91$.
5. Đồng cần \qty{16.0}{J}, còn chì cần \qty{24.4}{J}, nhiều hơn một nửa.
:::

::: answer chk:cal-kettle-lab
1. Ấm ấm lên cùng với nước. Nhiệt dung $C_\mathrm{k}$ của ấm cộng thêm $C_\mathrm{k}\,\Delta T$, khoảng \qty{27}{kJ}, vào mỗi $E$, dù khối lượng nước là bao nhiêu.
2. $0{,}001 \times \qty{3.6}{MJ} = \qty{3.6}{kJ}$. Bằng \qty{2.9}{\%} của \qty{122}{kJ}, hay \qty{1.5}{\%} nếu tính nửa bước.
3. Gần điểm sôi, hơi nước mang ẩn nhiệt đi, và dây nung vẫn chạy trong khi nhiệt độ đứng ở \qty{100}{°C}. Vậy $E$ tăng mà $\Delta T$ không tăng theo. Hệ số góc ra quá cao, và các điểm phân tán hơn, vì mỗi lần đun sôi trong thời gian khác nhau.
4. $c_\mathrm{x} = 627{,}9 \times 4{,}58/(0{,}100 \times 75{,}42) = \qty{381}{J/(kg.K)}$, thấp hơn \qty{4.5}{\%}.
5. Cao hơn. Một gam nước toả $0{,}001 \times 4186 \times 75{,}4 = \qty{316}{J}$ khi nguội xuống $\theta_\mathrm{f}$, và phép tính gán phần này cho đồng xu. Đồng xu toả khoảng \qty{3010}{J}, nên $c_\mathrm{x}$ cao hơn khoảng \qty{10}{\%}, gần \qty{440}{J/(kg.K)}.
:::

## Bài tập

::: answer exr:cal-pan-and-water
(a) \qty{144}{kJ} cho chảo và \qty{670}{kJ} cho nước. (b) 4,67. (c) Chảo, nhanh hơn khoảng 4,7 lần.
:::

::: solution exr:cal-pan-and-water
(a) Theo @eq:cal-specific, chảo cần $2{,}0 \times 897 \times 80 = \qty{144}{kJ}$ và nước cần $2{,}0 \times 4186 \times 80 = \qty{670}{kJ}$. (b) Tỉ số là $4186/897 = 4{,}67$, đúng bằng tỉ số hai nhiệt dung riêng, vì khối lượng và mức nóng lên như nhau. (c) Cùng một bếp cho mỗi thứ cùng công suất, nên thời gian tỉ lệ với nhiệt lượng. Chảo rỗng nóng xong nhanh hơn khoảng 4,7 lần.
:::

::: answer exr:cal-shower
(a) Khoảng \qty{8}{MJ}, tức \qty{2.2}{kW.h}. (b) Khoảng \qty{17}{kW}. (c) Dòng điện lớn, khoảng \qty{70}{A} ở \qty{230}{V}.
:::

::: solution exr:cal-shower
(a) Vòi sen dùng $8 \times 8 = \qty{64}{L}$, tức \qty{64}{kg} nước. Nước nóng thêm \qty{30}{K}, nên $Q = 64 \times 4186 \times 30 = \qty{8.0}{MJ}$. Đó là $8{,}0/3{,}6 = \qty{2.2}{kW.h}$. (b) Nhiệt lượng ấy phải cấp trong \qty{480}{s}, nên công suất là $\qty{8.0}{MJ}/\qty{480}{s} = \qty{17}{kW}$. (c) Ở \qty{230}{V}, công suất \qty{17}{kW} cần dòng điện khoảng \qty{70}{A}. Dây mảnh sẽ nóng lên, nên máy cần dây to và cầu chì riêng.
:::

::: answer exr:cal-water-molar
(a) \qty{75.4}{J/(mol.K)}, tức $9{,}07R$. (b) \qty{25.1}{J/(mol.K)}, gần với đồng. (c) Nước nhẹ so với số nguyên tử của nó, nên một kilôgam nước có rất nhiều nguyên tử để chia nhau nhiệt lượng.
:::

::: solution exr:cal-water-molar
(a) Theo @eq:cal-molar, $C_\mathrm{m} = cM = 4186 \times 0{,}01802 = \qty{75.4}{J/(mol.K)}$. Theo đơn vị $R$, nó bằng $75{,}4/8{,}314 = 9{,}07$. (b) Một mol nước chứa ba mol nguyên tử, nên mỗi mol nguyên tử có $75{,}4/3 = \qty{25.1}{J/(mol.K)}$. Con số này gần với \qty{24.5}{J/(mol.K)} của đồng. (c) Nhiệt lượng cho mỗi nguyên tử ở hai chất gần như nhau. Một kilôgam nước chứa $3/0{,}01802 = 166$ mol nguyên tử, còn một kilôgam đồng chỉ có $1/0{,}0635 = 15{,}7$ mol. Nhiệt dung riêng của nước lớn vì nguyên tử của nó nhẹ.
:::

::: answer exr:cal-sea-and-air
(a) Khoảng \qty{10}{MJ/K} cho mỗi mét vuông. (b) Khoảng \qty{2.5}{m}. (c) Lớp \qty{100}{m} trên cùng của biển có nhiệt dung gấp khoảng 40 lần khí quyển phía trên.
:::

::: hint exr:cal-sea-and-air
Khối lượng cột khí là $\qty{101325}{Pa}/\qty{9.81}{m/s^2}$, khoảng mười tấn cho mỗi mét vuông.
:::

::: solution exr:cal-sea-and-air
(a) Khối lượng không khí phía trên một mét vuông là $101325/9{,}81 = \qty{10300}{kg}$. Nhiệt dung của nó là $10300 \times 1005 = \qty{10.4}{MJ/K}$. (b) Một lớp nước sâu $d$ có khối lượng $1000\,d$ trên mỗi mét vuông, với $d$ tính bằng mét. Hai nhiệt dung bằng nhau khi $1000 \times 4186 \times d = \qty{10.4}{MJ/K}$, tức $d = \qty{2.5}{m}$. (c) Lớp \qty{100}{m} trên cùng có $1000 \times 100 \times 4186 = \qty{419}{MJ/K}$, gấp khoảng 40 lần không khí. Vì thế các đại dương quyết định nhịp thay đổi của khí hậu.
:::

::: answer exr:cal-coast
(a) Biển nóng lên và nguội đi chậm, và không khí ở Lisboa đến từ biển. (b) Gió và sóng khuấy trộn lớp nước trên cùng, nên một lớp dày cùng chia nhau nhiệt lượng. (c) Lisboa.
:::

::: solution exr:cal-coast
(a) Mùa hè, mặt trời đưa rất nhiều nhiệt vào biển, nhưng nhiệt dung lớn giữ cho biển chỉ ấm lên chút ít. Mùa đông, biển trả lại nhiệt ấy và vẫn ôn hoà. Gió từ biển mang theo không khí có nhiệt độ của nước, nên Lisboa đi theo biển. Đất khô có nhiệt dung nhỏ, nên Madrid đi theo mặt trời. (b) Gió và sóng khuấy trộn vài chục mét nước trên cùng, nên nhiệt của một ngày nắng được chia cho cả lớp dày, chứ không dồn vào lớp mỏng như trên đất liền. Ánh nắng cũng xuyên vào nước tới một độ sâu nào đó. (c) Biển đạt nhiệt độ cao nhất vào cuối hè, nên những tuần nóng nhất ở Lisboa đến muộn hơn ở Madrid.
:::

::: answer exr:cal-two-waters
(a) \qty{44}{°C}. (b) $T_\mathrm{f} = (0{,}200 \times 80 + 0{,}300 \times 20)/0{,}500$. (c) Thấp hơn.
:::

::: solution exr:cal-two-waters
(a) Nhiệt lượng nước nóng toả ra bằng nhiệt lượng nước lạnh nhận vào: $0{,}200 \times 4186 \times (80 - T_\mathrm{f}) = 0{,}300 \times 4186 \times (T_\mathrm{f} - 20)$. Vậy $T_\mathrm{f} = \qty{44}{°C}$. (b) Nhiệt dung riêng triệt tiêu, và $T_\mathrm{f} = (0{,}200 \times 80 + 0{,}300 \times 20)/0{,}500 = \qty{44}{°C}$, là trung bình có trọng số theo khối lượng. (c) Cốc thật nhận một ít nhiệt, và hỗn hợp mất nhiệt ra không khí, nên nhiệt độ cuối thấp hơn.
:::

::: answer exr:cal-unknown-metal
(a) \qty{462}{J/(kg.K)}. (b) Sắt hoặc thép. (c) \qty{432}{J/(kg.K)}, thấp hơn khoảng \qty{6}{\%}.
:::

::: solution exr:cal-unknown-metal
(a) Nước và cốc nóng thêm \qty{6.1}{K}. Chúng nhận vào $(0{,}250 \times 4186 + 0{,}080 \times 897) \times 6{,}1 = \qty{6821}{J}$. Kim loại nguội đi \qty{73.9}{K}, nên $c = 6821/(0{,}200 \times 73{,}9) = \qty{462}{J/(kg.K)}$. (b) Giá trị này gần \qty{449}{J/(kg.K)} của sắt, nên khối kim loại là sắt hoặc thép. (c) Bỏ qua cốc, nhiệt lượng là $0{,}250 \times 4186 \times 6{,}1 = \qty{6384}{J}$, và $c = \qty{432}{J/(kg.K)}$. Kết quả thấp hơn khoảng \qty{6}{\%}, vì đã bỏ mất phần nhiệt cốc nhận vào.
:::

::: answer exr:cal-flask-value
(a) Toả ra \qty{17.9}{kJ} và nhận vào \qty{15.6}{kJ}. (b) \qty{126}{J/K}. (c) Khoảng \qty{30}{g} nước.
:::

::: solution exr:cal-flask-value
(a) Nước nóng nguội đi \qty{21.4}{K} và toả ra $0{,}200 \times 4186 \times 21{,}4 = \qty{17.9}{kJ}$. Nước lạnh nóng thêm \qty{18.6}{K} và nhận vào $0{,}200 \times 4186 \times 18{,}6 = \qty{15.6}{kJ}$. (b) Phần chênh lệch, \qty{2.34}{kJ}, đã đi vào phích, và phích cũng nóng thêm \qty{18.6}{K}. Nhiệt dung của phích là $2344/18{,}6 = \qty{126}{J/K}$. (c) Đương lượng nước là $126/4186 = \qty{0.030}{kg}$, khoảng \qty{30}{g}. Những lần đo sau với phích này, hãy cộng thêm \qty{30}{g} vào khối lượng nước lạnh.
:::

::: answer exr:cal-helium-balloon
(a) \qty{312}{J}. (b) \qty{187}{J}. (c) \qty{125}{J}. (d) \qty{187}{J}.
:::

::: solution exr:cal-helium-balloon
(a) Khi áp suất không đổi, $Q = n C_{p,\mathrm{m}} \Delta T = 0{,}50 \times \tfrac52 \times 8{,}314 \times 30 = \qty{312}{J}$. (b) $\Delta U = n \tfrac32 R \Delta T = \qty{187}{J}$. (c) Công heli thực hiện là $p\,\Delta V = nR\,\Delta T = \qty{125}{J}$, nên $\qty{312}{J} = \qty{187}{J} + \qty{125}{J}$. (d) Trong bình cứng không có công, nên nhiệt lượng là $\Delta U = \qty{187}{J}$.
:::

::: answer exr:cal-gas-data
(a) 8,313; 8,353 và \qty{8.506}{J/(mol.K)}, đều gần $R$. (b) 1,667; 1,401 và 1,293. (c) 3,00; 5,01 và 6,98. Cacbon điôxit tích năng lượng theo nhiều cách hơn một phân tử cứng.
:::

::: solution exr:cal-gas-data
(a) Với heli, $20{,}786 - 12{,}473 = \qty{8.313}{J/(mol.K)}$. Với nitơ là \qty{8.353}{J/(mol.K)}, và với cacbon điôxit là \qty{8.506}{J/(mol.K)}. Tất cả đều gần $R = \qty{8.314}{J/(mol.K)}$, như @eq:cal-cp-cv cho biết. Với cacbon điôxit, độ chênh là \qty{2.3}{\%}, vì gần điểm ngưng tụ nó không hẳn là khí lí tưởng. (b) $\gamma = C_p/C_V$ cho 1,667; 1,401 và 1,293. (c) $2C_V/R$ bằng 3,00 với heli, chất chỉ chuyển động theo ba phương. Nó bằng 5,01 với nitơ, phân tử còn quay quanh hai trục. Với cacbon điôxit nó bằng 6,98. Một phân tử thẳng và cứng sẽ cho 5, nên cacbon điôxit hẳn còn tích năng lượng trong dao động. Phân tử này dễ uốn cong, và ở nhiệt độ phòng dao động uốn của nó đã được kích thích một phần.
:::

::: answer exr:cal-gamma-degrees
(a) $U = \tfrac{f}{2} nRT$. (b) 5/3 và 7/5. (c) $f \geq 3$; $\gamma$ gần 1 nghĩa là phân tử lớn, có nhiều cách tích năng lượng.
:::

::: solution exr:cal-gamma-degrees
(a) Năng lượng trung bình của một phân tử là $\tfrac{f}{2} k_\mathrm{B}T$, nên $U = \tfrac{f}{2} nRT$, và $C_V = \mathrm{d}U/\mathrm{d}T = \tfrac{f}{2} nR$. Theo @eq:cal-cp-cv, $C_p = (\tfrac{f}{2} + 1) nR$. Tỉ số là $\gamma = (f + 2)/f = 1 + 2/f$. (b) Khí đơn nguyên tử có $f = 3$, nên $\gamma = 5/3$. Khí lưỡng nguyên tử ở nhiệt độ phòng còn quay quanh hai trục, nên $f = 5$ và $\gamma = 7/5$. (c) Phân tử nào cũng chuyển động theo ba phương, nên $f \geq 3$ và $\gamma \leq 5/3$. Khi $f$ tăng, $2/f$ tiến về không và $\gamma$ tiến về 1, nhưng không bao giờ bằng 1. $\gamma$ rất gần 1 cho biết phân tử tích năng lượng theo nhiều cách, tức là một phân tử lớn với nhiều kiểu dao động.
:::

::: answer exr:cal-fire-piston
(a) Khoảng \qty{792}{K}, tức \qty{519}{°C}. (b) Có. (c) Khoảng \qty{1537}{K}, tức \qty{1263}{°C}.
:::

::: solution exr:cal-fire-piston
(a) Theo @eq:cal-adiabat-temp, $T V^{\gamma - 1}$ không đổi. Vậy $T_2 = T_1 (V_1/V_2)^{\gamma - 1} = 293{,}15 \times 12^{0{,}40} = \qty{792}{K}$, tức \qty{519}{°C}. (b) Nhiệt độ ấy cao hơn \qty{250}{°C} rất nhiều, nên bông bắt lửa, dù một ít nhiệt rò ra thành ống. (c) Với heli, $\gamma - 1 = 2/3$, và $T_2 = 293{,}15 \times 12^{2/3} = \qty{1537}{K}$. Một mol heli có nhiệt dung nhỏ hơn một mol không khí, nên khi nén cùng tỉ lệ, nó nóng lên nhiều hơn.
:::

::: answer exr:cal-ice-cubes
(a) \qty{33.5}{kJ}. (b) \qty{9.40}{kJ}. (c) Bốn viên.
:::

::: solution exr:cal-ice-cubes
(a) $Q = 0{,}40 \times 4186 \times 20 = \qty{33.5}{kJ}$. (b) Một viên nhận $0{,}025 \times 2100 \times 10 = \qty{525}{J}$ để ấm tới \qty{0}{°C}, rồi $0{,}025 \times 334000 = \qty{8350}{J}$ để tan, rồi $0{,}025 \times 4186 \times 5 = \qty{523}{J}$ để tới \qty{5}{°C}. Tổng là \qty{9.40}{kJ}, phần lớn dành cho việc tan. (c) $33{,}5/9{,}40 = 3{,}56$, nên cần bốn viên. Ba viên thì nước chanh vẫn còn trên \qty{5}{°C}.
:::

::: answer exr:cal-ice-in-water
(a) Nước chỉ có thể toả ra tối đa $C T$ trước khi xuống tới \qty{0}{°C}. (b) $C (T - T_\mathrm{f}) = m L_\mathrm{f} + m c T_\mathrm{f}$. (c) \qty{15.5}{°C}.
:::

::: solution exr:cal-ice-in-water
(a) Nước đá phải nhận $m L_\mathrm{f}$ để tan. Nước chỉ có thể toả ra tối đa $C T$ trước khi chính nó nguội tới \qty{0}{°C}. Nếu $C T < m L_\mathrm{f}$, hỗn hợp dừng ở \qty{0}{°C} và còn lại một ít đá. (b) Nếu đá tan hết, nước nguội từ $T$ xuống $T_\mathrm{f}$ và toả ra $C (T - T_\mathrm{f})$. Nước đá nhận $m L_\mathrm{f}$ để tan, rồi $m c T_\mathrm{f}$ để ấm lên từ \qty{0}{°C}. Cho hai lượng bằng nhau rồi giải: $T_\mathrm{f} = (C T - m L_\mathrm{f})/(C + m c)$. (c) $C = 0{,}300 \times 4186 = \qty{1256}{J/K}$, nên $C T = \qty{31.4}{kJ}$, lớn hơn $m L_\mathrm{f} = 0{,}030 \times 334000 = \qty{10.0}{kJ}$. Đá tan hết, và $T_\mathrm{f} = (31395 - 10020)/(1255{,}8 + 125{,}6) = \qty{15.5}{°C}$.
:::

::: answer exr:cal-steam-burn
(a) \qty{25.2}{kJ}. (b) \qty{2.64}{kJ}. (c) Khoảng 9,5.
:::

::: solution exr:cal-steam-burn
(a) Khi ngưng tụ, hơi nước toả ra $0{,}010 \times 2256000 = \qty{22.6}{kJ}$. Nước ngưng tụ rồi nguội thêm \qty{63}{K} và toả ra $0{,}010 \times 4186 \times 63 = \qty{2.64}{kJ}$. Tổng là \qty{25.2}{kJ}. (b) Nước chỉ nguội đi, và toả ra \qty{2.64}{kJ}. (c) Tỉ số là $25{,}2/2{,}64 = 9{,}5$. Hơi nước lại ngưng tụ ngay trên da, nên nhiệt của nó đến đúng chỗ gây hại nhiều nhất.
:::

::: answer exr:cal-clay-pot
(a) Khoảng \qty{28}{W}. (b) Khoảng \qty{1.9}{h}.
:::

::: solution exr:cal-clay-pot
(a) Một lít nước có khối lượng \qty{1.0}{kg}, và cần \qty{2.42}{MJ} để bay hơi. Một ngày có \qty{86400}{s}, nên công suất trung bình là $2{,}42 \times 10^6/86400 = \qty{28.0}{W}$. (b) Rau quả phải toả ra $Q = 5{,}0 \times 3900 \times 10 = \qty{195}{kJ}$. Với \qty{28.0}{W}, việc này mất $195\,000/28{,}0 = \qty{6960}{s}$, khoảng \qty{1.9}{h}. Nồi thật nguội chậm hơn, vì không khí ấm lọt nhiệt vào qua thành nồi.
:::

::: answer exr:cal-runner
(a) Khoảng \qty{1.5}{kg}. (b) Khoảng \qty{15}{K} trong một giờ. (c) Mồ hôi không bay hơi thì không làm mát, và cơ thể nóng lên rất nhanh.
:::

::: solution exr:cal-runner
(a) Trong một giờ, người chạy sinh ra $1000 \times 3600 = \qty{3.6}{MJ}$ nhiệt. Để mang nó đi, cần $3{,}6/2{,}42 = \qty{1.5}{kg}$ mồ hôi bay hơi. (b) Không mất nhiệt thì cơ thể nóng lên với tốc độ $1000/(70 \times 3500) = \qty{0.0041}{K/s}$, khoảng \qty{15}{K} trong một giờ. Chỉ cần tăng vài kelvin đã nguy hiểm. (c) Không khí ẩm hầu như không nhận thêm hơi nước. Mồ hôi chảy đi mà gần như không mang theo nhiệt, và cơ thể nóng thêm vài kelvin trong chưa đầy một giờ.
:::

::: answer exr:cal-orange-frost
(a) Nước khi đông đặc toả ra ẩn nhiệt ở \qty{0}{°C}. (b) Khi nước đã đông hết, băng nguội xuống dưới \qty{0}{°C}, kéo theo cả quả.
:::

::: solution exr:cal-orange-frost
(a) Không khí lạnh lấy nhiệt từ quả ướt. Chừng nào nước lỏng còn đang đông lại trên quả, nhiệt ấy đến từ ẩn nhiệt của nước, \qty{334}{kJ} cho mỗi kilôgam. Hỗn hợp nước đá và nước giữ ở \qty{0}{°C}, nên quả cũng ở đó. Thịt quả cam chỉ đông dưới khoảng \qty{-2}{°C}, nên nó an toàn. (b) Nếu ngừng phun, phần nước cuối cùng đông lại và không toả thêm nhiệt nữa. Băng và quả khi ấy nguội dần về nhiệt độ của không khí. Tệ hơn, băng có thể thăng hoa thành hơi, lấy thêm nhiệt từ quả.
:::

::: answer exr:cal-heating-program
(b) \qty{21}{s}, \qty{188}{s}, \qty{397.3}{s} và \qty{1525.3}{s}; các bước thời gian cho 21, 188, 398 và \qty{1526}{s}. (c) Mỗi đoạn kéo dài gấp đôi; nhiệt độ của các đoạn nằm ngang giữ nguyên.
:::

::: solution exr:cal-heating-program
(a) Gói `examples/T1/heatcurve` làm phần (a) và (b), và các phép kiểm thử của nó kiểm tra các thời điểm dưới đây. Gói lưu năng lượng $E$ và tính trạng thái từ đó. Mỗi giai đoạn cần một lượng năng lượng xác định: \qty{42.0}{kJ} để làm ấm nước đá, \qty{334}{kJ} để làm tan, \qty{418.6}{kJ} để làm ấm nước và \qty{2256}{kJ} để làm sôi cạn. Các hằng `M`, `CIce`, `CW`, `LF`, `LV` và `T0` của gói giữ số liệu của bài.

```go file=examples/T1/heatcurve/heatcurve.go region=curve
// State turns the energy e that has gone in into the stage (0 to 4),
// the temperature and the fraction melted or boiled.
func State(e float64) (stage int, t, frac float64) {
    e1 := M * CIce * (0 - T0)
    e2 := e1 + M*LF
    e3 := e2 + M*CW*100
    e4 := e3 + M*LV
    switch {
    case e < e1:
        return 0, T0 + e/(M*CIce), 0
    case e < e2:
        return 1, 0, (e - e1) / (M * LF)
    case e < e3:
        return 2, (e - e2) / (M * CW), 1
    case e < e4:
        return 3, 100, (e - e3) / (M * LV)
    }
    return 4, 100, 1
}

// Ends steps the time by 1 s with a heater of power p (W), and
// returns the first whole second after the end of each stage.
func Ends(p float64) [4]int {
    var ends [4]int
    e, last := 0.0, 0
    for s := 1; last < 4; s++ {
        e += p * 1.0
        st, _, _ := State(e)
        for ; last < st; last++ {
            ends[last] = s
        }
    }
    return ends
}
```

(b) `Ends(2000)` trả về 21, 188, 398 và \qty{1526}{s}. Thời điểm chính xác là $42000/2000$, $376000/2000$, $794600/2000$ và $3050600/2000$ giây, tức 21, 188, 397,3 và \qty{1525.3}{s}. Bước \qty{1}{s} tìm ra giây nguyên đầu tiên sau mỗi thời điểm, đúng như mong đợi. (c) Với \qty{1.0}{kW}, mỗi giai đoạn kéo dài gấp đôi, và đường cong giãn ra theo trục thời gian. Hai đoạn nằm ngang vẫn ở \qty{0}{°C} và \qty{100}{°C}, vì chúng phụ thuộc áp suất chứ không phụ thuộc bộ đun.
:::

::: answer exr:cal-petit-spread
(a) Giá trị trung bình là 0,3753 và độ lệch chuẩn là 0,0048, tức \qty{1.3}{\%}. Telu nằm xa nhất, thấp hơn giá trị trung bình \qty{2.1}{\%}. (b) 0,3766 và 0,0039, tức \qty{1.0}{\%}. (c) Tốt hơn. Giá trị trung bình cho \qty{25.2}{J/(mol.K)}, bằng $1{,}011 \times 3R$.
:::

::: hint exr:cal-petit-spread
Dùng bảng tính hoặc vài dòng chương trình để cộng. Trong độ lệch chuẩn, chia cho $n - 1$.
:::

::: solution exr:cal-petit-spread
(a) Tổng mười ba tích số là 4,8787, nên giá trị trung bình là $4{,}8787/13 = 0{,}3753$. Tổng bình phương độ lệch khỏi giá trị này là $2{,}746 \times 10^{-4}$. Chia cho 12 được phương sai, và căn bậc hai của nó là độ lệch chuẩn, 0,0048. Con số này bằng \qty{1.3}{\%} giá trị trung bình, đúng như khối thí nghiệm nói. Telu có 0,3675, thấp hơn giá trị trung bình \qty{2.1}{\%}. Bitmut cao hơn \qty{2.1}{\%}, cũng gần như vậy. (b) Bỏ telu và coban, tổng mười một tích số là 4,1427, nên giá trị trung bình là 0,3766, và độ lệch chuẩn là 0,0039, tức \qty{1.0}{\%}. (c) Độ phân tán giảm, nên định luật khớp với mười một hàng này tốt hơn. Hai hàng có nguyên tử khối sai cũng là hai tích số nhỏ nhất. Giá trị trung bình mới cho $0{,}3766 \times 16 \times 4{,}186 = \qty{25.2}{J/(mol.K)}$, bằng $1{,}011 \times 3R$.
:::

::: answer exr:cal-cold-copper
(a) $1{,}93R$, $2{,}72R$ và $2{,}94R$. (b) Khoảng \qty{66.7}{kJ}. (c) \qty{77.7}{kJ}, cao hơn khoảng \qty{16}{\%}.
:::

::: solution exr:cal-cold-copper
(a) Chia cho $R$: $16{,}010/8{,}314 = 1{,}93$, $22{,}631/8{,}314 = 2{,}72$ và $24{,}442/8{,}314 = 2{,}94$. (b) Với mỗi mol, các hình thang cho $\tfrac12 (16{,}010 + 22{,}631) \times 100 = \qty{1932}{J}$ và $\tfrac12 (22{,}631 + 24{,}442) \times 98 = \qty{2307}{J}$, cộng lại \qty{4239}{J}. Một kilôgam chứa $1000/63{,}546 = \qty{15.74}{mol}$, nên nhiệt lượng là \qty{66.7}{kJ}. (c) Lấy $3R$ suốt khoảng, $15{,}74 \times 3 \times 8{,}314 \times 198 = \qty{77.7}{kJ}$. Con số này nhiều hơn số liệu khoảng \qty{16}{\%}, vì nhiệt dung giảm khi đồng lạnh đi.
:::

::: answer exr:cal-kettle-data
(a) \qty{0.0581}{kW.h/kg}, cho \qty{4184}{J/(kg.K)}. (b) Khoảng \qty{22}{kJ}. (c) Nhiệt lượng ấm đun nhận vào và nhiệt mất ra không khí.
:::

::: solution exr:cal-kettle-data
(a) Ba điểm nằm trên một đường thẳng. Hệ số góc là $(0{,}0932 - 0{,}0351)/1{,}000 = \qty{0.0581}{kW.h/kg}$, và \qty{1}{kW.h} bằng \qty{3.6}{MJ}, nên hệ số góc là \qty{209.2}{kJ/kg}. Với mức nóng lên \qty{50.0}{K}, $c = 209200/50{,}0 = \qty{4184}{J/(kg.K)}$. (b) Đường thẳng qua điểm trung bình cho tung độ gốc $0{,}0641 - 0{,}0581 = \qty{0.0060}{kW.h}$, tức \qty{22}{kJ}. (c) Dù không có nước, ấm vẫn cần năng lượng để làm nóng dây đun và thân ấm. Phần ấy như nhau với mọi khối lượng, nên nó dời đường thẳng mà không đổi hệ số góc. Nhiệt thất thoát ra không khí thì khác: nó tăng theo thời gian đun, nên nó làm đường thẳng nghiêng thêm, như bài thực hành cho thấy.
:::
