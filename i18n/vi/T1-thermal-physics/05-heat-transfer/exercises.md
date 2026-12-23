---
title: Bài tập
source: content/T1-thermal-physics/05-heat-transfer/exercises.md
source_hash: "931f6b4b"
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

## Bức xạ

::: figure fig:htr-exr-frost {fig=t1-05-exr-frost width=0.8}
Hai chiếc xe trong một đêm quang mây và lặng gió, một chiếc ngoài trời và một chiếc dưới mái che. Không khí ở \qty{3}{°C}. Các mũi tên là bức xạ rời nóc mỗi xe và bức xạ chiếu xuống nóc xe. Dùng cho @exr:htr-frost.
:::

::: exercise exr:htr-frost {level=2 kind=computation}
Buổi sáng, chiếc xe ngoài trời có sương muối trên nóc, còn chiếc kia thì không (@fig:htr-exr-frost). Vậy mà không khí chưa lúc nào xuống dưới \qty{3}{°C}. Bầu trời quang gửi xuống lượng bức xạ bằng của một vật đen ở \qty{-18}{°C}, đây là giá trị mô hình. Nóc xe có $\varepsilon = 0{,}90$ và được cách nhiệt ở phía dưới. (a) Tìm mật độ dòng nhiệt tổng cộng mà nóc xe bức xạ khi nó ở \qty{3}{°C}. (b) Không khí sưởi ấm nóc xe với $h = \qty{5}{W/(m^2 K)}$. Chứng tỏ rằng hai dòng nhiệt cân bằng ở gần \qty{-6}{°C}. (c) Vì sao dưới mái che không có sương muối? (d) Vì sao đêm có gió thì không có?
:::

::: exercise exr:htr-ir-pan {level=2 kind=data}
Trong căn bếp ở \qty{21}{°C}, một người nấu ăn đo bốn thứ bằng nhiệt kế hồng ngoại đặt ở 0,95. Nước trong nồi thép cho \qty{88}{°C}, mặt ngoài sáng bóng của nồi \qty{33}{°C}, chiếc thìa gỗ trong nước \qty{84}{°C}, và một viên đá \qty{-3}{°C}. (a) Số đọc nào sai, và vì sao? (b) Giả sử thép nóng bằng nước. Tìm hệ số phát xạ của nó, bằng phép cân bằng của @lab:htr-cup-cooling. (c) Người nấu ăn chỉnh máy về hệ số phát xạ này rồi đo lại cái nồi. Bây giờ máy chỉ bao nhiêu? (d) Vì sao đo một mẩu băng giấy thì tốt hơn chỉnh máy?
:::

::: exercise exr:htr-shield {level=3 kind=derivation}
Hai vách lớn song song đối diện nhau trong chân không. Chúng ở $T_1$ và $T_2$, và cùng có hệ số phát xạ $\varepsilon$, nên mỗi vách phản xạ phần $1 - \varepsilon$ của bức xạ chiếu vào nó. (a) Gọi $J_1$ và $J_2$ là toàn bộ bức xạ rời khỏi mỗi mét vuông của vách thứ nhất và vách thứ hai, gồm cả phần phát ra và phần phản xạ. Viết một phương trình cho mỗi đại lượng. (b) Chứng tỏ rằng mật độ dòng nhiệt tổng cộng là
$$ q = \frac{\sigma\,(T_1^4 - T_2^4)}{2/\varepsilon - 1} . $$
(c) Treo một tấm mỏng cùng kim loại vào giữa hai vách, không chạm vách nào. Dòng nhiệt giảm mấy lần? (d) Tàu vũ trụ được bọc trong hai mươi tấm như thế. Chúng được lợi gì?
:::

## Phương trình truyền nhiệt

::: figure fig:htr-exr-rod {fig=t1-05-exr-rod width=0.8}
Nhiệt độ dọc theo một thanh nhôm ở một thời điểm, ít lâu sau khi phần giữa của nó bị làm nóng. Đường đứt nét tiếp xúc với đường cong tại B. Dùng cho @exr:htr-rod.
:::

