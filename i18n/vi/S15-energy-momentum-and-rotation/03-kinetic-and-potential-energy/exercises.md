---
title: Bài tập
source: content/S15-energy-momentum-and-rotation/03-kinetic-and-potential-energy/exercises.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Hãy cho mỗi đáp số kèm đơn vị, với số chữ số có nghĩa mà dữ liệu cho phép. Trên Trái Đất lấy $g = \const{g}$. Bỏ qua không khí, trừ khi bài nói khác. Coi mỗi vật chuyển động như một khối, không quay. Coi mỗi lò xo tuân theo định luật Hooke, và bỏ qua khối lượng của lò xo. Mỗi khi cho một giá trị của $U_g$, hãy nêu mức không của giá trị đó. Gọi tên vật mà mỗi năng lượng thuộc về.

## Động năng

::: exercise exr:kpe-everyday (Năng lượng khi chuyển động) {level=1 kind=computation}
Tìm động năng của mỗi vật. (a) Quả bóng quần vợt \qty{58}{g} được giao với tốc độ \qty{50}{m/s}. (b) Người đi xe đạp cùng chiếc xe, tổng cộng \qty{75}{kg}, chuyển động với tốc độ \qty{6.0}{m/s}. (c) Xe tải \qty{40000}{kg} chạy với tốc độ \qty{80}{km/h}. Cho đáp số tính bằng mêgajun. (d) Quả bóng quần vợt cần tốc độ bao nhiêu để có động năng bằng người đi xe đạp ở (b)?
:::

::: exercise exr:kpe-crate (Thùng hàng trên sàn nhám) {level=2 kind=computation}
Minh đẩy thùng hàng \qty{40}{kg} từ trạng thái đứng yên dọc theo sàn nằm ngang. Lực đẩy của Minh không đổi, bằng \qty{150}{N} dọc theo sàn, và Minh đẩy trên quãng đường \qty{5.0}{m}. Hệ số ma sát trượt giữa thùng và sàn là 0,25. (a) Tìm công của lực đẩy và công của lực ma sát lên thùng trên \qty{5.0}{m} đó. (b) Tìm tổng công lên thùng. Rồi dùng định lí động năng để tìm tốc độ của thùng khi Minh ngừng đẩy. (c) Thùng trượt tiếp rồi dừng lại. Thùng trượt bao xa sau khi Minh buông tay? (d) Tìm công của lực ma sát lên thùng trên cả quãng đường. So sánh công đó với công của lực đẩy.
:::

::: exercise exr:kpe-overtake (Tăng tốc trên đường) {level=2 kind=context}
Ô tô \qty{1500}{kg} tăng tốc hai lần trong một chuyến đi, @fig:kpe-exr-overtake. Lần đầu, ô tô tăng tốc từ trạng thái đứng yên lên \qty{60}{km/h} ở giao lộ. Sau đó, ô tô tăng tốc từ \qty{80}{km/h} lên \qty{100}{km/h} để vượt xe tải. (a) Tìm độ biến thiên động năng của ô tô mỗi lần. (b) Mức tăng tốc độ lần thứ hai bằng một phần ba lần thứ nhất. Giải thích vì sao hai độ biến thiên động năng vẫn bằng nhau. (c) Bắt đầu từ \qty{100}{km/h}, ô tô nhận thêm cùng tổng công đó một lần nữa. Tìm tốc độ mới của ô tô. (d) Một người lái xe nói rằng mỗi \qty{20}{km/h} tăng thêm cần cùng một năng lượng. Chị ấy nói đúng không? Nêu lí do.
:::

::: figure fig:kpe-exr-overtake {fig=s15-03-exr-overtake width=0.9}
Động năng của ô tô ở @exr:kpe-overtake theo tốc độ, từ trạng thái đứng yên tới \qty{120}{km/h}. Các đường nét đứt đánh dấu \qty{60}{km/h}, \qty{80}{km/h} và \qty{100}{km/h}. Hãy tự vẽ hai lần tăng của $K$.
:::

