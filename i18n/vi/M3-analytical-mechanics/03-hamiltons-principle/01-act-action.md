---
title: Tác dụng của một đường đi
source: content/M3-analytical-mechanics/03-hamiltons-principle/01-act-action.md
source_hash: "0b4addd1"
translator: agent:m1ch12
reviewed_by: ""
---

Một quả bóng được ném có thể đi theo nhiều đường cong từ tay bạn đến tay một người bạn trong một giây. Phương trình Lagrange chọn một trong số đó bằng cách xét lần lượt từng thời điểm. Có cách nào đánh giá cả một đường cong cùng lúc, để đường thật nổi bật lên không? Mục này gán cho mỗi đường đi một con số, tác dụng của nó, và tính con số đó cho một cú ném và cho các đường đi gần nó.

## Một con số cho mỗi đường đi

Xét một hệ có hàm Lagrange $\mathcal{L}(q, \dot q, t)$ của Chương 2. Một đường đi là một cách chọn bất kì các tọa độ như hàm của thời gian, $q(t)$, từ thời điểm $t_1$ đến thời điểm $t_2$. Nó không cần tuân theo định luật chuyển động nào. Dọc theo nó các tốc độ $\dot q(t)$ suy ra từ chính đường đi, nên $\mathcal{L}$ là một hàm đã biết của thời gian. **Tác dụng** của đường đi là tích phân

