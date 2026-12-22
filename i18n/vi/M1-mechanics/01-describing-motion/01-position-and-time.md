---
title: Vị trí và thời gian
source: content/M1-mechanics/01-describing-motion/01-position-and-time.md
source_hash: "da9b5de0"
translator: agent:m1ch01
reviewed_by: ""
---

Bạn gọi điện hỏi một người bạn đang ở đâu. "Qua cột đèn ba mươi mét" là một câu trả lời tốt: nó cho biết đo từ chỗ nào và cách chỗ ấy bao xa, còn đồng hồ của bạn cho biết thời điểm. Mục này biến những câu trả lời như thế thành con số, cho chuyển động trên một đường thẳng. Hãy nghĩ đến một ô tô trên đoạn đường thẳng, một vận động viên trên đường chạy \qty{100}{m}, một quả bóng rơi thẳng xuống. Các phần của những vật này không chuyển động giống nhau: vận động viên vừa chạy vừa vung tay, quả bóng vừa rơi vừa quay. Khi vật nhỏ so với những khoảng cách mà nó đi được, điều đó không quan trọng. Vì thế ta chỉ theo dõi một điểm của vật, và mô hình coi vật như một điểm này gọi là [chất điểm]{.idx}. Vận động viên là chất điểm khi ta xét cả đường chạy, nhưng không còn là chất điểm khi ta xét từng bước chân của anh. Với những vật quay thì mô hình này không đủ, và Chương 8 sẽ xét chúng.

## Trục và gốc tọa độ {#sec:axis-and-origin}

Muốn biến câu "qua cột đèn ba mươi mét" thành một con số, ta cần ba thứ. Trước hết là một chỗ để đo từ đó. Vì vậy ta đặt một đường thẳng dọc theo chuyển động và chọn trên đó một điểm $O$, gọi là [gốc tọa độ]{.idx}. Thứ hai, ta chọn một chiều của đường thẳng làm chiều dương. Thứ ba, ta chọn đơn vị độ dài là mét. Khi đó mỗi điểm của đường thẳng ứng với một số: khoảng cách từ điểm ấy đến $O$ tính bằng mét, thêm dấu trừ nếu điểm nằm ở phía âm của $O$. Đường thẳng cùng với gốc, chiều và đơn vị như thế gọi là [trục tọa độ]{.idx}, và ta đặt tên cho nó là trục $x$. @fig:axis-and-origin vẽ một trục như vậy dọc theo một con đường.

::: figure fig:axis-and-origin {fig=m1-01-axis-and-origin width=0.75}
Một ô tô trên một con đường, với hai cách chọn gốc tọa độ. (a) Gốc ở cột đèn: ô tô ở $x = \qty{30}{m}$. (b) Gốc ở trạm xe buýt, cách cột đèn \qty{50}{m} về bên phải: cũng ô tô đó ở $x = -\qty{20}{m}$. Trong cả hai hình, trục hướng sang phải.
:::

::: definition def:position (Vị trí)
Cho một trục $x$ có gốc $O$. **Vị trí** $x$ của một chất điểm là khoảng cách có dấu từ $O$ đến chất điểm dọc theo trục: dương nếu chất điểm ở phía dương của $O$, âm nếu ở phía bên kia. Đơn vị SI của vị trí là mét (m). Vị trí tại thời điểm $t$ là $x(t)$.
:::

Ô tô trên @fig:axis-and-origin ở \qty{30}{m} trong hình (a), nhưng ở $-\qty{20}{m}$ trong hình (b). Cả hai đều đúng, vì số $x$ phụ thuộc vào cách bạn chọn trục. Ô tô vẫn thế, chỉ có cách mô tả là khác. Vì vậy không có cách chọn gốc nào sai, nhưng có cách tiện hơn: một gốc tốt làm cho các con số đơn giản. Dù chọn cách nào, bạn cũng phải nói rõ gốc ở đâu.

Trục cũng phải được gắn vào một vật nào đó. Ta lấy một vật có thể coi là đứng yên, chẳng hạn con đường hay sàn phòng, rồi gắn vào đó trục tọa độ và một đồng hồ. Vật ấy, các trục gắn với nó và đồng hồ hợp thành một **hệ quy chiếu**. Vị trí chỉ có nghĩa khi ta đã nêu rõ hệ quy chiếu. Trong phần lớn chương này, hệ quy chiếu là mặt đất, nên ta không nhắc lại mỗi lần.