::: exercise exr:kpe-same-push (Cùng lực đẩy lên hai xe đẩy) {level=3 kind=derivation}
Hai xe đẩy đứng yên trên đường ray nằm ngang không có ma sát. Xe A có khối lượng \qty{0.25}{kg}, còn xe B có khối lượng \qty{1.00}{kg}. Hợp lực không đổi \qty{2.0}{N} dọc theo đường ray tác dụng lên mỗi xe. (a) Lực tác dụng lên mỗi xe trên quãng đường \qty{0.50}{m}. Tìm động năng và tốc độ của mỗi xe ở cuối quãng đường. (b) Chứng tỏ rằng xe bắt đầu từ trạng thái đứng yên nhận $K = F d$, dù khối lượng bao nhiêu. (c) Giờ lực tác dụng lên mỗi xe trong cùng một khoảng thời gian: thời gian xe A đi hết \qty{0.50}{m}. Tìm thời gian đó. Rồi tìm quãng đường, tốc độ và động năng của xe B. (d) Chứng tỏ rằng lực $F$ tác dụng trong thời gian $t$ cho xe khối lượng $m$ động năng $K = F^2 t^2 / (2 m)$. Với cùng lực đẩy trong cùng thời gian, xe nào nhận nhiều động năng hơn?
:::

## Quãng đường phanh

::: exercise exr:kpe-hc-force (Lực hãm phanh trong Bộ luật Giao thông Đường bộ Anh) {level=2 kind=data}
Bảng cho quãng đường phanh $d$ của Bộ luật Giao thông Đường bộ Anh [@dft-highway-code]. Mỗi tốc độ được đổi cả ra mét trên giây. Lấy ô tô \qty{1500}{kg}.

| tốc độ (mph) | 20 | 30 | 40 | 50 | 60 | 70 |
| --- | --- | --- | --- | --- | --- | --- |
| $v$ (m/s) | 8,94 | 13,41 | 17,88 | 22,35 | 26,82 | 31,29 |
| $d$ (m) | 6 | 14 | 24 | 38 | 55 | 75 |

(a) Tìm động năng của ô tô ở mỗi tốc độ. (b) Lực hãm phanh thực hiện công làm ô tô dừng lại. Tìm lực hãm phanh $K/d$ cho mỗi tốc độ. (c) Các lực bạn tìm được cho thấy điều gì? Giải thích vì sao cùng một lực hãm phanh cho mọi tốc độ làm $d$ tăng theo $v^2$. (d) Từ số liệu ở 20 mph và quy tắc $v^2$, dự đoán quãng đường ở 50 và 70 mph. So sánh với bảng. (e) Bảng làm tròn mỗi quãng đường tới mét. Vậy quãng đường ở 20 mph có thể là bất kì giá trị nào từ \qty{5.5}{m} tới \qty{6.5}{m}. Tìm khoảng giá trị của dự đoán ở 70 mph.
:::

::: exercise exr:kpe-wet (Đường ướt) {level=2 kind=context}
Ô tô \qty{1300}{kg} chạy với tốc độ \qty{30}{m/s} trên đường cao tốc. Khi phanh hết cỡ, mặt đường đẩy ngược lại ô tô với lực \qty{9.0}{kN} khi đường khô và \qty{4.5}{kN} khi đường ướt. Coi mỗi lực là không đổi. (a) Tìm động năng của ô tô và quãng đường phanh trên đường khô. (b) Tìm quãng đường phanh trên đường ướt. (c) Đường ướt. Cây đổ nằm chắn phía trước ô tô, cách điểm bắt đầu phanh đúng bằng quãng đường phanh trên đường khô. Tìm động năng và tốc độ của ô tô khi tới chỗ cây đổ. Cho cả tốc độ tính bằng kilômét trên giờ. (d) Trên đường ướt, từ tốc độ nào thì ô tô dừng được trong quãng đường phanh của đường khô?
:::

## Thế năng trọng trường

::: exercise exr:kpe-tower (Lên tòa nhà) {level=2 kind=computation}
Hoa có khối lượng \qty{55}{kg}. Tòa nhà của Hoa có bãi đỗ xe thấp hơn tầng trệt \qty{3.0}{m}, @fig:kpe-exr-tower. Căn hộ của Hoa cao hơn tầng trệt \qty{15.0}{m}, và mái cao hơn tầng trệt \qty{21.0}{m}. Hoa đi thang máy từ bãi đỗ xe lên căn hộ. (a) Đặt mức không ở tầng trệt. Tìm $U_g$ của Hoa ở bãi đỗ xe và ở căn hộ. (b) Làm lại (a) với mức không ở bãi đỗ xe, rồi ở mái. (c) Tìm độ biến thiên $U_g$ của Hoa với mỗi mức không. Bạn nhận thấy điều gì? (d) Tìm công của trọng lực lên Hoa trong chuyến đi thang máy. (e) Sau đó Hoa đi thang máy trở xuống bãi đỗ xe. Tìm độ biến thiên $U_g$ của Hoa trong cả lượt đi và về.
:::

::: figure fig:kpe-exr-tower {fig=s15-03-exr-tower width=0.9}
Tòa nhà ở @exr:kpe-tower nhìn từ bên cạnh, với độ cao của bãi đỗ xe, căn hộ và mái tính từ tầng trệt. Hãy tự đánh dấu ba mức không.
:::

