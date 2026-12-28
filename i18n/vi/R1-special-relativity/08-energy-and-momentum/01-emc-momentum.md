---
title: Động lượng bảo toàn trong mọi hệ quy chiếu
source: content/R1-special-relativity/08-energy-and-momentum/01-emc-momentum.md
source_hash: "bbe797c3"
translator: agent
reviewed_by: ""
---

Trong cơ học Newton, động lượng của một vật là $m\mathbf{u}$, và tổng động lượng của các vật chỉ đẩy lẫn nhau thì không đổi. Định luật này đúng trong mọi hệ quy chiếu Galilei, vì vận tốc cộng với nhau theo phép cộng thông thường. Trong thuyết tương đối, vận tốc cộng theo @eq:lrt-add-across, và các tổng không còn khớp nữa. @sec:fvc-four-momentum đã lấy phần không gian của động lượng bốn chiều làm động lượng, vì một định luật viết bằng vectơ bốn chiều thì đúng trong mọi hệ quy chiếu. Mục này để một va chạm chọn ra động lượng. Lập luận này là của Lewis và Tolman [@lewis1909].

## Một va chạm sượt

Alice đứng yên trong hệ quy chiếu $S$, còn Bob đứng yên trong hệ quy chiếu $S'$, chuyển động với tốc độ $v$ dọc trục $x$ của $S$. Mỗi người có một quả bóng, và hai quả bóng giống hệt nhau. Alice ném quả bóng $A$ của mình theo chiều $+y$ với tốc độ $u$. Bob ném quả bóng $B$ của mình theo chiều $-y'$ với cùng tốc độ $u$, đo bằng đồng hồ và thước của chính anh. Hai quả bóng gặp nhau, chạm vào nhau rồi nảy ngược lại. Alice thấy quả bóng của mình quay thẳng về theo chiều $-y$ với tốc độ $u$.

Cách bố trí này có tính đối xứng. Quay hình vẽ của $S$ nửa vòng, nó trở thành hình vẽ của $S'$, với vai trò của hai quả bóng đổi cho nhau. Vậy Bob thấy quả bóng của mình quay thẳng về theo chiều $+y'$ với tốc độ $u$. Mỗi quả bóng giữ nguyên phần $x$ của vận tốc, vì lực đẩy giữa hai quả bóng hướng theo $y$.

Alice đo vận tốc quả bóng của Bob bằng @eq:lrt-add-across. Trong $S'$ quả bóng $B$ có $u'_x = 0$ và $u'_y = \mp u$, nên trong $S$ nó có

