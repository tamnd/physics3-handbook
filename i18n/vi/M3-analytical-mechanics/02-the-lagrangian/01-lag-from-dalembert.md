---
title: Từ d'Alembert đến Lagrange
source: content/M3-analytical-mechanics/02-the-lagrangian/01-lag-from-dalembert.md
source_hash: "e6d1e73c"
translator: agent:m1ch12
reviewed_by: ""
---

Nguyên lí d'Alembert theo tọa độ suy rộng, @eq:cns-dalembert-q, cho mỗi tọa độ một phương trình, không có phản lực liên kết. Nhưng nó vẫn chứa gia tốc $\ddot{\mathbf{r}}_i$ của từng hạt, mà gia tốc thì khó viết. Quả nặng dưới của con lắc kép có gia tốc gồm bốn số hạng: một dọc mỗi thanh và một vuông góc với mỗi thanh. Vận tốc của nó dễ viết hơn. Động năng ở @eq:cns-double-pendulum-k chỉ cần đạo hàm bậc nhất của các vị trí. Mục này viết lại các số hạng quán tính qua động năng, và phương trình Lagrange hiện ra.

## Các số hạng quán tính

Xét các liên kết holonom, để các $\delta q_j$ trong @eq:cns-dalembert-q độc lập với nhau. Khi đó từng ngoặc phải tự bằng không, và

