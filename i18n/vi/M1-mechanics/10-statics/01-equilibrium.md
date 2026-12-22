---
title: Cân bằng của vật rắn
source: content/M1-mechanics/10-statics/01-equilibrium.md
source_hash: "79e59a10"
translator: agent:m1ch10
reviewed_by: ""
---

Một tấm biển treo trước cửa hiệu, ở đầu một thanh ngang được sợi cáp giữ lại. Không có gì chuyển động, nên tưởng như chẳng có gì xảy ra. Nhưng sợi cáp căng, và thanh ép mạnh vào tường. Các lực ấy lớn bao nhiêu? Tấm biển đứng yên nên gia tốc của nó bằng không, và định luật 2 Newton cho ta các phương trình của các lực. Phần cơ học đi tìm các lực tác dụng lên vật đứng yên là **tĩnh học**. Mục này tìm các phương trình đó, cho thấy chúng có dạng đơn giản trong mặt phẳng, và biến chúng thành một phương pháp.

## Hai điều kiện, không phải một

Các vật trong chương này là vật rắn: khoảng cách giữa hai điểm bất kì của vật không thay đổi. Dầm thật có cong đi một chút khi chịu tải, nhưng độ cong nhỏ đến mức các lực hầu như không thay đổi. Chương 8 dùng cùng mô hình vật rắn này cho chuyển động quay.

Chương 5 đã cho thấy khối tâm của một hệ bất kì chuyển động như một chất điểm mang toàn bộ khối lượng và chịu tác dụng của tổng ngoại lực, $M\mathbf{a}_\mathrm{cm} = \mathbf{F}_\text{ext}$ (@der:cm-motion). Vậy một vật đứng yên cần có hợp lực bằng không. Như thế chưa đủ. Hãy đẩy một cây thước nằm trên mặt bàn nhẵn bằng hai lực bằng nhau và ngược chiều, mỗi lực ở một đầu thước và vuông góc với thước, như trên @fig:equilibrium-two-conditions (b). Các lực có tổng bằng không, và tâm của thước vẫn ở chỗ cũ. Nhưng thước quay.

::: figure fig:equilibrium-two-conditions {fig=m1-10-equilibrium-two-conditions width=1}
Hai lực cùng độ lớn và ngược chiều tác dụng lên một cây thước, nhìn từ trên xuống. (a) Hai lực tác dụng dọc theo cùng một đường thẳng: chúng có tổng bằng không, các mômen lực của chúng triệt tiêu nhau, và thước đứng yên. (b) Hai lực tác dụng dọc theo hai đường thẳng song song cách nhau một khoảng $d$. Chúng vẫn có tổng bằng không, nên tâm thước đứng yên. Nhưng cùng nhau chúng có mômen lực $Fd$, và thước quay quanh tâm của nó.
:::

