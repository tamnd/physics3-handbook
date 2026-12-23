---
title: Máy thật
source: content/T1-thermal-physics/09-fridges-and-heat-pumps/04-frg-real.md
source_hash: "9bfa1804"
translator: agent
reviewed_by: ""
---

Bơm nhiệt được bán dựa trên một con số đo trong phòng thử nghiệm, ở một cặp nhiệt độ cố định. Một ngôi nhà thì sống qua cả mùa đông thời tiết đổi thay, lại còn nước nóng cho sinh hoạt. Khi ấy thước đo công bằng là cả năm. Hệ số hiệu năng theo mùa là nhiệt lượng bơm nhiệt cấp trong một năm, chia cho điện năng nó dùng trong năm ấy. Đó là hệ số hiệu năng lấy trung bình theo thời tiết.

Nhiều chủ nhà nay đã tự đo hệ số này. Trên trang mở heatpumpmonitor.org, họ chia sẻ số đọc của hai công tơ, từng phút một [@heatpumpmonitor2026]. Một công tơ nhiệt đặt trên dòng nước rời bơm nhiệt, và một công tơ điện đặt trên nguồn cấp của nó. Các công tơ đếm cả máy bơm nước và mọi lò sưởi điện dự phòng, ngoài bơm nhiệt. Giới kĩ thuật gọi đó là ranh giới H4. Chúng tôi lấy năm từ 1 tháng Mười hai 2025 đến 30 tháng Mười một 2026. Chúng tôi giữ các hệ thống có đủ một năm và gần như không có chỗ trống ở cả hai công tơ. Trong 421 hệ thống như thế, 414 hệ thống lấy nhiệt từ không khí. 356 hệ thống trong số đó báo số liệu ở ranh giới H4, và @fig:frg-annual cho thấy hệ số hiệu năng theo mùa của chúng phân bố ra sao.

::: figure fig:frg-annual {fig=t1-09-annual width=0.8}
Hệ số hiệu năng theo mùa của 356 bơm nhiệt nguồn không khí trên heatpumpmonitor.org, ở ranh giới H4 [@heatpumpmonitor2026]. Năm tính từ 1 tháng Mười hai 2025 đến 30 tháng Mười một 2026. Trung vị là 3,94, và một nửa số hệ thống nằm giữa 3,59 và 4,28. Các vạch cho thấy trung vị của hai thử nghiệm ở Anh trên nhiều kiểu nhà hơn, 2,80 và 2,44 [@eoh2023].
:::

Trung vị là 3,94. Một nửa số bơm nhiệt nằm giữa 3,59 và 4,28, và một phần mười kém nhất cho dưới 3,28. Hệ thống trung vị đạt \qty{48}{\%} giới hạn Carnot của nhiệt độ dòng nước và nhiệt độ ngoài trời, nên quy tắc ước lượng của @sec:frg-carnot-limits đúng. Phần lớn các hệ thống dùng propan, R290, và trung vị của chúng là 4,04. Sáu hệ thống nguồn đất có trung vị 4,41, vì đất giữ ấm hơn không khí mùa đông.

Những chủ nhà này đã chọn đo và chia sẻ, và nhiều người đã chỉnh hệ thống của mình rất kĩ. Họ không phải là một mẫu công bằng của mọi bơm nhiệt. Dự án Electrification of Heat đã đo 742 bơm nhiệt trong nhiều kiểu nhà ở Anh, lắp vào năm 2020 và 2021. Energy Systems Catapult điều hành dự án ấy. Các hệ thống nguồn không khí của dự án có trung vị 2,80 ở ranh giới H4, một nửa nằm giữa 2,53 và 3,09 [@eoh2023]. Cùng báo cáo ấy nêu 2,44 cho một thử nghiệm cũ hơn ở Anh. Ngay cả các bơm nhiệt này cũng cho từ 2 đến 3 jun nhiệt với mỗi jun, trong khi lò sưởi điện cho một.

## Một năm của một bơm nhiệt

