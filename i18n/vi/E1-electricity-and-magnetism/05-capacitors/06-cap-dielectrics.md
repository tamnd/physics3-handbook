---
title: Điện môi
source: content/E1-electricity-and-magnetism/05-capacitors/06-cap-dielectrics.md
source_hash: "ec25a9a4"
translator: agent:e1ch02
reviewed_by: ""
---

Năm 1837, [Michael Faraday]{.idx key="Faraday, Michael"} làm hai tụ điện giống nhau, mỗi tụ gồm một quả cầu kim loại nằm trong một vỏ cầu kim loại. Ông lấp khoảng trống của một tụ bằng sen-lắc, thủy tinh hoặc lưu huỳnh, còn tụ kia để không khí. Rồi ông chia một điện tích cho hai tụ. Tụ có chất cách điện luôn nhận nhiều điện tích hơn ở cùng một hiệu điện thế [@faraday1838]. Chất cách điện trong một tụ điện được gọi là **điện môi**.

::: definition def:cap-kappa (Hằng số điện môi)
Một điện môi lấp đầy khoảng giữa các vật dẫn làm điện dung tăng lên $\kappa$ lần, trong đó $\kappa$ là **hằng số điện môi** của nó:
$$ C = \kappa C_0 , $$ {#eq:cap-kappa}
trong đó $C_0$ là điện dung khi giữa các vật dẫn là chân không. $\kappa$ không có đơn vị. Nó còn được gọi là [độ điện thẩm tương đối]{.idx}.
:::

Với không khí, $\kappa$ bằng 1,0006, nên không khí gần như chân không, còn với phần lớn chất dẻo, $\kappa$ nằm trong khoảng từ 2 đến 4. Khi điện tích không đổi, @eq:cap-kappa cho thấy hiệu điện thế giảm $\kappa$ lần, nên điện trường trong điện môi cũng giảm $\kappa$ lần. Tại sao một chất cách điện lại làm điện trường yếu đi? Câu trả lời nằm ở các phân tử của nó.

## Phân tử trong điện trường

Một phân tử trung hòa về điện, nhưng nó có các hạt nhân mang điện dương và các electron mang điện âm, và điện trường đẩy chúng theo hai chiều ngược nhau (@fig:cap-molecules). Trong một **phân tử không phân cực**, như $\mathrm{CCl_4}$ hay benzen, tâm của các electron và tâm của các hạt nhân trùng nhau. Điện trường kéo đám mây electron lệch một chút ngược chiều điện trường và đẩy các hạt nhân lệch một chút theo chiều điện trường. Phân tử trở thành một lưỡng cực nhỏ dọc theo điện trường, với mômen tỉ lệ với $E$.

Một **phân tử phân cực**, như phân tử nước, có sẵn một mômen lưỡng cực riêng, với nước là $p = \qty{6.2e-30}{C m}$. Khi không có điện trường, các phân tử hướng theo mọi phía, và các mômen của chúng triệt tiêu nhau. Điện trường làm mỗi phân tử quay về phía $\mathbf{E}$ với mômen lực $\mathbf{p}\times\mathbf{E}$ (@eq:efl-dipole-torque), nhưng các va chạm của [chuyển động nhiệt]{.idx} lại làm chúng quay đi.

::: figure fig:cap-molecules {fig=e1-05-molecules width=1 interactive=molecules-align}
(a) Một phân tử không phân cực, khi không có điện trường và khi ở trong điện trường $\mathbf{E}$. Điện trường làm đám mây electron (phần tô màu) dịch ngược chiều $\mathbf{E}$ và hạt nhân dịch theo chiều $\mathbf{E}$, và phân tử có một mômen lưỡng cực nhỏ $\mathbf{p}$ dọc theo $\mathbf{E}$ (độ dịch chuyển được vẽ lớn hơn nhiều so với thực tế). (b) Các phân tử phân cực, mỗi phân tử có mômen riêng, khi không có điện trường và khi ở trong điện trường. Điện trường làm chúng quay về phía $\mathbf{E}$, nhưng chuyển động nhiệt giữ phần lớn chúng lệch xa hướng đó; tính trung bình, các mômen cộng lại thành một phần nhỏ dọc theo $\mathbf{E}$.
:::

::: estimate est:cap-alignment (Điện trường làm các phân tử nước thẳng hàng đến mức nào)
Khi một phân tử nước quay từ vị trí vuông góc với điện trường sang vị trí dọc theo điện trường, năng lượng của nó giảm một lượng $pE$ (@eq:efl-dipole-energy). Trong điện trường \qty{1e6}{V/m}, năng lượng này là $\qty{6.2e-30}{C m} \times \qty{1e6}{V/m} = \qty{6.2e-24}{J}$. Năng lượng của chuyển động nhiệt ở nhiệt độ phòng có bậc độ lớn $k_\mathrm{B}T = \const[3]{k_B} \times \qty{293}{K} = \qty{4.0e-21}{J}$, lớn hơn khoảng 650 lần. Vì thế ngay cả một điện trường bằng một phần ba điện trường đánh thủng của không khí cũng chỉ làm các phân tử quay về phía điện trường một chút, và mômen trung bình dọc theo điện trường chỉ là một phần nhỏ của $p$. Mômen trung bình này tăng tỉ lệ với $E$, và giảm khi nhiệt độ tăng.
:::

Cả hai loại phân tử đều cho một mômen lưỡng cực dọc theo $\mathbf{E}$ tỉ lệ với $E$. Một phân tử phân cực cho mômen lớn hơn nhiều so với một phân tử không phân cực. @fig:cap-kappa-liquids cho thấy điều này trong số liệu. Ba chất lỏng có phân tử không phân cực có $\kappa$ gần 2. Các chất lỏng có phân tử phân cực có $\kappa$ từ 5,6 đến 79. Ảnh hưởng của chuyển động nhiệt cũng thấy được. Từ 20 °C đến 25 °C, $\kappa$ của nước giảm từ 80,37 xuống 78,54, tức là 2,3 %, còn $\kappa$ của benzen chỉ giảm từ 2,284 xuống 2,274, tức là 0,4 % [@maryott1951].

::: figure fig:cap-kappa-liquids {fig=e1-05-kappa-liquids width=1}
Hằng số điện môi của mười một chất lỏng tinh khiết ở 25 °C, trên thang logarit, lấy từ các bảng của Cục Tiêu chuẩn Quốc gia Hoa Kỳ [@maryott1951]. Cột màu xám: các chất lỏng có phân tử không phân cực. Cột có màu: các chất lỏng có phân tử phân cực.
:::

[Nước]{.idx key="nước" sub="hằng số điện môi của"} có $\kappa = 78{,}5$ ở 25 °C. Hai ion trong nước hút nhau với một lực nhỏ hơn $\kappa$ lần so với trong chân không, vì các phân tử nước quanh mỗi ion quay về phía nó và che bớt một phần điện tích của nó. Đó là lí do [muối tan]{.idx key="muối!tan trong nước"} trong nước mà không tan trong xăng.

## Sự phân cực và điện tích liên kết

Điện trường trong điện môi tạo ra nhiều lưỡng cực nhỏ hướng dọc theo $\mathbf{E}$. Ta mô tả chúng bằng tổng các mômen của chúng trong một thể tích nhỏ.

::: definition def:cap-polarization (Vectơ phân cực)
**Vectơ phân cực điện môi** $\mathbf{P}$ của một chất, gọi tắt là vectơ phân cực, là mômen lưỡng cực trên một đơn vị thể tích của nó. Nếu một thể tích nhỏ $\Delta V$ chứa các phân tử có mômen $\mathbf{p}_i$, thì $\mathbf{P} = \sum \mathbf{p}_i/\Delta V$. Đơn vị SI của nó là $\mathrm{C\,m/m^3} = \mathrm{C/m^2}$.
:::

::: derivation der:cap-bound-charge (Điện tích liên kết trên mặt của một tấm điện môi)
Để có một mô hình, ta coi mỗi phân tử là một điện tích $+q$ và một điện tích $-q$. Giả sử điện trường làm các điện tích dương dịch một đoạn $\delta$ theo chiều $\mathbf{E}$ so với các điện tích âm. Với $n$ phân tử trong một đơn vị thể tích, $\mathbf{P} = nq\boldsymbol{\delta}$. Bên trong tấm, các điện tích đã dịch chuyển vẫn triệt tiêu nhau. Ở mặt mà $\mathbf{P}$ hướng tới, một lớp mỏng bề dày $\delta$ chứa các điện tích dương không có điện tích âm đi kèm: điện tích trên một đơn vị diện tích là $nq\delta$. Mặt đối diện có một lớp điện tích âm. Vậy một sự phân cực đều cho mỗi mặt của tấm một **điện tích liên kết** trên một đơn vị diện tích
$$ \sigma_\mathrm{b} = \mathbf{P}\cdot\hat{\mathbf{n}} , $$ {#eq:cap-bound}
trong đó $\hat{\mathbf{n}}$ là pháp tuyến hướng ra ngoài của mặt đó.
:::

::: lean der:cap-bound-charge
Lean kiểm tra bước cuối của phép suy ra này với mọi vectơ $\boldsymbol{\delta}$ và $\hat{\mathbf{n}}$, với tích vô hướng của Mathlib: $nq(\boldsymbol{\delta}\cdot\hat{\mathbf{n}}) = (nq\boldsymbol{\delta})\cdot\hat{\mathbf{n}} = \mathbf{P}\cdot\hat{\mathbf{n}}$, tức là @eq:cap-bound. Lean cũng kiểm tra @der:cap-slab-field với $\varepsilon_0 \ne 0$ và $1 + \chi_e \ne 0$: từ $E = (\sigma - \varepsilon_0\chi_e E)/\varepsilon_0$ nó chỉ ra @eq:cap-slab-field.
:::

Điện tích liên kết không thể rời khỏi các phân tử, và toàn bộ điện môi vẫn trung hòa. Tuy vậy nó vẫn là điện tích thật, và nó tạo ra điện trường như mọi điện tích khác (@fig:cap-bound-charge). Nếu $\mathbf{P}$ không đều, điện tích liên kết cũng có thể tụ lại bên trong chất. Trong chương này $\mathbf{P}$ là đều.

::: figure fig:cap-bound-charge {fig=e1-05-bound-charge width=1}
Một tấm điện môi giữa hai bản của một tụ điện, với các điện tích tự do $+\sigma$ và $-\sigma$ trên hai bản. Các phân tử là những lưỡng cực dọc theo điện trường. Bên trong tấm, mỗi đầu $+$ nằm sát đầu $-$ của phân tử kế tiếp, và điện tích của chúng triệt tiêu nhau. Ở các mặt thì chúng không triệt tiêu: mặt gần bản âm mang điện tích liên kết $+\sigma_\mathrm{b}$, và mặt gần bản dương mang $-\sigma_\mathrm{b}$.
:::

## Điện trường trong điện môi

::: derivation der:cap-slab-field (Điện trường trong điện môi lấp đầy một tụ điện)
Hai bản mang các điện tích tự do $\pm\sigma$ tạo ra điện trường $E_0 = \sigma/\varepsilon_0$ giữa chúng khi không có điện môi. Một điện môi lấp đầy khe có các điện tích liên kết $\mp\sigma_\mathrm{b}$ trên các mặt của nó, sát hai bản. Đây là hai lớp điện tích nữa, trái dấu với các điện tích tự do, và chúng tạo ra điện trường $\sigma_\mathrm{b}/\varepsilon_0$ ngược chiều $E_0$. Trong điện môi, điện trường là
$$ E = \frac{\sigma - \sigma_\mathrm{b}}{\varepsilon_0} . $$
Với phần lớn các chất, $\mathbf{P}$ tỉ lệ với $\mathbf{E}$ khi điện trường không quá mạnh:
$$ \mathbf{P} = \varepsilon_0\chi_e\mathbf{E} , $$ {#eq:cap-chi}
trong đó **độ cảm điện** $\chi_e$ là một số không có đơn vị. Khi đó $\sigma_\mathrm{b} = P = \varepsilon_0\chi_e E$, và $E = \sigma/\varepsilon_0 - \chi_e E$, nên
$$ E = \frac{E_0}{1 + \chi_e} , \qquad \kappa = 1 + \chi_e . $$ {#eq:cap-slab-field}
Khi điện tích không đổi, hiệu điện thế $Ed$ giảm $1 + \chi_e$ lần, nên điện dung tăng đúng bấy nhiêu lần: $\kappa = 1 + \chi_e$.
:::

Một tấm điện môi chỉ lấp một phần khe cho thấy riêng từng phần của điện trường (@fig:cap-slab-field). Trong lớp không khí giữa bản và tấm, điện trường là $E_0$. Bên trong tấm, điện trường của điện tích liên kết, $E_\mathrm{b} = \sigma_\mathrm{b}/\varepsilon_0$, ngược chiều $E_0$, và tổng của chúng là $E_0/\kappa$. Điện tích liên kết không làm thay đổi điện trường bên ngoài tấm: hai lớp điện tích của nó trái dấu nhau, và bên ngoài một cặp lớp trái dấu, điện trường của chúng triệt tiêu nhau.

::: figure fig:cap-slab-field {fig=e1-05-slab-field width=1 interactive=dielectric-slide}
Một tấm có $\kappa = 3$ lấp hai phần ba khe. (a) Các điện tích tự do trên hai bản và các điện tích liên kết trên các mặt của tấm. (b) Điện trường dọc theo một đường cắt ngang khe, lấy chiều dương hướng xuống. Điện trường $E_0$ của các điện tích tự do là nét đứt, và điện trường $-E_\mathrm{b}$ của các điện tích liên kết, chỉ có trong tấm, là nét chấm. Tổng của chúng (nét liền) giảm còn $E_0/3$ trong tấm.
:::

::: example ex:cap-glass (Điện trường và điện tích liên kết trong một tấm thủy tinh)
Hai bản cách nhau \qty{3.0}{mm} mang $\pm\qty{5.0}{µC/m^2}$. Một tấm thủy tinh có $\kappa = 6{,}0$ và bề dày \qty{2.0}{mm} nằm trên bản dưới. Tìm điện trường trong không khí và trong thủy tinh, điện tích liên kết và hiệu điện thế. Tấm thủy tinh làm điện dung tăng bao nhiêu lần?

Trong không khí, $E_0 = \sigma/\varepsilon_0 = \qty{5.0e-6}{C/m^2}/\const[4]{epsilon_0} = \qty{5.647e5}{V/m}$. Trong thủy tinh, $E = E_0/\kappa = \qty{9.41e4}{V/m}$. Điện tích liên kết là $\sigma_\mathrm{b} = \varepsilon_0(\kappa - 1)E = (1 - 1/\kappa)\sigma = \qty{4.17}{µC/m^2}$, nên thủy tinh triệt tiêu năm phần sáu điện tích tự do. Hiệu điện thế là $V = E_0 \times \qty{1.0}{mm} + E \times \qty{2.0}{mm} = \qty{565}{V} + \qty{188}{V} = \qty{753}{V}$. Khi không có tấm thủy tinh, nó sẽ là $E_0 \times \qty{3.0}{mm} = \qty{1694}{V}$. Điện tích không đổi, nên điện dung tăng $1694/753 = 2{,}25$ lần.
:::

Ví dụ trên là trường hợp hai lớp ghép nối tiếp. Một lớp có bề dày $d_i$ và hằng số điện môi $\kappa_i$ có hiệu điện thế $Ed_i = \sigma d_i/(\kappa_i\varepsilon_0)$, và hiệu điện thế của các lớp cộng lại. Vậy
$$ C = \frac{\varepsilon_0 A}{d_1/\kappa_1 + d_2/\kappa_2} , $$ {#eq:cap-layers}
chính là quy tắc của các tụ điện ghép nối tiếp (@eq:cap-series), mỗi lớp là một tụ điện.

::: example ex:cap-predict (Tấm nhựa ở phần mở đầu)
Trong @fig:cap-predict, một tấm nhựa có $\kappa = 2{,}3$ lấp nửa dưới của khe $d$. Hãy trả lời các câu hỏi ở phần mở đầu.

Theo @eq:cap-layers với $d_1 = d_2 = d/2$, $C = \varepsilon_0 A/(d/2 + d/4{,}6) = 1{,}39\,C_0$. Khi nguồn điện còn nối, $V$ không đổi, nên điện tích tăng 39 %. Điện trường trong không khí là $\sigma/\varepsilon_0$, nên nó cũng tăng 39 %, còn điện trường trong tấm nhựa bằng giá trị đó chia cho 2,3. Khi đã ngắt nguồn, $Q$ không đổi, điện trường trong không khí không thay đổi, và hiệu điện thế giảm còn $1/1{,}39 = 0{,}72$ giá trị ban đầu.
:::

## Vectơ cảm ứng điện

Trong điện môi, hai loại điện tích tạo ra điện trường: điện tích tự do, mà ta đặt lên các vật dẫn và đo được, và điện tích liên kết, phụ thuộc vào chính điện trường. Định luật Gauss tính cả hai: $\oint \varepsilon_0\mathbf{E}\cdot\hat{\mathbf{n}}\,\mathrm{d}A = q_\text{free} + q_\text{b}$. Sự phân cực đẩy điện tích $\oint\mathbf{P}\cdot\hat{\mathbf{n}}\,\mathrm{d}A$ ra ngoài qua một mặt kín. Vì vậy điện tích liên kết còn lại bên trong là $q_\text{b} = -\oint\mathbf{P}\cdot\hat{\mathbf{n}}\,\mathrm{d}A$.

::: definition def:cap-displacement (Vectơ cảm ứng điện)
**Vectơ cảm ứng điện** là
$$ \mathbf{D} = \varepsilon_0\mathbf{E} + \mathbf{P} , $$ {#eq:cap-displacement}
đo bằng $\mathrm{C/m^2}$. Định luật Gauss trở thành
$$ \oint_S \mathbf{D}\cdot\hat{\mathbf{n}}\,\mathrm{d}A = q_\text{free} . $$ {#eq:cap-gauss-d}
Trong một chất tuân theo @eq:cap-chi, $\mathbf{D} = \kappa\varepsilon_0\mathbf{E}$.
:::

Các đường sức của $\mathbf{D}$ chỉ bắt đầu và kết thúc trên điện tích tự do. Trong tụ điện của @fig:cap-slab-field, $D = \sigma$ cả trong không khí lẫn trong tấm, như nhau ở hai phía của mỗi mặt. Các đường sức của $\mathbf{E}$ bắt đầu và kết thúc trên mọi điện tích, nên một số đường kết thúc trên điện tích liên kết của tấm. Các đường của $\mathbf{P}$ chỉ có trong tấm. @fig:cap-dep-lines vẽ cả ba loại đường.

::: figure fig:cap-dep-lines {fig=e1-05-dep-lines width=1}
Cùng tấm điện môi đó, với $\kappa = 3$, giữa hai bản tích điện. (a) Các đường của $\mathbf{D}$ chạy từ bản này sang bản kia, với cùng mật độ trong không khí và trong tấm. (b) Các đường của $\mathbf{E}$: cứ ba đường thì một đường đi qua tấm, hai đường còn lại kết thúc trên điện tích liên kết của nó. (c) Các đường của $\mathbf{P}$ chỉ có trong tấm, cứ ba đường của $\mathbf{D}$ thì có hai đường của $\mathbf{P}$, và chúng chạy từ mặt $-\sigma_\mathrm{b}$ đến mặt $+\sigma_\mathrm{b}$.
:::

Năng lượng của một tụ điện có điện môi là $\tfrac12 CV^2$ với $C$ lớn hơn. Tính trên một đơn vị thể tích điện môi, năng lượng này là $\tfrac12\kappa\varepsilon_0E^2 = \tfrac12 DE$. Một tấm điện môi đặt gần mép một tụ điện đã tích điện bị kéo vào trong. Khi điện tích không đổi, năng lượng $Q^2/(2C)$ giảm khi tấm đi vào và $C$ tăng, nên tấm chuyển động theo chiều làm giảm năng lượng. Khi nguồn điện vẫn nối, tấm cũng bị kéo vào: lực chỉ phụ thuộc vào các điện tích và điện trường tại thời điểm đó, và nguồn điện cung cấp năng lượng gấp đôi phần năng lượng mà tụ nhận thêm. Lực này là do điện trường ở mép các bản tác dụng lên các điện tích liên kết của tấm.

## Sự đánh thủng

Một điện môi chỉ cách điện khi điện trường chưa vượt quá một giá trị, gọi là **độ bền điện** của nó. Vượt quá giá trị đó, một tia lửa điện xuyên qua chất. Trong chất khí, số ít electron tự do nhận đủ năng lượng giữa hai lần va chạm để giải phóng thêm các electron khác. Với không khí khô ở mực nước biển và khe rộng từ một xentimét trở lên, giá trị này vào khoảng \qty{3e6}{V/m}, chính là $E_\mathrm{b}$ của @eq:pot-sphere-limit; một khe hẹp hơn chịu được điện trường lớn hơn một chút. Không khí tự phục hồi sau tia lửa. Chất rắn thì giữ lại hư hỏng. Vì thế trên vỏ mỗi tụ điện có ghi [hiệu điện thế định mức]{.idx key="tụ điện!hiệu điện thế định mức của"}, thấp hơn hiệu điện thế làm lớp màng của nó bị đánh thủng. Một [tụ hóa]{.idx} nối ngược cực cũng có thể bị hỏng.

@est:pot-storm-energy đã cho thấy điện trường của không khí ở ngưỡng đánh thủng chứa nhiều nhất khoảng \qty{40}{J/m^3}. Một màng chất rắn thường chịu được điện trường lớn hơn nhiều lần so với không khí, và cho phép hai bản đặt gần nhau hơn. Một điện môi chứa $\tfrac12\kappa\varepsilon_0E^2$ trên một đơn vị thể tích, nên một màng vừa có $\kappa$ lớn vừa có độ bền điện lớn sẽ tích trữ được nhiều năng lượng nhất trong một thể tích cho trước.

::: check chk:cap-dielectrics
1. Một tụ điện \qty{100}{pF} chứa không khí được đổ đầy một chất lỏng có $\kappa = 20{,}7$ (axeton). Điện dung của nó là bao nhiêu?
2. Điện trường trong một điện môi có $\chi_e = 4{,}0$ là \qty{2.0e4}{V/m}. Tìm $P$ và $D$.
3. Tại sao $\kappa$ của nước giảm khi nước ấm lên, còn $\kappa$ của benzen hầu như không đổi?
4. Một tấm có $\kappa = 4{,}0$, dày bằng một nửa khe, nằm trên một bản của tụ điện $C_0$ và phủ kín cả bản. Điện dung tăng bao nhiêu lần?
:::
