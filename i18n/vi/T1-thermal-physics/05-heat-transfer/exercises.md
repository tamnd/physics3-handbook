---
title: Bài tập
source: content/T1-thermal-physics/05-heat-transfer/exercises.md
source_hash: "5bcb00bb"
translator: agent
reviewed_by: ""
---

## Dẫn nhiệt

::: exercise exr:htr-box {level=1 kind=computation}
Một thùng giữ lạnh mang đi dã ngoại có thành bằng xốp polystyren dày \qty{3.0}{cm}, với $k = \qty{0.027}{W/(m.K)}$ và tổng diện tích \qty{0.90}{m^2}. Nước đá giữ bên trong ở \qty{0}{°C}, còn mặt ngoài ở \qty{30}{°C}. (a) Tìm dòng nhiệt đi vào thùng. (b) Trong một ngày bao nhiêu nhiệt đi vào? (c) Làm tan \qty{1}{kg} nước đá cần \qty{334}{kJ}. Mỗi ngày bao nhiêu nước đá tan?
:::

::: figure fig:htr-exr-profile {fig=t1-05-exr-profile width=0.75}
Nhiệt độ qua một bức tường ba lớp, dùng cho @exr:htr-read-profile. Mỗi lớp dày \qty{10}{cm}.
:::

::: exercise exr:htr-read-profile {level=1 kind=data}
@fig:htr-exr-profile cho nhiệt độ qua một bức tường gồm ba lớp dày bằng nhau, ở trạng thái dừng. (a) Lớp nào cách nhiệt tốt nhất? (b) Lớp giữa có $k = \qty{0.040}{W/(m.K)}$. Tìm mật độ dòng nhiệt. (c) Tìm độ dẫn nhiệt của hai lớp còn lại.
:::

::: exercise exr:htr-igloo {level=2 kind=estimation}
Hai người ngồi trong một căn lều tuyết khi ngoài trời lạnh \qty{-30}{°C}. Vách lều là \qty{30}{cm} tuyết nén, với $k = \qty{0.19}{W/(m.K)}$, và có diện tích \qty{14}{m^2}. Lớp không khí ở hai mặt vách được tính như ở @sec:htr-conduction. Mỗi người tỏa ra khoảng \qty{100}{W}. Ước lượng nhiệt độ không khí trong lều. Vách lều có tan không?
:::

::: figure fig:htr-exr-bridge {fig=t1-05-exr-bridge width=0.7}
Một mét vuông tường cách nhiệt, cắt ra để nhìn bên trong. Các bu lông thép xuyên qua lớp bông thủy tinh từ mặt này sang mặt kia. Dùng cho @exr:htr-bridge.
:::

::: exercise exr:htr-bridge {level=2 kind=computation}
Tấm tường ở @fig:htr-exr-bridge có \qty{1.0}{m^2} bông thủy tinh dày \qty{10}{cm}, với $k = \qty{0.038}{W/(m.K)}$. Năm bu lông thép đường kính \qty{16}{mm} xuyên qua nó, với $k = \qty{60.5}{W/(m.K)}$. Một mặt của tấm ở \qty{20}{°C} và mặt kia ở \qty{0}{°C}. (a) Tìm dòng nhiệt qua bông thủy tinh. (b) Tìm dòng nhiệt qua năm bu lông, và so sánh diện tích của chúng với diện tích bông. (c) Vì sao thợ xây lót một miếng nhựa giữa đầu bu lông và tường?
:::

::: exercise exr:htr-wind-window {level=2 kind=computation}
Khi có bão, lớp không khí bên ngoài tòa nhà mỏng đi, và $h$ ở đó tăng từ \qty{25}{W/(m^2 K)} lên \qty{60}{W/(m^2 K)}. (a) Tổn thất nhiệt của cửa sổ một lớp kính tăng bao nhiêu phần trăm, và của cửa sổ hai lớp kính? Dùng các giá trị của @ex:htr-window. (b) Bức tường gạch của @ex:htr-room-wall đã có \qty{10}{cm} bông thủy tinh. Tổn thất của nó tăng bao nhiêu? (c) Một ngôi nhà cũ cần sưởi nhiều hơn hẳn vào ngày có gió so với ngày lặng gió. Nếu tường và kính không giải thích được, thì điều gì giải thích?
:::

## Tiếp xúc

::: exercise exr:htr-floors {level=1 kind=context}
Người ta muốn một nền phòng tắm không làm lạnh bàn chân trần khi phòng ở \qty{20}{°C}. Có thể chọn bê tông, bần hoặc gỗ sồi. (a) Đọc ba nhiệt độ tiếp xúc trên @fig:htr-contact-curve, và xếp thứ tự ba loại nền. (b) Chủ nhà chọn bê tông, và sưởi nền từ bên dưới lên \qty{33}{°C}. Nếu cả ba loại nền đều ở nhiệt độ này thì chúng cho cảm giác thế nào? (c) Với nền có sưởi, loại nào đưa nhiệt của ống nước nóng vào phòng tốt nhất?
:::

