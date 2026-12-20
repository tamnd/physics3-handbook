---
title: Vị trí và thời gian
source: content/M1-mechanics/01-describing-motion/01-position-and-time.md
source_hash: "a6aa2492"
translator: agent:m1ch01
reviewed_by: ""
---

Để mô tả một chuyển động, bạn cần ba thứ: vật chuyển động, một cái thước và một cái đồng hồ. Chương này bắt đầu với chuyển động trên một đường thẳng: một ô tô trên đoạn đường thẳng, một vận động viên trên đường chạy \qty{100}{m}, một quả bóng rơi thẳng xuống. Mỗi vật này đều có kích thước, và các phần của nó chuyển động theo những cách khác nhau. Vận động viên vung tay, còn quả bóng vừa rơi vừa quay. Khi kích thước của vật nhỏ so với những khoảng cách mà nó đi, ta theo dõi một điểm của vật và bỏ qua phần còn lại. Mô hình coi vật như một điểm này là [chất điểm]{.idx}. Một vận động viên là chất điểm khi xét cả đường chạy, nhưng không phải là chất điểm khi xét từng bước chạy của chính anh ta. Chương 8 xét những vật quay, khi mô hình chất điểm không còn đủ.

## Trục và gốc tọa độ {#sec:axis-and-origin}

Đặt một đường thẳng dọc theo chuyển động và chọn trên đó một điểm $O$, gọi là [gốc tọa độ]{.idx}. Chọn một chiều trên đường thẳng làm chiều dương, và chọn một đơn vị độ dài, mét. Khi đó mỗi điểm của đường thẳng ứng với một số: khoảng cách từ nó đến $O$ tính bằng mét, mang dấu trừ nếu điểm ở phía âm của $O$. Đường thẳng cùng với gốc, chiều và đơn vị của nó là một [trục tọa độ]{.idx}. Ta gọi nó là trục $x$. @fig:axis-and-origin đặt một trục như vậy dọc theo một con đường.

::: figure fig:axis-and-origin {fig=m1-01-axis-and-origin width=0.75}
Một ô tô trên một con đường, với hai cách chọn gốc tọa độ. (a) Gốc ở cột đèn: ô tô ở $x = \qty{30}{m}$. (b) Gốc ở trạm xe buýt, cách cột đèn \qty{50}{m} về bên phải: cũng ô tô đó ở $x = -\qty{20}{m}$. Trong cả hai hình, trục hướng sang phải.
:::

::: definition def:position (Vị trí)
Cho một trục $x$ có gốc $O$. **Vị trí** $x$ của một chất điểm là khoảng cách có dấu từ $O$ đến chất điểm dọc theo trục: dương nếu chất điểm ở phía dương của $O$, âm nếu ở phía bên kia. Đơn vị SI của vị trí là mét (m). Vị trí tại thời điểm $t$ là $x(t)$.
:::

Số $x$ phụ thuộc vào cách bạn chọn trục. Trên @fig:axis-and-origin, cùng một ô tô có vị trí \qty{30}{m} ở hình (a) và $-\qty{20}{m}$ ở hình (b). Không có gì ở ô tô thay đổi. Chỉ có cách mô tả thay đổi. Cách chọn gốc không đúng mà cũng không sai. Một cách chọn là tốt khi nó làm các con số đơn giản, và bạn phải nói rõ mình đã chọn gốc ở đâu.

Trục cần được gắn vào một vật nào đó. Con đường, đường chạy hay sàn phòng là một vật mà ta coi là đứng yên. Ta gắn trục và một đồng hồ vào vật đó. Vật ấy, các trục gắn với nó và đồng hồ hợp thành một **hệ quy chiếu**. Một vị trí chỉ có nghĩa trong một hệ quy chiếu đã nêu rõ. Trong phần lớn chương này, hệ quy chiếu là mặt đất, và ta không nhắc lại điều đó mỗi lần.

## Vị trí như một danh sách mẫu đo {#sec:position-samples}