## Vị trí như một danh sách mẫu đo {#sec:position-samples}

Nếu có công thức $x(t)$, bạn tìm được vị trí tại bất kì thời điểm nào. Mô hình cho ta một công thức như thế, còn phép đo thì không bao giờ. Máy quay ghi vị trí ở mỗi khung hình, cổng quang ghi thời điểm vật đi qua mỗi mốc. Vì vậy phép đo cho ta một danh sách. Mỗi dòng có một thời điểm và một vị trí, $(t_i, x_i)$, còn giữa hai dòng thì không có gì.

Dưới đây là một danh sách như vậy, lấy từ trận chung kết \qty{100}{m} của Giải vô địch thế giới năm 2009 ở Berlin. [Usain Bolt]{.idx key="Bolt, Usain"} về nhất với thời gian \qty{9.58}{s}. Một nhóm chuyên gia cơ sinh học của liên đoàn điền kinh đã đo cuộc đua bằng video và hệ thống laser. Bảng cho thời điểm Bolt đi qua mỗi mốc \qty{10}{m}, tính từ tiếng súng xuất phát [@graubner2011].

| $x$ (m) | 0 | 10 | 20 | 30 | 40 | 50 | 60 | 70 | 80 | 90 | 100 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $t$ (s) | 0 | 1,88 | 2,88 | 3,78 | 4,64 | 5,47 | 6,29 | 7,10 | 7,92 | 8,74 | 9,58 |

Theo nguồn số liệu, độ bất định của mỗi thời điểm là \qty{0.02}{s}. Lưu ý rằng Bolt không xuất phát đúng lúc súng nổ: anh phản ứng sau \qty{0.146}{s}, đo bằng các cảm biến gắn ở bàn đạp xuất phát. @fig:bolt-positions vẽ các số liệu trong bảng.

::: figure fig:bolt-positions {fig=m1-01-bolt-positions width=0.85}
Vị trí của Usain Bolt tại mỗi mốc \qty{10}{m} trong trận chung kết \qty{100}{m} ở Berlin năm 2009, theo thời gian tính từ tiếng súng [@graubner2011]. Các vạch sai số cho độ bất định \qty{0.02}{s} của mỗi thời điểm. Mũi tên đánh dấu lúc anh bắt đầu chuyển động, \qty{0.146}{s} sau tiếng súng.
:::

Hãy đọc đồ thị trước khi tính bất cứ điều gì. Lúc mới xuất phát, các điểm đi lên chậm, sau đó đi lên nhanh hơn, và từ khoảng \qty{5}{s} trở đi thì nằm gần một đường thẳng. Bảng cũng nói như vậy bằng con số: Bolt chạy \qty{10}{m} đầu tiên hết \qty{1.88}{s}, còn mỗi đoạn \qty{10}{m} sau đó hết không quá \qty{1}{s}. Vậy là anh tăng tốc, rồi chạy đều, còn nhanh đến mức nào thì @sec:velocity sẽ cho biết.

Có thể bạn muốn nối các điểm bằng một đường cong trơn, rồi đọc vị trí ở giữa chúng. Nhưng bảng chỉ cho biết Bolt ở đâu tại mười một thời điểm, nên giữa các thời điểm ấy đường cong chỉ là phỏng đoán. Ở đây phỏng đoán này là tốt, vì người chạy không thể đột ngột nhanh lên hay chậm lại.

## Độ dịch chuyển và quãng đường đi được {#sec:displacement}

Vị trí cho biết vật ở đâu, nhưng không cho biết vật đã dời đi bao xa và về phía nào. Muốn biết điều đó, ta cần độ biến thiên của vị trí. Ta kí hiệu độ biến thiên bằng $\Delta$, và luôn lấy giá trị sau trừ giá trị đầu.

::: definition def:displacement (Độ dịch chuyển)
Một chất điểm đi từ vị trí $x_1$ tại thời điểm $t_1$ đến vị trí $x_2$ tại thời điểm $t_2$. **Độ dịch chuyển** của nó trong khoảng thời gian này là $\Delta x = x_2 - x_1$. Đơn vị SI của độ dịch chuyển là mét.
:::

