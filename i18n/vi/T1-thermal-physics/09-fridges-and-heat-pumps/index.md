---
title: Tủ lạnh và bơm nhiệt
source: content/T1-thermal-physics/09-fridges-and-heat-pumps/index.md
source_hash: "5658a01c"
translator: agent
reviewed_by: ""
---

::: figure fig:frg-opening {fig=t1-09-opening width=1}
Bơm nhiệt của một ngôi nhà ở Northumberland, nước Anh, trong năm từ tháng Mười hai 2025 đến tháng Mười một 2026. Nó dùng \qty{4968}{kW.h} điện năng, lấy \qty{14513}{kW.h} nhiệt từ không khí ngoài trời và cấp \qty{19481}{kW.h} nhiệt cho ngôi nhà. Số liệu đo của hệ thống 372 trên heatpumpmonitor.org [@heatpumpmonitor2026].
:::

Một ngôi nhà ở miền bắc nước Anh được sưởi suốt một năm bằng một chiếc hộp đặt ngoài vườn. Chiếc hộp lấy \qty{4968}{kW.h} điện năng từ lưới điện. Ngôi nhà nhận được \qty{19481}{kW.h} nhiệt, gần gấp bốn lần (@fig:frg-opening). Lò sưởi điện cho một jun nhiệt với mỗi jun điện năng. Nồi hơi đốt khí cho ít hơn thế một chút với mỗi jun khí đốt. Vậy ba jun còn lại từ đâu ra, vào những ngày không khí ngoài trời dưới điểm đóng băng?

Chúng đến từ chính không khí lạnh. Chiếc hộp là một bơm nhiệt, tức một động cơ chạy ngược, giống tủ lạnh ở Chương 7. Nó lấy nhiệt từ vật lạnh và đưa cho vật ấm hơn. Công nó cần ít hơn nhiệt lượng nó chuyển đi. Chương 7 đã tìm giới hạn của tỉ số ấy cho tủ lạnh. Chương này đặt tên cho tỉ số và lật giới hạn lại cho bơm nhiệt. Rồi nó tháo một chiếc tủ lạnh thật ra. Bên trong, chất lỏng sôi trong khoang lạnh và ngưng tụ ở mặt sau, với các trạng thái lấy từ số liệu thật. Cuối cùng là các bơm nhiệt được đo trong hàng trăm ngôi nhà, máy điều hoà, và bài thực hành với tủ lạnh trong bếp nhà bạn.

Chương này dùng giản đồ năng lượng của Chương 6, với $Q_\mathrm{h}$, $Q_\mathrm{c}$ và công là các số dương. Nó cũng dùng giới hạn @eq:sdl-fridge-limit, nhiệt ẩn của Chương 4, cùng entropy và giản đồ $T$-$S$ của Chương 8.

## Mục tiêu

Học xong chương này, bạn có thể:

- mô tả tủ lạnh và bơm nhiệt như những động cơ chạy ngược, và tìm hệ số hiệu năng của chúng;
- tính giới hạn Carnot của tủ lạnh và của bơm nhiệt, và giải thích vì sao độ nâng nhiệt độ nhỏ thì có lợi;
- theo dõi chu trình nén hơi của tủ lạnh thật trên giản đồ $T$-$s$ và giản đồ $p$-$h$, với số liệu của isobutan;
- đọc hiệu năng đo được của bơm nhiệt và máy điều hoà thật, và nói điều gì giới hạn nó;
- đo hệ số hiệu năng của tủ lạnh trong nhà bằng một công tơ điện.

## Bạn đã sẵn sàng chưa?

Hãy thử các câu sau trước. Nếu trả lời sai, hãy đọc lại @sec:eng-cycles, @sec:sdl-carnot-theorem, @sec:cal-latent-heat hoặc @sec:ent-changes.

::: check chk:frg-ready
1. Mỗi chu trình, một tủ lạnh nhận \qty{50}{J} công và nhả \qty{120}{J} nhiệt cho căn bếp. Nó lấy bao nhiêu nhiệt từ bên trong?
2. Tìm nhiệt lượng lớn nhất mà một tủ lạnh có thể chuyển từ \qty{255}{K} lên \qty{295}{K} với mỗi jun công.
3. Cần bao nhiêu nhiệt để \qty{0.20}{kg} nước sôi hoá hơi ở \qty{100}{°C}? Lấy $L_\mathrm{v} = \qty{2.26}{MJ/kg}$.
4. Một ấm đun nước dùng \qty{0.10}{kW.h} điện năng. Hãy đổi ra jun.
5. Trong một quá trình thuận nghịch ở nhiệt độ không đổi \qty{300}{K}, một khối khí nhận \qty{600}{J} nhiệt. Tìm độ biến thiên entropy của nó.
:::

## Dự đoán

Trước khi đọc tiếp, hãy xem @fig:frg-predict. Một căn bếp đóng kín, cửa ra vào và cửa sổ đều đóng. Vào một ngày nóng, bạn để cửa tủ lạnh mở suốt một giờ, mong làm mát căn phòng. Không khí trong bếp sẽ mát đi, giữ nguyên hay ấm lên? Hãy ghi lại dự đoán và lí do. @sec:frg-backward cho câu trả lời.

::: figure fig:frg-predict {fig=t1-09-predict width=0.7}
Một căn bếp đóng kín ở \qty{28}{°C} vào một ngày nóng, cửa tủ lạnh để mở. Tủ lạnh vẫn cắm điện và vẫn chạy.
:::
