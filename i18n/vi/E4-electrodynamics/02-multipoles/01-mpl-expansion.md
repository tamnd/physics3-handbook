---
title: Khai triển theo 1/r
source: content/E4-electrodynamics/02-multipoles/01-mpl-expansion.md
source_hash: "2d253909"
translator: agent
reviewed_by: ""
---

Nhìn từ thật xa, hệ điện tích nào cũng giống một điện tích điểm. Nếu điện tích toàn phần bằng không thì nó giống một lưỡng cực, và nếu cả lưỡng cực cũng bằng không thì nó giống một thứ còn yếu hơn nữa. F4 đã biến hình ảnh này thành một chuỗi cho các điện tích nằm trên một trục, mỗi số hạng chứa một đa thức Legendre (@eq:lgd-axial-moments). Phân tử, hạt nhân và nam châm không xếp thẳng hàng trên một trục, nên mục này viết lại chuỗi ấy cho các điện tích nằm ở bất cứ đâu. Các hệ số khi đó là một vô hướng, một vectơ và một tenxơ, và mỗi hệ số thay đổi theo cách riêng của nó khi ta dời gốc toạ độ.

## Thế ở xa

Cho các điện tích $q_n$ đặt tại các điểm $\mathbf{r}'_n$, tất cả nằm trong một mặt cầu bán kính $R$ quanh gốc toạ độ, và xét một điểm $\mathbf{r}$ với $r > R$ (@fig:mpl-far). Ta dùng quy ước tổng của F4: chỉ số nào xuất hiện hai lần trong một số hạng thì được lấy tổng theo $1$, $2$, $3$, và $x_i$ là các thành phần của $\mathbf{r}$.

::: figure fig:mpl-far {fig=e4-02-far width=0.8}
Một hệ điện tích nằm trong mặt cầu bán kính $R$ quanh gốc toạ độ O (màu xám), và một điểm P ở xa, tại $\mathbf{r}$. Điện tích ở $\mathbf{r}'$ cách P một khoảng $\lvert\mathbf{r} - \mathbf{r}'\rvert$, và $\gamma$ là góc giữa $\mathbf{r}$ và $\mathbf{r}'$. Chuỗi theo $1/r$ hội tụ với mọi điểm P nằm ngoài mặt cầu.
:::

