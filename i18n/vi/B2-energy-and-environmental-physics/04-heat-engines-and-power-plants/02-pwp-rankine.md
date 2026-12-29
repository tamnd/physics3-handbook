---
title: Chu trình Rankine
source: content/B2-energy-and-environmental-physics/04-heat-engines-and-power-plants/02-pwp-rankine.md
source_hash: "912ba54d"
translator: agent
reviewed_by: ""
---

Môi chất của một nhà máy nhiệt điện hơi nước là nước. Nước chạy quanh một vòng kín, hàng triệu lần trong đời của nhà máy. Ở một chỗ của vòng nó là chất lỏng, ở chỗ khác nó là khí nóng. Mục này theo một kilôgam nước đi hết vòng ấy và tìm công ở mỗi bước từ các bảng tính chất của nước. Kết quả cho thấy nhà máy hơi nước thua giới hạn Carnot ở đâu, và các kĩ sư làm gì để bù lại.

## Bốn cỗ máy trong một vòng

::: figure fig:pwp-rankine-loop {fig=b2-04-rankine-loop width=0.85}
Chu trình Rankine đơn giản. Máy bơm nâng nước từ áp suất của bình ngưng lên áp suất của lò hơi. Lò hơi làm nóng nước, đun sôi nó rồi quá nhiệt hơi. Tuabin cho hơi giãn nở về áp suất của bình ngưng và quay máy phát. Bình ngưng biến hơi trở lại thành nước. Các số từ 1 đến 4 đánh dấu các trạng thái giữa các cỗ máy.
:::

@fig:pwp-rankine-loop vẽ bốn cỗ máy. Mỗi cỗ máy làm việc với dòng chảy dừng. Nước vào và ra với cùng một lưu lượng, và không có gì dồn lại bên trong. T1 đã tìm định luật thứ nhất cho một thiết bị như thế (T1, @der:frg-steady-flow). Tính cho mỗi kilôgam môi chất,
$$ q + w = h_\mathrm{out} - h_\mathrm{in} , $$
trong đó $q$ là nhiệt cấp vào, $w$ là công thực hiện lên môi chất và $h$ là entanpi riêng. Độ biến thiên của động năng và thế năng nhỏ, nên ta bỏ qua chúng.

Áp dụng hệ thức này lần lượt cho từng cỗ máy, với các trạng thái của @fig:pwp-rankine-loop. Máy bơm và tuabin không trao đổi nhiệt. Lò hơi và bình ngưng không có bộ phận chuyển động, nên chúng không sinh công. Khi đó

- máy bơm nhận công $w_\mathrm{p} = h_2 - h_1$;
- lò hơi nhận nhiệt $q_\mathrm{in} = h_3 - h_2$;
- tuabin sinh công $w_\mathrm{t} = h_3 - h_4$;
- bình ngưng nhả nhiệt $q_\mathrm{out} = h_4 - h_1$.