$$ S = \int_{t_1}^{t_2} \mathcal{L}(q, \dot q, t)\,\mathrm{d}t . $$ {#eq:act-action}

Mỗi đường đi nhận một con số. Một hàm biến cả một hàm thành một con số là một phiếm hàm, theo ngôn ngữ của F4, Chương 13. Đơn vị của tác dụng là jun giây, cũng là $\mathrm{kg\,m^2/s}$, đơn vị của mômen động lượng. Vì $\mathcal{L} = K - U$, tác dụng tăng ở nơi đường đi nhanh và giảm ở nơi nó cao.

## Tác dụng của một cú ném

Cú ném của @fig:act-opening là một phép thử công bằng. Đường đi thật của nó đã biết từ M1, nên tác dụng của mọi đường đi khác có thể đem so với nó.

::: example ex:act-throw (Tác dụng của một cú ném)
*Bài toán.* Một quả bóng \qty{0.15}{kg} đi từ một bàn tay đến một bàn tay khác cách \qty{4.0}{m}, ở cùng độ cao, trong $T = \qty{1.0}{s}$. Hãy so sánh tác dụng của các đường đi $z_a(t) = a\,\tfrac12 g\,t(T - t)$ với $a = 0$, $0{,}5$, $1$, $1{,}5$ và $2$, với $x = v_x t$ trong mỗi đường.

*Lời giải.* Đường đi thật là $a = 1$. Theo @eq:projectile-position nó bắt đầu đi lên với $\tfrac12 gT = \qty{4.91}{m/s}$ và lên tới $gT^2/8 = \qty{1.23}{m}$. Dọc theo mọi đường đi $\dot x = v_x = \qty{4.0}{m/s}$ và $\dot z_a = a\,\tfrac12 g\,(T - 2t)$. Với $\mathcal{L} = \tfrac12 m(\dot x^2 + \dot z^2) - mgz$, các tích phân của @chk:act-ready cho

$$ S(a) = \tfrac12 m v_x^2 T + \frac{m g^2 T^3}{24}\,(a^2 - 2a) . $$ {#eq:act-throw}

Số hạng đầu là \qty{1.20}{J.s} và thừa số $mg^2T^3/24$ là \qty{0.601}{J.s}. Vậy đường thẳng, $a = 0$, có $S = \qty{1.20}{J.s}$. Các cung với $a = 0{,}5$ và $a = 1{,}5$ có \qty{0.749}{J.s}. Đường đi thật có \qty{0.599}{J.s}, và cung với $a = 2$ lại có \qty{1.20}{J.s}.

*Kiểm tra.* Đơn vị của $mg^2T^3$ là $\mathrm{kg\,(m/s^2)^2\,s^3} = \mathrm{kg\,m^2/s}$, một jun giây. @eq:act-throw bằng $S(1) + (mg^2T^3/24)(a - 1)^2$, một parabol theo $a$ có điểm thấp nhất tại đường đi thật.
:::

::: figure fig:act-family {fig=m3-03-family width=1}
Các đường đi của @ex:act-throw. (a) Các đường đi $z_a(t)$ giữa hai bàn tay với $a = 0$, $0{,}5$, $1$, $1{,}5$ và $2$; đường đi thật $a = 1$ được vẽ đậm. (b) Tác dụng của mỗi đường đi theo $a$, từ @eq:act-throw: một parabol có điểm thấp nhất là đường đi thật.
:::

Điều này trả lời câu hỏi của @fig:act-predict. Đường thẳng và cung cao hòa nhau ở \qty{1.20}{J.s}, và cung thấp có ít hơn, \qty{0.749}{J.s}. Đường đi thật, mà hình không vẽ, có ít hơn cả ba. Đường ngắn nhất trong không gian không phải là đường có tác dụng nhỏ nhất, vì tác dụng cân nhắc thời gian, tốc độ và độ cao, chứ không phải độ dài.

## Tác dụng đến từ đâu

Tác dụng của một đường đi là diện tích dưới đồ thị của $\mathcal{L}$ theo thời gian, với các phần dưới số không được tính là âm (@fig:act-integrand). Dọc theo cú ném thật, quả bóng nhanh và thấp gần hai bàn tay, nên $\mathcal{L}$ lớn ở đó. Gần đỉnh nó chậm và cao, và $\mathcal{L}$ xuống dưới số không.

::: figure fig:act-integrand {fig=m3-03-integrand width=0.8}
Động năng $K$, thế năng $U$ và hàm Lagrange $\mathcal{L} = K - U$ dọc theo cú ném thật của @ex:act-throw, theo thời gian. Tác dụng là diện tích tô màu dưới $\mathcal{L}$: phần trên số không trừ phần dưới nó, tổng cộng \qty{0.599}{J.s}.
:::

Hai số hạng kéo ngược nhau. Một cung cao hơn ở lâu hơn nơi $U$ lớn, điều đó làm giảm tác dụng. Nhưng để lên cao hơn trong cùng một giây quả bóng phải đi nhanh hơn, điều đó làm tăng nó. Dọc theo đường đi thật, tích phân của $K$ là \qty{1.80}{J.s} và tích phân của $U$ là \qty{1.20}{J.s}. Uốn đường đi theo hướng nào cũng phá vỡ sự cân bằng này và làm tăng $S$.

## Uốn đường đi thật

Họ đường đi của @ex:act-throw kéo giãn đường đi thật lên và xuống. Một độ uốn tổng quát cộng một đường cong bất kì $\eta(t)$ vào độ cao, với $\eta = 0$ ở cả hai đầu. Quả bóng vẫn rời tay và đến tay đúng giờ. Với cú ném, $\mathcal{L}$ là bậc hai theo $\dot z$ và không có lũy thừa nào của $z$ cao hơn bậc nhất. Vậy độ biến thiên của tác dụng là chính xác:

$$ S[z + \eta] = S[z] + \int_0^T \bigl(m\dot z\dot\eta - mg\eta\bigr)\,\mathrm{d}t + \tfrac12 m\int_0^T \dot\eta^2\,\mathrm{d}t . $$ {#eq:act-throw-bend}

Lấy tích phân từng phần số hạng đầu ở giữa. Phần ở hai đầu chứa $\eta(0)$ và $\eta(T)$, vốn bằng không, nên tích phân ở giữa là $-\int_0^T m(\ddot z + g)\,\eta\,\mathrm{d}t$. Dọc theo đường đi thật $\ddot z = -g$, và số hạng này bằng không với mọi độ uốn. Phần còn lại là $\tfrac12 m\int\dot\eta^2\,\mathrm{d}t$, dương với mọi độ uốn khác không.

::: example ex:act-sine-bend (Một độ uốn hình sin)
*Bài toán.* Uốn cú ném thật của @ex:act-throw bởi $\eta = \varepsilon\sin(\pi t/T)$. Tìm độ biến thiên của tác dụng với $\varepsilon = \qty{0.10}{m}$ và $\varepsilon = \qty{0.50}{m}$.

*Lời giải.* Ở đây $\dot\eta = (\pi\varepsilon/T)\cos(\pi t/T)$, và tích phân của $\cos^2$ trên cú ném là $T/2$. Vậy

$$ S - S_\mathrm{true} = \tfrac12 m\,\frac{\pi^2\varepsilon^2}{T^2}\,\frac{T}{2} = \frac{\pi^2 m\varepsilon^2}{4T} . $$ {#eq:act-sine-bend}

Với $m = \qty{0.15}{kg}$ và $T = \qty{1.0}{s}$ thừa số $\pi^2 m/(4T)$ là \qty{0.370}{J.s/m^2}. Một độ uốn \qty{0.10}{m} làm tác dụng tăng \qty{0.0037}{J.s}, chưa tới một phần trăm của $S$. Một độ uốn \qty{0.50}{m} làm nó tăng \qty{0.093}{J.s}.

*Kiểm tra.* Một độ uốn lớn gấp mười lần làm tác dụng tăng gấp một trăm lần: độ biến thiên tỉ lệ với $\varepsilon^2$. Đơn vị của $m\varepsilon^2/T$ là $\mathrm{kg\,m^2/s}$, một jun giây.
:::

::: figure fig:act-bend {fig=m3-03-bend interactive=act-paths width=1}
Uốn cú ném thật bởi $\eta = \varepsilon\sin(\pi t/T)$. (a) Đường đi thật vẽ đậm, và các đường đi uốn lên và xuống $\varepsilon = \qty{0.5}{m}$ vẽ màu xám; hai đầu vẫn ở hai bàn tay. (b) Độ tăng của tác dụng theo $\varepsilon$, từ @eq:act-sine-bend: một parabol không có độ dốc tại $\varepsilon = 0$.
:::

Đây là sự kiện chính của chương. Một thay đổi bậc nhất theo $\varepsilon$ của đường đi chỉ làm tác dụng đổi ở bậc hai (@fig:act-bend). Điều tương tự xảy ra với một hàm trơn $f(x)$ tại điểm thấp nhất $x_0$ của nó: ở đó $f'(x_0) = 0$, và $f$ tăng như $\tfrac12 f''(x_0)\,\delta x^2$. Một đường đi tại đó tác dụng không có biến thiên bậc nhất là một đường đi có tác dụng dừng. @sec:act-principle cho thấy đường đi thật của mọi hệ có hàm Lagrange đều có tính chất này, và tính chất này cho phương trình Lagrange. Bài thực hành của chương này đo parabol của @fig:act-bend với một cú ném được quay phim.

::: check chk:act-action
1. Chứng tỏ rằng jun giây là đơn vị của mômen động lượng, $\mathrm{kg\,m^2/s}$.
2. Một quả bóng \qty{0.15}{kg} được ném thẳng lên và được bắt lại sau \qty{2.0}{s}. Tìm tác dụng của đường đi thật của nó bằng @eq:act-throw, với $v_x = 0$. So sánh nó với tác dụng của một quả bóng được giữ yên trong tay trong cùng thời gian.
3. Tìm độ tăng của tác dụng trong @ex:act-sine-bend với một độ uốn \qty{0.20}{m}.
4. Vì sao mọi đường đi của @ex:act-throw có chung số hạng $\tfrac12 m v_x^2 T$?
:::
