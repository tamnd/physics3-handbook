---
title: Một quy trình
source: content/M3-analytical-mechanics/02-the-lagrangian/02-lag-recipe.md
source_hash: "324cf220"
translator: agent:m1ch12
reviewed_by: ""
---

Một xe trên đường ray cong, một người trượt ván trong lòng chảo và một hạt cườm trên dây uốn đều chuyển động dọc theo một đường cong cho trước. Các định luật Newton cần lực đẩy của đường ray tại từng điểm, và hướng của nó thay đổi theo hình dạng đường cong. Chuyển động phụ thuộc vào lực đẩy ấy đến mức nào? Phương trình Lagrange không cần đến nó, chỉ cần tốc độ và độ cao như các hàm của một tọa độ. Mục này biến @eq:lag-euler-lagrange thành một quy trình sáu bước, và dùng nó cho một cái thước dao động, một hạt cườm trên parabol và máy Atwood.

## Sáu bước

Công thức vận hành như nhau cho mọi hệ có liên kết holonom mà các lực tác dụng đến từ một thế năng.

1. Đếm số bậc tự do bằng @eq:cns-count, và chọn đúng chừng ấy tọa độ suy rộng $q_j$ phù hợp với các liên kết.
2. Viết vị trí của từng hạt theo các tọa độ. Với một vật rắn, viết vị trí khối tâm và góc quay của nó.
3. Viết động năng $K$. Lấy đạo hàm các vị trí, bình phương các vận tốc rồi cộng lại. Với một vật quay, cộng thêm $\tfrac12 I_\mathrm{cm}\omega^2$ đối với khối tâm của nó, như trong M1, Chương 8.
4. Viết thế năng $U$ theo cùng các tọa độ đó.
5. Lập $\mathcal{L} = K - U$. Với mỗi tọa độ, tìm $\partial\mathcal{L}/\partial\dot q_j$, đạo hàm theo thời gian của nó, và $\partial\mathcal{L}/\partial q_j$, rồi lập @eq:lag-euler-lagrange.
6. Kiểm tra đơn vị của từng số hạng, và kiểm tra một giới hạn mà bạn biết đáp số.

Bước 2 và 3 chứa vật lí. Bước 5 là giải tích, không còn lựa chọn nào trong đó. Bước 6 bắt được phần lớn lỗi trước khi chúng lan ra.

## Một cái thước dao động

Nửa trên của con lắc kép ở @fig:lag-opening là một cái thước treo trên đinh. Nó là một vật rắn, không phải một chất điểm, và quy trình xử lí nó bằng một số hạng nữa trong $K$.

::: example ex:lag-ruler (Một cái thước treo trên đinh)
*Bài toán.* Một cái thước đồng chất khối lượng $m$, chiều dài $l$ treo trên một cái đinh xuyên qua một đầu và dao động trong một mặt phẳng thẳng đứng (@fig:lag-ruler). Tìm phương trình chuyển động của nó, và chu kì dao động nhỏ khi $l = \qty{0.30}{m}$.

*Lời giải.* (1) Một bậc tự do, góc $\theta$ của thước so với phương thẳng đứng hướng xuống. (2) Khối tâm ở $\tfrac12 l(\sin\theta, -\cos\theta)$. (3) Thước quay quanh đinh cố định. Theo @eq:i-rod-centre và @eq:parallel-axis, mômen quán tính của nó đối với đinh là $\tfrac{1}{12}ml^2 + m(l/2)^2 = \tfrac13 ml^2$, nên $K = \tfrac16 ml^2\dot\theta^2$. (4) Trọng lực đặt tại khối tâm, nên $U = -\tfrac12 mgl\cos\theta$. (5) Khi đó
$$ \mathcal{L} = \tfrac16 ml^2\dot\theta^2 + \tfrac12 mgl\cos\theta , \qquad \frac{\mathrm{d}}{\mathrm{d}t}\Bigl(\tfrac13 ml^2\dot\theta\Bigr) + \tfrac12 mgl\sin\theta = 0 , $$
$$ \ddot\theta = -\frac{3g}{2l}\sin\theta . $$
Với góc nhỏ $\sin\theta \approx \theta$, và thước dao động với $\omega_0 = \sqrt{3g/(2l)}$. Với $l = \qty{0.30}{m}$, $\omega_0 = \qty{7.00}{rad/s}$ và chu kì là $2\pi/\omega_0 = \qty{0.897}{s}$.