Một bơm nhiệt hoạt động ra sao khi thời tiết đổi thay? Hệ thống 372 trên trang này sưởi một ngôi nhà ở Northumberland, miền bắc nước Anh, qua sàn có ống nước bên trong. Số đọc hằng ngày của nó, trên @fig:frg-daily, cho thấy cả hai mặt của sự đánh đổi [@heatpumpmonitor2026]. Vào ngày lạnh nhất, 5 tháng Một 2026, nhiệt độ ngoài trời trung bình là \qty{-1.8}{°C}. Bơm nhiệt cấp \qty{142}{kW.h} nhiệt với \qty{54.8}{kW.h}, hệ số 2,59. Vào những ngày dịu quanh \qty{10}{°C}, ngôi nhà cần chưa tới một nửa lượng nhiệt ấy, và hệ số tăng lên khoảng 4,6.

::: figure fig:frg-daily {fig=t1-09-daily width=1}
Số đọc hằng ngày của hệ thống 372 trên heatpumpmonitor.org, từ 1 tháng Mười hai 2025 đến 30 tháng Mười một 2026 [@heatpumpmonitor2026]. Đó là một bơm nhiệt nguồn không khí sưởi dưới sàn ở Northumberland. (a) Hệ số của mỗi ngày có ít nhất \qty{3}{kW.h} nhiệt, theo nhiệt độ ngoài trời trung bình. (b) Nhiệt của mỗi ngày. Về mùa hè, bơm nhiệt đun nước cho vòi, ở nhiệt độ cao hơn, và hệ số của nó lại giảm.
:::

Về mùa hè, ngôi nhà không cần nhiệt để sưởi phòng, và bơm nhiệt chỉ đun nước cho vòi. Nước phải đạt khoảng \qty{50}{°C}, nên độ nâng lại tăng và hệ số giảm xuống giữa 3 và 4. Cả năm, hệ thống cấp \qty{19481}{kW.h} nhiệt với \qty{4968}{kW.h} điện năng, hệ số hiệu năng theo mùa là 3,92.

Một mô hình đơn giản cho thấy hình dạng ấy từ đâu ra. Lấy một ngôi nhà mất nhiệt \qty{250}{W} cho mỗi kelvin chênh lệch giữa bên trong ở \qty{21}{°C} và không khí. Nước chảy tới sàn ở một nhiệt độ cố định, và phía nóng của chất lỏng chạy ấm hơn thế \qty{5}{K}. Dàn lạnh chạy lạnh hơn không khí \qty{6}{K}. Cho cỗ máy đạt \qty{45}{\%} giới hạn Carnot của nó, gần với mức hệ thống 372 đạt được. @fig:frg-winter-day theo dõi một ngôi nhà như thế qua một ngày mùa đông.

::: figure fig:frg-winter-day {fig=t1-09-winter-day width=1 interactive=frg-winter}
Mô hình một ngày mùa đông, không khí ngoài trời trung bình \qty{-2}{°C} và ấm hơn \qty{4}{K} lúc ba giờ chiều. Ngôi nhà mất \qty{250}{W/K} và nước chảy tới sàn ở \qty{35}{°C}. (a) Nhiệt ngôi nhà cần và công suất điện của bơm nhiệt trong ngày. (b) Hệ số hiệu năng, từ 2,7 lúc ba giờ sáng tới 3,2 vào buổi chiều. Các đường cong là mô hình, không phải số đo.
:::

Trong ngày mô hình, ngôi nhà cần \qty{138}{kW.h} nhiệt, và bơm nhiệt lấy \qty{47.3}{kW.h}, hệ số trung bình 2,9. Con số này gần với những ngày lạnh nhất của hệ thống 372. Với bộ tản nhiệt cần nước ở \qty{55}{°C}, điện năng tăng lên \qty{62.9}{kW.h} và hệ số giảm còn 2,2. Một ngày trung bình \qty{-10}{°C} với sưởi sàn cần \qty{186}{kW.h} nhiệt và \qty{74.3}{kW.h} điện năng, hệ số 2,5. Bơm nhiệt làm việc vất vả nhất đúng lúc nó làm việc kém nhất, nhưng nó vẫn hơn lò sưởi điện.