::: exercise exr:htr-rod {level=1 kind=data}
@fig:htr-exr-rod cho nhiệt độ dọc theo một thanh nhôm bọc cách nhiệt, với $k = \qty{237}{W/(m.K)}$. (a) Với mỗi chỗ A, B và C, hãy cho biết ở thời điểm này nó đang ấm lên, nguội đi hay không đổi. (b) Trong ba chỗ, mật độ dòng nhiệt lớn nhất ở đâu? Đọc độ dốc của đường đứt nét rồi tính mật độ đó. (c) Phác đường cong ở thời điểm muộn hơn một chút, và sau một thời gian dài.
:::

::: exercise exr:htr-pipe {level=1 kind=context}
Ở một xứ lạnh, nhiệt độ mặt đất trong năm có trung bình \qty{5}{°C} và dao động với biên độ \qty{15}{K}. Lấy đất khô với $\ell = \qty{1.9}{m}$ cho chu kì một năm. (a) Nhiệt độ thấp nhất ở mặt đất là bao nhiêu? (b) Ống nước phải nằm sâu bao nhiêu để không bao giờ đóng băng? (c) Bao lâu sau ngày lạnh nhất ở mặt đất thì ống nước gặp nguy hiểm nhất?
:::

::: exercise exr:htr-well {level=2 kind=estimation}
(a) Từ @eq:htr-ground, chứng tỏ rằng ở độ sâu $\pi\ell$, đất ấm nhất khi mặt đất lạnh nhất. (b) Ước lượng độ sâu này trong đất khô cho chu kì một năm và một ngày. (c) Ở đó còn lại bao nhiêu phần biên độ của mặt đất? (d) Đất ẩm, và $D$ của nó lớn gấp đôi. Giếng phải sâu bao nhiêu để nước ấm nhất vào giữa mùa đông?
:::

## Bài thực hành

::: exercise exr:htr-lab-scale {level=2 kind=data}
Trong lần chạy của @lab:htr-cup-cooling, sau \qty{90}{min} cốc để hở nhẹ đi \qty{8}{g}, trên chiếc cân chỉ hiện số gam nguyên. Ở các nhiệt độ này, muốn làm bay hơi \qty{1}{kg} nước thì cần \qty{2.36}{MJ}. (a) Hơi nước mang đi bao nhiêu nhiệt? (b) Dùng bảng để tìm toàn bộ nhiệt mà cốc để hở đã mất, với $C = \qty{1270}{J/K}$. (c) Bao nhiêu phần của nó là do bay hơi? Cho biết độ bất định do bước của cân. (d) Kết quả này có khớp với các phần trên @fig:htr-lab-share không?
:::

::: figure fig:htr-exr-oil {fig=t1-05-exr-oil width=0.85}
Ba cốc nước giống nhau nguội đi từ \qty{70}{°C} trong căn phòng ở \qty{21}{°C}: một cốc để hở, một cốc có nắp, và một cốc có màng dầu ăn mỏng trên mặt nước. Số đọc mô phỏng, dùng cho @exr:htr-oil.
:::

::: exercise exr:htr-oil {level=2 kind=context}
Hai người bạn tranh cãi về chiếc nắp của @lab:htr-cup-cooling. Một người nói nó như tấm chăn, giữ không khí ấm lại bên trong. Người kia nói nó chặn hơi nước. Họ nhỏ vài giọt dầu ăn lên cốc thứ ba (@fig:htr-exr-oil). (a) Mỗi cốc mất bao lâu để nguội từ \qty{70}{°C} xuống \qty{50}{°C}? (b) Ai đúng? (c) Dùng các khoảng thời gian ấy để ước lượng phần bay hơi trong nhiệt mất đi của cốc để hở trên khoảng nhiệt độ này. (d) Bát canh nóng có váng mỡ vẫn làm bỏng lưỡi rất lâu sau khi bát canh trong đã nguội. Vì sao?
:::
