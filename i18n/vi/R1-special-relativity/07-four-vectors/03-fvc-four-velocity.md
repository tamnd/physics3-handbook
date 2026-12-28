---
title: Vận tốc bốn chiều
source: content/R1-special-relativity/07-four-vectors/03-fvc-four-velocity.md
source_hash: "c041b95d"
translator: agent
reviewed_by: ""
---

@sec:fvc-four-vectors đã thấy rằng bốn số $(c, u_x, u_y, u_z)$ không làm thành một vectơ bốn chiều. Thủ phạm là khoảng thời gian $\Delta t$ của một hệ quy chiếu. Vận tốc là một độ dịch chuyển chia cho $\Delta t$, mà $\Delta t$ thay đổi từ hệ quy chiếu này sang hệ quy chiếu khác. Thời gian riêng dọc theo đường vũ trụ của vật thì như nhau trong mọi hệ quy chiếu (@sec:twn-proper-time). Chia cho nó, ta được một vectơ bốn chiều.

## Định nghĩa

Lấy hai sự kiện gần nhau trên đường vũ trụ của một vật. Độ dịch chuyển giữa chúng là $dx^\mu$, và thời gian riêng giữa chúng là $d\tau$.

::: definition def:fvc-four-velocity (Vận tốc bốn chiều)
**Vận tốc bốn chiều** của một vật là độ dịch chuyển dọc theo đường vũ trụ của nó trên một đơn vị thời gian riêng của nó:

