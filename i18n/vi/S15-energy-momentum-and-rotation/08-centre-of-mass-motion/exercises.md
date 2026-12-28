---
title: Bài tập
source: content/S15-energy-momentum-and-rotation/08-centre-of-mass-motion/exercises.md
source_hash: "74f199f8"
translator: agent
reviewed_by: ""
---

Hãy cho mỗi đáp số kèm đơn vị, với số chữ số có nghĩa mà dữ liệu cho phép. Trên Trái Đất lấy $g = \const{g}$, và bỏ qua không khí, trừ khi bài nói khác. Trước khi tìm khối tâm, hãy chọn gốc tọa độ và chiều dương của mỗi trục, rồi nói rõ bạn lấy hệ gồm những gì.

## Tìm khối tâm

::: exercise exr:cmo-dumbbell (Tạ tay) {level=1 kind=computation}
Chiếc tạ tay có quả tạ \qty{5.0}{kg} ở một đầu thanh nhẹ, và quả tạ \qty{3.0}{kg} ở đầu kia, cách quả thứ nhất \qty{0.40}{m}. Đặt gốc tọa độ ở quả tạ \qty{5.0}{kg}, chiều dương hướng về phía quả tạ kia. (a) Tìm khối tâm. (b) Kiểm tra rằng các khoảng cách từ khối tâm tới hai quả tạ tỉ lệ nghịch với khối lượng. (c) Gắn thêm quả tạ \qty{2.0}{kg} vào đầu có quả tạ \qty{3.0}{kg}. Tìm khối tâm mới, và cho biết khối tâm đã dời đi bao xa.
:::

::: exercise exr:cmo-sun-jupiter (Mặt Trời và Sao Mộc) {level=2 kind=context}
Mặt Trời có khối lượng \qty{1.989e30}{kg} và bán kính \qty{6.957e8}{m}. Sao Mộc có khối lượng \qty{1.898e27}{kg}, và khoảng cách trung bình từ Sao Mộc tới Mặt Trời là \qty{7.785e11}{m}. Coi cả hai là chất điểm đặt ở tâm của chúng. (a) Tìm khoảng cách từ tâm Mặt Trời tới khối tâm của Mặt Trời và Sao Mộc. (b) Điểm này nằm trong hay ngoài Mặt Trời, và cách bề mặt bao xa? (c) Mặt Trời và Sao Mộc đều quay quanh điểm này một vòng trong mỗi chu kì quỹ đạo của Sao Mộc. Giải thích cách các nhà thiên văn dùng chuyển động như vậy để tìm hành tinh của ngôi sao khác. Giải thích thêm vì sao hành tinh nặng ở xa ngôi sao làm ngôi sao lắc lư rộng nhất.
:::

::: exercise exr:cmo-t-shape (Tấm bìa chữ T) {level=2 kind=computation}
Tấm bìa đồng chất có hình chữ T. Phần ngang ở trên rộng \qty{12}{cm} và cao \qty{3}{cm}. Phía dưới, ở giữa phần ngang, là phần thân rộng \qty{3}{cm} và dài \qty{9}{cm}. Đặt gốc tọa độ ở điểm giữa cạnh dưới của phần thân, trục y hướng lên dọc theo phần thân. (a) Giải thích vì sao khối tâm nằm trên trục y. (b) Tìm $y_\text{cm}$. (c) Khối tâm có nằm trong tấm bìa không? Cho biết khối tâm nằm ở đâu.
:::

::: exercise exr:cmo-roundabout (Ba em nhỏ trên đu quay) {level=2 kind=computation}
Đu quay ở sân chơi là một mâm tròn đồng chất \qty{80}{kg}, bán kính \qty{1.5}{m}, @fig:cmo-exr-roundabout. Ba em nhỏ ngồi trên mép mâm. Hệ gồm mâm và các em nhỏ. Đặt gốc tọa độ ở tâm mâm, trục x hướng về phía em A và trục y hướng về phía em B. Em A \qty{30}{kg} ngồi ở (1,5; 0) m, em B \qty{40}{kg} ở (0; 1,5) m, và em C \qty{50}{kg} ở (-1,5; 0) m. (a) Tìm khối tâm của hệ, và khoảng cách từ khối tâm tới tâm mâm. (b) Em thứ tư \qty{45}{kg} muốn đưa khối tâm về lại tâm mâm. Tìm chỗ em phải ngồi, và kiểm tra rằng điểm này nằm trên mép mâm, sai lệch chừng \qty{1}{cm}.
:::

