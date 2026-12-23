---
title: Bài tập
source: content/T1-thermal-physics/09-fridges-and-heat-pumps/exercises.md
source_hash: "fc9072cf"
translator: agent
reviewed_by: ""
---

## Hệ số hiệu năng

::: exercise exr:frg-label {level=1 kind=computation}
Nhãn của một bơm nhiệt ghi rằng nó cấp \qty{8.0}{kW} nhiệt cho ngôi nhà với công suất điện \qty{2.0}{kW}. Không khí ngoài trời ở \qty{7}{°C}. (a) Tìm $K_\mathrm{hp}$. (b) Tìm nhiệt lượng nó lấy từ không khí mỗi giây. (c) Chính máy ấy chạy ngược làm máy điều hoà giữa hai nhiệt độ ấy, với cùng công. Tìm $K_\mathrm{fr}$ của nó.
:::

::: exercise exr:frg-claims {level=1 kind=context}
@fig:frg-exr-claims vẽ ba bơm nhiệt mà các nhà phát minh nói rằng mình đã chế tạo. Mỗi máy sưởi ấm một ngôi nhà ở \qty{315}{K} bằng không khí ở \qty{280}{K}. (a) Tìm $K_\mathrm{hp}$ của mỗi lời tuyên bố. (b) Máy nào vi phạm nguyên lí thứ nhất? (c) Máy nào thoả mãn nguyên lí thứ nhất nhưng vượt giới hạn của @eq:frg-hp-limit? (d) Máy nào có thể chế tạo được?
:::

::: figure fig:frg-exr-claims {fig=t1-09-exr-claims width=1}
Ba bơm nhiệt được tuyên bố, giữa không khí ở \qty{280}{K} và ngôi nhà ở \qty{315}{K}, với các năng lượng của một chu trình. (a) Công \qty{100}{J} và \qty{300}{J} từ không khí, \qty{400}{J} cho ngôi nhà. (b) Công \qty{100}{J} và \qty{900}{J} từ không khí, \qty{1000}{J} cho ngôi nhà. (c) Công \qty{100}{J} và \qty{400}{J} từ không khí, \qty{450}{J} cho ngôi nhà.
:::

::: exercise exr:frg-ice {level=2 kind=computation}
Một tủ đông có $K_\mathrm{fr} = 2{,}0$ làm đá từ \qty{1.0}{kg} nước ở \qty{20}{°C}. Lấy $L_\mathrm{f} = \qty{334}{kJ/kg}$ cho nước đá ở \qty{0}{°C}. (a) Tìm nhiệt lượng nó phải lấy từ nước. (b) Tìm công, theo jun và theo kilôoát giờ. (c) Tìm nhiệt lượng nó trả cho căn bếp.
:::

## Các giới hạn Carnot

::: exercise exr:frg-limits-table {level=1 kind=computation}
Một ngôi nhà được giữ ở \qty{20}{°C}. (a) Tìm giới hạn Carnot của bơm nhiệt sưởi ấm nó bằng không khí ở \qty{10}{°C}, \qty{0}{°C}, \qty{-10}{°C} và \qty{-20}{°C}. (b) Tìm giới hạn Carnot của tủ lạnh giữa cùng các cặp nhiệt độ ấy. (c) Điều gì xảy ra với cả hai giới hạn khi không khí lạnh đi, và giới hạn nào luôn trên 1?
:::

::: exercise exr:frg-limit-derive {level=2 kind=derivation}
Với máy thuận nghịch giữa hai nguồn nhiệt, $Q_\mathrm{c}/Q_\mathrm{h} = T_\mathrm{c}/T_\mathrm{h}$. (a) Từ tỉ số ấy và @eq:frg-first-law, hãy suy ra giới hạn của @eq:frg-hp-limit mà không dùng @eq:sdl-fridge-limit. (b) Chứng tỏ rằng hai giới hạn Carnot hơn kém nhau đúng 1. (c) Tìm giới hạn của bơm nhiệt dần tới đâu khi $T_\mathrm{c}$ dần tới $T_\mathrm{h}$, và khi $T_\mathrm{c}$ dần tới không.
:::