$$
U^\mu = \frac{dx^\mu}{d\tau} .
$$ {#eq:fvc-four-velocity}
:::

Độ dịch chuyển $dx^\mu$ là một vectơ bốn chiều, còn $d\tau$ là một bất biến Lorentz. Một vectơ bốn chiều chia cho một bất biến là một vectơ bốn chiều, nên $U$ là một vectơ bốn chiều.

Các thành phần suy ra từ @eq:twn-proper-time. Cho vật chuyển động với vận tốc $\mathbf{u} = (u_x, u_y, u_z)$ trong $S$, với tốc độ $u$. Viết $\gamma_u = 1/\sqrt{1 - u^2/c^2}$ cho hệ số Lorentz của vật, để phân biệt nó với $\gamma$ của một phép chuyển hệ. Khi đó $d\tau = dt/\gamma_u$, nên $dt/d\tau = \gamma_u$. Thành phần thời gian là $U^0 = c\,dt/d\tau = \gamma_u c$. Thành phần $x$ là $U^1 = (dx/dt)(dt/d\tau) = \gamma_u u_x$, và các thành phần $y$ và $z$ suy ra theo cùng cách. Gộp lại,

$$
U^\mu = \gamma_u\,(c, u_x, u_y, u_z) .
$$ {#eq:fvc-u-components}

Đây là cột $(c, u_x, u_y, u_z)$ của @sec:fvc-four-vectors, nhân với $\gamma_u$. Thừa số $\gamma_u$ chính là thừa số chung bị thiếu ở đó. Với vật chuyển động ở $0{,}8c$, $\gamma_u = 5/3$ và $U = (\tfrac{5}{3}c, \tfrac{4}{3}c, 0, 0)$. Phép chuyển hệ với tốc độ $0{,}6c$ cho $U'^0 = 1{,}25 \times (\tfrac{5}{3} - 0{,}6 \times \tfrac{4}{3})\,c = \tfrac{13}{12}c$ và $U'^1 = 1{,}25 \times (\tfrac{4}{3} - 0{,}6 \times \tfrac{5}{3})\,c = \tfrac{5}{12}c$. Trong $S'$, vật chuyển động với tốc độ $u' = 5/13 = 0{,}385c$, với $\gamma_{u'} = 1/\sqrt{1 - 25/169} = 13/12$. Vậy $\gamma_{u'}(c, u') = (\tfrac{13}{12}c, \tfrac{5}{12}c)$, đúng như phép chuyển hệ đã cho.

## Chuẩn bằng $c^2$

Bốn thành phần của $U$ không tự do. Chuẩn của nó là cố định.

::: derivation der:fvc-norm (Chuẩn của vận tốc bốn chiều)
Theo @eq:fvc-scalar và @eq:fvc-u-components,

$$
U \cdot U = \gamma_u^2 c^2 - \gamma_u^2 \left( u_x^2 + u_y^2 + u_z^2 \right) = \gamma_u^2 \left( c^2 - u^2 \right) .
$$

Đưa $c^2$ ra ngoài ngoặc. Phần còn lại là $\gamma_u^2 (1 - u^2/c^2)$, bằng 1 theo định nghĩa của $\gamma_u$. Vậy

$$
U \cdot U = c^2 .
$$ {#eq:fvc-u-norm}
:::

Mọi vật đều có vận tốc bốn chiều với chuẩn $c^2$, trong mọi hệ quy chiếu. Một vật đứng yên trong $S$ có $U = (c, 0, 0, 0)$, và mọi vận tốc bốn chiều khác đều là vận tốc này nhìn từ một hệ quy chiếu khác. Vận tốc bốn chiều thuộc kiểu thời gian, và $U^0 = \gamma_u c$ dương, nên nó chỉ vào nửa trên của nón ánh sáng. Một vật có ba thành phần vận tốc, còn vận tốc bốn chiều của nó có bốn thành phần ràng buộc bởi một điều kiện.

Với một vật chuyển động dọc theo $x$, hãy chia $U$ cho $c$. Khi đó mũi tên $U/c = (\gamma_u, \beta_u\gamma_u)$, với $\beta_u = u/c$, kết thúc trên hypebol

$$
\left( \frac{U^0}{c} \right)^2 - \left( \frac{U^1}{c} \right)^2 = 1 .
$$

Đó là hypebol của @eq:std-hyperbola. Mũi tên $U/c$ kết thúc tại sự kiện $(\beta_u\gamma_u, \gamma_u)$, vạch đầu tiên trên trục thời gian của hệ quy chiếu mà vật đứng yên trong đó. Vậy vận tốc bốn chiều hướng dọc theo đường vũ trụ của vật, và đầu mút của nó đánh dấu một đơn vị thời gian của chính vật. Khi tốc độ tăng, đầu mút trượt lên trên hypebol về phía tia sáng, nhưng không bao giờ chạm tới tia ấy (@fig:fvc-hyperbola). Với độ nhanh của @eq:lrt-rapidity, đầu mút là điểm $(\sinh\phi, \cosh\phi)$.

::: figure fig:fvc-hyperbola {fig=r1-07-hyperbola width=0.75 interactive=fvc-hyperbola}
Vận tốc bốn chiều của các vật chuyển động dọc theo $x$, chia cho $c$, với $U^1/c$ theo chiều ngang và $U^0/c$ theo chiều đứng. Một vật đứng yên có mũi tên $(0, 1)$. Các vật ở $0{,}6c$ và $0{,}8c$ có các mũi tên tới $(0{,}75, 1{,}25)$ và $(1{,}33, 1{,}67)$. Mọi đầu mút đều nằm trên hypebol $(U^0/c)^2 - (U^1/c)^2 = 1$, hypebol này tiến sát tia sáng nét đứt nhưng không bao giờ gặp nó.
:::

Phần không gian của $U$ có thể lớn hơn $c$. Một vật ở $0{,}8c$ có $U^1 = \tfrac{4}{3}c$. Điều này không vi phạm định luật nào, vì $U^1 = dx/d\tau$ không phải là một tốc độ. Nó chia một quãng đường trong $S$ cho một khoảng thời gian trên đồng hồ của vật. Tốc độ trong $S$ là $u = c\,U^1/U^0$, và nó luôn nhỏ hơn $c$.

::: example ex:fvc-muon (Vận tốc bốn chiều của một muon trong vòng lưu trữ)
*Bài toán.* Các muon với $\gamma_u = 29{,}33$ chạy vòng trong vòng lưu trữ của @sec:tdl-storage-ring. Tìm vận tốc bốn chiều của một muon vào lúc nó chuyển động dọc theo $x$, và một phần tư vòng sau đó, khi nó chuyển động dọc theo $y$. Kiểm tra chuẩn của nó. Trong hệ quy chiếu của vòng, muon đi được bao xa trong một thời gian sống trung bình đo trên đồng hồ của chính nó, $\tau_\mu = \qty{2.197}{\micro s}$?

*Lời giải.* Phần không gian của $U$ có độ lớn $\gamma_u u = c\sqrt{\gamma_u^2 - 1}$, vì $\gamma_u^2 u^2/c^2 = \gamma_u^2 - 1$. Với $\gamma_u^2 = 860{,}25$, độ lớn này là $c\sqrt{859{,}25} = 29{,}313c$. Khi muon chuyển động dọc theo $x$, $U = (29{,}33c, 29{,}313c, 0, 0)$. Một phần tư vòng sau đó, $U = (29{,}33c, 0, 29{,}313c, 0)$. Cả hai lần, chuẩn đều là $(860{,}25 - 859{,}25)\,c^2 = c^2$. Các thành phần không gian quay theo chuyển động, còn chuẩn giữ nguyên. Trên đồng hồ của chính nó, muon tiến thêm $U^i\,d\tau$ trong mỗi khoảng thời gian ngắn $d\tau$. Trong một thời gian sống trung bình, nó đi được $29{,}313 \times c\,\tau_\mu = 29{,}313 \times \qty{658.6}{m} = \qty{19.3}{km}$ trong hệ quy chiếu của vòng.

*Kiểm tra.* @ex:tdl-ring đã tìm ra cùng con số 19,3 km từ thời gian sống bị giãn, $\gamma_u \tau_\mu = \qty{64.44}{\micro s}$, và từ tốc độ. Ở đây thành phần thời gian cho thời gian sống ấy: các đồng hồ của vòng tiến thêm $U^0 \tau_\mu / c = 29{,}33 \times 2{,}197 = \qty{64.44}{\micro s}$. Tốc độ là $c\,U^1/U^0 = 29{,}313/29{,}33 = 0{,}99942c$, như ở @ex:tdl-ring.
:::

## Cộng vận tốc bằng ma trận

Vận tốc bốn chiều biến phép cộng vận tốc thành một phép nhân duy nhất giữa một ma trận và một cột.

::: derivation der:fvc-add (Cộng vận tốc bằng vận tốc bốn chiều)
Cho $S'$ chuyển động với tốc độ $v = \beta c$ dọc theo trục $x$ của $S$, với hệ số Lorentz $\gamma$. Một vật chuyển động trong $S'$ với vận tốc $(u'_x, u'_y, 0)$ và hệ số Lorentz $\gamma_{u'}$. Theo @eq:fvc-u-components, vận tốc bốn chiều của nó trong $S'$ là

$$
U'^\mu = \gamma_{u'}\,(c, u'_x, u'_y, 0) .
$$

Theo @eq:lrt-inverse, đường trở về từ $S'$ sang $S$ là phép chuyển hệ với $-\beta$. Nó chỉ làm thay đổi thành phần thời gian và thành phần $x$:

$$
U^0 = \gamma\,(U'^0 + \beta U'^1) = \gamma\gamma_{u'}\,c\left(1 + \frac{u'_x v}{c^2}\right) , \qquad U^1 = \gamma\,(U'^1 + \beta U'^0) = \gamma\gamma_{u'}\,(u'_x + v) ,
$$

còn $U^2 = U'^2 = \gamma_{u'} u'_y$. Theo @eq:fvc-u-components, mỗi thành phần của vận tốc trong $S$ bằng $c$ nhân với một thành phần không gian của $U$, chia cho $U^0$. Thực hiện phép chia, các thừa số $\gamma_{u'}$ triệt tiêu nhau:

$$
u_x = \frac{u'_x + v}{1 + u'_x v/c^2} , \qquad u_y = \frac{u'_y}{\gamma\,(1 + u'_x v/c^2)} .
$$