::: derivation der:mpl-taylor (Nghịch đảo khoảng cách viết thành chuỗi) {lean="none: a Taylor series in three variables with its remainder is not in physics3-lean yet; it is asked for"}
Khai triển $f(\mathbf{r} - \mathbf{r}') = 1/\lvert\mathbf{r} - \mathbf{r}'\rvert$ thành chuỗi Taylor theo vectơ nhỏ $\mathbf{r}'$:
$$ f(\mathbf{r} - \mathbf{r}') = f(\mathbf{r}) - x'_i\,\partial_i f + \tfrac{1}{2}\,x'_ix'_j\,\partial_i\partial_j f - \cdots . $$
Các đạo hàm của $1/r$ là
$$ \partial_i\frac{1}{r} = -\frac{x_i}{r^3} , \qquad \partial_i\partial_j\frac{1}{r} = \frac{3x_ix_j - r^2\delta_{ij}}{r^5} . $$
Vậy
$$ \frac{1}{\lvert\mathbf{r} - \mathbf{r}'\rvert} = \frac{1}{r} + \frac{x'_i\,x_i}{r^3} + \frac{x'_ix'_j\,(3x_ix_j - r^2\delta_{ij})}{2r^5} + \cdots . $$
Trong số hạng cuối, $x'_ix'_j\,r^2\delta_{ij} = r'^2r^2 = r'^2\delta_{ij}\,x_ix_j$, nên số hạng ấy cũng bằng $(3x'_ix'_j - r'^2\delta_{ij})\,x_ix_j/(2r^5)$. Nhân với $q_n/(4\pi\varepsilon_0)$ rồi lấy tổng theo các điện tích.
:::

Kết quả là khai triển đa cực dưới dạng Descartes,
$$ V(\mathbf{r}) = \frac{1}{4\pi\varepsilon_0}\left(\frac{q}{r} + \frac{p_i\,x_i}{r^3} + \frac{Q_{ij}\,x_ix_j}{2r^5} + \cdots\right) , $$ {#eq:mpl-expansion}
với ba mômen của hệ điện tích:
$$ q = \sum_n q_n , \qquad p_i = \sum_n q_n\,x'_{n,i} , \qquad Q_{ij} = \sum_n q_n\left(3x'_{n,i}x'_{n,j} - r'^2_n\,\delta_{ij}\right) . $$ {#eq:mpl-moments}
Mômen thứ nhất là điện tích toàn phần, còn gọi là mômen đơn cực. Mômen thứ hai là mômen lưỡng cực $\mathbf{p}$ của E1 (@eq:efl-dipole-moment), nay cho một số điện tích bất kì. Mômen thứ ba là **mômen tứ cực điện**, gọi tắt là mômen tứ cực, một tenxơ đối xứng. Với một mật độ trơn $\rho(\mathbf{r}')$, mỗi tổng trở thành một tích phân, chẳng hạn $\mathbf{p} = \int\rho\,\mathbf{r}'\,\mathrm{d}V'$.

Có hai điều về $Q_{ij}$ đáng thấy ngay. Nó đối xứng, $Q_{ij} = Q_{ji}$, nên có sáu con số. Nó cũng không có vết: $Q_{ii} = \sum_n q_n(3r'^2_n - 3r'^2_n) = 0$, nên chỉ năm trong sáu số là tự do. Ta bỏ được vết là vì $1/r$ thoả mãn phương trình Laplace ở ngoài gốc toạ độ, $\partial_i\partial_i(1/r) = 0$. Phần nào của mômen bậc hai tỉ lệ với $\delta_{ij}$, như $\sum q_n r'^2_n\,\delta_{ij}$, khi gặp $\partial_i\partial_j(1/r)$ đều cho kết quả không ở bên ngoài. Một vỏ cầu tích điện có mômen như thế và không có trường nào ngoài trường đơn cực. Năm cũng là số hàm điều hoà cầu bậc 2 (@ex:lgd-degree-two), và @sec:mpl-spherical chỉ ra rằng đó không phải là trùng hợp.

Với các điện tích nằm trên trục $z$, tenxơ là ma trận chéo, với $Q_{zz} = \sum q_n(3z_n^2 - z_n^2) = 2\sum q_nz_n^2$ và $Q_{xx} = Q_{yy} = -Q_{zz}/2$. Khi đó $Q_{ij}x_ix_j = Q_{zz}(z^2 - \tfrac{1}{2}x^2 - \tfrac{1}{2}y^2) = Q_{zz}\,r^2P_2(\cos\theta)$, và số hạng thứ ba của @eq:mpl-expansion là $Q_{zz}P_2(\cos\theta)/(8\pi\varepsilon_0r^3)$. Đây chính là số hạng $\ell = 2$ của @eq:lgd-axial-moments, với mômen trục của F4 bằng $Q_{zz}/2$. Các nhà hoá học cũng dùng một nửa ấy: mômen $\Theta$ trong bảng số liệu của họ là $\tfrac{1}{2}\sum q_n(3z_n^2 - r'^2_n)$, tức là $Q_{zz}/2$. Ta giữ $Q_{ij}$ như định nghĩa ở trên và đổi sang khi trích một giá trị $\Theta$ đo được.

## Số hạng nào dẫn đầu

Mỗi số hạng của @eq:mpl-expansion chỉ bằng cỡ $R/r$ số hạng trước nó. Ở xa, mômen khác không đầu tiên thắng thế, và trường giảm nhanh hơn thế của nó một bậc: theo $1/r^2$ với một điện tích, $1/r^3$ với một lưỡng cực và $1/r^4$ với một tứ cực. Một phân tử trung hoà có lưỡng cực, như nước, có trường của lưỡng cực. Một phân tử không có lưỡng cực do tính đối xứng, như cacbon điôxit, có trường của tứ cực. Nam châm hoàn toàn không có đơn cực, nên trường ở xa của nó là trường lưỡng cực, và hai nam châm ngược chiều ở phần mở đầu để lại một tứ cực.

@fig:mpl-terms cho thấy các số hạng của ba điện tích trên một đường thẳng: $q$ ở $z = d$, $q$ ở $z = 0$ và $-2q$ ở $z = -d$. Điện tích toàn phần bằng không. Mômen lưỡng cực là $p_z = qd + 0 + 2qd = 3qd$, và $Q_{zz} = 2(qd^2 - 2qd^2) = -2qd^2$. Ở xa, lưỡng cực dẫn đầu, còn tứ cực là một hiệu chỉnh có độ lớn tương đối $\lvert Q_{zz}\rvert/(2pr) = d/(3r)$.

::: figure fig:mpl-terms {fig=e4-02-terms width=1}
Các điện tích $q$, $q$ và $-2q$ ở $z = d$, $0$ và $-d$, với $q = \qty{1}{nC}$ và $d = \qty{1}{cm}$. (a) Các đường đẳng thế trong một mặt phẳng chứa trục, ra tới $r = 5d$. Giá trị dương vẽ màu mực, giá trị âm vẽ nét đứt. (b) Thế trên đường tròn $r = 5d$ quanh điện tích ở giữa, theo $\theta$: giá trị chính xác (màu nhấn), số hạng lưỡng cực (nét đứt), và số hạng lưỡng cực cộng số hạng tứ cực (màu mực).
:::

## Dời gốc toạ độ

Các mômen phụ thuộc vào chỗ ta đặt gốc toạ độ. Dời gốc tới điểm $\mathbf{a}$, để mỗi điện tích nằm ở $\mathbf{r}'_n - \mathbf{a}$ trong hệ toạ độ mới. Thay vào @eq:mpl-moments:
$$ q' = q , \qquad \mathbf{p}' = \mathbf{p} - q\,\mathbf{a} , $$ {#eq:mpl-shift-p}
$$ Q'_{ij} = Q_{ij} - 3\,(p_ia_j + a_ip_j) + 2\,(\mathbf{p}\cdot\mathbf{a})\,\delta_{ij} + q\left(3a_ia_j - a^2\delta_{ij}\right) . $$ {#eq:mpl-shift-q}
Hãy đọc hai dòng này từ trên xuống. Điện tích không bao giờ thay đổi. Mômen lưỡng cực thay đổi một lượng $-q\mathbf{a}$, nên nó không đổi nếu điện tích toàn phần bằng không. Tứ cực thay đổi qua $\mathbf{p}$ và $q$, nên nó không đổi nếu cả hai bằng không. Quy luật này đúng ở mọi bậc.

::: theorem thm:mpl-first-moment (Mômen đầu tiên không phụ thuộc vào gốc toạ độ) {lean="none: the shift of the moments of finite sums of point charges is not in physics3-lean yet; it is asked for"}
Giả sử mọi mômen bậc dưới $\ell$ của một hệ điện tích đều bằng không đối với một gốc toạ độ. Khi đó chúng bằng không đối với mọi gốc toạ độ, và mômen bậc $\ell$ như nhau với mọi gốc toạ độ.
:::

Mômen bậc $\ell$ đối với gốc mới là tổng các mômen cũ bậc $\ell$ và thấp hơn, mỗi mômen nhân với các luỹ thừa của $\mathbf{a}$. Khi mọi mômen bậc thấp hơn đều bằng không, chỉ còn lại mômen cũ bậc $\ell$. Vậy số hạng dẫn đầu của trường ở xa là một tính chất của hệ điện tích, còn các số hạng sau nó một phần mô tả chỗ ta chọn đứng.

Với một vật tích điện, mômen lưỡng cực phụ thuộc vào gốc toạ độ, và @eq:mpl-shift-p cho thấy nó bằng không đối với đúng một điểm, là tâm điện tích $\mathbf{a} = \mathbf{p}/q$. Một proton không có lưỡng cực đối với tâm của chính nó, và mômen lưỡng cực $q\mathbf{a}$ của một proton đặt ở $\mathbf{a}$ chỉ cho biết nó ở đâu (@fig:mpl-origin). Vì thế người ta cho giá trị mômen lưỡng cực của các phân tử trung hoà, còn mômen lưỡng cực của một ion thì được tính đối với khối tâm của nó, và có ghi rõ gốc toạ độ.

::: figure fig:mpl-origin {fig=e4-02-origin width=1}
Cùng một hệ điện tích nhìn từ hai gốc toạ độ. (a) Một phân tử trung hoà, gồm $+\delta$ và $-\delta$ cách nhau $b$: vectơ $\mathbf{p}$ từ hai gốc là như nhau. (b) Một điện tích $q$ đứng riêng: đối với một gốc cách nó $a$, mômen lưỡng cực của nó là $q\mathbf{a}$, và mômen này bằng không đối với chính điện tích. (c) Ba điện tích thẳng hàng của @fig:mpl-terms: đối với điện tích ở giữa, nó có $Q_{zz} = -2qd^2$, và đối với điểm $z = -d/6$ (màu nhấn) tứ cực của nó bằng không.
:::

Với một vật trung hoà có lưỡng cực, tứ cực phụ thuộc vào gốc toạ độ. Với các điện tích trên trục $z$, @eq:mpl-shift-q với $\mathbf{a} = a\hat{\mathbf{z}}$ cho $Q'_{zz} = Q_{zz} - 6pa + 2pa = Q_{zz} - 4pa$. Tứ cực trục bằng không đối với điểm $a = Q_{zz}/4p$. Điểm này là tâm của lưỡng cực, và đối với nó, riêng số hạng lưỡng cực đã tốt ngang với lưỡng cực cộng tứ cực đối với bất kì gốc nào khác. F4 đã gặp ý này ở Trái Đất, với lưỡng cực khớp nhất nằm cách tâm Trái Đất vài trăm kilômét (@sec:lgd-earth).

::: example ex:mpl-line (Tâm của một lưỡng cực)
Lấy ba điện tích thẳng hàng của @fig:mpl-terms với $q = \qty{1}{nC}$ và $d = \qty{1}{cm}$. Tìm tâm lưỡng cực của chúng. Lấy ba điểm cách điện tích ở giữa \qty{5}{cm}: phía trên nó trên trục, phía dưới nó, và ở bên cạnh. So sánh thế tại đó với số hạng lưỡng cực tính đối với điện tích ở giữa và đối với tâm.

*Ước lượng.* Các điện tích $+q$ ở trên còn $-2q$ ở dưới, nên lưỡng cực hướng lên, $p = 3qd = \qty{3e-11}{C.m}$. Số hạng tứ cực bằng cỡ $d/3r = 0{,}07$ số hạng lưỡng cực, và số hạng tiếp theo bằng cỡ $(d/r)^2 = 0{,}04$ số hạng ấy.

*Lời giải.* Với $Q_{zz} = -2qd^2$, tâm nằm ở $a = Q_{zz}/4p = -2qd^2/12qd = -d/6$, cách điện tích ở giữa một phần sáu khoảng $d$, về phía $-2q$. Kiểm lại: đối với $z = -d/6$, các điện tích nằm ở $7d/6$, $d/6$ và $-5d/6$, và $q\,(49 + 1)/36 - 2q \cdot 25/36 = 0$. Thế chính xác, tức tổng của ba thế điểm, là \qty{104.85}{V} ở trên, \qty{-119.83}{V} ở dưới và \qty{3.49}{V} ở bên cạnh. Đối với điện tích ở giữa, số hạng lưỡng cực cho \qty{107.85}{V}, \qty{-107.85}{V} và $0$: sai lệch $+2{,}9$ %, $-10$ % và toàn bộ giá trị. Thêm số hạng tứ cực đưa ba sai lệch về $-4{,}0$ %, $-4{,}0$ % và $+3{,}0$ %. Đối với tâm, riêng số hạng lưỡng cực đã cho \qty{101.00}{V}, \qty{-115.42}{V} và \qty{3.59}{V}, sai lệch $-3{,}7$ %, $-3{,}7$ % và $+2{,}8$ %.

*Kiểm tra.* Đối với tâm, tứ cực bằng không, nên thêm nó vào không thay đổi gì, và sai số còn lại là số hạng $\ell = 3$, cỡ $(d/r)^2 = 4$ %, đúng như ước lượng. Đối với điện tích ở giữa, số hạng tứ cực chỉ bù lại cho việc chọn gốc không khéo.
:::

Ví dụ này có một bài học cho mọi phép đo. Trường đo ở xa xác định mômen dẫn đầu. Mômen tiếp theo rút ra từ cùng số liệu ấy nói về gốc toạ độ nhiều ngang với nói về hệ điện tích, cho tới khi ta chọn gốc làm cho nó nhỏ nhất có thể.

::: check chk:mpl-expansion
1. Điện tích $q$ ở $(a, 0, 0)$ và $-q$ ở $(0, a, 0)$. Tìm $\mathbf{p}$ và $Q_{xy}$. $Q_{xy}$ có thay đổi khi bạn dời gốc toạ độ không?
2. Một vỏ cầu bán kính $b$ tích điện đều mang điện tích $Q$. Mômen lưỡng cực và mômen tứ cực của nó đối với tâm bằng bao nhiêu? Điều đó nói gì về trường của nó ở bên ngoài?
3. Vì sao có thể cho mômen lưỡng cực của một phân tử nước mà không cần nói gốc toạ độ, nhưng với một ion $\mathrm{OH}^-$ thì không?
:::
