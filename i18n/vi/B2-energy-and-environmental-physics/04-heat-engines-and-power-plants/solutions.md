---
title: Lời giải
source: content/B2-energy-and-environmental-physics/04-heat-engines-and-power-plants/solutions.md
source_hash: "33f6c357"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pwp-ready
1. $\eta_\mathrm{C} = 1 - \qty{300}{K}/\qty{500}{K} = 0{,}40$.
2. Khi không có công, $q = h_\mathrm{out} - h_\mathrm{in} = \qty{400}{kJ/kg} - \qty{100}{kJ/kg} = \qty{300}{kJ/kg}$.
3. $x = (6{,}00 - 0{,}649)/(8{,}149 - 0{,}649) = 5{,}351/7{,}500 = 0{,}713$.
4. $T = \qty{300}{K} \times 10^{0{,}4} = \qty{300}{K} \times 2{,}512 = \qty{754}{K}$.
:::

::: answer chk:pwp-carnot-limit
1. $1 - \qty{303.15}{K}/\qty{873.15}{K} = 0{,}653$.
2. Hơi nước không thể nóng bằng ngọn lửa. Thép của các ống và các cánh phải bền hàng chục năm, nên hơi nước luôn nguội hơn ngọn lửa nhiều. Mà chính hơi nước mới là thứ sinh công.
3. $1 - \sqrt{303{,}15/873{,}15} = 1 - 0{,}589 = 0{,}411$.
4. Nhỏ hơn. Nhiệt trị cao là lượng nhiệt lớn hơn, nên cùng một lượng điện chỉ là một phần nhỏ hơn của nó.
:::

::: answer chk:pwp-rankine
1. Nước nhận công trong máy bơm và sinh công trong tuabin.
2. $w_\mathrm{p} = \qty{0.001}{m^3/kg} \times (\qty{15000}{kPa} - \qty{5}{kPa}) = \qty{15.0}{kJ/kg}$.
3. $\eta = 1 - \qty{310}{K}/\qty{550}{K} = 0{,}436$.
4. Quá nhiệt trung gian làm entropy của hơi tăng lên trước lần giãn nở cuối. Tuabin lí tưởng giữ nguyên entropy. Vì thế hơi tới áp suất của bình ngưng ở chỗ lệch về bên phải hơn trong vòm, nơi phần hơi lớn hơn.
:::

::: answer chk:pwp-brayton
1. $\eta = 1 - 10^{-0{,}2857} = 1 - 0{,}518 = 0{,}482$.
2. Không. Theo @eq:pwp-brayton, nó chỉ phụ thuộc vào $r_p$ và $\gamma$.
3. $w_\mathrm{c}/w_\mathrm{t} = T_2/T_3 = \qty{600}{K}/\qty{1500}{K} = 0{,}40$.
4. $r_p = 4^{1{,}4/0{,}8} = 4^{1{,}75} = 11{,}3$.
:::

## Bài tập

::: answer exr:pwp-older-plant
(a) $\eta_\mathrm{C} = 0{,}626$, $\eta_\mathrm{CA} = 0{,}389$. (b) 58 phần trăm hiệu suất Carnot và 93 phần trăm hiệu suất Curzon-Ahlborn.
:::

::: solution exr:pwp-older-plant
(a) $T_\mathrm{h} = \qty{811.15}{K}$ và $T_\mathrm{c} = \qty{303.15}{K}$, nên $T_\mathrm{c}/T_\mathrm{h} = 0{,}3737$. Khi đó $\eta_\mathrm{C} = 1 - 0{,}3737 = 0{,}626$ và $\eta_\mathrm{CA} = 1 - \sqrt{0{,}3737} = 1 - 0{,}6113 = 0{,}389$. (b) $0{,}36/0{,}626 = 0{,}58$ và $0{,}36/0{,}389 = 0{,}93$. Giống các nhà máy trong @tbl:pwp-plants, nó nằm xa dưới giới hạn Carnot và hơi thấp hơn hiệu suất thuận nghịch trong.
:::

