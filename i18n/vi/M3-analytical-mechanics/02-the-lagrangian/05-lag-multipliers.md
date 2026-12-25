---
title: Lực liên kết từ nhân tử
source: content/M3-analytical-mechanics/02-the-lagrangian/05-lag-multipliers.md
source_hash: "44c36db4"
translator: agent:m1ch12
reviewed_by: ""
---

Một toa tàu lượn siêu tốc chạy qua đỉnh một ngọn đồi rồi lao xuống thung lũng. Trên đỉnh, hành khách thấy người nhẹ đi, còn dưới thung lũng họ bị ép xuống ghế. Người thiết kế cần biết phản lực của đường ray lên bánh xe ở mọi điểm của đường chạy. Nếu phản lực này đổi dấu trên một đỉnh, toa sẽ nhấc lên, và một bộ bánh thứ hai nằm dưới ray phải giữ nó lại. Phương trình Lagrange đã cố ý bỏ phản lực này đi. Liệu chúng có trả nó lại được không, mà không phải quay về các định luật Newton và vẽ từng lực một?

Được, với cái giá là thêm một tọa độ và thêm một ẩn. Mục này giữ lại tọa độ mà liên kết cố định, và đọc lực liên kết ra từ phương trình của tọa độ đó. Ẩn mới là một nhân tử Lagrange.

## Giữ lại tọa độ mà liên kết cố định

Xét hạt cườm trên một vòng cố định bán kính $R$ trong mặt phẳng thẳng đứng. @sec:lag-from-dalembert dùng một tọa độ $\theta$, vì sợi dây cố định khoảng cách $r$ từ hạt cườm đến tâm. Bây giờ ta giữ $r$ làm tọa độ thứ hai, và viết liên kết thành một phương trình, $f(r, \theta) = r - R = 0$. Sợi dây cho phép các dịch chuyển ảo có $\delta r = 0$ và $\delta\theta$ bất kì. Phản lực của nó chỉ sinh công ảo khi $r$ thay đổi, tức đúng sự thay đổi mà nó cấm.

Tổng quát, lấy $n + 1$ tọa độ $q_1, \ldots, q_{n+1}$ cho một hệ có $n$ bậc tự do, ràng buộc bởi một liên kết holonom $f(q, t) = 0$. Các tọa độ không còn độc lập, nên bước đi từ @eq:cns-dalembert-q đến các phương trình riêng rẽ không còn đúng. Lực liên kết phải được đưa trở lại.

::: derivation der:lag-multiplier (Lực liên kết từ một nhân tử)
Định luật II Newton cho hạt $i$ là $m_i\ddot{\mathbf{r}}_i = \mathbf{F}_i^{(\mathrm{a})} + \mathbf{F}_i^{(\mathrm{c})}$. Nhân vô hướng hai vế với $\partial\mathbf{r}_i/\partial q_j$, rồi cộng theo các hạt. Vế trái là số hạng quán tính của @eq:lag-inertia-q. Các bước của @der:lag-lagrange biến nó thành $\mathrm{d}/\mathrm{d}t\,(\partial K/\partial\dot q_j) - \partial K/\partial q_j$. Các bước đó chỉ dùng việc vị trí là hàm của các $q$ và $t$, chưa bao giờ dùng việc các $q$ độc lập. Ở vế phải, các lực hoạt động cho $Q_j = -\partial U/\partial q_j$, còn các lực liên kết cho lực suy rộng của riêng chúng:
$$ Q_j^{(\mathrm{c})} = \sum_{i=1}^{N} \mathbf{F}_i^{(\mathrm{c})}\cdot\frac{\partial\mathbf{r}_i}{\partial q_j} , \qquad \frac{\mathrm{d}}{\mathrm{d}t}\frac{\partial\mathcal{L}}{\partial\dot q_j} - \frac{\partial\mathcal{L}}{\partial q_j} = Q_j^{(\mathrm{c})} . $$
Liên kết là lí tưởng, nên @eq:cns-ideal cho $\sum_j Q_j^{(\mathrm{c})}\,\delta q_j = 0$ với mọi dịch chuyển ảo. Một dịch chuyển ảo giữ $f = 0$ tại một thời điểm cố định, nên nó thỏa mãn
$$ \sum_{j=1}^{n+1} \frac{\partial f}{\partial q_j}\,\delta q_j = 0 . $$
Coi các $Q_j^{(\mathrm{c})}$ và các $\partial f/\partial q_j$ là hai vectơ có $n + 1$ thành phần. Mọi $\delta q$ vuông góc với vectơ thứ hai cũng vuông góc với vectơ thứ nhất. Điều đó chỉ đúng khi hai vectơ song song. Vậy $Q_j^{(\mathrm{c})} = \lambda\,\partial f/\partial q_j$, với cùng một số $\lambda$ cho mọi $j$ tại mỗi thời điểm.
:::