*Kiểm tra.* (6) Mỗi số hạng của phương trình có đơn vị $\mathrm{s^{-2}}$. M2 đã tìm con lắc vật lí bằng mômen lực, @eq:sho-physical-pendulum, với $\omega_0^2 = mgd/I$. Ở đây $d = l/2$ và $I = \tfrac13 ml^2$, lại cho $3g/(2l)$. Một quả nặng trên sợi chỉ cùng chiều dài dao động với $\omega_0^2 = g/l$, chậm hơn, vì toàn bộ khối lượng của nó nằm ở đầu xa.
:::

::: figure fig:lag-ruler {fig=m3-02-ruler width=0.45}
Một cái thước dài $l$ treo trên đinh xuyên qua một đầu, lệch góc $\theta$ so với phương thẳng đứng hướng xuống. Trọng lực $mg$ của nó đặt tại khối tâm, cách đinh $l/2$.
:::

## Một hạt cườm trên parabol

Một hạt cườm trên dây uốn có một bậc tự do, và vị trí ngang $x$ của nó là một tọa độ phù hợp, miễn là dây không bao giờ quặt ngược lại. Dây trong ví dụ này là một parabol, hình dạng của một cái bát đơn giản hay của đường ray đồ chơi.

::: example ex:lag-parabola (Một hạt cườm trên parabol)
*Bài toán.* Một hạt cườm khối lượng $m$ trượt trên một sợi dây nhẵn uốn thành parabol $y = x^2/(2a)$, trong một mặt phẳng thẳng đứng với $y$ hướng lên (@fig:lag-parabola). Tìm phương trình chuyển động của nó, và chu kì dao động nhỏ khi $a = \qty{0.50}{m}$.