::: answer exr:pwp-flame
(a) $\qty{381.4}{kJ}$ ở $\qty{2400}{K}$ và $\qty{401.3}{kJ}$ ở $\qty{2500}{K}$. (b) Khoảng $\qty{2461}{K}$. (c) 0,877. (d) $\bar T = \qty{946}{K}$; nhiều nhất 0,68 của mỗi jun. (e) Ngọn lửa truyền nhiệt cho các thành lò ngay khi đang cháy, và lò dùng dư không khí.
:::

::: solution exr:pwp-flame
(a) Khí gồm 1 mol cacbon điôxit và 3,76 mol nitơ. Ở $\qty{2400}{K}$, entanpi của nó là $115{,}779 + 3{,}76 \times 70{,}640 = \qty{381.4}{kJ}$. Ở $\qty{2500}{K}$, nó là $121{,}917 + 3{,}76 \times 74{,}296 = \qty{401.3}{kJ}$. (b) Khi không có mất mát, khí nhận toàn bộ $\qty{393.5}{kJ}$. Bước $\qty{100}{K}$ thêm $\qty{19.9}{kJ}$, và cần $\qty{393.5}{kJ} - \qty{381.4}{kJ} = \qty{12.1}{kJ}$ trong số đó, nên $T = \qty{2400}{K} + 0{,}609 \times \qty{100}{K} = \qty{2461}{K}$. Đây là con số $\qty{2460}{K}$ của Mục 1. (c) $1 - 303{,}15/2461 = 0{,}877$. Kết quả này chỉ đúng với jun đầu tiên, jun rời khí khi khí nóng nhất. (d) Khí trao nhiệt $Q = C (T_\mathrm{h} - T_\mathrm{c})$. Nó mất entropy $\int C\,\mathrm{d}T/T = C \ln(T_\mathrm{h}/T_\mathrm{c})$. Một động cơ thuận nghịch không sinh entropy, nên nó phải trao cho dòng sông ít nhất $T_\mathrm{c} C \ln(T_\mathrm{h}/T_\mathrm{c})$. Khi đó công nhiều nhất là $Q (1 - T_\mathrm{c}/\bar T)$, với $\bar T = Q/[C \ln(T_\mathrm{h}/T_\mathrm{c})] = (T_\mathrm{h} - T_\mathrm{c})/\ln(T_\mathrm{h}/T_\mathrm{c})$. Với $T_\mathrm{h} = \qty{2160}{K}$, $\bar T = \qty{1856.85}{K}/1{,}9637 = \qty{946}{K}$, và công nhiều nhất là $1 - 303{,}15/946 = 0{,}68$ của lượng nhiệt. (e) Khí đang cháy truyền nhiệt cho các ống trong thành lò ngay trong lúc cháy. Lò còn dùng nhiều hơn lượng không khí cần thiết khoảng 20 phần trăm, và phần không khí ấy cũng phải được đốt nóng.
:::

::: answer exr:pwp-hotter-steam
(a) $\qty{6.57e-4}{J/K}$ và $\qty{0.199}{J}$. (b) $\qty{5.05e-4}{J/K}$ và $\qty{0.153}{J}$. (c) Hơi nóng hơn nhận nhiệt qua một khoảng chênh nhỏ hơn, nên lò hơi làm mất ít công hơn.
:::

::: solution exr:pwp-hotter-steam
(a) Ở $\qty{893.15}{K}$, $S_\mathrm{made} = \qty{1}{J}/\qty{893.15}{K} - \qty{1}{J}/\qty{2160}{K} = (11{,}196 - 4{,}630) \times \qty{1e-4}{J/K} = \qty{6.57e-4}{J/K}$. Theo T1, @eq:ent-lost-work, $W_\mathrm{lost} = \qty{303.15}{K} \times \qty{6.57e-4}{J/K} = \qty{0.199}{J}$. (b) Ở $\qty{1033.15}{K}$, $S_\mathrm{made} = (9{,}679 - 4{,}630) \times \qty{1e-4}{J/K} = \qty{5.05e-4}{J/K}$, và $W_\mathrm{lost} = \qty{0.153}{J}$. (c) Công mất cho mỗi jun giảm từ $\qty{0.221}{J}$ xuống $\qty{0.199}{J}$ rồi $\qty{0.153}{J}$. Ngọn lửa vẫn như cũ, nhưng nhiệt đi qua một hiệu nhiệt độ nhỏ hơn.
:::

