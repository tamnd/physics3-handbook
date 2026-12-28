---
title: Sự giãn, sự co và sự đồng thời trên cùng một giản đồ
source: content/R1-special-relativity/05-spacetime-diagrams/03-std-reading.md
source_hash: "44b457c8"
translator: agent
reviewed_by: ""
---

Chương 3 đã tìm ra rằng mỗi hệ trong hai hệ quy chiếu đều thấy đồng hồ của hệ kia chạy chậm. Điều đó nghe như một mâu thuẫn, và @sec:tdl-time-dilation đã giải quyết nó bằng lời: hai hệ quy chiếu so sánh những cặp sự kiện khác nhau. Giản đồ không thời gian cho ta thấy các cặp ấy. Với các trục và các hypebol của @sec:std-moving-axes, ba hiệu ứng của Chương 2 và Chương 3 trở thành những câu hỏi về chỗ các đường cắt nhau. Mục này đọc chúng trên giản đồ, bắt đầu từ con tàu của @fig:std-opening.

## Các đường cùng thời điểm

Các sự kiện xảy ra cùng một thời điểm trong $S$ nằm trên một đường nằm ngang. Các sự kiện xảy ra cùng một thời điểm trong $S'$ nằm trên một đường $ct - \beta x = \text{hằng số}$, song song với trục $x'$. Hai sự kiện trên cùng một đường nằm ngang, tại hai vị trí khác nhau, nằm trên hai đường khác nhau của $S'$. Dọc theo một đường nằm ngang, $ct' = \gamma(ct - \beta x)$ giảm khi $x$ tăng. Vậy trong hai sự kiện xảy ra cùng lúc trong $S$, sự kiện nằm xa hơn theo chiều chuyển động của $S'$ sẽ xảy ra trước trong $S'$. Đó là tính tương đối của sự đồng thời ở @sec:pst-simultaneity, và độ trễ của các đồng hồ chuyển động là một trường hợp của nó.

::: example ex:std-star (Con tàu và ngôi sao)
*Bài toán.* Một con tàu rời Trái Đất với tốc độ $0{,}8c$ tại sự kiện $O$, gốc thời gian của các đồng hồ của Trái Đất và của tàu. Một ngôi sao đứng yên cách Trái Đất 5 năm ánh sáng, ở phía trước tàu, nổ tung tại sự kiện $E$, 3 năm sau $O$ theo các đồng hồ của Trái Đất. (a) Tìm thời điểm và vị trí của $E$ trong hệ quy chiếu của tàu. (b) Tìm hệ quy chiếu trong đó $O$ và $E$ xảy ra cùng lúc. (c) Trong những hệ quy chiếu nào thì $E$ xảy ra trước $O$?

*Lời giải.* (a) Dùng năm và năm ánh sáng. Ở $0{,}8c$, $\gamma = 5/3$. Sự kiện $E$ có $x = 5$ và $ct = 3$, nên theo @eq:lrt-boost

$$
ct' = \tfrac{5}{3}\,(3 - 0.8 \times 5) = -\tfrac{5}{3} , \qquad x' = \tfrac{5}{3}\,(5 - 0.8 \times 3) = \tfrac{13}{3} .
$$

Đối với phi hành đoàn, ngôi sao nổ 1,67 năm trước lúc khởi hành, ở cách xa 4,33 năm ánh sáng. Trên giản đồ, trục $x'$ của tàu, $ct = 0{,}8x$, đi qua $x = 5$ tại $ct = 4$, phía trên $E$. Vậy $E$ nằm dưới đường thời điểm không của tàu (@fig:std-star).

(b) Hai sự kiện xảy ra cùng lúc trong hệ quy chiếu có trục $x'$ đi qua cả $O$ lẫn $E$. Theo @eq:std-axes, trục $x'$ là $ct = \beta x$, nên $\beta = 3/5 = 0{,}6$. Hệ quy chiếu ấy chuyển động từ Trái Đất về phía ngôi sao với tốc độ $0{,}6c$.

(c) Trục $x'$ nâng lên khi $\beta$ tăng. Với $\beta$ lớn hơn 0,6, nó đi phía trên $E$, và $E$ xảy ra trước $O$. Với $\beta$ nhỏ hơn 0,6, và với mọi hệ quy chiếu chuyển động ra xa ngôi sao, $E$ xảy ra sau $O$.

*Kiểm tra.* Các hệ quy chiếu phải cùng công nhận $c^2t^2 - x^2$. Trong hệ quy chiếu của Trái Đất, đại lượng này bằng $3^2 - 5^2 = -16$. Trong hệ quy chiếu của tàu, nó bằng $(25 - 169)/9 = -16$. Trong hệ quy chiếu chuyển động với tốc độ $0{,}6c$, $ct' = 1{,}25\,(3 - 0{,}6 \times 5) = 0$ và $x' = 1{,}25\,(5 - 0{,}6 \times 3) = 4$, và ta lại có $0 - 4^2 = -16$.
:::

