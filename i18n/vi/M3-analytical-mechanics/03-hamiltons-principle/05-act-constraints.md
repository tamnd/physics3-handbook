---
title: Liên kết và hàm Lagrange tương đương
source: content/M3-analytical-mechanics/03-hamiltons-principle/05-act-constraints.md
source_hash: "d88a97ba"
translator: agent:m1ch12
reviewed_by: ""
---

Chương 2 xử lí một liên kết mà nó không muốn giải bằng một nhân tử (@sec:lag-multipliers). Chương đó cũng thấy rằng nhiều hàm Lagrange cho cùng một chuyển động (@mis:lag-unique). Cả hai ý có dạng gọn hơn trong ngôn ngữ đường đi. Mục này đưa một liên kết vào tác dụng, treo một sợi xích giữa hai cái đinh, và đổi hàm Lagrange bằng một đạo hàm toàn phần.

## Liên kết trong tác dụng

Giả sử các tọa độ $q_1, \dots, q_n$ bị ràng buộc bởi một liên kết $f(q, t) = 0$. Khi đó không thể chọn tự do các độ uốn $\eta_j$, và bước cuối của @der:act-euler-lagrange không còn đúng. Cách thoát của Lagrange là cộng liên kết vào biểu thức dưới dấu tích phân, với một hàm chưa biết $\lambda(t)$:

$$ S' = \int_{t_1}^{t_2} \bigl(\mathcal{L} + \lambda f\bigr)\,\mathrm{d}t . $$ {#eq:act-constrained-action}

Coi $\lambda$ là thêm một tọa độ, và uốn tự do mọi tọa độ. Riêng một độ uốn của $\lambda$ làm $S'$ đổi một lượng $\int f\,\delta\lambda\,\mathrm{d}t$. Để $S'$ dừng, lượng này phải bằng không với mọi $\delta\lambda$, nên $f = 0$ tại mọi thời điểm: liên kết quay trở lại. Một độ uốn của $q_j$ cho phương trình Lagrange của $\mathcal{L} + \lambda f$, và đó là @eq:lag-multiplier. Nhân tử là độ lớn của lực liên kết, như trong Chương 2.

Một vật đứng yên là một đường đi không chuyển động. Động năng của nó bằng không, nên tác dụng của nó là $-U\,(t_2 - t_1)$. Giữa các trạng thái nghỉ, tác dụng dừng là thế năng dừng. Tĩnh học là trường hợp của nguyên lí Hamilton không có chuyển động, và một liên kết đi vào nó theo cùng một cách.

::: example ex:act-chain (Một sợi xích giữa hai cái đinh)
*Bài toán.* Một sợi xích dài \qty{1.0}{m}, khối lượng \qty{0.10}{kg}, treo giữa hai cái đinh cách nhau \qty{0.80}{m} ở cùng độ cao. Tìm hình dạng, độ võng của nó, và lực căng tại điểm thấp nhất và tại hai cái đinh.

*Lời giải.* Gọi $y(x)$ là độ cao của sợi xích, với $x$ tính từ giữa, và gọi $\mu = \qty{0.10}{kg/m}$ là khối lượng trên một đơn vị dài. Thế năng của nó là $\int\mu g y\,\mathrm{d}s$, với $\mathrm{d}s = \sqrt{1 + y'^2}\,\mathrm{d}x$. Chiều dài $\int\mathrm{d}s = \ell$ cố định cho cả sợi xích, nên nhân tử là một số $\lambda$. Làm cho $\int(\mu g y - \lambda)\sqrt{1 + y'^2}\,\mathrm{d}x$ dừng. Với $Y = y - \lambda/(\mu g)$ biểu thức dưới dấu tích phân là $\mu g\,Y\sqrt{1 + Y'^2}$. Nó không chứa $x$, nên $Y'\,\partial G/\partial Y' - G$ như nhau tại mọi $x$, với $G = Y\sqrt{1 + Y'^2}$. Nhân phương trình Lagrange với $Y'$ để thấy điều đó. Ta được $Y/\sqrt{1 + Y'^2} = b$, một hằng số, và do đó