::: answer exr:pwp-heating-values
(a) 1,039. (b) 43,3 phần trăm.
:::

::: solution exr:pwp-heating-values
(a) Cùng một lượng điện là 0,386 của nhiệt trị cao và 0,401 của nhiệt trị thấp. Vậy nhiệt trị cao gấp $0{,}401/0{,}386 = 1{,}039$ lần nhiệt trị thấp. (b) $0{,}45/1{,}039 = 0{,}433$, tức 43,3 phần trăm. Nhà máy vẫn thế; chỉ cách đo nhiệt là thay đổi.
:::

::: answer exr:pwp-pump-25
(a) $\qty{25.2}{kJ/kg}$. (b) 1,7 phần trăm.
:::

::: solution exr:pwp-pump-25
(a) Theo @eq:pwp-pump, $w_\mathrm{p} = \qty{0.00101027}{m^3/kg} \times (\qty{25000}{kPa} - \qty{10}{kPa}) = \qty{25.2}{kJ/kg}$. (b) $25{,}2/1479{,}0 = 0{,}017$. Máy bơm cần gấp hai lần rưỡi công trong @ex:pwp-rankine, nhưng vẫn chưa tới 2 phần trăm công của tuabin.
:::

::: answer exr:pwp-cold-sea
(a) 0,773. (b) $w_\mathrm{p} = \qty{10.05}{kJ/kg}$, $w_\mathrm{t} = \qty{1363.4}{kJ/kg}$, $q_\mathrm{in} = \qty{3227.3}{kJ/kg}$. (c) 0,419, so với 0,402.
:::

::: solution exr:pwp-cold-sea
(a) Tuabin giữ nguyên $s = \qty{6.5995}{kJ/(kg K)}$, nên $x_4 = (6{,}5995 - 0{,}4762)/(8{,}3938 - 0{,}4762) = 6{,}1233/7{,}9176 = 0{,}7734$. (b) Theo @eq:pwp-mix-state, $h_4 = 137{,}75 + 0{,}7734 \times 2422{,}98 = \qty{2011.7}{kJ/kg}$, nên $w_\mathrm{t} = 3375{,}13 - 2011{,}7 = \qty{1363.4}{kJ/kg}$. Máy bơm cần $0{,}00100533 \times 9995 = \qty{10.05}{kJ/kg}$, nên $h_2 = \qty{147.80}{kJ/kg}$ và $q_\mathrm{in} = 3375{,}13 - 147{,}80 = \qty{3227.3}{kJ/kg}$. (c) $\eta = (1363{,}4 - 10{,}05)/3227{,}3 = 0{,}419$. Bình ngưng lạnh hơn được thêm 1,7 điểm, vì nó thải nhiệt ở $\qty{306}{K}$ thay cho $\qty{319}{K}$.
:::

::: answer exr:pwp-600
(a) $x_4 = 0{,}834$, $h_4 = \qty{2187.0}{kJ/kg}$. (b) 0,417. (c) $\qty{547.4}{K}$.
:::

::: solution exr:pwp-600
(a) $x_4 = (6{,}9045 - 0{,}6492)/(8{,}1488 - 0{,}6492) = 6{,}2553/7{,}4996 = 0{,}8341$, và $h_4 = 191{,}81 + 0{,}8341 \times 2392{,}05 = \qty{2187.0}{kJ/kg}$. (b) $w_\mathrm{t} = 3625{,}76 - 2187{,}0 = \qty{1438.8}{kJ/kg}$ và $q_\mathrm{in} = 3625{,}76 - 201{,}90 = \qty{3423.9}{kJ/kg}$. Với máy bơm của @ex:pwp-rankine, $\eta = (1438{,}8 - 10{,}09)/3423{,}9 = 0{,}417$. (c) $\bar T_\mathrm{h} = \qty{3423.9}{kJ/kg}/\qty{6.2553}{kJ/(kg K)} = \qty{547.4}{K}$, tăng từ $\qty{533.3}{K}$. Hơi ở cửa ra cũng khô hơn, 0,834 so với 0,793.
:::

