---
title: Bài tập
source: content/S14-motion-and-newtons-laws/09-weight/exercises.md
source_hash: "2905597c"
translator: agent
reviewed_by: ""
---

Hãy cho mỗi đáp số kèm đơn vị, với số chữ số có nghĩa mà dữ liệu cho phép. Trên Trái Đất lấy $g = \const{g}$, trừ khi bài cho giá trị khác. Bỏ qua không khí trừ khi bài nói khác. Làm việc trong hệ quy chiếu gắn với mặt đất, và chọn chiều dương hướng lên cho lực và gia tốc. Vẽ mỗi lực thành mũi tên bắt đầu từ vật chịu lực, và gọi tên lực theo vật tác dụng nó. Cân chia độ theo kilôgam đo lực ép lên nó rồi chia cho \const{g}.

## Trọng lượng

::: exercise exr:wgt-other-worlds (Hộp đồ ăn trên các thế giới khác) {level=1 kind=computation}
Hộp đồ ăn treo đứng yên dưới lực kế lò xo chia độ theo niutơn. Trên Trái Đất, lực kế chỉ \qty{19.6}{N}. (a) Tìm khối lượng của hộp. (b) Trên thế giới khác, cũng lực kế đó chỉ \qty{3.24}{N}. Tìm cường độ trường hấp dẫn ở đó, và dùng @sec:wgt-weight để gọi tên thế giới này. (c) Trên Sao Hỏa, $g = \qty{3.7}{N/kg}$. Sao Mộc không có bề mặt rắn. Trong khí quyển của nó, ở mức có áp suất gần bằng áp suất ở mực nước biển trên Trái Đất, $g = \qty{23.1}{N/kg}$ [@williams2026]. Tìm số chỉ của lực kế ở mỗi nơi. (d) Ở nơi nào trong bốn nơi, hộp có trọng lượng lớn nhất? Ở nơi nào nó có khối lượng lớn nhất?
:::

::: exercise exr:wgt-latitude (Cân của cửa hàng từ Singapore đến Oslo) {level=2 kind=data}
Bảng cho trọng lực chuẩn ở mực nước biển tại sáu vĩ độ, lấy từ dữ liệu của @fig:wgt-g-latitude [@nima2000].

| nơi | vĩ độ (°) | $g$ (m/s²) |
| --- | --- | --- |
| xích đạo | 0,00 | 9,780325 |
| Singapore | 1,35 | 9,780354 |
| | 45,00 | 9,806198 |
| | 50,00 | 9,810702 |
| Oslo | 59,91 | 9,819106 |
| Bắc Cực | 90,00 | 9,832185 |

Cân của cửa hàng đo lực ép lên đĩa cân rồi chia cho \qty{9.81}{N/kg}, ở mọi nước. Người bán đặt hộp cá khối lượng \qty{10.000}{kg} đứng yên trên cân. (a) Tìm số chỉ của cân ở Singapore và ở Oslo, cả hai ở mực nước biển. (b) Tìm hiệu hai kết quả, tính bằng gam. (c) Ở vĩ độ nào cân chỉ đúng khối lượng thật? Dùng hai hàng ở hai bên \qty{9.81}{m/s^2}, và coi $g$ thay đổi đều giữa hai hàng đó. (d) Thay vào đó, người bán dùng cân hai đĩa và bộ quả cân đã biết khối lượng. Ở Oslo, cân hai đĩa có cho kết quả khác không? Hãy giải thích. (e) Gần mặt đất, cứ lên cao mỗi mét thì $g$ giảm khoảng \qty{3e-6}{m/s^2}. Cửa hàng nằm cao hơn mực nước biển \qty{300}{m}. Hãy ước lượng điều này làm kết quả cho hộp cá thay đổi bao nhiêu gam, và so sánh với (b).
:::

## Phản lực pháp tuyến