::: exercise exr:htr-sauna {level=1 kind=computation}
Trong phòng xông hơi, ghế và mọi thứ khác đều ở \qty{90}{°C}. Dùng các hệ số thâm nhập nhiệt của @ex:htr-spoons, và da ở \qty{33}{°C}. (a) Tìm nhiệt độ tiếp xúc với ghế gỗ sồi. (b) Tìm nhiệt độ tiếp xúc với tay nắm bằng thép không gỉ. (c) Ở \qty{60}{°C}, da bị bỏng trong vài giây. Nên làm tay nắm cửa bằng gì?
:::

::: exercise exr:htr-tongue {level=2 kind=context}
Ở xứ lạnh, trẻ em được dặn không bao giờ áp lưỡi vào cột kim loại trong mùa đông. Lấy lưỡi ở \qty{35}{°C} với hệ số thâm nhập nhiệt của da, và cột ở \qty{-20}{°C}. (a) Tìm nhiệt độ tiếp xúc với cột thép và với cột gỗ sồi, dùng các giá trị của @ex:htr-spoons. (b) Trong mỗi trường hợp, chuyện gì xảy ra với nước trên lưỡi? (c) Có người bị dính lưỡi. Nước ấm gỡ được lưỡi ra, còn giật mạnh thì không. Hãy giải thích vì sao thép giữ chặt đến thế.
:::

::: exercise exr:htr-uptake-ratio {level=2 kind=derivation}
Độ dẫn nhiệt của thép gấp 88 lần gỗ sồi. Ngón tay có mất nhiệt cho thép gấp 88 lần không? (a) Dùng @eq:htr-uptake và @eq:htr-contact để chứng tỏ rằng nhiệt lượng rời mỗi mét vuông của ngón tay trong một thời gian ngắn $t$ vào khoảng
$$ \frac{Q}{A} \approx \frac{b_1 b_2}{b_1 + b_2}\,(T_1 - T_2)\,\sqrt{t} . $$
(b) Tìm tỉ số giữa nhiệt lượng mất cho thép và cho gỗ sồi. (c) Công thức trở thành gì khi $b_2$ lớn hơn $b_1$ rất nhiều? Khi đó điều gì giới hạn sự mất nhiệt? Hãy trả lời bằng lời.
:::

## Đối lưu

::: figure fig:htr-exr-flask {fig=t1-05-exr-flask width=0.45}
Một chiếc phích, cắt ra để nhìn bên trong. Dùng cho @exr:htr-flask.
:::

::: exercise exr:htr-flask {level=2 kind=data}
Chiếc phích ở @fig:htr-exr-flask có hai lớp vỏ thép, ở giữa là chân không. Người ta đổ vào đó \qty{1.0}{kg} nước ở \qty{95}{°C}. Sau 12 giờ trong căn phòng \qty{20}{°C}, nước còn \qty{65}{°C}. (a) Tìm hằng số thời gian, và tích $hA$ của cả chiếc phích. Bỏ qua nhiệt dung của thép. (b) Lúc đầu phích mất nhiệt với công suất bao nhiêu? (c) Dự đoán nhiệt độ sau 24 giờ. (d) Dẫn nhiệt và đối lưu không vượt qua được chân không. Hãy nêu hai đường mà nhiệt vẫn thoát ra.
:::

::: exercise exr:htr-steel-ball {level=3 kind=computation}
Một viên bi thép đường kính \qty{10}{mm} ra khỏi lò ở \qty{300}{°C} và nguội đi trong luồng không khí ở \qty{20}{°C}, với $h = \qty{50}{W/(m^2 K)}$. Thép có $k = \qty{14.9}{W/(m.K)}$, $\rho = \qty{7900}{kg/m^3}$ và $c = \qty{477}{J/(kg.K)}$. (a) Chứng tỏ rằng hằng số thời gian của viên bi bán kính $r$ là $\tau = \rho c r/(3h)$, và tính nó. (b) Khi nào viên bi ở \qty{50}{°C}? (c) Định luật Newton cần cả viên bi có một nhiệt độ duy nhất. Hãy so sánh chênh lệch nhiệt độ bên trong viên bi với chênh lệch giữa bề mặt viên bi và không khí. (d) Trong bể dầu có $h = \qty{1000}{W/(m^2 K)}$, định luật còn đúng không?
:::

::: figure fig:htr-exr-can {fig=t1-05-exr-can width=0.85}
Nhiệt độ của hai lon nước giống nhau theo thời gian, một lon trong không khí lặng và một lon trước quạt. Phòng ở \qty{20}{°C}. Số đọc mô phỏng, dùng cho @exr:htr-can.
:::

::: exercise exr:htr-can {level=2 kind=data}
Hai lon giống nhau, mỗi lon có \qty{0.33}{kg} nước và bề mặt \qty{0.030}{m^2}, nguội đi từ \qty{60}{°C} (@fig:htr-exr-can). (a) Đọc trên hình xem mỗi lon mất bao lâu để phần vượt so với phòng giảm còn một nửa. (b) Tìm hai hằng số thời gian. (c) Tìm $h$ trong không khí lặng và khi có quạt. (d) Mỗi lon mất bao lâu để nguội từ \qty{60}{°C} xuống \qty{25}{°C}?
:::
