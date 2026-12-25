---
title: Liên kết dưới dạng phương trình
source: content/M3-analytical-mechanics/01-constraints/03-cns-holonomic.md
source_hash: "e54b8374"
translator: agent:m1ch12
reviewed_by: ""
---

Cái vòng, sợi dây của con lắc và các thanh của một khung đều cố định một hệ thức giữa các vị trí. Một hệ thức như thế là một phương trình, và mỗi phương trình loại bỏ một tọa độ. Không phải liên kết nào cũng thuộc loại đó, và những liên kết thuộc loại đó lại có nhiều dạng. Một cái vòng có thể quay, và một quả cầu có thể rời khỏi mái vòm mà nó lăn trên đó. Mục này phân loại các liên kết là phương trình, và giải máy Atwood của M1 theo cách mới.

## Liên kết holonom

Một liên kết viết được thành một phương trình giữa vị trí của các hạt, và có thể cả thời gian,

$$
f(\mathbf{r}_1, \mathbf{r}_2, \ldots, \mathbf{r}_N, t) = 0 ,
$$ {#eq:cns-holonomic}

là một **liên kết holonom**. Hertz đặt tên này năm 1894, theo tiếng Hi Lạp có nghĩa là "định luật toàn vẹn" [@hertz1894]. Cái vòng, $x^2 + y^2 - R^2 = 0$, là liên kết holonom. Một thanh giữa hai hạt, $\lvert\mathbf{r}_2 - \mathbf{r}_1\rvert - l = 0$, và một mặt phẳng, $z = 0$, cũng vậy. Mỗi phương trình độc lập loại này loại bỏ một tọa độ, và đó là cách @eq:cns-count đã đếm.

Với $k$ liên kết holonom, về nguyên tắc bạn có thể giải $k$ phương trình để tìm $k$ tọa độ. Khi đó $3N - k$ tọa độ còn lại là tự do, và chúng tạo thành một bộ tọa độ suy rộng. Trong thực tế bạn hiếm khi phải giải gì cả. Bạn chọn các tọa độ mà trong đó các phương trình tự chúng thỏa mãn, như góc đã làm cho cái vòng.

## Máy Atwood, theo cách mới

M1 tìm gia tốc của máy Atwood bằng một giản đồ lực cho mỗi khối và lực căng của dây (@eq:atwood-a). Sợi dây là một liên kết holonom. Nếu $y_1$ và $y_2$ là độ cao của hai khối, chiều dài của dây cố định tổng của chúng: $y_1 + y_2 = \text{const}$. Vậy máy có một bậc tự do.

::: example ex:cns-atwood (Máy Atwood, theo hai cách)
*Bài toán.* Hai khối, $m_1 = \qty{1.0}{kg}$ và $m_2 = \qty{1.5}{kg}$, treo vào một sợi dây nhẹ vắt qua một ròng rọc nhẹ và trơn. Tìm gia tốc của khối 1, rồi tìm lực căng.

*Lời giải bằng các định luật Newton.* Các giản đồ lực của @fig:cns-atwood (bên trái) cho $F_\mathrm{T} - m_1 g = m_1 a$ với khối 1, đi lên, và $m_2 g - F_\mathrm{T} = m_2 a$ với khối 2, đi xuống. Hai phương trình, hai ẩn. Tổng của chúng loại bỏ $F_\mathrm{T}$ và cho @eq:atwood-a, $a = (m_2 - m_1)g/(m_1 + m_2) = \qty{1.96}{m/s^2}$.

*Lời giải với một tọa độ.* Lấy $y = y_1$, độ cao của khối 1, làm tọa độ (@fig:cns-atwood, bên phải). Khi đó $y_2 = h - y$ với một độ dài không đổi $h$, và cả hai khối chuyển động với tốc độ $\lvert\dot y\rvert$. Các năng lượng là

$$
K = \tfrac12 (m_1 + m_2)\,\dot y^2 , \qquad U = m_1 g y + m_2 g (h - y) = (m_1 - m_2)\, g y + m_2 g h .
$$

Sợi dây kéo cả hai khối lên với cùng một $F_\mathrm{T}$. Khi khối 1 lên một đoạn $\mathrm{d}y$, khối 2 xuống một đoạn $\mathrm{d}y$, nên lực căng sinh công $F_\mathrm{T}\,\mathrm{d}y - F_\mathrm{T}\,\mathrm{d}y = 0$. Vậy $K + U$ không đổi. Đạo hàm theo thời gian của nó là $(m_1 + m_2)\dot y\ddot y + (m_1 - m_2)g\dot y = 0$, từ đó

$$
\ddot y = \frac{m_2 - m_1}{m_1 + m_2}\, g ,
$$

giống như @eq:atwood-a, mà không thấy lực căng đâu cả. Với các khối lượng đã cho, $\ddot y = \qty{1.96}{m/s^2}$.

*Kiểm tra.* Nếu bạn muốn biết lực căng, hãy đưa chuyển động trở lại phương trình của khối 1: $F_\mathrm{T} = m_1(g + \ddot y) = \qty{11.8}{N}$. Nó nằm giữa hai trọng lượng, \qty{9.81}{N} và \qty{14.7}{N}, đúng như phải thế.
:::

::: figure fig:cns-atwood {fig=m3-01-atwood width=0.85}
Máy Atwood, theo hai cách. Bên trái: hai giản đồ lực với lực căng $F_\mathrm{T}$ trong mỗi giản đồ. Bên phải: một tọa độ, độ cao $y$ của khối 1; khối 2 ở $h - y$, và sợi dây chỉ xuất hiện qua hệ thức đó.
:::

Lực căng sinh công tổng bằng không, và điều đó làm cho phương pháp năng lượng dùng được. Sợi dây của cái vòng cũng vậy. Đó có phải là trùng hợp? Nửa sau của chương này chứng minh rằng không: lực của các liên kết loại này không sinh công trong bất kì chuyển động nào mà liên kết cho phép.

## Liên kết chuyển động

Điều gì thay đổi khi chính sợi dây chuyển động? Hãy gắn cái vòng lên một trục thẳng đứng và cho một động cơ quay nó với tốc độ góc không đổi $\Omega$ quanh đường kính thẳng đứng (@fig:cns-turning-hoop). Hạt cườm vẫn nằm trên một đường tròn, nhưng đường tròn chuyển động. Với góc $\theta$ tính từ đáy và trục dọc theo $z$, vị trí của hạt cườm là

$$
\mathbf{r} = R\,(\sin\theta\cos\Omega t,\ \sin\theta\sin\Omega t,\ -\cos\theta) .
$$ {#eq:cns-turning-hoop}

Một tọa độ, $\theta$, vẫn xác định hạt cườm, nên nó có một bậc tự do. Nhưng thời gian bây giờ xuất hiện trong @eq:cns-turning-hoop, như @eq:cns-positions đã cho phép. Một liên kết như thế là [liên kết không dừng]{.idx}, tiếng Hi Lạp gọi là "định luật trôi chảy"; một liên kết không chứa thời gian là [liên kết dừng]{.idx}.

::: figure fig:cns-turning-hoop {fig=m3-01-turning-hoop width=0.68}
Một cái vòng được động cơ quay với tốc độ góc $\Omega$ quanh đường kính thẳng đứng của nó. Hạt cườm trượt trên vòng ở góc $\theta$, và vòng mang nó quay quanh trục. Vòng đẩy hạt cườm sang bên, theo hướng hạt cườm chuyển động quanh trục.
:::

Một liên kết chuyển động có thể sinh công. Cái vòng đang quay đẩy hạt cườm sang bên, quanh trục, và hạt cườm chuyển động theo hướng đó. Khi hạt cườm leo lên từ đáy, khoảng cách $R\sin\theta$ của nó tới trục tăng lên. Tốc độ của nó quanh trục, $R\Omega\sin\theta$, cũng tăng, và động cơ cung cấp năng lượng đó. Với hạt cườm trên vòng quay, $K + U$ không phải là hằng số. Chương 4 tìm đại lượng không đổi thay cho nó.

## Liên kết có thể buông ra

Một sợi dây giữ hạt cườm từ cả hai phía, nên nó có thể đẩy hạt cườm vào hay ra. Một bề mặt chỉ có thể đẩy. Hãy đặt một khối nước đá nhỏ ở đỉnh một mái vòm trơn bán kính $R$ và đẩy nhẹ nó (@fig:cns-dome). Khi nó còn ở trên mái vòm, $\lvert\mathbf{r}\rvert = R$. Nhưng mái vòm chỉ có thể đẩy ra ngoài, nên liên kết thật là $\lvert\mathbf{r}\rvert \ge R$, một bất đẳng thức.

::: figure fig:cns-dome {fig=m3-01-dome width=0.65}
Một khối nước đá trượt từ đỉnh của một mái vòm trơn bán kính $R$. Nó ở trên mái vòm chừng nào mái vòm còn đẩy nó. Nó rời đi tại $48{,}2^\circ$ tính từ đỉnh, ở độ cao $2R/3$ trên tâm, rồi bay theo một parabol.
:::

Chuyển động trên mái vòm là chuyển động của hạt cườm trên nửa trên của vòng. Với góc $\phi$ tính từ đỉnh, hạt cườm của @ex:cns-hoop-two-ways chịu một lực đẩy ra ngoài $mg(3\cos\phi - 2)$. Mái vòm cho cùng lực đẩy đó chừng nào nó còn dương. Tại $\cos\phi = 2/3$, tức $48{,}2^\circ$, lực đẩy giảm về không. Hạt cườm vẫn ở trên dây, vì từ đó dây kéo nó vào. Khối nước đá không có dây nào kéo, và nó rời khỏi mái vòm.

Một liên kết như vậy đúng như một phương trình trên một phần của chuyển động rồi buông ra. Trước khi dùng $\lvert\mathbf{r}\rvert = R$ để loại bỏ một tọa độ, hãy kiểm tra dấu của lực duy trì nó. Khi lực phải đổi dấu, liên kết kết thúc ở đó. Tập sách này xét các liên kết là phương trình, và nói rõ khi một liên kết có thể buông ra.

::: check chk:cns-holonomic
1. Những liên kết nào sau đây là holonom? Một hạt cườm trên một sợi dây cố định, một quả bóng trên mặt bàn, hai hạt nối bằng một thanh, và một con lắc có dây bị kéo lên qua một cái lỗ với tốc độ không đổi.
2. Những liên kết nào trong câu 1 chứa thời gian?
3. Trong @ex:cns-atwood, vì sao công của lực căng triệt tiêu? Nó có triệt tiêu không nếu ròng rọc có khối lượng và quay?
4. Một quả bóng nằm trong một cái bát trơn. Liên kết là một phương trình hay một bất đẳng thức? Khi nào điều đó quan trọng?
:::