Dấu của $\Delta x$ cho biết chiều: dương nếu vị trí thay đổi về phía dương, âm nếu về phía ngược lại. Ta đã thấy vị trí phụ thuộc vào gốc tọa độ. Độ dịch chuyển có phụ thuộc vào gốc không? Dời gốc đi một khoảng $c$ thì mọi vị trí đều thay đổi một lượng $c$: $x_1' = x_1 - c$ và $x_2' = x_2 - c$. Khi lấy hiệu, $c$ bị khử, $x_2' - x_1' = x_2 - x_1$, nên độ dịch chuyển không phụ thuộc vào gốc. Trên @fig:axis-and-origin, một ô tô chạy đến trạm xe buýt có $\Delta x = \qty{20}{m}$ trong cả hai hình.

Độ dịch chuyển chỉ so sánh vị trí đầu với vị trí cuối, nên không cho biết dọc đường chất điểm có quay đầu hay không. [Quãng đường đi được]{.idx} $s$ thì cho biết điều đó. Đó là tổng chiều dài đường đi, không kể dấu. Vì thế $s$ không bao giờ âm, và không bao giờ nhỏ hơn độ lớn của độ dịch chuyển: $s \ge \lvert \Delta x \rvert$. Hai đại lượng bằng nhau khi chất điểm không quay đầu. @fig:displacement-vs-distance vẽ một lần đi bộ có quay đầu.

::: figure fig:displacement-vs-distance {fig=m1-01-displacement-vs-distance width=0.85}
Một lần đi rồi quay lại. Người đi bộ đi từ $x = \qty{2}{m}$ đến $x = \qty{8}{m}$, quay lại và đi về $x = \qty{5}{m}$. Độ dịch chuyển là $\Delta x = \qty{5}{m} - \qty{2}{m} = \qty{3}{m}$. Quãng đường đi được là $\qty{6}{m} + \qty{3}{m} = \qty{9}{m}$.
:::

Người đi bộ trên @fig:displacement-vs-distance có quay đầu, nên đi \qty{9}{m} mà chỉ dịch chuyển được \qty{3}{m}. Người chạy hết một vòng sân \qty{400}{m} là trường hợp rõ hơn nữa: quãng đường đi được là \qty{400}{m}, còn độ dịch chuyển bằng không.

::: example ex:pool (Độ dịch chuyển và quãng đường trong bể bơi)
Một người bơi xuất phát ở thành bể $x = 0$ của một bể bơi dài \qty{25}{m}, bơi đến thành bên kia, quay lại, và dừng ở $x = \qty{10}{m}$. Tìm độ dịch chuyển và quãng đường đi được. Sau đó đặt gốc ở thành bên kia, với chiều dương hướng về chỗ xuất phát, và tìm lại hai đại lượng đó.

Với trục thứ nhất, $x_1 = 0$ và $x_2 = \qty{10}{m}$, nên $\Delta x = \qty{10}{m} - 0 = \qty{10}{m}$. Đường đi gồm \qty{25}{m} đi và \qty{15}{m} về, nên $s = \qty{25}{m} + \qty{15}{m} = \qty{40}{m}$. Với trục thứ hai, $x_1' = \qty{25}{m}$ và $x_2' = \qty{15}{m}$, nên $\Delta x' = -\qty{10}{m}$. Độ lớn của độ dịch chuyển giữ nguyên, còn dấu của nó đổi vì chiều dương đã đổi. Quãng đường đi được vẫn là \qty{40}{m}, vì nó không phụ thuộc vào trục. Kiểm tra: $s = \qty{40}{m}$ không nhỏ hơn $\lvert \Delta x \rvert = \qty{10}{m}$.
:::

Tập hợp các điểm mà chất điểm đi qua là **quỹ đạo chuyển động** của nó. Khi chuyển động trên đường thẳng, quỹ đạo chuyển động là một đoạn của trục. Với người đi bộ trên @fig:displacement-vs-distance, đó là đoạn từ \qty{2}{m} đến \qty{8}{m}, trong đó có một phần anh đi hai lần. Quỹ đạo chuyển động cho biết chất điểm đã ở đâu, nhưng không cho biết lúc nào. Ảnh chớp trên @fig:opening-strobe (a) đánh dấu quỹ đạo ở mỗi lần chớp, nhờ đó ta biết thêm một ít về thời gian. Muốn biết đầy đủ thì phải có đồ thị $x$ theo $t$. Sang Chương 2, quỹ đạo chuyển động sẽ là những đường cong trong mặt phẳng hay trong không gian.

## Hệ quy chiếu chuyển động {#sec:frames-that-move}

