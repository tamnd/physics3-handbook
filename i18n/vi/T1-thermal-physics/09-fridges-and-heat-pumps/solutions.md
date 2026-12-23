---
title: Lời giải
source: content/T1-thermal-physics/09-fridges-and-heat-pumps/solutions.md
source_hash: "95272660"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:frg-ready
1. Theo nguyên lí thứ nhất cho một chu trình, $120 - 50 = \qty{70}{J}$.
2. Theo @eq:sdl-fridge-limit, $255/40 = 6{,}4$ jun nhiệt cho mỗi jun.
3. $0{,}20 \times 2{,}26 = \qty{0.452}{MJ}$.
4. $0{,}10 \times 3{,}6 \times 10^6 = \qty{3.6e5}{J}$, tức \qty{360}{kJ}.
5. $600/300 = \qty{2.0}{J/K}$.
:::

::: answer chk:frg-backward
1. $K_\mathrm{hp} = 3{,}6/1{,}0 = 3{,}6$. Nó lấy từ bên ngoài $3{,}6 - 1{,}0 = \qty{2.6}{kJ}$, nên $K_\mathrm{fr} = 2{,}6$, kém 1 đơn vị.
2. Công suất là $60/1{,}2 = \qty{50}{W}$, và căn phòng nhận $60 + 50 = \qty{110}{W}$.
3. Hiệu suất so công ra với nhiệt lượng vào, và công là một phần của nhiệt lượng ấy. Hệ số hiệu năng so một nhiệt lượng với công vào, và nhiệt lượng mà máy chuyển không được tạo ra từ công.
4. Máy điều hoà trả nhiệt ra đường phố, nên nhiệt rời khỏi căn phòng. Tủ lạnh mở cửa trả nhiệt lại cho chính căn phòng ấy, cộng thêm công của nó.
:::

::: answer chk:frg-carnot-limits
1. Ở \qty{0}{°C}, $293{,}15/20 = 14{,}7$. Ở \qty{-20}{°C}, $293{,}15/40 = 7{,}33$.
2. $253{,}15/40 = 6{,}33$.
3. Nhiệt chỉ tự chảy từ vật ấm hơn sang vật lạnh hơn. Muốn lấy nhiệt từ không khí, các dàn phải lạnh hơn không khí.
4. Giới hạn là $T_\mathrm{h}/(T_\mathrm{h} - T_\mathrm{c})$. Với $T_\mathrm{c} > 0$, mẫu số nhỏ hơn tử số, nên tỉ số lớn hơn 1.
:::

::: answer chk:frg-vapour-compression
1. Chất lỏng đang sôi giữ một nhiệt độ ở áp suất cố định, trong khi nhận một nhiệt lượng lớn cho mỗi kilôgam. Vì thế nó nhận và nhả nhiệt gần như ở hai nhiệt độ cố định, như chu trình Carnot.
2. $x = (271{,}24 - 177{,}40)/(540{,}93 - 177{,}40) = 0{,}258$.
3. Trong dòng chảy, chất lỏng phía sau thực hiện công $p_1 v_1$ lên mỗi kilôgam, và kilôgam ấy thực hiện $p_2 v_2$ lên chất lỏng phía trước. Không có nhiệt và không có công trục, @eq:frg-steady-flow giữ nguyên $u + pv = h$, không phải $u$.
4. Van tiết lưu. Một tuabin thuận nghịch đặt vào chỗ của nó, lấy công của sự giãn nở, sẽ loại bỏ hao phí ấy.
:::

::: answer chk:frg-real
1. $12000/3500 = 3{,}43$. Nó lấy từ không khí $12000 - 3500 = \qty{8500}{kW.h}$.
2. Các chủ nhà trên trang đã chọn đo và chia sẻ, và nhiều người đã thiết kế và chỉnh hệ thống rất kĩ. Dự án lấy đủ kiểu nhà và thợ lắp đặt.
3. Không khí lạnh nhất, và nước chảy ấm nhất để đáp ứng nhu cầu lớn nhất. Độ nâng lớn nhất, nên giới hạn Carnot và hệ số thấp nhất.
4. Nước \qty{14}{°C} với không khí khoảng \qty{23}{°C} cần độ nâng nhỏ. Tủ đông ở \qty{-18}{°C} trong căn bếp ở \qty{22}{°C} cần \qty{40}{K}, chưa kể khoảng chênh ở các dàn.
:::

