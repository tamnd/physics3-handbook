---
title: Vận tốc
source: content/M1-mechanics/01-describing-motion/02-velocity.md
source_hash: "f61191bf"
translator: agent:m1ch01
reviewed_by: ""
---

Bolt mất \qty{1.88}{s} cho \qty{10}{m} đầu tiên của cuộc đua, và \qty{0.81}{s} cho \qty{10}{m} từ mốc \qty{60}{m} đến mốc \qty{70}{m}. Trong khoảng thứ hai anh chạy nhanh hơn. "Nhanh đến mức nào" là phép so sánh một độ dịch chuyển với thời gian để thực hiện nó, và mục này làm cho phép so sánh đó chính xác. Mục này làm việc đó hai lần: trước hết trên một khoảng thời gian, sau đó tại một thời điểm.

## Vận tốc trung bình {#sec:average-velocity}

::: definition def:average-velocity (Vận tốc trung bình)
Một chất điểm có vị trí $x_1$ tại thời điểm $t_1$ và vị trí $x_2$ tại một thời điểm sau đó $t_2$. Vận tốc trung bình của nó trong khoảng thời gian này là
$$ \bar v = \frac{\Delta x}{\Delta t} = \frac{x_2 - x_1}{t_2 - t_1}. $$ {#eq:average-velocity}
Đơn vị SI là mét trên giây (m/s).
:::

Dấu gạch ngang trên $v$ chỉ một giá trị trung bình trên một khoảng thời gian. [Vận tốc trung bình]{.idx} có dấu, đó là dấu của $\Delta x$. Một chất điểm chuyển động về phía $x$ âm có vận tốc trung bình âm.

Vận tốc trung bình có một hình ảnh. Đánh dấu hai điểm $(t_1, x_1)$ và $(t_2, x_2)$ trên đồ thị $x$ theo $t$, rồi vẽ đường thẳng đi qua chúng. Đường thẳng này là một [cát tuyến]{.idx}. Nó đi lên một đoạn $\Delta x$ khi đi ngang một đoạn $\Delta t$, nên hệ số góc của nó là $\Delta x / \Delta t$. Vận tốc trung bình là hệ số góc của cát tuyến, như trên @fig:secant-slope.

::: figure fig:secant-slope {fig=m1-01-secant-slope width=0.8}
Quãng đường rơi của quả bóng trên @fig:opening-strobe theo thời gian. Cát tuyến từ $P$ lúc \qty{0.10}{s} đến $Q$ lúc \qty{0.40}{s} đi lên $\Delta d = \qty{0.736}{m}$ trong $\Delta t = \qty{0.30}{s}$. Hệ số góc của nó, \qty{2.45}{m/s}, là vận tốc trung bình của quả bóng trong khoảng thời gian này.
:::

Với quả bóng rơi, ta dùng quãng đường rơi $d$, đo hướng xuống từ điểm thả, làm vị trí. Thước trên @fig:opening-strobe cho $d = \qty{4.9}{cm}$ lúc \qty{0.10}{s} và $d = \qty{78.5}{cm}$ lúc \qty{0.40}{s}. Vận tốc trung bình trong khoảng này là $\qty{0.736}{m} / \qty{0.30}{s} = \qty{2.45}{m/s}$.

::: example ex:bolt-intervals (Vận tốc của Bolt trên 10 m)
Tìm vận tốc trung bình của Bolt trên \qty{10}{m} đầu tiên và trên \qty{10}{m} từ mốc \qty{60}{m} đến mốc \qty{70}{m}. Dùng các thời điểm ở @sec:position-and-time và độ bất định \qty{0.02}{s} của chúng.

Với \qty{10}{m} đầu, chuyển động bắt đầu lúc Bolt phản ứng, \qty{0.146}{s} sau tiếng súng, và kết thúc lúc \qty{1.88}{s}. Vậy $\Delta t = \qty{1.88}{s} - \qty{0.146}{s} = \qty{1.734}{s}$ và $\bar v = \qty{10}{m} / \qty{1.734}{s} = \qty{5.77}{m/s}$.

Từ \qty{60}{m} đến \qty{70}{m}, $\Delta t = \qty{7.10}{s} - \qty{6.29}{s} = \qty{0.81}{s}$ và $\bar v = \qty{10}{m} / \qty{0.81}{s} = \qty{12.35}{m/s}$.

Mỗi thời điểm có độ bất định \qty{0.02}{s}. Trong hiệu của hai thời điểm, hai sai số độc lập cộng lại thành $\sqrt{0{,}02^2 + 0{,}02^2}\ \mathrm{s} = \qty{0.028}{s}$. Đó là 3,5 phần trăm của \qty{0.81}{s}, nên $\bar v$ cũng có độ bất định 3,5 phần trăm: $\bar v = 12{,}3 \pm 0{,}4\ \mathrm{m/s}$. Thời gian phản ứng được đo chính xác đến mili giây, nên khoảng đầu tiên chỉ chịu sai số của một thời điểm: $\bar v = 5{,}77 \pm 0{,}07\ \mathrm{m/s}$.
:::

@fig:bolt-velocity cho vận tốc trung bình trên mỗi đoạn \qty{10}{m} của cuộc đua. Trên cả cuộc đua tính từ tiếng súng, vận tốc trung bình của Bolt là $\qty{100}{m} / \qty{9.58}{s} = \qty{10.4}{m/s}$. Không đoạn \qty{10}{m} nào có vận tốc này: giá trị trung bình che đi một lúc xuất phát chậm và một quãng giữa nhanh. Trong \qty{40}{m} cuối, các giá trị không thay đổi khi kể đến vạch sai số của chúng.

::: figure fig:bolt-velocity {fig=m1-01-bolt-velocity width=0.85}
Vận tốc trung bình của Bolt trên mỗi đoạn \qty{10}{m} của cuộc đua, từ số liệu của @fig:bolt-positions. Mỗi cột trải trên khoảng thời gian của một đoạn, tính từ lúc anh bắt đầu chuyển động. Các vạch sai số đến từ độ bất định \qty{0.02}{s} của mỗi thời điểm. Đoạn nhanh nhất là từ \qty{60}{m} đến \qty{70}{m}, với \qty{12.3}{m/s}.
:::

## Vận tốc tại một thời điểm {#sec:velocity-at-an-instant}

Đồng hồ tốc độ của ô tô cho một con số tại mỗi thời điểm, không phải giá trị trung bình trên \qty{10}{m}. Để có vận tốc tại một thời điểm, hãy lấy trung bình trên những khoảng thời gian ngày càng ngắn. Một danh sách số liệu dừng bạn lại ở bước thời gian của nó, nên ta dùng một mô hình. Các vị trí của quả bóng rơi trên @fig:opening-strobe tuân theo quy luật
$$ d(t) = \tfrac12 g t^2, $$ {#eq:fall-distance}
với $g = \qty{9.81}{m/s^2}$. Bạn có thể kiểm tra quy luật trên thước: tại $t = \qty{0.45}{s}$ nó cho $\tfrac12 \times \const{g} \times (\qty{0.45}{s})^2 = \qty{0.993}{m}$, đúng ảnh cuối cùng. @sec:constant-acceleration cho thấy quy luật này từ đâu mà có.

Cố định thời điểm $t = \qty{0.30}{s}$, ứng với điểm $P$. Lấy vận tốc trung bình từ $t$ đến $t + \Delta t$ với $\Delta t$ ngày càng nhỏ:

| $\Delta t$ (s) | $d(t + \Delta t) - d(t)$ (m) | $\bar v$ (m/s) |
| --- | --- | --- |
| 0,1 | 0,34335 | 3,4335 |
| 0,01 | 0,0299205 | 2,99205 |
| 0,001 | 0,0029479 | 2,9479 |
| 0,0001 | 0,00029435 | 2,9435 |

Các giá trị trung bình giảm dần về \qty{2.943}{m/s}. Đại số cho biết vì sao. Với @eq:fall-distance,
$$ d(t + \Delta t) - d(t) = \tfrac12 g \left( t^2 + 2t\,\Delta t + \Delta t^2 \right) - \tfrac12 g t^2 = g t\,\Delta t + \tfrac12 g\,\Delta t^2, $$
nên vận tốc trung bình trong khoảng thời gian đó là
$$ \bar v = g t + \tfrac12 g\,\Delta t. $$
Số hạng thứ hai bằng $\qty{4.905}{m/s^2} \times \Delta t$, và nó dần về không cùng với $\Delta t$. Phần còn lại là $g t = \const{g} \times \qty{0.30}{s} = \qty{2.943}{m/s}$. Con số này là vận tốc của quả bóng tại thời điểm \qty{0.30}{s}.

::: definition def:velocity (Vận tốc)
**Vận tốc** của một chất điểm tại thời điểm $t$ là giới hạn của vận tốc trung bình trên khoảng thời gian từ $t$ đến $t + \Delta t$ khi $\Delta t$ dần về không:
$$ v(t) = \lim_{\Delta t \to 0} \frac{x(t + \Delta t) - x(t)}{\Delta t} = \frac{\mathrm{d}x}{\mathrm{d}t}. $$ {#eq:velocity}
Vận tốc là đạo hàm của vị trí theo thời gian. Đơn vị SI của nó là mét trên giây.
:::

Đây là đạo hàm trong math3:N1, Chương 7, với $t$ thay cho biến và $x$ thay cho hàm số. Mỗi quy tắc tính đạo hàm giờ là một quy tắc của chuyển động. Đạo hàm của $\tfrac12 g t^2$ là $g t$, nên quả bóng rơi có vận tốc $v = g t$ tại mỗi thời điểm.

Giới hạn này cũng có một hình ảnh. Khi $\Delta t$ nhỏ dần, điểm thứ hai của cát tuyến trượt dọc đường cong về phía $P$. Cát tuyến quay, và hệ số góc của nó dừng lại ở một giá trị. Đường thẳng mà nó dừng lại là [tiếp tuyến]{.idx} tại $P$. Vận tốc tại một thời điểm là hệ số góc của tiếp tuyến với đồ thị $x$-$t$ tại thời điểm đó. @fig:secant-to-tangent vẽ ba cát tuyến đang tiến dần về tiếp tuyến.

::: figure fig:secant-to-tangent {fig=m1-01-secant-to-tangent width=0.8 interactive=secant-to-tangent}
Các cát tuyến từ $P$, tại $t = \qty{0.30}{s}$, đến các điểm muộn hơn \qty{0.15}{s}, \qty{0.10}{s} và \qty{0.05}{s}. Hệ số góc của chúng là \qty{3.68}{m/s}, \qty{3.43}{m/s} và \qty{3.19}{m/s}. Khi $\Delta t$ dần về không, chúng tiến sát tiếp tuyến tại $P$, có hệ số góc \qty{2.94}{m/s}. Trên trang web, bạn kéo $\Delta t$ về không và đọc hệ số góc.
:::

Với một danh sách số liệu, bạn không thể cho $\Delta t$ dần về không. Khoảng thời gian nhỏ nhất là bước thời gian của bản ghi, và một khoảng ngắn làm sai số lớn lên. Trong @ex:bolt-intervals, sai số \qty{0.028}{s} trên khoảng \qty{0.81}{s} cho 3,5 phần trăm. Trên một đoạn \qty{1}{m}, khoảng \qty{0.08}{s} với Bolt, cùng sai số đó sẽ cho khoảng 35 phần trăm. Có hai ý tưởng giúp ích. Ý tưởng thứ nhất là [sai phân trung tâm]{.idx}, giá trị trung bình trên khoảng từ $t - \Delta t$ đến $t + \Delta t$:
$$ v(t) \approx \frac{x(t + \Delta t) - x(t - \Delta t)}{2\,\Delta t}. $$ {#eq:central-difference}
Với quả bóng rơi, nó cho đúng $g t$ với mọi $\Delta t$, không có sai số nào, vì các số hạng chứa $\Delta t^2$ triệt tiêu nhau. Với các chuyển động khác, sai số của nó giảm theo $\Delta t^2$, nhanh hơn nhiều so với sai số của cát tuyến về phía trước, vốn chỉ giảm theo $\Delta t$ (số hạng $\tfrac12 g\,\Delta t$ ở trên). Ý tưởng thứ hai là khớp một mô hình trơn với nhiều điểm, và @sec:measuring-g dùng ý tưởng đó.

## Tốc độ {#sec:speed}

Vận tốc có dấu, cho biết chiều chuyển động dọc theo trục. Độ lớn của nó là **tốc độ**, $\lvert v \rvert$. Đồng hồ tốc độ của ô tô chỉ tốc độ, và nó chỉ cùng một số khi xe tiến với \qty{5}{km/h} và khi xe lùi với \qty{5}{km/h}. Tốc độ không bao giờ âm.

[Tốc độ trung bình]{.idx} trên một khoảng thời gian là quãng đường đi được chia cho thời gian, $s / \Delta t$. Nó không phải là độ lớn của vận tốc trung bình. Người đi bộ trên @fig:displacement-vs-distance mất \qty{9}{s} cho cả lần đi. Vận tốc trung bình là $\qty{3}{m} / \qty{9}{s} = \qty{0.33}{m/s}$ còn tốc độ trung bình là $\qty{9}{m} / \qty{9}{s} = \qty{1}{m/s}$.

## Đọc đồ thị x-t {#sec:reading-an-xt-graph}

Bạn có thể đọc vận tốc trên đồ thị $x$-$t$ mà không cần công thức. Tại mỗi thời điểm, hãy nhìn tiếp tuyến.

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

Trên hình, các tiếp tuyến cho thấy ngay vận tốc. Tại $B$ và $D$ tiếp tuyến nằm ngang và xe quay đầu. Giữa hai điểm này đồ thị đi xuống, nên xe chuyển động lùi. Tại $C$, lúc \qty{4}{s}, đồ thị dốc xuống nhiều nhất: xe lùi nhanh nhất, với tốc độ \qty{3}{m/s}. @fig:speed-vs-velocity vẽ vận tốc và tốc độ của cùng chiếc xe. Tốc độ là vận tốc với phần âm được lật lên trên.

::: figure fig:speed-vs-velocity {fig=m1-01-speed-vs-velocity width=0.85}
Xe trong @ex:cart. (a) Vận tốc $v(t)$ âm giữa \qty{2}{s} và \qty{6}{s}, khi xe đang lùi. (b) Tốc độ $\lvert v(t) \rvert$ không bao giờ âm; nó bằng không tại hai điểm quay đầu.
:::

::: check chk:velocity
1. Một ô tô đi \qty{30}{km} về phía bắc trong 20 phút rồi \qty{10}{km} về phía nam trong 10 phút. Chọn chiều dương hướng về phía bắc. Tìm vận tốc trung bình và tốc độ trung bình của xe trong 30 phút đó, theo km/h.
2. Một chất điểm có vị trí $x(t) = 4t - t^2$, với $x$ tính bằng mét và $t$ tính bằng giây. Tìm vận tốc của nó lúc \qty{1}{s} và lúc \qty{3}{s}. Khi nào nó đứng yên?
3. Từ bảng ở @sec:position-and-time, tìm vận tốc trung bình của Bolt từ mốc \qty{50}{m} đến mốc \qty{100}{m}.
4. Dùng sai phân trung tâm với $\Delta t = \qty{0.1}{s}$ để tìm vận tốc của quả bóng rơi lúc \qty{0.30}{s}. So sánh với giá trị trung bình về phía trước trong bảng.
:::