$$ Y = b\cosh\frac{x}{b} . $$ {#eq:act-catenary}

Đường cong này là đường dây xích. Gọi $s = \qty{0.40}{m}$ là nửa khoảng cách giữa hai cái đinh. Chiều dài là $2b\sinh(s/b) = \qty{1.0}{m}$, cho $b = \qty{0.338}{m}$. Độ võng là $b\cosh(s/b) - b = \qty{0.265}{m}$. Mỗi cái đinh đỡ một nửa trọng lượng, \qty{0.491}{N}. Độ dốc ở đó là $\sinh(s/b) = 1{,}48$, nên lực kéo theo phương ngang là $F_0 = \qty{0.491}{N}/1{,}48 = \qty{0.332}{N}$, bằng $\mu g b$. Lực căng là $F_0\sqrt{1 + Y'^2} = \mu g Y$. Nó bằng \qty{0.332}{N} tại điểm thấp nhất và \qty{0.592}{N} tại hai cái đinh.

*Kiểm tra.* Tại hai cái đinh $\sqrt{0{,}332^2 + 0{,}491^2} = 0{,}592$, đúng như phải thế. Lực căng $\mu g Y$ sẽ bằng không tại $Y = 0$, nằm thấp hơn điểm thấp nhất \qty{0.338}{m}. Mức đó do $\lambda$ quyết định, nên ở đây nhân tử quyết định lực căng, như với sợi dây của @eq:lag-tension. Một parabol cùng chiều dài võng \qty{0.270}{m}, và thế năng của nó cao hơn \qty{0.14}{mJ}.
:::

Đường dây xích và parabol cùng chiều dài khó phân biệt bằng mắt (@fig:act-chain). Hiệu thế năng nhỏ vì đường dây xích là dừng: một đường cong gần nó chỉ làm $U$ đổi ở bậc hai.

::: figure fig:act-chain {fig=m3-03-chain width=0.6}
Sợi xích của @ex:act-chain, đúng tỉ lệ. Đường dây xích (nét mực) treo giữa hai cái đinh. Một parabol cùng chiều dài (nét đứt) võng thấp hơn một chút. Đường đứt nét bên dưới đánh dấu mức $Y = 0$ có lực căng bằng không, do nhân tử quyết định.
:::

## Hàm Lagrange tương đương

Cộng vào $\mathcal{L}$ đạo hàm theo thời gian của một hàm bất kì $F(q, t)$. Tác dụng của một đường đi đổi một lượng

$$ S' - S = \int_{t_1}^{t_2}\frac{\mathrm{d}F}{\mathrm{d}t}\,\mathrm{d}t = F(q_2, t_2) - F(q_1, t_1) . $$ {#eq:act-total-derivative}

Lượng đổi chỉ phụ thuộc vào hai đầu, và mọi đường đi giữa cùng hai đầu đều chung chúng. Vậy mọi đường đi dịch đi cùng một lượng, và đường đi dừng vẫn ở chỗ cũ. Hai hàm Lagrange khác nhau một đạo hàm toàn phần theo thời gian là các **hàm Lagrange tương đương**: chúng cho cùng một chuyển động. Chương 2 tìm ra điều này bằng cách tính các phương trình Lagrange (@exr:lag-total-derivative). Với tác dụng, chỉ cần một dòng.

::: example ex:act-cyclist (Cú ném nhìn từ một người đi xe đạp)
*Bài toán.* Một người đi xe đạp chạy bên cạnh cú ném của @ex:act-throw với $v_x = \qty{4.0}{m/s}$. Cô đi ngang người ném lúc ném và ngang người bắt lúc bắt. Cô dùng $x' = x - v_x t$ và hàm Lagrange của riêng mình $\tfrac12 m(\dot x'^2 + \dot z^2) - mgz$. Chứng tỏ rằng hàm của cô khác hàm của người ném một đạo hàm toàn phần. Tìm tác dụng của đường đi thật theo cô.

*Lời giải.* Với $\dot x = \dot x' + v_x$, hàm Lagrange của người ném là $\tfrac12 m(\dot x' + v_x)^2 + \tfrac12 m\dot z^2 - mgz$. Đây là hàm của cô cộng $mv_x\dot x' + \tfrac12 mv_x^2$, đạo hàm theo thời gian của $F = mv_x x' + \tfrac12 mv_x^2 t$. Với cô, quả bóng rời tay và chạm đất tại $x' = 0$. Theo @eq:act-total-derivative tác dụng của cô thấp hơn một lượng $F(T) - F(0) = \tfrac12 mv_x^2 T = \qty{1.20}{J.s}$. Vậy nó là $\qty{0.599}{J.s} - \qty{1.20}{J.s} = \qty{-0.601}{J.s}$.

