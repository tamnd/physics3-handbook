---
title: Lời giải
source: content/R1-special-relativity/07-four-vectors/solutions.md
source_hash: "7fff62dd"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:fvc-ready
1. Ở $0{,}6c$, $\gamma = 1{,}25$ và $\beta\gamma = 0{,}75$, nên $\Lambda(0{,}6)$ có các hàng $(1{,}25, -0{,}75)$ và $(-0{,}75, 1{,}25)$.
2. $s^2 = 3^2 - 5^2 = -16$ năm bình phương. Cặp sự kiện này thuộc kiểu không gian.
3. $5 \times 0{,}8 = 4$ năm.
4. $(0{,}5 + 0{,}5)/(1 + 0{,}25) = 0{,}8$, nên vật chuyển động với tốc độ $0{,}8c$.
:::

::: answer chk:fvc-four-vectors
1. Với $\gamma = 5/3$ và $\beta\gamma = 4/3$, các hàng là $(\tfrac{5}{3}, -\tfrac{4}{3}, 0, 0)$, $(-\tfrac{4}{3}, \tfrac{5}{3}, 0, 0)$, $(0, 0, 1, 0)$ và $(0, 0, 0, 1)$.
2. $ct' = 1{,}25 \times (5 - 0{,}6 \times 3) = 4$ m, $x' = 1{,}25 \times (3 - 0{,}6 \times 5) = 0$, $y' = 2$ m và $z' = 0$. Khoảng không thời gian là $25 - 9 - 4 = 12$ mét bình phương trong $S$ và $16 - 0 - 4 = 12$ trong $S'$.
3. $x'^1 = \Lambda^1{}_0 x^0 + \Lambda^1{}_1 x^1 + \Lambda^1{}_2 x^2 + \Lambda^1{}_3 x^3 = -\beta\gamma x^0 + \gamma x^1 + 0 + 0$. Đó là $x' = \gamma(x - \beta ct)$.
4. Không. Khoảng thời gian $\Delta t$ khác nhau trong các hệ quy chiếu khác nhau, nên các tích này không đổi từ hệ quy chiếu này sang hệ quy chiếu khác theo ma trận.
:::

::: answer chk:fvc-scalar-product
1. $2 \times 3 - 1 \times 0 - 0 \times 1 - 0 \times 1 = 6$.
2. $25 - 9 - 16 = 0$. Nó thuộc kiểu ánh sáng, và nó không phải là vectơ không.
3. $(1, 2, 0, 0)$, vì $2 \times 1 - 1 \times 2 = 0$. Mọi bội của nó cũng được.
4. Không. Trong một hệ quy chiếu chuyển động cùng với một trong hai quả bóng, động năng có một giá trị khác. Nó được bảo toàn trong mỗi hệ quy chiếu, với giá trị riêng trong mỗi hệ.
:::

::: answer chk:fvc-four-velocity
1. $\gamma_u = 1{,}25$, nên $U = (1{,}25c, 0{,}75c, 0, 0)$. Chuẩn của nó là $(1{,}5625 - 0{,}5625)\,c^2 = c^2$.
2. $\gamma_u = 2$, nên $u = c\sqrt{1 - 1/4} = 0{,}866c$.
3. Cả hai đều không. Vectơ thứ nhất có chuẩn 0, vectơ thứ hai có chuẩn $4c^2 - c^2 = 3c^2$, còn mọi vận tốc bốn chiều đều có chuẩn $c^2$. Vectơ bốn chiều $(2c, \sqrt{3}\,c, 0, 0)$ là một vận tốc bốn chiều, của một vật ở $0{,}866c$.
4. Trong $S'$, nó là $(c, 0, 0, 0)$. Phép chuyển hệ với $-\beta$ cho $U^0 = \gamma c$ và $U^1 = \beta\gamma c$, nên $U = \gamma\,(c, v, 0, 0)$, đúng như @eq:fvc-u-components cho một vật ở tốc độ $v$.
:::

## Bài tập

::: answer exr:fvc-event
(a) $(8{,}67, -3{,}33, 3, 0)$ mét. (b) \qty{55}{m^2} trong cả hai hệ quy chiếu.
:::

