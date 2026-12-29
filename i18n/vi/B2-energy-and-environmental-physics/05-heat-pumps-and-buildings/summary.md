---
title: Tóm tắt
source: content/B2-energy-and-environmental-physics/05-heat-pumps-and-buildings/summary.md
source_hash: "b2555033"
translator: agent
reviewed_by: ""
---

- Điểm định mức. Một máy điều hòa hai cụm $\qty{3.5}{kW}$ lấy $\qty{3.52}{kW}$ nhiệt từ một căn phòng ở $\qty{27}{°C}$ với $\qty{0.96}{kW}$ điện, và thải $\qty{4.48}{kW}$ ra một đường phố ở $\qty{35}{°C}$ (@fig:bld-opening). $K_\mathrm{fr}$ của nó, mà các nhà sản xuất gọi là EER, bằng 3,67.
- Giới hạn Carnot. Giữa căn phòng và đường phố, $K_\mathrm{fr} \le 300{,}15/8 = 37{,}5$. Một bơm nhiệt làm ấm sàn tới $\qty{35}{°C}$ từ không khí ở $\qty{0}{°C}$ có $K_\mathrm{hp} \le 8{,}80$ (@ex:bld-carnot).
- Các dàn. Dàn lạnh phải lạnh hơn căn phòng, và thấp hơn điểm sương của phòng để làm khô không khí; dàn nóng phải nóng hơn đường phố. Với các dàn ở $\qty{10}{°C}$ và $\qty{45}{°C}$, độ nâng là $\qty{35}{K}$ và giới hạn là 8,09 (@fig:bld-ladder). Máy đạt 0,45 giới hạn ấy.
- Một máy thật. Khi đường phố ấm lên từ $\qty{20}{°C}$ tới $\qty{40}{°C}$, công suất lạnh giảm từ 4,01 xuống $\qty{3.36}{kW}$ và $K_\mathrm{fr}$ từ 5,42 xuống 3,23 (@tbl:bld-daikin). Trong $\qty{3.52}{kW}$, $\qty{2.80}{kW}$ làm mát không khí và phần còn lại ngưng tụ nước. Các quạt lấy $\qty{75}{W}$.
- Non tải. Tải chuẩn bằng không ở $\qty{20}{°C}$ và bằng công suất lạnh tối đa ở $\qty{35}{°C}$ (@eq:bld-load). Một máy một tốc độ mất mát do bật tắt, với $\mathrm{PLF} = 1 - C_\mathrm{D}(1 - X)$ và $C_\mathrm{D} = 0{,}25$ (@eq:bld-plf). Một máy biến tần được lợi khi non tải, vì các dàn của nó làm việc qua những khoảng chênh nhỏ hơn.
- Hệ số theo mùa. CSPF là nhiệt của một mùa chia cho điện năng của mùa đó. Nó là trung bình của các hệ số của các khoảng, có trọng số là nhiệt của chúng, trong đó các nghịch đảo được lấy trung bình (@eq:bld-cspf). Các hệ số thấp được tính nặng hơn.
- Mùa chuẩn. ISO 16358-1 có 1817 giờ từ $\qty{21}{°C}$ tới $\qty{35}{°C}$; Nội Bài có 6494 giờ như vậy trong năm 2024, cùng những giờ nóng hơn (@fig:bld-bins). Máy của @tbl:bld-daikin, chạy ở một tốc độ, có CSPF 3,82 trên mùa chuẩn và 3,79 trên năm của Hà Nội (@ex:bld-cspf).
- Nhãn. TCVN 7830:2021 cho từ một đến năm sao theo CSPF; một máy hai cụm dưới $\qty{4.5}{kW}$ cần 3,10 để được bán và 5,20 để đạt năm sao (@tbl:bld-tcvn). Nhãn châu Âu dùng SEER cho làm lạnh và SCOP cho sưởi ấm, trên các khoảng khác.
- Mùa tính bằng tiền. Với $\qty{2400}{kW.h}$ làm lạnh, CSPF 3,10 cần $\qty{774}{kW.h}$ và CSPF 5,00 cần $\qty{480}{kW.h}$ (@ex:bld-season).
- Hệ số truyền nhiệt U. $U = 1/(R_\mathrm{si} + \sum d_i/k_i + R_\mathrm{se})$, với $R_\mathrm{si} = 0{,}13$, hoặc 0,17 khi nhiệt chảy xuống, và $R_\mathrm{se} = \qty{0.04}{m^2 K/W}$ (@eq:bld-u). Gạch đặc $\qty{220}{mm}$ có $U = 2{,}11$; với $\qty{50}{mm}$ xốp, nó có 0,58 (@ex:bld-brick-wall).
- Cửa sổ. Một lớp kính có $U = 5{,}6$ và hai lớp có 2,9. Dưới nắng, ánh sáng qua kính là tải lớn hơn, và SHGC cùng việc che nắng bên ngoài quan trọng nhất.
- Mặt trời trên mái. $T_\mathrm{sa} = T_\mathrm{o} + (aI - \varepsilon \Delta R)/h_\mathrm{o}$ (@eq:bld-sol-air). Một mái bê tông trần trong không khí ở $\qty{35}{°C}$ dưới $\qty{900}{W/m^2}$ đạt $\qty{56}{°C}$ và cho vào $\qty{103}{W/m^2}$. Gạch men trắng giảm nó xuống 55, và $\qty{50}{mm}$ xốp xuống $\qty{20}{W/m^2}$ (@ex:bld-roof).

| Đại lượng | Kí hiệu | Công thức | Đơn vị |
| --- | --- | --- | --- |
| hệ số làm lạnh | $K_\mathrm{fr}$ | $Q_\mathrm{c}/W_\mathrm{in}$ | 1 |
| giới hạn Carnot của làm lạnh | $K_\mathrm{fr}$ | $\le T_\mathrm{c}/(T_\mathrm{h} - T_\mathrm{c})$ | 1 |
| tải chuẩn | $L$ | $\phi_{35}(t - 20)/(35 - 20)$ | $\mathrm{W}$ |
| hệ số non tải | $\mathrm{PLF}$ | $1 - C_\mathrm{D}(1 - X)$ | 1 |
| hệ số hiệu quả năng lượng theo mùa làm lạnh | $\mathrm{CSPF}$ | $\sum_j n_j L_j / \sum_j (n_j L_j/K_j)$ | 1 |
| hệ số truyền nhiệt U | $U$ | $1/(R_\mathrm{si} + \sum_i d_i/k_i + R_\mathrm{se})$ | $\mathrm{W/(m^2\,K)}$ |
| dòng nhiệt qua một bức tường | $\dot Q$ | $UA(T_\mathrm{o} - T_\mathrm{i})$ | $\mathrm{W}$ |
| nhiệt độ không khí-mặt trời | $T_\mathrm{sa}$ | $T_\mathrm{o} + (aI - \varepsilon \Delta R)/h_\mathrm{o}$ | $\mathrm{K}$ |
