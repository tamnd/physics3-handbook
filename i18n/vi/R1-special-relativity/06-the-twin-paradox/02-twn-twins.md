---
title: Chuyến đi và các con số của nó
source: content/R1-special-relativity/06-the-twin-paradox/02-twn-twins.md
source_hash: "2bd8bc07"
translator: agent
reviewed_by: ""
---

Khi đã có thời gian riêng, tuổi của hai người trong cặp song sinh là hai tích phân dọc theo hai đường vũ trụ. Mục này tính chúng trong hệ quy chiếu của Trái Đất, nơi các con số đơn giản nhất. Sau đó mục kiểm tra lại chúng trong hệ quy chiếu của người du hành trên một chặng, và hỏi xem riêng lúc quay đầu đóng góp bao nhiêu.

## Hai đường vũ trụ

Dùng hệ quy chiếu $S$ của Trái Đất, với đơn vị năm và năm ánh sáng. Coi ngôi sao đứng yên trong $S$, cách 4 năm ánh sáng, và bỏ qua chuyển động của Trái Đất quanh Mặt Trời. Người du hành khởi hành tại sự kiện $(x, ct) = (0, 0)$, khi cả hai đồng hồ đều chỉ không. Người ở nhà nằm yên tại $x = 0$. Đường vũ trụ của người ấy là đường thẳng từ $(0, 0)$ tới điểm gặp lại $(0, 10)$, và thời gian riêng của nó là 10 năm.

Người du hành chuyển động với tốc độ $0{,}8c$ và tới ngôi sao tại sự kiện $(4, 5)$. Coi việc quay đầu là tức thời, tức là vận tốc đổi ngay từ $+0{,}8c$ sang $-0{,}8c$ tại đó. Sau đó người du hành về tới Trái Đất tại $(0, 10)$. Mỗi chặng là một đường thẳng, với $c\,\Delta t = 5$ và $|\Delta x| = 4$. Theo @eq:std-interval-time, mỗi chặng có thời gian riêng $\sqrt{5^2 - 4^2} = 3$ năm, nên theo đồng hồ của người du hành chuyến đi mất 6 năm. Một năm của người du hành là bước $(4/3, 5/3)$ trên giấy (@fig:twn-trip).

::: example ex:twn-ages (Tuổi lúc gặp lại)
*Bài toán.* Lúc khởi hành, cặp song sinh 20 tuổi. (a) Lúc gặp lại, mỗi người bao nhiêu tuổi? (b) Kiểm tra thời gian của chặng đi trong hệ quy chiếu của người du hành trên chặng ấy.

*Lời giải.* (a) Người ở nhà già thêm 10 năm và 30 tuổi. Người du hành già thêm 6 năm và 26 tuổi.

(b) Trên chặng đi, người du hành đứng yên trong một hệ quy chiếu $S'$ chuyển động với tốc độ $0{,}8c$. Trong $S'$, Trái Đất và ngôi sao chuyển động với tốc độ $0{,}8c$ theo chiều $-x$. Khoảng cách giữa chúng là một độ dài đứng yên trong $S$, nên trong $S'$ nó co lại $\gamma = 5/3$ lần, còn $4 \times 0{,}6 = 2{,}4$ năm ánh sáng. Ngôi sao tiến về phía người du hành với tốc độ $0{,}8c$, và mất $2{,}4/0{,}8 = 3$ năm của $S'$ để tới nơi. Đó chính là 3 năm tìm được ở (a).

*Kiểm tra.* Trên đường về cũng vậy, trong hệ quy chiếu của chặng về, nên người du hành già thêm $3 + 3 = 6$ năm. Trong $S$, đồng hồ của người du hành chuyển động với tốc độ $0{,}8c$ suốt thời gian, và $10 \times 0{,}6 = 6$.
:::

::: figure fig:twn-trip {fig=r1-06-trip width=0.7 interactive=twn-trip}
Chuyến đi trên giản đồ của Trái Đất, tính bằng năm và năm ánh sáng. Người du hành bay với tốc độ $0{,}8c$ tới ngôi sao cách 4 năm ánh sáng rồi quay về. Các dấu trên đường vũ trụ của người ở nhà chỉ các năm của người ấy, và các dấu trên đường vũ trụ gãy khúc của người du hành chỉ các năm của người du hành. Người ở nhà đếm được 10 năm, còn người du hành 6 năm.
:::