::: answer chk:frg-fridge-lab
1. Tủ lạnh dùng năng lượng cả khi không chứa gì, vì nhiệt rò vào khoang tủ qua thành và gioăng. Nếu không trừ mức dùng nền, năng lượng ấy sẽ bị tính là công dành cho nước.
2. Nước mất $9{,}0 \times 4186 \times 14{,}2 = \qty{0.535}{MJ} = \qty{0.149}{kW.h}$. Công tơ đọc \qty{0.14}{kW.h}, và mức dùng nền trong hai giờ là $0{,}60 \times 2/24 = \qty{0.05}{kW.h}$. Vậy phần thêm là \qty{0.09}{kW.h}.
3. Căn bếp nhận cả \qty{0.84}{kW.h} điện năng và \qty{0.376}{kW.h} rời khỏi nước, tổng cộng \qty{1.22}{kW.h}.
4. Nhỏ hơn. Nhiệt rò vào khoang tủ nhiều hơn, nên mức dùng nền tăng trong lúc thử. Phần số đọc thêm khi ấy chứa một phần mức tăng ấy, và $K_\mathrm{fr}$ ra thấp.
:::

## Bài tập

::: answer exr:frg-label
(a) 4,0. (b) \qty{6.0}{kW}. (c) 3,0.
:::

::: solution exr:frg-label
(a) Theo @eq:frg-cop, $K_\mathrm{hp} = 8{,}0/2{,}0 = 4{,}0$. (b) Theo @eq:frg-first-law, không khí cho $8{,}0 - 2{,}0 = \qty{6.0}{kW}$. (c) Khi chạy ngược, máy lấy nhiệt từ phía lạnh với cùng công, và theo @eq:frg-plus-one, $K_\mathrm{fr} = 4{,}0 - 1 = 3{,}0$.
:::

::: answer exr:frg-claims
(a) 4,0, 10 và 4,5. (b) Tuyên bố (c). (c) Tuyên bố (b). (d) Tuyên bố (a).
:::

::: solution exr:frg-claims
(a) $K_\mathrm{hp} = 400/100 = 4{,}0$, $1000/100 = 10$ và $450/100 = 4{,}5$. (b) Ở (c), $400 + 100 = 500$, không phải 450, nên \qty{50}{J} biến mất trong mỗi chu trình, trái với @eq:frg-first-law. (c) Giới hạn của @eq:frg-hp-limit là $315/35 = 9{,}0$. Tuyên bố (b) thoả mãn nguyên lí thứ nhất nhưng có hệ số 10, vượt giới hạn. (d) Tuyên bố (a) tuân theo cả hai định luật, ở mức \qty{44}{\%} giới hạn.
:::

::: answer exr:frg-ice
(a) \qty{418}{kJ}. (b) \qty{209}{kJ}, tức \qty{0.058}{kW.h}. (c) \qty{627}{kJ}.
:::

::: solution exr:frg-ice
(a) Để làm nước nguội tới \qty{0}{°C}, cần $1{,}0 \times 4186 \times 20 = \qty{83.7}{kJ}$. Để làm nó đông, cần $1{,}0 \times 334 = \qty{334}{kJ}$. Tổng cộng, $Q_\mathrm{c} = \qty{417.7}{kJ}$. (b) $W_\mathrm{in} = 417{,}7/2{,}0 = \qty{208.9}{kJ}$, và $208{,}9 \times 10^3/(3{,}6 \times 10^6) = \qty{0.058}{kW.h}$. (c) $Q_\mathrm{h} = 417{,}7 + 208{,}9 = \qty{626.6}{kJ}$.
:::

::: answer exr:frg-limits-table
(a) 29,3, 14,7, 9,77 và 7,33. (b) 28,3, 13,7, 8,77 và 6,33. (c) Cả hai đều giảm, và giới hạn của bơm nhiệt luôn trên 1.
:::