::: figure fig:cmo-exr-roundabout {fig=s15-08-exr-roundabout width=0.6}
Đu quay của @exr:cmo-roundabout nhìn từ trên xuống, với gốc O ở tâm mâm.
:::

## Chuyển động của khối tâm

::: exercise exr:cmo-boat-walk (Đi dọc theo thuyền) {level=2 kind=context}
Một người \qty{60}{kg} đứng ở một đầu chiếc thuyền \qty{140}{kg} dài \qty{4.0}{m}. Thuyền đứng yên trên mặt nước lặng. Người đó đi tới đầu kia của thuyền rồi dừng lại. Bỏ qua lực cản của nước, và lấy chiều đi của người làm chiều dương. (a) Giải thích vì sao khối tâm của người và thuyền không di chuyển. (b) Tìm quãng đường thuyền dịch chuyển, và cho biết theo chiều nào. (c) Tìm quãng đường người dịch chuyển so với bờ.
:::

::: exercise exr:cmo-rope-pull (Kéo dây trên mặt băng) {level=2 kind=context}
Hai người trượt băng đứng yên trên mặt băng trơn, cách nhau \qty{10.0}{m}, mỗi người cầm một đầu sợi dây nhẹ. Người P có khối lượng \qty{60}{kg}, còn người Q có khối lượng \qty{40}{kg}. P kéo dây về, tay nọ nối tay kia, và hai người gặp nhau sau \qty{8.0}{s}. Hệ gồm hai người trượt băng và sợi dây. Đặt gốc tọa độ ở chỗ P bắt đầu, chiều dương hướng về phía Q, và bỏ qua ma sát. (a) Tìm chỗ hai người gặp nhau, và quãng đường mỗi người đi được. (b) Vào một hôm khác, gió thổi đều đẩy cả hai người với tổng lực \qty{10}{N}, theo chiều dương. Gió bắt đầu thổi khi P bắt đầu kéo, và hai người lại gặp nhau sau \qty{8.0}{s}. Tìm chỗ họ gặp nhau lần này. (c) Giải thích vì sao đáp số của (b) không phụ thuộc vào cách lực đẩy của gió chia cho hai người.
:::

::: exercise exr:cmo-shell-parts (Quả pháo nổ thành hai mảnh không bằng nhau) {level=3 kind=derivation}
Trên mặt đất bằng phẳng, quả pháo lẽ ra sẽ rơi cách điểm bắn một khoảng bằng tầm xa $R$. Tại đỉnh, nó nổ thành hai mảnh. Mảnh khối lượng $m_1$ dừng lại rồi rơi thẳng xuống, còn mảnh khối lượng $m_2$ bay tiếp. Bỏ qua không khí. (a) Chứng tỏ rằng mảnh thứ hai rơi tại $x_2 = R + m_1 R/(2 m_2)$. (b) Tìm $x_2$ khi $R = \qty{60}{m}$ và mảnh dừng lại có khối lượng gấp đôi mảnh kia. Kiểm tra đáp số bằng động lượng của mảnh thứ hai. (c) Giải thích vì sao cách làm ở (a) không dùng được khi vụ nổ ném mảnh thứ nhất thẳng lên.
:::

## Cân bằng và môn nhảy cao

::: exercise exr:cmo-bookcase (Giá sách cao) {level=1 kind=context}
Giá sách đồng chất, để trống, sâu \qty{0.30}{m} và cao \qty{1.80}{m}. Giá được nghiêng về phía trước quanh cạnh đáy phía trước. (a) Tìm góc nghiêng mà khi vượt quá thì giá sách lật đổ. (b) Sách nặng xếp ở các ngăn dưới cùng làm trọng tâm hạ xuống còn cách sàn \qty{0.60}{m}, vẫn ở giữa chiều sâu của giá. Tìm góc mới. (c) Một em bé trèo lên các ngăn để hở ở mặt trước. Giải thích vì sao giá sách có thể lật đổ ngay cả khi đang đứng thẳng. Giải thích thêm vì sao nên bắt chặt đồ nội thất cao vào tường.
:::

