---
title: Định luật Coulomb
source: content/E1-electricity-and-magnetism/01-charge/04-chg-coulomb-law.md
source_hash: "5a77a92c"
translator: agent
reviewed_by: ""
---

Treo hai quả cầu nhẹ tích điện và đưa chúng lại gần nhau hơn: chúng đẩy nhau mạnh hơn. Cho thêm điện tích vào một quả: lực đẩy lại mạnh hơn nữa. Mạnh hơn bao nhiêu? Năm 1785, Charles-Augustin Coulomb trả lời cả hai câu hỏi bằng một chiếc cân đo được những lực nhỏ hơn trọng lượng của một hạt cát [@coulomb1785].

## Cân xoắn

Một sợi dây bạc mảnh treo một chiếc kim nhẹ nằm ngang, một đầu kim có một quả cầu bấc nhỏ, @fig:chg-torsion-balance. Một quả cầu thứ hai được giữ cố định. Coulomb làm cả hai quả cầu tích điện cùng dấu, và quả cầu di động lệch ra xa. Một sợi dây bị xoắn kéo ngược lại với một mômen lực tỉ lệ với góc xoắn, nên góc xoắn đo được lực. Bằng cách vặn núm xoay ở đầu trên của sợi dây, Coulomb đẩy quả cầu trở về một khoảng cách nhỏ hơn và đọc góc xoắn cần để giữ nó ở đó.

::: figure fig:chg-torsion-balance {fig=e1-01-torsion-balance width=1 alt="A sketch of Coulomb's torsion balance. A glass cylinder holds a light horizontal needle hung from a thin silver wire. The needle carries a small pith ball at one end and a paper counterweight at the other. A second ball on an insulating rod is fixed inside the cylinder. A scale in degrees runs around the cylinder. At the top, a torsion head with a pointer and a scale lets the experimenter twist the wire by a measured angle."}
Cân xoắn của Coulomb, vẽ đơn giản hoá. Một sợi dây mảnh treo một chiếc kim có gắn một quả cầu nhỏ. Một quả cầu thứ hai được giữ cố định. Khi cả hai quả cầu tích điện, quả cầu di động bị đẩy ra xa, và người làm thí nghiệm vặn núm ở đầu trên để xoắn dây kéo nó trở lại. Góc xoắn đo được lực.
:::

::: experiment xp:chg-coulomb-trials (Ba lần đo của Coulomb)
Coulomb báo cáo ba lần đo [@coulomb1785]. Khi hai quả cầu cách nhau $36^\circ$ trên thang chia, góc xoắn là $36^\circ$. Để giữ chúng cách nhau $18^\circ$, ông cần góc xoắn $144^\circ$, lớn gấp bốn lần. Để giữ chúng cách nhau $8{,}5^\circ$, ông cần $575{,}5^\circ$. Khoảng cách giảm một nửa thì lực tăng bốn lần: lực tỉ lệ với $1/r^2$. Lần đo thứ ba cho $575{,}5/36 = 16{,}0$ với tỉ số khoảng cách $36/8{,}5 = 4{,}24$, trong khi $1/r^2$ tiên đoán 18,0. Coulomb nói rằng hai quả cầu đã mất bớt điện tích trong lần đo này, làm lực nhỏ đi. Ông không cho độ bất định. @fig:chg-coulomb-data vẽ ba lần đo trên thang logarit.
:::

::: figure fig:chg-coulomb-data {fig=e1-01-coulomb-data width=1 alt="A log-log plot of the twist angle in degrees against the separation in degrees for Coulomb's three trials. The points at 36, 18 and 8.5 degrees have twists of 36, 144 and 575.5 degrees. A straight line of slope minus 2 passes through the first two points and a little above the third. Horizontal error bars of half a degree show an assumed reading uncertainty."}
Ba lần đo của Coulomb trên thang logarit. Đường thẳng có hệ số góc $-2$, tức là định luật tỉ lệ nghịch với bình phương khoảng cách. Thanh sai số là độ bất định đọc số giả định $0{,}5^\circ$ cho mỗi khoảng cách: Coulomb không cho độ bất định nào. Đường thẳng bình phương tối thiểu qua ba điểm có hệ số góc $-1{,}92$.
:::