::: answer exr:pwp-reheat
(a) Khoảng $\qty{261}{°C}$. (b) $x_6 = 0{,}905$, $h_6 = \qty{2355.7}{kJ/kg}$. (c) $w_\mathrm{t} = \qty{1556.9}{kJ/kg}$, $q_\mathrm{in} = \qty{3710.7}{kJ/kg}$, $\eta = 0{,}417$. (d) Hơi ở cửa ra khô hơn nhiều và mỗi kilôgam sinh nhiều công hơn; hiệu suất chỉ tăng một chút.
:::

::: solution exr:pwp-reheat
(a) Trạng thái 4 nằm trên đường $\qty{2}{MPa}$, cao hơn một chút so với mép phải của vòm, ở gần $\qty{261}{°C}$. Ở áp suất này, mép phải của vòm ở $\qty{212}{°C}$. (b) $x_6 = (7{,}4337 - 0{,}6492)/7{,}4996 = 0{,}9046$, và $h_6 = 191{,}81 + 0{,}9046 \times 2392{,}05 = \qty{2355.7}{kJ/kg}$. (c) Tuabin thứ nhất sinh $3375{,}13 - 2930{,}74 = \qty{444.4}{kJ/kg}$ và tuabin thứ hai sinh $3468{,}24 - 2355{,}7 = \qty{1112.5}{kJ/kg}$, tổng cộng $\qty{1556.9}{kJ/kg}$. Nhiệt cấp vào là $(3375{,}13 - 201{,}90) + (3468{,}24 - 2930{,}74) = \qty{3710.7}{kJ/kg}$. Khi đó $\eta = (1556{,}9 - 10{,}09)/3710{,}7 = 0{,}417$. (d) Phần hơi ở cửa ra tăng từ 0,793 lên 0,905, và mỗi kilôgam sinh thêm 21 phần trăm công. Hiệu suất chỉ tăng 1,5 điểm. Quá nhiệt trung gian thêm $\qty{537.5}{kJ/kg}$, chỉ 14 phần trăm lượng nhiệt, nên nhiệt độ trung bình của nhiệt cấp vào chỉ tăng từ $\qty{533.3}{K}$ lên $\qty{546.9}{K}$.
:::

::: answer exr:pwp-netl-chain
(a) 0,463. (b) 0,386. (c) 0,396.
:::

::: solution exr:pwp-netl-chain
(a) Một kilôoát giờ là $\qty{3600}{kJ}$, nên $\eta = 3600/7770 = 0{,}463$. (b) $0{,}881 \times 0{,}463 \times 650/687 = 0{,}386$. (c) Công suất tịnh sẽ là $\qty{687}{MW} - \qty{20}{MW} = \qty{667}{MW}$, và $0{,}881 \times 0{,}463 \times 667/687 = 0{,}396$. Phần tự dùng làm mất một điểm hiệu suất.
:::

::: answer exr:pwp-vietnam-coal
(a) 0,327. (b) 82 phần trăm, tức tiết kiệm 18 phần trăm. (c) Hai nguồn tính theo những cách khác nhau, và một đội nhà máy gồm nhiều loại tổ máy.
:::

::: solution exr:pwp-vietnam-coal
(a) $\qty{129.8}{TW h} = 129{,}8 \times \qty{3600}{TJ} = \qty{467280}{TJ}$, và $467280/1430323 = 0{,}327$. (b) $0{,}327/0{,}40 = 0{,}817$, nên cùng lượng điện ấy chỉ cần 82 phần trăm lượng than. (c) Nhiệt trong bảng cân bằng không tính ẩn nhiệt của nước trong khói, điều này làm tỉ số có vẻ lớn hơn. Lượng điện gồm cả phần tự dùng của các nhà máy, điều này cũng làm nó có vẻ lớn hơn. Hơn nữa, đội nhà máy gồm cả tổ máy cũ lẫn mới, chạy đầy tải lẫn non tải.
:::

::: answer exr:pwp-ratio-10
(a) $T_2 = \qty{556.3}{K}$, $T_4 = \qty{851.6}{K}$. (b) 0,482. (c) 0,338.
:::

