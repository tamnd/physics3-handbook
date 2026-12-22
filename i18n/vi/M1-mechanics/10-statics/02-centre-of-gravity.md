---
title: Trọng tâm
source: content/M1-mechanics/10-statics/02-centre-of-gravity.md
source_hash: "b399b3ff"
translator: agent:m1ch10
reviewed_by: ""
---

Trọng lực kéo mọi hạt của một vật, nên trọng lượng không phải là một lực mà là rất nhiều lực nhỏ. Mỗi lực nhỏ đó có mômen riêng. Trong @ex:sign-cable, ta đặt toàn bộ trọng lượng của thanh tại điểm giữa của nó. Mục này cho thấy vì sao làm như vậy là đúng, tìm điểm đó cho một vật bất kì, và chỉ ra cách tìm nó bằng một sợi dây hay bằng hai cái cân sức khỏe.

## Một điểm cho toàn bộ trọng lượng

Gần mặt đất, trường hấp dẫn $\mathbf{g}$ có cùng độ lớn và hướng tại mọi điểm của một vật có kích thước bình thường. Khi đó các mômen của tất cả các trọng lượng nhỏ cộng lại cho một kết quả đơn giản.

::: derivation der:weight-torque (Mômen của trọng lượng)
Cho các hạt của một vật có khối lượng $m_i$ tại các vị trí $\mathbf{r}_i$, trong một trường đều $\mathbf{g}$. Trọng lượng của hạt $i$ là $m_i\mathbf{g}$. Tổng mômen của các trọng lượng đối với gốc tọa độ là
$$ \boldsymbol{\tau}_g = \sum_i \mathbf{r}_i\times m_i\mathbf{g} = \Big(\sum_i m_i\mathbf{r}_i\Big)\times\mathbf{g} = M\mathbf{R}_\mathrm{cm}\times\mathbf{g} = \mathbf{R}_\mathrm{cm}\times M\mathbf{g} . $$
Bước thứ hai đưa $\mathbf{g}$ không đổi ra ngoài tổng. Bước thứ ba dùng định nghĩa của khối tâm, $M\mathbf{R}_\mathrm{cm} = \sum_i m_i\mathbf{r}_i$ (@def:centre-of-mass).
:::

Đây là mômen của một lực duy nhất $M\mathbf{g}$ đặt tại khối tâm. Ta có thể lấy điểm bất kì làm gốc tọa độ, nên điều này đúng đối với mọi điểm. Tổng các trọng lượng cũng là $\sum_i m_i\mathbf{g} = M\mathbf{g}$. Vậy xét về lực cũng như về mômen lực, vô số trọng lượng nhỏ tác dụng như một trọng lượng duy nhất đặt tại một điểm.

::: definition def:centre-of-gravity (Trọng tâm)
**Trọng tâm** của một vật là điểm mà toàn bộ trọng lượng $M\mathbf{g}$ của vật có thể đặt vào đó và cho cùng lực và cùng mômen lực như trọng lượng của mọi phần của vật, đối với mọi điểm. Trong một trường đều, trọng tâm là khối tâm.
:::

Mọi vật trong chương này, trừ ở phần cuối của mục này, đều ở trong một trường đều, nên hai điểm này là một. Ta vẫn giữ hai tên gọi vì có hai khái niệm khác nhau. Khối tâm thuộc về chính vật: nó chuyển động như @der:cm-motion cho biết, và vẫn có nghĩa cả trong không gian ở xa mọi hành tinh. Trọng tâm thuộc về vật nằm trong một trường: đó là nơi trọng lượng tác dụng.

## Tìm trọng tâm bằng dây dọi

Treo một vật phẳng, chẳng hạn một mảnh bìa cứng, vào một cái đinh ghim xuyên qua một điểm $A$ gần mép của nó, sao cho vật có thể quay tự do. Vật đung đưa, rồi dừng lại. Khi đứng yên, tổng mômen lực đối với đinh ghim bằng không. Có hai lực tác dụng: lực của đinh ghim, không có mômen đối với đinh ghim, và trọng lượng đặt tại trọng tâm. Vậy trọng lượng cũng phải không có mômen, và giá của nó phải đi qua đinh ghim. Trọng tâm nằm trên đường thẳng đứng đi qua $A$.

Treo một [dây dọi]{.idx}, tức một sợi chỉ buộc một vật nặng nhỏ, vào cùng đinh ghim đó, và vẽ đường của nó lên tấm bìa. Sau đó treo tấm bìa tại một điểm thứ hai $B$, và vẽ đường thứ hai. Trọng tâm nằm trên cả hai đường, nên nó là giao điểm của chúng, như @fig:plumb-line-cg cho thấy. Lần treo thứ ba cho một đường thứ ba đi qua cùng điểm đó, và đó là một phép kiểm tra.