Tác dụng làm quay của một lực là mômen lực của nó, đã gặp ở Chương 8. Chọn một điểm $O$, và gọi $\mathbf{r}$ là vectơ từ $O$ đến điểm đặt của lực $\mathbf{F}$. Mômen lực của $\mathbf{F}$ đối với $O$ là $\boldsymbol{\tau} = \mathbf{r}\times\mathbf{F}$. Trong chương này mọi lực đều nằm trong mặt phẳng $x$-$y$, nên mỗi mômen lực hướng theo trục $z$, và thành phần duy nhất của nó là
$$ \tau_z = xF_y - yF_x . $$ {#eq:torque-plane}
Độ lớn của nó là $Fd$, trong đó cánh tay đòn $d$ là khoảng cách từ $O$ đến giá của lực. Ta quy ước mômen lực là dương khi lực làm vật quay ngược chiều kim đồng hồ quanh $O$, và là âm khi lực làm vật quay theo chiều kim đồng hồ. Đơn vị là niutơn mét, N m. Một cặp lực bằng nhau và ngược chiều trên hai đường thẳng song song, như trên @fig:equilibrium-two-conditions (b), là một [ngẫu lực]{.idx}. Hợp lực của nó bằng không và mômen lực của nó bằng $Fd$.

## Các điều kiện rút ra từ các định luật Newton

Vì sao các mômen lực phải có tổng bằng không đối với một vật đứng yên? Các định luật Newton cho các hạt của vật trả lời câu hỏi này, và câu trả lời chỉ cần các định luật của Chương 3.

::: derivation der:equilibrium-conditions (Các điều kiện cân bằng)
Coi vật gồm nhiều hạt, có khối lượng $m_i$ tại các vị trí $\mathbf{r}_i$, trong đó chỉ số $i$ đánh số các hạt. Lên hạt $i$ có một ngoại lực $\mathbf{F}_i$ tác dụng, và mỗi hạt $j$ khác đẩy hoặc kéo nó bằng nội lực $\mathbf{F}_{ij}$. Vật đứng yên, nên mỗi hạt có $\mathbf{a}_i = 0$, và với mỗi hạt, định luật 2 Newton cho
$$ \mathbf{F}_i + \sum_{j \ne i} \mathbf{F}_{ij} = 0 . $$
Cộng các phương trình này cho mọi hạt. Theo định luật 3 Newton, $\mathbf{F}_{ji} = -\mathbf{F}_{ij}$, nên các nội lực triệt tiêu nhau từng cặp, và
$$ \sum_i \mathbf{F}_i = 0 . $$ {#eq:sum-forces-zero}
Bây giờ nhân có hướng từ bên trái mỗi phương trình với $\mathbf{r}_i$, rồi lại cộng lại:
$$ \sum_i \mathbf{r}_i\times\mathbf{F}_i + \sum_i\sum_{j \ne i} \mathbf{r}_i\times\mathbf{F}_{ij} = 0 . $$
Trong tổng kép, các số hạng của mỗi cặp $i, j$ cho $\mathbf{r}_i\times\mathbf{F}_{ij} + \mathbf{r}_j\times\mathbf{F}_{ji} = (\mathbf{r}_i - \mathbf{r}_j)\times\mathbf{F}_{ij}$. Nội lực giữa hai hạt tác dụng dọc theo đường thẳng nối chúng, nên $\mathbf{F}_{ij}$ song song với $\mathbf{r}_i - \mathbf{r}_j$, và tích có hướng bằng không. Phần còn lại là
$$ \sum_i \mathbf{r}_i\times\mathbf{F}_i = 0 . $$ {#eq:sum-torques-zero}
:::

Vậy một vật đứng yên có tổng ngoại lực bằng không và tổng mômen của các ngoại lực bằng không. Các nội lực không có mặt trong cả hai tổng. Điều ngược lại cũng đúng: nếu cả hai tổng đều bằng không, một vật rắn đang đứng yên sẽ tiếp tục đứng yên. Khối tâm của nó không bắt đầu chuyển động, theo @der:cm-motion, và vật không bắt đầu quay, vì Chương 8 cho thấy chính tổng mômen lực làm cho một vật rắn quay.

::: definition def:static-equilibrium (Cân bằng tĩnh)
Một vật rắn ở trạng thái **cân bằng tĩnh** khi nó đứng yên và tiếp tục đứng yên. Khi đó tổng ngoại lực và tổng mômen của các ngoại lực tác dụng lên vật bằng không:
$$ \sum\mathbf{F} = 0 , \qquad \sum\boldsymbol{\tau} = 0 . $$
:::

## Mômen lực đối với một điểm bất kì

@eq:sum-torques-zero dùng các mômen lực đối với gốc tọa độ. Gốc nào? Điểm nào cũng được, và quyền tự do chọn điểm này là công cụ chính của tĩnh học.

::: derivation der:torque-any-point (Khi hợp lực bằng không, mômen lực như nhau đối với mọi điểm)
Cho các lực $\mathbf{F}_i$ tác dụng tại các điểm $\mathbf{r}_i$, với $\sum_i\mathbf{F}_i = 0$. Tổng mômen của chúng đối với một điểm $P$ tại $\mathbf{r}_P$ là
$$ \boldsymbol{\tau}_P = \sum_i (\mathbf{r}_i - \mathbf{r}_P)\times\mathbf{F}_i = \sum_i \mathbf{r}_i\times\mathbf{F}_i - \mathbf{r}_P\times\sum_i\mathbf{F}_i = \boldsymbol{\tau}_O - \mathbf{r}_P\times 0 = \boldsymbol{\tau}_O . $$
Bước thứ hai đưa vectơ không đổi $\mathbf{r}_P$ ra ngoài tổng, nhờ tính phân phối của tích có hướng (math3:A1, Chương 1).
:::

Vậy khi các lực có tổng bằng không, tổng mômen lực có cùng một giá trị đối với mọi điểm. Nếu nó bằng không đối với một điểm, nó bằng không đối với mọi điểm, kể cả một điểm ở ngoài vật. @fig:torque-any-point kiểm tra điều này trên một tấm ván đặt trên hai gối đỡ.

::: figure fig:torque-any-point {fig=m1-10-torque-any-point width=1}
Một tấm ván trọng lượng $\qty{200}{N}$ đặt trên hai gối đỡ cách nhau $\qty{1.6}{m}$, với tâm của ván cách gối đỡ bên trái $\qty{1.0}{m}$. Các gối đỡ đẩy lên với lực $\qty{75}{N}$ và $\qty{125}{N}$. Tổng mômen lực bằng không đối với đầu trái $O$, đối với điểm $P$ ở ngoài tấm ván, và đối với điểm $Q$ ở phía trên tấm ván. Bảng sau hình cho mômen của từng lực đối với từng điểm.
:::

Các mômen lực của @fig:torque-any-point, tính bằng N m, với chiều ngược chiều kim đồng hồ là dương:

| Lực | Đối với $O$ ($x = 0$) | Đối với $P$ ($x = -\qty{0.5}{m}$) | Đối với $Q$ ($x = \qty{1.3}{m}$) |
| --- | --- | --- | --- |
| $\qty{75}{N}$ hướng lên tại $x = 0$ | $0$ | $+37{,}5$ | $-97{,}5$ |
| $\qty{200}{N}$ hướng xuống tại $x = \qty{1.0}{m}$ | $-200$ | $-300$ | $+60$ |
| $\qty{125}{N}$ hướng lên tại $x = \qty{1.6}{m}$ | $+200$ | $+262{,}5$ | $+37{,}5$ |
| Tổng | $0$ | $0$ | $0$ |

Các lực đều thẳng đứng, nên mômen lực chỉ phụ thuộc vào các khoảng cách theo phương ngang, và $Q$ cho cùng các con số như mọi điểm trên đường thẳng đứng đi qua nó.

## Ba phương trình trong mặt phẳng

Khi mọi lực nằm trong một mặt phẳng, các phương trình vectơ của @def:static-equilibrium trở thành ba phương trình cho các con số:
$$ \sum F_x = 0 , \qquad \sum F_y = 0 , \qquad \sum \tau_z = 0 \ \text{đối với một điểm.} $$ {#eq:three-equations}
Ba phương trình có thể xác định nhiều nhất ba ẩn số: chẳng hạn độ lớn và hướng của lực tại một [bản lề]{.idx} (hai con số) và lực căng của một sợi cáp. Bạn có thể thay một trong hai phương trình lực bằng một phương trình mômen lực đối với một điểm thứ hai. Khi đó đường thẳng đi qua hai điểm không được vuông góc với trục của phương trình lực mà bạn giữ lại. Bạn cũng có thể thay cả hai phương trình lực bằng các phương trình mômen lực đối với ba điểm không thẳng hàng. Mỗi hệ phương trình mới vẫn tương đương với @eq:three-equations, và thường giải nhanh hơn.

## Phương pháp

Bài toán tĩnh học nào cũng giải theo cùng các bước. @fig:statics-method-strip minh họa các bước đó với tấm biển của ví dụ tiếp theo.

1. Chọn vật. Vẽ riêng vật đó, tách khỏi các vật đỡ nó.
2. Vẽ từng ngoại lực tại điểm đặt của nó: trọng lượng tại trọng tâm (@sec:centre-of-gravity), một lực tại mỗi điểm tiếp xúc, và lực kéo của mỗi sợi cáp dọc theo sợi cáp. Đặt một kí hiệu cho mỗi ẩn số. Nếu bạn không biết hướng của một lực, như tại một bản lề, hãy vẽ hai thành phần của nó.
3. Chọn các trục, và chọn điểm để tính mômen lực. Hãy lấy một điểm có một lực chưa biết tác dụng: mômen của lực đó đối với điểm ấy bằng không, nên nó không có mặt trong phương trình.
4. Viết ba phương trình của @eq:three-equations và giải chúng. Một đáp số âm nghĩa là lực hướng ngược với hình vẽ của bạn.
5. Kiểm tra kết quả bằng phương trình mômen lực đối với một điểm thứ hai, và kiểm tra đơn vị.

::: figure fig:statics-method-strip {fig=m1-10-statics-method-strip width=1}
Phương pháp trên tấm biển của @ex:sign-cable. (1) Thanh, tách khỏi bức tường và sợi cáp. (2) Mỗi lực tại điểm đặt của nó: hai trọng lượng, lực căng $F_T$ dọc theo sợi cáp và hai thành phần $H_x$, $H_y$ của lực do bản lề tác dụng. (3) Các trục, và bản lề là điểm để tính mômen lực, để $H_x$ và $H_y$ không có mặt trong phương trình. (4) Ba phương trình. (5) Phép kiểm tra bằng mômen lực đối với đầu xa của thanh.
:::

::: example ex:sign-cable (Lực căng trong sợi cáp giữ tấm biển)
Một thanh đồng chất dài $\ell = \qty{1.20}{m}$, khối lượng $m_r = \qty{3.0}{kg}$, nhô ra vuông góc với một bức tường, gắn vào tường bằng một bản lề. Một tấm biển khối lượng $m_s = \qty{8.0}{kg}$ treo ở đầu xa của thanh. Một sợi cáp nối từ đầu xa đến tường giữ cho thanh nằm ngang, hợp với thanh góc $40^\circ$, như @fig:sign-cable cho thấy. Tìm lực căng của sợi cáp và lực của bản lề tác dụng lên thanh.

*Ước lượng.* Một sợi cáp thẳng đứng ở đầu xa sẽ phải chịu khoảng một nửa trọng lượng của thanh và toàn bộ trọng lượng của tấm biển, khoảng $(1{,}5 + 8{,}0) \times \qty{10}{N} \approx \qty{95}{N}$. Sợi cáp thật kéo xiên, nên chỉ phần thẳng đứng của lực căng, $F_T\sin 40^\circ \approx 0{,}64\,F_T$, giữ được trọng lượng này. Vậy có thể chờ đợi $F_T \approx \qty{150}{N}$.

*Lời giải.* Chọn trục $x$ dọc theo thanh, hướng ra xa tường, và trục $y$ hướng lên. Bốn lực tác dụng lên thanh: trọng lượng $m_r g$ của thanh tại điểm giữa, lực kéo $m_s g$ của tấm biển tại đầu xa, lực căng $F_T$ dọc theo sợi cáp hướng về phía tường, và lực của bản lề. Lực của bản lề có các thành phần $H_x$ và $H_y$. Lấy mômen lực đối với bản lề. $H_x$ và $H_y$ không có cánh tay đòn đối với điểm đó. Lực căng tác dụng tại đầu xa, với phần thẳng đứng $F_T\sin 40^\circ$ và cánh tay đòn $\ell$, còn phần nằm ngang của nó hướng vào bản lề:
$$ F_T \ell\sin 40^\circ - m_r g\,\tfrac12 \ell - m_s g\,\ell = 0 , $$
nên
$$ F_T = \frac{(\tfrac12 m_r + m_s)\,g}{\sin 40^\circ} = \frac{\qty{9.5}{kg} \times \const{g}}{0.6428} = \qty{145}{N} . $$
Chiều dài $\ell$ bị triệt tiêu. Hai phương trình lực cho lực của bản lề:
$$ H_x = F_T\cos 40^\circ = \qty{111}{N} , \qquad H_y = (m_r + m_s)\,g - F_T\sin 40^\circ = \qty{107.9}{N} - \qty{93.2}{N} = \qty{14.7}{N} . $$
Bản lề đẩy thanh ra xa tường với lực $\qty{111}{N}$ và đẩy lên với lực $\qty{14.7}{N}$: một lực $\qty{112}{N}$ hướng lên, hợp với thanh một góc $7{,}5^\circ$.

*Kiểm tra.* Lấy mômen lực đối với đầu xa của thanh. Ở đó $F_T$ và lực kéo của tấm biển không có cánh tay đòn, còn $H_x$ tác dụng dọc theo thanh. Phần còn lại là $H_y \ell - m_r g\,\tfrac12 \ell = \qty{14.7}{N} \times \qty{1.20}{m} - \qty{3.0}{kg} \times \const{g} \times \qty{0.60}{m} \approx 0$, đúng như phải thế. Mỗi số hạng là một lực nhân với một chiều dài, tính bằng N m.
:::

::: figure fig:sign-cable {fig=m1-10-sign-cable width=1}
(a) Một tấm biển treo ở đầu một thanh gắn bản lề, được một sợi cáp hợp với thanh góc $40^\circ$ giữ cho nằm ngang. (b) Giản đồ lực của thanh: các trọng lượng $m_r g$ và $m_s g$, lực căng $F_T$, và các phần $H_x$ và $H_y$ của lực do bản lề tác dụng. Mỗi mũi tên bắt đầu tại điểm đặt của lực tương ứng.
:::

Bản lề trong @ex:sign-cable chỉ đỡ $\qty{14.7}{N}$ theo phương thẳng đứng, nhỏ hơn nhiều so với các trọng lượng. Phần lớn việc nâng đỡ là của sợi cáp, và đổi lại nó ép mạnh thanh vào tường. Góc giữa cáp và thanh càng nhỏ thì cáp phải kéo càng mạnh: ở $20^\circ$, lực căng là $\qty{272}{N}$. Vì thế cáp giữ tấm biển hay ban công thường được mắc thật dốc lên tường.

::: check chk:equilibrium
1. Một vật chịu ba lực, và ba lực này có tổng bằng không. Vật có nhất thiết ở trạng thái cân bằng không? Cho một ví dụ.
2. Trong @ex:sign-cable, vì sao mômen lực đối với bản lề không chứa $H_x$, $H_y$ hay phần nằm ngang của lực căng?
3. Một lực $\mathbf{F} = (0, 10)\ \mathrm{N}$ tác dụng tại điểm $(3, 4)\ \mathrm{m}$. Tìm mômen của lực đối với gốc tọa độ và đối với điểm $(3, 0)\ \mathrm{m}$.
4. Một cái dầm đồng chất trọng lượng $W$ đặt trên hai gối đỡ ở hai đầu. Không cần phương trình, mỗi gối đỡ cho một lực bằng bao nhiêu? Bạn đã dùng tính chất nào của dầm?
:::
