---
title: Tóm tắt
source: content/B2-energy-and-environmental-physics/04-heat-engines-and-power-plants/summary.md
source_hash: "e738c6ea"
translator: agent
reviewed_by: ""
---

- Nhiệt đi đâu. Trong một nhà máy than $\qty{650}{MW}$ với hơi ở $\qty{566}{°C}$, cứ 100 phần nhiệt của than thì 39 phần tới lưới điện. Thêm 48 phần đi vào nước làm mát và 13 phần bay lên ống khói (@fig:pwp-opening).
- Giới hạn Carnot. Hơi ở $\qty{565}{°C}$ và dòng sông ở $\qty{30}{°C}$ cho phép nhiều nhất $\eta_\mathrm{C} = 1 - T_\mathrm{c}/T_\mathrm{h} = 0{,}638$ (@ex:pwp-carnot). Nhà máy thiết kế đạt 38,6 phần trăm, khoảng 60 phần trăm giới hạn ấy.
- Ngọn lửa. Cacbon cháy trong lượng không khí dư 20 phần trăm, không mất nhiệt, đạt khoảng $\qty{2160}{K}$. Giới hạn Carnot của nó, 0,86, chỉ đúng với jun đầu tiên. Khí nguội đi khi nhả nhiệt, và với toàn bộ nhiệt của nó xuống tới $\qty{303}{K}$, giới hạn là khoảng 0,68. Mỗi jun truyền từ khí ở $\qty{2160}{K}$ sang hơi ở $\qty{838}{K}$ sinh ra $\qty{7.30e-4}{J/K}$ entropy và làm mất $\qty{0.221}{J}$ công.
- Kim loại. Thép phải bền hàng chục năm ở nhiệt độ và áp suất cao, nên hơi luôn nguội hơn ngọn lửa nhiều. Các nhà máy cận tới hạn đạt tới 38 phần trăm, các nhà máy siêu siêu tới hạn ở $\qty{620}{°C}$ đạt tới 45 phần trăm, tính theo nhiệt trị thấp.
- Một động cơ sinh công suất. Một động cơ thuận nghịch trong là thuận nghịch ở bên trong, và nhận, nhả nhiệt qua những hiệu nhiệt độ hữu hạn. Ở công suất lớn nhất, hiệu suất của nó là $\eta_\mathrm{CA} = 1 - \sqrt{T_\mathrm{c}/T_\mathrm{h}}$ (@def:pwp-endoreversible), bằng 0,399 với $\qty{838}{K}$ và $\qty{303}{K}$. Các nhà máy than thật nằm thấp hơn nó một chút (@tbl:pwp-plants).
- Hai nhiệt trị. Nhiệt trị cao tính cả ẩn nhiệt của nước trong khói, còn nhiệt trị thấp thì không. Cùng một nhà máy cho 38,6 phần trăm theo nhiệt trị cao và 40,1 phần trăm theo nhiệt trị thấp.
- Chu trình Rankine. Máy bơm, lò hơi, tuabin và bình ngưng đều làm việc với dòng chảy dừng, với $q + w = h_\mathrm{out} - h_\mathrm{in}$. Hiệu suất là $\eta = [(h_3 - h_4) - (h_2 - h_1)]/(h_3 - h_2)$ (@eq:pwp-rankine).
- Máy bơm. Một máy bơm lí tưởng cần $w_\mathrm{p} = v(p_2 - p_1)$ (@eq:pwp-pump), bằng $\qty{10.09}{kJ/kg}$ từ $\qty{10}{kPa}$ lên $\qty{10}{MPa}$. Con số đó chưa tới 1 phần trăm công của tuabin, vì nước bị nén khi còn ở thể lỏng.
- Một chu trình đơn giản. Giữa $\qty{10}{MPa}$ và $\qty{10}{kPa}$, với hơi ở $\qty{500}{°C}$, các bảng cho $\eta = 0{,}402$ và phần hơi $x_4 = 0{,}793$ ở cửa ra của tuabin (@ex:pwp-rankine). Một tuabin sinh 85 phần trăm công lí tưởng làm hiệu suất giảm xuống 0,341.
- Nhiệt độ trung bình. Một chu trình lí tưởng có $\eta = 1 - T_\mathrm{c}/\bar T_\mathrm{h}$ với $q_\mathrm{in} = \bar T_\mathrm{h}(s_3 - s_2)$ (@eq:pwp-mean-temp). Trong chu trình đơn giản, $\bar T_\mathrm{h} = \qty{533.3}{K}$, dù hơi đạt tới $\qty{773}{K}$. Trong nhiệt cấp vào, 38 phần trăm làm nóng nước lỏng, 42 phần trăm đun sôi nó và 20 phần trăm làm quá nhiệt hơi.
- Chu trình tốt hơn. Bình ngưng lạnh hơn, hơi nóng hơn, quá nhiệt trung gian và hơi siêu tới hạn nâng hiệu suất lí tưởng, lên tới 0,463 ở $\qty{25}{MPa}$ và $\qty{600}{°C}$ có quá nhiệt trung gian (@tbl:pwp-improve). Quá nhiệt trung gian và hơi nóng hơn còn làm hơi thoát khô hơn. Riêng hơi siêu tới hạn thì làm hơi thoát ướt hơn, nên các nhà máy này đều dùng quá nhiệt trung gian. Các bộ gia nhiệt nước cấp nâng $\bar T_\mathrm{h}$ thêm nữa.
- Nhà máy. Lò hơi 0,881, chu trình hơi 0,463 và phần tự dùng $650/687$ cho hiệu suất tịnh 0,386 của thiết kế. Năm 2023, các nhà máy than của Việt Nam biến khoảng 0,33 nhiệt của than thành điện, một con số gần đúng.
- Chu trình Brayton. Một tuabin khí nén không khí theo tỉ số áp suất $r_p$, đốt nhiên liệu trong đó ở áp suất không đổi rồi cho khí nóng giãn nở. Chu trình lí tưởng cho $\eta = 1 - r_p^{(1-\gamma)/\gamma}$ (@eq:pwp-brayton), bằng 0,575 với $r_p = 20$ và $\gamma = 1{,}4$ (@ex:pwp-brayton). Một cỗ máy thật với $r_p = 20{,}1$ đạt 41 phần trăm.
- Khí nóng. Máy nén tốn phần $T_2/T_3$ công của tuabin, 41 phần trăm với $r_p = 20$ và khí ở $\qty{1644}{K}$. Nếu mỗi cỗ máy mất 10 phần trăm, hiệu suất giảm xuống 0,453. Công có ích của mỗi kilôgam lớn nhất ở $r_p = (T_3/T_1)^{\gamma/(2(\gamma - 1))}$ (@eq:pwp-best-ratio), nên khí nóng hơn cho phép tỉ số cao hơn.
- Khí thải. Một tuabin khí $\qty{329}{MW}$ đạt 41 phần trăm thải ra khoảng $\qty{455}{MW}$ theo khí thải. Ở $\qty{599}{°C}$, khí thải nóng ngang hơi của một nhà máy than.
- Chu trình hỗn hợp. Một lò hơi đặt trên đường khí thải của tuabin khí tạo hơi cho một chu trình hơi nước, chu trình này không đốt nhiên liệu riêng. Với phần $r$ của nhiệt khí thải được nhận vào, $\eta = \eta_1 + r\,\eta_2\,(1 - \eta_1)$ (@eq:pwp-combined). Một tuabin OGT5-4000F cho $\qty{329}{MW}$, và hơi của nó thêm $\qty{156}{MW}$, nên cặp máy đạt 0,604 với $r = 0{,}84$ và $\eta_2 = 0{,}39$ (@ex:pwp-combined).
- Điểm thắt. Nước sôi ở một nhiệt độ, và khí phải nóng hơn nước ở mọi điểm của lò hơi. Với một mức áp suất $\qty{10}{MPa}$, khí ra ở $\qty{149}{°C}$. Áp suất thấp hơn nhận nhiều nhiệt hơn nhưng tạo hơi kém hơn (@tbl:pwp-pressures), nên các nhà máy thật đun sôi nước ở ba mức áp suất.
- Giới hạn của cặp máy. Khí ở $\qty{1644}{K}$ và bình ngưng ở $\qty{306}{K}$ cho phép 0,814. Buồng đốt nhận nhiệt ở nhiệt độ trung bình $\qty{1091}{K}$, cho phép 0,72. Kỉ lục là Keadby 2 với 64,18 phần trăm. Năm 2023, các nhà máy điện khí của Việt Nam biến khoảng 0,50 nhiệt của khí thành điện, một con số gần đúng.
- Suất tiêu hao nhiệt. Nhiên liệu cho mỗi kilôoát giờ là $\mathrm{HR} = \qty{3600}{kJ/(kW h)}/\eta$ (@eq:pwp-heat-rate), bằng $\qty{9000}{kJ/(kW h)}$ với 0,40. Chỉ so sánh các suất tiêu hao nhiệt trên cùng một nhiệt trị, và thô với thô hay tịnh với tịnh.
- Nước làm mát. Một nhà máy than $\qty{1.0}{GW}$ với hiệu suất 38,6 phần trăm đưa $\qty{1.24}{GW}$ tới bình ngưng. Nếu nước chảy qua một lần và ấm lên $\qty{8}{K}$, nó cần $\dot m = \dot Q/(c\,\Delta T) = \qty{3.72e4}{kg/s}$ (@eq:pwp-cooling-flow), và một dòng sông $\qty{500}{m^3/s}$ ấm lên $\qty{0.59}{K}$ (@ex:pwp-cooling). Một tháp giải nhiệt thì làm bay hơi khoảng $\qty{0.5}{t/s}$, $\qty{1.8}{kg}$ cho mỗi kilôoát giờ, và không trả lại lượng nước đó.
- Đồng phát nhiệt điện. Một tuabin dừng ở $\qty{0.1}{MPa}$ nhả nhiệt ở $\qty{100}{°C}$, nơi một thị trấn có thể dùng nó. Khi đó chu trình lí tưởng biến 0,330 nhiệt của nó thành công thay vì 0,402. Nếu tính cả phần công mà nhiệt còn có thể cho, nó đạt 0,48 so với 0,46.
- Nhà máy theo từng giờ. Hiệu suất của mỗi giờ là $\eta = 3{,}6P/H$ với $P$ tính bằng MW và $H$ tính bằng GJ (@eq:pwp-lab-eta). Nhiên liệu nằm trên một đường thẳng $H = H_0 + bP$ (@eq:pwp-fuel-line), nên hiệu suất giảm khi non tải. Tổ máy than Springerville 1 đạt 0,382 ở tải đầy đủ và 0,361 ở nửa tải, chu trình hỗn hợp West Phoenix CC5B đạt 0,465 và 0,430, theo các đường thẳng và theo nhiệt trị cao (@tbl:pwp-lab-fits). Trong các giờ ở $\qty{250}{MW}$ trở lên, công suất của CC5B giảm $\qty{0.200}{MW}$ cho mỗi kelvin của không khí, ít hơn nhiều so với mức mà riêng khối lượng riêng của không khí sẽ cho.