::: example ex:frg-saved (Nhiệt lượng đến từ không khí)
Hệ thống 372 cấp \qty{19481}{kW.h} nhiệt trong năm với \qty{4968}{kW.h} điện năng. Bao nhiêu nhiệt đến từ không khí ngoài trời? Lò sưởi điện sẽ cần bao nhiêu điện năng cho cùng lượng nhiệt ấy?

*Giải.* Theo @eq:frg-first-law, nhiệt từ không khí là $Q_\mathrm{c} = Q_\mathrm{h} - W_\mathrm{in} = 19481 - 4968 = \qty{14513}{kW.h}$. Đó là \qty{74.5}{\%} lượng nhiệt. Lò sưởi điện có $K_\mathrm{hp} = 1$, nên nó sẽ cần \qty{19481}{kW.h}, gần gấp bốn lần.

*Kiểm tra.* Tỉ số $19481/4968 = 3{,}92$ là hệ số hiệu năng theo mùa, và $1 - 1/3{,}92 = 0{,}745$ là phần đến từ không khí.
:::

## Làm mát

Máy điều hoà là cùng cỗ máy với bơm nhiệt nhưng làm việc ngược lại, và một số hệ thống trên trang làm cả hai. Về mùa hè, chủ nhà cho nước mát chảy qua chính các sàn ấy hoặc qua các quạt dàn lạnh. 31 hệ thống đã chuyển hơn \qty{500}{kW.h} nhiệt ra khỏi nhà trong năm. Tổng cộng chúng lấy ra \qty{79029}{kW.h} với \qty{15204}{kW.h} điện năng. Hệ số làm mát trung vị $K_\mathrm{fr}$ của chúng là 5,29, một nửa nằm giữa 4,52 và 5,93 [@heatpumpmonitor2026].

Các con số này cao hơn các con số khi sưởi, vì một lí do mà @fig:frg-carnot-cop cho thấy rõ. Nước mát rời bơm nhiệt ở nhiệt độ trung vị \qty{14.3}{°C}, đủ mát cho một căn phòng. Bên ngoài, không khí trung bình \qty{22.6}{°C} trong lúc chúng làm mát. Độ nâng nhỏ, nên giới hạn lớn. Tủ lạnh có việc khó hơn, với khoang tủ dưới điểm đóng băng khá xa trong một căn bếp ấm.

Không phải tủ lạnh nào cũng nén hơi. Tủ lạnh chạy khí của @ex:ent-gas-fridge không có máy nén, và chạy bằng nhiệt từ ngọn lửa hay một bộ đốt điện. Những tủ lạnh hấp thụ như thế chạy êm, và làm mát xe nhà di động và phòng khách sạn. Mô-đun Peltier của @lab:sdl-peltier hoàn toàn không có bộ phận chuyển động, nhưng chỉ đạt khoảng \qty{5}{\%} giới hạn của nó. Nó hợp với hộp giữ lạnh nhỏ, không hợp với căn bếp. Các máy rắn khác, dùng nam châm hay cao su bị kéo căng, vẫn đang được chế tạo trong phòng thí nghiệm.

::: check chk:frg-real
1. Một bơm nhiệt cấp \qty{12000}{kW.h} nhiệt trong một năm với \qty{3500}{kW.h} điện năng. Tìm hệ số hiệu năng theo mùa của nó và nhiệt lượng nó lấy từ không khí.
2. Vì sao trung vị của heatpumpmonitor.org cao hơn trung vị của dự án Electrification of Heat?
3. Vì sao hệ thống 372 có hệ số thấp nhất vào ngày lạnh nhất trong năm?
4. Vì sao một máy điều hoà làm mát nước xuống \qty{14}{°C} có hệ số cao hơn một tủ đông?
:::