*Kiểm tra.* Với cô, quả bóng đi thẳng lên rồi xuống, và $-mg^2T^3/24 = \qty{-0.601}{J.s}$ theo @eq:act-throw với $v_x = 0$. Mỗi đường đi thử $z_a$ mất cùng \qty{1.20}{J.s}, nên cả hai tác dụng đều thấp nhất tại $a = 1$ (@fig:act-shift).
:::

::: figure fig:act-shift {fig=m3-03-shift width=0.6}
Tác dụng của các đường đi thử $z_a$ của một cú ném, theo $a$. Parabol trên dùng hàm Lagrange của người ném, parabol dưới dùng hàm của người đi xe đạp. Chúng khác nhau cùng một lượng với mọi đường đi, nên cả hai có điểm thấp nhất tại đường đi thật $a = 1$.
:::

Một hệ quy chiếu tăng tốc cho nhiều hơn. Một thang máy đi lên với gia tốc không đổi $A$, và $z'$ là độ cao của một quả bóng trên sàn thang, $z = z' + Z(t)$. Khai triển $\tfrac12 m\dot z^2 - mgz$, và bỏ các số hạng là đạo hàm toàn phần. Số hạng $m\dot z'\dot Z$ bằng $\frac{\mathrm{d}}{\mathrm{d}t}(mz'\dot Z) - mz'A$, và các số hạng chỉ chứa $t$ cũng là đạo hàm toàn phần. Phần còn lại là

$$ \mathcal{L}' = \tfrac12 m\dot z'^2 - m(g + A)\,z' . $$ {#eq:act-lift}

Trong thang máy quả bóng chuyển động như thể trọng trường là $g + A$. Không có lực nào được thêm vào. Việc đổi hệ quy chiếu chỉ đổi hàm Lagrange một đạo hàm toàn phần và một hằng số mới trong $U$.

## Lực không có thế năng

Ma sát và lực cản không có thế năng, và nguyên lí Hamilton ở dạng hiện có không chứa được chúng. Chương 2 giữ các lực như vậy dưới dạng $Q_j'$ ở vế phải của phương trình Lagrange (@eq:lag-nonpotential). Có thể làm cùng điều đó cho đường đi. Đòi hỏi rằng

$$ \delta S + \int_{t_1}^{t_2}\sum_j Q_j'\,\delta q_j\,\mathrm{d}t = 0 $$ {#eq:act-nonpotential}

với mọi độ uốn có hai đầu cố định. Các bước của @der:act-euler-lagrange khi đó cho @eq:lag-nonpotential. Nhưng quy tắc này không còn là phát biểu rằng một con số là dừng. Số hạng thêm vào là công của $Q_j'$ dọc theo độ uốn, và nó không phải là biến thiên của tích phân nào. Ma sát đến từ nhiều nguyên tử mà lực giữa chúng có thế năng. Năng lượng nó lấy đi chuyển vào chuyển động của chúng, mà các tọa độ $q_j$ không theo dõi.

::: check chk:act-constraints
1. Vì sao riêng một độ uốn của $\lambda$ trong @eq:act-constrained-action đưa liên kết trở lại?
2. Một sợi xích dài \qty{2.0}{m} treo giữa hai cái đinh cách nhau \qty{1.6}{m} ở cùng độ cao. Dùng @ex:act-chain để tìm độ võng của nó mà không cần tính lại.
3. Hàm $F(z, t)$ nào biến $\tfrac12 m\dot z^2 - mgz$ thành $\tfrac12 m\dot z^2 + mgt\dot z$?
4. Một thang máy đang đi lên và chậm dần với gia tốc \qty{2.0}{m/s^2}. Một quả bóng rơi trong đó với gia tốc nào?
:::