*Lời giải.* Trên dây $\dot y = x\dot x/a$, nên bình phương tốc độ là $\dot x^2 + \dot y^2 = (1 + x^2/a^2)\,\dot x^2$, như trong @chk:cns-coordinates. Độ cao cho $U = mgx^2/(2a)$. Vậy
$$ \mathcal{L} = \tfrac12 m\Bigl(1 + \frac{x^2}{a^2}\Bigr)\dot x^2 - \frac{mgx^2}{2a} . $$
Các đạo hàm là
$$ \frac{\partial\mathcal{L}}{\partial\dot x} = m\Bigl(1 + \frac{x^2}{a^2}\Bigr)\dot x , \qquad \frac{\partial\mathcal{L}}{\partial x} = \frac{mx\dot x^2}{a^2} - \frac{mgx}{a} . $$
Đạo hàm theo thời gian của đạo hàm thứ nhất là $m(1 + x^2/a^2)\,\ddot x + 2mx\dot x^2/a^2$. Một trong hai số hạng chứa $\dot x^2$ triệt tiêu, và phương trình Lagrange là
$$
\Bigl(1 + \frac{x^2}{a^2}\Bigr)\ddot x + \frac{x\dot x^2}{a^2} + \frac{g}{a}\,x = 0 .
$$ {#eq:lag-parabola}
Với dao động nhỏ, $x$ và $\dot x$ nhỏ, các số hạng chứa $x^2$ và $x\dot x^2$ còn nhỏ hơn nữa, và $\ddot x = -(g/a)\,x$. Hạt cườm dao động với $\omega_0 = \sqrt{g/a}$, và với $a = \qty{0.50}{m}$ chu kì là $2\pi\sqrt{a/g} = \qty{1.42}{s}$.

*Kiểm tra.* Gần điểm thấp nhất, parabol $y = x^2/(2a)$ khớp với một đường tròn bán kính $a$, vì đường tròn bán kính $a$ có $y \approx x^2/(2a)$ gần đáy của nó. Vậy với dao động nhỏ, hạt cườm chuyển động như một con lắc dài $a$, với chu kì $2\pi\sqrt{a/g}$, đúng như đã tìm.
:::

::: figure fig:lag-parabola {fig=m3-02-parabola width=0.65}
Một hạt cườm trên parabol $y = x^2/(2a)$, với tọa độ $x$ của nó. Đường tròn nét đứt bán kính $a$ tiếp xúc với parabol tại điểm thấp nhất và khớp với nó ở đó, nên dao động nhỏ có chu kì của một con lắc dài $a$.
:::

Số hạng $x\dot x^2/a^2$ trong @eq:lag-parabola không có số hạng tương ứng với một vật trên đường ray phẳng. Nó đến từ độ cong của dây, mà cách của Newton sẽ giấu trong lực đẩy của dây. Cách của Lagrange tìm ra nó từ $\partial\mathcal{L}/\partial x$, vì tốc độ của hạt cườm phụ thuộc vào vị trí của nó, chứ không chỉ vào $\dot x$.

## Kiểm tra đơn vị và giới hạn

Một phương trình Lagrange có cùng một đơn vị ở mọi số hạng: đơn vị của $\partial\mathcal{L}/\partial q_j$. Đó là niutơn khi $q_j$ là một độ dài, và jun khi $q_j$ là một góc. Một số hạng có đơn vị khác là một lỗi ở các bước 2 đến 5. Giới hạn là phép kiểm tra thứ hai. Cho một khối lượng tiến về không hoặc vô cùng, cho một góc nhỏ, hoặc cho một tốc độ tiến về không, rồi so sánh với một trường hợp bạn đã biết.

Có phải lỗi nào cũng lộ ra qua đơn vị không? Đây là một lỗi không lộ ra như vậy. Giả sử bạn quên chuyển động thẳng đứng của hạt cườm, và viết $K = \tfrac12 m\dot x^2$ cho parabol. Khi đó phương trình Lagrange là $\ddot x = -(g/a)\,x$ ở mọi biên độ. Đơn vị của nó đúng, nên phép kiểm tra thứ nhất qua được. Nhưng xa đáy, dây gần như thẳng đứng, và hạt cườm rơi gần như thẳng xuống: gia tốc ngang của nó phải trở nên nhỏ. Phương trình sai lại làm nó tăng theo $x$. Trong @eq:lag-parabola, với $x$ lớn hơn nhiều so với $a$ và hạt cườm bắt đầu từ trạng thái nghỉ, $\ddot x$ gần bằng $-ga/x$, giảm dần khi dây dốc hơn.

## Lại máy Atwood

Máy Atwood ở @ex:cns-atwood có một tọa độ, độ cao $y$ của vật 1, và dây giữ vật 2 ở $h - y$. Cả hai vật chuyển động với tốc độ $\dot y$, nên

$$ \mathcal{L} = \tfrac12 (m_1 + m_2)\,\dot y^2 - (m_1 - m_2)\,g y , $$

sai khác một hằng số trong $U$, mà không đạo hàm nào thấy được. Phương trình Lagrange là $(m_1 + m_2)\,\ddot y = (m_2 - m_1)\,g$, chính là @eq:atwood-a, mà không thấy lực căng dây đâu. Hai giới hạn kiểm tra nó. Hai khối lượng bằng nhau cho $\ddot y = 0$, một trạng thái cân bằng. Khối lượng $m_1$ tiến về không cho $\ddot y = g$: vật 2 rơi tự do, và vật 1 bị kéo lên nhanh như thế.

::: check chk:lag-recipe
1. Một vật khối lượng $m$ gắn vào lò xo độ cứng $k$ trượt trên mặt bàn nhẵn. Viết hàm Lagrange và phương trình chuyển động của nó. Chu kì bằng bao nhiêu?
2. Một cái thước một mét treo trên đinh xuyên qua một đầu. Tìm chu kì dao động nhỏ của nó bằng kết quả của @ex:lag-ruler.
3. Kiểm tra đơn vị của từng số hạng trong @eq:lag-parabola.
4. Một máy Atwood mang \qty{2.0}{kg} và \qty{3.0}{kg}. Tìm gia tốc từ hàm Lagrange, và kiểm tra giới hạn khi một vật nặng hơn vật kia rất nhiều.
:::
