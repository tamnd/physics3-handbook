---
title: Lời giải
source: content/B2-energy-and-environmental-physics/05-heat-pumps-and-buildings/solutions.md
source_hash: "ee8fe780"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:bld-ready
1. $K_\mathrm{fr} = \qty{150}{W}/\qty{100}{W} = 1{,}5$.
2. $K_\mathrm{hp} = K_\mathrm{fr} + 1 = 2{,}5$. Máy thải ra $\qty{250}{W}$.
3. $\qty{270}{K}/\qty{30}{K} = 9{,}0$.
4. Các nhiệt trở cộng lại thành $\qty{0.40}{K/W}$, nên $\dot Q = \qty{8}{K}/\qty{0.40}{K/W} = \qty{20}{W}$.
:::

::: answer chk:bld-cop
1. $K_\mathrm{fr} = 3{,}68/0{,}89 = 4{,}13$ và $K_\mathrm{hp} = 5{,}13$. Đường phố nhận $3{,}68 + 0{,}89 = \qty{4.57}{kW}$.
2. $\qty{298.15}{K}/\qty{10}{K} = 29{,}8$.
3. Nước chỉ ngưng tụ trên một bề mặt thấp hơn điểm sương. Một dàn lạnh hơn căn phòng nhưng ấm hơn điểm sương làm mát không khí mà không làm khô nó.
4. Dàn nóng phải chạy nóng hơn đường phố, nên vào một ngày nóng, độ nâng giữa hai dàn tăng lên. Khi đó chất lỏng tới van tiết lưu nóng hơn, phần sôi trong van tiết lưu nhiều hơn, và phần còn lại để lấy nhiệt từ căn phòng ít hơn. Mỗi kilôgam môi chất lạnh mang ít nhiệt hơn, và máy nén cần nhiều công hơn để nâng nó lên áp suất cao hơn.
:::

::: answer chk:bld-labels
1. $L = 3{,}52 \times 10/15 = \qty{2.35}{kW}$.
2. $\mathrm{PLF} = 1 - 0{,}25 \times 0{,}60 = 0{,}85$.
3. Cho mỗi khoảng mang nhiệt $Q$. Điện năng là $Q/3 + Q/6 = Q/2$, nên hệ số là $2Q/(Q/2) = 4$, không phải 4,5.
4. Ba sao: 4,5 ít nhất bằng 3,60 nhưng dưới 4,80.
:::

::: answer chk:bld-walls
1. $R = 0{,}13 + 0{,}100/0{,}04 + 0{,}04 = \qty{2.67}{m^2 K/W}$, nên $U = \qty{0.37}{W/(m^2 K)}$.
2. $\dot Q = 2 \times 15 \times 10 = \qty{300}{W}$.
3. $T_\mathrm{sa} = 35 + (0{,}86 \times 900 - 60)/25 = \qty{63.6}{°C}$.
4. Ánh nắng đi qua kính trong, dù một lớp hay hai lớp. Lớp kính thứ hai thêm nhiệt trở cho dòng nhiệt do chênh lệch nhiệt độ gây ra, nhưng nó chặn rất ít ánh sáng, nên SHGC hầu như không đổi.
:::

## Bài tập

::: answer exr:bld-street-heat
(a) $\qty{141}{kW}$ từ các căn hộ và $\qty{179}{kW}$ ra đường phố. (b) 21 phần trăm.
:::

::: solution exr:bld-street-heat
(a) $40 \times \qty{3.52}{kW} = \qty{141}{kW}$ đi ra khỏi các căn hộ, và $40 \times \qty{4.48}{kW} = \qty{179}{kW}$ đi ra đường phố. (b) Điện là $40 \times \qty{0.96}{kW} = \qty{38}{kW}$, và $0{,}96/4{,}48 = 0{,}21$. Đường phố nhận cả nhiệt của các căn hộ lẫn điện.
:::

::: answer exr:bld-dream-cop
(a) Có, giới hạn là 37,5. (b) Khoảng $\qty{8.7}{K}$. (c) Hai dàn sẽ phải chia nhau một khoảng chênh $\qty{0.7}{K}$, nên quảng cáo không đáng tin.
:::

