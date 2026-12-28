---
title: Kí hiệu chỉ số
source: content/F4-mathematical-methods-for-physics-ii/12-tensors/01-tns-index.md
source_hash: "783669e5"
translator: agent
reviewed_by: ""
---

Hà Nội nằm ở vĩ độ $21{,}0^\circ$ bắc, và Trái Đất quay một vòng trong một ngày sao, với $\Omega = \qty{7.292e-5}{rad/s}$. Mặt đất ở đó chuyển động về phía đông với tốc độ $\Omega R\cos 21{,}0^\circ = \qty{434}{m/s}$, trong đó $R = \qty{6371}{km}$ là bán kính Trái Đất. Viết dưới dạng vectơ, đó là $\mathbf{v} = \boldsymbol{\Omega}\times\mathbf{r}$, và rôta của trường ấy là thứ làm các cơn bão xoáy. Những đồng nhất thức vectơ có hai tích có hướng, như rôta của $\boldsymbol{\Omega}\times\mathbf{r}$, có thể chứng minh bằng cách viết ra mọi thành phần, nhưng khối lượng tính toán tăng rất nhanh và che mất ý chính. Mục này viết các vectơ bằng chỉ số và thêm hai kí hiệu, $\delta_{ij}$ và $\varepsilon_{ijk}$. Với chúng, mỗi đồng nhất thức chỉ cần vài dòng.

## Chỉ số lặp

