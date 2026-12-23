---
title: Va chạm trong hai chiều
source: content/M1-mechanics/07-collisions/04-collisions-in-2d.md
source_hash: "cd5fdc91"
translator: agent:m1ch07
reviewed_by: ""
---

Trên một [bàn bi-a]{.idx}, trên một [bàn đệm khí]{.idx} hay trong một chất khí, các vật ít khi va vào nhau trực diện. Một quả bóng đập hơi lệch tâm vào một quả khác sẽ làm quả kia bay chếch đi, và chính nó cũng rẽ sang hướng khác. Mục này [mở rộng các quy luật trên đường thẳng ra mặt phẳng]{.idx key="va chạm!hai chiều"}. Bây giờ động lượng cho hai phương trình chứ không phải một, và hệ quy chiếu khối tâm cho một hình ảnh đơn giản của mọi va chạm đàn hồi. Nhờ đó, câu hỏi về hai quả bi-a trong phần “Dự đoán” có một câu trả lời ngắn gọn.

## Động lượng trong mặt phẳng

Động lượng là một vectơ, và khi không có ngoại lực thì tổng động lượng không đổi (Chương 5). Với hai vật trong một mặt phẳng,
$$ m_1\mathbf{v}_{1\mathrm{i}} + m_2\mathbf{v}_{2\mathrm{i}} = m_1\mathbf{v}_{1\mathrm{f}} + m_2\mathbf{v}_{2\mathrm{f}} . $$ {#eq:momentum-2d}
Mỗi thành phần $x$ và $y$ cho ta một phương trình. Trong va chạm đàn hồi, động năng cho phương trình thứ ba. Sau va chạm có bốn ẩn: hai thành phần của mỗi vận tốc cuối. Vậy ta còn thiếu một phương trình. Thông tin thứ tư là cách hai vật gặp nhau: vật thứ nhất đập lệch tâm bao nhiêu. Nếu thí nghiệm đo được góc của vật bị đập sau va chạm, các phương trình cho ta mọi đại lượng còn lại. Góc của vật thứ nhất không phải lúc nào cũng đủ: khi vật thứ nhất nặng hơn, có hai đường đi ứng với góc đó.

@fig:two-d-momentum-triangle biểu diễn @eq:momentum-2d bằng hình vẽ cho một vật đập vào một vật đứng yên. Động lượng $\mathbf{p}_{1\mathrm{i}}$ trước va chạm là tổng của hai động lượng sau va chạm, nên ba mũi tên tạo thành một tam giác.

::: figure fig:two-d-momentum-triangle {fig=m1-07-two-d-momentum-triangle width=1}
(a) Vật 1 đập lệch tâm vào vật 2 đang đứng yên, và cả hai rời đi theo các góc so với đường đi ban đầu. (b) Các động lượng sau va chạm, đặt nối đuôi nhau, cộng lại bằng động lượng trước va chạm: $\mathbf{p}_{1\mathrm{i}} = \mathbf{p}_{1\mathrm{f}} + \mathbf{p}_{2\mathrm{f}}$. Tam giác này đúng cho mỗi va chạm, đàn hồi hay không.
:::

## Hai khối lượng bằng nhau rời đi vuông góc

Xét hai vật có cùng khối lượng $m$, vật 2 đứng yên, và một va chạm đàn hồi. Chia phương trình động lượng cho $m$ và phương trình năng lượng cho $m/2$:
$$ \mathbf{v}_{1\mathrm{i}} = \mathbf{v}_{1\mathrm{f}} + \mathbf{v}_{2\mathrm{f}} , \qquad v_{1\mathrm{i}}^2 = v_{1\mathrm{f}}^2 + v_{2\mathrm{f}}^2 . $$ {#eq:equal-masses-2d}

::: derivation der:equal-masses-right-angle (Hai khối lượng bằng nhau rời đi vuông góc)
Lấy tích vô hướng của phương trình thứ nhất của @eq:equal-masses-2d với chính nó (math3:S23, Chương 3):
$$ v_{1\mathrm{i}}^2 = (\mathbf{v}_{1\mathrm{f}} + \mathbf{v}_{2\mathrm{f}}) \cdot (\mathbf{v}_{1\mathrm{f}} + \mathbf{v}_{2\mathrm{f}}) = v_{1\mathrm{f}}^2 + v_{2\mathrm{f}}^2 + 2\,\mathbf{v}_{1\mathrm{f}} \cdot \mathbf{v}_{2\mathrm{f}} . $$
Trừ đi phương trình thứ hai của @eq:equal-masses-2d, ta còn lại
$$ \mathbf{v}_{1\mathrm{f}} \cdot \mathbf{v}_{2\mathrm{f}} = 0 . $$ {#eq:right-angle}
Tích vô hướng của hai vectơ bằng không khi một trong hai vectơ bằng không hoặc khi chúng vuông góc với nhau. Vậy có hai trường hợp. Trong một va chạm trực diện, vật 1 dừng lại và vật 2 nhận vận tốc của nó, như trong @sec:collisions-in-1d. Trong mọi va chạm khác, hai vật rời đi theo hai hướng hợp với nhau góc $90^\circ$.
:::

::: lean der:equal-masses-right-angle
Lean kiểm tra @eq:right-angle cho các vận tốc trong một không gian có số chiều bất kì. Một vật khối lượng $m \ne 0$ có vận tốc $\mathbf{v}_{1\mathrm{i}}$ va chạm với một vật cùng khối lượng đang đứng yên. Nếu tổng động lượng và tổng động năng sau va chạm bằng các giá trị trước va chạm, thì $\mathbf{v}_{1\mathrm{f}} \cdot \mathbf{v}_{2\mathrm{f}} = 0$. Hai trường hợp, va chạm trực diện và góc vuông, là cách văn bản đọc giá trị không này. Chúng không thuộc phát biểu trong Lean.
:::

Vậy câu trả lời cho câu hỏi Dự đoán là $90^\circ$, và nó không phụ thuộc vào việc quả bóng thứ nhất đập lệch tâm nhiều hay ít. Độ lệch quyết định góc vuông được chia thế nào giữa hai đường đi. Sau một cú đập gần như trực diện, quả bóng thứ hai đi nhanh, gần như thẳng về phía trước, còn quả bóng thứ nhất đi chậm, gần như sang ngang. Sau một cú đập sượt, quả bóng thứ nhất chỉ rẽ một chút, còn quả bóng thứ hai đi chậm, gần như sang ngang. Tổng hai góc so với đường đi ban đầu luôn bằng $90^\circ$. Ba vận tốc của @eq:equal-masses-2d tạo thành một tam giác vuông có cạnh huyền là $\mathbf{v}_{1\mathrm{i}}$, như @fig:billiards-90-degrees cho thấy.

::: figure fig:billiards-90-degrees {fig=m1-07-billiards-90-degrees width=1}
(a) Một quả bóng đập lệch tâm vào một quả bóng cùng khối lượng đang đứng yên. Sau một va chạm đàn hồi, hai đường đi hợp với nhau một góc vuông. (b) Các vận tốc: $\mathbf{v}_{1\mathrm{f}}$ và $\mathbf{v}_{2\mathrm{f}}$ cộng lại bằng $\mathbf{v}_{1\mathrm{i}}$ và vuông góc với nhau, nên đầu mút của chúng nằm trên một đường tròn có đường kính là $\mathbf{v}_{1\mathrm{i}}$.
:::

Các quả bi-a thật mất vài phần trăm động năng trong một va chạm, nên góc đó nhỏ hơn $90^\circ$ một chút. Các quả bóng cũng lăn và xoay trên mặt nỉ. Chuyển động xoay không làm thay đổi góc tại lúc hai quả bóng tách nhau, nhưng sau đó ma sát với mặt nỉ làm cong đường đi của quả bóng thứ nhất. Người chơi bi-a biết tận dụng điều này.

## Góc tán xạ

::: definition def:scattering-angle (Góc tán xạ)
**Góc tán xạ** $\theta$ của một vật trong một va chạm là góc giữa vận tốc của nó sau va chạm và vận tốc của nó trước va chạm. Trong hệ quy chiếu khối tâm, góc tán xạ là $\theta'$.
:::

Trong hệ quy chiếu khối tâm, một va chạm đàn hồi cũng đơn giản trong mặt phẳng. Trước và sau va chạm, hai động lượng đều có độ lớn bằng nhau và ngược chiều nhau (@eq:cm-momenta), và động năng $K_\text{rel}$ không đổi. Vậy mỗi vật rời đi với đúng tốc độ lúc nó đến. Chỉ có hướng thay đổi: cả hai vận tốc quay cùng một góc $\theta'$, và chúng vẫn ngược chiều nhau.

Bây giờ hãy quay lại hệ phòng thí nghiệm, nơi vật 1 chuyển động với vận tốc $\mathbf{v}$ đập vào vật 2 đang đứng yên. Khối tâm chuyển động với vận tốc $\mathbf{v}_\mathrm{cm} = m_1\mathbf{v}/M$, trong đó $M = m_1 + m_2$. Trong hệ quy chiếu khối tâm, vật 1 đến với tốc độ $v - v_\mathrm{cm} = m_2 v/M$ và rời đi với cùng tốc độ đó, theo một hướng quay đi một góc $\theta'$. Vận tốc của nó trong phòng thí nghiệm sau va chạm là
$$ \mathbf{v}_{1\mathrm{f}} = \mathbf{v}_\mathrm{cm} + \mathbf{v}_{1\mathrm{f}}' , \qquad \lvert\mathbf{v}_{1\mathrm{f}}'\rvert = \frac{m_2}{M}\,v . $$ {#eq:velocity-diagram}
Đầu mút của $\mathbf{v}_{1\mathrm{f}}$ nằm trên một đường tròn bán kính $m_2 v/M$ quanh đầu mút của $\mathbf{v}_\mathrm{cm}$. Đây là [giản đồ vận tốc]{.idx} của @fig:velocity-diagram-cm. Mỗi góc $\theta'$ cho một điểm trên đường tròn.

::: figure fig:velocity-diagram-cm {fig=m1-07-velocity-diagram-cm width=1 interactive=velocity-diagram-cm}
Giản đồ vận tốc của một va chạm đàn hồi với vật 2 đứng yên. Mũi tên $\mathbf{v}_\mathrm{cm}$ kết thúc tại tâm C của một đường tròn bán kính $m_2 v/M$. Vật 1 rời va chạm với một vận tốc có đầu mút nằm trên đường tròn, ở góc $\theta'$ so với hướng ban đầu khi nhìn từ C. (a) $m_1 < m_2$: đường tròn bao quanh điểm gốc của các mũi tên, và vật 1 có thể tán xạ theo mọi góc. (b) $m_1 = m_2$: đường tròn đi qua điểm gốc. (c) $m_1 > m_2$: điểm gốc nằm ngoài đường tròn, và góc tán xạ $\theta_1$ không thể vượt quá $\theta_\text{max}$.
:::

Các thành phần của @eq:velocity-diagram dọc theo $\mathbf{v}$ và vuông góc với nó là $(m_1 + m_2\cos\theta')\,v/M$ và $m_2 v\sin\theta'/M$. Tỉ số của chúng là tang của góc tán xạ trong phòng thí nghiệm:
$$ \tan\theta_1 = \frac{\sin\theta'}{\cos\theta' + m_1/m_2} . $$ {#eq:lab-scattering-angle}
Vật 2 ban đầu đứng yên, nên trong hệ quy chiếu khối tâm nó đến với vận tốc $-\mathbf{v}_\mathrm{cm}$, có độ lớn $m_1 v/M$. Đầu mút của vận tốc cuối của nó nằm trên một đường tròn bán kính $m_1 v/M$ quanh đầu mút của $\mathbf{v}_\mathrm{cm}$, và đường tròn này đi qua điểm gốc của các mũi tên. Vật 2 rời đi theo góc $\theta_2 = (180^\circ - \theta')/2$ so với $\mathbf{v}$, vì hai bán kính tới điểm gốc và tới đầu mút tạo thành một tam giác cân.

Ba trường hợp của @fig:velocity-diagram-cm khác nhau ở vị trí của điểm gốc các mũi tên.

- *Một vật nhẹ đập vào một vật nặng*, $m_1 < m_2$. Điểm gốc nằm trong đường tròn. Vật 1 có thể rời đi theo mọi hướng, kể cả bật thẳng trở lại. Một quả bóng bật lại từ bức tường chính là theo cách này.
- *Hai khối lượng bằng nhau.* Điểm gốc nằm trên đường tròn. Khi đó $\tan\theta_1 = \sin\theta'/(1 + \cos\theta') = \tan(\theta'/2)$, nên $\theta_1 = \theta'/2$ và $\theta_1 + \theta_2 = 90^\circ$, như trong @der:equal-masses-right-angle.
- *Một vật nặng đập vào một vật nhẹ*, $m_1 > m_2$. Điểm gốc nằm ngoài đường tròn. Vật 1 lệch hướng nhiều nhất khi $\mathbf{v}_{1\mathrm{f}}$ tiếp xúc với đường tròn. Khi đó bán kính vuông góc với $\mathbf{v}_{1\mathrm{f}}$, và
$$ \sin\theta_\text{max} = \frac{m_2 v/M}{m_1 v/M} = \frac{m_2}{m_1} . $$ {#eq:max-scattering-angle}

::: example ex:alpha-electron (Một hạt alpha đập vào một electron)
Một [hạt alpha]{.idx}, có khối lượng $m_\alpha = \qty{6.645e-27}{kg}$, đập vào một electron đứng yên. Lực giữa chúng chỉ tác dụng khi chúng ở gần nhau, nên va chạm là đàn hồi. Electron có thể làm hạt alpha lệch đi một góc lớn nhất bằng bao nhiêu?

*Ước lượng.* Hạt alpha nặng hơn electron vài nghìn lần, nên góc này cỡ vài phần mười nghìn radian.

*Lời giải.* Theo @eq:max-scattering-angle, với $m_e = \const[4]{m_e}$,
$$ \sin\theta_\text{max} = \frac{m_e}{m_\alpha} = 1.371 \times 10^{-4} , $$
nên $\theta_\text{max} = \qty{1.371e-4}{rad}$, tức $0{,}0079^\circ$.

*Kiểm tra.* Một quả bóng bowling đập vào một quả bóng bàn cũng hầu như không rẽ hướng. Năm 1909, [Geiger và Marsden]{.idx key="thí nghiệm Geiger và Marsden"} bắn các hạt alpha qua một lá vàng mỏng, và một vài hạt bật trở lại. Các electron không thể làm hạt alpha lệch quá $0{,}008^\circ$, nên trong nguyên tử phải có một thứ nặng hơn hạt alpha. Rutherford tìm ra nó năm 1911: hạt nhân nhỏ và nặng.
:::

## Đĩa cứng và tham số va chạm

Điều gì quyết định góc $\theta'$? Với hai [đĩa cứng]{.idx} nhẵn, hay hai quả bóng nhẵn, đó là cú đập lệch tâm nhiều hay ít.

::: definition def:impact-parameter (Tham số va chạm)
**Tham số va chạm** $b$ của một va chạm là khoảng cách giữa đường thẳng mà vật 1 chuyển động trên đó trước va chạm và đường thẳng song song đi qua tâm của vật 2.
:::

Gọi bán kính của hai đĩa là $R_1$ và $R_2$, và đặt $d = R_1 + R_2$. Chúng chỉ chạm nhau nếu $b < d$. Lúc tiếp xúc, hai tâm cách nhau một khoảng $d$, và đường thẳng qua hai tâm hợp với vận tốc của vật 1 một góc $\alpha$, với
$$ \sin\alpha = \frac{b}{d} , $$ {#eq:contact-angle}
như @fig:impact-parameter-discs cho thấy. Các đĩa nhẵn chỉ đẩy nhau dọc theo đường nối tâm. Trong hệ quy chiếu khối tâm, thành phần của mỗi vận tốc dọc theo đường đó đổi chiều, còn thành phần vuông góc với nó giữ nguyên, như với một quả bóng nảy khỏi một bức tường. Mỗi vận tốc bị phản xạ qua mặt phẳng tiếp xúc. Góc giữa vận tốc tới và đường nối tâm là $\alpha$, nên vận tốc quay đi một góc $180^\circ - 2\alpha$:
$$ \theta' = 180^\circ - 2\alpha , \qquad \cos\frac{\theta'}{2} = \frac{b}{d} . $$ {#eq:hard-disc-angle}
Một cú đập trực diện, $b = 0$, cho $\theta' = 180^\circ$: trong hệ quy chiếu khối tâm, các vật bật thẳng trở lại. Một cú đập sượt, $b \to d$, cho $\theta' \to 0$. Vật 2 bị đẩy dọc theo đường nối tâm, nên trong phòng thí nghiệm nó rời đi theo góc $\alpha$ so với hướng ban đầu. Điều này phù hợp với $\theta_2 = (180^\circ - \theta')/2$.

::: figure fig:impact-parameter-discs {fig=m1-07-impact-parameter-discs width=1}
Hai đĩa cứng nhẵn tại lúc tiếp xúc. Đĩa 1 chuyển động dọc theo một đường thẳng cách tâm của đĩa 2 một khoảng $b$, tham số va chạm. Đường nối tâm, có độ dài $d = R_1 + R_2$, hợp với hướng ban đầu một góc $\alpha$, với $\sin\alpha = b/d$. Lực đẩy tác dụng dọc theo đường nối tâm, nên đĩa 2 rời đi dọc theo đường đó.
:::

Với hai khối lượng bằng nhau, góc tán xạ của vật 1 trong phòng thí nghiệm là $\theta_1 = \theta'/2$, nên $\cos\theta_1 = b/d$. @fig:scattering-angle biểu diễn $\theta_1$ theo $b/d$ cho ba tỉ số khối lượng.

::: figure fig:scattering-angle {fig=m1-07-scattering-angle width=1}
Góc tán xạ $\theta_1$ của đĩa 1 trong phòng thí nghiệm theo tham số va chạm $b/d$, cho các va chạm đàn hồi của các đĩa cứng nhẵn, với đĩa 2 đứng yên. Với $m_1/m_2 = 0{,}25$, một cú đập trực diện làm đĩa 1 bật thẳng trở lại, ở $180^\circ$. Với hai khối lượng bằng nhau, $\cos\theta_1 = b/d$. Với $m_1/m_2 = 4$, góc không bao giờ vượt quá $\theta_\text{max} = 14{,}5^\circ$.
:::

::: example ex:half-ball-hit (Một cú đập nửa bóng)
Một quả bi-a chuyển động với tốc độ $v = \qty{2.0}{m/s}$ đập vào một quả bóng cùng khối lượng và kích thước đang đứng yên, với tham số va chạm bằng bán kính của một quả bóng. Coi các quả bóng là nhẵn và va chạm là đàn hồi. Tìm hướng và tốc độ của cả hai quả bóng sau va chạm.

*Ước lượng.* Cú đập này nằm giữa cú trực diện và cú sượt, nên mỗi quả bóng nhận một phần tốc độ đáng kể.

*Lời giải.* Ở đây $d$ là đường kính, gấp đôi bán kính, nên $b/d = 0{,}5$. Theo @eq:contact-angle, $\alpha = 30^\circ$. Quả bóng 2 rời đi dọc theo đường nối tâm ở $30^\circ$, và quả bóng 1 ở $\theta_1 = 60^\circ$ về phía bên kia, vì $\cos\theta_1 = b/d = 0{,}5$. Các tốc độ suy ra từ tam giác vuông của @fig:billiards-90-degrees:
$$ v_{1\mathrm{f}} = v\cos 60^\circ = \qty{1.0}{m/s} , \qquad v_{2\mathrm{f}} = v\cos 30^\circ = \sqrt{3}\,\mathrm{m/s} = \qty{1.73}{m/s} . $$

*Kiểm tra.* Dọc theo hướng ban đầu, $1{,}0\cos 60^\circ + \sqrt{3}\cos 30^\circ = 0{,}50 + 1{,}50 = 2{,}0$, tính bằng $\mathrm{m/s}$. Vuông góc với hướng đó, $1{,}0\sin 60^\circ - \sqrt{3}\sin 30^\circ = 0{,}866 - 0{,}866 = 0$. Tổng bình phương các tốc độ cũng khớp: $1{,}0 + 3{,}0 = 4{,}0 = 2{,}0^2$, nên động năng như cũ.
:::

## Nhiều vật

Một chất khí là một đám đông các phân tử va chạm với nhau liên tục. Một mô hình các đĩa cứng chuyển động trong một hộp cho thấy các va chạm làm thay đổi một đám đông như thế nào. Mỗi va chạm giữ nguyên tổng động lượng. Nếu mỗi va chạm là đàn hồi, tổng động năng cũng giữ nguyên, nhưng mỗi va chạm lại chia nó theo một cách mới. Nếu $e < 1$, mỗi va chạm lấy đi một phần $K_\text{rel}$ của hai vật va vào nhau, và đám đông nguội dần.

@fig:collide-snapshot cho thấy 30 đĩa trong một hộp có các cạnh nối vòng: một đĩa rời đi ở bên phải sẽ quay lại ở bên trái. Vậy không có bức tường nào đẩy các đĩa, và không có ngoại lực nào tác dụng. @fig:collide-conservation biểu diễn tổng động lượng và tổng động năng theo thời gian, được tính từng va chạm một.

::: figure fig:collide-snapshot {fig=m1-07-collide-snapshot width=1 interactive=collide-snapshot}
Ba mươi đĩa cứng bằng nhau trong một hộp vuông có các cạnh nối vòng, với vận tốc của chúng vẽ bằng mũi tên, lúc đầu (a) và sau 200 va chạm (b). Lúc đầu mọi đĩa có cùng tốc độ theo các hướng ngẫu nhiên. Sau nhiều va chạm, một số đĩa nhanh và một số khác chậm.
:::

::: figure fig:collide-conservation {fig=m1-07-collide-conservation width=1}
Các đĩa của @fig:collide-snapshot theo thời gian. (a) Hai thành phần của tổng động lượng: chúng giữ nguyên tới sai số làm tròn của máy tính, với $e = 1$ và với $e = 0{,}9$. (b) Tổng động năng chia cho giá trị lúc đầu của nó: nó giữ ở 1 với $e = 1$ và giảm với $e = 0{,}9$, chậm dần khi các đĩa chậm lại và va chạm ít thường xuyên hơn.
:::

Động lượng của đám đông giữ nguyên, và năng lượng của nó cũng vậy khi $e = 1$. Nhưng tốc độ của từng đĩa trải rộng ra: đám đông chuyển từ các tốc độ bằng nhau sang một phân bố tốc độ rộng, rồi giữ gần như nguyên phân bố đó. Sự phân bố tốc độ này là điểm khởi đầu của thuyết động học chất khí trong Tập T3.

::: simulation sim:collide (Từng va chạm một) {sim=collide}
Chương trình `sims/M1/collide` tính các va chạm của chương này bằng các công thức của chương. Trên một đường thẳng, nó cho các giá trị của @ex:sticky-cars, @ex:elastic-two-carts và @ex:head-on-vs-wall. Nó cũng nhìn các xe của @ex:elastic-two-carts từ các hệ quy chiếu chuyển động với tốc độ từ 0 đến \qty{2.0}{m/s}. Động lượng và động năng thay đổi theo hệ quy chiếu, nhưng vận tốc tương đối và năng lượng mà va chạm lấy đi thì không. Trong mặt phẳng, nó cho các góc của @fig:scattering-angle: góc lớn nhất của đĩa 1 là $14{,}48^\circ$ với $m_1/m_2 = 4$ và $30{,}00^\circ$ với $m_1/m_2 = 2$, như @eq:max-scattering-angle cho biết. Nó di chuyển 30 đĩa của @fig:collide-snapshot từ va chạm này đến va chạm tiếp theo, không có bước thời gian, nên sai số duy nhất là sai số làm tròn. Tổng động lượng thay đổi khoảng $10^{-16}$. Với $e = 1$, động năng thay đổi $2 \times 10^{-15}$ giá trị của nó qua 249 va chạm, và tốc độ trải rộng từ 0,14 đến 2,31 lần tốc độ lúc đầu. Với $e = 0{,}9$, một nửa động năng mất đi ở $t = 1{,}35$, và còn 32 phần trăm sau 200 va chạm, ở $t = 2{,}24$. Thời gian tính bằng đơn vị cạnh hộp chia cho tốc độ lúc đầu. Điểm khởi đầu là ngẫu nhiên, nên các số này hơi khác các số của @fig:collide-conservation. Thay đổi số đĩa bằng cờ `-n`, bán kính của chúng bằng `-radius` và hệ số phục hồi bằng `-e`.
:::

::: check chk:collisions-2d
1. Một đĩa trượt $\qty{0.20}{kg}$ với tốc độ $\qty{3.0}{m/s}$ dọc theo $x$ đập vào một đĩa trượt $\qty{0.20}{kg}$ đứng yên. Sau va chạm, đĩa thứ nhất chuyển động với tốc độ $\qty{1.5}{m/s}$ ở góc $60^\circ$ so với trục $x$. Tìm vận tốc của đĩa thứ hai.
2. Va chạm của câu 1 có đàn hồi không?
3. Một vật nặng có khối lượng $m_1 = 2m_2$ đập đàn hồi vào một vật có khối lượng $m_2$ đứng yên. Góc tán xạ lớn nhất của vật nặng là bao nhiêu?
4. Hai đĩa nhẵn bằng nhau va chạm với $b/d = 0{,}80$. Tìm góc tán xạ của đĩa 1 trong hệ quy chiếu khối tâm và trong phòng thí nghiệm.
:::