::: figure fig:plumb-line-cg {fig=m1-10-plumb-line-cg width=1}
Một tấm bìa có hình dạng bất kì treo vào một đinh ghim, lần đầu qua điểm $A$, sau đó qua điểm $B$. Mỗi lần, một dây dọi đánh dấu đường thẳng đứng đi qua đinh ghim. Hai đường cắt nhau tại trọng tâm G. Hình dạng và điểm G là kết quả tính toán: G là trọng tâm hình học của đa giác, và trong mỗi hình nhỏ tấm bìa được xoay cho đến khi G nằm ngay dưới đinh ghim.
:::

Cách này dùng được cho mọi vật mà bạn có thể treo hay giữ thăng bằng. Hãy giữ thăng bằng một chiếc điện thoại trên cạnh của một cây bút chì, như trên @fig:phone-balance. Khi điện thoại đứng yên, lực tiếp xúc của bút chì và trọng lượng tác dụng dọc theo cùng một đường thẳng đứng, nên trọng tâm nằm ngay phía trên cạnh bút chì. Dịch cạnh bút chì đi vài milimét, trọng lượng có một cánh tay đòn $d$ và một mômen lực $Mgd$, và điện thoại nghiêng về phía trọng tâm của nó. Ở nhiều điện thoại, điểm thăng bằng cách điểm giữa của vỏ máy vài milimét, vì camera và pin không nằm ở giữa.

::: figure fig:phone-balance {fig=m1-10-phone-balance width=1}
(a) Một chiếc điện thoại nằm trên cạnh của một cây bút chì. Lực tiếp xúc $\mathbf{F}_N$ và trọng lượng $M\mathbf{g}$ tác dụng dọc theo cùng một đường thẳng đứng, nên mômen của chúng đối với cạnh bút chì bằng không. (b) Bút chì ở bên trái trọng tâm G một khoảng $d$. Bây giờ trọng lượng có cánh tay đòn $d$ đối với cạnh bút chì, và mômen lực $Mgd$ của nó làm điện thoại quay theo chiều kim đồng hồ, về phía G.
:::

## Tìm trọng tâm bằng hai cái cân

Không thể treo một người lên đinh ghim. Thay vào đó, hãy cho người ấy nằm trên một tấm ván đặt trên hai cái cân, như trên @fig:board-two-scales. Hai lực đỡ và các trọng lượng tác dụng lên tấm ván, và các mômen lực đối với một gối đỡ cho vị trí của trọng tâm.

::: example ex:person-cg (Trọng tâm của một người)
Một tấm ván đồng chất dài $\ell = \qty{2.00}{m}$, khối lượng $\qty{6.0}{kg}$, đặt trên hai cái cân sức khỏe, mỗi cái dưới một đầu ván. Mỗi cân chỉ $\qty{3.0}{kg}$. Một người $\qty{70.0}{kg}$, cao $\qty{1.75}{m}$, nằm trên tấm ván với lòng bàn chân ở ngay trên cái cân phía chân. Bây giờ cân phía đầu chỉ $\qty{37.3}{kg}$, và cân phía chân chỉ $\qty{38.7}{kg}$. Trọng tâm của người đó cách lòng bàn chân bao xa?

*Ước lượng.* Cân phía đầu chỉ ít hơn cân phía chân một chút. Vậy trọng tâm gần phía chân hơn điểm giữa tấm ván một chút: nhỏ hơn $\qty{1.00}{m}$ một chút.

*Lời giải.* Một cái cân sức khỏe chỉ lực tác dụng lên nó chia cho $g$, nên cân phía đầu đẩy lên với lực $F_1 = \qty{37.3}{kg} \times g$. Lấy mômen lực đối với cái cân phía chân, là điểm mà từ đó ta đo vị trí chưa biết $x$ của trọng tâm người:
$$ F_1 \ell - m_b g\,\tfrac12 \ell - m_p g\,x = 0 , $$
nên
$$ x = \frac{F_1/g - \tfrac12 m_b}{m_p}\,\ell = \frac{37.3 - 3.0}{70.0} \times \qty{2.00}{m} = \qty{0.98}{m} . $$
Tỉ số này là $0{,}98/1{,}75 = 0{,}56$, tức 56 phần trăm chiều cao của người, đo từ lòng bàn chân.

*Kiểm tra.* Hai số chỉ cộng lại bằng $\qty{76.0}{kg}$, tức khối lượng của tấm ván và người, đúng như phương trình lực đòi hỏi. Một giá trị gần 55 phần trăm là bình thường với một người lớn nằm thẳng, nên kết quả là hợp lí.
:::