::: solution exr:fvc-event
(a) Ở $0{,}8c$, $\gamma = 5/3$ và $\beta\gamma = 4/3$. Theo @eq:fvc-boost, $ct' = \tfrac{5}{3} \times 10 - \tfrac{4}{3} \times 6 = \tfrac{50 - 24}{3} = \tfrac{26}{3} = \qty{8.67}{m}$. Dòng không gian cho $x' = -\tfrac{4}{3} \times 10 + \tfrac{5}{3} \times 6 = \tfrac{-40 + 30}{3} = -\tfrac{10}{3} = \qty{-3.33}{m}$. Phép chuyển hệ giữ nguyên $y' = \qty{3}{m}$ và $z' = 0$. (b) Trong $S$, khoảng không thời gian là $100 - 36 - 9 = \qty{55}{m^2}$. Trong $S'$, nó là $\tfrac{676}{9} - \tfrac{100}{9} - 9 = 64 - 9 = \qty{55}{m^2}$.
:::

::: answer exr:fvc-indices
(a) $x'^2 = x^2$; chỉ có số hạng $\Lambda^2{}_2 x^2$ là khác không. (b) 16 số hạng, trong đó nhiều nhất 4 số hạng khác không. (c) $\Lambda^\mu{}_\nu x^\nu$ và $\eta_{\mu\nu} A^\nu$, mỗi biểu thức có chỉ số tự do $\mu$. $A^\mu B^\mu$ thì không tuân theo.
:::

::: solution exr:fvc-indices
(a) $x'^2 = \Lambda^2{}_0 x^0 + \Lambda^2{}_1 x^1 + \Lambda^2{}_2 x^2 + \Lambda^2{}_3 x^3$. Hàng 2 của ma trận là $(0, 0, 1, 0)$, nên $x'^2 = x^2$. Phép chuyển hệ dọc theo $x$ giữ nguyên $y$. (b) Mỗi chỉ số $\mu$ và $\nu$ nhận bốn giá trị, nên có 16 số hạng. Mêtric bằng không ở ngoài đường chéo, nên chỉ có 4 số hạng với $\mu = \nu$ là có thể khác không: $A^0 B^0 - A^1 B^1 - A^2 B^2 - A^3 B^3$. (c) Trong $A^\mu B^\mu$, chỉ số xuất hiện hai lần nhưng cả hai lần đều ở trên, nên quy ước không lấy tổng theo nó. Tổng $A^0 B^0 + A^1 B^1 + A^2 B^2 + A^3 B^3$ cũng không như nhau trong mọi hệ quy chiếu. Trong $\Lambda^\mu{}_\nu x^\nu$, chỉ số $\nu$ xuất hiện một lần ở trên và một lần ở dưới, nên được lấy tổng. Chỉ số $\mu$ là tự do, và biểu thức đại diện cho bốn dòng của @eq:fvc-transform. Trong $\eta_{\mu\nu} A^\nu$, chỉ số $\nu$ được lấy tổng còn $\mu$ là tự do. Đó là $A_\mu$ của @eq:fvc-lower.
:::

::: answer exr:fvc-two-boosts
(a) $(3{,}125, -0{,}875, 0, 0)$. (b) $0{,}882c$, với cùng các thành phần ấy. (c) 9 năm bình phương.
:::

::: solution exr:fvc-two-boosts
(a) Phép chuyển hệ thứ nhất cho $(3{,}25, 1{,}25, 0, 0)$, như ở @ex:fvc-ship. Phép chuyển hệ thứ hai, lại với $\gamma = 1{,}25$ và $\beta\gamma = 0{,}75$, cho thành phần thời gian $1{,}25 \times 3{,}25 - 0{,}75 \times 1{,}25 = 4{,}0625 - 0{,}9375 = 3{,}125$ năm. Thành phần không gian là $-0{,}75 \times 3{,}25 + 1{,}25 \times 1{,}25 = -2{,}4375 + 1{,}5625 = -0{,}875$ năm ánh sáng. (b) Theo @eq:lrt-two-boosts, $\beta = (0{,}6 + 0{,}6)/(1 + 0{,}36) = 1{,}2/1{,}36 = 0{,}882$. Theo @der:lrt-two-boosts, $\gamma$ của nó là $1{,}25^2 \times 1{,}36 = 2{,}125$ và $\beta\gamma$ của nó là $1{,}25^2 \times 1{,}2 = 1{,}875$. Một phép chuyển hệ duy nhất cho $2{,}125 \times 5 - 1{,}875 \times 4 = 10{,}625 - 7{,}5 = 3{,}125$ và $-1{,}875 \times 5 + 2{,}125 \times 4 = -9{,}375 + 8{,}5 = -0{,}875$, giống như hai phép liên tiếp. (c) $3{,}125^2 - 0{,}875^2 = 9{,}765625 - 0{,}765625 = 9$ năm bình phương, như trong $S$. $S''$ chuyển động nhanh hơn con tàu, nên trong $S''$ con tàu chuyển động về phía $-x$.
:::

