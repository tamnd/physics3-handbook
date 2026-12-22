---
title: Lực quán tính li tâm trên Trái Đất
source: content/M1-mechanics/13-accelerated-frames/05-centrifugal-force.md
source_hash: "9d7b1708"
translator: agent:m1ch13
reviewed_by: ""
---

Khuấy một tách trà, và mặt trà lõm xuống ở giữa, dâng lên ở thành tách. Điều tương tự xảy ra với biển trên Trái Đất đang quay: mặt biển ở xích đạo cao hơn. Mặt đất là một hệ quy chiếu quay, quay cùng Trái Đất với $\Omega = \qty{7.292e-5}{rad/s}$. Tốc độ quay chỉ thay đổi vài phần $10^8$ từ ngày này sang ngày khác, nên lực Euler của Mục 13.4 không đáng kể. Một vật đứng yên trên mặt đất có $\mathbf{v}' = \mathbf{0}$, nên lực Coriolis tác dụng lên nó cũng bằng không. Chỉ còn lại lực quán tính li tâm, và mục này tìm xem lực đó làm gì. Nó làm thay đổi độ lớn và hướng của gia tốc rơi tự do mà ta đo được, nó làm Trái Đất có hình dẹt, và nó tạo hình cho mặt nước trong một cái xô đang quay.

## Trọng lực trong hệ quy chiếu của Trái Đất {#sec:effective-gravity}

Coi Trái Đất là một quả cầu bán kính $R$, và gọi $\mathbf{g}_0$ là lực hút hấp dẫn của nó trên một đơn vị khối lượng ở bề mặt, hướng về tâm. Một điểm ở vĩ độ $\lambda$ cách trục một khoảng $\rho = R\cos\lambda$. Theo Mục 13.4, một vật đứng yên ở đó chịu lực quán tính li tâm $m\Omega^2\rho$, hướng thẳng ra xa trục. Trong hệ quy chiếu mặt đất, vật rơi tự do với gia tốc