::: solution exr:pwp-ratio-10
(a) $r_p^{0{,}2857} = 10^{0{,}2857} = 1{,}9307$, nên $T_2 = \qty{288.15}{K} \times 1{,}9307 = \qty{556.3}{K}$ và $T_4 = \qty{1644}{K}/1{,}9307 = \qty{851.6}{K}$. (b) $\eta = 1 - 1/1{,}9307 = 0{,}482$. (c) $w_\mathrm{c}/w_\mathrm{t} = T_2/T_3 = 556{,}3/1644 = 0{,}338$. Tỉ số thấp hơn làm mất hiệu suất, nhưng máy nén tốn ít công hơn so với khi $r_p = 20$, lúc đó nó tốn 0,41.
:::

::: answer exr:pwp-cool-gas
(a) 0,453. (b) 0,392. (c) Máy nén tốn 0,41 công lí tưởng của tuabin ở $\qty{1644}{K}$, nhưng tốn 0,57 ở $\qty{1200}{K}$.
:::

::: solution exr:pwp-cool-gas
Máy nén lí tưởng cho $T_2 = \qty{678.2}{K}$, nên nó cần $c_p \times \qty{390.0}{K}$. Máy nén thật cần $c_p \times \qty{433.4}{K}$ và để không khí ra ở $\qty{721.5}{K}$. (a) Nhiệt độ giảm $1644{,}15 - 1644{,}15/2{,}3535 = \qty{945.6}{K}$ trong tuabin lí tưởng, và $\qty{851.0}{K}$ trong tuabin thật. Nhiệt cấp vào là $c_p \times (1644{,}15 - 721{,}5) = c_p \times \qty{922.6}{K}$. Vậy $\eta = (851{,}0 - 433{,}4)/922{,}6 = 0{,}453$. (b) Nhiệt độ giảm $1200 - 1200/2{,}3535 = \qty{690.1}{K}$ trong tuabin lí tưởng, và $\qty{621.1}{K}$ trong tuabin thật. Nhiệt cấp vào là $c_p \times \qty{478.5}{K}$, nên $\eta = (621{,}1 - 433{,}4)/478{,}5 = 0{,}392$. (c) Hiệu suất lí tưởng là 0,575 trong cả hai trường hợp. Mất mát của mỗi cỗ máy là một phần công của nó. Ở $\qty{1200}{K}$, công nén bằng $678{,}2/1200 = 0{,}57$ công của tuabin, so với 0,41 ở $\qty{1644}{K}$. Công có ích là hiệu nhỏ của hai công lớn, nên cùng các mất mát ấy ăn mất một phần lớn hơn của nó.
:::

::: answer exr:pwp-best-ratio
(d) Ở $\qty{1200}{K}$: $r_p = 12{,}1$, $\eta = 0{,}510$, $w = 1{,}08\,c_p T_1$. Ở $\qty{1644}{K}$: $r_p = 21{,}1$, $\eta = 0{,}581$, $w = 1{,}93\,c_p T_1$.
:::

::: hint exr:pwp-best-ratio
Với câu (a), viết $T_2 = kT_1$ và $T_4 = T_3/k$, nên $w/c_p = T_3 - T_3/k - kT_1 + T_1$. Cho đạo hàm theo $k$ bằng không. Với câu (b), dùng $k = r_p^{(\gamma-1)/\gamma}$ từ @der:pwp-brayton và giải ra $r_p$. Với câu (c), thay $k = \sqrt{T_3/T_1}$ trở lại vào $w$ và tìm một bình phương đúng. Với câu (d), $T_3/T_1 = 4{,}165$ và $5{,}706$.
:::

::: answer exr:pwp-exhaust-boiler
(a) Khoảng $\qty{392}{MW}$. (b) Khoảng $\qty{131}{MW}$ công, và 0,57 cho cả cặp.
:::

::: solution exr:pwp-exhaust-boiler
(a) Mỗi mol cho $\qty{17.34}{kJ} - \qty{2.19}{kJ} = \qty{15.15}{kJ}$, tức $\qty{15.15}{kJ}/\qty{0.0280}{kg} = \qty{541}{kJ/kg}$. Với $\qty{724}{kg/s}$, đó là $\qty{392}{MW}$. (b) Một phần ba là $\qty{131}{MW}$. Cả cặp phát ra $\qty{329}{MW} + \qty{131}{MW} = \qty{460}{MW}$ từ $\qty{802}{MW}$ nhiên liệu, nên $\eta = 460/802 = 0{,}57$. Riêng tuabin khí chỉ đạt 0,41. Mục 4 đi theo ý tưởng này.
:::