## Tốc độ của chuyến đi

Với một ngôi sao ở khoảng cách $D$ và một chuyến đi với tốc độ $v$ cả hai chiều, các đồng hồ của Trái Đất cho $2D/v$. Người du hành chuyển động với tốc độ $v$ suốt thời gian, nên

$$
t_{\text{nhà}} = \frac{2D}{v} , \qquad \tau = \frac{2D}{v}\sqrt{1 - \frac{v^2}{c^2}} .
$$ {#eq:twn-trip}

Với ngôi sao cách 4 năm ánh sáng, ở tốc độ $0{,}6c$ người ở nhà chờ 13,33 năm, còn người du hành già thêm 10,67 năm. Ở $0{,}9c$, họ già thêm 8,89 và 3,87 năm. Ở $0{,}99c$, họ già thêm 8,08 và 1,14 năm (@fig:twn-ages). Chuyến đi càng nhanh thì thời gian chờ ở nhà càng ngắn, nhưng không bao giờ ngắn hơn 8 năm mà ánh sáng cần để đi và về. Tuổi của người du hành giảm dần về không.

::: figure fig:twn-ages {fig=r1-06-ages width=0.8}
Số năm mà mỗi người trong cặp song sinh già thêm trong một chuyến đi tới ngôi sao cách 4 năm ánh sáng rồi về, theo tốc độ của chuyến đi tính theo $c$. Đường cong trên là thời gian ở nhà, $2D/v$, giảm dần về 8 năm của một tia sáng. Đường cong dưới là thời gian của người du hành, giảm dần về không. Các chấm đánh dấu các chuyến đi ở $0{,}6c$, $0{,}8c$, $0{,}9c$ và $0{,}99c$.
:::

## Lúc quay đầu đóng góp gì

Một con tàu thật không thể quay đầu tức thời. Giả sử nó giảm tốc từ $0{,}8c$ tới đứng yên tại ngôi sao trong vài ngày, rồi tăng tốc trở lại trong vài ngày. Theo kết quả của @ex:twn-probe, mỗi giai đoạn này cộng thêm một thời gian riêng ít hơn một chút so với thời gian nó cộng thêm ở nhà. Phần chênh lệch tăng theo độ dài của lúc quay đầu, và giảm về không khi lúc quay đầu ngắn. 4 năm chênh lệch giữa hai người đến từ 10 năm bay đều, khi người du hành chuyển động với tốc độ $0{,}8c$. Chúng không đến từ lúc quay đầu.

Một dạng khác của chuyến đi, với ba đồng hồ, cho thấy điều này theo một cách khác. Một con tàu đi ra lướt qua Trái Đất với tốc độ $0{,}8c$, đồng hồ của nó được đặt về không, và nó không bao giờ dừng. Tại ngôi sao, nó gặp một con tàu đi về đang chuyển động với tốc độ $0{,}8c$ về phía Trái Đất. Khi hai tàu lướt qua nhau, tàu đi về chỉnh đồng hồ của mình theo số chỉ của đồng hồ tàu đi ra, 3 năm. Đồng hồ của tàu đi về tới Trái Đất với số chỉ 6 năm, trong khi đồng hồ ở nhà chỉ 10. Không đồng hồ nào trong dạng này tăng tốc, giảm tốc hay quay đầu. Thế nhưng các số chỉ vẫn đúng là của cặp song sinh. Điều quan trọng là hình dạng của đường đi, hai đoạn thẳng với một chỗ gãy ở giữa, chứ không phải những gì đồng hồ cảm nhận tại chỗ gãy.

::: check chk:twn-twins
1. Một người bay với tốc độ $0{,}6c$ tới một ngôi sao cách 3 năm ánh sáng rồi quay về. Tìm thời gian ở nhà và thời gian của người du hành.
2. Trong hệ quy chiếu của người du hành trên chặng đi của câu 1, lúc khởi hành ngôi sao ở cách bao xa, và nó mất bao lâu để tới nơi?
3. Trong dạng với ba đồng hồ, ngôi sao cách 6 năm ánh sáng và các tàu chuyển động với tốc độ $0{,}6c$. Đồng hồ của tàu đi về chỉ bao nhiêu khi tới Trái Đất?
4. Vì sao không chuyến đi nào tới ngôi sao của @fig:twn-trip rồi về có thể mất ít hơn 8 năm theo các đồng hồ của Trái Đất?
:::