::: solution exr:frg-limits-table
(a) Với $T_\mathrm{h} = \qty{293.15}{K}$, độ nâng là \qty{10}{K}, \qty{20}{K}, \qty{30}{K} và \qty{40}{K}. Theo @eq:frg-hp-limit, $293{,}15/10 = 29{,}3$, $293{,}15/20 = 14{,}7$, $293{,}15/30 = 9{,}77$ và $293{,}15/40 = 7{,}33$. (b) Mỗi giới hạn của tủ lạnh kém 1 đơn vị, theo @eq:frg-plus-one. (c) Cả hai giảm khi độ nâng tăng. Giới hạn của bơm nhiệt chỉ dần tới 1 khi $T_\mathrm{c}$ dần tới không. Giới hạn của tủ lạnh xuống dưới 1 khi độ nâng lớn hơn $T_\mathrm{c}$.
:::

::: answer exr:frg-limit-derive
(a) $K_\mathrm{hp} \le T_\mathrm{h}/(T_\mathrm{h} - T_\mathrm{c})$. (b) Hiệu số là $(T_\mathrm{h} - T_\mathrm{c})/(T_\mathrm{h} - T_\mathrm{c}) = 1$. (c) Nó tăng không giới hạn, và nó dần tới 1.
:::

::: solution exr:frg-limit-derive
(a) Theo @eq:frg-first-law, $W_\mathrm{in} = Q_\mathrm{h} - Q_\mathrm{c} = Q_\mathrm{h}(1 - T_\mathrm{c}/T_\mathrm{h})$. Vậy $Q_\mathrm{h}/W_\mathrm{in} = 1/(1 - T_\mathrm{c}/T_\mathrm{h}) = T_\mathrm{h}/(T_\mathrm{h} - T_\mathrm{c})$. Máy thật làm kém hơn, theo định lí Carnot. (b) $T_\mathrm{h}/(T_\mathrm{h} - T_\mathrm{c}) - T_\mathrm{c}/(T_\mathrm{h} - T_\mathrm{c}) = 1$. (c) Khi $T_\mathrm{c}$ dần tới $T_\mathrm{h}$, mẫu số dần tới không và giới hạn tăng không giới hạn. Khi $T_\mathrm{c}$ dần tới không, tỉ số dần tới $T_\mathrm{h}/T_\mathrm{h} = 1$, đúng bằng lò sưởi điện.
:::

::: answer exr:frg-ground
(a) 3,71. (b) 2,76. (c) \qty{27.0}{kW.h} và \qty{36.2}{kW.h}.
:::

::: solution exr:frg-ground
(a) Phía nóng ở \qty{313.15}{K} và phía lạnh ở \qty{2}{°C}, tức \qty{275.15}{K}. Giới hạn là $313{,}15/38 = 8{,}24$, và $0{,}45 \times 8{,}24 = 3{,}71$. (b) Phía lạnh ở \qty{-11}{°C}, tức \qty{262.15}{K}. Giới hạn là $313{,}15/51 = 6{,}14$, và $0{,}45 \times 6{,}14 = 2{,}76$. (c) $100/3{,}71 = \qty{27.0}{kW.h}$ và $100/2{,}76 = \qty{36.2}{kW.h}$.
:::

::: answer exr:frg-box-and-fluid
(a) 17,3. (b) 6,58. (c) Nhiệt phải chảy từ khoang tủ vào dàn lạnh, và từ dàn nóng ra căn bếp.
:::

::: solution exr:frg-box-and-fluid
(a) $277{,}15/16 = 17{,}3$. (b) $263{,}15/40 = 6{,}58$. (c) Nhiệt chỉ chảy theo một độ chênh nhiệt độ, và dòng nhiệt tăng theo độ chênh (@def:htr-coefficient). Các dàn cỡ vừa phải cần khoảng chênh vài kelvin để chuyển hàng chục oát. Dàn lớn hơn cho phép thu hẹp khoảng chênh, với giá cao hơn.
:::

::: answer exr:frg-cycle-30
(a) $x_2 = 0{,}986$ và $h_2 = \qty{590.08}{kJ/kg}$. (b) $q_\mathrm{c} = \qty{269.69}{kJ/kg}$, $w = \qty{49.15}{kJ/kg}$ và $K_\mathrm{fr} = 5{,}49$. (c) Giới hạn là 6,58, nên chu trình đạt \qty{83}{\%} giới hạn ấy. (d) \qty{0.222}{g/s}.
:::