::: answer exr:fvc-turn
(a) Các hàng $(1, 0, 0, 0)$, $(0, \cos\theta, \sin\theta, 0)$, $(0, -\sin\theta, \cos\theta, 0)$ và $(0, 0, 0, 1)$. (b) $\Delta x'^2 + \Delta y'^2 = \Delta x^2 + \Delta y^2$, còn $t$ và $z$ không đổi. (c) Các hàng $(\gamma, 0, -\beta\gamma, 0)$, $(0, 1, 0, 0)$, $(-\beta\gamma, 0, \gamma, 0)$ và $(0, 0, 0, 1)$. Sự kiện trở thành $(3{,}25, 0, 1{,}25, 0)$.
:::

::: solution exr:fvc-turn
(a) Mỗi dòng của phép đổi hệ quy chiếu cho một hàng: $ct' = ct$, rồi $x'$, $y'$ và $z' = z$. Ma trận có các hàng $(1, 0, 0, 0)$, $(0, \cos\theta, \sin\theta, 0)$, $(0, -\sin\theta, \cos\theta, 0)$ và $(0, 0, 0, 1)$. (b) Các hiệu giữa hai sự kiện đổi theo cùng cách. Vậy $\Delta t' = \Delta t$ và $\Delta z' = \Delta z$. Bình phương hai dòng còn lại rồi cộng lại:

$$
\Delta x'^2 + \Delta y'^2 = \Delta x^2 \cos^2\theta + 2\,\Delta x\,\Delta y \sin\theta\cos\theta + \Delta y^2 \sin^2\theta + \Delta x^2 \sin^2\theta - 2\,\Delta x\,\Delta y \sin\theta\cos\theta + \Delta y^2 \cos^2\theta .
$$

Các số hạng chéo triệt tiêu nhau, và $\cos^2\theta + \sin^2\theta = 1$ để lại $\Delta x^2 + \Delta y^2$. Vậy $s'^2 = s^2$. (c) Một phép chuyển hệ dọc theo $y$ trộn $x^0$ với $x^2$ giống như phép chuyển hệ dọc theo $x$ trộn $x^0$ với $x^1$. Các hàng của nó là $(\gamma, 0, -\beta\gamma, 0)$, $(0, 1, 0, 0)$, $(-\beta\gamma, 0, \gamma, 0)$ và $(0, 0, 0, 1)$. Ở $0{,}6c$, $ct' = 1{,}25 \times 5 - 0{,}75 \times 4 = 3{,}25$ m và $y' = -0{,}75 \times 5 + 1{,}25 \times 4 = 1{,}25$ m, còn $x' = 0$ và $z' = 0$. Đó là các con số của con tàu, với $y$ thế chỗ cho $x$.
:::

::: answer exr:fvc-sort
(a) $A$: 1, kiểu thời gian. $B$: $-8$, kiểu không gian. $C$: 0, kiểu ánh sáng. $D$: 1, kiểu thời gian. (b) $A$ và $C$. (c) $A \cdot B = -3$, $A \cdot C = 1$ và $C \cdot D = -17$.
:::

::: solution exr:fvc-sort
(a) $A \cdot A = 9 - 4 - 4 - 0 = 1$, nên $A$ thuộc kiểu thời gian. $B \cdot B = 1 - 9 = -8$, nên $B$ thuộc kiểu không gian. $C \cdot C = 25 - 9 - 16 = 0$, nên $C$ thuộc kiểu ánh sáng. $D \cdot D = 4 - 1 - 1 - 1 = 1$, nên $D$ thuộc kiểu thời gian. (b) $A^0 = 3$ và $C^0 = 5$ dương, nên $A$ và $C$ chỉ vào nửa trên của nón. $D^0 = -2$ âm, nên $D$ chỉ vào nửa dưới. Câu hỏi không áp dụng cho $B$, vì $B$ thuộc kiểu không gian. (c) $A \cdot B = 3 \times 1 - 2 \times 3 - 2 \times 0 - 0 = -3$. $A \cdot C = 15 - 6 - 8 - 0 = 1$. $C \cdot D = 5 \times (-2) - 3 \times 1 - 4 \times 1 - 0 \times 1 = -10 - 3 - 4 = -17$.
:::

