---
title: Những tọa độ phù hợp
source: content/M3-analytical-mechanics/01-constraints/02-cns-generalized-coordinates.md
source_hash: "888183f9"
translator: agent:m1ch12
reviewed_by: ""
---

Hạt cườm trên vòng có một bậc tự do, vậy mà theo $x$ và $y$ nó cần hai con số và một phương trình giữa chúng, $x^2 + y^2 = R^2$. Khi đó mọi bước tính toán phải giữ hai con số trên đường tròn. Dễ hơn là chọn một con số tự nó luôn nằm trên đường tròn, đó là góc. Mục này tổng quát hóa ý tưởng đó, rồi giải bài toán hạt cườm theo cả hai cách.

## Góc của hạt cườm

Đặt gốc tọa độ ở tâm vòng, với $y$ hướng lên, và đo góc $\theta$ của hạt cườm từ điểm thấp nhất, ngược chiều kim đồng hồ (@fig:cns-hoop-coordinates). Khi đó

$$
x = R\sin\theta , \qquad y = -R\cos\theta .
$$ {#eq:cns-hoop-xy}

Mọi giá trị của $\theta$ cho một điểm trên vòng, và mọi điểm của vòng có một giá trị của $\theta$. Liên kết đã nằm sẵn trong tọa độ. Bạn không bao giờ cần viết lại $x^2 + y^2 = R^2$, vì $\sin^2\theta + \cos^2\theta = 1$ làm việc đó thay bạn.

::: figure fig:cns-hoop-coordinates {fig=m3-01-hoop-coordinates width=0.6}
Hạt cườm trên vòng theo hai cách mô tả. Theo $x$ và $y$ nó cần hai con số và phương trình của đường tròn. Theo góc $\theta$, đo từ điểm thấp nhất, nó cần một con số, và mọi giá trị của $\theta$ là một điểm trên vòng.
:::

## Tọa độ suy rộng

Một hệ có $n$ bậc tự do cần $n$ con số. Một bộ $n$ con số $q_1, \ldots, q_n$ xác định vị trí của mọi hạt là một bộ **tọa độ suy rộng**. Khi đó mỗi vị trí là một hàm của các $q_j$, và có thể của cả thời gian nếu một liên kết chuyển động:

$$
\mathbf{r}_i = \mathbf{r}_i(q_1, \ldots, q_n, t) , \qquad i = 1, \ldots, N .
$$ {#eq:cns-positions}

Các hàm được chọn sao cho các liên kết thỏa mãn với mọi giá trị của các $q_j$, như @eq:cns-hoop-xy làm cho cái vòng. Các $q_j$ không nhất thiết là chiều dài hay góc. Chúng cũng không nhất thiết có cùng một đơn vị. Với một hạt cườm trên một sợi dây cong, bạn có thể dùng độ cao, độ dài cung dọc theo dây, hay tọa độ $x$ của hạt cườm, miễn là mỗi giá trị xác định một chỗ.

Thời gian $t$ chỉ xuất hiện trong @eq:cns-positions khi một liên kết chuyển động, như với một cái vòng do động cơ quay. @sec:cns-holonomic quay lại trường hợp đó. Cho tới lúc ấy các liên kết cố định, và các $\mathbf{r}_i$ chỉ phụ thuộc vào các $q_j$.

## Không gian cấu hình

Mỗi bộ giá trị của $q_1, \ldots, q_n$ là một cấu hình của hệ, một cách đặt mọi bộ phận của nó. Tập hợp mọi cấu hình là **không gian cấu hình** của hệ. Khi hệ chuyển động, cấu hình của nó vạch một đường trong không gian này. Với hạt cườm, không gian cấu hình là đường tròn các giá trị của $\theta$, trong đó $\theta$ và $\theta + 2\pi$ là cùng một điểm.

Con lắc kép của @ex:cns-double-pendulum-count có hai góc, $\theta_1$ của thanh trên và $\theta_2$ của thanh dưới, cả hai tính từ phương thẳng đứng hướng xuống (@fig:cns-double-pendulum). Mỗi góc chạy quanh một đường tròn. Vậy một cấu hình là một điểm trong một hình vuông cạnh $2\pi$, có các cạnh đối diện là một: đi ra qua cạnh phải, bạn quay lại qua cạnh trái. Dán các cạnh đối diện lại thì hình vuông trở thành mặt của một vành khuyên, một mặt xuyến (@fig:cns-torus).

::: figure fig:cns-double-pendulum {fig=m3-01-double-pendulum width=0.55}
Con lắc kép với hai tọa độ suy rộng của nó, các góc $\theta_1$ và $\theta_2$ của hai thanh tính từ phương thẳng đứng hướng xuống. Các thanh có chiều dài $l_1$ và $l_2$, và các quả nặng có khối lượng $m_1$ và $m_2$.
:::

::: figure fig:cns-torus {fig=m3-01-torus width=1}
Không gian cấu hình của con lắc kép. (a) Hình vuông của hai góc, từ $-\pi$ đến $\pi$. Các cạnh có cùng dấu là một, nên một đường đi ra qua một cạnh sẽ quay lại qua cạnh kia. (b) Dán dọc theo các cạnh đó, hình vuông trở thành một mặt xuyến. Một đường đi một vòng quanh mặt xuyến theo chiều dài là một lần thanh trên quay vòng qua đỉnh.
:::

Không gian cấu hình không phải là không gian mà các quả nặng chuyển động trong đó. Các quả nặng chuyển động trong một mặt phẳng; cấu hình của cả cặp là một điểm trên mặt xuyến. Một đường trên mặt xuyến chứa toàn bộ chuyển động của cả hai quả nặng cùng một lúc.

## Vận tốc và động năng

Mỗi hạt chuyển động nhanh thế nào khi các $q_j$ thay đổi? Hãy lấy đạo hàm @eq:cns-positions dọc theo một chuyển động. Theo quy tắc đạo hàm hàm hợp (math3:N2),

$$
\dot{\mathbf{r}}_i = \sum_{j=1}^{n} \frac{\partial\mathbf{r}_i}{\partial q_j}\,\dot q_j + \frac{\partial\mathbf{r}_i}{\partial t} .
$$ {#eq:cns-velocity}

Các tốc độ biến thiên $\dot q_j$ là các vận tốc suy rộng. Với hạt cườm, @eq:cns-hoop-xy cho $\dot x = R\cos\theta\,\dot\theta$ và $\dot y = R\sin\theta\,\dot\theta$. Vậy tốc độ là $R\dot\theta$, và [[kinetic-energy|động năng]] là

$$
K = \tfrac12 m R^2 \dot\theta^2 , \qquad U = -mgR\cos\theta ,
$$ {#eq:cns-hoop-energy}

với thế năng $U$ đo từ độ cao của tâm.

Với các liên kết cố định, @eq:cns-velocity làm mỗi $\dot{\mathbf{r}}_i$ thành một tổng các số hạng theo các $\dot q_j$. Vậy $K = \sum_i \tfrac12 m_i \dot{\mathbf{r}}_i^{\,2}$ là một tổng các tích $\dot q_j \dot q_l$, với các hệ số có thể phụ thuộc vào các $q$. Con lắc kép cho thấy dạng đó. Quả nặng 1 ở $(l_1\sin\theta_1, -l_1\cos\theta_1)$, và quả nặng 2 cách nó thêm $(l_2\sin\theta_2, -l_2\cos\theta_2)$. Bình phương các vận tốc rồi cộng lại:

$$
K = \tfrac12 (m_1 + m_2)\, l_1^2 \dot\theta_1^2 + \tfrac12 m_2 l_2^2 \dot\theta_2^2 + m_2 l_1 l_2 \cos(\theta_1 - \theta_2)\,\dot\theta_1\dot\theta_2 ,
$$ {#eq:cns-double-pendulum-k}

$$
U = -(m_1 + m_2)\, g l_1 \cos\theta_1 - m_2 g l_2 \cos\theta_2 .
$$ {#eq:cns-double-pendulum-u}

Số hạng cuối của $K$ ghép hai góc với nhau. Khi hai thanh cùng lắc, $\cos(\theta_1 - \theta_2)$ gần bằng một, và quả nặng dưới chuyển động với tốc độ của cả hai thanh cộng lại.

## Hạt cườm, giải hai lần

Bây giờ là dự đoán của @fig:cns-predict. Hạt cườm bắt đầu từ trạng thái nghỉ ở đỉnh, $\theta = \pi$, và trượt trên một vòng trơn.

::: example ex:cns-hoop-two-ways (Hạt cườm trên vòng, theo hai cách)
*Bài toán.* Tìm phương trình chuyển động của hạt cườm, và lực đẩy của dây tại mỗi góc.

*Lời giải bằng các định luật Newton.* Có hai lực tác dụng lên hạt cườm (@fig:cns-two-ways, bên trái): trọng lượng $mg$ hướng xuống, và lực đẩy $F_\mathrm{N}$ của dây dọc theo bán kính, tính là dương khi hướng vào tâm. Trên một đường tròn bán kính $R$ cố định, @eq:polar-acceleration có phần $R\ddot\theta$ dọc theo tiếp tuyến và $R\dot\theta^2$ hướng vào tâm. Định luật 2 Newton theo tiếp tuyến và theo bán kính cho

$$
mR\ddot\theta = -mg\sin\theta , \qquad mR\dot\theta^2 = F_\mathrm{N} - mg\cos\theta .
$$

Đó là hai phương trình với hai ẩn, $\theta(t)$ và $F_\mathrm{N}(t)$. Nhân phương trình đầu với $\dot\theta$ rồi lấy tích phân từ đỉnh, nơi $\dot\theta = 0$: $R\dot\theta^2 = 2g(1 + \cos\theta)$. Thay kết quả này vào phương trình thứ hai, ta được $F_\mathrm{N} = mg(2 + 3\cos\theta)$.

*Lời giải với một tọa độ.* Chỉ dùng $\theta$. Lực đẩy của dây dọc theo bán kính còn vận tốc dọc theo tiếp tuyến, nên dây không sinh công. Chỉ trọng lượng sinh công, và năng lượng của @eq:cns-hoop-energy giữ nguyên giá trị ban đầu $mgR$:

$$
\tfrac12 mR^2\dot\theta^2 - mgR\cos\theta = mgR .
$$

Phương trình này cho ngay $R\dot\theta^2 = 2g(1 + \cos\theta)$. Đạo hàm theo thời gian của nó, chia cho $mR^2\dot\theta$, là $\ddot\theta = -(g/R)\sin\theta$, phương trình của con lắc, @eq:sho-pendulum, với chiều dài $R$. Lực của dây không bao giờ xuất hiện.

*Kiểm tra.* Cả hai cách cho cùng một chuyển động. Cách thứ hai cần một phương trình, và không có lực chưa biết nào. Nó chỉ tìm $F_\mathrm{N}$ khi bạn hỏi, từ phương trình theo bán kính và chuyển động mà nó đã biết.
:::

::: figure fig:cns-two-ways {fig=m3-01-two-ways width=0.9}
Hạt cườm trên vòng, theo hai cách. Bên trái: bằng các định luật Newton, với trọng lượng, lực đẩy chưa biết $F_\mathrm{N}$ của dây, và hai phần của gia tốc. Bên phải: với một tọa độ, góc $\theta$; dây chỉ là đường tròn mà $\theta$ sống trên đó, và không lực nào của nó được vẽ.
:::

Lực đẩy của dây, $F_\mathrm{N} = mg(2 + 3\cos\theta)$, trả lời câu hỏi dự đoán (@fig:cns-hoop-force). Ở đỉnh, $\theta = \pi$, nó bằng $-mg$: dây đẩy ra ngoài, mà ở đỉnh là hướng lên, và đỡ hạt cườm chống lại trọng lượng. Ở đáy, $\theta = 0$, nó bằng $5mg$, hướng lên về phía tâm. Nó đổi dấu khi $\cos\theta = -2/3$, tức là $48{,}2^\circ$ tính từ đỉnh, ở độ cao $2R/3$ trên tâm. Nhiều người đọc đoán $90^\circ$, cạnh bên của vòng. Ở cạnh bên lực đẩy bằng $2mg$ hướng vào trong, vì hạt cườm cần một lực hướng vào tâm để đổi hướng.

::: figure fig:cns-hoop-force {fig=m3-01-hoop-force interactive=cns-hoop width=0.75}
Lực đẩy của dây lên hạt cườm, theo đơn vị trọng lượng, theo góc tính từ điểm thấp nhất, với hạt cườm được thả từ trạng thái nghỉ ở đỉnh. Nó bằng $-1$ ở đỉnh (hướng ra ngoài), bằng không tại $48{,}2^\circ$ tính từ đỉnh, bằng $2$ ở cạnh bên và $5$ ở đáy.
:::

Trong phiên bản chuyển động của @fig:cns-hoop-force, một thanh trượt đặt điểm mà hạt cườm bắt đầu từ trạng thái nghỉ, và một thanh trượt thứ hai dời hạt cườm quanh vòng dây. Hình cho lực đẩy của dây và tốc độ, và đồ thị của nó cho thấy chỗ lực đẩy đổi dấu.

::: check chk:cns-coordinates
1. Một hạt cườm trượt trên một sợi dây uốn theo đường cong $y = x^2/(2a)$. Dùng $x$ làm tọa độ suy rộng của nó, và chứng minh rằng $K = \tfrac12 m(1 + x^2/a^2)\dot x^2$.
2. Không gian cấu hình của một con lắc cầu là gì? Của hai hạt cườm trên cùng một vòng có thể đi xuyên qua nhau là gì?
3. Với con lắc kép, hãy kiểm tra @eq:cns-double-pendulum-k trong trường hợp hai thanh luôn nằm trên một đường thẳng, $\theta_1 = \theta_2$.
4. Trong @ex:cns-hoop-two-ways, hạt cườm nhanh nhất ở góc nào, và tốc độ của nó ở đó là bao nhiêu trên một vòng bán kính \qty{0.20}{m}?
:::