::: solution exr:frg-cycle-30
(a) Máy nén giữ nguyên $s = \qty{2.2975}{kJ/(kg.K)}$. Theo @eq:frg-mix ở \qty{30}{°C}, $x_2 = (2{,}2975 - 1{,}2458)/(2{,}3123 - 1{,}2458) = 0{,}98612$. Khi đó $h_2 = 271{,}24 + 0{,}98612 \times 323{,}33 = \qty{590.08}{kJ/kg}$. (b) Chất lỏng rời dàn ngưng ở thể lỏng với $h_3 = \qty{271.24}{kJ/kg}$, và van tiết lưu giữ nguyên giá trị ấy, theo @eq:frg-throttle. Vậy $q_\mathrm{c} = 540{,}93 - 271{,}24 = \qty{269.69}{kJ/kg}$ và $w = 590{,}08 - 540{,}93 = \qty{49.15}{kJ/kg}$. Khi đó $K_\mathrm{fr} = 269{,}69/49{,}15 = 5{,}49$. (c) $263{,}15/40 = 6{,}58$, và $5{,}49/6{,}58 = 0{,}83$. (d) $60/269{,}69 = \qty{0.222}{g/s}$.
:::

::: answer exr:frg-throttle-loss
(a) $x_4 = 0{,}258$ và $s_4 = \qty{1.2726}{kJ/(kg.K)}$. (b) \qty{0.0268}{kJ/(kg.K)}, và \qty{7.06}{kJ/kg} phần làm lạnh. (c) 6,57, đúng bằng giới hạn Carnot trong phạm vi làm tròn của các bảng.
:::

::: solution exr:frg-throttle-loss
(a) Theo @eq:frg-mix với $h_4 = 271{,}24$, $x_4 = (271{,}24 - 177{,}40)/363{,}53 = 0{,}25814$. Khi đó $s_4 = 0{,}91601 + 0{,}25814 \times 1{,}38149 = \qty{1.27262}{kJ/(kg.K)}$. (b) Chất lỏng vào với $s_3 = 1{,}2458$, nên van tiết lưu tạo ra $1{,}27262 - 1{,}2458 = \qty{0.0268}{kJ/(kg.K)}$. Phần làm lạnh bị mất là $263{,}15 \times 0{,}02682 = \qty{7.06}{kJ/kg}$. (c) Tuabin thuận nghịch giữ nguyên $s = 1{,}2458$, nên $x = (1{,}2458 - 0{,}91601)/1{,}38149 = 0{,}23872$ và $h = 177{,}40 + 0{,}23872 \times 363{,}53 = \qty{264.18}{kJ/kg}$. Phần làm lạnh là $540{,}93 - 264{,}18 = \qty{276.75}{kJ/kg}$. Tuabin trả lại $271{,}24 - 264{,}18 = \qty{7.06}{kJ/kg}$, nên công thực là $49{,}15 - 7{,}06 = \qty{42.09}{kJ/kg}$. Khi đó $K_\mathrm{fr} = 276{,}75/42{,}09 = 6{,}57$, đúng giới hạn 6,58 của @exr:frg-cycle-30.
:::

::: answer exr:frg-compressor
\qty{37.7}{W}.
:::

::: solution exr:frg-compressor
Mỗi giây chất lỏng nhận thêm $0{,}30 \times 10^{-3} \times (640 - 520{,}99) \times 10^3 = \qty{35.7}{W}$ enthalpy. Theo @eq:frg-steady-flow, $q + w = \qty{35.7}{W}$ với $q = \qty{-2}{W}$, nên $w = 35{,}7 + 2 = \qty{37.7}{W}$.
:::

::: answer exr:frg-low-pressure
(a) Isobutan chỉ sôi ở \qty{-25}{°C} khi ở \qty{0.058}{MPa}. (b) Không khí chảy vào, và tủ lạnh làm lạnh kém hơn.
:::

::: solution exr:frg-low-pressure
(a) Chất lỏng sôi ở một nhiệt độ ứng với mỗi áp suất. Để dàn bay hơi chạy ở \qty{-25}{°C}, isobutan ở đó phải ở áp suất sôi của nó. Theo @tbl:frg-states, áp suất ấy là \qty{0.058}{MPa}. (b) Không khí bên ngoài ở khoảng \qty{0.10}{MPa}, nên không khí và hơi ẩm rò vào, chứ isobutan không rò ra. Không khí không ngưng, nên nó tụ lại trong dàn ngưng và làm tăng áp suất ở đó. Khi ấy máy nén tốn nhiều công hơn cho mỗi kilôgam, và tủ lạnh làm lạnh kém hơn. Hơi ẩm cũng có thể đông lại trong van tiết lưu hẹp và làm tắc nó.
:::