::: exercise exr:kpe-climb (Hai mươi tầng cầu thang) {level=2 kind=estimation}
Lan có khối lượng khoảng \qty{60}{kg}. Lan leo cầu thang của tòa nhà 20 tầng, mỗi tầng cao khoảng \qty{3.0}{m}. (a) Ước lượng độ biến thiên $U_g$ của Lan từ chân lên đỉnh tòa nhà. (b) Nhãn bánh quy ghi mỗi chiếc có năng lượng thức ăn \qty{200}{kJ}. Bao nhiêu lần leo như vậy cho độ biến thiên $U_g$ bằng năng lượng thức ăn của một chiếc bánh quy? (c) Lan có thể chạy với tốc độ \qty{6.0}{m/s}. So sánh động năng của Lan khi đó với độ biến thiên $U_g$ ở (a). (d) Cơ thể Lan không thể biến toàn bộ năng lượng thức ăn thành công trên cầu thang. Điều đó làm đáp số ở (b) quá lớn hay quá nhỏ?
:::

## Thế năng đàn hồi

::: exercise exr:kpe-spring-energy (Lò xo lớn và lò xo nhỏ) {level=1 kind=computation}
(a) Lò xo trong hệ thống treo của ô tô có độ cứng \qty{30000}{N/m}. Tìm thế năng đàn hồi của lò xo khi bị nén \qty{4.0}{cm}. (b) Lò xo trong bút bấm có độ cứng \qty{200}{N/m}. Tìm thế năng đàn hồi của lò xo khi bị nén \qty{5.0}{mm}. (c) Phải nén lò xo bút bao nhiêu để tích trữ năng lượng ở (a)? Lò xo bút có làm được như vậy không? (d) Lò xo ô tô bị nén bao nhiêu khi có thế năng đàn hồi \qty{54}{J}?
:::

::: exercise exr:kpe-dart (Bệ phóng phi tiêu đồ chơi) {level=2 kind=computation}
Bệ phóng đồ chơi có lò xo nằm ngang, độ cứng \qty{300}{N/m}. Bạn đẩy phi tiêu xốp \qty{12}{g} lùi lại, tựa vào lò xo, rồi thả tay. Phi tiêu rời lò xo khi lò xo trở về chiều dài tự nhiên. Bỏ qua lực ma sát. (a) Phải nén lò xo bao nhiêu để phóng phi tiêu với tốc độ \qty{4.0}{m/s}? (b) Bạn nén lò xo \qty{3.0}{cm}. Tìm thế năng đàn hồi của lò xo và tốc độ phóng. Tìm cả lực giữ lò xo ở độ nén đó. (c) Bạn nén lò xo xa gấp đôi, \qty{6.0}{cm}. Thế năng đàn hồi thay đổi bao nhiêu lần? Tốc độ phóng thay đổi bao nhiêu lần?
:::

::: exercise exr:kpe-trampoline (Nhảy trên bạt nhún) {level=3 kind=estimation}
Đức có khối lượng \qty{50}{kg}. Đức rơi từ trạng thái đứng yên ở độ cao \qty{1.5}{m} so với mặt bạt của bạt nhún, @fig:kpe-exr-trampoline. Mặt bạt lún xuống \qty{0.50}{m} trước khi Đức dừng lại ở điểm thấp nhất. Coi mặt bạt là lò xo tuân theo định luật Hooke, không có khối lượng. Không có lực cản, và không có gì khác thực hiện công. (a) Đặt mức không ở điểm thấp nhất. Tìm $U_g$ của Đức lúc đầu. (b) Ở điểm thấp nhất, toàn bộ năng lượng đó nằm trong mặt bạt. Tìm độ cứng của mặt bạt. (c) Tìm lực đẩy của mặt bạt lên Đức ở điểm thấp nhất. Lực đó gấp mấy lần trọng lượng của Đức? (d) Tìm tốc độ của Đức khi vừa chạm mặt bạt. (e) Lần sau, Đức rơi từ độ cao \qty{3.0}{m} so với mặt bạt. Mặt bạt có lún xuống gấp đôi, tức \qty{1.0}{m}, không? So sánh thế năng đàn hồi của mặt bạt khi lún \qty{1.0}{m} với năng lượng mà Đức mang tới.
:::

::: figure fig:kpe-exr-trampoline {fig=s15-03-exr-trampoline width=0.9}
Đức ở @exr:kpe-trampoline lúc đầu, cao \qty{1.5}{m} so với mặt bạt phẳng, và ở điểm thấp nhất, khi mặt bạt thấp hơn \qty{0.50}{m}. Hãy tự vẽ các cột năng lượng ở hai thời điểm.
:::