::: exercise exr:frg-ground {level=2 kind=computation}
Một bơm nhiệt đưa nước ở \qty{35}{°C} tới sàn nhà, và phía nóng của nó chạy ở \qty{40}{°C}. Phía lạnh của nó chạy thấp hơn nguồn \qty{6}{K}. Cho nó đạt \qty{45}{\%} giới hạn Carnot. (a) Tìm hệ số của nó khi nguồn là đất ở \qty{8}{°C}. (b) Tìm hệ số khi nguồn là không khí ở \qty{-5}{°C}. (c) Tìm điện năng mỗi máy cần cho \qty{100}{kW.h} nhiệt.
:::

::: exercise exr:frg-box-and-fluid {level=1 kind=computation}
Một tủ lạnh giữ khoang tủ ở \qty{4}{°C} trong căn bếp ở \qty{20}{°C}. Chất lỏng của nó sôi ở \qty{-10}{°C} và ngưng ở \qty{30}{°C}. (a) Tìm giới hạn Carnot giữa khoang tủ và căn bếp. (b) Tìm giới hạn giữa hai nhiệt độ của chất lỏng. (c) Vì sao chất lỏng phải chạy xa ra ngoài hai nhiệt độ mà nó phục vụ đến thế?
:::

## Chu trình nén hơi

::: exercise exr:frg-cycle-30 {level=2 kind=computation}
Một tủ lạnh isobutan lí tưởng cho chất lỏng sôi ở \qty{-10}{°C} và ngưng ở \qty{30}{°C}. Các bảng NIST cho, theo kJ/kg và kJ/(kg K) [@lemmon2026]:

| $T$ (°C) | $h_\mathrm{l}$ | $s_\mathrm{l}$ | $h_\mathrm{v}$ | $s_\mathrm{v}$ |
| --- | --- | --- | --- | --- |
| $-10$ | 177,40 | 0,91601 | 540,93 | 2,2975 |
| 30 | 271,24 | 1,2458 | 594,57 | 2,3123 |