::: answer exr:fvc-beacon
(a) $0{,}5c$ dọc theo $x$, và 3,46 năm ánh sáng. (b) Các hệ quy chiếu chuyển động theo chiều $+x$ với tốc độ lớn hơn $0{,}5c$.
:::

::: solution exr:fvc-beacon
(a) Trong một hệ quy chiếu chuyển động với tốc độ $\beta c$ dọc theo $x$, thành phần thời gian là $B'^0 = \gamma\,(2 - 4\beta)$. Nó bằng không khi $\beta = 0{,}5$, lúc đó $\gamma = 1{,}1547$. Thành phần không gian khi ấy là $B'^1 = 1{,}1547 \times (4 - 0{,}5 \times 2) = 1{,}1547 \times 3 = 3{,}46$ năm ánh sáng. Chuẩn cho ngay kết quả này: $B \cdot B = 4 - 16 = -12$ trong mọi hệ quy chiếu, và với $B'^0 = 0$ thì chuẩn là $-(B'^1)^2$, nên $B'^1 = \sqrt{12} = 3{,}46$ năm ánh sáng. (b) $B'^0 = \gamma\,(2 - 4\beta)$ âm khi $\beta > 0{,}5$. Các hệ quy chiếu chuyển động theo chiều $+x$ với tốc độ lớn hơn $0{,}5c$ thấy đèn hiệu lóe sáng trước. Hệ quy chiếu ở $0{,}6c$ của @fig:fvc-opening là một trong số đó, với $B'^0 = -0{,}5$ năm. Mọi hệ quy chiếu khác thấy lúc khởi hành xảy ra trước, hoặc hai sự kiện xảy ra cùng một lúc.
:::

::: answer exr:fvc-polar
(a) Hai chuẩn chênh nhau $4\,A \cdot B$. (b) Ma trận giữ nguyên chuẩn của $A + B$ và $A - B$. (c) $(-15 - 9)/4 = -6$.
:::

::: solution exr:fvc-polar
(a) Tích vô hướng tuyến tính theo từng thừa số và có tính đối xứng. Vậy $(A + B) \cdot (A + B) = A \cdot A + 2\,A \cdot B + B \cdot B$, và $(A - B) \cdot (A - B) = A \cdot A - 2\,A \cdot B + B \cdot B$. Hiệu của chúng là $4\,A \cdot B$. (b) Cho một ma trận $\Lambda$ giữ nguyên chuẩn của mọi vectơ bốn chiều. Ma trận là tuyến tính, nên nó biến $A + B$ thành $\Lambda A + \Lambda B$ và $A - B$ thành $\Lambda A - \Lambda B$. Chuẩn của hai vectơ này bằng chuẩn của $A + B$ và $A - B$. Theo (a), tích vô hướng của $\Lambda A$ và $\Lambda B$ bằng tích vô hướng của $A$ và $B$. (c) $A + B = (7, 8, 0, 0)$, với chuẩn $49 - 64 = -15$. $A - B = (3, 0, 0, 0)$, với chuẩn 9. Khi đó $(-15 - 9)/4 = -6$, đúng là $A \cdot B$ của @ex:fvc-three-arrows.
:::

::: answer exr:fvc-orthogonal
(a) Trong hệ quy chiếu mà vectơ bốn chiều thuộc kiểu thời gian không có thành phần không gian, vectơ kia có $B^0 = 0$. (b) Không. (c) $L_1 \cdot L_2$ chỉ bằng không khi hai vectơ hướng dọc theo cùng một tia.
:::

::: hint exr:fvc-orthogonal
Làm việc trong hệ quy chiếu mà vectơ bốn chiều thuộc kiểu thời gian không có thành phần không gian, và giải thích vì sao hệ quy chiếu ấy tồn tại. Với (c), hãy viết mỗi vectơ bốn chiều thuộc kiểu ánh sáng dưới dạng $a\,(1, \mathbf{n})$, với $\mathbf{n}$ là một mũi tên có chiều dài 1 trong không gian.
:::