::: figure fig:std-star {fig=r1-05-star width=1}
Con tàu và ngôi sao của @ex:std-star trên giản đồ của Trái Đất, tính bằng năm và năm ánh sáng. Đường vũ trụ của tàu rời $O$ với tốc độ $0{,}8c$. Vụ nổ $E$ tại $x = 5$, $ct = 3$ nằm phía trên trục $x$, nên đối với Trái Đất nó xảy ra sau sự kiện khởi hành $O$. Nó nằm phía dưới trục $x'$ của tàu, trục đi lên với hệ số góc $0{,}8$ và đi qua $x = 5$ tại $ct = 4$, chỗ chấm rỗng, nên đối với tàu nó xảy ra trước. Đường đứt nét qua $O$ và $E$ là trục $x'$ của một hệ quy chiếu chuyển động với tốc độ $0{,}6c$, trong đó hai sự kiện xảy ra cùng lúc. Tia sáng từ $O$ tới ngôi sao lúc 5 năm, chỗ chấm xám, sau vụ nổ.
:::

Vậy thứ tự của $O$ và $E$ phụ thuộc vào hệ quy chiếu. Điều đó có vẻ đe dọa quan hệ nhân quả. Nhưng chuyến khởi hành không thể là nguyên nhân của vụ nổ. Một tín hiệu phát từ $O$ với tốc độ ánh sáng tới ngôi sao tại $ct = 5$, hai năm sau $E$, và tia sáng trong @fig:std-star đi phía trên $E$. Mục thứ năm của chương chỉ ra rằng thứ tự chỉ thay đổi với những cặp sự kiện như thế, những cặp mà không tín hiệu nào nối được.

## Sự giãn thời gian

Cho đồng hồ A đứng yên tại gốc của $S$, và đồng hồ B tại gốc của một hệ quy chiếu $S'$ chuyển động với tốc độ $0{,}6c$. Chúng đi ngang qua nhau tại sự kiện $O$, nơi cả hai cùng chỉ số không. Dùng năm và năm ánh sáng, và lấy hypebol $c^2t^2 - x^2 = 1$ đi qua năm đầu tiên của mọi đồng hồ đi qua $O$ (@fig:std-dilation).

Trong hệ quy chiếu $S$ (khung a), A chỉ 1 năm tại sự kiện $Q$, ở $x = 0$, $ct = 1$. Các sự kiện ở thời điểm ấy của $S$ nằm trên đường nằm ngang $ct = 1$, đường tiếp xúc với hypebol tại $Q$. Đường này cắt đường vũ trụ của B tại $x = 0{,}6$. Ở đó B chỉ $ct' = 1{,}25\,(1 - 0{,}6 \times 0{,}6) = 0{,}8$ năm. Vậy trong $S$, B chỉ 0,8 năm khi A chỉ 1 năm: đồng hồ chuyển động B chạy chậm theo hệ số $\gamma = 1{,}25$. Năm đầu tiên của B, tại sự kiện $P$ nơi đường vũ trụ của nó gặp hypebol, nằm phía trên đường ấy.

Trong hệ quy chiếu $S'$ (khung b), B chỉ 1 năm tại $P$, ở $x = 0{,}75$, $ct = 1{,}25$. Các sự kiện ở thời điểm ấy của $S'$ nằm trên đường qua $P$ song song với trục $x'$. Theo @der:std-tangent, đường đó tiếp xúc với hypebol tại $P$. Đó là đường $ct - 0{,}6x = 1{,}25 - 0{,}45 = 0{,}8$, và nó cắt đường vũ trụ của A tại $ct = 0{,}8$. Vậy trong $S'$, A chỉ 0,8 năm khi B chỉ 1 năm: đồng hồ chuyển động A chạy chậm theo đúng hệ số ấy.

Cả hai phát biểu đều đúng, và chúng không xung đột. Hệ quy chiếu $S$ ghép số chỉ 1 của A với sự kiện của B trên đường nằm ngang. Hệ quy chiếu $S'$ ghép số chỉ 1 của B với sự kiện của A trên đường nghiêng của chính nó. Hai hệ quy chiếu hỏi về những cặp sự kiện khác nhau, vì các đường cùng thời điểm của chúng khác nhau. Hãy vẽ khung (b) trên giản đồ của $S'$, với các trục của $S'$ đặt thẳng, thì nó trở thành khung (a) với tên A và B đổi chỗ cho nhau.

::: figure fig:std-dilation {fig=r1-05-dilation width=1}
Sự giãn thời gian theo cả hai chiều, với đồng hồ A đứng yên trong $S$ và đồng hồ B đứng yên trong một hệ quy chiếu $S'$ chuyển động với tốc độ $0{,}6c$, tính bằng năm và năm ánh sáng. Hypebol đi qua năm đầu tiên của mỗi đồng hồ, $Q$ của A và $P$ của B. (a) Đường cùng thời điểm của $S$ qua $Q$ nằm ngang. Nó cắt đường vũ trụ của B tại chỗ B chỉ 0,8 năm. (b) Đường cùng thời điểm của $S'$ qua $P$ tiếp xúc với hypebol tại đó. Nó cắt đường vũ trụ của A tại chỗ A chỉ 0,8 năm.
:::