::: exercise exr:wgt-book-stack (Chồng ba quyển sách) {level=1 kind=computation}
Ba quyển sách nằm yên thành một chồng trên bàn, @fig:wgt-exr-book-stack. Quyển A ở dưới cùng có khối lượng \qty{1.20}{kg}, quyển B ở giữa \qty{0.80}{kg}, và quyển C trên cùng \qty{0.50}{kg}. (a) Vẽ giản đồ lực của mỗi quyển sách. (b) Tìm phản lực pháp tuyến của B lên C, của A lên B, và của bàn lên A. (c) Bàn tay ấn xuống mặt trên của C với \qty{4.0}{N}, và các quyển sách vẫn đứng yên. Tìm lại ba phản lực pháp tuyến. (d) Nêu lực cùng cặp với phản lực pháp tuyến của A lên B. Nó tác dụng lên vật nào, và theo hướng nào? (e) Tấm đệm xốp mềm thay cho mặt bàn. Các quyển sách lún xuống một chút rồi nằm yên. Những phản lực pháp tuyến nào thay đổi?
:::

::: figure fig:wgt-exr-book-stack {fig=s14-09-exr-book-stack width=0.9}
Ba quyển sách xếp chồng trên bàn (tình huống giả định, @exr:wgt-book-stack). (a) Không có lực nào khác. (b) Bàn tay ấn xuống quyển trên cùng. Hãy tự vẽ các lực lên mỗi quyển sách.
:::

::: exercise exr:wgt-wall (Quyển sách ép vào tường) {level=2 kind=context}
Học sinh ép quyển sách khối lượng \qty{0.60}{kg} áp phẳng vào tường bằng lực đẩy nằm ngang \qty{15}{N}, @fig:wgt-exr-wall. Quyển sách vẫn đứng yên. (a) Vẽ giản đồ lực của quyển sách. Gọi tên mỗi lực theo vật tác dụng nó. (b) Tìm độ lớn và hướng của phản lực pháp tuyến của tường. (c) Tường cũng tác dụng lực ma sát dọc theo bề mặt của nó. Tìm độ lớn và hướng của lực này. (d) Một bạn cùng lớp nói: "Phản lực pháp tuyến luôn bằng trọng lượng." Hãy dùng (b) để sửa lời bạn ấy. (e) Học sinh đẩy với \qty{25}{N}, và quyển sách vẫn đứng yên. Những lực nào thay đổi, những lực nào giữ nguyên? (f) Với lực đẩy nhỏ hơn nhiều, quyển sách trượt xuống. Chương 10 giải thích vì sao. Hãy nói bằng lời lực nào không thể tăng đủ lớn.
:::

::: figure fig:wgt-exr-wall {fig=s14-09-exr-wall width=0.9}
Bàn tay ép quyển sách áp phẳng vào tường (tình huống giả định, @exr:wgt-wall). Hình chỉ vẽ lực đẩy của bàn tay. Hãy nhìn hướng của lực đẩy, và nghĩ xem tường đẩy lại theo hướng nào.
:::

## Cân

::: exercise exr:wgt-two-scales (Mỗi bàn chân trên một cái cân) {level=1 kind=computation}
Người phụ nữ đứng yên, mỗi bàn chân trên một trong hai cái cân sức khỏe, @fig:wgt-exr-two-scales. Cả hai cân đều chia độ theo kilôgam. Cân bên trái chỉ \qty{34.2}{kg}, và cân bên phải chỉ \qty{29.8}{kg}. (a) Tìm phản lực pháp tuyến của mỗi cân lên cô. (b) Tìm trọng lượng và khối lượng của cô. (c) Cô nghiêng sang trái rồi lại đứng yên. Bây giờ cân bên trái chỉ \qty{40.1}{kg}. Cân bên phải chỉ bao nhiêu? (d) Giải thích vì sao tổng hai kết quả không đổi khi cô đứng yên. Tổng đó có giữ nguyên khi cô khuỵu gối nhanh không?
:::