Lực cũng phụ thuộc vào các điện tích. Cho một quả cầu kim loại tích điện chạm vào một quả cầu giống hệt nhưng trung hoà, do tính đối xứng, điện tích chia thành hai nửa bằng nhau. Khi một quả cầu chỉ còn một nửa điện tích, cân cho thấy lực giảm một nửa. Lực tỉ lệ với mỗi điện tích, nên tỉ lệ với tích của chúng.

## Định luật

::: law law:chg-coulomb (Định luật Coulomb) {evidence=xp:chg-coulomb-trials lean="none: một định luật thực nghiệm; bằng chứng là cân xoắn của mục này và các phép thử định luật tỉ lệ nghịch với bình phương khoảng cách"}
Hai điện tích điểm $q_1$ và $q_2$ cách nhau một khoảng $r$ trong chân không tác dụng lên nhau những lực dọc theo đường thẳng nối chúng. Độ lớn của mỗi lực là

$$
F = k \frac{|q_1 q_2|}{r^2}.
$$ {#eq:chg-coulomb-magnitude}

Lực là lực đẩy khi hai điện tích cùng dấu và là lực hút khi chúng trái dấu.
:::

Đây là **định luật Coulomb**. Một điện tích điểm là một vật tích điện có kích thước nhỏ so với khoảng cách từ nó đến các vật khác. Chương 3 cho thấy một quả cầu có điện tích phân bố đều trên nó tác dụng như một điện tích điểm đặt tại tâm.

Số $k$ là **hằng số Coulomb**. Trong đơn vị SI, nó được viết là

$$
k = \frac{1}{4\pi\varepsilon_0} = 8.99 \times 10^{9}\ \mathrm{N\,m^2/C^2},
$$ {#eq:chg-coulomb-constant}

trong đó $\varepsilon_0 = 8{,}854 \times 10^{-12}\ \mathrm{F/m}$ là **hằng số điện**. Thừa số $4\pi$ trông lạ ở đây, nhưng nó làm các định luật sau này gọn hơn: định luật Gauss ở Chương 3 không có $4\pi$. Trước năm 2019, giá trị của $\varepsilon_0$ là chính xác theo định nghĩa. Từ năm 2019, SI cố định $e$ thay vào đó, và $\varepsilon_0$ là đại lượng đo được, với độ bất định tương đối dưới $10^{-9}$ [@mohr2025].

## Dạng vectơ

Lực có hướng, nên ta viết định luật dưới dạng vectơ. Đặt điện tích $q_1$ tại vị trí $\mathbf{r}_1$ và điện tích $q_2$ tại $\mathbf{r}_2$. Vectơ từ điện tích 2 đến điện tích 1 là $\mathbf{r}_{12} = \mathbf{r}_1 - \mathbf{r}_2$. Độ dài của nó là khoảng cách $r_{12}$, và vectơ đơn vị dọc theo nó là $\hat{\mathbf{r}}_{12} = \mathbf{r}_{12} / r_{12}$. @fig:chg-coulomb-vector cho thấy các vectơ này.

::: figure fig:chg-coulomb-vector {fig=e1-01-coulomb-vector width=1 interactive=coulomb-drag alt="Two panels with two charges and their position vectors from an origin. The vector r12 runs from charge 2 to charge 1, and the unit vector r-hat-12 lies along it at charge 1. In panel a, both charges are positive: F12 on charge 1 points away from charge 2, along r-hat-12, and F21 on charge 2 points the opposite way. In panel b, the charges have opposite signs: F12 points towards charge 2 and F21 towards charge 1. In each panel the two force arrows have the same length."}
Dạng vectơ của định luật Coulomb. Vectơ $\mathbf{r}_{12} = \mathbf{r}_1 - \mathbf{r}_2$ hướng từ điện tích 2 đến điện tích 1. (a) Hai điện tích cùng dấu: $q_1 q_2 > 0$, và $\mathbf{F}_{12}$ hướng theo $\hat{\mathbf{r}}_{12}$, ra xa điện tích 2. (b) Hai điện tích trái dấu: $q_1 q_2 < 0$, và $\mathbf{F}_{12}$ hướng về điện tích 2. Trong cả hai trường hợp, $\mathbf{F}_{21} = -\mathbf{F}_{12}$.
:::

Khi đó lực do điện tích 2 tác dụng lên điện tích 1 là

$$
\mathbf{F}_{12} = k \frac{q_1 q_2}{r_{12}^2} \, \hat{\mathbf{r}}_{12} = k \frac{q_1 q_2}{r_{12}^3} \, \mathbf{r}_{12}.
$$ {#eq:chg-coulomb-vector}

Các dấu tự lo phần hướng, không cần thêm quy tắc nào. Khi $q_1 q_2 > 0$, lực tác dụng lên điện tích 1 hướng theo $\hat{\mathbf{r}}_{12}$, ra xa điện tích 2: đó là lực đẩy. Khi $q_1 q_2 < 0$, lực hướng theo chiều ngược lại: đó là lực hút. Dạng thứ hai, với $r_{12}^3$ ở mẫu số, dễ tính theo thành phần hơn, vì $\mathbf{r}_{12}$ có các thành phần $x_1 - x_2$, $y_1 - y_2$ và $z_1 - z_2$.

Lực do điện tích 1 tác dụng lên điện tích 2 có được từ @eq:chg-coulomb-vector khi đổi chỗ các chỉ số. Vì $\mathbf{r}_{21} = -\mathbf{r}_{12}$ và $q_2 q_1 = q_1 q_2$,

$$
\mathbf{F}_{21} = -\mathbf{F}_{12}.
$$ {#eq:chg-third-law}

Hai lực có độ lớn bằng nhau và ngược hướng, đúng như định luật III Newton đòi hỏi. Một điện tích lớn và một điện tích nhỏ đẩy nhau bằng những lực có cùng độ lớn.

::: example ex:chg-bead (Hạt cườm lơ lửng)
Một quả cầu nhỏ tích điện $Q = 50\ \mathrm{nC}$ được giữ cố định trên một giá cách điện. Một hạt cườm nhựa nhẹ có điện tích $q = 2{,}0\ \mathrm{nC}$ lơ lửng đứng yên ngay phía trên nó $5{,}0\ \mathrm{cm}$. Khối lượng của hạt cườm là bao nhiêu?

Hạt cườm đứng yên, nên các lực tác dụng lên nó có tổng bằng không, @fig:chg-bead. Trọng lực kéo xuống với độ lớn $mg$. Quả cầu đẩy hạt cườm, vì cả hai điện tích đều dương, nên lực Coulomb hướng thẳng lên:

$$
F = k\frac{qQ}{r^2} = 8.99 \times 10^{9}\ \mathrm{N\,m^2/C^2} \times \frac{(2.0 \times 10^{-9}\ \mathrm{C})(5.0 \times 10^{-8}\ \mathrm{C})}{(0.050\ \mathrm{m})^2} = 3.6 \times 10^{-4}\ \mathrm{N}.
$$

Khi đó $m = F/g = (3{,}6 \times 10^{-4}\ \mathrm{N}) / (9{,}8\ \mathrm{m/s^2}) = 3{,}7 \times 10^{-5}\ \mathrm{kg}$, tức là $37\ \mathrm{mg}$, một hạt cườm cỡ vài milimét. Trạng thái cân bằng này không bền: đẩy hạt cườm sang ngang một chút, lực đẩy của quả cầu có một thành phần nằm ngang đẩy nó ra xa thêm. Chương 3 cho thấy không có cách sắp xếp nào của các điện tích cố định có thể giữ một điện tích đứng yên ở trạng thái cân bằng bền.
:::

::: figure fig:chg-bead {fig=e1-01-bead width=1 alt="A small fixed ball with charge Q at the bottom and a bead with charge q 5 cm above it. On the bead, the Coulomb force F points up and the weight mg points down, with equal lengths."}
Giản đồ lực của hạt cườm lơ lửng. Lực Coulomb do quả cầu tác dụng cân bằng với trọng lượng.
:::

## Lực điện so với lực hấp dẫn

Định luật Coulomb trông giống định luật vạn vật hấp dẫn của Newton: cả hai lực đều giảm theo $1/r^2$, và cả hai đều tỉ lệ với một tích. Nhưng độ lớn của chúng chênh nhau nhiều bậc của mười.

::: example ex:chg-electric-gravity (Lực điện và lực hấp dẫn giữa hai proton)
So sánh lực điện và lực hấp dẫn giữa hai proton.

Cả hai lực đều giảm theo $1/r^2$, nên tỉ số của chúng không phụ thuộc vào khoảng cách:

$$
\frac{F_\mathrm{e}}{F_\mathrm{g}} = \frac{k e^2 / r^2}{G m_\mathrm{p}^2 / r^2} = \frac{k e^2}{G m_\mathrm{p}^2} = 1.24 \times 10^{36},
$$

với $e = 1{,}602176634 \times 10^{-19}\ \mathrm{C}$, $G = 6{,}674 \times 10^{-11}\ \mathrm{m^3\,kg^{-1}\,s^{-2}}$ và $m_\mathrm{p} = 1{,}673 \times 10^{-27}\ \mathrm{kg}$. Trong nguyên tử hiđrô, electron và proton cách nhau khoảng một bán kính Bohr, $a_0 = 5{,}29 \times 10^{-11}\ \mathrm{m}$, và lực hút điện giữa chúng là $k e^2 / a_0^2 = 8{,}2 \times 10^{-8}\ \mathrm{N}$. Lực này nhỏ đối với chúng ta, nhưng nó cho electron một gia tốc khoảng $9 \times 10^{22}\ \mathrm{m/s^2}$, gần bằng $10^{22}$ lần $g$. @fig:chg-electric-gravity so sánh tỉ số của hai proton với tỉ số của hai electron.
:::

::: figure fig:chg-electric-gravity {fig=e1-01-electric-gravity width=1 alt="A horizontal log scale of force ratios from 1 to 10 to the 40. A long bar for two protons reaches 1.24 times 10 to the 36. A longer bar for two electrons reaches 4.2 times 10 to the 42, beyond the scale end with an arrow. Markers for scale show 10 to the 9 and 10 to the 18."}
Tỉ số giữa lực điện và lực hấp dẫn, trên thang logarit. Với hai proton tỉ số này là $1{,}24 \times 10^{36}$, và với hai electron là $4{,}2 \times 10^{42}$, ở mọi khoảng cách.
:::

Nếu lực điện mạnh hơn nhiều như vậy, vì sao lực hấp dẫn lại giữ các hành tinh trên quỹ đạo của chúng? Vì vật chất trung hoà với độ chính xác đã nêu ở @sec:chg-conservation. Các điện tích dương và âm của một hành tinh triệt tiêu nhau, và lực điện của chúng lên một hành tinh khác cũng triệt tiêu. Khối lượng chỉ có một dấu, nên không có gì triệt tiêu lực hấp dẫn, và nó cộng dồn qua từng nguyên tử.

::: estimate est:chg-two-glasses (Hai cốc nước)
Lấy cốc nước của @est:chg-water-charge, có $1{,}3 \times 10^{7}\ \mathrm{C}$ điện tích của electron. Lấy đi một phần trăm số electron của mỗi cốc trong hai cốc như vậy, rồi đặt chúng cách nhau $1\ \mathrm{m}$. Chúng đẩy nhau mạnh đến đâu?

Khi đó mỗi cốc có $Q = 1{,}3 \times 10^{5}\ \mathrm{C}$, và

$$
F = k \frac{Q^2}{r^2} = 8.99 \times 10^{9}\ \mathrm{N\,m^2/C^2} \times \frac{(1.3 \times 10^{5}\ \mathrm{C})^2}{(1\ \mathrm{m})^2} = 1.6 \times 10^{20}\ \mathrm{N}.
$$

Lực đó gần bằng $10^{20}$ lần trọng lượng của một cốc nước. Không cốc nào giữ được một điện tích như vậy: các electron sẽ bị hút trở lại từ không khí ngay lập tức. Một vật tích điện thật chỉ thừa hoặc thiếu một lượng nhỏ xíu, cỡ một electron trên $10^{12}$, như trong @ex:chg-electrons-count.
:::

::: check chk:chg-coulomb-law
1. Hai điện tích cách nhau $2\ \mathrm{cm}$. Bạn dời chúng ra cách nhau $6\ \mathrm{cm}$. Lực thay đổi bao nhiêu lần?
2. Điện tích $q_1 = +3\ \mu\mathrm{C}$ đặt tại gốc toạ độ và $q_2 = -1\ \mu\mathrm{C}$ đặt tại $(2\ \mathrm{m}, 0, 0)$. Hướng của $\mathbf{r}_{12}$ và hướng của $\mathbf{F}_{12}$ là gì?
3. Điện tích $Q$ lớn gấp mười lần điện tích $q$. Điện tích nào chịu lực lớn hơn?
:::
