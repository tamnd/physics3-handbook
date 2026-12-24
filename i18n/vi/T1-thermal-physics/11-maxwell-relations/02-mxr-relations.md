---
title: "Bốn hệ thức"
source: content/T1-thermal-physics/11-maxwell-relations/02-mxr-relations.md
source_hash: "41fb8038"
translator: agent
reviewed_by: ""
---

Cách entropy thay đổi theo thể tích tưởng như chẳng dính dáng gì đến cách áp suất thay đổi theo nhiệt độ. Thế nhưng cả hai đều sinh ra từ cùng một hàm trạng thái, mà các độ dốc của một hàm thì ràng buộc lẫn nhau. Mục này tìm ra mối ràng buộc ấy.

## Hai độ dốc của một mặt

Vẽ hàm $z(x, y)$ thành một mặt nằm trên mặt phẳng $x$-$y$. Tại mỗi điểm, mặt có một độ dốc theo $x$ và một độ dốc theo $y$. Đi một chút theo $y$ thì độ dốc theo $x$ đổi. Đi một chút theo $x$ thì độ dốc theo $y$ đổi. Với hàm trơn, hai thay đổi ấy bằng nhau (math3:N2):
$$ \frac{\partial}{\partial y}\left(\frac{\partial z}{\partial x}\right)_y = \frac{\partial}{\partial x}\left(\frac{\partial z}{\partial y}\right)_x . $$ {#eq:mxr-mixed}
Thử với $z = x^2y^3$. Độ dốc theo $x$ là $2xy^3$, và độ dốc của nó theo $y$ là $6xy^2$. Độ dốc theo $y$ là $3x^2y^2$, và độ dốc của nó theo $x$ cũng là $6xy^2$.

Năng lượng của một khối khí là đúng loại hàm như thế, hàm của entropy và thể tích. Theo @eq:ent-fundamental, các độ dốc của nó là
$$ \left(\frac{\partial U}{\partial S}\right)_V = T , \qquad \left(\frac{\partial U}{\partial V}\right)_S = -p . $$
@fig:mxr-surface vẽ mặt $U(S, V)$ của một mol nitơ, cùng hai độ dốc tại trạng thái A của @fig:mxr-held. Giờ áp dụng @eq:mxr-mixed. Độ dốc của $T$ theo $V$ ở $S$ không đổi phải bằng độ dốc của $-p$ theo $S$ ở $V$ không đổi.

::: figure fig:mxr-surface {fig=t1-11-surface width=0.8 interactive=mxr-surface}
Năng lượng $U(S, V)$ của một mol nitơ, coi là khí lí tưởng với $C_V = 5R/2$. Entropy được tính từ trạng thái A ở \qty{300}{K} và \qty{24.94}{L}. Qua A có một đường ở thể tích không đổi, độ dốc $T = \qty{300}{K}$, và một đường ở entropy không đổi, độ dốc $-p = \qty{-100}{J/L}$.
:::

## Bốn hệ thức

Cũng bước ấy dùng được cho cả bốn năng lượng của @sec:fre-gibbs. Mỗi năng lượng có hai biến riêng, và mỗi năng lượng cho một hệ thức.

::: theorem thm:mxr-maxwell (Các hệ thức Maxwell)
Với một vật mà trạng thái được xác định bởi hai biến, chẳng hạn một chất lưu có khối lượng không đổi,
$$ \left(\frac{\partial T}{\partial V}\right)_S = -\left(\frac{\partial p}{\partial S}\right)_V , \qquad \left(\frac{\partial T}{\partial p}\right)_S = \left(\frac{\partial V}{\partial S}\right)_p , $$ {#eq:mxr-maxwell-us}
$$ \left(\frac{\partial S}{\partial V}\right)_T = \left(\frac{\partial p}{\partial T}\right)_V , \qquad \left(\frac{\partial S}{\partial p}\right)_T = -\left(\frac{\partial V}{\partial T}\right)_p . $$ {#eq:mxr-maxwell-ft}
Đó là bốn **hệ thức Maxwell**. Chúng lần lượt đến từ $U$, $H$, $F$ và $G$.
:::

::: derivation der:mxr-maxwell (Bốn hệ thức)
Vi phân của mỗi năng lượng có hai số hạng, theo @eq:ent-fundamental, @eq:fre-df và @eq:fre-dg. Với entanpi, cộng $\mathrm{d}(pV) = p\,\mathrm{d}V + V\,\mathrm{d}p$ vào $\mathrm{d}U$, như trong @sec:fre-gibbs:
$$ \mathrm{d}U = T\,\mathrm{d}S - p\,\mathrm{d}V , \qquad \mathrm{d}H = T\,\mathrm{d}S + V\,\mathrm{d}p , $$
$$ \mathrm{d}F = -S\,\mathrm{d}T - p\,\mathrm{d}V , \qquad \mathrm{d}G = -S\,\mathrm{d}T + V\,\mathrm{d}p . $$
So mỗi dòng với @eq:mxr-dz thì hệ số đứng trước mỗi vi phân là một độ dốc. Từ $\mathrm{d}U$, $(\partial U/\partial S)_V = T$ và $(\partial U/\partial V)_S = -p$. Theo @eq:mxr-mixed, độ dốc của cái thứ nhất theo $V$ bằng độ dốc của cái thứ hai theo $S$:
$$ \left(\frac{\partial T}{\partial V}\right)_S = -\left(\frac{\partial p}{\partial S}\right)_V . $$
Từ $\mathrm{d}H$, các độ dốc là $T$ và $V$, và cùng bước ấy cho $(\partial T/\partial p)_S = (\partial V/\partial S)_p$. Từ $\mathrm{d}F$, chúng là $-S$ và $-p$, nên $-(\partial S/\partial V)_T = -(\partial p/\partial T)_V$. Từ $\mathrm{d}G$, chúng là $-S$ và $V$, nên $-(\partial S/\partial p)_T = (\partial V/\partial T)_p$. Đó là bốn dòng của @eq:mxr-maxwell-us và @eq:mxr-maxwell-ft.
:::

::: lean der:mxr-maxwell
Lean kiểm tra bốn hệ thức tại một trạng thái. Bốn năng lượng phải khả vi liên tục hai lần ở lân cận trạng thái đó, và phải biến thiên theo các phương trình của $\mathrm{d}U$, $\mathrm{d}H$, $\mathrm{d}F$ và $\mathrm{d}G$. Đây là các giả thiết. Sự bằng nhau của hai đạo hàm hỗn hợp lấy từ Mathlib.
:::

Thử hệ thức thứ ba với khí lí tưởng. Theo @eq:ent-ideal-gas, entropy tăng theo thể tích như $nR\ln V$, nên $(\partial S/\partial V)_T = nR/V$. Từ $p = nRT/V$ cũng có $(\partial p/\partial T)_V = nR/V$. Hệ thức thứ tư kiểm tra tương tự. Ở $T$ không đổi entropy thay đổi như $-nR\ln p$, nên $(\partial S/\partial p)_T = -nR/p$, và $-(\partial V/\partial T)_p = -nR/p$.

## Các hệ thức dùng để làm gì

Các hệ thức không chứa vật lí mới nào. Chúng suy ra từ nguyên lí thứ nhất và nguyên lí thứ hai, vốn bảo đảm $U(S, V)$ tồn tại, cùng với quy tắc đạo hàm hỗn hợp. Cái chúng làm được là đổi một độ dốc không ai đo nổi thành một độ dốc ai cũng đo được.

Hãy nhìn hai hệ thức của @eq:mxr-maxwell-ft. Vế trái là entropy, thứ không có dụng cụ nào đo trực tiếp. Vế phải là $p$, $V$ và $T$, đọc được bằng áp kế, cân và nhiệt kế. Độ dốc $(\partial p/\partial T)_V$ chính là độ tăng áp suất trong bình kín của @ex:mxr-vessel. Độ dốc $(\partial V/\partial T)_p$ là $V\alpha_V$, sự nở của vật ngoài không khí. @sec:mxr-uses dùng cả hai.

## Hình vuông

Bốn hệ thức cùng các dấu của chúng rất dễ nhầm. Hình vuông của @fig:fre-square, vốn đã cho bốn vi phân trong @sec:fre-gibbs, cũng cho luôn các hệ thức. Các góc của nó có $V$ và $T$ ở trên, $S$ và $p$ ở dưới, còn các mũi tên chạy từ $S$ tới $T$ và từ $p$ tới $V$.

Chọn ba góc liền nhau quanh hình vuông, rồi gọi chúng là tử số, mẫu số và biến giữ cố định của một độ dốc. Chẳng hạn $S$, $V$, $T$ cho $(\partial S/\partial V)_T$. Độ dốc đi cặp với nó bắt đầu ở góc thứ tư, lấy biến giữ cố định của độ dốc đầu làm mẫu số, và giữ cố định mẫu số của độ dốc đầu. Ở đây đó là $(\partial p/\partial T)_V$. Hai tử số luôn là hai góc kề nhau. Dấu là cộng khi chúng chung cạnh trên hoặc cạnh dưới, và là trừ khi chúng chung một cạnh bên. Ở đây $S$ và $p$ chung cạnh dưới, nên dấu là cộng. Hai đường đi chung một cạnh, từ $V$ tới $T$, và thế nhiệt động trên cạnh ấy, $F$, là thế cho ra hệ thức. @fig:mxr-square vẽ cả bốn.

::: figure fig:mxr-square {fig=t1-11-square width=1 interactive=mxr-square}
Bốn hệ thức Maxwell trên hình vuông của @fig:fre-square, với $V$ và $T$ ở trên, $S$ và $p$ ở dưới. Trong mỗi hình, độ dốc thứ nhất chạy theo đường liền và độ dốc đi cặp chạy theo đường đứt. Thế nhiệt động cho ra chúng nằm trên cạnh mà hai đường cùng đi qua. (a) Từ $U$. (b) Từ $H$. (c) Từ $F$. (d) Từ $G$.
:::

::: check chk:mxr-relations
1. Chứng tỏ rằng $z = x\sin y$ thỏa mãn @eq:mxr-mixed.
2. Suy ra từng bước hệ thức đến từ $\mathrm{d}H$.
3. Dùng hình vuông để tìm độ dốc đi cặp với $(\partial V/\partial T)_p$, kèm theo dấu.
4. Kiểm tra bằng số hệ thức $(\partial S/\partial p)_T = -(\partial V/\partial T)_p$ cho hai mol khí lí tưởng ở \qty{300}{K} và \qty{1.0}{bar}.
:::