::: figure fig:wgt-exr-two-scales {fig=s14-09-exr-two-scales width=0.9}
Người phụ nữ đặt mỗi bàn chân trên một trong hai cái cân sức khỏe (tình huống giả định, @exr:wgt-two-scales). Các màn hình được vẽ lớn phía trên cân. Hãy so sánh hai kết quả với khối lượng của cô.
:::

::: exercise exr:wgt-shelf (Đẩy lên kệ, kéo thanh ngang) {level=2 kind=computation}
Bạn gái khối lượng \qty{48.0}{kg} đứng yên trên cân sức khỏe. (a) Tìm trọng lượng của bạn ấy. (b) Bạn dùng bàn tay ép lên mặt dưới của cái kệ cố định, với lực \qty{90}{N}, @fig:wgt-exr-shelf (a). Vẽ giản đồ lực của bạn. Tìm số chỉ của cân theo niutơn và theo kilôgam. (c) Sau đó bạn kéo xuống thanh ngang cố định trên đầu với lực \qty{120}{N}, như ở hình (b). Tìm lại số chỉ. (d) Bạn phải kéo thanh ngang mạnh bao nhiêu để cân chỉ số không? (e) Bạn nói: "Khi đẩy lên kệ, mình nặng hơn." Hãy sửa lời bạn ấy bằng hai từ trọng lượng và trọng lượng biểu kiến.
:::

::: figure fig:wgt-exr-shelf {fig=s14-09-exr-shelf width=1}
Bạn gái trên cân sức khỏe (tình huống giả định, @exr:wgt-shelf). (a) Bạn đẩy lên cái kệ cố định. (b) Bạn kéo xuống thanh ngang cố định. Hình chỉ vẽ các lực của bàn tay. Hãy nhìn hướng của mỗi lực, và tìm lực cùng cặp với nó tác dụng lên bạn.
:::

::: exercise exr:wgt-knee-bend (Khuỵu gối nhanh trên cân) {level=3 kind=estimation}
Đứng trên cân sức khỏe, khuỵu gối nhanh rồi dừng ở điểm thấp nhất. Hãy ước lượng số chỉ nhỏ nhất và lớn nhất với người \qty{60}{kg}. Coi phần giữa cơ thể đi xuống \qty{0.30}{m} trong \qty{0.50}{s}. Nó nhanh dần đều trong nửa đầu thời gian, và chậm dần với cùng tốc độ thay đổi trong nửa sau. Rồi phác đồ thị số chỉ theo thời gian, từ trước đến sau lúc khuỵu gối. Đánh dấu trọng lượng trên hình phác.
:::

## Thang máy, rơi tự do và quỹ đạo

::: exercise exr:wgt-lift-graph (Đọc chuyến đi từ số chỉ của cân) {level=2 kind=data}
Hành khách đứng trên cân trong thang máy. @fig:wgt-exr-lift-graph cho số chỉ của cân theo thời gian trong một chuyến đi. Thang máy đứng yên lúc đầu và lúc cuối. (a) Tìm khối lượng của hành khách. (b) Tìm gia tốc của thang máy ở mỗi giai đoạn, kèm dấu. (c) Thang máy đi lên hay đi xuống? Hãy giải thích từ thứ tự các bậc. (d) Tìm tốc độ đều của thang máy theo hai cách, từ giai đoạn đầu và từ giai đoạn cuối. (e) Phác đồ thị vận tốc của thang máy theo thời gian. Dùng nó để tìm quãng đường thang máy đi. Các tầng của tòa nhà cách nhau \qty{3.0}{m}. Thang máy đi qua bao nhiêu tầng?
:::

::: figure fig:wgt-exr-lift-graph {fig=s14-09-exr-lift-graph width=1}
Số chỉ của cân dưới chân hành khách trong một chuyến đi của thang máy (tình huống giả định, @exr:wgt-lift-graph). Thang máy đứng yên trước \qty{2.0}{s} và sau \qty{14.1}{s}. Hãy so sánh mỗi bậc với số chỉ lúc đứng yên.
:::

