---
title: Va chạm đàn hồi
source: content/S15-energy-momentum-and-rotation/07-momentum-is-conserved/03-mom-elastic.md
source_hash: "d7dceaef"
translator: agent
reviewed_by: ""
---

Gắn bộ giảm va bằng lò xo lên đầu xe lăn, rồi cho xe chạy vào xe lăn thứ hai. Bộ giảm va bị nén lại rồi đẩy trở ra, và hai xe bật ra xa nhau. Với bộ giảm va tốt, hầu như không mất chút động năng nào. Mục này dùng cùng lúc hai định luật bảo toàn để tìm các vận tốc sau va chạm như thế.

## Hai định luật, hai phương trình

Lấy hai xe lăn trên đường ray nằm ngang làm hệ kín, và bỏ qua lực ma sát trong lúc va chạm ngắn. Khi đó, theo @eq:mom-conservation, động lượng tổng trước và sau mọi va chạm đều như nhau. Trong va chạm mềm, @sec:mom-sticky, một phần động năng trở thành nội năng. Va chạm mà tổng động năng sau va chạm bằng tổng động năng trước va chạm là **va chạm đàn hồi**:
$$ \frac12 m_1 v_1^2 + \frac12 m_2 v_2^2 = \frac12 m_1 v_1'^2 + \frac12 m_2 v_2'^2 . $$ {#eq:mom-elastic-k}
Trong lúc tiếp xúc, bộ giảm va tích trữ thế năng đàn hồi như lò xo (@eq:kpe-spring), rồi trả lại toàn bộ, @fig:mom-squeeze. Va chạm thực nhiều nhất chỉ gần đàn hồi. Tuy vậy, bi thép và bộ giảm va bằng nam châm cho va chạm rất gần đàn hồi [@urone2022, Section 8.4].

::: figure fig:mom-squeeze {fig=s15-07-squeeze width=1}
Hai xe lăn của @ex:mom-elastic-carts: (a) trước va chạm; (b) lúc nén nhiều nhất, khi hai xe chuyển động cùng nhau; (c) sau va chạm. Phần động năng mà bộ giảm va tích trữ ở (b) được trả lại ở (c).
:::

Như vậy, va chạm đàn hồi cho hai phương trình với hai ẩn $v_1'$ và $v_2'$. Ta giải hệ này bằng phương pháp thế (math3:S14, Chương 7 và 8).

::: derivation der:mom-elastic-1d (Các vận tốc sau va chạm đàn hồi)
Hai xe lăn có khối lượng $m_1 > 0$ và $m_2 > 0$ chuyển động trên đường ray thẳng, chiều dương hướng sang phải. Vận tốc của hai xe là $v_1$ và $v_2$ trước va chạm, $v_1'$ và $v_2'$ sau va chạm. Tổng các ngoại lực tác dụng lên hai xe bằng không, và va chạm là đàn hồi.

Viết @eq:mom-conservation với các số hạng của xe 1 ở vế trái và các số hạng của xe 2 ở vế phải:
$$ m_1 (v_1 - v_1') = m_2 (v_2' - v_2) . $$
Làm tương tự với @eq:mom-elastic-k, sau khi nhân hai vế với 2:
$$ m_1 (v_1^2 - v_1'^2) = m_2 (v_2'^2 - v_2^2) . $$
Viết mỗi hiệu hai bình phương thành tích, $a^2 - b^2 = (a - b)(a + b)$:
$$ m_1 (v_1 - v_1')(v_1 + v_1') = m_2 (v_2' - v_2)(v_2' + v_2) . $$
Hai xe đã va chạm, nên $v_1 - v_1' \ne 0$, và cả hai vế của phương trình thứ nhất đều khác không. Chia hai vế của phương trình vừa viết cho hai vế tương ứng của phương trình thứ nhất:
$$ v_1 + v_1' = v_2 + v_2' , \quad \text{nên} \quad v_1 - v_2 = v_2' - v_1' . $$ {#eq:mom-elastic-rel}
Giờ cho xe 2 lúc đầu đứng yên, $v_2 = 0$. Khi đó $v_2' = v_1 + v_1'$. Thay vào phương trình thứ nhất, $m_1 v_1 - m_1 v_1' = m_2 v_1 + m_2 v_1'$, rồi gom các số hạng chứa $v_1'$:
$$ v_1' = \frac{m_1 - m_2}{m_1 + m_2}\, v_1 , $$ {#eq:mom-elastic-1}
$$ v_2' = v_1 + v_1' = \frac{2 m_1}{m_1 + m_2}\, v_1 . $$ {#eq:mom-elastic-2}
Ở mỗi bước, hai vế có cùng đơn vị, và tỉ số của hai khối lượng không có đơn vị.
:::

Ở đây $v_1 - v_2$ là tốc độ mà hai xe tiến lại gần nhau, tức tốc độ lại gần. Còn $v_2' - v_1'$ là tốc độ tách ra. Vậy theo @eq:mom-elastic-rel, trong va chạm đàn hồi, hai xe tách ra nhanh đúng bằng lúc lại gần.

::: example ex:mom-elastic-carts (Hai xe lăn có bộ giảm va bằng lò xo)
Xe lăn \qty{2.0}{kg} chạy với tốc độ \qty{3.0}{m/s} và đâm vào xe lăn \qty{1.0}{kg} đang đứng yên trên đường ray nằm ngang. Đây là hai xe lăn ở @sec:mom-sticky, giờ được gắn bộ giảm va bằng lò xo, và va chạm là đàn hồi, @fig:mom-collide. Chiều dương hướng sang phải. Tìm các vận tốc sau va chạm, rồi kiểm tra cả hai định luật.

Dữ kiện: $m_1 = \qty{2.0}{kg}$; $m_2 = \qty{1.0}{kg}$; $v_1 = \qty{3.0}{m/s}$; $v_2 = 0$.

Ước lượng: xe nặng đẩy xe nhẹ lên phía trước, và xe nhẹ chạy nhanh hơn xe nặng. Vậy $v_2'$ lớn hơn \qty{3.0}{m/s}, còn $v_1'$ nhỏ hơn \qty{3.0}{m/s}.

*Các vận tốc.* Theo @eq:mom-elastic-1 và @eq:mom-elastic-2,
$$ v_1' = \frac{m_1 - m_2}{m_1 + m_2}\, v_1 = \qty{1.0}{m/s} , \qquad v_2' = \frac{2 m_1}{m_1 + m_2}\, v_1 = \qty{4.0}{m/s} . $$
Cả hai vận tốc đều dương, nên cả hai xe chuyển động sang phải.

*Động lượng.*
$$ p_\text{total} = m_1 v_1 = \qty{6.0}{kg m/s} , \qquad p_\text{total}' = m_1 v_1' + m_2 v_2' = \qty{6.0}{kg m/s} . $$

*Động năng.* Theo @eq:kpe-kinetic,
$$ K = \frac12 m_1 v_1^2 = \qty{9.0}{J} , \qquad K' = \frac12 m_1 v_1'^2 + \frac12 m_2 v_2'^2 = \qty{9.0}{J} . $$
Trong $K'$, xe 1 có \qty{1.0}{J} và xe 2 có \qty{8.0}{J}.

Đơn vị: $\mathrm{kg} \times (\mathrm{m/s})^2 = \mathrm{J}$, và các tỉ số khối lượng không có đơn vị.

Kiểm tra: hai xe lại gần nhau với tốc độ \qty{3.0}{m/s} và tách ra với tốc độ $v_2' - v_1' = \qty{3.0}{m/s}$, đúng như @eq:mom-elastic-rel. Nếu dính vào nhau bằng miếng dán Velcro, hai xe chỉ còn \qty{6.0}{J} (@eq:mom-sticky). Lúc nén nhiều nhất, bộ giảm va giữ \qty{3.0}{J} còn lại.
:::

::: figure fig:mom-collide {fig=s15-07-collide width=1 interactive=mom-collide}
Hai xe lăn của @ex:mom-elastic-carts (a) trước và (b) sau va chạm đàn hồi. Động lượng tổng và tổng động năng giữ nguyên, nhưng mỗi xe nhận một phần mới.
:::

Trong hình động của @fig:mom-collide, bạn đặt hai khối lượng, hai vận tốc và độ nảy $e$ của @sec:mom-restitution.

## Hai xe bằng nhau đổi vận tốc cho nhau

Xe đang chạy sẽ ra sao khi đâm vào một xe giống hệt đang đứng yên? Với $m_1 = m_2$, @eq:mom-elastic-1 và @eq:mom-elastic-2 cho $v_1' = 0$ và $v_2' = v_1$. Xe đang chạy dừng hẳn lại, còn xe kia rời đi với đúng vận tốc ấy, @fig:mom-swap. Đây là đáp án cho phần Dự đoán ở đầu chương. Hai xe bằng nhau đổi vận tốc cho nhau ngay cả khi lúc đầu cả hai đều chuyển động. Con lắc Newton truyền sự đổi vận tốc này dọc theo một hàng bi thép. Quả bi-a đâm trực diện vào quả khác thì gần như dừng lại.

::: figure fig:mom-swap {fig=s15-07-swap width=0.8}
Hai xe lăn bằng nhau (a) trước và (b) sau va chạm đàn hồi. Xe 1 dừng lại, còn xe 2 rời đi với vận tốc của xe 1.
:::

## Xe nặng và xe nhẹ

@fig:mom-mass-ratio vẽ cả hai vận tốc sau va chạm theo phần khối lượng thuộc về xe 1. Xe nặng đâm vào xe nhẹ thì hầu như không chậm lại, và đẩy xe nhẹ đi với vận tốc gần $2 v_1$. Xe nhẹ nảy ngược lại khỏi xe nặng với tốc độ gần như cũ, $v_1' \approx -v_1$, còn xe nặng hầu như không nhúc nhích. Quả bóng đập vào tường là trường hợp tận cùng của dãy này, @sec:mom-restitution.

Hai xe lăn ở @sec:mom-two-carts nằm giữa hai giới hạn này: xe \qty{0.50}{kg} với tốc độ \qty{0.60}{m/s} đâm vào xe \qty{1.0}{kg} đang đứng yên. @eq:mom-elastic-1 và @eq:mom-elastic-2 cho $v_1' = \qty{-0.20}{m/s}$ và $v_2' = \qty{0.40}{m/s}$, đúng các giá trị đã tìm ở đó. Động năng là \qty{0.090}{J} trước va chạm, và \qty{0.010}{J} cộng \qty{0.080}{J} sau va chạm. Vậy va chạm đó là đàn hồi.

::: figure fig:mom-mass-ratio {fig=s15-07-mass-ratio width=0.9}
Các vận tốc sau va chạm đàn hồi với xe 2 đứng yên, chia cho $v_1$, theo phần khối lượng thuộc về xe 1. Các chấm đánh dấu hai xe lăn ở @sec:mom-two-carts, hai xe bằng nhau và hai xe lăn ở @ex:mom-elastic-carts.
:::

::: check chk:mom-elastic
1. Xe lăn \qty{1.0}{kg} chạy với tốc độ \qty{2.0}{m/s} va chạm đàn hồi với một xe giống hệt đang đứng yên. Tìm vận tốc của cả hai xe sau va chạm.
2. Xe lăn \qty{3.0}{kg} chạy với tốc độ \qty{2.0}{m/s} va chạm đàn hồi với xe lăn \qty{1.0}{kg} đang đứng yên. Tìm $v_1'$ và $v_2'$.
3. Kiểm tra cả hai định luật bảo toàn cho hai xe ở câu 2.
4. Quả bóng bàn bay với tốc độ \qty{5.0}{m/s} va chạm trực diện và đàn hồi với quả bóng bowling đang đứng yên. Hãy cho biết mỗi quả bóng chuyển động thế nào.
5. Hai xe lăn tiến lại gần nhau với tốc độ lại gần \qty{4.0}{m/s} rồi va chạm đàn hồi. Tìm tốc độ tách ra của hai xe.
:::