Viết các thành phần của $\mathbf{a}$ là $a_1$, $a_2$, $a_3$ thay cho $a_x$, $a_y$, $a_z$, và để $a_i$ chỉ một thành phần bất kì trong số đó. Tích vô hướng là một tổng theo ba thành phần, $\mathbf{a}\cdot\mathbf{b} = \sum_i a_ib_i$. Những tổng kiểu này xuất hiện ở khắp nơi, nên người ta bỏ dấu tổng đi. Một chỉ số xuất hiện hai lần trong một số hạng được lấy tổng từ 1 đến 3:
$$ \mathbf{a}\cdot\mathbf{b} = a_ib_i , \qquad \lvert\mathbf{a}\rvert^2 = a_ia_i , \qquad (\mathsf{A}\mathbf{b})_i = A_{ij}b_j . $$ {#eq:tns-summation}
Đó là quy ước tổng Einstein. Trong $A_{ij}b_j$, chỉ số $j$ được lấy tổng, và tên của nó không quan trọng (nó là một chỉ số câm): $A_{ik}b_k$ vẫn là tổng ấy. Chỉ số $i$ xuất hiện một lần. Nó là chỉ số tự do, lần lượt nhận từng giá trị 1, 2, 3, và trong mọi số hạng của một phương trình phải có cùng một chỉ số tự do. Một chỉ số không bao giờ xuất hiện ba lần trong một số hạng. Nếu hai tổng sắp dùng chung một tên, hãy đổi tên một trong hai trước.

Delta Kronecker là ma trận đơn vị viết bằng chỉ số:
$$ \delta_{ij} = \begin{cases} 1 , & i = j , \\ 0 , & i \ne j . \end{cases} $$ {#eq:tns-kronecker}
Lấy tổng với một vectơ, nó đổi chỉ số này thành chỉ số kia, $\delta_{ij}a_j = a_i$, vì chỉ còn lại số hạng có $j = i$. Vết của nó là $\delta_{ii} = 1 + 1 + 1 = 3$. Nó cũng xuất hiện từ đạo hàm. Viết $\partial_i$ thay cho $\partial/\partial x_i$. Khi đó $\partial_ix_j = \delta_{ij}$, vì $x_1$ thay đổi theo $x_1$ chứ không theo $x_2$ hay $x_3$. Vậy divergence của vectơ vị trí là $\nabla\cdot\mathbf{r} = \partial_ix_i = \delta_{ii} = 3$.

## Kí hiệu Levi-Civita

Tích có hướng cần thêm một kí hiệu thứ hai, có ba chỉ số:
$$ \varepsilon_{123} = \varepsilon_{231} = \varepsilon_{312} = 1 , \qquad \varepsilon_{132} = \varepsilon_{213} = \varepsilon_{321} = -1 , $$ {#eq:tns-levi}
và $\varepsilon_{ijk} = 0$ khi có hai chỉ số bằng nhau. Trong 27 phần tử của nó chỉ có sáu phần tử khác không. Ba thứ tự đọc 1, 2, 3 theo chiều vòng tròn cho $+1$, còn ba thứ tự đọc ngược vòng tròn cho $-1$ (@fig:tns-levi). Đổi chỗ hai chỉ số bất kì thì dấu đổi, còn dời cả ba chỉ số một bậc quanh vòng tròn thì dấu không đổi: $\varepsilon_{ijk} = \varepsilon_{jki} = -\varepsilon_{jik}$. Với kí hiệu này, tích có hướng và rôta là
$$ (\mathbf{a}\times\mathbf{b})_i = \varepsilon_{ijk}a_jb_k , \qquad (\nabla\times\mathbf{F})_i = \varepsilon_{ijk}\,\partial_jF_k . $$ {#eq:tns-cross}
Hãy kiểm tra thành phần thứ nhất. Tổng theo $j$ và $k$ có chín số hạng, nhưng chỉ $\varepsilon_{123}a_2b_3$ và $\varepsilon_{132}a_3b_2$ khác không, và chúng cho $a_2b_3 - a_3b_2$, đúng thành phần $x$ đã gặp ở F3. Tích hỗn hợp của ba vectơ, tức thể tích của hình hộp dựng trên chúng, là $\mathbf{a}\cdot(\mathbf{b}\times\mathbf{c}) = \varepsilon_{ijk}a_ib_jc_k$. Nó không đổi khi ba vectơ dời vòng quanh vòng tròn, và đổi dấu khi hai vectơ đổi chỗ cho nhau.

::: figure fig:tns-levi {fig=f4-12-levi width=1}
Kí hiệu Levi-Civita và một tích có hướng. (a) Các chỉ số 1, 2, 3 trên một vòng tròn. Đọc quanh vòng tròn theo chiều mũi tên cho $\varepsilon = +1$ (123, 231, 312), đọc ngược chiều cho $-1$ (132, 213, 321). (b) Trái Đất quay với $\boldsymbol{\Omega}$ quanh trục của nó, và một điểm $\mathbf{r}$ ở vĩ độ $21{,}0^\circ$. Vận tốc của điểm ấy, $\mathbf{v} = \boldsymbol{\Omega}\times\mathbf{r}$, hướng về phía đông, đi vào trang giấy, với độ lớn \qty{434}{m/s}.
:::

Xét mặt đất ở Hà Nội. Đặt trục $x_3$ dọc theo trục Trái Đất và điểm đang xét nằm trong mặt phẳng $x_1x_3$, $\mathbf{r} = R(\cos\lambda, 0, \sin\lambda)$ với $\lambda = 21{,}0^\circ$. Chỉ có $\Omega_3 = \Omega$ khác không, nên $v_i = \varepsilon_{i3k}\Omega r_k$. Với $i = 1$, số hạng duy nhất còn lại là $\varepsilon_{132}\Omega r_2 = 0$. Với $i = 2$, đó là $\varepsilon_{231}\Omega r_1 = \Omega R\cos\lambda = \qty{434}{m/s}$. Với $i = 3$, số hạng nào cũng có hai chỉ số bằng nhau. Mặt đất chuyển động dọc theo $x_2$, tức là về phía đông, đúng như phải thế.

## Hai kí hiệu Levi-Civita

Tích của hai tích có hướng mang theo hai kí hiệu $\varepsilon$. Khi chúng có chung một chỉ số, tích của chúng rút gọn thành các delta:
$$ \varepsilon_{ijk}\,\varepsilon_{ilm} = \delta_{jl}\,\delta_{km} - \delta_{jm}\,\delta_{kl} . $$ {#eq:tns-eps-delta}
Ở đây $i$ được lấy tổng, còn $j$, $k$, $l$, $m$ là chỉ số tự do. Xét từng trường hợp là chứng minh được. Để một số hạng của vế trái khác không, $j$ và $k$ phải khác nhau và là hai giá trị khác $i$, và $l$ với $m$ cũng vậy. Vậy hoặc $l = j$ và $m = k$, khi đó hai kí hiệu bằng nhau và tích bằng $+1$, hoặc $l = k$ và $m = j$, khi đó chúng trái dấu và tích bằng $-1$. Vế phải cho đúng $+1$, $-1$ hoặc $0$ trong cùng các trường hợp ấy. Chỉ một giá trị của $i$ đóng góp, vì $j$ và $k$ đã xác định nó.

Từ đó suy ra ngay hai kết quả. Kết quả thứ nhất là quy tắc cho tích có hướng kép. Đưa $k$ lên đầu kí hiệu thứ nhất, việc này giữ nguyên dấu của nó, rồi dùng @eq:tns-eps-delta:
$$ [\mathbf{a}\times(\mathbf{b}\times\mathbf{c})]_i = \varepsilon_{kij}\,\varepsilon_{klm}\,a_jb_lc_m = (\delta_{il}\delta_{jm} - \delta_{im}\delta_{jl})\,a_jb_lc_m = b_i\,(\mathbf{a}\cdot\mathbf{c}) - c_i\,(\mathbf{a}\cdot\mathbf{b}) . $$ {#eq:tns-bac-cab}
Kết quả thứ hai là rôta của một chuyển động quay như vật rắn, trường $\mathbf{v} = \boldsymbol{\Omega}\times\mathbf{r}$ của mặt đất hay của một chiếc mâm quay. Với $\boldsymbol{\Omega}$ không đổi và $\partial_jx_m = \delta_{jm}$,
$$ (\nabla\times\mathbf{v})_i = \varepsilon_{kij}\,\partial_j(\varepsilon_{klm}\Omega_lx_m) = (\delta_{il}\delta_{jm} - \delta_{im}\delta_{jl})\,\Omega_l\,\delta_{jm} = 3\Omega_i - \Omega_i = 2\Omega_i . $$ {#eq:tns-curl-rigid}
Rôta của một chuyển động quay như vật rắn bằng hai lần vận tốc góc của nó, tại mọi điểm. Không khí đứng yên trên mặt đất quay cùng Trái Đất, nên nó mang rôta $2\boldsymbol{\Omega}$. Phần thẳng đứng của rôta ấy, $2\Omega\sin\lambda$, là độ xoáy ban đầu của một cơn bão: \qty{5.23e-5}{1/s} ở Hà Nội, bằng không ở xích đạo, và lớn nhất ở hai cực. Một cơn bão hút không khí từ một vùng rộng vào và dồn độ xoáy này lại. Gần xích đạo có rất ít độ xoáy để dồn, và bão hầu như không bao giờ hình thành trong khoảng $5^\circ$ quanh xích đạo.

::: example ex:tns-light (Ánh sáng từ các phương trình Maxwell)
Trong chân không, không có điện tích và dòng điện, các phương trình Maxwell là $\nabla\cdot\mathbf{E} = 0$, $\nabla\times\mathbf{E} = -\partial\mathbf{B}/\partial t$, $\nabla\cdot\mathbf{B} = 0$ và $\nabla\times\mathbf{B} = \mu_0\varepsilon_0\,\partial\mathbf{E}/\partial t$. Chứng minh rằng mỗi thành phần của $\mathbf{E}$ tuân theo một phương trình sóng, và tìm tốc độ của sóng từ $\mu_0 = \qty{1.25664e-6}{N/A^2}$ và $\varepsilon_0 = \qty{8.85419e-12}{C^2/(N m^2)}$.

*Ước lượng.* Tích $\mu_0\varepsilon_0$ vào khoảng $1{,}3\times 10^{-6}\times 9\times 10^{-12}$, cỡ $1{,}1\times 10^{-17}$, và căn bậc hai của nó gần $3{,}3\times 10^{-9}$. Nếu tốc độ là nghịch đảo của số đó thì nó vào khoảng \qty{3e8}{m/s}.

*Lời giải.* Lấy rôta của phương trình thứ hai. Đạo hàm theo thời gian và rôta tác dụng lên những biến khác nhau, nên có thể đổi thứ tự của chúng:
$$ \nabla\times(\nabla\times\mathbf{E}) = -\frac{\partial}{\partial t}\,\nabla\times\mathbf{B} = -\mu_0\varepsilon_0\,\frac{\partial^2\mathbf{E}}{\partial t^2} . $$
Viết bằng chỉ số, theo @eq:tns-cross và @eq:tns-eps-delta, vế trái là
$$ \varepsilon_{kij}\,\partial_j(\varepsilon_{klm}\,\partial_lE_m) = (\delta_{il}\delta_{jm} - \delta_{im}\delta_{jl})\,\partial_j\partial_lE_m = \partial_i(\partial_mE_m) - \partial_j\partial_jE_i , $$
tức là $\nabla\times(\nabla\times\mathbf{E}) = \nabla(\nabla\cdot\mathbf{E}) - \nabla^2\mathbf{E}$. Số hạng đầu bằng không, vì $\nabla\cdot\mathbf{E} = 0$. Vậy
$$ \nabla^2E_i = \mu_0\varepsilon_0\,\frac{\partial^2E_i}{\partial t^2} , \qquad c = \frac{1}{\sqrt{\mu_0\varepsilon_0}} = \frac{1}{\sqrt{\qty{1.25664e-6}{N/A^2}\times\qty{8.85419e-12}{C^2/(N m^2)}}} = \qty{2.9979e8}{m/s} . $$
Mỗi thành phần của trường tuân theo phương trình sóng @eq:pde-wave của Chương 6, trong ba chiều, với tốc độ này.

*Kiểm tra.* Về đơn vị: \unit{N/A^2} nhân \unit{C^2/(N m^2)} là \unit{C^2/(A^2 m^2)}, và với $\unit{C} = \unit{A s}$ thì đó là \unit{s^2/m^2}, nên $1/\sqrt{\mu_0\varepsilon_0}$ là một tốc độ. Con số này là tốc độ ánh sáng. Maxwell tìm ra nó năm 1864 từ hai hằng số của điện và từ, đo được trên bàn thí nghiệm, trước khi có ai biết ánh sáng là một sóng của trường. Phép chứng minh không cần viết ra một thành phần nào.
:::

::: check chk:tns-index
1. Tính $\delta_{ij}\delta_{ij}$ và $\delta_{ij}a_ib_j$.
2. Những biểu thức nào sau đây viết đúng: $a_ib_ic_i$, $a_iT_{ij}$, $a_i + b_j$, $T_{ij}b_j + c_i$?
3. Dùng @eq:tns-levi để tính $\varepsilon_{ijk}\varepsilon_{ijk}$, tổng bình phương của cả 27 phần tử.
:::