Một mô hình cho vị trí dưới dạng một hàm số, một công thức $x(t)$ mà bạn tính được tại mọi thời điểm. Một phép đo cho một danh sách. Máy quay ghi vị trí ở mỗi khung hình. Cổng quang ghi thời điểm vật đi qua mỗi mốc. Điện thoại ghi số đo cảm biến ở mỗi nhịp của đồng hồ bên trong nó. Mỗi dòng của danh sách có một thời điểm và một vị trí, $(t_i, x_i)$, và giữa hai dòng không có gì.

Trận chung kết \qty{100}{m} của Giải vô địch thế giới năm 2009 ở Berlin là một chuyển động được đo rất kỹ. [Usain Bolt]{.idx key="Bolt, Usain"} thắng với thời gian \qty{9.58}{s}. Một nhóm chuyên gia cơ sinh học của liên đoàn điền kinh đo cuộc đua bằng video và hệ thống laser, và tìm thời điểm Bolt đi qua mỗi mốc \qty{10}{m}. Bảng dưới đây cho các thời điểm đó, tính từ tiếng súng xuất phát [@graubner2011].

| $x$ (m) | 0 | 10 | 20 | 30 | 40 | 50 | 60 | 70 | 80 | 90 | 100 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $t$ (s) | 0 | 1,88 | 2,88 | 3,78 | 4,64 | 5,47 | 6,29 | 7,10 | 7,92 | 8,74 | 9,58 |

Nguồn số liệu cho độ bất định \qty{0.02}{s} với mỗi thời điểm. Bolt không xuất phát đúng lúc súng nổ. Anh phản ứng sau \qty{0.146}{s}, một khoảng thời gian do các cảm biến gắn ở bàn đạp xuất phát đo được. @fig:bolt-positions vẽ bảng số liệu này.

::: figure fig:bolt-positions {fig=m1-01-bolt-positions width=0.85}
Vị trí của Usain Bolt tại mỗi mốc \qty{10}{m} trong trận chung kết \qty{100}{m} ở Berlin năm 2009, theo thời gian tính từ tiếng súng [@graubner2011]. Các vạch sai số cho độ bất định \qty{0.02}{s} của mỗi thời điểm. Mũi tên đánh dấu lúc anh bắt đầu chuyển động, \qty{0.146}{s} sau tiếng súng.
:::

Hãy đọc đồ thị trước khi tính bất cứ điều gì. Gần lúc xuất phát, các điểm đi lên chậm, sau đó đi lên nhanh hơn. Sau khoảng \qty{5}{s}, các điểm nằm gần một đường thẳng. Bolt chạy \qty{10}{m} đầu tiên trong \qty{1.88}{s}, và mỗi đoạn \qty{10}{m} sau đó trong chưa đến \qty{1}{s}. Đồ thị cho thấy một vật tăng tốc rồi chạy với nhịp đều. @sec:velocity gắn con số vào nhận xét này.

Đừng nối các điểm bằng một đường cong trơn rồi tin vào đường cong đó. Bảng chỉ cho biết Bolt ở đâu tại mười một thời điểm. Giữa các thời điểm ấy, đường cong là một phỏng đoán. Ở đây phỏng đoán là tốt, vì người chạy không thể thay đổi độ nhanh của mình một cách đột ngột, nhưng bạn phải biết rằng đó là phỏng đoán.

## Độ dịch chuyển và quãng đường đi được {#sec:displacement}

Đại lượng thứ hai của mục này là sự thay đổi vị trí. Ta viết $\Delta$ cho một độ biến thiên, và độ biến thiên luôn là giá trị sau trừ giá trị đầu.

::: definition def:displacement (Độ dịch chuyển)
Một chất điểm đi từ vị trí $x_1$ tại thời điểm $t_1$ đến vị trí $x_2$ tại thời điểm $t_2$. **Độ dịch chuyển** của nó trong khoảng thời gian này là $\Delta x = x_2 - x_1$. Đơn vị SI của độ dịch chuyển là mét.
:::

Dấu của $\Delta x$ cho biết chiều: dương nếu vị trí thay đổi về phía dương, âm nếu theo chiều ngược lại. Độ dịch chuyển không phụ thuộc vào gốc tọa độ. Dời gốc đi một khoảng $c$ thì mọi vị trí đều thay đổi một lượng $c$: $x_1' = x_1 - c$ và $x_2' = x_2 - c$. Hiệu $x_2' - x_1' = x_2 - x_1$ không đổi. Trên @fig:axis-and-origin, một ô tô chạy đến trạm xe buýt có $\Delta x = \qty{20}{m}$ trong cả hai hình.