Kết quả là các phương trình Lagrange có thêm một số hạng ở vế phải, đi cùng chính phương trình liên kết:

$$
\frac{\mathrm{d}}{\mathrm{d}t}\frac{\partial\mathcal{L}}{\partial\dot q_j} - \frac{\partial\mathcal{L}}{\partial q_j} = \lambda\,\frac{\partial f}{\partial q_j} , \qquad j = 1, \ldots, n + 1 , \qquad f(q, t) = 0 .
$$ {#eq:lag-multiplier}

Ẩn $\lambda(t)$ là **nhân tử Lagrange** của liên kết. Có $n + 2$ phương trình cho $n + 1$ tọa độ và $\lambda$. Lực suy rộng của liên kết lên tọa độ $q_j$ là $\lambda\,\partial f/\partial q_j$. Một hệ có nhiều liên kết $f_k = 0$ có một nhân tử cho mỗi liên kết, và vế phải trở thành $\sum_k \lambda_k\,\partial f_k/\partial q_j$.

Độ lớn của $\lambda$ phụ thuộc vào cách bạn viết $f$. Với $f = 2(r - R)$, nhân tử giảm một nửa, nhưng $\lambda\,\partial f/\partial r$, tức là lực, vẫn giữ nguyên. Cách chọn tiện nhất là một tọa độ trừ đi giá trị cố định của nó. Khi đó $\lambda$ chính là lực suy rộng của liên kết lên tọa độ đó.

## Phản lực của vòng

Với hạt cườm trên vòng, $\theta$ tính từ đáy, $\mathcal{L} = \tfrac12 m(\dot r^2 + r^2\dot\theta^2) + mgr\cos\theta$, với động năng của @ex:lag-polar. Liên kết $f = r - R$ có $\partial f/\partial r = 1$ và $\partial f/\partial\theta = 0$, nên @eq:lag-multiplier cho
$$ m\ddot r - mr\dot\theta^2 - mg\cos\theta = \lambda , \qquad \frac{\mathrm{d}}{\mathrm{d}t}\bigl(mr^2\dot\theta\bigr) + mgr\sin\theta = 0 . $$
Bây giờ đặt $r = R$. Phương trình thứ hai lại là phương trình con lắc. Phương trình thứ nhất không còn là phương trình chuyển động nữa: nó cho $\lambda = -mR\dot\theta^2 - mg\cos\theta$. Vì $\partial\mathbf{r}/\partial r$ là vectơ đơn vị hướng ra xa tâm, $\lambda$ là thành phần hướng ra ngoài của phản lực. Phản lực hướng vào tâm là $F_\mathrm{N} = -\lambda$.

::: example ex:lag-hoop-lambda (Phản lực lên hạt cườm thả từ đỉnh)
*Bài toán.* Một hạt cườm \qty{5.0}{g} bắt đầu đứng yên ở đỉnh một vòng nhẵn bán kính \qty{0.20}{m} rồi trượt xuống. Hãy tìm phản lực của dây ở đáy, ở ngang tâm và ở đỉnh. Phản lực bằng không ở đâu?

*Lời giải.* Nhân phương trình theo $\theta$, với $r = R$, với $\dot\theta$. Nó trở thành tốc độ biến thiên của $\tfrac12 mR^2\dot\theta^2 - mgR\cos\theta$, đại lượng này giữ giá trị $mgR$ từ lúc ở đỉnh. Vậy $R\dot\theta^2 = 2g(1 + \cos\theta)$, và
$$ F_\mathrm{N} = -\lambda = mR\dot\theta^2 + mg\cos\theta = mg\,(2 + 3\cos\theta) . $$
Trọng lượng là $mg = \qty{0.0491}{N}$. Ở đáy $F_\mathrm{N} = 5mg = \qty{0.245}{N}$, còn ở ngang tâm $2mg = \qty{0.098}{N}$, cả hai đều hướng vào tâm. Gần đỉnh $F_\mathrm{N} = -mg = \qty{-0.049}{N}$: dây đẩy hạt cườm ra ngoài và đỡ nó lên. Phản lực bằng không tại $\cos\theta = -2/3$, ở $131{,}8^\circ$ tính từ đáy, tức $48{,}2^\circ$ tính từ đỉnh.

*Kiểm tra.* Đây là kết quả của @ex:cns-hoop-two-ways, ở đó tìm bằng các định luật Newton. Điểm không ở $48{,}2^\circ$ tính từ đỉnh là nơi khối băng của @fig:cns-dome rời mái vòm.
:::

@fig:lag-multiplier vẽ phản lực quanh vòng. Nhân tử cho lực từ cùng hàm Lagrange với chuyển động, chỉ thêm một dòng đại số. Cách của Newton cần gia tốc hướng tâm trước, còn hàm Lagrange cung cấp nó dưới dạng $-\partial\mathcal{L}/\partial r$.

::: figure fig:lag-multiplier {fig=m3-02-multiplier interactive=lag-multiplier width=0.9}
Phản lực của dây lên hạt cườm thả từ đỉnh vòng, từ nhân tử của $f = r - R$. (a) Phản lực sau mỗi $30^\circ$, vẽ theo tỉ lệ: hướng vào tâm ở phần dưới, hướng ra ngoài gần đỉnh. (b) Phản lực hướng vào tâm theo đơn vị $mg$, theo góc tính từ đáy. Trên vòng cố định (đường liền) nó bằng $2 + 3\cos\theta$, và các chấm là kết quả từ các định luật Newton trong @ex:cns-hoop-two-ways. Trên vòng quay với tốc độ $\Omega_\mathrm{c}$ (nét đứt), phản lực trong mặt phẳng vòng tăng thêm $2\sin^2\theta$.
:::

Trong phiên bản chuyển động của @fig:lag-multiplier, một thanh trượt đặt tốc độ quay của vòng quanh đường kính thẳng đứng, và thanh trượt thứ hai di chuyển hạt cườm. Giữ $r$ trong hàm Lagrange @eq:lag-hoop, nhân tử cho phản lực trong mặt phẳng vòng là $mg(2 + 3\cos\theta) + 2mR\Omega^2\sin^2\theta$ (@exr:lag-turning-push). Vòng còn đẩy theo phương vuông góc với mặt phẳng của nó, và lực này cần một nhân tử riêng (@exr:lag-motor-torque).

## Hòn bi trên mái vòm

Một khối băng trượt khỏi mái vòm nhẵn ở $48{,}2^\circ$ tính từ đỉnh. Một hòn bi thì lăn, và một phần năng lượng của nó nằm ở chuyển động quay. Nó rời mái vòm sớm hơn hay muộn hơn khối băng? Trả lời bằng các định luật Newton cần lực ma sát ở chỗ tiếp xúc, mômen lực đối với tâm và phản lực. Với một nhân tử, chỉ cần một hàm Lagrange.

::: example ex:lag-dome (Hòn bi lăn khỏi mái vòm)
*Bài toán.* Một hòn bi bán kính $a$ lăn không trượt từ trạng thái nghỉ ở đỉnh một mái vòm cố định bán kính $R$ (@fig:lag-dome). Hãy tìm phản lực của mái vòm ở góc $\theta$ tính từ đỉnh, và góc mà hòn bi rời mái vòm.

*Lời giải.* Giữ khoảng cách $r$ từ tâm hòn bi đến tâm mái vòm, với $f = r - \rho$ và $\rho = R + a$. Khi bi lăn, tâm của nó chuyển động với tốc độ $\rho\dot\theta$ và bi quay với tốc độ góc $\rho\dot\theta/a$. Động năng quay của nó là $\tfrac12\bigl(\tfrac25 ma^2\bigr)(\rho\dot\theta/a)^2 = \tfrac15 m\rho^2\dot\theta^2$. Viết nó với $\rho$ cố định, để một thay đổi riêng của $r$ chỉ dời tâm bi. Khi đó lực ma sát ở chỗ tiếp xúc không sinh công trong thay đổi ấy, và chỉ phản lực của mái vòm đi vào $\lambda$:
$$ \mathcal{L} = \tfrac12 m\bigl(\dot r^2 + r^2\dot\theta^2\bigr) + \tfrac15 m\rho^2\dot\theta^2 - mgr\cos\theta . $$
Phương trình theo $r$ là $m\ddot r - mr\dot\theta^2 + mg\cos\theta = \lambda$. Tại $r = \rho$ nó cho phản lực hướng ra ngoài $\lambda = mg\cos\theta - m\rho\dot\theta^2$. Phương trình theo $\theta$ giữ $\tfrac{7}{10}m\rho^2\dot\theta^2 + mg\rho\cos\theta$ ở giá trị $mg\rho$ từ lúc ở đỉnh. Vậy $\rho\dot\theta^2 = \tfrac{10}{7}g(1 - \cos\theta)$, và
$$ \lambda = \frac{mg}{7}\,\bigl(17\cos\theta - 10\bigr) . $$
Mái vòm chỉ có thể đẩy, nên hòn bi rời nó khi $\lambda$ giảm đến không, tại $\cos\theta = 10/17$, tức $\theta = 54{,}0^\circ$.

*Kiểm tra.* Bỏ số hạng quay đi, ta được $\lambda = mg(3\cos\theta - 2)$: đó là khối băng, rời mái vòm tại $\cos\theta = 2/3$, tức $48{,}2^\circ$.
:::

::: figure fig:lag-dome {fig=m3-02-dome width=0.65}
Một khối băng và một hòn bi bắt đầu đứng yên ở đỉnh một mái vòm. Khối băng trượt và rời mái vòm ở $48{,}2^\circ$ tính từ đỉnh. Hòn bi lăn và rời muộn hơn, ở $54{,}0^\circ$, rồi bay ra chậm hơn. Cả hai đường bay được vẽ theo tỉ lệ, cho một hòn bi nhỏ so với mái vòm.
:::

Hòn bi bám lâu hơn vì nó chậm hơn. Ở mỗi góc, hai phần bảy động năng của nó là động năng quay, nên tâm của nó chuyển động chậm hơn khối băng. Vì thế chỉ cần một phần nhỏ hơn của trọng lực để bẻ cong đường đi của nó quanh mái vòm. @fig:lag-dome vẽ hai đường bay. Một hòn bi thật sẽ trượt một chút trước $54^\circ$, vì lực ma sát giữ cho nó lăn vẫn hữu hạn trong khi phản lực giảm về không (@chk:lag-multipliers).

## Lực căng của chiếc xích đu

Một con lắc treo bằng dây lại là bài toán cái vòng, với dây treo thay cho sợi dây thép. Giữ khoảng cách $r$ từ quả nặng đến điểm treo, với $f = r - l$. Phép tính của cái vòng cho $\lambda = -ml\dot\theta^2 - mg\cos\theta$, và dây kéo vào trong với lực căng $T = -\lambda$. Với quả nặng thả không vận tốc đầu ở góc $\theta_0$, năng lượng cho $l\dot\theta^2 = 2g(\cos\theta - \cos\theta_0)$, và

$$
T = mg\,\bigl(3\cos\theta - 2\cos\theta_0\bigr) .
$$ {#eq:lag-tension}

Một người \qty{60}{kg} trên chiếc xích đu dây dài \qty{5.0}{m}, thả ở $50^\circ$, kéo dây ở điểm thấp nhất với $T = mg(3 - 2\cos 50^\circ) = 1{,}71\,mg = \qty{1010}{N}$. Chiều dài dây bị triệt tiêu. Một sợi dây giữ được người đứng yên vẫn có thể đứt ở điểm thấp nhất của cú đu.

Dây chỉ có thể kéo, nên $T$ phải luôn dương. Từ $\theta_0 = 90^\circ$, lực căng là $3mg\cos\theta$, bằng không lúc bắt đầu. Một quả nặng được thả không vận tốc đầu cao hơn điểm treo sẽ không đu được, vì $T = mg\cos\theta_0$ âm ngay từ đầu. Dây chùng, và quả nặng rơi thẳng xuống cho đến khi dây căng lại. Thay vào đó, hãy đẩy quả nặng ở đáy để nó sẽ dừng ở một góc $\theta_0$ nào đó giữa $90^\circ$ và $180^\circ$. @eq:lag-tension vẫn đúng, với $\theta_0$ là góc mà ở đó tốc độ sẽ bằng không. Lực căng về không trước, tại $\cos\theta = \tfrac23\cos\theta_0$, khi quả nặng vẫn đang chuyển động. Ở đó dây chùng, và quả nặng rời đường tròn, bay vào bên trong nó. Dấu của nhân tử cho bạn biết khi nào liên kết thôi có hiệu lực.

::: check chk:lag-multipliers
1. Viết liên kết của vòng dưới dạng $f = r^2 - R^2$. Giá trị mới của $\lambda$ là gì, và phản lực có như cũ không?
2. Một quả nặng \qty{0.50}{kg} đu trên sợi dây \qty{1.0}{m}, thả ở $30^\circ$. Hãy tìm lực căng ở điểm thấp nhất và ở điểm quay lui.
3. Trong @ex:lag-dome hòn bi cần lực ma sát $\tfrac27 mg\sin\theta$ để tiếp tục lăn. Vì sao nó phải trượt trước khi tới $54{,}0^\circ$?
4. Một hạt cườm trượt trên vòng có $\lambda = 0$ tại một thời điểm. Sợi dây làm gì tại thời điểm đó?
:::
