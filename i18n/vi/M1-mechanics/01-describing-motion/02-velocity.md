---
title: Vận tốc
source: content/M1-mechanics/01-describing-motion/02-velocity.md
source_hash: "539dfaf8"
translator: agent:m1ch01
reviewed_by: ""
---

Bolt chạy \qty{10}{m} đầu tiên của cuộc đua hết \qty{1.88}{s}, nhưng đoạn \qty{10}{m} từ mốc \qty{60}{m} đến mốc \qty{70}{m} chỉ hết \qty{0.81}{s}. Vậy ở đoạn thứ hai anh chạy nhanh hơn. Muốn biết nhanh đến mức nào, ta so sánh độ dịch chuyển với thời gian cần để đi hết độ dịch chuyển ấy. Với một khoảng thời gian thì số liệu là đủ, còn tại một thời điểm, ta cần một ý tưởng mới.

## Vận tốc trung bình {#sec:average-velocity}

Hai đoạn chuyển động có thể khác nhau cả về độ dài lẫn về thời gian. Để so sánh được chúng, ta hỏi mỗi giây chất điểm đi được bao nhiêu mét, nên ta làm phép chia.

::: definition def:average-velocity (Vận tốc trung bình)
Một chất điểm có vị trí $x_1$ tại thời điểm $t_1$ và vị trí $x_2$ tại một thời điểm sau đó $t_2$. Vận tốc trung bình của nó trong khoảng thời gian này là
$$ \bar v = \frac{\Delta x}{\Delta t} = \frac{x_2 - x_1}{t_2 - t_1}. $$ {#eq:average-velocity}
Đơn vị SI là mét trên giây (m/s).
:::

Dấu gạch ngang trên $v$ chỉ giá trị trung bình trên một khoảng thời gian. Thời gian $\Delta t$ luôn dương, nên [vận tốc trung bình]{.idx} cùng dấu với $\Delta x$. Chất điểm chuyển động về phía $x$ âm thì có vận tốc trung bình âm.

Ta cũng thấy được vận tốc trung bình trên đồ thị. Hãy đánh dấu hai điểm $(t_1, x_1)$ và $(t_2, x_2)$ trên đồ thị $x$ theo $t$, rồi vẽ đường thẳng đi qua chúng. Đường thẳng này gọi là [cát tuyến]{.idx}. Khi đi ngang một đoạn $\Delta t$, nó đi lên một đoạn $\Delta x$, nên hệ số góc của nó là $\Delta x / \Delta t$, và đó chính là vận tốc trung bình. @fig:secant-slope vẽ cát tuyến cho quả bóng rơi.

::: figure fig:secant-slope {fig=m1-01-secant-slope width=0.8}
Quãng đường rơi của quả bóng trên @fig:opening-strobe theo thời gian. Cát tuyến từ $P$ lúc \qty{0.10}{s} đến $Q$ lúc \qty{0.40}{s} đi lên $\Delta d = \qty{0.736}{m}$ trong $\Delta t = \qty{0.30}{s}$. Hệ số góc của nó, \qty{2.45}{m/s}, là vận tốc trung bình của quả bóng trong khoảng thời gian này.
:::

Ở đây, vị trí của quả bóng là quãng đường rơi $d$, tính từ điểm thả xuống. Thước trên @fig:opening-strobe cho $d = \qty{4.9}{cm}$ lúc \qty{0.10}{s} và $d = \qty{78.5}{cm}$ lúc \qty{0.40}{s}. Vậy vận tốc trung bình trong khoảng này là $\qty{0.736}{m} / \qty{0.30}{s} = \qty{2.45}{m/s}$.

::: example ex:bolt-intervals (Vận tốc của Bolt trên 10 m)
Tìm vận tốc trung bình của Bolt trên \qty{10}{m} đầu tiên và trên \qty{10}{m} từ mốc \qty{60}{m} đến mốc \qty{70}{m}. Dùng các thời điểm ở @sec:position-and-time và độ bất định \qty{0.02}{s} của chúng.

Với \qty{10}{m} đầu, chuyển động bắt đầu lúc Bolt phản ứng, \qty{0.146}{s} sau tiếng súng, và kết thúc lúc \qty{1.88}{s}. Vậy $\Delta t = \qty{1.88}{s} - \qty{0.146}{s} = \qty{1.734}{s}$ và $\bar v = \qty{10}{m} / \qty{1.734}{s} = \qty{5.77}{m/s}$.

Từ \qty{60}{m} đến \qty{70}{m}, $\Delta t = \qty{7.10}{s} - \qty{6.29}{s} = \qty{0.81}{s}$ và $\bar v = \qty{10}{m} / \qty{0.81}{s} = \qty{12.35}{m/s}$.

Mỗi thời điểm có độ bất định \qty{0.02}{s}. Trong hiệu của hai thời điểm, hai sai số độc lập cộng lại thành $\sqrt{0{,}02^2 + 0{,}02^2}\ \mathrm{s} = \qty{0.028}{s}$. Đó là 3,5 phần trăm của \qty{0.81}{s}, nên $\bar v$ cũng có độ bất định 3,5 phần trăm: $\bar v = 12{,}3 \pm 0{,}4\ \mathrm{m/s}$. Thời gian phản ứng được đo chính xác đến mili giây, nên khoảng đầu tiên chỉ chịu sai số của một thời điểm: $\bar v = 5{,}77 \pm 0{,}07\ \mathrm{m/s}$.
:::

@fig:bolt-velocity cho vận tốc trung bình trên mỗi đoạn \qty{10}{m} của cuộc đua. Nếu chỉ dùng một con số cho cả cuộc đua thì phần lớn những điều này bị che mất. Tính từ tiếng súng đến vạch đích, vận tốc trung bình của Bolt là $\qty{100}{m} / \qty{9.58}{s} = \qty{10.4}{m/s}$. Nhưng không đoạn \qty{10}{m} nào có vận tốc này: giá trị trung bình giấu đi lúc xuất phát chậm và quãng giữa nhanh. Trong \qty{40}{m} cuối, các giá trị không thay đổi trong phạm vi vạch sai số.

::: figure fig:bolt-velocity {fig=m1-01-bolt-velocity width=0.85}
Vận tốc trung bình của Bolt trên mỗi đoạn \qty{10}{m} của cuộc đua, từ số liệu của @fig:bolt-positions. Mỗi cột trải trên khoảng thời gian của một đoạn, tính từ lúc anh bắt đầu chuyển động. Các vạch sai số đến từ độ bất định \qty{0.02}{s} của mỗi thời điểm. Đoạn nhanh nhất là từ \qty{60}{m} đến \qty{70}{m}, với \qty{12.3}{m/s}.
:::

## Vận tốc tại một thời điểm {#sec:velocity-at-an-instant}

Đồng hồ tốc độ của ô tô cho một con số tại mỗi thời điểm, chứ không cho giá trị trung bình trên \qty{10}{m}. Nhưng trong một khoảnh khắc thì xe không đi được đoạn nào cả, vậy con số ấy có nghĩa gì? Ý tưởng là lấy trung bình trên những khoảng thời gian ngày càng ngắn, rồi xem kết quả tiến tới giá trị nào. Với một danh sách số liệu, ta không thể xuống dưới bước thời gian, nên ta dùng một mô hình. Vị trí của quả bóng rơi trên @fig:opening-strobe tuân theo quy luật
$$ d(t) = \tfrac12 g t^2, $$ {#eq:fall-distance}
với $g = \qty{9.81}{m/s^2}$. Bạn có thể kiểm tra quy luật trên thước: tại $t = \qty{0.45}{s}$ nó cho $\tfrac12 \times \const{g} \times (\qty{0.45}{s})^2 = \qty{0.993}{m}$, đúng ảnh cuối cùng. @sec:constant-acceleration cho thấy quy luật này từ đâu mà có.

Bây giờ ta giữ cố định thời điểm $t = \qty{0.30}{s}$, ứng với điểm $P$ trên đồ thị rơi. Tính vận tốc trung bình từ $t$ đến $t + \Delta t$ với $\Delta t$ ngày càng nhỏ:

| $\Delta t$ (s) | $d(t + \Delta t) - d(t)$ (m) | $\bar v$ (m/s) |
| --- | --- | --- |
| 0,1 | 0,34335 | 3,4335 |
| 0,01 | 0,0299205 | 2,99205 |
| 0,001 | 0,0029479 | 2,9479 |
| 0,0001 | 0,00029435 | 2,9435 |

Các giá trị trung bình giảm dần về \qty{2.943}{m/s}, và khoảng thời gian càng ngắn thì chúng càng gần số này. Đại số cho ta biết vì sao. Với @eq:fall-distance,
$$ d(t + \Delta t) - d(t) = \tfrac12 g \left( t^2 + 2t\,\Delta t + \Delta t^2 \right) - \tfrac12 g t^2 = g t\,\Delta t + \tfrac12 g\,\Delta t^2, $$
nên vận tốc trung bình trong khoảng thời gian đó là
$$ \bar v = g t + \tfrac12 g\,\Delta t. $$
Số hạng thứ hai bằng $\qty{4.905}{m/s^2} \times \Delta t$, và nó dần về không cùng với $\Delta t$. Phần còn lại là $g t = \const{g} \times \qty{0.30}{s} = \qty{2.943}{m/s}$. Con số này là vận tốc của quả bóng tại thời điểm \qty{0.30}{s}.

::: definition def:velocity (Vận tốc)
**Vận tốc** của một chất điểm tại thời điểm $t$ là giới hạn của vận tốc trung bình trên khoảng thời gian từ $t$ đến $t + \Delta t$ khi $\Delta t$ dần về không:
$$ v(t) = \lim_{\Delta t \to 0} \frac{x(t + \Delta t) - x(t)}{\Delta t} = \frac{\mathrm{d}x}{\mathrm{d}t}. $$ {#eq:velocity}
Vận tốc là đạo hàm của vị trí theo thời gian. Đơn vị SI của nó là mét trên giây.
:::

Bạn đã biết giới hạn này: đó là đạo hàm trong math3:N1, Chương 7. Ở đây thời gian $t$ đóng vai trò của biến số, còn vị trí $x$ đóng vai trò của hàm số. Vì vậy mỗi quy tắc tính đạo hàm giờ là một quy tắc của chuyển động. Chẳng hạn, đạo hàm của $\tfrac12 g t^2$ là $g t$, nên tại mỗi thời điểm quả bóng rơi có vận tốc $v = g t$.

Trên đồ thị ta cũng thấy được giới hạn này. Khi $\Delta t$ nhỏ dần, điểm thứ hai của cát tuyến trượt dọc theo đường cong về phía $P$. Cát tuyến quay theo, và hệ số góc của nó tiến tới một giá trị xác định. Đường thẳng mà nó tiến tới là [tiếp tuyến]{.idx} tại $P$. Vậy vận tốc tại một thời điểm là hệ số góc của tiếp tuyến với đồ thị $x$-$t$ tại thời điểm đó. @fig:secant-to-tangent vẽ ba cát tuyến đang tiến dần đến tiếp tuyến.

::: figure fig:secant-to-tangent {fig=m1-01-secant-to-tangent width=0.8 interactive=secant-to-tangent}
Các cát tuyến từ $P$, tại $t = \qty{0.30}{s}$, đến các điểm muộn hơn \qty{0.15}{s}, \qty{0.10}{s} và \qty{0.05}{s}. Hệ số góc của chúng là \qty{3.68}{m/s}, \qty{3.43}{m/s} và \qty{3.19}{m/s}. Khi $\Delta t$ dần về không, chúng tiến sát tiếp tuyến tại $P$, có hệ số góc \qty{2.94}{m/s}. Trên trang web, bạn kéo $\Delta t$ về không và đọc hệ số góc.
:::

Với một danh sách số liệu, bạn không thể cho $\Delta t$ dần về không, vì khoảng ngắn nhất là bước thời gian của bản ghi. Lại thêm một khó khăn nữa: khoảng thời gian càng ngắn thì sai số càng lớn. Trong @ex:bolt-intervals, sai số \qty{0.028}{s} trên khoảng \qty{0.81}{s} là 3,5 phần trăm. Nếu lấy đoạn \qty{1}{m}, mà Bolt chạy hết khoảng \qty{0.08}{s}, thì cũng sai số ấy đã là khoảng 35 phần trăm. Một cách gỡ là đặt thời điểm cần xét vào giữa khoảng. Khi đó ta có [sai phân trung tâm]{.idx}, tức giá trị trung bình trên khoảng từ $t - \Delta t$ đến $t + \Delta t$:
$$ v(t) \approx \frac{x(t + \Delta t) - x(t - \Delta t)}{2\,\Delta t}. $$ {#eq:central-difference}
Với quả bóng rơi, công thức này cho đúng $g t$ với mọi $\Delta t$, không có sai số nào, vì các số hạng chứa $\Delta t^2$ triệt tiêu nhau. Với những chuyển động khác, sai số giảm theo $\Delta t^2$. Như vậy là nhanh hơn nhiều so với cát tuyến về phía trước, vì sai số của cát tuyến ấy chỉ giảm theo $\Delta t$ (số hạng $\tfrac12 g\,\Delta t$ ở trên). Nhờ đó, bạn có thể lấy khoảng thời gian dài hơn mà kết quả vẫn gần với vận tốc tại thời điểm đang xét. Một cách khác là khớp một mô hình trơn với nhiều điểm, như ta sẽ làm ở @sec:measuring-g.

## Tốc độ {#sec:speed}

Đồng hồ tốc độ của ô tô chỉ cùng một số khi xe tiến với \qty{5}{km/h} và khi xe lùi với \qty{5}{km/h}. Vậy nó không chỉ vận tốc, vì vận tốc có dấu, và dấu ấy cho biết chiều chuyển động trên trục. Nó chỉ độ lớn của vận tốc, gọi là **tốc độ**, $\lvert v \rvert$. Tốc độ không bao giờ âm.

Vậy tốc độ trung bình có phải là độ lớn của vận tốc trung bình không? Không. [Tốc độ trung bình]{.idx} trên một khoảng thời gian là quãng đường đi được chia cho thời gian, $s / \Delta t$, nên nó tính cả đoạn đường quay về. Người đi bộ trên @fig:displacement-vs-distance đi hết \qty{9}{s}. Vận tốc trung bình là $\qty{3}{m} / \qty{9}{s} = \qty{0.33}{m/s}$, nhưng tốc độ trung bình là $\qty{9}{m} / \qty{9}{s} = \qty{1}{m/s}$.

## Đọc đồ thị x-t {#sec:reading-an-xt-graph}

Vận tốc là hệ số góc của tiếp tuyến, nên bạn đọc được nó trên đồ thị $x$-$t$ mà không cần công thức. Tại mỗi thời điểm, hãy nhìn tiếp tuyến.

- Tiếp tuyến đi lên về bên phải nghĩa là $v > 0$: chất điểm chuyển động về phía $x$ dương.
- Tiếp tuyến đi xuống về bên phải nghĩa là $v < 0$.
- Tiếp tuyến càng dốc thì tốc độ càng lớn.
- Tiếp tuyến nằm ngang nghĩa là $v = 0$: chất điểm đứng yên trong khoảnh khắc đó. Đây thường là một điểm quay đầu.
- Đồ thị là đường thẳng nghĩa là vận tốc không đổi.

::: example ex:cart (Một xe trên đường thử)
Một xe chuyển động trên một đường ray thẳng với vị trí $x(t) = 0{,}25\,t^3 - 3\,t^2 + 9\,t$ khi $0 \le t \le \qty{8}{s}$. Ở đây $x$ tính bằng mét và $t$ tính bằng giây; ba hệ số có đơn vị $\mathrm{m/s^3}$, $\mathrm{m/s^2}$ và $\mathrm{m/s}$. Tìm vận tốc, các thời điểm xe đứng yên, và độ dịch chuyển, quãng đường đi được, vận tốc trung bình và tốc độ trung bình trong \qty{8}{s}.

Vận tốc là đạo hàm:
$$ v(t) = \tfrac34\,t^2 - 6\,t + 9 = \tfrac34\,(t - 2)(t - 6). $$
Nó bằng không tại $t = \qty{2}{s}$ và tại $t = \qty{6}{s}$. Nó dương trước \qty{2}{s}, âm giữa \qty{2}{s} và \qty{6}{s}, và dương sau \qty{6}{s}. Các vị trí là $x(0) = 0$, $x(\qty{2}{s}) = \qty{8}{m}$, $x(\qty{6}{s}) = 0$ và $x(\qty{8}{s}) = \qty{8}{m}$. Vậy xe đi tới \qty{8}{m}, lùi \qty{8}{m} rồi lại đi tới \qty{8}{m}.

Độ dịch chuyển là $x(\qty{8}{s}) - x(0) = \qty{8}{m}$ và quãng đường đi được là $(8 + 8 + 8)\ \mathrm{m} = \qty{24}{m}$. Vận tốc trung bình là $\qty{8}{m} / \qty{8}{s} = \qty{1}{m/s}$, và tốc độ trung bình là $\qty{24}{m} / \qty{8}{s} = \qty{3}{m/s}$. @fig:reading-xt vẽ vị trí của xe.
:::

::: figure fig:reading-xt {fig=m1-01-reading-xt width=0.85}
Vị trí của xe trong @ex:cart, với các đoạn tiếp tuyến ngắn tại năm thời điểm. Hệ số góc của chúng là các vận tốc: \qty{3.75}{m/s} tại $A$, bằng không tại $B$, $-\qty{3}{m/s}$ tại $C$, bằng không tại $D$ và \qty{6.19}{m/s} tại $E$.
:::

Hãy lần theo các tiếp tuyến trên hình. Tại $B$ và $D$, tiếp tuyến nằm ngang và xe đổi chiều. Giữa hai điểm này đồ thị đi xuống, nên xe chạy lùi. Xe lùi nhanh nhất tại $C$, lúc \qty{4}{s}, nơi đồ thị dốc xuống nhiều nhất: ở đó tốc độ là \qty{3}{m/s}. @fig:speed-vs-velocity vẽ vận tốc và tốc độ của chính chiếc xe này. Muốn có đồ thị tốc độ, ta lật phần âm của đồ thị vận tốc lên trên.

::: figure fig:speed-vs-velocity {fig=m1-01-speed-vs-velocity width=0.85}
Xe trong @ex:cart. (a) Vận tốc $v(t)$ âm giữa \qty{2}{s} và \qty{6}{s}, khi xe đang lùi. (b) Tốc độ $\lvert v(t) \rvert$ không bao giờ âm; nó bằng không tại hai điểm quay đầu.
:::

::: check chk:velocity
1. Một ô tô đi \qty{30}{km} về phía bắc trong 20 phút rồi \qty{10}{km} về phía nam trong 10 phút. Chọn chiều dương hướng về phía bắc. Tìm vận tốc trung bình và tốc độ trung bình của xe trong 30 phút đó, theo km/h.
2. Một chất điểm có vị trí $x(t) = 4t - t^2$, với $x$ tính bằng mét và $t$ tính bằng giây. Tìm vận tốc của nó lúc \qty{1}{s} và lúc \qty{3}{s}. Khi nào nó đứng yên?
3. Từ bảng ở @sec:position-and-time, tìm vận tốc trung bình của Bolt từ mốc \qty{50}{m} đến mốc \qty{100}{m}.
4. Dùng sai phân trung tâm với $\Delta t = \qty{0.1}{s}$ để tìm vận tốc của quả bóng rơi lúc \qty{0.30}{s}. So sánh với giá trị trung bình trên khoảng ngay sau thời điểm đó, cho trong bảng.
:::