::: answer exr:frg-cycle-program
(a) Từ \qty{-30}{°C} tới \qty{0}{°C}: 2,43, 2,75, 3,13, 3,57, 4,11, 4,78 và 5,61, so với các giới hạn 3,47, 3,82, 4,22, 4,69, 5,26, 5,96 và 6,83. (b) Tỉ lệ tăng từ \qty{70}{\%} lên \qty{82}{\%}. (c) Độ nâng nhỏ hơn nghĩa là độ sụt qua van tiết lưu nhỏ hơn.
:::

::: solution exr:frg-cycle-program
(a) Hàm `Cycle` của `examples/T1/cycle/fridge.go` thực hiện từng bước:

```go file=examples/T1/cycle/fridge.go region=fridge
// Cycle takes isobutane round the ideal vapour-compression cycle, with the
// evaporator at c and the condenser at h. The vapour leaves the evaporator
// saturated, the compressor keeps its entropy, the liquid leaves the
// condenser saturated, and the throttle keeps its enthalpy. Cycle returns the
// heat from the box and the work, in kJ/kg, and their ratio K_fr.
func Cycle(c, h Sat) (qc, w, k float64) {
    x2 := (c.Sv - h.Sl) / (h.Sv - h.Sl) // vapour after the compressor
    h2 := h.Hl + x2*(h.Hv-h.Hl)
    qc = c.Hv - h.Hl // h1 - h4, with h4 = h3
    w = h2 - c.Hv    // h2 - h1
    return qc, w, qc / w
}

// Throttle returns the entropy that the throttle makes for each kilogram,
// in kJ/(kg K), and the cooling that it costs, T_c times that, in kJ/kg.
func Throttle(c, h Sat) (ds, lost float64) {
    x4 := (h.Hl - c.Hl) / (c.Hv - c.Hl)
    s4 := c.Sl + x4*(c.Sv-c.Sl)
    ds = s4 - h.Sl
    return ds, c.T * ds
}
```

Với mỗi nhiệt độ của dàn bay hơi, nó lấy $s_1 = s_\mathrm{v}$ và $h_1 = h_\mathrm{v}$ ở đó. Nó tìm $x_2$ và $h_2$ ở \qty{40}{°C} bằng @eq:frg-mix, và $h_4 = h_\mathrm{l}$ ở \qty{40}{°C}. Chương trình cho các hệ số của đáp số, cùng các giới hạn Carnot $T_\mathrm{c}/(313{,}15 - T_\mathrm{c})$. (b) Các tỉ lệ là 0,70, 0,72, 0,74, 0,76, 0,78, 0,80 và 0,82. (c) Van tiết lưu cho chất lỏng sụt qua toàn bộ độ nâng, và một phần của nó sôi để làm lạnh phần còn lại. Phần làm lạnh bị mất ấy tăng nhanh hơn độ nâng, nên độ nâng nhỏ phí ít giới hạn hơn.
:::

::: answer exr:frg-coldest-day
(a) 2,59. (b) Giới hạn là 6,53, và bơm nhiệt đạt \qty{40}{\%} giới hạn ấy.
:::

::: solution exr:frg-coldest-day
(a) $142{,}1/54{,}8 = 2{,}59$. (b) Phía nóng ở $35{,}2 + 5 = \qty{40.2}{°C}$, tức \qty{313.35}{K}, và phía lạnh ở $-1{,}8 - 6 = \qty{-7.8}{°C}$, tức \qty{265.35}{K}. Giới hạn là $313{,}35/48{,}0 = 6{,}53$, và $2{,}59/6{,}53 = 0{,}40$.
:::

::: answer exr:frg-two-samples
(a) \qty{3046}{kW.h}. (b) \qty{4286}{kW.h}. (c) \qty{12000}{kW.h}. (d) Xem lời giải.
:::