::: definition def:pwp-rankine-cycle (Chu trình Rankine)
**Chu trình Rankine** là chu trình của một nhà máy hơi nước. Một máy bơm nâng nước lỏng lên áp suất cao. Một lò hơi biến nước thành hơi ở áp suất ấy. Hơi giãn nở qua một tuabin xuống áp suất thấp, và một bình ngưng biến nó trở lại thành chất lỏng. Hiệu suất của chu trình là
$$ \eta = \frac{w_\mathrm{t} - w_\mathrm{p}}{q_\mathrm{in}} = \frac{(h_3 - h_4) - (h_2 - h_1)}{h_3 - h_2} . $$ {#eq:pwp-rankine}
:::

Trong chu trình lí tưởng, máy bơm và tuabin thuận nghịch và không mất nhiệt. Entropy của môi chất qua chúng không đổi, nên $s_2 = s_1$ và $s_4 = s_3$. Lò hơi và bình ngưng làm việc ở áp suất không đổi.

## Công của máy bơm

Máy bơm làm việc với chất lỏng, và điều đó khiến công của nó nhỏ. T1 đã viết entanpi theo entropy và áp suất, $\mathrm{d}h = T\,\mathrm{d}s + v\,\mathrm{d}p$ cho mỗi kilôgam (T1, @der:mxr-maxwell).

::: derivation der:pwp-pump (Công của một máy bơm lí tưởng)
Trong một máy bơm lí tưởng $\mathrm{d}s = 0$, nên $\mathrm{d}h = v\,\mathrm{d}p$. Nước lỏng gần như không đổi thể tích khi bị nén, nên $v$ hầu như không đổi. Khi đó
$$ w_\mathrm{p} = h_2 - h_1 = v\,(p_2 - p_1) . $$ {#eq:pwp-pump}
:::

Lấy nước ở $\qty{10}{kPa}$, với $v = \qty{0.00101}{m^3/kg}$. Bơm lên $\qty{10}{MPa}$ cần $\qty{0.00101}{m^3/kg} \times \qty{9990}{kPa} = \qty{10.1}{kJ/kg}$. Hơi nước chiếm chỗ lớn hơn nhiều so với nước lỏng, nên cùng một độ tăng áp suất ấy cho hơi sẽ cần công lớn hơn nhiều. Đây là mẹo của chu trình Rankine. Nước được nén khi nó là chất lỏng, và được cho giãn nở khi nó là chất khí.

## Chu trình trên giản đồ nhiệt độ và entropy

::: figure fig:pwp-ts {fig=b2-04-ts width=0.85 interactive=pwp-rankine}
Chu trình Rankine lí tưởng của @ex:pwp-rankine trên giản đồ nhiệt độ và entropy, lấy từ các bảng hơi nước [@lemmon2026]. Vòm bao các trạng thái mà ở đó lỏng và hơi cùng tồn tại; đỉnh vòm là điểm tới hạn. Chu trình đi từ 1 đến 2 qua máy bơm, một bước quá nhỏ để thấy được. Nó đi từ 2 đến 3 theo đường $\qty{10}{MPa}$ qua lò hơi, từ 3 đến 4 xuống qua tuabin và từ 4 về 1 qua bình ngưng. Toàn bộ diện tích dưới đường 2 đến 3, cả phần nhạt lẫn phần đậm, là nhiệt cấp vào. Phần đậm dưới đường 4 đến 1 là nhiệt thải, và phần nhạt bên trong chu trình là công có ích. Hình chữ nhật nét đứt là một chu trình Carnot giữa cùng nhiệt độ cao nhất và thấp nhất. Trong hình động, người đọc chọn áp suất của lò hơi, nhiệt độ của hơi và nhiệt độ của bình ngưng.
:::

T1 đã vẽ chu trình Carnot thành một hình chữ nhật trên giản đồ nhiệt độ và entropy (T1, @fig:ent-ts-carnot). Diện tích dưới một quá trình thuận nghịch là nhiệt nhận vào, vì $q = \int T\,\mathrm{d}s$. @fig:pwp-ts vẽ chu trình Rankine theo cùng cách ấy, với vòm của nước ở phía sau.

Máy bơm đưa trạng thái lên một bước rất nhỏ ở entropy không đổi. Trong lò hơi, nước trước hết nóng lên ở thể lỏng, từ trạng thái 2 đến mép trái của vòm. Sau đó nó sôi ở nhiệt độ không đổi, đi ngang qua vòm tới mép phải. Cuối cùng, hơi nóng lên trên nhiệt độ sôi của nó. Đó là sự quá nhiệt. Tuabin đưa trạng thái thẳng xuống áp suất của bình ngưng. Ở trạng thái 4 nó nằm trong vòm, là hỗn hợp của hơi và các giọt nước. Bình ngưng đưa nó ngang qua vòm ở nhiệt độ không đổi về trạng thái 1.

| Trạng thái | Vị trí | $p$ | $T$ | $h$ (kJ/kg) | $s$ (kJ/(kg K)) |
| --- | --- | --- | --- | --- | --- |
| 1 | ra khỏi bình ngưng, lỏng | $\qty{10}{kPa}$ | $\qty{45.81}{°C}$ | 191,81 | 0,6492 |
| 2 | ra khỏi máy bơm, lỏng | $\qty{10}{MPa}$ | $\qty{46.14}{°C}$ | 201,90 | 0,6492 |
| 3 | ra khỏi lò hơi, hơi | $\qty{10}{MPa}$ | $\qty{500}{°C}$ | 3375,13 | 6,5995 |
| 4 | ra khỏi tuabin, hơi ẩm | $\qty{10}{kPa}$ | $\qty{45.81}{°C}$ | 2089,68 | 6,5995 |
| | sôi ở $\qty{10}{kPa}$, lỏng và hơi | | | 191,81; 2583,86 | 0,6492; 8,1488 |
| | sôi ở $\qty{10}{MPa}$, lỏng và hơi | | $\qty{311.00}{°C}$ | 1408,06; 2725,49 | 3,3606; 5,6160 |

: Các trạng thái của chu trình Rankine lí tưởng giữa $\qty{10}{MPa}$ và $\qty{10}{kPa}$, với hơi ở $\qty{500}{°C}$, lấy từ các bảng nước của NIST [@lemmon2026]. Các bảng này theo công thức của IAPWS năm 1995 [@wagner2002]. Entanpi của trạng thái 2 lấy từ @eq:pwp-pump, và của trạng thái 4 lấy từ @eq:pwp-mix-state ở dưới. {#tbl:pwp-states}

::: example ex:pwp-rankine (Một chu trình hơi nước đơn giản)
Một chu trình Rankine lí tưởng chạy giữa $\qty{10}{MPa}$ và $\qty{10}{kPa}$, với hơi ở $\qty{500}{°C}$. Tìm hiệu suất của nó từ @tbl:pwp-states.

*Ước lượng.* Giới hạn Carnot giữa $\qty{773}{K}$ và $\qty{319}{K}$ vào khoảng 0,59. Chu trình nhận phần lớn nhiệt ở nhiệt độ thấp hơn hẳn $\qty{500}{°C}$, nên ta chờ đợi một con số thấp hơn rõ, có lẽ 0,4.

*Lời giải.* Trạng thái 1 là nước lỏng ở nhiệt độ sôi, nên $h_1 = \qty{191.81}{kJ/kg}$ và $v_1 = \qty{0.00101027}{m^3/kg}$. Theo @eq:pwp-pump, máy bơm cần $w_\mathrm{p} = 0{,}00101027 \times 9990 = \qty{10.09}{kJ/kg}$, nên $h_2 = \qty{201.90}{kJ/kg}$. Trạng thái 3 đọc từ bảng, $h_3 = \qty{3375.13}{kJ/kg}$ và $s_3 = \qty{6.5995}{kJ/(kg K)}$. Trạng thái 4 có cùng entropy và nằm trong vòm. Theo T1, @eq:frg-mix, phần hơi là
$$ x_4 = \frac{s_4 - s_\mathrm{l}}{s_\mathrm{v} - s_\mathrm{l}} = \frac{6.5995 - 0.6492}{8.1488 - 0.6492} = 0.7934 , $$
và entanpi của nó là
$$ h_4 = h_\mathrm{l} + x_4\,(h_\mathrm{v} - h_\mathrm{l}) = 191.81 + 0.7934 \times 2392.05 = \qty{2089.7}{kJ/kg} . $$ {#eq:pwp-mix-state}
Tuabin sinh công $w_\mathrm{t} = 3375{,}13 - 2089{,}68 = \qty{1285.45}{kJ/kg}$, và lò hơi nhận $q_\mathrm{in} = 3375{,}13 - 201{,}90 = \qty{3173.23}{kJ/kg}$. Theo @eq:pwp-rankine,
$$ \eta = \frac{1285.45 - 10.09}{3173.23} = 0.402 . $$

*Kiểm tra.* Các bảng cho nước lỏng ở $\qty{10}{MPa}$ có entropy của trạng thái 1 ở $\qty{46.14}{°C}$, với $h_2 - h_1 = \qty{10.07}{kJ/kg}$. Công thức đơn giản lệch 0,2 phần trăm. Máy bơm tốn chưa tới 1 phần trăm công của tuabin.
:::

Chu trình lí tưởng đạt 0,402, chỉ bằng 68 phần trăm giới hạn Carnot 0,587 giữa nhiệt độ cao nhất và thấp nhất của nó. Trong chu trình không có gì mất đi vì ma sát. Vậy vì sao nó thấp hơn nhiều đến thế?

## Nhiệt độ trung bình của nhiệt cấp vào

Câu trả lời nằm ở hình dạng của @fig:pwp-ts. Một chu trình Carnot nhận toàn bộ nhiệt ở nhiệt độ cao nhất của nó. Chu trình Rankine nhận nhiệt dọc theo đường cong từ 2 đến 3. Phần lớn đường cong ấy nằm thấp hơn hẳn $\qty{500}{°C}$.

Định nghĩa nhiệt độ trung bình của nhiệt cấp vào $\bar T_\mathrm{h}$ bởi $q_\mathrm{in} = \bar T_\mathrm{h}\,(s_3 - s_2)$. Đó là chiều cao của một hình chữ nhật có cùng diện tích với phần dưới đường cong từ 2 đến 3. Bình ngưng nhả nhiệt ở một nhiệt độ duy nhất $T_\mathrm{c}$, nên $q_\mathrm{out} = T_\mathrm{c}\,(s_4 - s_1)$. Trong chu trình lí tưởng $s_4 - s_1 = s_3 - s_2$. Khi đó theo T1, @eq:eng-efficiency,
$$ \eta = 1 - \frac{q_\mathrm{out}}{q_\mathrm{in}} = 1 - \frac{T_\mathrm{c}}{\bar T_\mathrm{h}} . $$ {#eq:pwp-mean-temp}
Một chu trình lí tưởng hoạt động như một động cơ Carnot nhận nhiệt ở nhiệt độ trung bình.

Với @ex:pwp-rankine, $\bar T_\mathrm{h} = \qty{3173.23}{kJ/kg} / \qty{5.9503}{kJ/(kg K)} = \qty{533.3}{K}$, vào khoảng $\qty{260}{°C}$. Với $T_\mathrm{c} = \qty{318.96}{K}$, @eq:pwp-mean-temp cho $1 - 318{,}96/533{,}3 = 0{,}402$, đúng như trước. Hơi rời lò hơi ở $\qty{500}{°C}$, nhưng tính trung bình thì nhiệt đi vào ở $\qty{260}{°C}$.

::: figure fig:pwp-heat-split {fig=b2-04-heat-split width=0.82}
Nhiệt của lò hơi đi vào đâu trong @ex:pwp-rankine, cho mỗi kilôgam nước, lấy từ @tbl:pwp-states. Làm nóng nước lỏng từ $\qty{46}{°C}$ lên $\qty{311}{°C}$ cần $\qty{1206}{kJ}$. Đun sôi ở $\qty{311}{°C}$ cần $\qty{1317}{kJ}$. Quá nhiệt hơi từ $\qty{311}{°C}$ lên $\qty{500}{°C}$ cần $\qty{650}{kJ}$.
:::

@fig:pwp-heat-split cho thấy lí do. Trong $\qty{3173}{kJ}$ mà mỗi kilôgam nhận vào, 38 phần trăm làm nóng nước lỏng, phần lớn ở nhiệt độ thấp hơn hẳn nhiệt độ sôi. Thêm 42 phần trăm đun sôi nước ở $\qty{311}{°C}$. Chỉ 20 phần trăm đi vào dưới dạng quá nhiệt, trên $\qty{311}{°C}$. Muốn tăng hiệu suất thì nhiệt phải đi vào ở nhiệt độ cao hơn.

## Máy thật

Một tuabin thật không thuận nghịch. Ma sát trong dòng hơi và sự rò rỉ qua khe cánh sinh ra entropy, và tuabin sinh công ít hơn mức lí tưởng $h_3 - h_4$. Giả sử nó sinh 85 phần trăm công lí tưởng, một giá trị giả định. Khi đó $w_\mathrm{t} = 0{,}85 \times \qty{1285.45}{kJ/kg} = \qty{1092.6}{kJ/kg}$. Phần công bị mất ở lại trong hơi dưới dạng nhiệt, và hơi rời tuabin khô hơn, với $x = 0{,}874$. Với máy bơm lí tưởng, hiệu suất giảm từ 0,402 xuống $(1092{,}6 - 10{,}1)/3173{,}2 = 0{,}341$. Một máy bơm đạt 85 phần trăm hầu như không làm thay đổi con số này, nó vẫn là 0,341.

Vậy tổn thất trong tuabin làm mất hơn sáu điểm phần trăm. Phần còn lại của khoảng cách tới giới hạn Carnot đến từ nhiệt độ trung bình thấp của nhiệt cấp vào.

## Hơi nóng hơn, quá nhiệt trung gian và hơi siêu tới hạn

@eq:pwp-mean-temp chỉ ra hướng đi. Bất cứ điều gì làm tăng $\bar T_\mathrm{h}$, hoặc làm giảm $T_\mathrm{c}$, đều làm tăng hiệu suất. @tbl:pwp-improve cho các bước chính, với các chu trình lí tưởng tính từ cùng các bảng ấy.

| Chu trình | $\eta$ | $x_4$ |
| --- | --- | --- |
| $\qty{10}{MPa}$, $\qty{500}{°C}$, bình ngưng ở $\qty{10}{kPa}$ (@ex:pwp-rankine) | 0,402 | 0,793 |
| Như trên, với bình ngưng ở $\qty{5}{kPa}$ ($\qty{32.9}{°C}$) | 0,419 | 0,773 |
| $\qty{10}{MPa}$, $\qty{600}{°C}$ | 0,417 | 0,834 |
| $\qty{10}{MPa}$, $\qty{500}{°C}$, quá nhiệt trung gian ở $\qty{2}{MPa}$ lên $\qty{500}{°C}$ | 0,417 | 0,905 |
| $\qty{25}{MPa}$, $\qty{600}{°C}$ | 0,444 | 0,762 |
| $\qty{25}{MPa}$, $\qty{600}{°C}$, quá nhiệt trung gian ở $\qty{4}{MPa}$ lên $\qty{600}{°C}$ | 0,463 | 0,896 |

: Hiệu suất của các chu trình Rankine lí tưởng, và phần hơi $x_4$ ở cửa ra của tuabin, tính từ các bảng của NIST [@lemmon2026]. Bình ngưng ở $\qty{10}{kPa}$ nếu không ghi khác. {#tbl:pwp-improve}

Hơi nóng hơn thêm nhiệt ở đầu trên của đường cong và nâng $\bar T_\mathrm{h}$. Nó cũng làm hơi thoát khô hơn. Điều đó quan trọng, vì các giọt nước ở những tầng cuối của tuabin đập vào cánh và làm mòn cánh.

Bình ngưng lạnh hơn làm giảm $T_\mathrm{c}$. Áp suất của bình ngưng do nước làm mát quyết định. Nước ở $\qty{5}{kPa}$ sôi ở $\qty{32.9}{°C}$, nên nước làm mát phải lạnh hơn thế. Một nhà máy bên bờ biển mát có lợi hơn một nhà máy bên dòng sông ấm.

Quá nhiệt trung gian đưa hơi trở lại lò hơi khi nó mới đi được nửa đường qua tuabin. Cách này tăng hiệu suất một chút, và làm hơi ở cửa ra khô hơn nhiều.

Ở áp suất cao, nhiệt độ sôi dâng lên. Trên điểm tới hạn, ở $\qty{22.064}{MPa}$ và $\qty{373.946}{°C}$, nước không sôi nữa [@wagner2002]. Nó chuyển từ một chất lỏng đặc sang một chất khí nhẹ mà không có bọt và không có bậc phẳng nào trên giản đồ. Các nhà máy làm việc ở vùng đó được gọi là nhà máy siêu tới hạn. Với hơi ở $\qty{25}{MPa}$ và $\qty{600}{°C}$, nhiệt độ trung bình của nhiệt cấp vào tăng lên $\qty{573}{K}$. Tuy vậy, áp suất cao hơn có cái giá của nó. Hơi rời tuabin ẩm hơn, với $x_4 = 0{,}762$ so với 0,834 ở $\qty{10}{MPa}$ và cùng $\qty{600}{°C}$ (@tbl:pwp-improve). Đó là lí do các nhà máy như thế dùng quá nhiệt trung gian. Có thêm quá nhiệt trung gian, chu trình lí tưởng đạt 0,463, và $x_4$ tăng lên 0,896.

Các nhà máy thật thêm một bước nữa. Chúng trích một phần hơi từ tuabin để làm nóng nước cấp vào lò hơi. Khi đó lò hơi không còn phải làm nóng nước lạnh, và phần lạnh nhất của đường cong từ 2 đến 3 biến mất. Các bộ gia nhiệt nước cấp này nâng $\bar T_\mathrm{h}$ thêm nữa. Thiết kế cận tới hạn của @tbl:pwp-plants có bốn bộ ở phía áp suất thấp và hai bộ ở phía áp suất cao [@netl2019, p. 385].

::: figure fig:pwp-improve {fig=b2-04-improve width=0.85}
Hiệu suất của chu trình Rankine lí tưởng theo nhiệt độ của hơi, với lò hơi ở $\qty{10}{MPa}$ và $\qty{25}{MPa}$ [@lemmon2026]. Bình ngưng ở $\qty{10}{kPa}$. Đường nét đứt là giới hạn Carnot giữa hơi và $\qty{45.8}{°C}$. Các chấm là hiệu suất tịnh của hai thiết kế trong @tbl:pwp-plants, vốn dùng quá nhiệt trung gian và bộ gia nhiệt nước cấp, và mất công trong các cỗ máy của chúng.
:::

## Từ chu trình đến nhà máy

Một nhà máy mất nhiều hơn chu trình của nó. Nghiên cứu thiết kế của @tbl:pwp-plants theo dõi các tổn thất của tổ máy cận tới hạn, với hơi ở $\qty{16.5}{MPa}$ và $\qty{566}{°C}$ và quá nhiệt trung gian lên $\qty{566}{°C}$ [@netl2019, pp. 369, 376]. Lò hơi chuyển 88,1 phần trăm nhiệt của than cho hơi. Phần lớn phần còn lại theo ống khói bay đi. Chu trình hơi biến 46,3 phần trăm nhiệt của hơi thành công ở máy phát. Trong $\qty{687}{MW}$ phát ra, $\qty{37}{MW}$ dùng để chạy các quạt, máy bơm và máy nghiền của chính nhà máy. Hiệu suất tịnh là tích,
$$ 0.881 \times 0.463 \times \frac{\qty{650}{MW}}{\qty{687}{MW}} = 0.386 , $$
tức 38,6 phần trăm của @fig:pwp-opening.

Các nhà máy của cả một nước đạt kém hơn một thiết kế mới. Năm 2023, các nhà máy nhiệt điện than của Việt Nam đốt lượng than chứa $\qty{1430323}{TJ}$ nhiệt, theo cân bằng năng lượng của Liên Hợp Quốc [@unsd2025balances, p. 349]. Con số đó là $\qty{397.3}{TW h}$. Chúng phát ra $\qty{129.8}{TW h}$ điện [@owid2026energy]. Tỉ số là 0,327. Hai nguồn tính theo những cách khác nhau. Lượng nhiệt không tính phần hơi nước trong khói, còn lượng điện có tính phần nhà máy tự dùng. Vì thế con số chỉ là gần đúng, nhưng nó thấp hơn hẳn mức 0,401 của thiết kế. Một đội nhà máy có những tổ máy cũ hơn và nhỏ hơn, và những tổ máy chạy non tải hay làm mát bằng nước ấm.

::: check chk:pwp-rankine
1. Trong chu trình Rankine, nước nhận công ở cỗ máy nào, và sinh công ở cỗ máy nào?
2. Tìm công của một máy bơm lí tưởng nâng nước có $v = \qty{0.001}{m^3/kg}$ từ $\qty{5}{kPa}$ lên $\qty{15}{MPa}$.
3. Một chu trình lí tưởng nhận nhiệt ở nhiệt độ trung bình $\qty{550}{K}$ và nhả nhiệt ở $\qty{310}{K}$. Tìm hiệu suất của nó.
4. Vì sao quá nhiệt trung gian làm hơi ở cửa ra của tuabin khô hơn?
:::
