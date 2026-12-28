---
title: Khoảng không thời gian
source: content/R1-special-relativity/05-spacetime-diagrams/04-std-interval.md
source_hash: "3a2cf2d1"
translator: agent
reviewed_by: ""
---

Hai hệ quy chiếu gán cho cùng một cặp sự kiện những khoảng thời gian khác nhau và những khoảng cách khác nhau. @sec:std-reading đã cho thấy chúng thậm chí có thể bất đồng về việc sự kiện nào xảy ra trước. Có một con số về một cặp sự kiện mà mọi hệ quy chiếu đều như nhau. Chương 4 đã tìm ra nó cho một sự kiện và gốc tọa độ, đó là $c^2t^2 - x^2$ (@eq:lrt-invariant). Mục này mở rộng nó cho một cặp sự kiện bất kì, và dùng dấu của nó để chia các cặp thành ba loại.

## Khoảng không thời gian giữa hai sự kiện

Xét hai sự kiện, với hiệu các tọa độ của chúng trong một hệ quy chiếu $S$ là $\Delta t$, $\Delta x$, $\Delta y$ và $\Delta z$.

::: definition def:std-interval (Khoảng không thời gian)
**Khoảng không thời gian** giữa hai sự kiện là

$$
s^2 = c^2\,\Delta t^2 - \Delta x^2 - \Delta y^2 - \Delta z^2 .
$$ {#eq:std-interval}
:::

Với con tàu và ngôi sao của @ex:std-star, $\Delta y = \Delta z = 0$, nên khoảng không thời gian giữa chuyến khởi hành và vụ nổ là $3^2 - 5^2 = -16$ năm ánh sáng bình phương. Kí hiệu $s^2$ chỉ là một cái tên. Khoảng không thời gian có thể âm, và khi đó không có số thực $s$ nào mà bình phương bằng nó. Một số sách định nghĩa khoảng không thời gian với các dấu ngược lại, $\Delta x^2 + \Delta y^2 + \Delta z^2 - c^2\Delta t^2$. Vật lí vẫn như nhau, nhưng hãy xem kĩ các dấu khi bạn so sánh hai cuốn sách.

::: derivation der:std-interval (Khoảng không thời gian như nhau trong mọi hệ quy chiếu)
Cho $S'$ chuyển động với tốc độ $\beta c$ dọc theo trục $x$. Nhân dòng thời gian của @eq:lrt-differences với $c$:

$$
c\,\Delta t' = \gamma\,(c\,\Delta t - \beta\,\Delta x) , \qquad \Delta x' = \gamma\,(\Delta x - \beta\,c\,\Delta t) .
$$

Đây là các dòng của @eq:lrt-boost, trong đó mỗi tọa độ được thay bằng hiệu của nó. Vậy phép tính của @der:lrt-invariant vẫn đúng y nguyên. Bình phương hai dòng rồi trừ cho nhau. Các số hạng chéo triệt tiêu, còn lại thừa số $\gamma^2(1 - \beta^2) = 1$, nên

$$
c^2\,\Delta t'^2 - \Delta x'^2 = c^2\,\Delta t^2 - \Delta x^2 .
$$

Phép chuyển hệ dọc theo trục $x$ giữ nguyên các tọa độ vuông góc với chuyển động, $\Delta y' = \Delta y$ và $\Delta z' = \Delta z$. Trừ bình phương của chúng ở cả hai vế, ta được $s'^2 = s^2$.
:::

Khoảng không thời gian đối với không thời gian giống như khoảng cách giữa hai điểm đối với mặt phẳng. Xoay các trục của mặt phẳng thì cả hai tọa độ của một điểm đều đổi, nhưng khoảng cách từ điểm đó tới gốc thì không. Đổi hệ quy chiếu thì khoảng thời gian và khoảng cách giữa hai sự kiện đều đổi, nhưng khoảng không thời gian thì không. Các dấu thì khác nhau, và sự khác nhau ấy quan trọng. Tổng $c^2\Delta t^2 + \Delta x^2$ thay đổi từ hệ quy chiếu này sang hệ quy chiếu khác, như @sec:lrt-derivation đã cho thấy với lần lóe sáng.

## Ba loại cặp sự kiện

Dấu của khoảng không thời gian như nhau trong mọi hệ quy chiếu, nên nó chia các cặp sự kiện theo một cách mà mọi hệ quy chiếu đều chấp nhận. Chỉ xét một phương của không gian, với $\Delta y = \Delta z = 0$, và so sánh $c\,|\Delta t|$ với $|\Delta x|$.

- Nếu $c\,|\Delta t| > |\Delta x|$ thì $s^2 > 0$. Ánh sáng kịp đi từ sự kiện này tới sự kiện kia mà vẫn còn dư thời gian. Cặp sự kiện thuộc kiểu thời gian.
- Nếu $c\,|\Delta t| = |\Delta x|$ thì $s^2 = 0$. Một tia sáng có thể nối hai sự kiện, còn mọi thứ chậm hơn thì không. Cặp sự kiện thuộc kiểu ánh sáng.
- Nếu $c\,|\Delta t| < |\Delta x|$ thì $s^2 < 0$. Ngay cả ánh sáng cũng không kịp đi từ sự kiện này tới sự kiện kia. Cặp sự kiện thuộc kiểu không gian.

Trên giản đồ của $S$, đặt sự kiện thứ nhất tại gốc $O$. Hai tia sáng qua $O$ chia mặt giấy thành bốn phần (@fig:std-interval). Các sự kiện ở phía trên $O$, giữa hai tia, tạo với $O$ một cặp *kiểu thời gian*, và các sự kiện ở phía dưới $O$ cũng vậy. Các sự kiện nằm trên hai tia tạo thành các cặp *kiểu ánh sáng*. Các sự kiện ở bên trái và bên phải hai tia tạo thành các cặp *kiểu không gian*. Các hypebol của @sec:std-moving-axes là những đường có cùng một khoảng không thời gian tính từ $O$: $s^2 = \qty{1}{m^2}$ trên các nhánh trên và dưới, $s^2 = \qty{-1}{m^2}$ trên các nhánh hai bên.

::: figure fig:std-interval {fig=r1-05-interval width=0.8}
Ba loại cặp sự kiện trên giản đồ của $S$, với $x$ và $ct$ tính bằng mét. Các tia sáng đứt nét qua $O$ chia giản đồ thành bốn phần. Một sự kiện trong các phần tô màu phía trên và phía dưới $O$ tạo với $O$ một cặp kiểu thời gian. Một sự kiện trên một tia tạo thành cặp kiểu ánh sáng, còn một sự kiện trong các phần bên trái và bên phải tạo thành cặp kiểu không gian. Các hypebol nối những sự kiện có cùng một khoảng không thời gian tính từ $O$: $s^2 = \qty{1}{m^2}$ trên các nhánh trên và dưới, và $s^2 = \qty{-1}{m^2}$ trên các nhánh hai bên.
:::

## Khoảng không thời gian đo cái gì

Với một cặp kiểu thời gian, có một hệ quy chiếu trong đó hai sự kiện xảy ra tại cùng một chỗ. Cho một hệ quy chiếu đi từ sự kiện thứ nhất tới sự kiện thứ hai với tốc độ $v = \Delta x/\Delta t$, nhỏ hơn $c$ đối với một cặp kiểu thời gian. Trong hệ quy chiếu đó $\Delta x' = 0$, nên $s^2 = c^2\Delta t'^2$. Khoảng thời gian giữa hai sự kiện trong hệ quy chiếu đó là

$$
\Delta t' = \frac{s}{c} = \sqrt{\Delta t^2 - \frac{\Delta x^2}{c^2}} .
$$ {#eq:std-interval-time}

Đây là số chỉ của một đồng hồ đi từ sự kiện này tới sự kiện kia với tốc độ không đổi. Mọi hệ quy chiếu khác đều thấy một khoảng thời gian dài hơn, vì trong mọi hệ quy chiếu khác, $\Delta x'^2 > 0$ cộng thêm vào $s^2$. Đây lại là sự giãn thời gian, nay được phát biểu qua một con số duy nhất. Nó giải đáp câu đố ở cuối @sec:std-world-lines. Một năm của con tàu kéo dài $5/3$ năm và $4/3$ năm ánh sáng trong hệ quy chiếu của Trái Đất. Khoảng không thời gian của nó là $(5/3)^2 - (4/3)^2 = 1$ năm bình phương, và đồng hồ của tàu chỉ một năm. Độ dài trên giấy không phải là thời gian của đồng hồ; khoảng không thời gian mới là thời gian ấy. Chương 6 gọi thời gian này là thời gian riêng, và mở rộng nó cho những đường vũ trụ cong.

Với một cặp kiểu không gian, có một hệ quy chiếu trong đó hai sự kiện xảy ra cùng một lúc. Hệ quy chiếu đó chuyển động với tốc độ $c^2\Delta t/\Delta x$, nhỏ hơn $c$ đối với một cặp kiểu không gian, như trong phần (b) của @ex:std-star. Trong hệ quy chiếu đó $\Delta t' = 0$, và khoảng cách giữa hai sự kiện là $\sqrt{-s^2}$. Với con tàu và ngôi sao, khoảng cách ấy là $\sqrt{16} = 4$ năm ánh sáng, đúng khoảng cách đã tìm được ở đó trong hệ quy chiếu chuyển động với tốc độ $0{,}6c$. Mọi hệ quy chiếu khác đều thấy một khoảng cách lớn hơn. Không hệ quy chiếu nào thấy một cặp kiểu không gian ở cùng một chỗ, vì điều đó đòi hỏi $s^2 = c^2\Delta t'^2 \geq 0$.

Một cặp kiểu ánh sáng có khoảng không thời gian bằng không trong mọi hệ quy chiếu. Không hệ quy chiếu nào thấy hai sự kiện của nó ở cùng một chỗ hay cùng một lúc.

::: example ex:std-moon (Một lần lóe sáng trên Mặt Trăng)
*Bài toán.* Một ngọn đèn trên Mặt Trăng lóe sáng. Mặt Trăng cách Trái Đất \qty{384400}{km}, và ta coi cả hai cùng đứng yên trong một hệ quy chiếu $S$, bỏ qua kích thước của Trái Đất. (a) Tìm khoảng không thời gian giữa lần lóe sáng và lúc ánh sáng của nó tới Trái Đất. (b) Một ngọn đèn trên Trái Đất lóe sáng \qty{1.000}{s} sau lần lóe sáng trên Mặt Trăng, theo các đồng hồ của $S$. Tìm khoảng không thời gian giữa hai lần lóe sáng, và hệ quy chiếu trong đó chúng xảy ra cùng lúc. (c) Làm như vậy với một ngọn đèn trên Trái Đất lóe sáng \qty{2.000}{s} sau lần lóe sáng trên Mặt Trăng. Tìm thêm khoảng thời gian giữa hai lần lóe sáng trong hệ quy chiếu mà ở đó chúng xảy ra tại cùng một chỗ.

*Lời giải.* Dùng giây và giây ánh sáng, đặt Trái Đất tại $x = 0$ và Mặt Trăng tại $x = 384400/299792{,}458 = 1{,}282$ giây ánh sáng. Gọi lần lóe sáng trên Mặt Trăng là $M$, tại $x = 1{,}282$ và $ct = 0$.

(a) Ánh sáng tới Trái Đất tại $ct = 1{,}282$, nên $c\,\Delta t = 1{,}282$ và $\Delta x = -1{,}282$. Khoảng không thời gian là $1{,}282^2 - 1{,}282^2 = 0$. Cặp sự kiện thuộc kiểu ánh sáng, như mọi cặp gồm lúc phát và lúc tới của cùng một lần lóe sáng.

(b) Với ngọn đèn tại $x = 0$, $ct = 1{,}000$,

$$
s^2 = 1.000^2 - 1.282^2 = -0.644 \text{ giây ánh sáng bình phương} .
$$

Cặp sự kiện thuộc kiểu không gian. Không tín hiệu nào từ $M$ có thể gây ra lần lóe sáng thứ hai. Hệ quy chiếu trong đó hai lần lóe sáng xảy ra cùng lúc có $c\,\Delta t' = \gamma(c\,\Delta t - \beta\,\Delta x) = 0$, nên $\beta = c\,\Delta t/\Delta x = 1{,}000/(-1{,}282) = -0{,}780$. Nó chuyển động với tốc độ $0{,}780c$ từ Mặt Trăng về phía Trái Đất. Trong hệ quy chiếu đó hai lần lóe sáng cách nhau $\sqrt{0{,}644} = 0{,}803$ giây ánh sáng, tức \qty{240600}{km}.

(c) Với ngọn đèn tại $ct = 2{,}000$, $s^2 = 2{,}000^2 - 1{,}282^2 = 2{,}356$ giây ánh sáng bình phương. Cặp sự kiện thuộc kiểu thời gian. Hệ quy chiếu trong đó hai lần lóe sáng xảy ra tại cùng một chỗ có $\Delta x' = \gamma(\Delta x - \beta\,c\,\Delta t) = 0$, nên $\beta = -1{,}282/2{,}000 = -0{,}641$. Một tên lửa đi qua Mặt Trăng đúng lúc lóe sáng thứ nhất và bay về Trái Đất với tốc độ $0{,}641c$ có mặt ở cả hai lần lóe sáng. Theo @eq:std-interval-time, đồng hồ của nó chỉ

$$
\frac{s}{c} = \sqrt{2.356} = \qty{1.535}{s}
$$

giữa hai lần ấy, so với \qty{2.000}{s} trong $S$ (@fig:std-moon).

*Kiểm tra.* Ở $0{,}641c$, $\gamma = 1/\sqrt{1 - 0{,}411} = 1{,}303$, và $\qty{2.000}{s}/1{,}303 = \qty{1.535}{s}$, đúng như sự giãn thời gian cho. Ở $0{,}780c$, $\gamma = 1{,}598$. Trong hệ quy chiếu đó hai lần lóe sáng xảy ra cùng lúc, một ở Trái Đất và một ở Mặt Trăng. Vậy khoảng cách giữa chúng là khoảng cách từ Trái Đất tới Mặt Trăng, đã bị co lại: $1{,}2822/1{,}5977 = 0{,}8025$ giây ánh sáng, như trong (b).
:::

::: figure fig:std-moon {fig=r1-05-moon width=0.8}
Các lần lóe sáng của @ex:std-moon trên giản đồ của hệ quy chiếu gắn với Trái Đất và Mặt Trăng, tính bằng giây và giây ánh sáng. Lần lóe sáng $M$ trên Mặt Trăng phát ánh sáng tới Trái Đất lúc 1,282 s, theo tia đứt nét: một cặp kiểu ánh sáng. Lần lóe sáng $L_1$ trên Trái Đất lúc 1,000 s nằm dưới tia, và tạo với $M$ một cặp kiểu không gian. Lần lóe sáng $L_2$ lúc 2,000 s nằm phía trên tia, và tạo với $M$ một cặp kiểu thời gian. Đường từ $M$ tới $L_2$ là đường vũ trụ của một tên lửa bay với tốc độ $0{,}641c$, mà đồng hồ chỉ 1,535 s giữa hai lần lóe sáng.
:::

::: check chk:std-interval
1. Tìm khoảng không thời gian giữa hai sự kiện $(x, ct) = (\qty{1}{m}, \qty{3}{m})$ và $(\qty{4}{m}, \qty{7}{m})$, và cho biết loại của cặp sự kiện.
2. Trong $S$, hai sự kiện cách nhau \qty{600}{m} và cách nhau \qty{1.0}{\micro s} về thời gian. Sự kiện này có thể gây ra sự kiện kia không?
3. Một đồng hồ đi từ một sự kiện tới một sự kiện khác với tốc độ không đổi. Trong $S$, hai sự kiện cách nhau 5 năm ánh sáng và cách nhau 13 năm về thời gian. Đồng hồ chỉ bao nhiêu giữa hai sự kiện?
4. Vì sao không hệ quy chiếu nào thấy hai sự kiện của một cặp kiểu không gian ở cùng một chỗ?
:::