::: solution exr:bld-dream-cop
(a) Theo @ex:bld-carnot, giới hạn là 37,5, và 15 nhỏ hơn giới hạn đó. (b) Máy đạt $0{,}45 \times T_\mathrm{c}/\Delta T$. Đặt giá trị này bằng 15 cho $\Delta T = 0{,}45 \times \qty{290}{K}/15 = \qty{8.7}{K}$. (c) Dàn lạnh phải lạnh hơn căn phòng và dàn nóng phải nóng hơn đường phố, nên độ nâng giữa hai dàn là $\qty{8}{K}$ của không khí cộng hai khoảng chênh. Hai khoảng chênh sẽ chỉ cộng lại thành $\qty{0.7}{K}$, so với khoảng $\qty{27}{K}$ trong @fig:bld-ladder. Các dàn truyền được $\qty{3.5}{kW}$ qua những khoảng chênh nhỏ như vậy sẽ lớn gấp hàng chục lần mọi dàn đang bán. Lời quảng cáo phải đến từ một phép thử khác, hoặc là sai.
:::

::: answer exr:bld-coil-size
(a) 10,6. (b) $K_\mathrm{fr} = 4{,}83$ và $\qty{0.73}{kW}$. (c) Phần lớn khả năng làm khô của nó.
:::

::: solution exr:bld-coil-size
(a) Độ nâng là $41 - 14 = \qty{27}{K}$, nên giới hạn là $\qty{287.15}{K}/\qty{27}{K} = 10{,}6$. (b) $0{,}454 \times 10{,}64 = 4{,}83$, và $\qty{3.52}{kW}/4{,}83 = \qty{0.73}{kW}$, so với $\qty{0.96}{kW}$ trước đó. (c) Dàn ở $\qty{14}{°C}$ chỉ vừa thấp hơn điểm sương $\qty{14.6}{°C}$, nên ít nước ngưng tụ trên nó. Căn phòng được làm mát nhưng vẫn ẩm. Các nhà sản xuất cân đối giữa hai điều này, và nhiều máy cho người dùng chọn một chế độ làm khô, chạy dàn lạnh hơn.
:::

::: answer exr:bld-three-bins
(a) Ở $\qty{25}{°C}$: $\qty{1.17}{kW}$; 0,305; 0,826; 3,88. Ở $\qty{30}{°C}$: $\qty{2.35}{kW}$; 0,638; 0,909; 3,76. Ở $\qty{35}{°C}$: $\qty{3.52}{kW}$; 1,00; 1,00; 3,67. (b) $\qty{1995}{kW.h}$, $\qty{527}{kW.h}$ và CSPF bằng 3,78. (c) Ba sao.
:::

::: solution exr:bld-three-bins
(a) Theo @eq:bld-load, các tải là $3{,}52 \times 5/15 = \qty{1.17}{kW}$, $3{,}52 \times 10/15 = \qty{2.35}{kW}$ và $\qty{3.52}{kW}$. Công suất lạnh tối đa là 3,85; 3,68 và $\qty{3.52}{kW}$, nên $X$ là 0,305; 0,638 và 1,00. Theo @eq:bld-plf, các hệ số non tải là 0,826; 0,909 và 1,00. Các hệ số khi đầy tải là 4,70; 4,13 và 3,67, nên khi non tải chúng là 3,88; 3,76 và 3,67. (b) Các lượng nhiệt là $600 \times 1{,}17 = \qty{704}{kW.h}$, $400 \times 2{,}35 = \qty{939}{kW.h}$ và $100 \times 3{,}52 = \qty{352}{kW.h}$, tổng cộng $\qty{1995}{kW.h}$. Các điện năng là $704/3{,}88 = 181{,}5$, $939/3{,}76 = 249{,}6$ và $352/3{,}67 = \qty{96.0}{kW.h}$, tổng cộng $\qty{527}{kW.h}$. Theo @eq:bld-cspf, $\mathrm{CSPF} = 1995/527 = 3{,}78$. (c) Nó ít nhất bằng 3,60 và dưới 4,80, nên được ba sao.
:::

::: answer exr:bld-label-cost
(a) $\qty{417}{kW.h}$ và $\qty{288}{kW.h}$. (b) Khoảng $\qty{128}{kW.h}$, hay 0,38 triệu đồng.
:::

::: solution exr:bld-label-cost
(a) Ba sao cần CSPF bằng 3,60 và năm sao cần 5,20. Vậy $1500/3{,}60 = \qty{417}{kW.h}$ và $1500/5{,}20 = \qty{288}{kW.h}$. (b) Khoản tiết kiệm là $\qty{128}{kW.h}$, và $128 \times 3000 = 384000$ đồng, khoảng 0,38 triệu đồng một năm.
:::