::: exercise exr:cmo-high-jump (Đỉnh của cú nhảy cao) {level=2 kind=context}
Lúc giậm nhảy, khối tâm của vận động viên nhảy cao ở độ cao \qty{1.25}{m} so với mặt đất và chuyển động lên với tốc độ \qty{4.4}{m/s}. Đây là các giá trị điển hình, không phải số liệu của một cú nhảy thật. (a) Tìm độ cao cực đại của khối tâm. (b) Với kiểu nhảy Fosbury, tại đỉnh, khối tâm của cô đi qua thấp hơn xà \qty{0.03}{m}. Với một kiểu nhảy cũ hơn, khối tâm phải đi qua cao hơn xà \qty{0.04}{m}. Tìm mức xà cao nhất mà cô vượt qua được với mỗi kiểu. (c) Cô có thể nâng đỉnh của khối tâm lên nhờ một động tác trên không không? Hãy giải thích.
:::

::: exercise exr:cmo-arms (Giơ tay lên, hạ tay xuống) {level=2 kind=estimation}
Xét vận động viên nhảy cao \qty{60}{kg}. Mỗi cánh tay chiếm khoảng 5 phần trăm khối lượng cơ thể, và khối tâm của mỗi cánh tay cách vai khoảng \qty{0.30}{m}. Hệ là toàn bộ cơ thể cô, chiều dương hướng lên. (a) Cô đứng yên và giơ hai tay từ tư thế buông thẳng xuống lên tư thế chỉ thẳng lên trên. Ước lượng khối tâm của cô nâng lên bao nhiêu. (b) Trên không, sau cú giậm nhảy, cô vung hai tay từ thẳng lên trên xuống thẳng dưới. Ước lượng phần còn lại của cơ thể dịch chuyển bao xa so với khối tâm, và theo chiều nào. (c) Khi qua xà, vận động viên nhảy kiểu Fosbury để đầu và chân buông thõng ở hai bên xà. Dùng đáp số của (b) để giải thích điều này giúp hông cô vượt qua xà như thế nào.
:::

## Bài thực hành

::: exercise exr:cmo-plumb-data (Bốn dây dọi trên tấm bìa chữ T) {level=2 kind=data}
Một học sinh làm bài thực hành của @sec:cmo-plumb-lab với tấm bìa chữ T của @exr:cmo-t-shape. Gốc tọa độ ở điểm giữa cạnh dưới của phần thân, trục y hướng lên dọc theo phần thân. Em treo tấm bìa ở bốn lỗ, tại $(-5{,}5; 11{,}5)$, $(5{,}5; 11{,}5)$, $(1{,}0; 0{,}5)$ và $(-3{,}5; 11{,}5)$ cm. Gọi chúng là lỗ 1 đến lỗ 4. Bảng cho giao điểm của bốn cặp đường kẻ của em. Đây là số đọc mô phỏng: máy tính đã tạo ra chúng để cho thấy bài thực hành như vậy cho kết quả gì.

| Các đường | $x$ (cm) | $y$ (cm) |
| --- | --- | --- |
| 1 và 2 | 0,0 | 7,9 |
| 1 và 3 | -0,1 | 8,0 |
| 2 và 3 | 0,1 | 7,9 |
| 1 và 4 | -0,4 | 8,2 |

(a) Bạn ít tin giao điểm nào nhất? Nêu lí do mà không cần tính. (b) Bỏ giao điểm đó đi. Từ ba giao điểm còn lại, tìm giá trị trung bình và độ bất định của $x$ và của $y$, như ở @sec:cmo-plumb-lab. So sánh chúng với khối tâm bạn đã tìm ở @exr:cmo-t-shape. (c) Làm tương tự với cả bốn giao điểm, và cho biết giao điểm kém đó ảnh hưởng thế nào tới kết quả.
:::

