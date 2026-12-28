---
title: Đường vũ trụ và ánh sáng
source: content/R1-special-relativity/05-spacetime-diagrams/01-std-world-lines.md
source_hash: "b67c1546"
translator: agent
reviewed_by: ""
---

Các chương từ 2 tới 4 đã gán cho mỗi sự kiện bốn con số: vị trí $x$, $y$, $z$ và thời điểm $t$. Bảng giờ tàu cũng làm như vậy với các chuyến tàu, và người kĩ sư đường sắt thường vẽ nó thành một đồ thị, với các nhà ga xếp dọc một cạnh và các giờ xếp dọc cạnh kia. Khi đó mỗi chuyến tàu là một đường, và độ dốc của đường cho biết tốc độ của tàu. Mục này vẽ các sự kiện và các vật theo cùng cách ấy, chỉ đổi một đơn vị để ánh sáng trở nên đơn giản.

## Sự kiện là những điểm

Hãy lấy một phương của không gian, trục $x$ của một hệ quy chiếu $S$, và bỏ qua $y$ và $z$. Vẽ $x$ theo chiều ngang của tờ giấy và thời gian theo chiều đứng. Đo thời gian bằng quãng đường ánh sáng đi được trong khoảng thời gian ấy, tức là $ct$, như trong @sec:lrt-matrix, nên cả hai trục đều tính bằng mét. Một mét theo chiều đứng là thời gian ánh sáng cần để đi một mét, tức \qty{3.34}{ns}. Với một con tàu bay giữa các vì sao, đơn vị là năm và năm ánh sáng, quãng đường ánh sáng đi được trong một năm.

Một hình vẽ như thế là một **giản đồ không thời gian** của hệ quy chiếu $S$. Mỗi điểm trên đó là một sự kiện, tức một vị trí tại một thời điểm. Một lần lóe sáng của ngọn đèn là một điểm. Một tiếng tích tắc của đồng hồ, hay cuộc gặp nhau của hai đoàn tàu, cũng vậy. Gốc tọa độ là sự kiện $x = 0$, $ct = 0$. Một đường nằm ngang chứa các sự kiện xảy ra cùng một thời điểm trong $S$, còn một đường thẳng đứng chứa các sự kiện xảy ra tại cùng một vị trí.

## Đường vũ trụ

Một vật không phải là một điểm trên giản đồ. Nó tồn tại ở mọi thời điểm, nên nó có mặt tại cả một đường sự kiện, mỗi thời điểm một sự kiện. Đường ấy là đường vũ trụ của vật.

::: definition def:std-world-line (Đường vũ trụ)
**Đường vũ trụ** của một vật là đường trên giản đồ không thời gian chứa mọi sự kiện mà vật có mặt.
:::

Một đồng hồ đứng yên trong $S$ tại $x = \qty{2}{m}$ có đường vũ trụ thẳng đứng, $x = \qty{2}{m}$ với mọi $ct$ (@fig:std-world-lines). Mỗi tiếng tích tắc của nó là một sự kiện trên đường ấy. Một vật đi từ gốc với tốc độ không đổi $v$ có $x = vt$. Ta viết lại thành $x = \beta\,ct$ với $\beta = v/c$. Đó là một đường thẳng qua gốc. Cứ mỗi mét theo chiều đứng, vật đi được $\beta$ mét theo chiều ngang, nên đường này nghiêng khỏi phương thẳng đứng một góc $\theta$ với

