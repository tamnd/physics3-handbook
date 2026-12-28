---
title: Nguyên lí Hamilton
source: content/M3-analytical-mechanics/03-hamiltons-principle/02-act-principle.md
source_hash: "a37646ed"
translator: agent:m1ch12
reviewed_by: ""
---

Cú ném của @sec:act-action có tác dụng dừng tại đường đi thật của nó, và không ở đâu khác trong họ đường đi. Đó có phải là may mắn, một tính chất của quả bóng trong trọng trường đều? Hay mọi hệ có hàm Lagrange đều chọn đường đi theo cách này? Mục này uốn một đường đi tổng quát, tìm biến thiên bậc nhất của tác dụng của nó, và rút ra phương trình Lagrange từ đòi hỏi biến thiên này bằng không.

## Đường đi có hai đầu cố định

Xét một hệ có một tọa độ $q$ và một đường đi $q(t)$ từ $t_1$ đến $t_2$. Uốn nó thành đường đi $q(t) + \varepsilon\eta(t)$, trong đó $\eta$ là một hàm trơn bất kì với

$$ \eta(t_1) = \eta(t_2) = 0 , $$ {#eq:act-fixed-ends}

và $\varepsilon$ là một số nhỏ (@fig:act-variation). Mọi đường đi bị uốn đều rời cùng một chỗ vào cùng một lúc và đến cùng một chỗ vào cùng một lúc. Với một $\eta$ cố định, tác dụng của đường đi bị uốn là một hàm $S(\varepsilon)$ của một số. Đường đi $q(t)$ làm tác dụng dừng nếu $\mathrm{d}S/\mathrm{d}\varepsilon = 0$ tại $\varepsilon = 0$, với mọi $\eta$ giữ nguyên hai đầu. Biến thiên bậc nhất $\delta S = \varepsilon\,(\mathrm{d}S/\mathrm{d}\varepsilon)$ tại $\varepsilon = 0$ là biến phân bậc nhất của tác dụng.

::: figure fig:act-variation {fig=m3-03-variation width=0.75}
Một đường đi $q(t)$ (đậm) và một đường đi bị uốn $q(t) + \varepsilon\eta(t)$ (xám) giữa cùng hai đầu, tại $t_1$ và $t_2$. Bên dưới là độ uốn $\eta(t)$, bằng không ở cả hai đầu.
:::

## Từ tác dụng đến phương trình Lagrange

Biến phân bậc nhất có một dạng đúng với mọi hàm Lagrange. Phép suy dẫn là phép suy dẫn của F4, Chương 13 cho tích phân của một hàm bất kì của một đường cong và độ dốc của nó.

::: derivation der:act-euler-lagrange (Phương trình Lagrange từ tác dụng dừng)
Dọc theo đường đi bị uốn, $\mathcal{L}$ là $\mathcal{L}(q + \varepsilon\eta, \dot q + \varepsilon\dot\eta, t)$. Lấy đạo hàm tác dụng theo $\varepsilon$ dưới dấu tích phân, và đặt $\varepsilon = 0$:
$$ \frac{\mathrm{d}S}{\mathrm{d}\varepsilon}\Big|_0 = \int_{t_1}^{t_2} \Bigl(\frac{\partial\mathcal{L}}{\partial q}\,\eta + \frac{\partial\mathcal{L}}{\partial\dot q}\,\dot\eta\Bigr)\,\mathrm{d}t . $$
Lấy tích phân từng phần số hạng thứ hai:
$$ \int_{t_1}^{t_2} \frac{\partial\mathcal{L}}{\partial\dot q}\,\dot\eta\,\mathrm{d}t = \Bigl[\frac{\partial\mathcal{L}}{\partial\dot q}\,\eta\Bigr]_{t_1}^{t_2} - \int_{t_1}^{t_2} \frac{\mathrm{d}}{\mathrm{d}t}\frac{\partial\mathcal{L}}{\partial\dot q}\,\eta\,\mathrm{d}t . $$
Biểu thức trong ngoặc vuông bằng không theo @eq:act-fixed-ends. Vậy
$$ \delta S = \varepsilon\int_{t_1}^{t_2} \Bigl(\frac{\partial\mathcal{L}}{\partial q} - \frac{\mathrm{d}}{\mathrm{d}t}\frac{\partial\mathcal{L}}{\partial\dot q}\Bigr)\,\eta\,\mathrm{d}t . $$ {#eq:act-first-variation}
Biểu thức này phải triệt tiêu với mọi $\eta$. Giả sử biểu thức trong ngoặc dương tại một thời điểm $t_0$ nào đó. Khi đó nó dương trên một khoảng ngắn quanh $t_0$. Một bướu $\eta$ dương trên khoảng đó và bằng không bên ngoài cho $\delta S > 0$ (@fig:act-bump). Vậy biểu thức trong ngoặc bằng không tại mọi thời điểm, và
$$ \frac{\mathrm{d}}{\mathrm{d}t}\frac{\partial\mathcal{L}}{\partial\dot q} - \frac{\partial\mathcal{L}}{\partial q} = 0 . $$
Bước từ "bằng không với mọi $\eta$" đến "biểu thức trong ngoặc bằng không" là bổ đề cơ bản của phép tính biến phân.
:::

::: figure fig:act-bump {fig=m3-03-bump width=0.75}
Vì sao biểu thức trong ngoặc của @eq:act-first-variation phải bằng không ở mọi nơi. Giả sử nó dương gần thời điểm $t_0$ (đường cong trên). Khi đó bướu $\eta$ dương ở đó và bằng không ở chỗ khác (đường cong dưới) cho một $\delta S$ dương.
:::

Kết quả là phương trình Lagrange, @eq:lag-euler-lagrange, mà Chương 2 đã rút ra từ nguyên lí d'Alembert. Một hệ holonom có $n$ tọa độ suy rộng độc lập có $n$ độ uốn $\eta_j(t)$. Chúng độc lập, vì có thể uốn mỗi tọa độ mà không động đến các tọa độ khác. Vậy mỗi biểu thức trong ngoặc tự nó bằng không, và $n$ phương trình của @eq:lag-euler-lagrange suy ra.

::: definition def:act-hamilton (Nguyên lí Hamilton)
**Nguyên lí Hamilton**: xét tất cả các đường đi $q_j(t)$ rời những chỗ cho trước tại thời điểm $t_1$ và đến những chỗ cho trước tại thời điểm $t_2$. Chuyển động của hệ theo đường đi có tác dụng dừng. Với một hệ holonom có các lực sinh ra từ một thế năng, nó nói cùng điều với phương trình Lagrange.
:::

Bằng kí hiệu, với hai đầu của @eq:act-fixed-ends,

$$ \delta S = \delta\int_{t_1}^{t_2} \mathcal{L}\,\mathrm{d}t = 0 . $$ {#eq:act-hamilton}

## Một đường đi sai làm tác dụng đổi ở bậc nhất

@eq:act-first-variation cho độ dốc của tác dụng tại một đường đi bất kì, thật hay không. Tại một đường đi sai, biểu thức trong ngoặc khác không, và hầu hết các độ uốn làm tác dụng đổi ở bậc nhất.

::: example ex:act-first-order (Độ dốc của tác dụng tại một đường đi sai)
*Bài toán.* Xét các đường đi $z_a$ của @ex:act-throw. Tìm biến thiên bậc nhất của tác dụng với độ uốn $\eta = \sin(\pi t/T)$, và tính nó với $a = 0{,}5$ và một độ uốn $\varepsilon = \qty{1.0}{cm}$.

*Lời giải.* Với độ cao, $\partial\mathcal{L}/\partial z = -mg$ và $\frac{\mathrm{d}}{\mathrm{d}t}(\partial\mathcal{L}/\partial\dot z) = m\ddot z_a = -amg$. Biểu thức trong ngoặc của @eq:act-first-variation là $-(1 - a)\,mg$ tại mọi thời điểm. Tích phân của $\sin(\pi t/T)$ trên cú ném là $2T/\pi$, nên

$$ \delta S = -(1 - a)\,\frac{2mgT}{\pi}\,\varepsilon . $$ {#eq:act-first-order}

Thừa số $2mgT/\pi$ là \qty{0.937}{J.s/m}. Với $a = 0{,}5$ một độ uốn \qty{1.0}{cm} hướng lên làm tác dụng giảm \qty{0.0047}{J.s}.

*Kiểm tra.* Một độ uốn hướng lên làm cung thấp giống đường đi thật hơn, nên nó phải làm giảm $S$, và đúng vậy. Với $a = 1$ độ dốc bằng không với độ uốn này và với mọi độ uốn khác, như @sec:act-action đã thấy. Với $a = 2$ dấu đổi, và một độ uốn hướng lên làm tăng $S$.
:::

Vậy một đường đi sai có một độ dốc trong không gian các đường đi, còn đường đi thật thì không. Định luật II Newton cho độ cao là phát biểu rằng biểu thức trong ngoặc $-mg - m\ddot z$ bằng không.

## Hai đầu thay cho một điểm xuất phát

Các định luật Newton và phương trình Lagrange cần một điểm xuất phát: vị trí và vận tốc tại một thời điểm. Nguyên lí Hamilton thay vào đó cần hai vị trí tại hai thời điểm. Mỗi cách cho hai số với mỗi tọa độ, đủ để xác định một nghiệm của một phương trình bậc hai. Với cú ném, hai bàn tay và thời gian một giây xác định vận tốc ban đầu: \qty{4.0}{m/s} theo phương ngang và \qty{4.91}{m/s} hướng lên.

Hai cách đặt những câu hỏi khác nhau về cùng một chuyển động. Newton hỏi một quả bóng đi đâu từ một điểm xuất phát cho trước. Hamilton hỏi một quả bóng đi từ đây đến đó trong một thời gian cho trước bằng cách nào. Quả bóng không biết trước điểm cuối của nó. Nguyên lí chỉ chọn, trong tất cả các đường đi có hai đầu ấy, đường đi tuân theo các định luật Newton tại mỗi thời điểm. Thường thì chỉ một đường đi có hai đầu ấy. @sec:act-minimum gặp một trường hợp có nhiều đường, ở cuối nửa chu kì của một dao động tử.

## Một con số, mọi tọa độ

Tác dụng là tích phân theo thời gian của một con số, $\mathcal{L}$. Giá trị của nó với một chuyển động cho trước không phụ thuộc vào các tọa độ dùng để gọi tên các vị trí. Vậy một đường đi làm tác dụng dừng thì làm như vậy trong mọi tọa độ. Phương trình Lagrange đúng trong tất cả các tọa độ ấy, không cần đổi các gia tốc từ hệ này sang hệ khác. Chương 2 cần @eq:lag-dots và @eq:lag-swap cho việc này. Ở đây ta có nó miễn phí. @ex:lag-polar là một ví dụ: số hạng $r\dot\phi^2$ của một hạt tự do trong tọa độ cực đến từ $\partial\mathcal{L}/\partial r$, không cần lấy đạo hàm vectơ đơn vị nào.

Nguyên lí còn vươn ra ngoài các hạt. Chương 14 viết tác dụng của một sợi dây như một tích phân theo chiều dài và thời gian, và rút ra từ đó phương trình sóng của M2. Các nguyên lí cùng dạng đúng cho hạt, cho trường và, với thời gian thay cho tác dụng, cho ánh sáng.

::: check chk:act-principle
1. Vì sao độ uốn $\eta$ phải bằng không ở cả hai đầu? Số hạng nào của phép suy dẫn sẽ còn lại nếu không như vậy?
2. Áp dụng @eq:act-first-variation cho $\mathcal{L} = \tfrac12 m\dot x^2 - \tfrac12 kx^2$, và tìm phương trình chuyển động.
3. Dùng @eq:act-first-order để tìm $\delta S$ với đường đi $a = 2$ và một độ uốn \qty{1.0}{cm} hướng lên.
4. Một quả bóng rời một bàn tay và đến một bàn tay khác cách \qty{6.0}{m} ở cùng độ cao sau \qty{1.2}{s}. Tìm vận tốc ban đầu mà hai đầu xác định.
:::