::: exercise exr:cmo-cut-corner (Tấm bìa bị cắt một góc) {level=3 kind=derivation}
Tấm bìa đồng chất hình chữ nhật rộng \qty{30}{cm} và cao \qty{20}{cm}, @fig:cmo-exr-corner. Đặt gốc tọa độ ở góc dưới bên trái, trục x dọc theo cạnh dưới và trục y hướng lên dọc theo cạnh trái. Một hình vuông cạnh $s$ được cắt khỏi góc trên bên phải. Mọi độ dài tính bằng xentimét. (a) Coi tấm bìa là cả hình chữ nhật trừ đi hình vuông. Khi đó hình vuông được tính như một diện tích bị thiếu đặt ở tâm của nó. Chứng tỏ rằng khối tâm dời khỏi điểm giữa của cả hình chữ nhật như sau. Theo trục x, khối tâm dời $-s^2(15 - s/2)/(600 - s^2)$, và theo trục y dời $-s^2(10 - s/2)/(600 - s^2)$. (b) Tìm khối tâm khi $s = \qty{10}{cm}$, và kiểm tra bằng cách cắt tấm bìa thành hai hình chữ nhật. (c) Chứng tỏ rằng khối tâm dời dọc theo đường thẳng từ tâm hình vuông qua điểm giữa của hình chữ nhật. Tìm khoảng dời khi $s = \qty{10}{cm}$. (d) Kiểm tra kết quả của (a) khi $s = \qty{20}{cm}$, lúc nhát cắt lấy đi cả đầu bên phải của tấm bìa.
:::

::: figure fig:cmo-exr-corner {fig=s15-08-exr-corner width=0.6}
Tấm bìa của @exr:cmo-cut-corner, với gốc O ở góc dưới bên trái. Hình vuông nét đứt bị cắt đi.
:::

## Những quan niệm sai

::: exercise exr:cmo-hammer (Búa cân bằng ở đâu) {level=1 kind=computation}
Chiếc búa có cán gỗ đồng chất \qty{0.25}{kg}, dài \qty{30}{cm}, và đầu búa bằng thép \qty{0.45}{kg} ở một đầu cán, @fig:cmo-exr-hammer. Coi đầu búa là một khối lượng đặt ở đầu cán, cách đầu tự do \qty{30}{cm}. Đầu búa dày \qty{3}{cm} theo chiều dọc cán. Đặt gốc tọa độ ở đầu tự do của cán, trục x dọc theo cán, hướng về phía đầu búa. (a) Tìm khối tâm của búa. (b) Một bạn nói rằng khối tâm nằm trong đầu búa, vì phần lớn khối lượng ở đó. Bạn ấy nói đúng không? Cho biết khối tâm cách đầu búa bao xa. (c) Tìm khối lượng đầu búa để khối tâm nằm đúng ở mép đầu búa. So sánh khối lượng đó với khối lượng của cán.
:::

::: figure fig:cmo-exr-hammer {fig=s15-08-exr-hammer width=0.7}
Chiếc búa của @exr:cmo-hammer, với gốc O ở đầu tự do của cán.
:::

::: exercise exr:cmo-diver (Tư thế bó gối thay đổi điều gì) {level=2 kind=context}
Vận động viên nhảy cầu rời cầu nhảy cứng \qty{10}{m}. Lúc rời cầu nhảy, khối tâm của cô ở ngay phía trên mép cầu nhảy và cách mặt nước \qty{11.0}{m}. Khối tâm chuyển động ra xa cầu nhảy với tốc độ \qty{1.2}{m/s} và lên trên với tốc độ \qty{3.0}{m/s}. Bỏ qua không khí, và lấy hướng lên và hướng ra xa cầu nhảy làm các chiều dương. (a) Tìm độ cao cực đại của khối tâm so với mặt nước. (b) Tìm thời gian tới khi khối tâm xuống tới mặt nước, và khoảng cách từ khối tâm tới mép cầu nhảy lúc đó. (c) Ở lần nhảy thứ hai với cùng cú bật nhảy, cô co người bó gối ngay và lộn hai vòng rưỡi. Cho biết mỗi điều sau có thay đổi không: đáp số của (a), các đáp số của (b), và tốc độ quay của cô. Giải thích từng điều.
:::