$$
\tan\theta = \beta = \frac{v}{c} .
$$ {#eq:std-tilt}

Vật càng nhanh thì càng nghiêng nhiều. Một vật chuyển động về phía $-x$ nghiêng về phía bên kia. Đường vũ trụ của một chiếc ô tô chạy \qty{30}{m/s} nghiêng một góc $30/(2{,}998 \times 10^8) = 1{,}0 \times 10^{-7}$ radian. Trên một giản đồ tính bằng mét, chiếc xe đi hết \qty{30}{m} đường trong khi đường vũ trụ của nó lên cao \qty{3.0e8}{m}, nên trông nó hoàn toàn thẳng đứng. Các giản đồ của thuyết tương đối chỉ vẽ những vật chuyển động với tốc độ bằng một phần đáng kể của $c$.

## Ánh sáng đi theo góc 45 độ

Ánh sáng có $\beta = 1$, nên đường vũ trụ của nó nghiêng $45^\circ$. Một lần lóe sáng tại gốc phát ánh sáng theo đường $x = ct$ sang phải và theo đường $x = -ct$ sang trái. Hai tia tạo thành một chữ V mở lên trên từ lần lóe sáng. Theo tiên đề thứ hai, ánh sáng có tốc độ $c$ trong mọi hệ quy chiếu, nên các đường này như nhau đối với mọi người quan sát, đúng như @sec:lrt-matrix đã tìm ra bằng ma trận.

Không vật nào nhanh hơn ánh sáng. Chương 4 đã chứng tỏ rằng hai tốc độ nhỏ hơn $c$ cộng lại cho một tốc độ nhỏ hơn $c$, nên dù bao nhiêu phép chuyển hệ cũng không đưa một vật tới $c$. Trên giản đồ, đường vũ trụ của mọi vật đều dốc hơn $45^\circ$. Một vật tăng tốc có đường vũ trụ cong, càng nhanh thì càng nghiêng. Tại mỗi sự kiện, phương của đường cho biết tốc độ của vật lúc ấy, và phương ấy không bao giờ nghiêng từ $45^\circ$ trở lên. Tên lửa của @sec:lrt-rapidity, với gia tốc không đổi trong hệ quy chiếu của chính nó, là một ví dụ. Đường vũ trụ của nó trong @fig:lrt-rocket uốn về phía một tia sáng mà không bao giờ chạm tới.

::: figure fig:std-world-lines {fig=r1-05-world-lines width=1}
Các đường vũ trụ trên giản đồ không thời gian của một hệ quy chiếu $S$, với $x$ và $ct$ tính bằng mét. Một đồng hồ đứng yên tại $x = \qty{2}{m}$ có đường vũ trụ thẳng đứng. Một vật đi từ gốc với tốc độ $0{,}5c$ nghiêng $26{,}6^\circ$, và một vật đi sang trái với tốc độ $0{,}3c$ nghiêng về phía bên kia. Một vật bắt đầu đứng yên tại $x = \qty{-3}{m}$ rồi tăng tốc có đường vũ trụ cong. Các tia sáng đứt nét từ gốc nghiêng $45^\circ$. Mọi đường vũ trụ đều dốc hơn chúng.
:::

## Tín hiệu đuổi theo con tàu

Giản đồ biến một câu hỏi về tín hiệu thành một câu hỏi về các đường cắt nhau. Ví dụ sau đây cho thấy cách làm.

::: example ex:std-chase (Tín hiệu đuổi theo con tàu)
*Bài toán.* Một con tàu rời Trái Đất với tốc độ $0{,}8c$ khi các đồng hồ của Trái Đất và của tàu cùng chỉ số không. Một năm sau theo các đồng hồ của Trái Đất, Trái Đất phát một tín hiệu vô tuyến đuổi theo tàu. (a) Trong hệ quy chiếu của Trái Đất, tín hiệu tới tàu ở đâu và lúc nào? (b) Khi ấy đồng hồ của tàu chỉ bao nhiêu? (c) Tàu trả lời ngay lập tức. Lời trả lời tới Trái Đất lúc nào?

*Lời giải.* Dùng năm và năm ánh sáng, để ánh sáng đi một năm ánh sáng trong một năm. Đường vũ trụ của tàu là $x = 0{,}8\,ct$. Tín hiệu rời $x = 0$ tại $ct = 1$ năm ánh sáng và đi với tốc độ $c$, nên đường vũ trụ của nó là $x = ct - 1$. Hai đường cắt nhau tại nơi $0{,}8\,ct = ct - 1$. Khi đó $ct = 1/0{,}2 = 5$ năm ánh sáng và $x = 0{,}8 \times 5 = 4$ năm ánh sáng. Tín hiệu tới tàu 5 năm sau lúc khởi hành, cách Trái Đất 4 năm ánh sáng (@fig:std-chase).

Đồng hồ của tàu chuyển động với tốc độ $0{,}8c$, nên nó chạy chậm theo hệ số $\gamma = 1/\sqrt{1 - 0{,}64} = 5/3$. Nó chỉ $5/\gamma = 5 \times 0{,}6 = 3$ năm.

Lời trả lời rời tàu tại $x = 4$ năm ánh sáng và $ct = 5$ năm ánh sáng, rồi chạy ngược lại với tốc độ $c$. Đường vũ trụ của nó là $x = 4 - (ct - 5)$, đường này tới $x = 0$ tại $ct = 9$ năm ánh sáng. Lời trả lời tới Trái Đất 9 năm sau lúc khởi hành.

*Kiểm tra.* Trái Đất phát lúc 1 năm và tàu nhận lúc 3 năm theo đồng hồ của chính nó, gấp 3 lần. Tàu phát lúc 3 năm theo đồng hồ của nó, và Trái Đất nhận lúc 9 năm, cũng gấp 3 lần. Điều đó là tất yếu, vì Trái Đất rời xa tàu với tốc độ $0{,}8c$ đúng như tàu rời xa Trái Đất. Chương 10 tìm ra hệ số này dưới dạng hệ số Doppler của ánh sáng, $\sqrt{(1 + \beta)/(1 - \beta)} = \sqrt{1{,}8/0{,}2} = 3$.
:::

::: figure fig:std-chase {fig=r1-05-chase width=0.7}
Tín hiệu của @ex:std-chase trong hệ quy chiếu của Trái Đất, tính bằng năm và năm ánh sáng. Con tàu rời Trái Đất với tốc độ $0{,}8c$, và các vạch trên đường vũ trụ của nó chỉ từng năm theo đồng hồ của chính nó. Một tín hiệu phát lúc 1 năm gặp tàu tại 4 năm ánh sáng và 5 năm, khi đồng hồ của tàu chỉ 3 năm. Lời trả lời tới Trái Đất lúc 9 năm. Trên giấy, các năm của tàu cách nhau xa gấp 2,13 lần các năm của Trái Đất, dù mỗi năm của tàu chỉ kéo dài $5/3$ năm của Trái Đất.
:::

Các vạch trên đường vũ trụ của tàu trong @fig:std-chase ẩn chứa một điều khó hiểu. Một năm của tàu ứng với $5/3$ năm của Trái Đất theo chiều đứng và $4/3$ năm ánh sáng theo chiều ngang. Trên giấy, nó dài gấp $\sqrt{(5/3)^2 + (4/3)^2} = 2{,}13$ lần một năm của Trái Đất. Thế nhưng đồng hồ của tàu lại chạy chậm. Độ dài trên giản đồ không thời gian không phải là thời gian của các đồng hồ, và quy tắc Pythagoras không cho ra chúng. @sec:std-moving-axes tìm ra quy tắc đúng.

::: check chk:std-world-lines
1. Một vật chuyển động sang trái với tốc độ $0{,}6c$ từ gốc. Hãy viết đường vũ trụ của nó, và tìm góc nghiêng của đường ấy.
2. Một đường vũ trụ đi qua các sự kiện $(x, ct) = (0, 0)$ và $(\qty{3}{m}, \qty{4}{m})$. Vật chuyển động nhanh tới đâu?
3. Một đường trên giản đồ đi qua $(0, 0)$ và $(\qty{4}{m}, \qty{3}{m})$. Vì sao nó không thể là đường vũ trụ của một vật?
4. Trong @ex:std-chase, Trái Đất phát một tín hiệu thứ hai lúc 2 năm. Tín hiệu ấy tới tàu lúc nào, theo các đồng hồ của Trái Đất và của tàu?
:::
