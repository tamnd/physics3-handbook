---
title: Thời gian riêng dọc theo một đường vũ trụ
source: content/R1-special-relativity/06-the-twin-paradox/01-twn-proper-time.md
source_hash: "ffd9ee35"
translator: agent
reviewed_by: ""
---

Chương 3 đã đo thời gian của một đồng hồ chuyển động với một tốc độ duy nhất: nó chỉ $\Delta t\sqrt{1 - v^2/c^2}$ trong khi các đồng hồ của hệ quy chiếu tăng thêm $\Delta t$. Chương 5 viết lại kết quả ấy bằng khoảng không thời gian. Một đồng hồ đi từ sự kiện này tới sự kiện kia với tốc độ không đổi chỉ $s/c$ (@eq:std-interval-time). Đồng hồ của người du hành không giữ một tốc độ duy nhất, vì nó quay đầu tại ngôi sao. Mục này đo thời gian của một đồng hồ trên một đường vũ trụ bất kì.

## Thời gian trên một đồng hồ chuyển động

Xét một đồng hồ chuyển động dọc trục $x$ của một hệ quy chiếu $S$, với vận tốc $v$ có thể thay đổi. Chia chuyến đi của nó thành những đoạn ngắn. Trong một khoảng thời gian ngắn $dt$ của $S$, đồng hồ đi được $dx = v\,dt$. Trên một đoạn ngắn như thế, tốc độ của nó hầu như không đổi. Theo giả thuyết đồng hồ của @sec:tdl-storage-ring, nhịp của nó chỉ phụ thuộc vào tốc độ ấy, nên trên đoạn này nó chạy chậm đi theo hệ số $\gamma$ của tốc độ ấy. Số chỉ của nó tăng thêm

$$
d\tau = \frac{dt}{\gamma} = \sqrt{1 - \frac{v^2}{c^2}}\,dt .
$$

Nhân với $c$ rồi bình phương. Vì $v\,dt = dx$, ta có

$$
c^2\,d\tau^2 = c^2\,dt^2 - v^2\,dt^2 = c^2\,dt^2 - dx^2 .
$$

Vế phải là khoảng không thời gian của @eq:std-interval giữa hai đầu của đoạn. Với một đồng hồ chuyển động cả theo $y$ và $z$, $v^2 dt^2$ bằng $dx^2 + dy^2 + dz^2$, và vế phải là toàn bộ khoảng không thời gian. Vậy mỗi đoạn cộng thêm $ds/c$ vào số chỉ của đồng hồ, và mọi hệ quy chiếu quán tính đều cho cùng một $ds$. Số chỉ của đồng hồ như nhau trong mọi hệ quy chiếu. Điều đó là tất nhiên, vì đó là một con số trên một mặt đồng hồ.

::: definition def:twn-proper-time (Thời gian riêng)
Dọc theo một đường vũ trụ, **thời gian riêng** giữa hai sự kiện nằm trên nó là thời gian mà một đồng hồ chỉ khi đi theo đường vũ trụ ấy từ sự kiện thứ nhất tới sự kiện thứ hai:

$$
\tau = \int_{t_1}^{t_2} \sqrt{1 - \frac{v^2}{c^2}}\,dt .
$$ {#eq:twn-proper-time}
:::

Ở đây $t_1$ và $t_2$ là thời điểm của hai sự kiện trong $S$, còn $v$ là tốc độ của đồng hồ trong $S$ tại mỗi thời điểm. Mọi hệ quy chiếu quán tính đều cho cùng một $\tau$, vì mỗi phần của tích phân bằng $ds/c$. Với một đường vũ trụ thẳng, $v$ không đổi, và @eq:twn-proper-time cho $\tau = \Delta t\sqrt{1 - v^2/c^2} = s/c$, đúng là thời gian của @eq:std-interval-time. Với một đường vũ trụ gãy khúc gồm những đoạn thẳng, $\tau$ là tổng của $s/c$ trên các đoạn. Với một tia sáng, $ds = 0$ trên mọi đoạn, nên thời gian riêng dọc theo nó bằng không.

## Một đồng hồ đang tăng tốc

Khi tốc độ thay đổi liên tục, tích phân làm phép cộng thay ta.

::: example ex:twn-probe (Một tàu thăm dò tăng tốc)
*Bài toán.* Một tàu thăm dò mang theo một đồng hồ. Nó xuất phát từ trạng thái đứng yên, và tốc độ của nó trong hệ quy chiếu $S$ của Trái Đất tăng đều, từ không tới $0{,}8c$ trong 5,00 năm của $S$. Lúc kết thúc, đồng hồ của nó chỉ bao nhiêu?

*Lời giải.* Tốc độ là $v = 0{,}8c\,t/T$ với $T = 5{,}00$ năm. Đặt $\beta = v/c = 0{,}8\,t/T$. Khi đó $dt = T\,d\beta/0{,}8$, và $\beta$ chạy từ 0 tới 0,8 khi $t$ chạy từ 0 tới $T$. Theo @eq:twn-proper-time,

$$
\tau = \frac{T}{0.8}\int_0^{0.8} \sqrt{1 - \beta^2}\,d\beta .
$$

Nguyên hàm của $\sqrt{1 - \beta^2}$ là $\tfrac{1}{2}\left(\beta\sqrt{1 - \beta^2} + \arcsin\beta\right)$, như phép lấy đạo hàm cho thấy. Tại $\beta = 0{,}8$ nó bằng $\tfrac{1}{2}(0{,}8 \times 0{,}6 + 0{,}92730) = 0{,}70365$, và tại không nó bằng không. Vậy $\tau = 0{,}70365 \times 5{,}00/0{,}8 = 4{,}40$ năm.

*Kiểm tra.* Chia 5 năm thành bốn đoạn, mỗi đoạn 1,25 năm. Ở giữa mỗi đoạn, $\beta$ bằng 0,1, 0,3, 0,5 và 0,7, nên đồng hồ chạy với các nhịp 0,995, 0,954, 0,866 và 0,714. Tổng là $1{,}25 \times (0{,}995 + 0{,}954 + 0{,}866 + 0{,}714) = 4{,}41$ năm, gần với tích phân. Đáp số nằm giữa 5 năm, của một đồng hồ đứng yên, và $5 \times 0{,}6 = 3$ năm, của một đồng hồ chuyển động với tốc độ $0{,}8c$ suốt thời gian.
:::

Nhịp $d\tau/dt = \sqrt{1 - v^2/c^2}$ giảm từ 1 xuống 0,6 trong 5 năm, và thời gian riêng là diện tích bên dưới nó (@fig:twn-proper-area).

::: figure fig:twn-proper-area {fig=r1-06-proper-area width=0.8}
Nhịp $d\tau/dt$ của đồng hồ trên tàu thăm dò của @ex:twn-probe theo thời gian $t$ của Trái Đất. Tốc độ tăng đều từ không tới $0{,}8c$ trong 5 năm, và nhịp của đồng hồ giảm từ 1 xuống 0,6. Diện tích tô màu dưới đường cong là thời gian riêng, 4,40 năm. Bốn bậc đứt nét là các nhịp ở giữa mỗi phần tư, và diện tích của chúng là 4,41 năm.
:::

## Đường thẳng mất nhiều thời gian nhất

Trong mọi đường vũ trụ nối hai sự kiện, đường nào có thời gian riêng lớn nhất? Trong hình học phẳng, đường thẳng là đường ngắn nhất nối hai điểm. Dấu trong khoảng không thời gian đảo ngược điều này.

::: derivation der:twn-longest (Đường vũ trụ thẳng có thời gian riêng dài nhất)
Gọi $A$ và $B$ là hai sự kiện của một cặp thuộc kiểu thời gian, để một đồng hồ có thể đi từ sự kiện này tới sự kiện kia. Theo @sec:std-interval, có một hệ quy chiếu quán tính trong đó cả hai xảy ra tại cùng một chỗ. Hãy dùng hệ quy chiếu ấy, và gọi $\Delta t$ là thời gian giữa $A$ và $B$ trong hệ ấy.

Đường vũ trụ thẳng từ $A$ tới $B$ nằm yên tại chỗ ấy. Đồng hồ của nó đứng yên, nên $v = 0$ suốt thời gian, và @eq:twn-proper-time cho $\tau = \Delta t$.

Mọi đường vũ trụ khác từ $A$ tới $B$ đều rời chỗ ấy rồi quay lại. Nó chuyển động trong một phần thời gian, và trong phần ấy $\sqrt{1 - v^2/c^2} < 1$. Ở những lúc khác, hàm dưới dấu tích phân nhiều nhất bằng 1. Vậy

$$
\tau = \int \sqrt{1 - \frac{v^2}{c^2}}\,dt < \int dt = \Delta t .
$$

Thời gian riêng của mỗi đường vũ trụ như nhau trong mọi hệ quy chiếu. Vậy trong mọi hệ quy chiếu, đường vũ trụ thẳng từ $A$ tới $B$ có thời gian riêng dài nhất.
:::

Một đường vũ trụ chạy sát các tia sáng có rất ít thời gian riêng. Hãy đi ra với tốc độ $0{,}99c$ trong 5 năm của Trái Đất, tới 4,95 năm ánh sáng, rồi quay về với tốc độ $0{,}99c$. Đồng hồ chỉ $10\sqrt{1 - 0{,}99^2} = 10 \times 0{,}141 = 1{,}41$ năm. Trên giấy, đường vũ trụ này dài nhất trong ba đường của @fig:twn-length. Mỗi chặng của nó dài $\sqrt{5^2 + 4{,}95^2} = 7{,}04$ năm trên giấy, cả hai chặng là 14,1, so với 10 của đường thẳng. Độ dài trên giấy tăng theo một chiều, còn thời gian riêng tăng theo chiều ngược lại.

::: figure fig:twn-length {fig=r1-06-length width=0.7}
Ba đường vũ trụ đi từ lúc khởi hành tại gốc tới lúc gặp lại ở 10 năm, trên giản đồ của Trái Đất tính bằng năm và năm ánh sáng. Đường thẳng có thời gian riêng 10 năm. Đường quay đầu tại 4 năm ánh sáng, với tốc độ $0{,}8c$, có 6 năm. Đường quay đầu tại 4,95 năm ánh sáng, với tốc độ $0{,}99c$, có 1,41 năm. Một đường càng dài trên giấy thì đồng hồ của nó chỉ càng ít thời gian.
:::

::: check chk:twn-proper-time
1. Một đồng hồ chuyển động với tốc độ $0{,}6c$ trong 5 năm theo các đồng hồ của $S$, rồi đứng yên trong 5 năm. Nó chỉ bao nhiêu?
2. Một đường vũ trụ đi từ $(x, ct) = (0, 0)$ tới $(3, 5)$ rồi tới $(0, 10)$, tính bằng năm ánh sáng và năm. Tìm thời gian riêng của nó, và so sánh với đường thẳng từ $(0, 0)$ tới $(0, 10)$.
3. Sau 5 năm của @ex:twn-probe, tàu thăm dò giảm tốc đều với cùng một mức và dừng lại sau 5 năm nữa. Tổng cộng, đồng hồ của nó chỉ bao nhiêu?
4. Thời gian riêng dọc theo một tia sáng bằng bao nhiêu?
:::