## Sự co độ dài

Cho một thanh dài một năm ánh sáng đứng yên trong $S'$, từ $x' = 0$ tới $x' = 1$ (@fig:std-contraction a). Đầu sau của thanh có trục $ct'$ làm đường vũ trụ. Đầu trước có đường vũ trụ là đường song song đi qua năm ánh sáng đầu tiên của trục $x'$, tức sự kiện $R$ tại $x = 1{,}25$, $ct = 0{,}75$ trên hypebol $x^2 - c^2t^2 = 1$. Hai đường vũ trụ giới hạn một dải, đó là lịch sử của thanh. Để đo thanh, $S$ đánh dấu hai đầu tại cùng một thời điểm của nó, dọc theo trục $x$. Đường của đầu trước là $x - 0{,}6\,ct = 1{,}25 - 0{,}45 = 0{,}8$, nên nó cắt trục $x$ tại $x = 0{,}8$. Trong $S$, thanh dài 0,8 năm ánh sáng, ngắn đi theo hệ số $\gamma = 1{,}25$.

Bây giờ cho một thanh dài một năm ánh sáng đứng yên trong $S$, từ $x = 0$ tới $x = 1$ (khung b). Các đường vũ trụ của nó thẳng đứng, và đường $x = 1$ tiếp xúc với hypebol $x^2 - c^2t^2 = 1$ tại năm ánh sáng đầu tiên của nó. Để đo thanh, $S'$ đánh dấu hai đầu tại cùng một thời điểm của nó, dọc theo trục $x'$, $ct = 0{,}6x$. Đầu trước cắt trục ấy tại $x = 1$, $ct = 0{,}6$, nơi $x' = 1{,}25\,(1 - 0{,}6 \times 0{,}6) = 0{,}8$. Trong $S'$, thanh này dài 0,8 năm ánh sáng. Giao điểm nằm bên trong hypebol, chưa tới năm ánh sáng đầu tiên của $x'$. Mỗi hệ quy chiếu đều thấy thanh của hệ kia ngắn đi, vì cùng một lí do như với các đồng hồ.

Khung (a) cũng cho thấy độ trễ. Đặt một đồng hồ ở mỗi đầu của thanh của $S'$, chỉnh cho cùng giờ theo quy tắc của Einstein trong $S'$. Khi đồng hồ ở đầu sau chỉ số không tại $O$, hệ quy chiếu $S$ đọc đồng hồ ở đầu trước vào cùng thời điểm, tại sự kiện $x = 0{,}8$ trên trục $x$. Ở đó đồng hồ đầu trước chỉ $ct' = 1{,}25\,(0 - 0{,}6 \times 0{,}8) = -0{,}6$ năm. Đồng hồ đầu trước trễ hơn đồng hồ đầu sau $L_0 v/c^2 = 0{,}6$ năm, đúng như @eq:pst-lag phát biểu.

::: figure fig:std-contraction {fig=r1-05-contraction width=1}
Sự co độ dài theo cả hai chiều ở $0{,}6c$, tính bằng năm ánh sáng. (a) Một thanh dài một năm ánh sáng đứng yên trong $S'$ quét nên dải tô màu giữa hai đường vũ trụ của nó, song song với trục $ct'$. Đầu trước của thanh đi qua $R$, năm ánh sáng đầu tiên của trục $x'$. Dọc theo trục $x$, dải rộng 0,8 năm ánh sáng. (b) Một thanh dài một năm ánh sáng đứng yên trong $S$ quét nên một dải thẳng đứng. Dọc theo trục $x'$, dải chỉ dài tới 0,8 năm ánh sáng của $S'$, bên trong hypebol.
:::

::: check chk:std-reading
1. Hai sự kiện có $ct = \qty{2}{m}$, một ở $x = 0$ và một ở $x = \qty{3}{m}$. Tìm hiệu thời điểm $ct'$ của chúng trong một hệ quy chiếu chuyển động với tốc độ $0{,}5c$. Trong hệ ấy, sự kiện nào xảy ra trước?
2. Đồng hồ B chuyển động với tốc độ $0{,}8c$ ngang qua đồng hồ A, và cả hai cùng chỉ số không khi đi ngang qua nhau. Trong hệ quy chiếu của A, B chỉ bao nhiêu khi A chỉ 1 năm? Trong hệ quy chiếu của B, A chỉ bao nhiêu khi B chỉ 1 năm?
3. Một thanh dài một năm ánh sáng đứng yên trong một hệ quy chiếu chuyển động với tốc độ $0{,}8c$. Trong $S$, thanh dài bao nhiêu? Tìm sự kiện trên giản đồ của $S$ tại đó đầu trước của thanh cắt trục $x$.
4. Trong @ex:std-star, tìm thời điểm của $E$ trong một hệ quy chiếu chuyển động từ Trái Đất về phía ngôi sao với tốc độ $0{,}5c$.
:::