::: solution exr:frg-two-samples
(a) $12000/3{,}94 = \qty{3046}{kW.h}$. (b) $12000/2{,}80 = \qty{4286}{kW.h}$. (c) Lò sưởi điện có $K_\mathrm{hp} = 1$, nên nó cần \qty{12000}{kW.h}. (d) Các chủ nhà tự chọn tham gia, và nhiều người đã chọn cỡ, cài đặt và chỉnh hệ thống rất kĩ, thường với nhiệt độ dòng nước thấp. Máy của họ cũng mới hơn, và phần lớn dùng propan. Dự án lấy các ngôi nhà như chúng vốn có, với thợ lắp đặt của thị trường, sớm hơn vài năm.
:::

::: answer exr:frg-air-con
(a) \qty{0.43}{kW}. (b) \qty{1.93}{kW}. (c) Độ nâng lớn hơn, và nhiều nhiệt rò vào phòng hơn.
:::

::: solution exr:frg-air-con
(a) $1{,}5/3{,}5 = \qty{0.43}{kW}$. (b) Theo @eq:frg-first-law, $1{,}5 + 0{,}43 = \qty{1.93}{kW}$. (c) Vào ngày nóng hơn, dàn nóng phải chạy nóng hơn, nên độ nâng tăng và hệ số giảm. Nhiệt cũng vào qua tường và cửa sổ nhiều hơn, nên máy phải chuyển nhiều hơn.
:::

::: answer exr:frg-cooling-data
(a) 5,20, gần với trung vị. (b) 14,6. (c) Khoảng \qty{36}{\%}.
:::

::: solution exr:frg-cooling-data
(a) $79029/15204 = 5{,}20$. Các hệ thống làm mát nhiều nhất kéo tổng hơi lệch khỏi trung vị. (b) Phía lạnh ở $14{,}3 - 5 = \qty{9.3}{°C}$, tức \qty{282.45}{K}, và phía nóng ở $22{,}6 + 6 = \qty{28.6}{°C}$, tức \qty{301.75}{K}. Theo @eq:sdl-fridge-limit, $282{,}45/19{,}3 = 14{,}6$. (c) $5{,}29/14{,}6 = 0{,}36$. Máy bơm, quạt và những lần dừng và chạy với tải nhỏ tốn nhiều phần giới hạn hơn so với mùa đông.
:::

::: answer exr:frg-lab-cooler
(a) \qty{0.167}{kW.h}. (b) Khoảng \qty{0.10}{kW.h}. (c) Bước của công tơ chiếm phần nhỏ hơn trong số đọc lớn hơn.
:::

::: solution exr:frg-lab-cooler
(a) $9{,}0 \times 4186 \times 16 = \qty{0.603}{MJ} = \qty{0.167}{kW.h}$. (b) $0{,}167/1{,}6 = \qty{0.105}{kW.h}$, công tơ hiện khoảng \qty{0.10}{kW.h}. (c) Bước \qty{0.01}{kW.h} bằng \qty{10}{\%} của \qty{0.10}{kW.h} nhưng chỉ bằng \qty{4}{\%} của \qty{0.24}{kW.h}. Nước ấm hơn cho tủ lạnh nhiều nhiệt hơn để chuyển, và cho công tơ số đọc lớn hơn.
:::

::: answer exr:frg-winter-model
(a) \qty{126}{kW.h}. (b) 3,06 và \qty{41.1}{kW.h}. (c) 2,60 và \qty{48.5}{kW.h}. (d) \qty{7.4}{kW.h}, khoảng \qty{15}{\%}.
:::

::: solution exr:frg-winter-model
(a) $250 \times 21 \times 24 = \qty{126000}{W.h}$, tức \qty{126}{kW.h}. (b) Phía nóng ở \qty{40}{°C}, tức \qty{313.15}{K}, và phía lạnh ở \qty{-6}{°C}, tức \qty{267.15}{K}. Giới hạn là $313{,}15/46 = 6{,}81$, nên $K_\mathrm{hp} = 0{,}45 \times 6{,}81 = 3{,}06$. Ngày ấy cần $126/3{,}06 = \qty{41.1}{kW.h}$. (c) Phía nóng ở \qty{323.15}{K}, giới hạn là $323{,}15/56 = 5{,}77$ và $K_\mathrm{hp} = 2{,}60$. Ngày ấy cần $126/2{,}60 = \qty{48.5}{kW.h}$. (d) $48{,}5 - 41{,}1 = \qty{7.4}{kW.h}$, bằng \qty{15}{\%} mức dùng lớn hơn.
:::