$$
u_x = v, \qquad u_y = \mp \frac{u}{\gamma_v} ,
$$ {#eq:emc-ball-b}

với $\gamma_v = 1/\sqrt{1 - v^2/c^2}$. Quả bóng $B$ đi ngang chậm hơn quả bóng $A$, theo hệ số $1/\gamma_v$, vì đồng hồ của Bob chạy chậm trong $S$. @fig:emc-collision vẽ các vận tốc với $u = 0{,}5c$ và $v = 0{,}6c$. Trước va chạm, quả bóng $A$ có vận tốc $(0; 0{,}5c)$, còn quả bóng $B$ có $(0{,}6c; -0{,}4c)$.

::: figure fig:emc-collision {fig=r1-08-collision width=1 interactive=emc-collision}
Vận tốc của hai quả bóng giống nhau trong một va chạm sượt, với $u = 0{,}5c$ và $v = 0{,}6c$, vẽ từ cùng một điểm, theo đơn vị $c$. Mũi tên liền là trước va chạm, mũi tên nét đứt là sau va chạm. (a) Trong hệ quy chiếu $S$ của Alice, quả bóng $A$ đi lên với tốc độ $0{,}5c$ rồi quay xuống. Quả bóng $B$ chuyển động với $(0{,}6; -0{,}4)$ và rời đi với $(0{,}6; 0{,}4)$. (b) Trong hệ quy chiếu $S'$ của Bob, vẫn va chạm ấy quay nửa vòng, với vai trò của $A$ và $B$ đổi cho nhau.
:::

Hãy tính động lượng của Newton theo $y$ trong $S$. Quả bóng $A$ làm nó thay đổi một lượng $m(-0{,}5c) - m(0{,}5c) = -1{,}0\,mc$. Quả bóng $B$ làm nó thay đổi một lượng $m(0{,}4c) - m(-0{,}4c) = +0{,}8\,mc$. Tổng thay đổi $-0{,}2\,mc$. Trong $S$ động lượng của Newton không được bảo toàn, và do tính đối xứng, nó cũng không được bảo toàn trong $S'$. Phải có một động lượng khác thay thế nó.

## Động lượng đúng

Giả sử động lượng của một vật chuyển động với vận tốc $\mathbf{u}$ là $f(u)\,m\mathbf{u}$. Hệ số $f$ phụ thuộc vào tốc độ $u$ nhưng không phụ thuộc vào hướng, vì không gian không có hướng nào được ưu tiên. Ở tốc độ thấp, động lượng phải là của Newton, nên $f(0) = 1$.

::: derivation der:emc-momentum (Động lượng suy ra từ va chạm)
Gọi $w$ là tốc độ của quả bóng $B$ trong $S$. Theo @eq:emc-ball-b, $w^2 = v^2 + u^2/\gamma_v^2$, cả trước và sau va chạm. Trong $S$, quả bóng $A$ thay đổi động lượng theo $y$ một lượng $-2f(u)\,mu$. Quả bóng $B$ thay đổi nó một lượng $+2f(w)\,mu/\gamma_v$. Tổng phải không đổi, nên

$$
f(u) = \frac{f(w)}{\gamma_v} .
$$

Hệ thức này đúng với mọi $u$. Cho $u$ tiến tới không. Khi đó $f(u)$ tiến tới 1, và $w$ tiến tới $v$, nên $1 = f(v)/\gamma_v$. Hệ số cần tìm là hệ số Lorentz của tốc độ, $f(v) = \gamma_v$.

Hãy kiểm tra với $u$ bất kì. Với $f = \gamma$, điều kiện trở thành $\gamma_u = \gamma_w/\gamma_v$. Tốc độ của $B$ cho

$$
1 - \frac{w^2}{c^2} = 1 - \frac{v^2}{c^2} - \frac{u^2}{c^2}\left( 1 - \frac{v^2}{c^2} \right) = \left( 1 - \frac{v^2}{c^2} \right)\left( 1 - \frac{u^2}{c^2} \right) .
$$

Lấy căn bậc hai rồi nghịch đảo, ta được $\gamma_w = \gamma_v \gamma_u$. Đây là @eq:fvc-gamma-product với $u'_x = 0$. Vậy $\gamma_w/\gamma_v = \gamma_u$, và điều kiện đúng ở mọi tốc độ.
:::

Do đó động lượng của một vật khối lượng $m$ chuyển động với vận tốc $\mathbf{u}$ là

$$
\mathbf{p} = \gamma_u m\mathbf{u} = \frac{m\mathbf{u}}{\sqrt{1 - u^2/c^2}} .
$$ {#eq:emc-momentum}

Đây là động lượng tương đối tính của Q1 Chương 2, và là phần không gian của động lượng bốn chiều trong @eq:fvc-four-momentum. Với các quả bóng của @fig:emc-collision, $\gamma_u = 1/\sqrt{0{,}75} = 1{,}1547$ và $\gamma_w = 1{,}25 \times 1{,}1547 = 1{,}4434$. Quả bóng $A$ thay đổi động lượng theo $y$ một lượng $-2 \times 1{,}1547 \times 0{,}5\,mc = -1{,}1547\,mc$. Quả bóng $B$ thay đổi nó một lượng $+2 \times 1{,}4434 \times 0{,}4\,mc = +1{,}1547\,mc$. Tổng được bảo toàn. Vì @eq:emc-momentum là phần không gian của một vectơ bốn chiều, một tổng được bảo toàn trong một hệ quy chiếu thì được bảo toàn trong mọi hệ (@sec:fvc-four-momentum).

Hệ số $\gamma_u$ thuộc về động lượng. Khối lượng $m$ là cùng một con số ở mọi tốc độ. @fig:emc-curves cho thấy $p/mc = \beta_u\gamma_u$, với $\beta_u = u/c$, bám theo $\beta_u$ của Newton ở tốc độ thấp và tăng không giới hạn khi $u$ tiến gần $c$.

## Động lượng của Newton và hệ quy chiếu ở giữa

Trong một hệ quy chiếu chuyển động với tốc độ $c/3$ dọc $x$, hai quả bóng chuyển động với tốc độ $c/3$ theo hai chiều ngược nhau dọc $x$. Hai vận tốc $0{,}333c$ cộng lại thành $0{,}6c$ theo @eq:lrt-add, đúng như phải thế. Trong hệ quy chiếu ở giữa ấy, hai quả bóng là ảnh gương của nhau. Vận tốc theo $y$ của chúng bằng nhau và ngược chiều, cả trước và sau va chạm. Vậy ở đó động lượng của Newton được bảo toàn, nhờ tính đối xứng. Trong mọi hệ quy chiếu khác dọc $x$, nó không được bảo toàn. Trong hình động của @fig:emc-collision, bạn có thể trượt hệ quy chiếu từ $S$ sang $S'$ và thấy tổng động lượng của Newton đổi dấu tại $c/3$. Tổng các $\gamma_u m u_y$ thì luôn bằng không.

## Lực và động lượng

Newton viết định luật thứ hai của ông dưới dạng tốc độ biến thiên của động lượng, $\mathbf{F} = d\mathbf{p}/dt$. Trong thuyết tương đối, định luật giữ nguyên dạng này, với động lượng của @eq:emc-momentum. Khi đó một lực không đổi làm động lượng tăng tỉ lệ với thời gian, $p = Ft$ nếu xuất phát từ trạng thái đứng yên. Tốc độ suy ra bằng cách giải @eq:emc-momentum theo $u$:

$$
\frac{u}{c} = \frac{p}{\sqrt{p^2 + m^2c^2}} = \frac{Ft}{\sqrt{F^2t^2 + m^2c^2}} .
$$ {#eq:emc-constant-force}

Động lượng tăng không giới hạn, trong khi tốc độ vẫn nhỏ hơn $c$.

::: example ex:emc-push (Một electron bị điện trường đẩy)
Một điện trường \qty{1}{MV/m} đẩy một electron dọc $x$ từ trạng thái đứng yên. Tìm tốc độ của nó sau \qty{1}{ns} và sau \qty{10}{ns}, rồi so sánh với Newton.

*Lời giải.* Lực là $eE$, lực này làm năng lượng của electron tăng \qty{1}{MeV} trên mỗi mét. Trong thời gian $t$, tích $pc$ tăng một lượng $Fct = \qty{1}{MeV/m} \times \qty{0.29979}{m/ns} \times t$. Sau \qty{1}{ns}, $pc = \qty{0.29979}{MeV}$. Electron có $mc^2 = \qty{0.51100}{MeV}$, nên theo @eq:emc-constant-force, $u/c = 0{,}29979/\sqrt{0{,}29979^2 + 0{,}51100^2} = 0{,}29979/0{,}59245 = 0{,}50602$. Newton cho $u/c = p/mc = 0{,}29979/0{,}51100 = 0{,}58668$. Sau \qty{10}{ns}, $pc = \qty{2.9979}{MeV}$ và $u/c = 2{,}9979/3{,}0412 = 0{,}98578$, trong khi Newton cho $5{,}8668$.

*Kiểm tra.* Lúc đầu hai tốc độ trùng nhau. Sau một nano giây, Newton đã nhanh quá 16%, và sau mười nano giây thì tốc độ của Newton vượt cả ánh sáng. Động lượng như nhau trong cả hai lý thuyết, $Ft$; tốc độ đi kèm với nó thì khác.
:::

::: check chk:emc-momentum
1. Trong va chạm của @fig:emc-collision, Bob ném quả bóng với tốc độ $0{,}3c$, còn $v = 0{,}6c$ như trước. Tìm vận tốc của quả bóng $B$ trong $S$ trước va chạm.
2. Tìm động lượng của một proton ở $0{,}6c$ theo MeV/$c$, và động lượng mà Newton sẽ gán cho nó.
3. Vì sao phép suy luận cho $u$ tiến tới không, và vì sao kết quả vẫn đúng khi $u$ lớn?
4. Một lực không đổi tác dụng lên một vật xuất phát từ trạng thái đứng yên. Động lượng của nó có giới hạn trên không? Tốc độ của nó thì sao?
:::
