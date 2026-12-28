---
title: Tenxơ quán tính
source: content/F4-mathematical-methods-for-physics-ii/12-tensors/03-tns-inertia.md
source_hash: "86adf6bb"
translator: agent
reviewed_by: ""
---

Một bánh ô tô có thể làm vô lăng rung khi xe chạy nhanh, dù khối tâm của nó nằm đúng trên trục. Thợ lốp quay bánh xe trên máy rồi kẹp những quả chì nhỏ vào cả hai mép vành, một quả phía trong và một quả phía ngoài, chứ không phải chỉ một quả. Quả thứ hai cần đến vì một vật quay quanh một trục có thể có mômen động lượng chĩa lệch khỏi trục ấy. Khi đó ổ trục phải xoay mômen động lượng theo bánh xe, và lực đẩy mà ổ trục cần lặp lại theo tốc độ quay của bánh. Mục này tìm bảng số nối mômen động lượng với chuyển động quay, chỉ ra khi nào hai vectơ ấy cùng hướng, và cho mômen quán tính đối với một trục bất kì.

## Mômen động lượng tính từ chuyển động quay

Cho một vật rắn quay với vận tốc góc $\boldsymbol{\omega}$ quanh một điểm cố định, lấy làm gốc tọa độ. Một mẩu khối lượng $m$ ở $\mathbf{r}$ chuyển động với $\mathbf{v} = \boldsymbol{\omega}\times\mathbf{r}$, và vật có mômen động lượng $\mathbf{L} = \sum m\,\mathbf{r}\times(\boldsymbol{\omega}\times\mathbf{r})$, lấy tổng trên mọi mẩu. Viết theo chỉ số, với @eq:tns-cross và @eq:tns-eps-delta,
$$ L_i = \sum m\,\varepsilon_{kij}\,\varepsilon_{klm}\,x_j\,\omega_l\,x_m = \sum m\,(\delta_{il}\delta_{jm} - \delta_{im}\delta_{jl})\,x_jx_m\,\omega_l = \sum m\,(r^2\omega_i - x_ix_l\,\omega_l) . $$
Mỗi số hạng là một số cố định của vật nhân với một thành phần của $\boldsymbol{\omega}$, nên
$$ L_i = I_{ij}\,\omega_j , \qquad I_{ij} = \sum m\,(r^2\,\delta_{ij} - x_ix_j) . $$ {#eq:tns-inertia}
Với một vật có khối lượng phân bố liên tục, tổng trở thành tích phân theo $\mathrm{d}m$. Các phần tử trên đường chéo, như $I_{11} = \sum m\,(x_2^2 + x_3^2)$, là mômen quán tính đối với ba trục. Các phần tử còn lại, như $I_{12} = -\sum m\,x_1x_2$, là các tích quán tính mang dấu trừ. Bảng này đối xứng, $I_{ij} = I_{ji}$. Nó nối hai vectơ bằng một định luật đúng trong mọi hệ trục, nên theo @sec:tns-rotations nó là một tenxơ: tenxơ quán tính $\mathsf{I}$. Ở F3, Chương 11, nó đã xuất hiện dưới dạng một ma trận $2\times 2$ cho một tấm phẳng. Ở đây nó có đủ chín phần tử.

## Mômen động lượng lệch khỏi trục

Lấy một quả tạ đôi gồm hai quả cầu \qty{0.50}{kg} ở hai đầu một thanh nhẹ dài \qty{0.40}{m}, gắn ở điểm giữa vào một trục quay nghiêng $30^\circ$ so với thanh. Trục quay với $\omega = \qty{10}{rad/s}$ (@fig:tns-dumbbell). Đặt $x_3$ dọc theo trục quay, và ở thời điểm đang xét thanh nằm trong mặt phẳng $x_1x_3$. Hai quả cầu ở $\pm\mathbf{r}$ với $\mathbf{r} = \qty{0.20}{m}\times(\sin 30^\circ, 0, \cos 30^\circ) = (0{,}100; 0; 0{,}173)$, tính bằng mét. Theo @eq:tns-inertia, với $r^2 = \qty{0.040}{m^2}$ và tính cả hai quả cầu,
$$ \mathsf{I} = 2\times\qty{0.50}{kg}\times\begin{pmatrix} 0.040 - 0.010 & 0 & -0.0173 \\ 0 & 0.040 & 0 \\ -0.0173 & 0 & 0.040 - 0.030 \end{pmatrix}\unit{m^2} = \begin{pmatrix} 0.0300 & 0 & -0.0173 \\ 0 & 0.0400 & 0 \\ -0.0173 & 0 & 0.0100 \end{pmatrix}\unit{kg m^2} . $$
Với $\boldsymbol{\omega} = (0, 0, 10)$ tính bằng radian trên giây, $\mathbf{L} = \mathsf{I}\boldsymbol{\omega} = (-0{,}173; 0; 0{,}100)$, tính bằng \unit{kg m^2/s}. Nó có độ lớn $\qty{0.200}{kg m^2/s}$ và chĩa lệch $60^\circ$ so với trục quay, vuông góc với thanh. Khi thanh quay, $\mathbf{L}$ quay theo nó quanh trục, và phần vuông góc với trục, \qty{0.173}{kg m^2/s}, đổi hướng với tốc độ $\omega$. Muốn vậy cần mômen lực $\omega\times\qty{0.173}{kg m^2/s} = \qty{1.73}{N m}$, và ổ trục phải cung cấp nó. Với hai ổ trục cách nhau \qty{30}{cm}, mỗi ổ đẩy ngang với \qty{5.8}{N}, một lực đẩy quay một vòng sau mỗi vòng quay của trục. Đó chính là sự rung của một bánh xe chưa được cân bằng. Mômen động lượng chỉ nằm dọc theo trục quay với những trục đặc biệt.

::: figure fig:tns-dumbbell {fig=f4-12-dumbbell width=0.8}
Một quả tạ đôi gồm hai quả cầu \qty{0.50}{kg}, dài \qty{0.40}{m}, gắn nghiêng $30^\circ$ vào một trục quay với \qty{10}{rad/s}. Mômen động lượng $\mathbf{L}$, bằng \qty{0.200}{kg m^2/s}, vuông góc với thanh và lệch $60^\circ$ so với vận tốc góc $\boldsymbol{\omega}$. Khi quả tạ quay, $\mathbf{L}$ quét một mặt nón quanh trục (nét chấm), và ổ trục phải đẩy với các lực $\mathbf{F}$ để xoay nó.
:::

## Các trục chính

Mômen động lượng nằm dọc theo trục quay khi $\mathsf{I}\boldsymbol{\omega} = \lambda\boldsymbol{\omega}$ với một số $\lambda$ nào đó. Đó là bài toán giá trị riêng của F3, Chương 11. Một bảng đối xứng có ba giá trị riêng thực và ba vectơ riêng vuông góc với nhau từng đôi một (math3:A1). Ba hướng vuông góc với nhau mà dọc theo chúng một tenxơ đối xứng tác dụng như một số bình thường là **các trục chính của tenxơ**. Với tenxơ quán tính, đó là các trục quán tính chính, và các giá trị riêng $I_1$, $I_2$, $I_3$ là các mômen quán tính chính. Trong hệ trục dọc theo chúng, bảng có dạng đường chéo:
$$ \mathsf{I} = \begin{pmatrix} I_1 & 0 & 0 \\ 0 & I_2 & 0 \\ 0 & 0 & I_3 \end{pmatrix} , \qquad \mathbf{L} = (I_1\omega_1, I_2\omega_2, I_3\omega_3) . $$ {#eq:tns-principal}
Quay dọc theo một trục chính thì $\mathbf{L}$ nằm dọc theo trục ấy. Quay theo một hướng nằm giữa hai trục có mômen khác nhau thì $\mathbf{L}$ ngả về phía trục có mômen lớn hơn (@fig:tns-spin).

Tính đối xứng của vật cho biết các trục chính nằm ở đâu. Lấy một khối hộp đồng chất có các cạnh dọc theo các trục và tâm ở gốc tọa độ. Ứng với mỗi mẩu ở $(x_1, x_2, x_3)$ có một mẩu ở $(-x_1, x_2, x_3)$, nên $\sum m\,x_1x_2 = 0$, và mọi tích khác cũng vậy. Bảng có dạng đường chéo trong hệ trục dọc theo các cạnh, và đó là các trục chính. Với các cạnh $a$, $b$, $c$ dọc theo $x_1$, $x_2$, $x_3$, tích phân của $x_2^2$ trên khối hộp bằng $mb^2/12$, nên
$$ I_1 = \frac{m(b^2 + c^2)}{12} , \qquad I_2 = \frac{m(a^2 + c^2)}{12} , \qquad I_3 = \frac{m(a^2 + b^2)}{12} . $$ {#eq:tns-box}
Với quả tạ đôi, một trục chính là chính cái thanh, với $I = 0$, còn hai trục kia là hai hướng bất kì vuông góc với nhau và với thanh, với $I = \qty{0.040}{kg m^2}$. Trục quay nghiêng $30^\circ$ không phải trục nào trong số đó. Để cân bằng một bánh xe, người thợ thêm các quả chì cho tới khi trục quay trở thành một trục chính đi qua khối tâm.

::: figure fig:tns-spin {fig=f4-12-spin width=1 interactive=tns-spin}
Chiếc điện thoại của @fig:tns-opening quay quanh các trục nằm trong mặt phẳng màn hình, với $\omega = \qty{10}{rad/s}$. (a) Quay dọc theo cạnh dài, một trục chính: $\mathbf{L}$ nằm dọc theo $\boldsymbol{\omega}$. (b) Quay dọc theo đường chéo của mặt, lệch $25{,}9^\circ$ so với cạnh dài: $\mathbf{L}$ chĩa lệch $63{,}9^\circ$ so với cạnh dài, tức lệch $38{,}0^\circ$ so với trục quay, ngả về phía cạnh ngắn, trục có mômen lớn hơn. Trong hình động, hãy xoay $\boldsymbol{\omega}$ trong mặt phẳng màn hình: $\mathbf{L}$ chỉ trùng hướng với nó khi nó nằm dọc theo một trong hai cạnh.
:::

## Mômen quán tính đối với một trục bất kì

Treo trên hai sợi chỉ, chiếc điện thoại xoắn quanh một trục thẳng đứng, có vectơ đơn vị $\hat{\mathbf{n}}$. Mômen quán tính của nó đối với trục ấy là tổng của từng khối lượng nhân với bình phương khoảng cách từ nó tới trục, $\sum m\,(r^2 - (\hat{\mathbf{n}}\cdot\mathbf{r})^2)$. Vì $r^2 = r^2\,n_in_i$, ta được
$$ I_{\hat{n}} = \sum m\,(r^2\,n_in_j\,\delta_{ij} - n_ix_i\,x_jn_j) = n_i\,I_{ij}\,n_j = \hat{\mathbf{n}}\cdot\mathsf{I}\,\hat{\mathbf{n}} . $$ {#eq:tns-moment-axis}
Trong hệ các trục chính, nó có dạng $I_{\hat{n}} = I_1n_1^2 + I_2n_2^2 + I_3n_3^2$. Đây chính là mômen đối với trục $x'_1$ của một hệ trục đã xoay bất kì, tức $I'_{11}$ trong @eq:tns-tensor-rule, vì hàng đầu tiên của $\mathsf{R}$ là $\hat{\mathbf{n}}$. Mômen đối với một trục nghiêng là trung bình có trọng số của các mômen chính, với trọng số là bình phương các côsin chứ không phải các góc.

Quy tắc này có một hình ảnh. Theo mỗi hướng $\hat{\mathbf{n}}$ từ tâm, đánh dấu điểm cách tâm $1/\sqrt{I_{\hat{n}}}$. Các điểm ấy nằm trên mặt $x_iI_{ij}x_j = 1$, một elipxoit có các trục dọc theo các trục chính, gọi là elipxoit quán tính (@fig:tns-ellipse). Nó dài nhất theo trục có mômen nhỏ nhất. Với chiếc điện thoại, một tấm mỏng, mặt cắt của elipxoit theo mặt màn hình có hai trục với tỉ số $\sqrt{I_2/I_1} = 2{,}05$, gần bằng tỉ số $2{,}06$ của hai cạnh điện thoại.

::: figure fig:tns-ellipse {fig=f4-12-ellipse width=0.8}
Elip quán tính của chiếc điện thoại trong mặt phẳng màn hình, tức mặt cắt của elipxoit $x_iI_{ij}x_j = 1$, vẽ chồng lên đường viền của điện thoại. Theo mỗi trục qua tâm, bán kính của nó bằng $1/\sqrt{I_{\hat{n}}}$: dài nhất dọc theo cạnh dài, nơi mômen nhỏ nhất, và ngắn hơn $2{,}05$ lần dọc theo cạnh ngắn. Dọc theo đường chéo của mặt, bán kính bằng $1/\sqrt{\qty{1.19e-4}{kg m^2}}$, nên nó cho mômen của @ex:tns-phone.
:::

::: example ex:tns-phone (Quán tính của một chiếc điện thoại)
Coi chiếc điện thoại của @fig:tns-opening là một khối hộp đồng chất \qty{171}{g}, kích thước \qty{147.6}{mm} × \qty{71.6}{mm} × \qty{7.8}{mm}. Tìm tenxơ quán tính của nó đối với tâm, mômen của nó đối với đường chéo của mặt, và chu kì dao động xoắn quanh đường chéo ấy khi treo trên hai sợi chỉ cách nhau \qty{6.0}{cm} và dài \qty{50}{cm}.

*Ước lượng.* Đường chéo lệch $26^\circ$ so với cạnh dài, và $\cos^2 26^\circ$ vào khoảng $0{,}8$. Vậy mômen đối với đường chéo vào khoảng $0{,}8$ mômen nhỏ cộng $0{,}2$ mômen lớn, thấp hơn hẳn trung bình cộng của hai mômen.

*Lời giải.* Với $a$, $b$, $c$ dọc theo $x_1$, $x_2$, $x_3$, @eq:tns-box cho
$$ I_1 = \frac{\qty{0.171}{kg}\times(0.0716^2 + 0.0078^2)\,\unit{m^2}}{12} = \qty{7.39e-5}{kg m^2} , \qquad I_2 = \qty{3.11e-4}{kg m^2} , \qquad I_3 = \qty{3.84e-4}{kg m^2} , $$
còn các phần tử ngoài đường chéo bằng không. Đường chéo của mặt là $\hat{\mathbf{n}} = (a, b, 0)/\sqrt{a^2 + b^2} = (0{,}900; 0{,}436; 0)$, lệch $25{,}9^\circ$ so với cạnh dài, với $n_1^2 = 0{,}810$ và $n_2^2 = 0{,}190$. Theo @eq:tns-moment-axis
$$ I_{\hat{n}} = 0.810\times\qty{7.39e-5}{kg m^2} + 0.190\times\qty{3.11e-4}{kg m^2} = \qty{1.19e-4}{kg m^2} . $$
Trên hai sợi chỉ, chu kì là
$$ T = \frac{4\pi}{d}\sqrt{\frac{I_{\hat{n}}\,\ell}{mg}} = \frac{4\pi}{\qty{0.060}{m}}\sqrt{\frac{\qty{1.19e-4}{kg m^2}\times\qty{0.50}{m}}{\qty{0.171}{kg}\times\qty{9.81}{m/s^2}}} = \qty{1.25}{s} , $$
đúng chu kì ở phần mở đầu.

*Kiểm tra.* Xoay hệ trục trong mặt phẳng màn hình một góc $25{,}9^\circ$, để $x'_1$ chạy dọc theo đường chéo. Theo @eq:tns-tensor-rule, bảng trong hệ trục mới có $I'_{11} = \qty{1.19e-4}{kg m^2}$, $I'_{22} = \qty{2.66e-4}{kg m^2}$ và $I'_{12} = \qty{9.32e-5}{kg m^2}$, còn $I'_{33}$ không đổi. Phần tử đầu tiên chính là mômen tìm được ở trên. Vết của khối $2\times 2$ trong mặt phẳng màn hình, $\qty{3.85e-4}{kg m^2}$, bằng $I_1 + I_2$. Đường chéo nối một góc với góc đối diện của khối hộp chỉ nghiêng ra khỏi mặt màn hình $2{,}7^\circ$, và mômen đối với nó, \qty{1.20e-4}{kg m^2}, gần như bằng mômen trên. Chu kì tỉ lệ với $\sqrt{I}$, và đơn vị của $\sqrt{\unit{kg m^2}\,\unit{m}/(\unit{kg}\,\unit{m/s^2})}/\unit{m}$ là giây.
:::

::: check chk:tns-inertia
1. Từ @eq:tns-inertia, hãy chứng tỏ rằng vết của $\mathsf{I}$ bằng $2\sum m\,r^2$, và do đó như nhau trong mọi hệ trục.
2. Trong @fig:tns-spin, $\boldsymbol{\omega}$ nằm ở giữa, lệch $45^\circ$ so với cả cạnh dài lẫn cạnh ngắn của điện thoại. $\mathbf{L}$ gần cạnh dài hơn hay gần cạnh ngắn hơn?
3. Một thanh mảnh nằm dọc theo $x_1$. Những phần tử nào của tenxơ quán tính của nó đối với tâm bằng không?
:::
