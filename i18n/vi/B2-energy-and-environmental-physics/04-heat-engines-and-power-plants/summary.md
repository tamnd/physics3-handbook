---
title: Tóm tắt
source: content/B2-energy-and-environmental-physics/04-heat-engines-and-power-plants/summary.md
source_hash: "85342588"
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