::: figure fig:board-two-scales {fig=m1-10-board-two-scales width=1}
(a) Một người nằm trên một tấm ván đặt trên hai cái cân sức khỏe. (b) Giản đồ lực của tấm ván và người cùng nhau. Cái cân ở đầu phía đầu người đẩy lên với lực $F_1$, và cái cân ở đầu phía chân với lực $F_2$. Trọng lượng $m_b g$ của tấm ván đặt tại điểm giữa ván, và trọng lượng $m_p g$ của người đặt tại khoảng cách chưa biết $x$ tính từ lòng bàn chân.
:::

Trọng tâm dịch chuyển khi vật thay đổi hình dạng. Bạn giơ hai tay lên quá đầu, trọng tâm của bạn lên cao thêm vài xentimét. Một vận động viên nhảy cao uốn người qua xà có thể có trọng tâm nằm dưới xà, ở ngoài cơ thể, như Chương 5 đã cho thấy với khối tâm.

## Khi trường không đều

Với một vật cao, trường hấp dẫn ở đỉnh hơi yếu hơn ở chân, vì $g$ giảm theo $1/r^2$ với khoảng cách $r$ tính từ tâm Trái Đất. Khi đó các phần ở trên nhẹ hơn một chút, và trọng tâm nằm thấp hơn khối tâm một chút. Thấp hơn bao nhiêu?

Lấy một ngọn tháp đồng chất cao $H$ đặt trên mặt đất, và nghiêng nó đi một góc nhỏ $\theta$, như trên @fig:cg-tall-building. Coi trọng lượng của mọi lát là thẳng đứng và song song, và chỉ cho độ lớn của chúng thay đổi theo độ cao. Một lát mỏng ở độ cao $z$ có trọng lượng $\mathrm{d}F = (M/H)\,g(z)\,\mathrm{d}z$ và cánh tay đòn $z\sin\theta$ đối với chân tháp. Tổng mômen lực bằng mômen của toàn bộ trọng lượng $F = \int\mathrm{d}F$ đặt ở độ cao
$$ z_\text{cg} = \frac{\int_0^H z\,g(z)\,\mathrm{d}z}{\int_0^H g(z)\,\mathrm{d}z} . $$
Với $g(z) = g_0 R^2/(R + z)^2 \approx g_0(1 - 2z/R)$, trong đó $R$ là bán kính Trái Đất, các tích phân cho $z_\text{cg} \approx \tfrac12 H - H^2/(6R)$ đến bậc nhất theo $H/R$. Với một ngọn tháp đồng chất cao $\qty{830}{m}$, xấp xỉ chiều cao của tòa nhà cao nhất, trường ở đỉnh yếu hơn ở chân $0{,}026$ phần trăm, và $H^2/(6R) = (\qty{830}{m})^2/(6 \times \const{R_E_mean}) = \qty{1.8}{cm}$. Trọng tâm nằm thấp hơn khối tâm, ở độ cao $\qty{415}{m}$, một khoảng $\qty{1.8}{cm}$.

::: figure fig:cg-tall-building {fig=m1-10-cg-tall-building width=1}
Một ngọn tháp đồng chất trong trường hấp dẫn của Trái Đất, bị nghiêng, không theo tỉ lệ. Các mũi tên cho thấy trọng lượng của các lát bằng nhau, ngắn dần về phía đỉnh vì trường yếu dần. Khối tâm CM ở nửa chiều cao. Trọng tâm G, nơi toàn bộ trọng lượng tác dụng, thấp hơn một chút. Với một ngọn tháp $\qty{830}{m}$, khoảng cách này là $\qty{1.8}{cm}$; hình vẽ phóng to nó lên nhiều.
:::

Khoảng cách này nhỏ hơn bề rộng của một viên gạch, nên các kĩ sư bỏ qua nó. Nó có ý nghĩa với một vệ tinh dài trên quỹ đạo. Ở đó, sự chênh lệch nhỏ giữa trọng lượng ở hai đầu vệ tinh tạo ra một mômen lực, và mômen lực này làm vệ tinh quay cho đến khi trục dài của nó hướng về Trái Đất. Trong một [trường không đều]{.idx key="trọng tâm!trong trường không đều"}, trọng tâm còn phụ thuộc vào cách đặt vật, nên nó chỉ là một điểm hữu ích khi trường gần như đều.

::: check chk:centre-of-gravity
1. Trọng tâm của một chiếc vòng đồng chất ở đâu? Của một chữ L đồng chất làm từ hai thanh bằng nhau thì ở đâu?
2. Trong phương pháp dây dọi, vì sao tấm bìa phải quay tự do được quanh đinh ghim?
3. Trong @ex:person-cg, người đó đưa hai tay từ hai bên thân lên quá đầu. Số chỉ của cân nào tăng lên?
4. Khối tâm và trọng tâm của một vật trên Mặt Trăng: chúng có trùng nhau không? Giải thích.
:::
