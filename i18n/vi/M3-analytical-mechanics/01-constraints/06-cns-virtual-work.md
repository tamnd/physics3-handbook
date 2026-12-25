---
title: Nguyên lí công ảo
source: content/M3-analytical-mechanics/01-constraints/06-cns-virtual-work.md
source_hash: "934830e2"
translator: agent:m1ch12
reviewed_by: ""
---

Một palăng bốn nhánh dây cho phép bạn giữ một chai nước chỉ bằng một phần tư trọng lượng của nó. Các định luật Newton giải thích được điều đó, nhưng chỉ sau khi bạn vẽ từng ròng rọc và lực căng trong từng nhánh dây. Liệu câu trả lời có thể đến từ bàn tay và cái chai, mà không có nhánh dây nào trong phép tính không? Với một vật đứng yên thì có thể, và @eq:cns-ideal là lí do.

## Cân bằng mà không cần các phản lực liên kết

Giả sử mọi hạt của một hệ đều đứng yên và vẫn đứng yên. Khi đó $\ddot{\mathbf{r}}_i = 0$, và định luật II Newton cho $\mathbf{F}_i^{(\mathrm{a})} + \mathbf{F}_i^{(\mathrm{c})} = 0$ với mỗi hạt. Hãy lấy tích vô hướng với một dịch chuyển ảo $\delta\mathbf{r}_i$ và cộng theo các hạt. Lực của các liên kết lí tưởng biến mất theo @eq:cns-ideal, và phần còn lại là **nguyên lí công ảo**:

