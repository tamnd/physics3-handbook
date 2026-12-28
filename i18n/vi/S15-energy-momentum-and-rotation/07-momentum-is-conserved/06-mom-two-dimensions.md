---
title: Va chạm trong mặt phẳng
source: content/S15-energy-momentum-and-rotation/07-momentum-is-conserved/06-mom-two-dimensions.md
source_hash: "b57ca366"
translator: agent
reviewed_by: ""
---

Trên bàn bi-a, quả bi đập lệch tâm vào quả bi khác sẽ làm cả hai bật ra theo các góc. Vận tốc của chúng không còn nằm trên một đường thẳng, nhưng định luật bảo toàn động lượng vẫn đúng, mỗi phương một lần.

## Động lượng theo x và y

Động lượng là vectơ cùng hướng với vận tốc, $\mathbf{p} = m\mathbf{v}$ (@eq:imp-momentum). Trên mặt bàn, vẽ trục $x$ và trục $y$. Phân tích mỗi động lượng thành hai thành phần, như đã làm với lực ở @sec:fan-components. Theo @eq:fan-components, động lượng có độ lớn $p$, hợp góc $\theta$ với chiều dương trục $x$, có các thành phần $p_x = p\cos\theta$ và $p_y = p\sin\theta$. Mỗi thành phần là một số có dấu.