::: exercise exr:wgt-drop-tower (Tháp rơi ở hội chợ) {level=2 kind=computation}
Trong tháp rơi ở hội chợ, người chơi ngồi trên ghế rơi từ trạng thái đứng yên trong \qty{2.50}{s}, không bị hãm. Rồi phanh hãm ghế chậm dần đều đến khi dừng trong \qty{1.50}{s}, @fig:wgt-exr-drop-tower. Bỏ qua không khí và ma sát trong lúc rơi. Người chơi có khối lượng \qty{50.0}{kg}. (a) Tìm tốc độ lúc cuối giai đoạn rơi và quãng đường rơi. (b) Tìm lực của ghế lên người chơi trong lúc rơi. Trọng lượng của người chơi trong lúc rơi là bao nhiêu? (c) Tìm gia tốc trong lúc hãm, kèm hướng. (d) Tìm lực của ghế lên người chơi trong lúc hãm. Lực này lớn gấp bao nhiêu lần trọng lượng? (e) Tìm quãng đường hãm.
:::

::: figure fig:wgt-exr-drop-tower {fig=s14-09-exr-drop-tower width=0.9}
Tháp rơi ở hội chợ (tình huống giả định, @exr:wgt-drop-tower). Ghế bắt đầu đứng yên trên đỉnh, rơi tự do, rồi phanh hãm nó dừng lại gần mặt đất. Hãy nhìn độ dài của mỗi phần chuyến đi.
:::

::: exercise exr:wgt-zero-g (Chuyến bay không có trọng lượng biểu kiến) {level=2 kind=context}
Để huấn luyện nhà du hành vũ trụ, máy bay bay qua một cái bướu trên trời, @fig:wgt-exr-zero-g. Trên bướu, trong khoảng \qty{22}{s}, cánh không tạo lực nâng, và động cơ chỉ đẩy mạnh bằng lực cản của không khí. Vì vậy máy bay chuyển động như vật rơi tự do. Trước và sau bướu, máy bay kéo lên với gia tốc \qty{8.0}{m/s^2} hướng lên. Hành khách khối lượng \qty{70.0}{kg} đứng trên cân gắn chặt vào sàn. (a) Trên bướu, cân chỉ bao nhiêu? Những lực nào tác dụng lên hành khách ở đó? (b) Tìm số chỉ của cân trong lúc kéo lên, theo niutơn, theo kilôgam, và theo bội số của trọng lượng. (c) Trên bướu, máy bay đi lên trong nửa đầu thời gian và đi xuống trong nửa sau. Một học sinh nói rằng cân chỉ nhiều hơn khi đi lên. Hãy sửa lời học sinh. (d) Ở @ex:wgt-iss, trạm ở độ cao \qty{420}{km}, nơi $g = \qty{8.63}{m/s^2}$. Hành khách trên bướu giống nhà du hành vũ trụ trong trạm ở điểm nào? Khác ở điểm nào?
:::

::: figure fig:wgt-exr-zero-g {fig=s14-09-exr-zero-g width=1}
Đường bay của máy bay bay qua bướu để huấn luyện nhà du hành vũ trụ (tình huống giả định, @exr:wgt-zero-g). Máy bay kéo lên, bay qua bướu trong trạng thái rơi tự do, rồi lại kéo lên. Hãy nhìn xem gia tốc của máy bay hướng về đâu trong mỗi phần.
:::

::: exercise exr:wgt-moon-lift (Thang máy đánh lừa cái cân) {level=3 kind=derivation}
(a) Bắt đầu từ @eq:wgt-lift. Chứng tỏ rằng trong thang máy có gia tốc $a$, cân chia độ theo kilôgam chỉ $m(1 + a/g)$. (b) Tìm gia tốc của thang máy trên Trái Đất mà trong đó cân chỉ nhiều hơn khối lượng thật 10 %. (c) Mang cũng cái cân đó, làm trên Trái Đất, lên Mặt Trăng, nơi $g_\mathrm{M} = \qty{1.62}{m/s^2}$. Nó vẫn chia lực ép cho \const{g}. Thang máy trên Mặt Trăng phải chuyển động với gia tốc nào để cân chỉ đúng khối lượng thật? (d) Thang máy bắt đầu từ trạng thái đứng yên. Tìm tốc độ của nó sau \qty{10}{s} với gia tốc ở (c). Thang máy thật có giữ được gia tốc này trong một chuyến đi dài không? (e) Chứng tỏ rằng trong mọi trường hợp, kết quả chỉ phụ thuộc vào tổng $g + a$.
:::