: Isobutan bão hoà ở hai nhiệt độ của @exr:frg-cycle-30, theo các bảng NIST [@lemmon2026]. {#tbl:frg-exr-states}

Hơi rời dàn bay hơi ở trạng thái bão hoà, và máy nén giữ nguyên entropy của nó. (a) Tìm tỉ lệ hơi và enthalpy sau máy nén. (b) Tìm $q_\mathrm{c}$, $w$ và $K_\mathrm{fr}$. (c) So $K_\mathrm{fr}$ với giới hạn Carnot của hai nhiệt độ. (d) Tìm lưu lượng isobutan lấy \qty{60}{W} từ khoang tủ.
:::

::: exercise exr:frg-throttle-loss {level=2 kind=computation}
Lấy chu trình của @exr:frg-cycle-30. (a) Tìm tỉ lệ hơi và entropy riêng sau van tiết lưu. (b) Tìm entropy mà van tiết lưu tạo ra cho mỗi kilôgam, và phần làm lạnh mà nó tốn. (c) Tìm $K_\mathrm{fr}$ nếu một tuabin thuận nghịch thay cho van tiết lưu, và so nó với giới hạn Carnot.
:::

::: exercise exr:frg-compressor {level=1 kind=computation}
Isobutan vào máy nén của một tủ lạnh thật ở \qty{520.99}{kJ/kg} và rời nó, nóng, ở \qty{640}{kJ/kg}. Lưu lượng là \qty{0.30}{g/s}, và máy nén mất \qty{2}{W} nhiệt vào không khí xung quanh. Dùng @eq:frg-steady-flow để tìm công thực hiện lên chất lỏng mỗi giây.
:::

::: exercise exr:frg-low-pressure {level=1 kind=context}
Trong tủ đông của @tbl:frg-states, chất lỏng sôi ở \qty{0.058}{MPa}, khoảng một nửa áp suất không khí. (a) Vì sao áp suất phải thấp đến thế? (b) Một lỗ nhỏ thủng trên ống của dàn bay hơi. Khí chảy qua nó theo chiều nào, và điều gì xảy ra với tủ lạnh?
:::

::: exercise exr:frg-cycle-program {level=2 kind=computation}
Viết một chương trình ngắn, bằng Go hay ngôn ngữ khác, đọc isobutan bão hoà từ các bảng NIST. Cho nó tính chu trình lí tưởng của @sec:frg-vapour-compression. Giữ dàn ngưng ở \qty{40}{°C}, và cho dàn bay hơi chạy từ \qty{-30}{°C} tới \qty{0}{°C} theo bước \qty{5}{K}. (a) Tìm $K_\mathrm{fr}$ và giới hạn Carnot ở mỗi bước. (b) Tỉ lệ so với giới hạn thay đổi ra sao khi dàn bay hơi ấm lên? (c) Giải thích xu hướng ấy bằng van tiết lưu.
:::

## Máy thật

::: exercise exr:frg-coldest-day {level=1 kind=data}
Vào ngày lạnh nhất, hệ thống 372 có nhiệt độ ngoài trời trung bình \qty{-1.8}{°C} và dòng nước trung bình ở \qty{35.2}{°C}. Nó cấp \qty{142.1}{kW.h} nhiệt với \qty{54.8}{kW.h} [@heatpumpmonitor2026]. (a) Tìm hệ số của nó ngày hôm ấy. (b) Lấy phía nóng cao hơn dòng nước \qty{5}{K} và phía lạnh thấp hơn không khí \qty{6}{K}. Tìm giới hạn Carnot và tỉ lệ so với giới hạn ấy mà bơm nhiệt đạt được.
:::

::: exercise exr:frg-two-samples {level=2 kind=data}
Một ngôi nhà cần \qty{12000}{kW.h} nhiệt trong một năm. (a) Tìm điện năng cho bơm nhiệt ở trung vị của heatpumpmonitor.org, 3,94. (b) Tìm điện năng cho trung vị của dự án Electrification of Heat, 2,80. (c) Tìm điện năng cho lò sưởi điện. (d) Nêu hai lí do vì sao các chủ nhà trên heatpumpmonitor.org có thể đạt kết quả tốt hơn các ngôi nhà của dự án.
:::

::: exercise exr:frg-air-con {level=1 kind=estimation}
Một máy điều hoà giữ mát căn phòng bằng cách lấy ra \qty{1.5}{kW} nhiệt. $K_\mathrm{fr}$ của nó là 3,5. (a) Tìm công suất điện của nó. (b) Tìm nhiệt lượng nó trả ra đường phố. (c) Vì sao nó làm việc vất vả hơn vào ngày nóng hơn?
:::

::: exercise exr:frg-cooling-data {level=2 kind=data}
31 bơm nhiệt làm mát đã lấy \qty{79029}{kW.h} nhiệt ra khỏi các ngôi nhà với \qty{15204}{kW.h} [@heatpumpmonitor2026]. (a) Tìm hệ số của chúng khi coi như một cỗ máy, và so nó với trung vị 5,29. (b) Nước mát của chúng ra ở nhiệt độ trung vị \qty{14.3}{°C}, với không khí ở \qty{22.6}{°C}. Lấy phía lạnh thấp hơn nước \qty{5}{K} và phía nóng cao hơn không khí \qty{6}{K}, rồi tìm giới hạn Carnot. (c) Chúng đạt tỉ lệ bao nhiêu so với giới hạn ấy?
:::

## Thực hành

::: exercise exr:frg-lab-cooler {level=2 kind=data}
Giả sử bạn đổ nước vào các chai của @lab:frg-fridge-cop ở \qty{20}{°C} thay vì \qty{40}{°C}, và nước lại nguội tới \qty{4}{°C}. (a) Tìm nhiệt lượng tủ lạnh lấy từ nước. (b) Với $K_\mathrm{fr} = 1{,}6$, tìm phần số đọc thêm của công tơ. (c) Công tơ đọc theo bước \qty{0.01}{kW.h}. Vì sao khởi đầu ấm hơn cho kết quả tốt hơn?
:::

::: exercise exr:frg-winter-model {level=3 kind=computation}
Dùng mô hình của @fig:frg-winter-day. Một ngôi nhà ở \qty{21}{°C} mất \qty{250}{W/K}, phía nóng chạy cao hơn dòng nước \qty{5}{K} và phía lạnh thấp hơn không khí \qty{6}{K}. Cỗ máy đạt \qty{45}{\%} giới hạn Carnot. Cho không khí giữ ở \qty{0}{°C} cả ngày. (a) Tìm nhiệt lượng ngôi nhà cần trong một ngày. (b) Tìm hệ số và điện năng trong ngày với dòng nước ở \qty{35}{°C}. (c) Làm lại với dòng nước ở \qty{45}{°C}. (d) Dòng nước mát hơn tiết kiệm được bao nhiêu điện năng?
:::