| Đại lượng | Kí hiệu | Công thức | Đơn vị |
| --- | --- | --- | --- |
| hiệu suất Carnot | $\eta_\mathrm{C}$ | $1 - T_\mathrm{c}/T_\mathrm{h}$ | 1 |
| hiệu suất thuận nghịch trong | $\eta_\mathrm{CA}$ | $1 - \sqrt{T_\mathrm{c}/T_\mathrm{h}}$ | 1 |
| công mất trong một dòng nhiệt | $W_\mathrm{lost}$ | $T_0 Q (1/T_2 - 1/T_1)$ | $\mathrm{J}$ |
| dòng chảy dừng, cho mỗi kilôgam | $q + w$ | $h_\mathrm{out} - h_\mathrm{in}$ | $\mathrm{J/kg}$ |
| công của máy bơm lí tưởng | $w_\mathrm{p}$ | $v(p_2 - p_1)$ | $\mathrm{J/kg}$ |
| phần hơi | $x$ | $(s - s_\mathrm{l})/(s_\mathrm{v} - s_\mathrm{l})$ | 1 |
| entanpi của hơi ẩm | $h$ | $h_\mathrm{l} + x(h_\mathrm{v} - h_\mathrm{l})$ | $\mathrm{J/kg}$ |
| hiệu suất của chu trình Rankine | $\eta$ | $[(h_3 - h_4) - (h_2 - h_1)]/(h_3 - h_2)$ | 1 |
| nhiệt độ trung bình của nhiệt cấp vào | $\bar T_\mathrm{h}$ | $q_\mathrm{in}/(s_3 - s_2)$ | $\mathrm{K}$ |
| hiệu suất của chu trình lí tưởng | $\eta$ | $1 - T_\mathrm{c}/\bar T_\mathrm{h}$ | 1 |
| tỉ số áp suất | $r_p$ | $p_2/p_1$ | 1 |
| nhiệt độ sau máy nén đoạn nhiệt | $T_2$ | $T_1 r_p^{(\gamma-1)/\gamma}$ | $\mathrm{K}$ |
| hiệu suất của chu trình Brayton | $\eta$ | $1 - r_p^{(1-\gamma)/\gamma}$ | 1 |
| công nén của chu trình Brayton | $w_\mathrm{c}/w_\mathrm{t}$ | $T_2/T_3$ | 1 |
| tỉ số áp suất tốt nhất | $r_p$ | $(T_3/T_1)^{\gamma/(2(\gamma-1))}$ | 1 |
| hiệu suất của chu trình hỗn hợp | $\eta$ | $\eta_1 + r\,\eta_2\,(1 - \eta_1)$ | 1 |
| nhiệt độ trung bình khi $c_p$ không đổi | $\bar T_\mathrm{h}$ | $(T_3 - T_2)/\ln(T_3/T_2)$ | $\mathrm{K}$ |
| suất tiêu hao nhiệt | $\mathrm{HR}$ | $\qty{3600}{kJ/(kW h)}/\eta$ | $\mathrm{kJ/(kW\,h)}$ |
| lưu lượng nước làm mát | $\dot m$ | $\dot Q/(c\,\Delta T)$ | $\mathrm{kg/s}$ |
| hiệu suất của một giờ | $\eta$ | $3{,}6\,P/H$, $P$ tính bằng MW, $H$ tính bằng GJ | 1 |
| đường nhiên liệu | $H$ | $H_0 + b\,P$ | $\mathrm{GJ}$ |
