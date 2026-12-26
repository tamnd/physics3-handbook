---
title: Nguyên lí d'Alembert
source: content/M3-analytical-mechanics/01-constraints/07-cns-dalembert.md
source_hash: "c2d009b3"
translator: agent:m1ch12
reviewed_by: ""
---

Nguyên lí công ảo chỉ đúng cho các vật đứng yên. Nhưng hạt cườm trên vòng dây chuyển động, và máy Atwood cũng vậy. M1 đã chỉ ra một cách biến một chuyển động thành một sự cân bằng: trong một hệ quy chiếu có gia tốc, hãy thêm một lực quán tính $-m\mathbf{A}$ và coi vật như đang đứng yên (@eq:linear-inertial-force). Năm 1743, d'Alembert đã làm điều tương tự cho từng hạt của một hệ chuyển động [@dalembert1743]. Mục này đi theo ông, và các phản lực liên kết biến mất khỏi chuyển động như chúng đã biến mất khỏi sự cân bằng.

## Chuyển động như một sự cân bằng

Hãy viết định luật II Newton cho hạt $i$ dưới dạng

$$ \mathbf{F}_i^{(\mathrm{a})} + \mathbf{F}_i^{(\mathrm{c})} - m_i\ddot{\mathbf{r}}_i = 0 . $$

Số hạng cuối, $-m_i\ddot{\mathbf{r}}_i$, có dạng của một lực. Nó là [[inertial-force|lực quán tính]] của hạt, như trong @sec:inertial-force, nhưng bây giờ mỗi hạt có lực quán tính riêng của nó. Với nó, ba số hạng cân bằng nhau, như các lực lên một vật đứng yên. Hãy lấy tích vô hướng với một dịch chuyển ảo và cộng theo các hạt. Lực của các liên kết lí tưởng biến mất theo @eq:cns-ideal, và phần còn lại là **nguyên lí d'Alembert**:

$$
\sum_{i=1}^{N} \bigl(\mathbf{F}_i^{(\mathrm{a})} - m_i\ddot{\mathbf{r}}_i\bigr)\cdot\delta\mathbf{r}_i = 0 \quad \text{với mọi dịch chuyển ảo.}
$$ {#eq:cns-dalembert}

Với một hệ đứng yên, nó là nguyên lí công ảo. Với một hệ chuyển động, nó cho các phương trình chuyển động. Một lần nữa, lực của các liên kết không bao giờ xuất hiện, nên các phương trình chỉ chứa các lực hoạt động, các khối lượng và các gia tốc.

## Lại là hạt cườm và máy Atwood

Hãy xét hạt cườm trên vòng dây cố định, với $\theta$ tính từ điểm thấp nhất. Vị trí của nó là $\mathbf{r} = R(\sin\theta, -\cos\theta)$, và một dịch chuyển ảo là $\delta\mathbf{r} = R\,\mathbf{e}_\theta\,\delta\theta$, dọc theo dây (@fig:cns-inertial). Trọng lực có thành phần $-mg\sin\theta$ dọc theo $\mathbf{e}_\theta$. Gia tốc có thành phần $R\ddot\theta$ dọc theo $\mathbf{e}_\theta$ và thành phần $R\dot\theta^2$ hướng về tâm, vuông góc với $\delta\mathbf{r}$. @eq:cns-dalembert cho

$$ \bigl(-mg\sin\theta - mR\ddot\theta\bigr)R\,\delta\theta = 0 , \qquad \ddot\theta = -\frac{g}{R}\sin\theta . $$

Đây là phương trình của con lắc, như năng lượng của @ex:cns-hoop-two-ways đã cho, và lực đẩy của dây không xuất hiện. Ở đây không dùng đến năng lượng, nên phương pháp này không cần các phản lực liên kết sinh công thực bằng không. Nó cần chúng sinh công ảo bằng không.

::: figure fig:cns-inertial {fig=m3-01-inertial width=0.6}
Nguyên lí d'Alembert cho hạt cườm trên vòng dây. Trọng lực $m\mathbf{g}$ và lực quán tính $-m\ddot{\mathbf{r}}$ tác dụng lên hạt cườm, với lực đẩy của dây vẽ nét đứt. Trong dịch chuyển ảo $\delta\mathbf{r}$ dọc theo dây, lực đẩy không sinh công, và tổng công ảo của hai lực kia bằng không.
:::

Với máy Atwood của @ex:cns-atwood, hãy cho vật 1 đi lên $\delta y$ và vật 2 đi xuống $\delta y$. Vật 1 có gia tốc $\ddot y$ hướng lên và vật 2 có gia tốc $\ddot y$ hướng xuống. @eq:cns-dalembert cho

$$ (-m_1 g - m_1\ddot y)\,\delta y + (m_2 g - m_2\ddot y)\,\delta y = 0 , \qquad \ddot y = \frac{m_2 - m_1}{m_1 + m_2}\, g , $$

đó lại là @eq:atwood-a, trong một dòng và không có lực căng.

## Hạt cườm trên vòng dây quay

Phương pháp năng lượng thất bại với vòng dây quay của @sec:cns-holonomic, vì động cơ sinh công. Các định luật Newton dùng được, nhưng chúng cần lực đẩy của vòng dây, gồm một phần trong mặt phẳng của vòng dây và một phần cắt ngang nó. Cả hai đều chưa biết, và gia tốc của hạt cườm trong ba chiều có bốn số hạng. Nguyên lí d'Alembert chỉ dùng phần dọc theo dây.

::: example ex:cns-turning-hoop (Hạt cườm trên một vòng dây quay)
*Bài toán.* Một vòng dây bán kính $R = \qty{0.20}{m}$ quay quanh đường kính thẳng đứng của nó với tốc độ góc không đổi $\Omega$. Một hạt cườm trượt trên nó không ma sát. Hãy tìm phương trình chuyển động của góc $\theta$ tính từ điểm thấp nhất. Hãy tìm những chỗ hạt cườm có thể nằm yên trên vòng dây khi $\Omega = \qty{5.0}{rad/s}$, và khi $\Omega = \qty{10.0}{rad/s}$.

*Lời giải bằng nguyên lí d'Alembert.* Vị trí là @eq:cns-turning-hoop. Tại một thời điểm đứng yên, hạt cườm chỉ có thể dịch chuyển dọc theo dây, nên $\delta\mathbf{r} = R\,\mathbf{e}_\theta\,\delta\theta$ với $\mathbf{e}_\theta = (\cos\theta\cos\Omega t,\ \cos\theta\sin\Omega t,\ \sin\theta)$. Hãy lấy đạo hàm @eq:cns-turning-hoop hai lần và chỉ giữ phần của $\ddot{\mathbf{r}}$ dọc theo $\mathbf{e}_\theta$:
$$ \ddot{\mathbf{r}}\cdot\mathbf{e}_\theta = R\ddot\theta - R\Omega^2\sin\theta\cos\theta . $$
Các số hạng khác, $R\dot\theta^2$ hướng về tâm và $2R\Omega\dot\theta\cos\theta$ cắt ngang vòng dây, vuông góc với $\delta\mathbf{r}$. Trọng lực cho $-mg\sin\theta$ dọc theo $\mathbf{e}_\theta$, như trước. @eq:cns-dalembert cho $\bigl(-mg\sin\theta - mR\ddot\theta + mR\Omega^2\sin\theta\cos\theta\bigr)R\,\delta\theta = 0$, nên

$$
\ddot\theta = \Bigl(\Omega^2\cos\theta - \frac{g}{R}\Bigr)\sin\theta .
$$ {#eq:cns-turning-hoop-motion}

Hạt cườm có thể nằm yên tại chỗ có $\ddot\theta = 0$: tại điểm thấp nhất, tại điểm cao nhất, và tại chỗ có $\cos\theta = g/(R\Omega^2)$. Chỗ thứ ba chỉ tồn tại khi $g/(R\Omega^2) < 1$, tức là trên tốc độ góc $\Omega_\mathrm{c} = \sqrt{g/R} = \qty{7.00}{rad/s}$. Tại $\qty{5.0}{rad/s}$, hạt cườm chỉ nằm yên tại điểm thấp nhất hoặc điểm cao nhất. Tại $\qty{10.0}{rad/s}$, nó còn có thể nằm yên tại chỗ có $\cos\theta = 0{,}4905$, tức $\theta = 60{,}6^\circ$, ở bên nào của trục cũng được.

*Kiểm tra bằng các định luật Newton.* Khi nằm yên trên vòng dây, hạt cườm chuyển động trên một đường tròn nằm ngang bán kính $R\sin\theta$ với tốc độ góc $\Omega$. Khi đó lực đẩy $F_\mathrm{N}$ của vòng dây hướng về tâm vòng dây. Phần thẳng đứng của nó đỡ trọng lực, $F_\mathrm{N}\cos\theta = mg$. Phần nằm ngang của nó cho gia tốc hướng về trục, $F_\mathrm{N}\sin\theta = mR\Omega^2\sin\theta$. Chia hai vế: $\cos\theta = g/(R\Omega^2)$, như trên.
:::

Những chỗ nằm yên nào là bền? Gần điểm thấp nhất, $\theta$ nhỏ, và @eq:cns-turning-hoop-motion trở thành $\ddot\theta \approx (\Omega^2 - g/R)\,\theta$. Dưới $\Omega_\mathrm{c}$, biểu thức trong ngoặc âm, và hạt cườm dao động quanh điểm thấp nhất. Trên $\Omega_\mathrm{c}$, nó dương, và hạt cườm chạy khỏi điểm thấp nhất đến một trong hai chỗ nghiêng, là những chỗ bền (@exr:cns-turning-small). @fig:cns-turning-balance cho thấy các chỗ nằm yên theo tốc độ góc. Một trạng thái bền tách thành hai tại $\Omega_\mathrm{c}$, khi tốc độ góc tăng lên.

::: figure fig:cns-turning-balance {fig=m3-01-turning-balance width=0.75}
Các chỗ mà hạt cườm có thể nằm yên trên vòng dây quay bán kính \qty{0.20}{m}, theo tốc độ góc $\Omega$. Dưới $\Omega_\mathrm{c} = \qty{7.00}{rad/s}$, chỉ có điểm thấp nhất là bền. Trên nó, điểm thấp nhất không bền (nét đứt), và hạt cườm nằm yên tại $\cos\theta = g/(R\Omega^2)$ ở bên này hay bên kia. Các chấm đánh dấu các tốc độ góc của @ex:cns-turning-hoop.
:::

## Bước đến các phương trình Lagrange

Hãy viết các dịch chuyển ảo của @eq:cns-dalembert theo các tọa độ suy rộng bằng @eq:cns-virtual-displacement, và dùng các lực suy rộng của @eq:cns-generalized-force. Nguyên lí d'Alembert trở thành

$$
\sum_{j=1}^{n} \Bigl[\, Q_j - \sum_{i=1}^{N} m_i\ddot{\mathbf{r}}_i\cdot\frac{\partial\mathbf{r}_i}{\partial q_j} \Bigr]\,\delta q_j = 0 .
$$ {#eq:cns-dalembert-q}

Với các liên kết holonom, các $\delta q_j$ độc lập với nhau, nên mỗi biểu thức trong ngoặc bằng không. Điều đó cho $n$ phương trình chuyển động cho $n$ tọa độ, không có phản lực liên kết nào. Tổng bên trong vẫn chứa các gia tốc của các hạt. Chương 2 viết nó chỉ thông qua động năng $K(q, \dot q, t)$, và các biểu thức trong ngoặc trở thành các phương trình Lagrange, như Lagrange đã tìm ra năm 1788 [@lagrange1788].