## Biểu đồ cột năng lượng

::: exercise exr:kpe-match (Ghép biểu đồ) {level=1 kind=context}
@fig:kpe-exr-match cho ba biểu đồ cột năng lượng, (a), (b) và (c), không có số. Trong mỗi chuyển động dưới đây, không có lực cản, và không có gì bên ngoài hệ thực hiện công. Ghép mỗi chuyển động với biểu đồ của nó. Một chuyển động không có biểu đồ, nên hãy tự vẽ biểu đồ cho chuyển động đó.

(1) Hòn đá rơi từ trên cầu, từ lúc được thả tới ngay trước khi chạm mặt nước.

(2) Đĩa trên bàn đệm khí nằm ngang bị đẩy lùi, ép vào lò xo, rồi được thả. Biểu đồ đi từ lúc đó tới lúc đĩa rời lò xo.

(3) Quả bóng được ném thẳng đứng lên, mức không ở tay. Biểu đồ đi từ lúc quả bóng rời tay tới khi quả bóng lên được nửa độ cao cực đại.

(4) Quả bóng được ấn xuống lò xo thẳng đứng rồi được thả, mức không ở điểm thấp nhất. Biểu đồ đi từ lúc đó tới đỉnh đường bay.
:::

::: figure fig:kpe-exr-match {fig=s15-03-exr-match width=1}
Ba biểu đồ cột năng lượng không có số, cho @exr:kpe-match. Mỗi biểu đồ so sánh các kho $K$, $U_g$ và $U_s$ trước và sau. Hãy tự vẽ biểu đồ của chuyển động không ghép được.
:::

::: exercise exr:kpe-window (Ba cú ném từ cửa sổ) {level=2 kind=context}
Nam ném quả bóng \qty{0.30}{kg} với tốc độ \qty{7.0}{m/s} từ cửa sổ cao \qty{6.0}{m} so với sân, @fig:kpe-exr-window. Nam ném ba lần: thẳng đứng lên, nằm ngang, và chếch \qty{30}{°} xuống dưới phương ngang. Sau khi quả bóng rời tay, không có lực cản, và không có gì khác thực hiện công. Đặt mức không ở sân. (a) Tìm động năng của quả bóng, $U_g$ và tổng của chúng khi quả bóng rời tay. (b) Vẽ biểu đồ cột của cú ném thẳng đứng lên ở ba thời điểm. Đó là lúc thả, ở đỉnh, và ngay trước khi chạm sân. (c) Tìm độ cao cực đại so với sân của cú ném thẳng đứng lên. (d) Tìm tốc độ của quả bóng khi tới sân, cho mỗi cú ném. Bạn nhận thấy điều gì? (e) Vì sao hướng ném không làm thay đổi đáp số ở (d)?
:::

::: figure fig:kpe-exr-window {fig=s15-03-exr-window width=0.9}
Ba cú ném ở @exr:kpe-window từ cửa sổ xuống sân, tức mức không. Hãy tự vẽ các biểu đồ cột.
:::

::: exercise exr:kpe-hand-throw (Công của bàn tay) {level=2 kind=computation}
Ana giữ yên quả bóng \qty{0.40}{kg} trong tay. Ana đẩy quả bóng thẳng đứng lên với lực không đổi \qty{15}{N} trên quãng đường \qty{0.50}{m}, rồi quả bóng rời tay, @fig:kpe-exr-hand. Đặt mức không ở chỗ bắt đầu đẩy, và bỏ qua không khí. (a) Tìm công của tay Ana và công của trọng lực lên quả bóng trong khi đẩy. (b) Dùng định lí động năng để tìm động năng và tốc độ của quả bóng khi rời tay. (c) Sau đó, không có lực cản, và không có gì khác thực hiện công. Quả bóng lên cao bao nhiêu so với điểm rời tay? (d) Chứng tỏ rằng đỉnh cao hơn điểm bắt đầu một đoạn $W_\text{hand}/(m g)$, với $W_\text{hand}$ là công của tay Ana. (e) Vẽ biểu đồ cột có một cột xám cho công của tay Ana. So sánh quả bóng đứng yên trước khi đẩy với quả bóng ở đỉnh.
:::

::: figure fig:kpe-exr-hand {fig=s15-03-exr-hand width=0.9}
Quả bóng ở @exr:kpe-hand-throw lúc bắt đầu đẩy, khi rời tay ở chỗ cao hơn \qty{0.50}{m}, và ở đỉnh. Hãy tự vẽ biểu đồ cột.
:::