## Bài thực hành

::: exercise exr:wgt-lab-down (Điện thoại trong chuyến đi xuống) {level=2 kind=data}
Học sinh làm lại @lab:wgt-phone-lift trong một chuyến đi giữa hai tầng. @fig:wgt-exr-lab-down cho bản ghi của điện thoại, đặt nằm phẳng, màn hình hướng lên. Đây là số đọc mô phỏng. Bảng cho trung bình gia tốc ở phần phẳng của mỗi giai đoạn, theo thứ tự trong bản ghi.

| giai đoạn | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| số đọc trung bình (m/s²) | $-0{,}02$ | $-0{,}85$ | $-0{,}02$ | 0,80 | $-0{,}02$ |

Ba số đọc áp suất đầu tiên đều là \qty{100905}{Pa}. Ba số đọc cuối là \qty{101117}{Pa}, \qty{101116}{Pa} và \qty{101117}{Pa}. (a) Tìm độ lệch không của cảm biến, và gia tốc của thang máy ở mỗi giai đoạn. (b) Gọi tên mỗi giai đoạn: đứng yên, nhanh dần, đều hay chậm dần. Thang máy đi lên hay đi xuống? Hãy kiểm tra câu trả lời bằng áp suất. (c) Học sinh có khối lượng \qty{52.0}{kg}. Tìm số chỉ của cân dưới chân học sinh ở các giai đoạn 2, 3 và 4. (d) Tìm độ cao của chuyến đi với $\rho g = \qty{11.77}{Pa/m}$. Thang máy đi qua bao nhiêu tầng cao \qty{3.0}{m}? (e) Chỗ lõm của giai đoạn 2 rộng khoảng \qty{2.2}{s} ở nửa độ sâu của nó. Hãy ước lượng tốc độ đều của thang máy.
:::

::: figure fig:wgt-exr-lab-down {fig=s14-09-exr-lab-down width=1}
Bản ghi của điện thoại trên sàn thang máy (số đọc mô phỏng, @exr:wgt-lab-down). (a) Gia tốc, với năm giai đoạn được đánh số. (b) Áp suất không khí, mỗi giây một giá trị trung bình. Hãy so sánh thứ tự của chỗ lõm và cái bướu ở (a) với chuyến đi ở @sec:wgt-lift-lab.
:::

## Các quan niệm sai

::: exercise exr:wgt-claims (Bốn lời khẳng định sai) {level=1 kind=context}
Mỗi lời khẳng định dưới đây đều sai. Hãy sửa nó trong một hoặc hai câu, và nêu quy tắc vật lí mà bạn dùng. (a) "Vận động viên nhảy cầu đứng yên ở đầu ván nhún. Ván cong xuống dưới chân cô, nên nó đẩy lên với lực nhỏ hơn trọng lượng của cô." (b) "Người nhảy dù rơi với tốc độ không đổi \qty{55}{m/s}. Cô đang rơi, nên cô không có trọng lượng biểu kiến, như trong thang máy đang rơi." Ở câu này đừng bỏ qua không khí. (c) "Trên con tàu giữa sóng lớn, cân sức khỏe chỉ một số khác nhau ở mỗi con sóng, nên khối lượng của người thay đổi." (d) "Trong thang máy nhanh dần đi lên, Trái Đất kéo tôi mạnh hơn. Vì thế cân chỉ nhiều hơn."
:::