Đó là các quy tắc của @eq:lrt-add-across. Thành phần thời gian cho thêm một kết quả nữa, vì $U^0 = \gamma_u c$:

$$
\gamma_u = \gamma\,\gamma_{u'} \left( 1 + \frac{u'_x v}{c^2} \right) .
$$ {#eq:fvc-gamma-product}
:::

Hệ số Lorentz của tổng là tích của hai hệ số, nhân với một hiệu chỉnh theo hướng. Với hai tốc độ $0{,}5c$ trên cùng một đường thẳng, $1{,}1547^2 \times 1{,}25 = 1{,}667$, đúng hệ số của $0{,}8c$ đã tìm ở @ex:lrt-two-halves. Với một vận tốc vuông góc với chuyển động, $u'_x = 0$, các hệ số nhân với nhau một cách chính xác. @sec:lrt-velocities đã theo dõi hai sự kiện qua phép biến đổi để tìm ra cùng các quy tắc ấy. Ở đây chỉ cần một phép chuyển hệ cho một cột, và vectơ bốn chiều lo phần sổ sách.

::: check chk:fvc-four-velocity
1. Tìm vận tốc bốn chiều của một vật chuyển động với tốc độ $0{,}6c$ dọc theo $x$, và kiểm tra chuẩn của nó.
2. Một vật có $U^0 = 2c$. Nó chuyển động nhanh bao nhiêu?
3. $(c, c, 0, 0)$ có thể là một vận tốc bốn chiều không? Còn $(2c, c, 0, 0)$ thì sao?
4. Một vật đứng yên trong một hệ quy chiếu $S'$ chuyển động với tốc độ $\beta c$ dọc theo $S$. Dùng phép chuyển hệ trở về $S$ để tìm vận tốc bốn chiều của nó trong $S$.
:::