Lấy hai quả bi làm hệ. Mặt bàn nằm ngang, nên các trọng lượng cân bằng với lực đẩy của mặt bàn. Trong lúc va chạm ngắn, ma sát ảnh hưởng rất ít. Vậy hệ là hệ kín, và động lượng tổng của hệ là cùng một vectơ trước và sau va chạm. Hai vectơ chỉ bằng nhau khi các thành phần $x$ bằng nhau và các thành phần $y$ bằng nhau. Vậy @eq:mom-conservation đúng riêng cho từng thành phần:
$$ \begin{aligned} m_1 v_{1x} + m_2 v_{2x} &= m_1 v_{1x}' + m_2 v_{2x}' , \\ m_1 v_{1y} + m_2 v_{2y} &= m_1 v_{1y}' + m_2 v_{2y}' . \end{aligned} $$ {#eq:mom-components}
Hai dòng này không lẫn vào nhau, vì lực đẩy theo phương $y$ không thể làm thay đổi động lượng tổng theo phương $x$. Vậy va chạm trong mặt phẳng cho hai phương trình, và hai phương trình này tìm được hai ẩn.

## Bi đập bi

Va chạm lệch tâm là va chạm xiên, và hai quả bi đi ra ở hai bên đường đi ban đầu. Lực đẩy giữa hai quả bi hướng dọc theo đường nối hai tâm. Vì vậy quả bi đang đứng yên đi ra theo đường đó.

::: example ex:mom-pool (Hai quả bi-a)
Quả bi-a lăn với tốc độ \qty{2.0}{m/s} theo chiều dương trục $x$ và đập lệch tâm vào quả bi giống hệt đang đứng yên, @fig:mom-pool. Sau va chạm, quả bi 1 đi theo hướng hợp \qty{30}{°} phía trên trục $x$, còn quả bi 2 hợp \qty{60}{°} phía dưới trục đó. Tìm hai tốc độ sau va chạm, và so sánh động năng trước và sau va chạm. Máy tính được đặt ở chế độ độ.

Dữ kiện: $m_1 = m_2 = m$; $v_1 = \qty{2.0}{m/s}$ theo trục $x$; $v_2 = 0$; $\theta_1 = \qty{30}{°}$; $\theta_2 = \qty{-60}{°}$.

Ước lượng: mỗi quả bi mang đi một phần chuyển động theo phương $x$, nên cả hai tốc độ đều nhỏ hơn \qty{2.0}{m/s}.

*Hai dòng.* Chia mọi số hạng của @eq:mom-components cho khối lượng $m$. Chú ý rằng trước va chạm chỉ có quả bi 1 chuyển động. Với $\cos(\qty{-60}{°}) = \cos\qty{60}{°}$ và $\sin(\qty{-60}{°}) = -\sin\qty{60}{°}$, và tốc độ tính bằng mét trên giây,
$$ \begin{aligned} x : \quad 2.0 &= v_1' \cos\qty{30}{°} + v_2' \cos\qty{60}{°} , \\ y : \quad 0 &= v_1' \sin\qty{30}{°} - v_2' \sin\qty{60}{°} . \end{aligned} $$

*Phương pháp thế.* Dòng $y$ cho $v_2' = v_1' \sin\qty{30}{°} / \sin\qty{60}{°} = 0{,}577\, v_1'$. Thế vào dòng $x$:
$$ 2.0 = v_1' \,(0.866 + 0.577 \times 0.500) = 1.155\, v_1' . $$
Vậy $v_1' = 2{,}0 / 1{,}155 = \qty{1.73}{m/s}$, tức \qty{1.7}{m/s}, và $v_2' = 0{,}577 \times \qty{1.73}{m/s} = \qty{1.0}{m/s}$.

*Động năng.* Hai khối lượng bằng nhau, nên chỉ cần so sánh $v^2$ trong $\frac12 m v^2$. Trước va chạm, $(\qty{2.0}{m/s})^2 = \qty{4.0}{m^2/s^2}$. Sau va chạm, $(\qty{1.73}{m/s})^2 + (\qty{1.0}{m/s})^2 = \qty{3.0}{m^2/s^2} + \qty{1.0}{m^2/s^2} = \qty{4.0}{m^2/s^2}$. Động năng không đổi, nên va chạm là va chạm đàn hồi.

Đơn vị: mỗi số hạng của hai dòng là tốc độ, tính bằng mét trên giây. Các thừa số $\sin$ và $\cos$ không có đơn vị.

Kiểm tra: sau va chạm, các thành phần $x$ là $1{,}73 \cos\qty{30}{°} = 1{,}50$ và $1{,}0 \cos\qty{60}{°} = 0{,}50$, cộng lại được 2,0. Với giá trị chưa làm tròn $v_1' = 1{,}732$, các thành phần $y$ là $0{,}866$ và $-0{,}866$, triệt tiêu nhau, @fig:mom-pool-parts. Hai đường đi hợp với nhau góc $\qty{30}{°} + \qty{60}{°} = \qty{90}{°}$.
:::

::: figure fig:mom-pool {fig=s15-07-pool width=1 interactive=mom-glancing}
Hai quả bi-a của @ex:mom-pool, nhìn từ trên xuống: (a) trước va chạm; (b) sau va chạm. Quả bi 2 đi ra dọc theo đường nối hai tâm tại lúc va chạm.
:::

::: figure fig:mom-pool-parts {fig=s15-07-pool-parts width=0.9}
Các động lượng sau va chạm của @ex:mom-pool, đã chia cho $m$, cùng các thành phần của chúng. Các thành phần $y$ có cùng độ lớn và ngược dấu. Các thành phần $x$ cộng lại bằng động lượng trước va chạm.
:::

## Hai khối lượng bằng nhau đi ra vuông góc

Vì sao hai đường đi trong @ex:mom-pool hợp với nhau góc vuông? Khi quả bi 2 đứng yên, định luật có dạng $m\mathbf{v}_1 = m\mathbf{v}_1' + m\mathbf{v}_2'$. Chia cho $m$, ta được $\mathbf{v}_1 = \mathbf{v}_1' + \mathbf{v}_2'$, nên ba vận tốc tạo thành một tam giác, @fig:mom-triangle. Nếu va chạm còn là va chạm đàn hồi, động năng cho
$$ v_1^2 = v_1'^2 + v_2'^2 . $$
Đây là định lí Pythagoras cho tam giác này. Định lí chỉ đúng khi góc giữa hai cạnh $\mathbf{v}_1'$ và $\mathbf{v}_2'$ là góc vuông.

::: figure fig:mom-triangle {fig=s15-07-triangle width=0.7}
Các vận tốc của @ex:mom-pool đặt nối đuôi nhau: $\mathbf{v}_1'$ và $\mathbf{v}_2'$ cộng lại bằng $\mathbf{v}_1$. Góc giữa chúng là góc vuông, nên tam giác tuân theo định lí Pythagoras.
:::

Vậy khi vật va chạm xiên và đàn hồi với vật giống hệt đang đứng yên, hai vật đi ra hợp với nhau \qty{90}{°}. Va chạm trực diện là trường hợp giới hạn. Khi đó quả bi 1 dừng lại, và quả bi 2 nhận toàn bộ vận tốc, như hai xe lăn giống nhau ở @sec:mom-elastic. Người chơi bi-a dùng quy tắc này để nhắm bi cái. Bi thật mất đi một ít động năng, nên góc hơi nhỏ hơn \qty{90}{°}. Bi cái thật còn quay tròn, và chuyển động quay làm đường đi của nó cong đi sau va chạm.

Quy tắc này cũng dùng được để kiểm tra. Hai đĩa trượt giống nhau trên bàn đệm khí đi ra với góc nhỏ hơn nhiều so với \qty{90}{°} thì đã mất động năng.

::: check chk:mom-two-dimensions
1. Quả bóng \qty{0.50}{kg} chuyển động với tốc độ \qty{4.0}{m/s}, hợp \qty{30}{°} phía trên chiều dương trục $x$. Tìm $p_x$ và $p_y$.
2. Trước va chạm, động lượng tổng của hai vật có $p_x = \qty{3.0}{kg m/s}$ và $p_y = \qty{-1.0}{kg m/s}$. Sau va chạm, vật 1 có $p_x = \qty{1.0}{kg m/s}$ và $p_y = \qty{0.50}{kg m/s}$. Tìm cả hai thành phần động lượng của vật 2.
3. Đĩa trượt va chạm đàn hồi với đĩa trượt giống hệt đang đứng yên, rồi đi ra hợp \qty{40}{°} với đường đi ban đầu. Tìm hướng của đĩa trượt thứ hai.
4. Quả bi-a chạy với tốc độ \qty{3.0}{m/s} va chạm đàn hồi với quả bi giống hệt đang đứng yên. Nó đi ra hợp \qty{60}{°} với đường đi ban đầu. Tìm cả hai tốc độ sau va chạm.
5. Hai đĩa trượt giống nhau đi ra hợp với nhau góc \qty{70}{°}, sau khi đĩa này đập vào đĩa kia đang đứng yên. Cho biết động năng có giữ nguyên không.
:::