::: exercise exr:kpe-swing (Em bé trên xích đu) {level=3 kind=context}
Mai ngồi trên xích đu có dây dài \qty{2.5}{m}, và khối lượng của Mai cùng ghế là \qty{30}{kg}, @fig:kpe-exr-swing. Bố kéo Mai lùi lại tới khi dây hợp với phương thẳng đứng góc \qty{40}{°}. Rồi bố thả Mai từ trạng thái đứng yên. Coi Mai là vật nhỏ ở đầu dây. Không có lực cản, và không có gì khác thực hiện công. Đặt mức không ở điểm thấp nhất của xích đu. (a) Chứng tỏ khi dây hợp với phương thẳng đứng góc $\theta$, Mai ở cao hơn điểm thấp nhất $h = L(1 - \cos\theta)$. Tìm $h$ ở \qty{40}{°}. (b) Tìm $U_g$ của Mai lúc đầu và tốc độ của Mai ở điểm thấp nhất. (c) Tìm tốc độ của Mai khi dây đi qua góc \qty{20}{°} trên đường đi xuống. (d) Dây luôn kéo Mai. Vì sao dây không thực hiện công lên Mai? (e) Em bé nặng hơn có chuyển động nhanh hơn ở điểm thấp nhất không? Nêu lí do.
:::

::: figure fig:kpe-exr-swing {fig=s15-03-exr-swing width=0.9}
Xích đu ở @exr:kpe-swing với dây hợp với phương thẳng đứng góc \qty{40}{°}, và điểm thấp nhất của ghế. Hãy tự vẽ độ cao $h$ và các cột năng lượng.
:::

## Bài thực hành

::: exercise exr:kpe-foam (Quả bóng xốp trong video) {level=2 kind=data}
Linh làm lại bài thực hành ở @sec:kpe-fall-lab với quả bóng xốp mềm \qty{20}{g}, bán kính \qty{4.5}{cm}. Linh thả quả bóng từ trạng thái đứng yên, tâm cao \qty{2.000}{m} so với sàn, tức mức không. Linh đánh dấu một khung hình sau mỗi \qty{0.050}{s}, @fig:kpe-exr-foam. Bảng cho một số số đọc mô phỏng của Linh. Mỗi độ cao có độ bất định $\pm\qty{5}{mm}$. Mỗi tốc độ được tính từ hai độ cao, như trong bài thực hành, với độ bất định $\pm\qty{0.071}{m/s}$.

| $t$ (s) | 0,05 | 0,15 | 0,25 | 0,35 | 0,45 | 0,55 |
| --- | --- | --- | --- | --- | --- | --- |
| $h$ (m) | 1,989 | 1,889 | 1,700 | 1,411 | 1,037 | 0,578 |
| $v$ (m/s) | 0,57 | 1,40 | 2,45 | 3,29 | 4,16 | 4,94 |

(a) Tìm $U_g$ của quả bóng lúc thả. (b) Tìm $K$, $U_g$ và tổng của chúng ở mỗi thời điểm trong bảng. (c) Tìm độ bất định của tổng ở \qty{0.55}{s}, như ở @ex:kpe-lab. (d) Tổng có giữ nguyên trong phạm vi độ bất định không? So sánh với quả bóng quần vợt trong bài thực hành. (e) Nêu lí do của sự khác nhau giữa hai quả bóng.
:::

::: figure fig:kpe-exr-foam {fig=s15-03-exr-foam width=0.9}
Độ cao của quả bóng xốp ở @exr:kpe-foam theo thời gian (số đọc mô phỏng). Đường cong nét đứt cho chuyển động rơi không có lực cản. Hãy tự vẽ tổng $K + U_g$ theo thời gian.
:::

## Các quan niệm sai

::: exercise exr:kpe-claims (Năm khẳng định về năng lượng) {level=1 kind=context}
Mỗi khẳng định dưới đây đều sai. Với mỗi khẳng định, hãy nói chỗ sai, và đưa ra khẳng định đúng, kèm con số khi có thể.

(a) "Xe tay ga của tôi ở \qty{20}{km/h} có động năng gấp đôi khi ở \qty{10}{km/h}."

(b) "Quyển sách trên giá sách đang đứng yên, nên nó không có năng lượng."

(c) "Hòn đá ở đáy giếng không thể có $U_g$ âm, vì không năng lượng nào có thể nhỏ hơn không."

(d) "Quả bóng rơi nhanh dần vì năng lượng của nó đẩy nó xuống."

(e) "Lò xo bị kéo giãn xa gấp đôi có thế năng đàn hồi gấp đôi."
:::