Một hành khách đi về phía đầu tàu. Nhìn từ trong tàu, cô chỉ dời đi vài mét, nhưng nhìn từ mặt đất bên ngoài thì cô dời đi xa hơn nhiều. Giả sử cô đi với tốc độ \qty{1.5}{m/s}, trong khi đoàn tàu chạy trên đường ray với tốc độ \qty{20}{m/s}. Trước hết, ta gắn một trục vào sàn tàu, với hành khách ở gốc tọa độ lúc $t = 0$. Trong hệ quy chiếu này, cô ở $x' = \qty{1.5}{m}$ sau \qty{1}{s} và ở $x' = \qty{6}{m}$ sau \qty{4}{s}. Dấu phẩy trên chỉ một đại lượng đo trong hệ quy chiếu chuyển động. Bây giờ ta gắn một trục vào mặt đất, có cùng gốc lúc $t = 0$. Trong \qty{4}{s} đoàn tàu chạy được \qty{80}{m}, còn hành khách đi được \qty{6}{m} dọc theo tàu, nên $x = \qty{86}{m}$. @fig:two-frames vẽ cả hai vị trí theo thời gian.

::: figure fig:two-frames {fig=m1-01-two-frames width=0.8}
Vị trí của một hành khách đi về phía trước với tốc độ \qty{1.5}{m/s} trên một đoàn tàu chạy với tốc độ \qty{20}{m/s}, trong hai hệ quy chiếu. Trong hệ quy chiếu gắn với tàu (nét đứt), vị trí tăng \qty{1.5}{m} sau mỗi giây. Trong hệ quy chiếu gắn với mặt đất (nét liền), vị trí tăng \qty{21.5}{m} sau mỗi giây.
:::

Cách mô tả nào đúng? Cả hai, vì chúng mô tả cùng một chuyển động từ hai hệ quy chiếu. Vì vậy, khi nêu một vị trí, hãy nêu luôn hệ quy chiếu. Chương 2 cho quy tắc nối hai cách mô tả, còn Chương 13 xét những hệ quy chiếu tăng tốc hay quay.

## Đơn vị và đồng hồ {#sec:units-and-clock}

Đơn vị SI của độ dài là mét, của thời gian là giây. Nhưng một bản ghi cho ta thấy được những gì thì còn tùy vào khoảng thời gian giữa hai mẫu đo, gọi là bước thời gian. Đèn chớp trên @fig:opening-strobe có bước \qty{0.05}{s}, còn video 30 khung hình mỗi giây có bước $1/30\ \mathrm{s} \approx \qty{0.033}{s}$. Cảm biến gia tốc của điện thoại nhanh hơn: nó cho từ khoảng 100 đến 500 mẫu mỗi giây, tùy điện thoại. Bước thời gian quyết định chi tiết nhỏ nhất mà bạn thấy được. Vật rơi từ độ cao \qty{1}{m} hết khoảng \qty{0.45}{s}, nên video 30 khung hình mỗi giây chỉ ghi được khoảng 14 khung hình.

Có thể dùng đồng hồ bấm giây để đo một lần rơi như thế không? Tay bạn quá chậm. Phản ứng của bạn với một tín hiệu mất khoảng \qty{0.2}{s}, nên lúc vật bắt đầu rơi bạn bấm trễ, và lúc vật chạm sàn bạn cũng bấm trễ. Hai độ trễ không bù trừ nhau hoàn toàn, và mỗi độ trễ lại thay đổi vài phần trăm giây từ lần này sang lần khác. Với lần rơi \qty{0.45}{s}, chỉ cần lệch \qty{0.05}{s} là sai số đã hơn 10 phần trăm. Vì vậy thí nghiệm của chương này không dùng tay: tiếng động lúc thả và lúc chạm sàn sẽ bật và tắt đồng hồ của điện thoại.

::: check chk:position-and-time
1. Trên @fig:axis-and-origin, ô tô chạy về phía trước và dừng tại trạm xe buýt. Hãy cho vị trí cuối và độ dịch chuyển của nó trong mỗi hình.
2. Một người bơi bốn chiều dài của bể bơi \qty{50}{m} và dừng ở thành bể nơi cô xuất phát. Tìm độ dịch chuyển và quãng đường đi được của cô.
3. Từ bảng thời gian của Bolt, anh mất bao lâu để chạy \qty{50}{m} đầu và \qty{50}{m} sau?
4. Một video có 60 khung hình mỗi giây. Khoảng thời gian giữa hai khung hình là bao nhiêu?
:::