::: solution exr:fvc-orthogonal
(a) Cho $T$ thuộc kiểu thời gian, tức là độ lớn phần không gian của nó nhỏ hơn $|T^0|$. Một hệ quy chiếu chuyển động với vận tốc $c\,(T^1, T^2, T^3)/T^0$, có tốc độ nhỏ hơn $c$, thấy các thành phần không gian của $T$ biến mất. Đó là hệ quy chiếu của @sec:std-interval trong đó một cặp sự kiện thuộc kiểu thời gian xảy ra tại cùng một chỗ. Trong hệ ấy, $T = (T^0, 0, 0, 0)$ với $T^0 \neq 0$, và $T \cdot B = T^0 B^0$. Nếu $T \cdot B = 0$ thì $B^0 = 0$ và $B \cdot B = -(B^1)^2 - (B^2)^2 - (B^3)^2$. Đại lượng này âm, trừ khi $B$ bằng không. Chuẩn như nhau trong mọi hệ quy chiếu, nên $B$ thuộc kiểu không gian trong mọi hệ. (b) Không. Theo (a), một vectơ bốn chiều trực giao với một vectơ thuộc kiểu thời gian thì thuộc kiểu không gian hoặc bằng không, không bao giờ thuộc kiểu thời gian. (c) Với một vectơ bốn chiều thuộc kiểu ánh sáng, độ lớn phần không gian bằng $|A^0|$. Vậy $L_1 = a\,(1, \mathbf{n}_1)$ và $L_2 = b\,(1, \mathbf{n}_2)$, với $a$ và $b$ khác không, còn $\mathbf{n}_1$, $\mathbf{n}_2$ có chiều dài 1. Khi đó $L_1 \cdot L_2 = ab\,(1 - \mathbf{n}_1 \cdot \mathbf{n}_2)$. Tích vô hướng của hai mũi tên có chiều dài 1 nhiều nhất bằng 1, và chỉ bằng 1 khi chúng cùng hướng. Vậy $L_1 \cdot L_2 = 0$ chỉ khi $\mathbf{n}_1 = \mathbf{n}_2$, và khi đó $L_2 = (b/a)\,L_1$. Hai tia sáng rời một sự kiện theo hai chiều ngược nhau thì không trực giao: $(1, 1, 0, 0) \cdot (1, -1, 0, 0) = 1 + 1 = 2$.
:::

::: answer exr:fvc-gps
(a) $8{,}35 \times 10^{-11}$, tức \qty{7.2}{\micro s} mỗi ngày. (b) \qty{3.2e-7}{m/s}. Thành phần thời gian, qua nhịp của đồng hồ.
:::

::: solution exr:fvc-gps
(a) Với $2c^2 = \qty{1.79751e17}{m^2/s^2}$, $u^2/2c^2 = 3874^2/(1{,}79751 \times 10^{17}) = 8{,}349 \times 10^{-11}$. $U^0 = \gamma_u c$ lớn hơn $c$ một phần đúng bằng chừng ấy. Trong một ngày gồm \qty{86400}{s}, đồng hồ của vệ tinh chậm đi $8{,}349 \times 10^{-11} \times 86\,400 = \qty{7.214e-6}{s}$, tức \qty{7.2}{\micro s} của @sec:twn-clocks-flown. (b) Phần không gian là $\gamma_u u$, lớn hơn $u$ một lượng $8{,}349 \times 10^{-11} \times 3874 = \qty{3.2e-7}{m/s}$, một phần ba micrômét mỗi giây. Quỹ đạo tuân theo các định luật của Newton chính xác hơn thế rất nhiều. Thành phần thời gian mới quan trọng, vì nếu đồng hồ chậm \qty{7.2}{\micro s} mỗi ngày thì vị trí tìm được nhờ các tín hiệu sẽ lệch đi $c \times \qty{7.2e-6}{s}$, khoảng \qty{2}{km}, mỗi ngày.
:::

::: answer exr:fvc-probe-across
(a) $(\tfrac{5}{3}c, 0, \tfrac{4}{3}c, 0)$. (b) $(2{,}083c, 1{,}25c, 1{,}333c, 0)$. (c) $(0{,}6c, 0{,}64c, 0)$, tốc độ $0{,}877c$, và $\gamma_u = 2{,}083$.
:::