Độ dịch chuyển chỉ biết hai đầu của khoảng thời gian. [Quãng đường đi được]{.idx} $s$ là tổng chiều dài của đường đi, tính không kể dấu. Nó không bao giờ âm, và không bao giờ nhỏ hơn độ lớn của độ dịch chuyển: $s \ge \lvert \Delta x \rvert$. Hai đại lượng bằng nhau khi chất điểm không quay đầu. @fig:displacement-vs-distance vẽ một lần đi bộ có quay đầu.

::: figure fig:displacement-vs-distance {fig=m1-01-displacement-vs-distance width=0.85}
Một lần đi rồi quay lại. Người đi bộ đi từ $x = \qty{2}{m}$ đến $x = \qty{8}{m}$, quay lại và đi về $x = \qty{5}{m}$. Độ dịch chuyển là $\Delta x = \qty{5}{m} - \qty{2}{m} = \qty{3}{m}$. Quãng đường đi được là $\qty{6}{m} + \qty{3}{m} = \qty{9}{m}$.
:::

Trên @fig:displacement-vs-distance, người đi bộ quay lại tại $x = \qty{8}{m}$. Độ dịch chuyển là \qty{3}{m}, còn quãng đường đi được là \qty{9}{m}. Một người chạy hết một vòng đường chạy \qty{400}{m} có độ dịch chuyển bằng không và quãng đường đi được là \qty{400}{m}.

::: example ex:pool (Độ dịch chuyển và quãng đường trong bể bơi)
Một người bơi xuất phát ở thành bể $x = 0$ của một bể bơi dài \qty{25}{m}, bơi đến thành bên kia, quay lại, và dừng ở $x = \qty{10}{m}$. Tìm độ dịch chuyển và quãng đường đi được. Sau đó đặt gốc ở thành bên kia, với chiều dương hướng về chỗ xuất phát, và tìm lại hai đại lượng đó.

Với trục thứ nhất, $x_1 = 0$ và $x_2 = \qty{10}{m}$, nên $\Delta x = \qty{10}{m} - 0 = \qty{10}{m}$. Đường đi gồm \qty{25}{m} đi và \qty{15}{m} về, nên $s = \qty{25}{m} + \qty{15}{m} = \qty{40}{m}$. Với trục thứ hai, $x_1' = \qty{25}{m}$ và $x_2' = \qty{15}{m}$, nên $\Delta x' = -\qty{10}{m}$. Độ lớn của độ dịch chuyển giữ nguyên, còn dấu của nó đổi vì chiều dương đã đổi. Quãng đường đi được vẫn là \qty{40}{m}, vì nó không phụ thuộc vào trục. Kiểm tra: $s = \qty{40}{m}$ không nhỏ hơn $\lvert \Delta x \rvert = \qty{10}{m}$.
:::

Tập hợp các điểm mà chất điểm đi qua là **quỹ đạo chuyển động** của nó. Trên một đường thẳng, quỹ đạo chuyển động là một đoạn của trục. Người đi bộ trên @fig:displacement-vs-distance có quỹ đạo chuyển động là đoạn từ \qty{2}{m} đến \qty{8}{m}, trong đó một phần được đi hai lần. Quỹ đạo chuyển động không chứa thời gian. Ảnh chớp sáng của @fig:opening-strobe (a) là một quỹ đạo chuyển động có đánh dấu ở mỗi lần chớp, và các dấu ấy thêm vào một ít thông tin về thời gian. Đồ thị $x$ theo $t$ thêm vào toàn bộ thông tin đó. Chương 2 xét các quỹ đạo chuyển động là đường cong trong mặt phẳng hay trong không gian.

## Hệ quy chiếu chuyển động {#sec:frames-that-move}

