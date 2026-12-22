---
title: Gia tốc
source: content/M1-mechanics/01-describing-motion/03-acceleration.md
source_hash: "a6bdcf0e"
translator: agent:m1ch01
reviewed_by: ""
---

Quả bóng rơi ở @sec:velocity có vận tốc $v = g t$. Sau \qty{0.1}{s} nó rơi với \qty{0.98}{m/s}, sau \qty{0.2}{s} với \qty{1.96}{m/s}, và vận tốc của nó tăng thêm \qty{9.81}{m/s} sau mỗi giây. Vận tốc của Bolt tăng nhanh trong \qty{2}{s} đầu rồi giữ ở gần \qty{12}{m/s}. Một ô tô dừng ở đèn đỏ có vận tốc bằng không, và một lúc sau nó chuyển động. Trong mỗi trường hợp vận tốc thay đổi, và tốc độ của sự thay đổi đó là đại lượng thứ ba của chuyển động.

## Gia tốc trung bình và gia tốc {#sec:rate-of-change-of-velocity}

::: definition def:average-acceleration (Gia tốc trung bình)
Một chất điểm có vận tốc $v_1$ tại thời điểm $t_1$ và vận tốc $v_2$ tại một thời điểm sau đó $t_2$. Gia tốc trung bình của nó trong khoảng thời gian này là
$$ \bar a = \frac{\Delta v}{\Delta t} = \frac{v_2 - v_1}{t_2 - t_1}. $$ {#eq:average-acceleration}
Đơn vị SI là mét trên giây trên giây, $(\mathrm{m/s})/\mathrm{s} = \mathrm{m/s^2}$.
:::

Một ô tô tăng tốc từ trạng thái nghỉ lên \qty{100}{km/h} trong \qty{8.0}{s} có $\Delta v = \qty{100}{km/h} = \qty{27.8}{m/s}$, và [gia tốc trung bình]{.idx} của nó là $\qty{27.8}{m/s} / \qty{8.0}{s} = \qty{3.5}{m/s^2}$. Trung bình, sau mỗi giây vận tốc của xe tăng thêm \qty{3.5}{m/s}. Chính đơn vị đã nói điều này: mét trên giây, trên mỗi giây.

Tại một thời điểm, ta lấy giới hạn, như đã làm với vận tốc.

::: definition def:acceleration (Gia tốc)
**Gia tốc** của một chất điểm tại thời điểm $t$ là đạo hàm của vận tốc theo thời gian:
$$ a(t) = \lim_{\Delta t \to 0} \frac{v(t + \Delta t) - v(t)}{\Delta t} = \frac{\mathrm{d}v}{\mathrm{d}t} = \frac{\mathrm{d}^2 x}{\mathrm{d}t^2}. $$ {#eq:acceleration}
Đơn vị SI của nó là $\mathrm{m/s^2}$.
:::

Gia tốc là hệ số góc của tiếp tuyến với đồ thị $v$-$t$. Nó cũng là đạo hàm bậc hai của vị trí. Với quả bóng rơi, $v = g t$ nên $a = g = \qty{9.81}{m/s^2}$ tại mọi thời điểm. Gia tốc của nó không đổi.

Bây giờ hãy nhìn lại các khoảng cách trên @fig:opening-strobe. Gọi $d_{n-1}$, $d_n$ và $d_{n+1}$ là ba vị trí liên tiếp, cách nhau một bước thời gian $\Delta t$. Hai khoảng cách là $d_n - d_{n-1}$ và $d_{n+1} - d_n$. Mỗi khoảng cách chia cho $\Delta t$ là một vận tốc trung bình, và độ biến thiên của hai vận tốc này chia cho $\Delta t$ là một gia tốc trung bình:
$$ a \approx \frac{(d_{n+1} - d_n) - (d_n - d_{n-1})}{\Delta t^2} = \frac{d_{n+1} - 2 d_n + d_{n-1}}{\Delta t^2}. $$ {#eq:second-difference}
Với quy luật $d = \tfrac12 g t^2$, [sai phân bậc hai]{.idx} này đúng bằng $g$, với mọi $n$ và mọi $\Delta t$ (@chk:acceleration yêu cầu bạn chứng minh điều đó). Vậy mỗi khoảng cách dài hơn khoảng cách trước nó một đoạn $g\,\Delta t^2 = \const{g} \times (\qty{0.05}{s})^2 = \qty{2.45}{cm}$. Đây là quy luật ở phần mở đầu. Các khoảng cách tăng đều nghĩa là gia tốc không đổi.

## Ký hiệu dấu chấm {#sec:dot-notation}

Cơ học lấy đạo hàm theo thời gian thường xuyên đến mức nó có một ký hiệu ngắn cho phép tính này: một [dấu chấm trên ký hiệu]{.idx key="ký hiệu dấu chấm"}. Hai dấu chấm là đạo hàm bậc hai.
$$ \dot x = \frac{\mathrm{d}x}{\mathrm{d}t}, \qquad \ddot x = \frac{\mathrm{d}^2 x}{\mathrm{d}t^2}, \qquad v = \dot x, \qquad a = \dot v = \ddot x. $$
Isaac Newton đã dùng dấu chấm với cùng ý nghĩa. Dấu chấm luôn là đạo hàm theo thời gian, không bao giờ là đạo hàm theo vị trí. Từ đây, sách dùng song song cả hai cách viết.

## Dấu của gia tốc {#sec:sign-of-acceleration}

Dấu của $a$ cho biết vận tốc thay đổi theo chiều nào. Nó không cho biết chất điểm nhanh lên hay chậm đi. Một ô tô chuyển động về phía $x$ âm và nhanh dần có vận tốc ngày càng âm hơn, nên gia tốc của nó âm. Tốc độ tăng khi $v$ và $a$ cùng dấu, và giảm khi chúng trái dấu. Để thấy vì sao, hãy lấy đạo hàm của $v^2$, bình phương của tốc độ:
$$ \frac{\mathrm{d}}{\mathrm{d}t}\,v^2 = 2 v \frac{\mathrm{d}v}{\mathrm{d}t} = 2 v a. $$
Bình phương của tốc độ tăng khi $v a > 0$ và giảm khi $v a < 0$. Vậy gia tốc âm không phải lúc nào cũng có nghĩa là vật chậm lại (@mis:negative-means-slowing).

Một [sơ đồ chuyển động]{.idx} cho thấy điều này mà không cần đồ thị. Vẽ chất điểm thành một chấm tại các bước thời gian bằng nhau, với một mũi tên chỉ vận tốc tại mỗi chấm và một mũi tên chỉ gia tốc. Khi các chấm giãn ra, chất điểm nhanh dần; khi chúng dồn lại, nó chậm dần. @fig:motion-maps cho bốn trường hợp, và @fig:sign-of-a vẽ cùng bốn chuyển động đó dưới dạng đồ thị $v$-$t$.

::: figure fig:motion-maps {fig=m1-01-motion-maps width=0.95}
Sơ đồ chuyển động của bốn chuyển động có gia tốc không đổi dọc theo $x$. Các chấm là vị trí tại các bước thời gian bằng nhau, các mũi tên trên chấm là vận tốc, và mũi tên bên cạnh là gia tốc. Ở (a) và (c), vận tốc và gia tốc cùng chiều và chất điểm nhanh dần. Ở (b) và (d), chúng ngược chiều và chất điểm chậm dần.
:::

::: figure fig:sign-of-a {fig=m1-01-sign-of-a width=0.95}
Cùng bốn chuyển động đó dưới dạng đồ thị $v$-$t$. Tốc độ là khoảng cách từ đường đồ thị đến trục $t$. Nó tăng khi $v$ và $a$ cùng dấu, và giảm khi chúng trái dấu.
:::

Quy tắc này trả lời câu hỏi ở phần mở đầu. Một quả bóng ném thẳng lên, với trục $y$ hướng lên, có $v > 0$ khi đi lên và $v < 0$ khi đi xuống. Ở điểm cao nhất, $v = 0$ trong một khoảnh khắc. Nhưng vận tốc ở đó không giữ nguyên. Ngay trước điểm cao nhất nó dương, ngay sau đó nó âm, nên nó thay đổi, và gia tốc khác không. Quả bóng chậm dần khi đi lên, nên $a$ và $v$ trái dấu, và $a < 0$. Nó nhanh dần khi đi xuống với $v < 0$, nên một lần nữa $a < 0$. Ở @sec:free-fall bạn sẽ thấy $a = -g$ tại mọi điểm của chuyển động, kể cả điểm cao nhất. Vận tốc bằng không không có nghĩa là gia tốc bằng không.

## Ba đồ thị của một chuyển động {#sec:three-graphs}

Mỗi chuyển động có ba đồ thị: $x$ theo $t$, $v$ theo $t$ và $a$ theo $t$. Hệ số góc của đồ thị thứ nhất là giá trị của đồ thị thứ hai, và hệ số góc của đồ thị thứ hai là giá trị của đồ thị thứ ba. Gia tốc cũng thể hiện qua hình dạng của đồ thị $x$-$t$. Ở nơi $a > 0$, hệ số góc của $x$ tăng và đồ thị cong lên. Ở nơi $a < 0$, đồ thị cong xuống. Ở nơi $a = 0$, đồ thị thẳng. @fig:xt-vt-at-stack vẽ ba đồ thị của một ô tô trên cùng một trục thời gian.

::: figure fig:xt-vt-at-stack {fig=m1-01-xt-vt-at-stack width=0.85 interactive=xt-vt-at-stack}
Ba đồ thị của một ô tô trên cùng một trục thời gian. Xe tăng tốc từ trạng thái nghỉ với $\qty{2.5}{m/s^2}$ trong \qty{4}{s}, chạy đều \qty{10}{m/s} trong \qty{6}{s}, rồi hãm phanh với $-\qty{2}{m/s^2}$ trong \qty{5}{s} đến khi dừng. Đường nét đứt là con trỏ thời gian tại \qty{12}{s}, ở đó $x = \qty{96}{m}$, $v = \qty{6}{m/s}$ và $a = -\qty{2}{m/s^2}$. Trên trang web, bạn kéo con trỏ và một ô tô chạy trên đường ray phía trên các đồ thị.
:::

Hãy đọc hình từ dưới lên. Trong \qty{4}{s} đầu, gia tốc không đổi và bằng $\qty{2.5}{m/s^2}$. Vì vậy vận tốc tăng theo một đường thẳng đến \qty{10}{m/s}, và vị trí cong lên đến \qty{20}{m}. Từ \qty{4}{s} đến \qty{10}{s}, gia tốc bằng không, vận tốc không đổi và vị trí tăng theo một đường thẳng đến \qty{80}{m}. Từ \qty{10}{s} đến \qty{15}{s}, gia tốc là $-\qty{2}{m/s^2}$. Vận tốc giảm theo một đường thẳng về không, và vị trí cong xuống đến \qty{105}{m} rồi dừng ở đó. Đồ thị $a$-$t$ nhảy bậc tại \qty{4}{s} và tại \qty{10}{s}. Đây là một mô hình. Một ô tô thật thay đổi gia tốc trong một phần nhỏ của giây, nên đồ thị của nó có những đoạn dốc chứ không có bước nhảy.

::: example ex:cart-acceleration (Gia tốc của xe)
Tìm gia tốc của xe trong @ex:cart, thời điểm gia tốc bằng không, và cho biết khi nào xe nhanh dần, khi nào xe chậm dần.

Từ $v(t) = 0{,}75\,t^2 - 6\,t + 9$, gia tốc là $a(t) = 1{,}5\,t - 6$, tính bằng $\mathrm{m/s^2}$ với $t$ tính bằng giây. Nó bằng không tại $t = \qty{4}{s}$, âm trước thời điểm đó và dương sau thời điểm đó.

So sánh các dấu. Từ 0 đến \qty{2}{s}, $v > 0$ và $a < 0$: xe đi tới và chậm dần. Từ \qty{2}{s} đến \qty{4}{s}, $v < 0$ và $a < 0$: xe lùi và nhanh dần. Từ \qty{4}{s} đến \qty{6}{s}, $v < 0$ và $a > 0$: xe lùi và chậm dần. Từ \qty{6}{s} đến \qty{8}{s}, cả hai đều dương và xe nhanh dần. Tại \qty{4}{s}, xe lùi nhanh nhất, với \qty{3}{m/s}, và đồ thị $x$-$t$ chuyển từ cong xuống sang cong lên. @fig:cart-three-graphs vẽ ba đồ thị.
:::

::: figure fig:cart-three-graphs {fig=m1-01-cart-three-graphs width=0.85}
Vị trí, vận tốc và gia tốc của xe trong @ex:cart. Đường nét đứt tại \qty{4}{s} đánh dấu $a = 0$. Ở đó vận tốc có giá trị nhỏ nhất, $-\qty{3}{m/s}$, và đồ thị $x$-$t$ chuyển từ cong xuống sang cong lên.
:::

## Gia tốc từ số liệu {#sec:acceleration-from-data}

Từ các vận tốc của Bolt trên @fig:bolt-velocity, ta có thể tính gia tốc của anh. Gán mỗi vận tốc trung bình cho thời điểm giữa của khoảng thời gian tương ứng. Tính các thời điểm này từ lúc anh bắt đầu chuyển động, \qty{0.146}{s} sau tiếng súng. Rồi lấy độ biến thiên vận tốc giữa hai khoảng liền nhau chia cho độ biến thiên của các thời điểm giữa. Hai khoảng đầu tiên cho $\bar a = (\qty{10.00}{m/s} - \qty{5.77}{m/s}) / (\qty{2.23}{s} - \qty{0.87}{s}) = \qty{3.1}{m/s^2}$.

Lúc xuất phát, gia tốc lớn hơn. Bolt xuất phát từ trạng thái nghỉ. Lấy vận tốc trung bình của anh trên \qty{10}{m} đầu, \qty{5.77}{m/s}, làm vận tốc tại thời điểm giữa, \qty{0.87}{s} sau khi anh rời bàn đạp. Khi đó gia tốc trung bình của anh trong \qty{0.87}{s} đầu vào khoảng $(\qty{5.77}{m/s}) / (\qty{0.87}{s}) = \qty{6.6}{m/s^2}$. @fig:bolt-acceleration cho cả chín giá trị.

::: figure fig:bolt-acceleration {fig=m1-01-bolt-acceleration width=0.85}
Gia tốc trung bình của Bolt giữa các thời điểm giữa của hai đoạn \qty{10}{m} liền nhau, từ @fig:bolt-velocity. Các vạch sai số đến từ độ bất định của các thời điểm. Sau khoảng \qty{5}{s}, các giá trị phân tán quanh không, và các vạch sai số của chúng, khoảng $\qty{0.9}{m/s^2}$, lớn hơn chính các giá trị.
:::

Giá trị thứ nhất là $3{,}1 \pm 0{,}3\ \mathrm{m/s^2}$ và giá trị thứ hai là $1{,}2 \pm 0{,}6\ \mathrm{m/s^2}$. Sau khoảng \qty{5}{s}, các giá trị nằm giữa $-0{,}4$ và $\qty{0.2}{m/s^2}$, với vạch sai số khoảng $\qty{0.9}{m/s^2}$. Hai vận tốc trong một hiệu số có chung một thời điểm, nên sai số của chúng không độc lập. Nếu thời điểm đó bị trễ, vận tốc thứ nhất quá nhỏ và vận tốc thứ hai quá lớn, và sai số của hiệu số lớn hơn so với khi các sai số độc lập. Số liệu không cho biết Bolt nhanh lên hay chậm đi một chút ở cuối cuộc đua. Mỗi hiệu số chia cho một khoảng thời gian ngắn, và sai số tăng lên sau mỗi bước. Sai số \qty{0.02}{s} trên một thời điểm cho khoảng 3 phần trăm trên một vận tốc, và một sai số lớn hơn nhiều trên một gia tốc. Đây là một quy tắc chung của số liệu. Mỗi lần lấy đạo hàm của một bản ghi có nhiễu, ta được một kết quả nhiễu hơn bản ghi. @sec:sensor-data đo hiệu ứng này. Mục đó cũng cho thấy bước ngược lại, từ gia tốc về vị trí, ở đó nhiễu ngẫu nhiên triệt tiêu một phần nhưng một sai số không đổi lại tăng dần.

::: check chk:acceleration
1. Một đoàn tàu chậm dần từ \qty{30}{m/s} xuống \qty{18}{m/s} trong \qty{40}{s} trên một đường ray thẳng. Tìm gia tốc trung bình của nó.
2. Một chất điểm có $x(t) = 4t - t^2$, với $x$ tính bằng mét và $t$ tính bằng giây. Tìm gia tốc của nó. Tại $t = \qty{3}{s}$, nó nhanh dần hay chậm dần?
3. Chứng minh rằng sai phân bậc hai @eq:second-difference của $d = \tfrac12 g t^2$ đúng bằng $g$ với mọi $n$ và mọi $\Delta t$.
4. Một đèn chớp lóe sáng sau mỗi \qty{0.10}{s} chiếu vào một quả bóng rơi. Mỗi khoảng cách giữa hai ảnh dài hơn khoảng cách trước nó bao nhiêu?
:::