::: solution exr:fvc-probe-across
(a) Trong hệ quy chiếu của tên lửa, tàu thăm dò chuyển động với tốc độ $0{,}8c$ dọc theo $y$, với $\gamma_{u'} = 5/3$. Theo @eq:fvc-u-components, $U' = \tfrac{5}{3}\,(c, 0, 0{,}8c, 0) = (\tfrac{5}{3}c, 0, \tfrac{4}{3}c, 0)$. (b) Phép chuyển hệ trở về với $-0{,}6$ có $\gamma = 1{,}25$ và $\beta\gamma = 0{,}75$. Nó cho $U^0 = 1{,}25 \times \tfrac{5}{3}c = 2{,}083c$ và $U^1 = 0{,}75 \times \tfrac{5}{3}c = 1{,}25c$. Thành phần $y$ vẫn là $U^2 = 1{,}333c$. (c) Mỗi thành phần vận tốc bằng $c$ nhân với một thành phần không gian chia cho $U^0$: $u_x = 1{,}25/2{,}083\,c = 0{,}6c$ và $u_y = 1{,}333/2{,}083\,c = 0{,}64c$. Tốc độ là $\sqrt{0{,}36 + 0{,}4096}\,c = \sqrt{0{,}7696}\,c = 0{,}877c$. Hệ số Lorentz của nó là $1/\sqrt{1 - 0{,}7696} = 1/0{,}48 = 2{,}083$, đúng bằng $U^0/c$. @eq:fvc-gamma-product với $u'_x = 0$ cũng cho $1{,}25 \times \tfrac{5}{3} = 2{,}083$. Tính theo đơn vị $c^2$, chuẩn là $\tfrac{625}{144} - \tfrac{225}{144} - \tfrac{256}{144} = 1$.
:::

::: answer exr:fvc-acceleration
(a) $2\,U \cdot a = 0$. (b) $a^0 = 0$; $a$ thuộc kiểu không gian hoặc bằng không. (c) \qty{1.10e19}{m/s^2}, tức $1{,}1 \times 10^{18}\,g$.
:::

::: hint exr:fvc-acceleration
Ở (a), quy tắc đạo hàm của tích vẫn đúng với tích vô hướng, vì $\eta_{\mu\nu}$ là hằng số. Ở (c), $\gamma_u$ là hằng số vì tốc độ không đổi, nên $dU^i/d\tau = \gamma_u\,dU^i/dt$.
:::

::: solution exr:fvc-acceleration
(a) $U \cdot U = \eta_{\mu\nu} U^\mu U^\nu$, và các phần tử của $\eta_{\mu\nu}$ là hằng số. Theo quy tắc đạo hàm của tích, $d(U \cdot U)/d\tau = a \cdot U + U \cdot a = 2\,U \cdot a$. Vế trái là đạo hàm của hằng số $c^2$, bằng không. Vậy $U \cdot a = 0$. (b) Trong một hệ quy chiếu mà vật đứng yên tại một thời điểm, $U = (c, 0, 0, 0)$ tại thời điểm ấy. Khi đó $U \cdot a = c\,a^0 = 0$, nên $a^0 = 0$. Theo câu (a) của @exr:fvc-orthogonal, $a$ trực giao với $U$ thuộc kiểu thời gian, nên $a$ thuộc kiểu không gian hoặc bằng không. (c) Tốc độ không đổi, nên $\gamma_u$ là hằng số và $a^0 = c\,d\gamma_u/d\tau = 0$. Với phần không gian, $U^i = \gamma_u u_i$, và $d/d\tau = \gamma_u\,d/dt$. Vậy phần không gian của $a$ bằng $\gamma_u^2$ nhân với gia tốc $d\mathbf{u}/dt$, gia tốc này hướng vào tâm với độ lớn $u^2/r$. Độ lớn của nó là $\gamma_u^2 u^2/r = (\gamma_u^2 - 1)\,c^2/r = 859{,}25 \times (2{,}998 \times 10^8)^2/7{,}0 = \qty{1.10e19}{m/s^2}$. Chia cho $g = \qty{9.81}{m/s^2}$, ta được $1{,}1 \times 10^{18}\,g$. Đó chính là gia tốc khoảng $10^{18}\,g$ mà các muon chịu trong hệ quy chiếu của chính chúng, như @sec:tdl-storage-ring đã nói.
:::