::: answer exr:bld-hollow-wall
(a) $U = \qty{1.60}{W/(m^2 K)}$, $\qty{173}{W}$. (b) $U = \qty{0.66}{W/(m^2 K)}$, $\qty{72}{W}$. (c) Cả hai. Gạch đặc cho vào $\qty{228}{W}$, nên gạch rỗng tiết kiệm 24 phần trăm và bê tông khí 69 phần trăm.
:::

::: solution exr:bld-hollow-wall
Hai lớp vữa thêm $2 \times 0{,}015/0{,}93 = \qty{0.032}{m^2 K/W}$ và hai mặt thêm $\qty{0.17}{m^2 K/W}$. (a) $R = 0{,}17 + 0{,}032 + 0{,}220/0{,}52 = \qty{0.625}{m^2 K/W}$, nên $U = \qty{1.60}{W/(m^2 K)}$ và $\dot Q = 1{,}60 \times 12 \times 9 = \qty{173}{W}$. (b) $R = 0{,}17 + 0{,}032 + 0{,}200/0{,}153 = \qty{1.509}{m^2 K/W}$, nên $U = \qty{0.66}{W/(m^2 K)}$ và $\dot Q = \qty{72}{W}$. (c) Quy chuẩn yêu cầu $R \ge \qty{0.56}{m^2 K/W}$, và cả hai đều đạt, gạch rỗng chỉ vừa đủ. Gạch đặc có $U = \qty{2.11}{W/(m^2 K)}$ và cho vào $2{,}11 \times 12 \times 9 = \qty{228}{W}$.
:::

::: answer exr:bld-metal-roof
(a) $U = \qty{4.76}{W/(m^2 K)}$. (b) Màu đen: $\qty{63.6}{°C}$, $\qty{179}{W/m^2}$, $\qty{3.58}{kW}$. Sáng màu: $\qty{42.0}{°C}$, $\qty{76}{W/m^2}$, $\qty{1.52}{kW}$. (c) $\qty{0.98}{kW}$ và $\qty{0.41}{kW}$.
:::

::: solution exr:bld-metal-roof
(a) Với nhiệt chảy xuống, $R = 0{,}17 + 0{,}04 = \qty{0.21}{m^2 K/W}$ và $U = \qty{4.76}{W/(m^2 K)}$. (b) Theo @eq:bld-sol-air, tấm màu đen có $T_\mathrm{sa} = 35 + (774 - 60)/25 = \qty{63.6}{°C}$, nên $q = 4{,}76 \times 37{,}6 = \qty{179}{W/m^2}$ và $\qty{3.58}{kW}$ cho cả mái. Tấm sáng màu có $T_\mathrm{sa} = 35 + (234 - 60)/25 = \qty{42.0}{°C}$, $q = 4{,}76 \times 16{,}0 = \qty{76}{W/m^2}$ và $\qty{1.52}{kW}$. (c) $3{,}58/3{,}67 = \qty{0.98}{kW}$ và $1{,}52/3{,}67 = \qty{0.41}{kW}$. Một hộp sơn sáng màu tiết kiệm hơn nửa kilôoát lúc giữa trưa. Một trần nhà với không khí tĩnh bên trên sẽ tiết kiệm nhiều hơn.
:::

::: answer exr:bld-harmonic
(c) CSPF bằng 4,0, trung bình cộng bằng 4,5.
:::

::: hint exr:bld-harmonic
Với (a), nhiệt của khoảng $j$ là $w_j = n_j L_j$ và điện năng của nó là $w_j/K_j$. Chia hai tổng cho nhau, rồi chia cả tử và mẫu cho $\sum_j w_j$. Với (b), viết $\sum_j w_j = \sum_j \sqrt{w_j K_j}\,\sqrt{w_j/K_j}$ và dùng bất đẳng thức Cauchy-Schwarz; dấu bằng cần mọi $K_j$ như nhau. Với (c), điện năng là $1000/6 + 1000/3 = \qty{500}{kW.h}$ cho $\qty{2000}{kW.h}$ nhiệt. Với (d), hãy nghĩ xem ai trả tiền điện của khoảng có hệ số thấp.
:::