$$
\delta W = \sum_{i=1}^{N} \mathbf{F}_i^{(\mathrm{a})}\cdot\delta\mathbf{r}_i = 0 \quad \text{với mọi dịch chuyển ảo.}
$$ {#eq:cns-virtual-work}

Điều ngược lại cũng đúng với các liên kết lí tưởng: nếu công ảo của các lực hoạt động bằng không với mọi dịch chuyển ảo, thì một hệ bắt đầu từ trạng thái nghỉ sẽ vẫn đứng yên. Vì vậy @eq:cns-virtual-work là điều kiện cân bằng. Nó chỉ chứa các lực hoạt động, những lực mà bạn biết trước. Lực đẩy của các dây, các thanh và các sợi dây không bao giờ xuất hiện.

::: example ex:cns-pulley-block (Một palăng bốn nhánh dây)
*Bài toán.* Một chai khối lượng $m = \qty{1.5}{kg}$ treo vào khối ròng rọc dưới của một palăng. Bốn nhánh của một sợi dây giữ khối dưới, và sợi dây rời khối trên đi đến tay bạn (@fig:cns-lever-block, bên phải). Các ròng rọc nhẹ và nhẵn. Hãy tìm lực kéo $F$ giữ cái chai đứng yên, và số chỉ của một cân hành lí mắc vào sợi dây.

*Lời giải bằng các định luật Newton.* Sợi dây nhẹ và vắt qua các ròng rọc nhẵn, nên lực căng của nó như nhau ở mọi chỗ, bằng lực kéo $F$ của bạn. Khối dưới và cái chai chịu bốn nhánh dây kéo lên và trọng lực kéo xuống. Khi đứng yên, $4F = mg$, nên $F = mg/4 = \qty{3.68}{N}$. Khối trên chịu năm nhánh dây kéo xuống: bốn nhánh đến khối dưới và một nhánh đến tay bạn. Vì vậy móc của nó chịu $5F = \qty{18.4}{N}$.

*Lời giải bằng công ảo.* Hãy dời tay bạn xuống một đoạn $\delta s$. Mỗi nhánh trong bốn nhánh dây ngắn đi $\delta s/4$, nên cái chai đi lên $\delta s/4$. Lực kéo của bạn sinh công ảo $F\,\delta s$, và trọng lực sinh công $-mg\,\delta s/4$. @eq:cns-virtual-work cho
$$ F\,\delta s - mg\,\frac{\delta s}{4} = 0 , \qquad F = \frac{mg}{4} = \qty{3.68}{N} . $$
Lực căng trong từng nhánh dây và lực đẩy của từng trục không bao giờ xuất hiện.

*Kiểm tra.* Một cân hành lí đọc một lực dưới dạng một khối lượng, nên nó chỉ $F/g = m/4 = \qty{0.375}{kg}$. Tay bạn đi xa gấp bốn lần cái chai, và công bạn sinh ra bằng công thực hiện lên cái chai, như M1 đã thấy cho mọi máy không có ma sát.
:::

Phương pháp công ảo cho lực kéo trong một dòng, nhưng không cho tải trên móc trên, $5F$. Tải trên móc là một phản lực liên kết, và phương pháp này vứt bỏ những lực như thế. Để tìm một lực như vậy, hãy giải phóng liên kết mang nó và coi lực của nó là lực hoạt động. Chương 2 làm điều này một cách tổng quát, bằng các nhân tử Lagrange.

## Đòn bẩy

Một đòn bẩy là một thanh cứng trên một điểm tựa cố định. Hãy ấn xuống bằng lực $F_1$ tại khoảng cách $d_1$ tính từ điểm tựa, và để vật nặng ấn xuống bằng lực $F_2$ tại khoảng cách $d_2$ ở phía bên kia. Thanh có một bậc tự do, góc $\theta$ mà nó quay được. Một phép quay ảo $\delta\theta$ dời đầu của bạn xuống một đoạn $d_1\,\delta\theta$ và vật nặng lên một đoạn $d_2\,\delta\theta$. Điểm tựa không chuyển động, nên lực của nó không sinh công ảo. @eq:cns-virtual-work cho

$$ F_1 d_1\,\delta\theta - F_2 d_2\,\delta\theta = 0 , $$

đó là định luật đòn bẩy, @eq:lever-law. Trong M1, nó suy ra từ các mômen lực đối với điểm tựa; ở đây nó suy ra từ một phép quay ảo.

::: figure fig:cns-lever-block {fig=m3-01-lever-block interactive=cns-virtual width=1}
Cân bằng bằng công ảo. Bên trái: một đòn bẩy quay một góc nhỏ $\delta\theta$; đầu của bạn đi xuống $d_1\,\delta\theta$ và vật nặng đi lên $d_2\,\delta\theta$. Bên phải: một palăng bốn nhánh dây; tay bạn đi xuống $\delta s$ và cái chai đi lên $\delta s/4$. Các mũi tên nét chấm là các dịch chuyển ảo. Lực của điểm tựa, của các trục và của cái móc không sinh công ảo.
:::

Trong phiên bản chuyển động của @fig:cns-lever-block, các thanh trượt đặt số nhánh dây, lực kéo của bạn và dịch chuyển ảo của tay bạn. Ba cột cho thấy công ảo của lực kéo, công ảo của trọng lực và tổng của chúng. Tổng bằng không với mọi dịch chuyển chỉ khi lực kéo bằng $mg/n$.

## Lực suy rộng

Hãy viết các dịch chuyển ảo theo các tọa độ suy rộng bằng @eq:cns-virtual-displacement. Công ảo trở thành

$$
\delta W = \sum_{j=1}^{n} Q_j\,\delta q_j , \qquad Q_j = \sum_{i=1}^{N} \mathbf{F}_i^{(\mathrm{a})}\cdot\frac{\partial\mathbf{r}_i}{\partial q_j} .
$$ {#eq:cns-generalized-force}

Số $Q_j$ là **lực suy rộng** của tọa độ $q_j$. Nó là công ảo trên một đơn vị thay đổi của $q_j$ khi các tọa độ khác giữ cố định. Đơn vị của nó phụ thuộc vào đơn vị của $q_j$. Với một độ dài, nó là một lực tính bằng niutơn, và với một góc, nó là một mômen lực tính bằng niutơn mét.

Với các liên kết holonom, các tọa độ độc lập với nhau, nên mỗi $\delta q_j$ có thể được chọn riêng. Khi đó $\delta W = 0$ với tất cả chúng chỉ đúng khi mọi $Q_j$ đều bằng không. Một hệ có $n$ bậc tự do cân bằng khi $n$ lực suy rộng của nó bằng không, và đó là $n$ phương trình cho $n$ ẩn.

Khi các lực hoạt động suy ra từ một thế năng $U(q_1, \ldots, q_n)$, công ảo là $-\delta U$, nên

$$ Q_j = -\frac{\partial U}{\partial q_j} . $$

Với hạt cườm trên vòng dây, với $\theta$ tính từ điểm thấp nhất, $U = -mgR\cos\theta$ và $Q_\theta = -mgR\sin\theta$. Đây là mômen của trọng lực đối với tâm vòng dây. Nó bằng không tại điểm thấp nhất và tại điểm cao nhất, hai chỗ mà hạt cườm có thể nằm yên.

## Một cơ cấu mà cách của Newton làm cho dài dòng

Công ảo tiết kiệm nhiều công sức nhất với một máy có nhiều bộ phận. Một bàn nâng cắt kéo có các tầng, mỗi tầng gồm hai thanh bắt chéo như chữ X và nối chốt ở giữa (@fig:cns-scissor). Các đầu thanh của một tầng được nối chốt với các đầu thanh của tầng kế tiếp. Tầng thấp nhất có một chân trên một chốt cố định và chân kia trên một con lăn, và một xi lanh đẩy con lăn về phía chốt. Mặt bàn trên cùng mang vật nặng.

::: example ex:cns-scissor-lift (Bàn nâng cắt kéo)
*Bài toán.* Một bàn nâng cắt kéo có $N = 3$ tầng gồm các thanh dài $L = \qty{1.0}{m}$. Mặt bàn của nó mang một vật nặng có trọng lượng $mg$ bằng \qty{2.0}{kN}. Các thanh, mặt bàn và xi lanh đều nhẹ, còn các chốt và con lăn đều nhẵn. Mỗi thanh hợp với mặt đất góc $\alpha$. Hãy tìm lực đẩy ngang $F$ của xi lanh giữ được vật nặng tại $\alpha = 15^\circ$ và tại $\alpha = 45^\circ$.

*Lời giải bằng công ảo.* Bàn nâng có một bậc tự do, $\alpha$. Độ cao của mặt bàn là $h = NL\sin\alpha$, và khoảng cách giữa hai chân là $w = L\cos\alpha$. Một thay đổi ảo $\delta\alpha$ cho
$$ \delta h = NL\cos\alpha\,\delta\alpha , \qquad \delta w = -L\sin\alpha\,\delta\alpha . $$
Xi lanh đẩy con lăn về phía chốt, nên công ảo của nó là $-F\,\delta w$. Vật nặng sinh công $-mg\,\delta h$. Khi đó
$$ \delta W = (FL\sin\alpha - NmgL\cos\alpha)\,\delta\alpha = 0 , \qquad F = \frac{Nmg}{\tan\alpha} . $$
Tại $15^\circ$, mặt bàn ở độ cao $3\,(\qty{1.0}{m})\sin 15^\circ = \qty{0.776}{m}$, và lực đẩy là $3\,(\qty{2.0}{kN})/\tan 15^\circ = \qty{22.4}{kN}$. Tại $45^\circ$, độ cao là \qty{2.12}{m} và lực đẩy là \qty{6.00}{kN}.

*Lời giải bằng các định luật Newton, nét chính.* Bàn nâng có bảy vật: sáu thanh và mặt bàn. Mỗi vật trong một mặt phẳng cho ba phương trình, hai cho các lực và một cho các mômen lực, nên có 21 phương trình. Các ẩn là các lực tại các khớp, cùng với $F$. Có hai ẩn tại mỗi chốt trong ba chốt giữa và hai ẩn tại mỗi khớp trong bốn khớp nối các tầng. Đỉnh có ba ẩn (một chốt và một con trượt), và chân cũng vậy (một chốt và một con lăn). Như vậy có 21 ẩn. 21 phương trình đúng là cho $F = Nmg/\tan\alpha$, sau khi đã tìm ra và vứt bỏ 20 phản lực liên kết.

*Kiểm tra.* Xi lanh dời con lăn một đoạn $|\delta w|$ trong khi vật nặng đi lên $\delta h = N\,|\delta w|/\tan\alpha$. Ở các góc nhỏ, vật nặng đi lên nhiều hơn hẳn so với xi lanh dịch chuyển, nên lực đẩy phải lớn hơn hẳn vật nặng, gấp 11 lần tại $15^\circ$.
:::

::: figure fig:cns-scissor {fig=m3-01-scissor width=0.6}
Một bàn nâng cắt kéo ba tầng, với các thanh hợp với mặt đất góc $\alpha$. Xi lanh đẩy con lăn về phía chốt cố định bằng lực $F$, và mặt bàn mang vật nặng $mg$. Một thay đổi ảo $\delta\alpha$ dời con lăn một đoạn $\delta w$ và mặt bàn một đoạn $\delta h$.
:::

Lực suy rộng của bàn nâng là $Q_\alpha = FL\sin\alpha - NmgL\cos\alpha$, và điều kiện cân bằng là $Q_\alpha = 0$. Một phương trình thay cho 21 phương trình, vì bàn nâng có một bậc tự do và 20 phản lực liên kết. Cách của Newton cũng tìm ra 20 lực đó, và một kĩ sư chọn kích thước các chốt cần đến chúng. Nguyên lí công ảo là con đường nhanh đến điều kiện cân bằng, không phải con đường đến tải trên các bộ phận.