Hệ quy chiếu không nhất thiết phải là mặt đất. Một hành khách đi về phía đầu tàu với tốc độ \qty{1.5}{m/s}, còn đoàn tàu chạy dọc đường ray với tốc độ \qty{20}{m/s}. Gắn một trục vào sàn tàu, với hành khách ở gốc tọa độ lúc $t = 0$. Trong hệ quy chiếu này, hành khách ở $x' = \qty{1.5}{m}$ sau \qty{1}{s} và ở $x' = \qty{6}{m}$ sau \qty{4}{s}. Dấu phẩy trên chỉ một đại lượng đo trong hệ quy chiếu chuyển động. Bây giờ gắn một trục vào mặt đất, với cùng gốc lúc $t = 0$. Trong \qty{4}{s} đoàn tàu đi được \qty{80}{m}, và hành khách đi được \qty{6}{m} dọc theo tàu, nên $x = \qty{86}{m}$. @fig:two-frames vẽ cả hai vị trí theo thời gian.

::: figure fig:two-frames {fig=m1-01-two-frames width=0.8}
Vị trí của một hành khách đi về phía trước với tốc độ \qty{1.5}{m/s} trên một đoàn tàu chạy với tốc độ \qty{20}{m/s}, trong hai hệ quy chiếu. Trong hệ quy chiếu gắn với tàu (nét đứt), vị trí tăng \qty{1.5}{m} sau mỗi giây. Trong hệ quy chiếu gắn với mặt đất (nét liền), vị trí tăng \qty{21.5}{m} sau mỗi giây.
:::

Cả hai cách mô tả đều đúng. Chúng mô tả cùng một chuyển động từ hai hệ quy chiếu. Khi bạn nêu một vị trí, hãy nêu cả hệ quy chiếu của nó. Chương 2 đưa ra quy tắc nối hai cách mô tả, và Chương 13 xét các hệ quy chiếu tăng tốc hay quay.

## Đơn vị và đồng hồ {#sec:units-and-clock}

Đơn vị SI của độ dài là mét và đơn vị SI của thời gian là giây. Mỗi bản ghi chuyển động còn có một bước thời gian, là khoảng thời gian giữa hai mẫu đo. Đèn chớp trên @fig:opening-strobe có bước \qty{0.05}{s}. Một video 30 khung hình mỗi giây có bước $1/30\ \mathrm{s} \approx \qty{0.033}{s}$. Cảm biến gia tốc của điện thoại cho từ khoảng 100 đến 500 mẫu mỗi giây, tùy điện thoại. Bước thời gian quyết định chi tiết nhỏ nhất mà bản ghi có thể cho thấy. Một lần rơi từ độ cao \qty{1}{m} kéo dài khoảng \qty{0.45}{s}, nên video 30 khung hình mỗi giây chỉ ghi được khoảng 14 khung hình.

Bấm đồng hồ bằng tay là một cách đo kém với những khoảng thời gian ngắn. Phản ứng của bạn với một tín hiệu mất khoảng \qty{0.2}{s}. Bạn bấm đồng hồ chậm khi thấy vật bắt đầu rơi, và bấm dừng chậm khi nghe tiếng vật chạm sàn. Hai độ trễ không bù trừ nhau hoàn toàn, và mỗi độ trễ thay đổi vài phần trăm giây giữa các lần thử. Với một lần rơi \qty{0.45}{s}, một sai khác \qty{0.05}{s} là sai số hơn 10 phần trăm. Bài thực hành của chương này dùng âm thanh lúc thả và lúc chạm sàn để bật và tắt đồng hồ của điện thoại, không cần đến tay.

::: check chk:position-and-time
1. Trên @fig:axis-and-origin, ô tô chạy về phía trước và dừng tại trạm xe buýt. Hãy cho vị trí cuối và độ dịch chuyển của nó trong mỗi hình.
2. Một người bơi bốn chiều dài của bể bơi \qty{50}{m} và dừng ở thành bể nơi cô xuất phát. Tìm độ dịch chuyển và quãng đường đi được của cô.
3. Từ bảng thời gian của Bolt, anh mất bao lâu để chạy \qty{50}{m} đầu và \qty{50}{m} sau?
4. Một video có 60 khung hình mỗi giây. Khoảng thời gian giữa hai khung hình là bao nhiêu?
:::