$$ \mathbf{g} = \mathbf{g}_0 - \boldsymbol{\Omega} \times (\boldsymbol{\Omega} \times \mathbf{r}). $$ {#eq:effective-gravity}

Vectơ $\mathbf{g}$ này là gia tốc rơi tự do mà ta đo được trên mặt đất. Dây dọi treo dọc theo nó, cân chỉ $m g$, và mặt nước yên lặng vuông góc với nó. Không thí nghiệm nào với một vật đứng yên trên mặt đất đo riêng được hai phần của $\mathbf{g}$, vì cả hai đều tỉ lệ với khối lượng (Mục 13.2). Trong sách này, $g$ luôn là tổng đó.

@fig:effective-g-earth vẽ hai phần ở vĩ độ $45^\circ$. Phần li tâm có độ lớn $\Omega^2 R\cos\lambda$. Thành phần của nó theo phương thẳng đứng, $\Omega^2 R\cos^2\lambda$, làm $g$ nhỏ đi. Thành phần của nó dọc theo mặt đất, $\Omega^2 R\cos\lambda\sin\lambda$, hướng về phía xích đạo và làm $\mathbf{g}$ nghiêng đi. Độ nghiêng nhỏ, nên góc $\delta$ giữa dây dọi và đường nối tới tâm Trái Đất bằng tỉ số của thành phần dọc theo mặt đất và $g_0$:

$$ \delta = \frac{\Omega^2 R}{2 g_0}\sin 2\lambda. $$ {#eq:plumb-deviation}

::: figure fig:effective-g-earth {fig=m1-13-effective-g-earth width=0.6}
Lực hút hấp dẫn $\mathbf{g}_0$ hướng về tâm Trái Đất và gia tốc li tâm $\Omega^2\rho$ hướng ra xa trục, ở vĩ độ $45^\circ$. Tổng $\mathbf{g}$ của chúng là gia tốc rơi tự do trong hệ quy chiếu mặt đất, và dây dọi treo dọc theo nó. Mũi tên li tâm được vẽ dài gấp 50 lần, nên góc $\delta$ giữa $\mathbf{g}$ và đường nối tới tâm lớn gấp khoảng 55 lần.
:::

Ở xích đạo, gia tốc li tâm lớn nhất:

$$ \Omega^2 R = \qty{0.0339}{m/s^2}, $$

bằng 1/289 của $g$. Ở đó nó hướng thẳng lên trên, nên nó không làm $\mathbf{g}$ nghiêng. Ở hai cực nó bằng không. Độ nghiêng lớn nhất ở $45^\circ$, giữa hai nơi đó.

::: example ex:plumb-line-45 (Dây dọi ở vĩ độ 45 độ)
Một dây dọi treo ở vĩ độ $\lambda = 45^\circ$. Coi Trái Đất tròn, bán kính $R = \const{R_E}$, với lực hút $g_0 = \const{g}$ và $\Omega = \qty{7.292e-5}{rad/s}$. Tìm góc giữa dây dọi và đường nối tới tâm Trái Đất. Đường kéo dài của dây dọi đi qua cách tâm bao xa?

*Lời giải.* Ở $45^\circ$, $\sin 2\lambda = 1$, nên @eq:plumb-deviation cho

$$ \delta = \frac{\Omega^2 R}{2 g_0} = \qty{1.73e-3}{rad} = \qty{0.099}{°}. $$

Dây dọi bắt đầu ở bề mặt, cách tâm một khoảng $R$, nên đường kéo dài của nó đi qua tâm ở khoảng cách

$$ d = R\,\delta = \qty{11.0}{km}. $$

Quả dọi treo lệch một chút về phía xích đạo, nên ở nửa bắc của Trái Đất, đường kéo dài đi qua phía nam của tâm.

*Kiểm tra.* Góc này là tỉ số giữa thành phần nằm ngang $\qty{0.0170}{m/s^2}$ và $g_0$. Khoảng cách 11 km bằng 1,7 phần nghìn của bán kính, cùng tỉ số với $\delta$ tính bằng radian.
:::

@fig:plumb-deviation-vs-latitude (a) vẽ @eq:plumb-deviation từ xích đạo đến cực. Hình (b) so sánh $g$ của mô hình tròn với một mô hình của Trái Đất thật được khớp với các phép đo. Trong mô hình tròn, $g = g_0 - \Omega^2 R\cos^2\lambda$ tăng từ $\qty{9.776}{m/s^2}$ ở xích đạo lên $g_0 = \const{g}$ ở cực. Mô hình thứ hai là trọng lực chuẩn của Trái Đất quy chiếu GRS 80. Nó không phải là một phép đo, nhưng nó khớp sát với các phép đo $g$ ở mực nước biển. Nó tăng từ $\qty{9.7803}{m/s^2}$ ở xích đạo lên $\qty{9.8322}{m/s^2}$ ở hai cực [@moritz2000]. Hiệu số, $\qty{0.0519}{m/s^2}$, lớn hơn $\qty{0.0339}{m/s^2}$ do sự quay. Phần còn lại, $\qty{0.0180}{m/s^2}$, là do hình dạng của Trái Đất. Trái Đất không tròn: một điểm ở cực gần tâm hơn một điểm trên xích đạo 21,4 km. Chính lực quán tính li tâm cũng tạo ra hình dạng này.

::: figure fig:plumb-deviation-vs-latitude {fig=m1-13-plumb-deviation-vs-latitude width=1.0}
(a) Góc $\delta$ giữa dây dọi và đường nối tới tâm, theo @eq:plumb-deviation, theo vĩ độ. Nó bằng không ở xích đạo và ở cực, và lớn nhất, $0{,}099^\circ$, ở $45^\circ$. (b) Gia tốc rơi tự do $g$ ở mực nước biển theo vĩ độ. Đường nét đứt là mô hình tròn với $g_0 = \const{g}$. Đường liền là trọng lực chuẩn của Trái Đất quy chiếu GRS 80, một mô hình được khớp với các phép đo [@moritz2000]. Mô hình tròn có đúng dạng của đường cong và 65 phần trăm mức tăng của nó; hình dẹt của Trái Đất cho phần còn lại.
:::

## Hình dẹt của Trái Đất {#sec:flattening}

Trong hệ quy chiếu mặt đất, nước biển là một chất lỏng đứng yên. Vì vậy mặt của nó phải vuông góc với $\mathbf{g}$ tại mỗi điểm, nếu không nước sẽ chảy dọc theo mặt đó. Một mặt vuông góc với $\mathbf{g}$ là một mặt có thế năng không đổi. Lực quán tính li tâm cũng có thế năng. Với một vật khối lượng $m$, thế năng đó là

$$ U_\text{cf} = -\tfrac12 m\Omega^2\rho^2, $$ {#eq:centrifugal-potential}

vì $-\mathrm{d}U_\text{cf}/\mathrm{d}\rho = m\Omega^2\rho$, lực quán tính li tâm hướng ra xa trục. Thế năng này thấp nhất ở xa trục, tại xích đạo. Vì thế nước biển ở xích đạo dâng cao hơn, xa tâm hơn, cho đến khi thế năng hấp dẫn của phần nhô thêm cân bằng với thế năng li tâm thấp hơn.

Huygens đưa ra ước lượng đầu tiên vào năm 1690. Đặt toàn bộ khối lượng của Trái Đất ở tâm, và so sánh một điểm trên mặt biển ở cực với một điểm trên mặt biển ở xích đạo. Ở cực, $\rho = 0$. Ở xích đạo, mặt biển cao hơn khoảng cách từ cực đến tâm một độ cao $h$. Thế năng hấp dẫn trên một đơn vị khối lượng của nó lớn hơn khoảng $g h$, và thế năng li tâm của nó thấp hơn $\tfrac12\Omega^2R^2$. Cả hai điểm nằm trên cùng một mặt có thế năng không đổi, nên

$$ h = \frac{\Omega^2 R^2}{2g} = \qty{11.0}{km}. $$

Trong mô hình này, bán kính ở xích đạo dài hơn bán kính ở cực 11,0 km: 1 phần 578. Newton không đặt toàn bộ khối lượng ở tâm. Ông lấy một Trái Đất bằng chất lỏng có cùng mật độ ở mọi nơi, và chính hình dẹt của nó làm tăng thêm hiệu ứng. Ông tìm được 1 phần 230. Giá trị đo được nằm giữa hai số đó: bán kính xích đạo dài hơn bán kính cực 21,4 km, tức 1 phần 298 [@moritz2000]. @fig:flattening-models so sánh ba giá trị. Trái Đất thật đặc hơn ở gần tâm so với gần bề mặt, nên nó nằm giữa Trái Đất của Huygens với toàn bộ khối lượng ở tâm và Trái Đất của Newton có mật độ như nhau ở mọi nơi.

::: figure fig:flattening-models {fig=m1-13-flattening-models width=0.6}
Hiệu giữa bán kính xích đạo và bán kính cực của Trái Đất. Mô hình của Huygens đặt toàn bộ khối lượng ở tâm và cho 11,0 km. Mô hình của Newton, một chất lỏng có mật độ đều, cho 27,6 km. Giá trị đo được là 21,4 km [@moritz2000].
:::

Hình dẹt và độ nghiêng của dây dọi là cùng một hiệu ứng. Dây dọi vuông góc với mặt biển, và mặt biển vuông góc với $\mathbf{g}$. Vì vậy trên Trái Đất thật, dây dọi vuông góc với mặt biển, và độ nghiêng của dây dọi là góc giữa mặt đó và một mặt cầu. Trên Trái Đất thật, góc này bằng $0{,}19^\circ$ ở $45^\circ$. Nó lớn gấp khoảng hai lần $0{,}099^\circ$ của @eq:plumb-deviation, vì hình dẹt cũng làm lực hút hấp dẫn nghiêng đi.

## Nước trong một cái xô đang quay {#sec:bucket}

Đặt một [xô nước]{.idx key="xô nước quay"} lên một bàn xoay và quay nó đều với tốc độ $\Omega$ quanh trục của nó. Sau một phút, nước quay cùng cái xô, và mặt nước trở thành một cái lòng chảo. Trong hệ quy chiếu của cái xô, nước đứng yên. @fig:bucket-paraboloid vẽ các lực tác dụng lên một phần nhỏ của nước ở mặt. Phần nước đó cách trục một khoảng $\rho$. Các lực là trọng lượng $m g$ hướng xuống, lực quán tính li tâm $m\Omega^2\rho$ hướng ra ngoài, và lực đẩy của phần nước xung quanh. Lực đẩy của một chất lỏng đứng yên vuông góc với mặt của nó. Vì thế mặt nước vuông góc với tổng của trọng lượng và lực quán tính li tâm, và độ dốc của nó là

$$ \frac{\mathrm{d}z}{\mathrm{d}\rho} = \frac{\Omega^2\rho}{g}. $$

Ở đây $z$ là độ cao của mặt nước so với điểm thấp nhất của nó, trên trục. Lấy tích phân từ trục:

$$ z = \frac{\Omega^2\rho^2}{2g}. $$ {#eq:paraboloid}

Mặt nước là một mặt paraboloid. Thế năng cho cùng kết quả trong một bước: trên mặt nước, $g z - \tfrac12\Omega^2\rho^2$ không đổi. Hình dạng không phụ thuộc vào chất lỏng hay độ sâu.

::: figure fig:bucket-paraboloid {fig=m1-13-bucket-paraboloid width=0.6}
Một xô nước quay với tốc độ $\Omega$ quanh trục của nó. Trong hệ quy chiếu của cái xô, một phần nhỏ của nước ở mặt chịu trọng lượng $m g$ và lực quán tính li tâm $m\Omega^2\rho$. Mặt nước vuông góc với tổng của chúng, nên nó là mặt paraboloid $z = \Omega^2\rho^2/2g$. Đường chấm chấm là mực nước khi đứng yên.
:::

::: example ex:bucket (Một cái xô quay mỗi giây một vòng)
Một cái xô tròn bán kính $\rho = \qty{0.15}{m}$ quay mỗi giây một vòng, $\Omega = \qty{6.283}{rad/s}$. Ở thành xô, nước dâng cao hơn ở tâm bao nhiêu? Lấy $g = \const{g}$.

*Lời giải.* Theo @eq:paraboloid tại thành xô,

$$ z = \frac{\Omega^2\rho^2}{2g} = \qty{4.53}{cm}. $$

*Kiểm tra.* Thể tích của nước không đổi. Độ cao trung bình của một mặt paraboloid trên một đáy tròn bằng một nửa độ cao của nó ở mép. Vì thế nước ở tâm hạ xuống 2,3 cm dưới mực khi đứng yên, và nước ở thành xô dâng lên 2,3 cm. Độ dâng tăng theo bình phương của tốc độ quay: ở hai vòng mỗi giây, nó lớn gấp bốn lần.
:::

Một mặt paraboloid là hình dạng của một gương tốt. Nó hội tụ mọi tia sáng song song với trục của nó tại một điểm, tiêu điểm. Một mặt paraboloid $z = \rho^2/(4\ell)$ có tiêu điểm ở độ cao $\ell$ phía trên điểm thấp nhất của nó, nên theo @eq:paraboloid một chất lỏng quay tạo thành một gương có tiêu cự

$$ \ell = \frac{g}{2\Omega^2}. $$

Các nhà thiên văn dùng điều này. Một đĩa thủy ngân quay một vòng trong 8,5 s có $\Omega = \qty{0.739}{rad/s}$ và tiêu cự $\qty{8.98}{m}$. Kính thiên văn Large Zenith Telescope ở Canada có một gương như vậy, rộng 6 m, với tiêu cự 9,0 m. Gương chỉ có thể nhìn thẳng lên trên, dọc theo $\mathbf{g}$, và nó không thể dõi theo một ngôi sao. Nó nhìn dải bầu trời mà sự quay của Trái Đất đưa qua phía trên nó. @fig:liquid-mirror vẽ gương này và tiêu cự của nó.

::: figure fig:liquid-mirror {fig=m1-13-liquid-mirror width=1.0 alt="Bên trái: một đĩa thủy ngân rộng 6 mét, cắt qua trục của nó và vẽ đúng tỉ lệ. Mặt của nó là một cái bát nông. Các tia sáng thẳng đứng đi xuống, phản xạ trên mặt thủy ngân và đều gặp nhau tại tiêu điểm F, cao 8,98 mét phía trên tâm. Bên phải: tiêu cự theo thời gian của một vòng quay, một đường cong tăng theo bình phương của thời gian, từ 0 đến khoảng 18 mét tại 12 giây. Một chấm đánh dấu 8,5 giây và 8,98 mét."}
(a) Một đĩa thủy ngân rộng 6 m quay một vòng trong 8,5 s, cắt qua trục của nó và vẽ đúng tỉ lệ. Mép đĩa chỉ cao hơn tâm 0,25 m. Các tia sáng song song với trục phản xạ trên mặt thủy ngân và đều đi qua tiêu điểm $F$, cao \qty{8.98}{m} phía trên tâm. (b) Tiêu cự $\ell = g/(2\Omega^2) = gT^2/(8\pi^2)$ theo thời gian $T$ của một vòng quay. Nó tăng theo $T^2$.
:::

::: check chk:centrifugal-force
1. Ở những vĩ độ nào thì dây dọi chỉ đúng vào tâm của một Trái Đất tròn?
2. Một cái xô bán kính 0,10 m quay hai vòng mỗi giây. Ở thành xô, nước dâng cao hơn ở tâm bao nhiêu?
3. Nếu Trái Đất quay nhanh gấp đôi, gia tốc li tâm ở xích đạo sẽ bằng bao nhiêu?
4. Một gương bằng chất lỏng quay phải nhìn thẳng lên trên. Vì sao không thể nghiêng nó như một gương thủy tinh?
:::