$$
\sum_{i=1}^{N} m_i\ddot{\mathbf{r}}_i\cdot\frac{\partial\mathbf{r}_i}{\partial q_j} = Q_j , \qquad j = 1, \ldots, n ,
$$ {#eq:lag-inertia-q}

với các lực suy rộng $Q_j$ của @eq:cns-generalized-force ở vế phải. Vế trái là số hạng quán tính của tọa độ $q_j$. Với hạt cườm trên vòng, $\partial\mathbf{r}/\partial\theta = R\,\mathbf{e}_\theta$, một vectơ dài $R$ dọc theo dây. Vế trái khi đó là $mR^2\ddot\theta$: khối lượng, nhân phần gia tốc dọc dây, nhân $R$.

Liệu có viết được vế trái của @eq:lag-inertia-q chỉ bằng động năng không? Hai tính chất của vận tốc cho thấy là được.

## Hai tính chất của vận tốc

Theo @eq:cns-velocity, mỗi vận tốc $\dot{\mathbf{r}}_i$ là một hàm của các tọa độ $q_j$, các tốc độ biến thiên $\dot q_j$ và thời gian. Vì thế động năng $K = \sum_i \tfrac12 m_i\dot{\mathbf{r}}_i^{\,2}$ là một hàm $K(q, \dot q, t)$, và các $q_j$ cùng các $\dot q_j$ là những biến riêng rẽ của nó. Đạo hàm riêng $\partial K/\partial\dot q_j$ thay đổi một tốc độ biến thiên và giữ cố định mọi tọa độ, các tốc độ khác và thời gian. Chỉ sau khi lấy đạo hàm xong, bạn mới đưa vào một chuyển động, với $\dot q_j(t)$ là tốc độ biến thiên của $q_j(t)$.

Với hạt cườm, $K = \tfrac12 mR^2\dot\theta^2$, nên $\partial K/\partial\dot\theta = mR^2\dot\theta$ và $\partial K/\partial\theta = 0$. Với con lắc kép, $\partial K/\partial\theta_1$ khác không, vì thừa số $\cos(\theta_1 - \theta_2)$ trong @eq:cns-double-pendulum-k.

Tính chất thứ nhất suy ra ngay từ @eq:cns-velocity. Lấy đạo hàm nó theo $\dot q_j$. Chỉ một số hạng chứa $\dot q_j$, và thừa số của nó chỉ phụ thuộc $q$ và $t$, nên

$$
\frac{\partial\dot{\mathbf{r}}_i}{\partial\dot q_j} = \frac{\partial\mathbf{r}_i}{\partial q_j} .
$$ {#eq:lag-dots}

Các dấu chấm triệt tiêu nhau. Với hạt cườm, $\dot{\mathbf{r}} = R\dot\theta\,\mathbf{e}_\theta$, và cả hai vế đều là $R\,\mathbf{e}_\theta$.

Tính chất thứ hai nói về tốc độ biến thiên của $\partial\mathbf{r}_i/\partial q_j$, một hàm của $q$ và $t$. Dọc theo một chuyển động, quy tắc dây chuyền cho tốc độ biến thiên của nó, giống như @eq:cns-velocity cho tốc độ biến thiên của $\mathbf{r}_i$:

$$
\frac{\mathrm{d}}{\mathrm{d}t}\frac{\partial\mathbf{r}_i}{\partial q_j} = \sum_{l=1}^{n} \frac{\partial^2\mathbf{r}_i}{\partial q_l\,\partial q_j}\,\dot q_l + \frac{\partial^2\mathbf{r}_i}{\partial t\,\partial q_j} = \frac{\partial\dot{\mathbf{r}}_i}{\partial q_j} .
$$ {#eq:lag-swap}

Bước cuối là @eq:cns-velocity lấy đạo hàm theo $q_j$, với thứ tự của hai đạo hàm riêng được đổi chỗ, điều được phép với các hàm trơn (math3:N2). Đạo hàm theo thời gian và đạo hàm theo $q_j$ có thể đổi chỗ cho nhau. Với hạt cườm, $\mathbf{e}_\theta$ quay khi $\theta$ thay đổi, và cả hai vế đều là $-R\dot\theta\,\mathbf{e}_r$, với $\mathbf{e}_r$ là vectơ đơn vị từ tâm đến hạt cườm.

## Phương trình Lagrange

Bây giờ đưa hai tính chất vào số hạng quán tính.

::: derivation der:lag-lagrange (Phương trình Lagrange từ nguyên lí d'Alembert)
Lấy một hạt ở vế trái của @eq:lag-inertia-q, và dùng quy tắc đạo hàm tích theo chiều ngược:
$$ m_i\ddot{\mathbf{r}}_i\cdot\frac{\partial\mathbf{r}_i}{\partial q_j} = \frac{\mathrm{d}}{\mathrm{d}t}\Bigl(m_i\dot{\mathbf{r}}_i\cdot\frac{\partial\mathbf{r}_i}{\partial q_j}\Bigr) - m_i\dot{\mathbf{r}}_i\cdot\frac{\mathrm{d}}{\mathrm{d}t}\frac{\partial\mathbf{r}_i}{\partial q_j} . $$
Thay $\partial\mathbf{r}_i/\partial q_j$ ở số hạng đầu bằng @eq:lag-dots, và thừa số cuối của số hạng thứ hai bằng @eq:lag-swap:
$$ m_i\ddot{\mathbf{r}}_i\cdot\frac{\partial\mathbf{r}_i}{\partial q_j} = \frac{\mathrm{d}}{\mathrm{d}t}\Bigl(m_i\dot{\mathbf{r}}_i\cdot\frac{\partial\dot{\mathbf{r}}_i}{\partial\dot q_j}\Bigr) - m_i\dot{\mathbf{r}}_i\cdot\frac{\partial\dot{\mathbf{r}}_i}{\partial q_j} . $$
Đạo hàm của $\tfrac12 m_i\dot{\mathbf{r}}_i^{\,2}$ theo $\dot q_j$ là $m_i\dot{\mathbf{r}}_i\cdot\partial\dot{\mathbf{r}}_i/\partial\dot q_j$, và điều tương tự đúng với $q_j$. Vậy ngoặc là $\partial K_i/\partial\dot q_j$ và số hạng cuối là $\partial K_i/\partial q_j$, với $K_i$ là động năng của hạt $i$. Cộng theo các hạt, và @eq:lag-inertia-q trở thành
$$
\frac{\mathrm{d}}{\mathrm{d}t}\frac{\partial K}{\partial\dot q_j} - \frac{\partial K}{\partial q_j} = Q_j , \qquad j = 1, \ldots, n .
$$ {#eq:lag-lagrange-k}
:::

Đây là $n$ phương trình cho $n$ tọa độ. Chúng chứa động năng như một hàm của các $q$ và các $\dot q$, cùng các lực suy rộng của các lực tác dụng. Không có gia tốc của hạt nào xuất hiện, và không có phản lực liên kết nào. Các liên kết có thể chuyển động, vì @eq:cns-velocity cho phép một số hạng $\partial\mathbf{r}_i/\partial t$. Chúng phải là liên kết holonom, vì bước đến @eq:lag-inertia-q cần các $\delta q_j$ độc lập.

::: example ex:lag-hoop-k (Hạt cườm trên vòng tính từ động năng)
*Bài toán.* Tìm phương trình chuyển động của hạt cườm trên một vòng cố định từ @eq:lag-lagrange-k.

*Lời giải.* Động năng là $K = \tfrac12 mR^2\dot\theta^2$. Trọng lực có lực suy rộng $Q_\theta = -mgR\sin\theta$, theo @eq:cns-generalized-force hoặc từ $U = -mgR\cos\theta$. Khi đó
$$ \frac{\partial K}{\partial\dot\theta} = mR^2\dot\theta , \qquad \frac{\mathrm{d}}{\mathrm{d}t}\frac{\partial K}{\partial\dot\theta} = mR^2\ddot\theta , \qquad \frac{\partial K}{\partial\theta} = 0 , $$
và @eq:lag-lagrange-k cho $mR^2\ddot\theta = -mgR\sin\theta$, tức là $\ddot\theta = -(g/R)\sin\theta$.

*Kiểm tra.* Đây là phương trình của con lắc, @eq:sho-pendulum, với chiều dài $R$, như trong @ex:cns-hoop-two-ways. Với góc nhỏ, hạt cườm dao động với chu kì $2\pi\sqrt{R/g}$.
:::

## Hàm Lagrange

Hầu hết các lực tác dụng trong cơ học đến từ một thế năng $U(q, t)$: trọng lực, lực lò xo, lực hấp dẫn giữa các vật. Với chúng, @sec:cns-virtual-work đã chỉ ra rằng $Q_j = -\partial U/\partial q_j$. Chuyển số hạng này sang vế trái của @eq:lag-lagrange-k. Vì $U$ không phụ thuộc các tốc độ biến thiên, $\partial U/\partial\dot q_j = 0$, và có thể đưa $U$ vào trong đạo hàm thứ nhất mà không mất gì. Định nghĩa **hàm Lagrange**

$$
\mathcal{L}(q, \dot q, t) = K - U .
$$ {#eq:lag-lagrangian}

Khi đó @eq:lag-lagrange-k trở thành **phương trình Lagrange**:

$$
\frac{\mathrm{d}}{\mathrm{d}t}\frac{\partial\mathcal{L}}{\partial\dot q_j} - \frac{\partial\mathcal{L}}{\partial q_j} = 0 , \qquad j = 1, \ldots, n .
$$ {#eq:lag-euler-lagrange}

Giờ đây một hàm vô hướng chứa toàn bộ chuyển động của hệ, và $n$ phương trình suy ra từ nó bằng phép lấy đạo hàm. @fig:lag-steps cho thấy mỗi bước giữ lại những gì. Các định luật Newton cần mọi hạt, mọi lực và mọi vectơ. Nguyên lí d'Alembert bỏ đi phản lực liên kết. Phương trình Lagrange bỏ luôn các vectơ, và giữ lại hai hàm vô hướng của các tọa độ. Vì sao là $K - U$, mà không phải năng lượng $K + U$? Dấu trừ đến từ việc chuyển $Q_j = -\partial U/\partial q_j$ sang vế trái, và Chương 3 cho nó một ý nghĩa riêng.

::: figure fig:lag-steps {fig=m3-02-steps width=1}
Ba con đường đến phương trình chuyển động. Các định luật Newton: $3N$ phương trình, với phản lực liên kết là ẩn số. Nguyên lí d'Alembert: $n$ phương trình, không có phản lực liên kết, nhưng có gia tốc của từng hạt. Phương trình Lagrange: $n$ phương trình từ một hàm duy nhất $\mathcal{L} = K - U$ của các tọa độ suy rộng và tốc độ biến thiên của chúng.
:::

Hàm Lagrange có đơn vị của năng lượng, nhưng nó không phải là năng lượng. Năng lượng là $K + U$. Dấu trừ của $K - U$ đến từ việc chuyển $Q_j$ sang vế trái, nên nó là chuyện ghi chép, không phải một phát biểu về năng lượng. Với một quả bóng ném thẳng lên, $K + U$ giữ nguyên trong suốt chuyến bay, còn $K - U$ giảm từ giá trị lúc ném xuống $-U$ ở đỉnh. Chương 3 cho $\mathcal{L}$ một ý nghĩa riêng.

Phép kiểm tra đầu tiên của công thức là một trường hợp bạn đã biết. Xét một hạt trong tọa độ Descartes, với $\mathcal{L} = \tfrac12 m(\dot x^2 + \dot y^2 + \dot z^2) - U(x, y, z)$. Khi đó $\partial\mathcal{L}/\partial\dot x = m\dot x$ và $\partial\mathcal{L}/\partial x = -\partial U/\partial x$, và @eq:lag-euler-lagrange cho $m\ddot x = -\partial U/\partial x$. Cùng với $y$ và $z$, đây là định luật II Newton, @eq:second-law, cho lực $-\nabla U$. Phương trình Lagrange không chứa vật lí mới. Chúng là định luật Newton ở một dạng đúng trong mọi hệ tọa độ.

::: example ex:lag-polar (Một hạt trong tọa độ cực)
*Bài toán.* Một hạt chuyển động trong mặt phẳng dưới tác dụng của một lực xuyên tâm với thế năng $U(r)$ (@fig:lag-polar). Tìm các phương trình chuyển động của nó theo tọa độ cực $r$ và $\phi$.

*Lời giải.* Vị trí là $(r\cos\phi, r\sin\phi)$. Vận tốc của nó có phần $\dot r$ dọc bán kính và phần $r\dot\phi$ vuông góc với bán kính, nên
$$ \mathcal{L} = \tfrac12 m\bigl(\dot r^2 + r^2\dot\phi^2\bigr) - U(r) . $$
Với $r$: $\partial\mathcal{L}/\partial\dot r = m\dot r$ và $\partial\mathcal{L}/\partial r = mr\dot\phi^2 - U'(r)$. Với $\phi$: $\partial\mathcal{L}/\partial\dot\phi = mr^2\dot\phi$ và $\partial\mathcal{L}/\partial\phi = 0$. Phương trình Lagrange là
$$ m\ddot r - mr\dot\phi^2 = -U'(r) , \qquad \frac{\mathrm{d}}{\mathrm{d}t}\bigl(mr^2\dot\phi\bigr) = 0 . $$

*Kiểm tra.* M1 đã tìm gia tốc trong tọa độ cực, @eq:polar-acceleration. Phần xuyên tâm của nó là $\ddot r - r\dot\phi^2$, và phần vuông góc với bán kính là $r\ddot\phi + 2\dot r\dot\phi = (1/r)\,\mathrm{d}(r^2\dot\phi)/\mathrm{d}t$. Hai phương trình trên là định luật Newton theo hai hướng này. Với quỹ đạo tròn, $r$ không đổi và phương trình đầu cho $U'(r) = mr\dot\phi^2$: lực kéo về tâm bằng khối lượng nhân gia tốc hướng tâm.
:::

::: figure fig:lag-polar {fig=m3-02-polar width=0.55}
Một hạt ở tọa độ cực $r$ và $\phi$. Vận tốc của nó có phần $\dot r$ dọc bán kính và phần $r\dot\phi$ vuông góc với bán kính, nên $K = \tfrac12 m(\dot r^2 + r^2\dot\phi^2)$ mà không phải lấy đạo hàm vectơ đơn vị nào.
:::

Số hạng $mr\dot\phi^2$ đến từ $\partial K/\partial r$: động năng phụ thuộc $r$ qua vận tốc vuông góc với bán kính. Theo cách của Newton, nó đến từ sự quay của các vectơ đơn vị, điều mà M1 mất một trang để tìm. Phương trình thứ hai nói rằng $mr^2\dot\phi$ giữ nguyên, và đây là mômen động lượng đối với tâm, đại lượng đứng sau định luật thứ hai của Kepler trong M1. Nó xuất hiện vì $\mathcal{L}$ không phụ thuộc $\phi$. Chương 4 biến điều đó thành một quy tắc.

::: check chk:lag-from-dalembert
1. Với hạt cườm trên dây $y = x^2/(2a)$, $K = \tfrac12 m(1 + x^2/a^2)\dot x^2$. Tìm $\partial K/\partial\dot x$ và $\partial K/\partial x$.
2. Kiểm tra @eq:lag-dots cho tọa độ $x = R\sin\theta$ của hạt cườm trên vòng.
3. Một quả bóng khối lượng $m$ bay thẳng lên rồi rơi xuống, với $\mathcal{L} = \tfrac12 m\dot z^2 - mgz$. Viết phương trình Lagrange. $\mathcal{L}$ có giữ nguyên giá trị trong suốt chuyến bay không?
4. Vì sao bước từ @eq:cns-dalembert-q đến @eq:lag-inertia-q không dùng được cho một đồng xu lăn trên bàn?
:::
