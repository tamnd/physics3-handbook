---
title: Các phương trình trong môi trường vật chất
source: content/E1-electricity-and-magnetism/12-maxwell-equations/04-mxw-matter.md
source_hash: "39bb3dfd"
translator: agent:m1ch12
reviewed_by: ""
---

Một cốc nước dường như không mang điện. Thế nhưng nó chứa đầy electron và hạt nhân, và điện trường làm chúng dịch đi một chút. Các phương trình của @sec:mxw-equations cũng đúng bên trong nước, nhưng ở đó $\rho$ và $\mathbf{J}$ phải tính đến mọi điện tích này. Không ai theo dõi được từng điện tích một. Trong mục này, chúng ta giấu các [điện tích liên kết]{.idx} vào hai trường mới, $\mathbf{D}$ và $\mathbf{H}$. Khi đó các phương trình chỉ còn điện tích tự do và dòng điện tự do, là những thứ ta điều khiển và đo được.

## Điện tích liên kết và dòng điện phân cực

Chương 5 mô tả một điện môi bằng vectơ phân cực $\mathbf{P}$ của nó, tức mômen lưỡng cực trên một đơn vị thể tích (@def:cap-polarization). Khi một điện trường làm phân cực một tấm điện môi, các điện tích trong mỗi phân tử dịch đi một chút, và điện tích liên kết $\sigma_\mathrm{b} = \mathbf{P}\cdot\hat{\mathbf{n}}$ xuất hiện trên mỗi mặt (@eq:cap-bound). Cách đếm này cũng dùng được cho mọi mặt kín trong chất. Nếu $\mathbf{P}$ như nhau ở mọi nơi, các điện tích liên kết của các phân tử cạnh nhau triệt tiêu nhau ở bên trong, và điện tích chỉ còn lại trên các mặt. Ở nơi $\mathbf{P}$ thay đổi từ chỗ này sang chỗ khác, chúng không triệt tiêu nhau, như @fig:mxw-bound-density cho thấy.

::: figure fig:mxw-bound-density {fig=e1-12-bound-density width=1}
Một tấm bị phân cực được chia thành bốn ô. Mỗi ô có điện tích liên kết $-P$ trên một đơn vị diện tích ở mặt trái và $+P$ ở mặt phải, và mỗi dấu ứng với một đơn vị. (a) Với $\mathbf{P}$ đều, các điện tích trên các mặt bên trong triệt tiêu nhau. (b) Với $\mathbf{P}$ tăng dần sang phải, mỗi mặt bên trong giữ một điện tích âm: $\rho_\mathrm{b} = -\nabla\cdot\mathbf{P}$ âm ở nơi $\mathbf{P}$ tăng. Tổng vẫn bằng không.
:::

::: derivation der:mxw-bound-density (Mật độ điện tích liên kết và dòng điện phân cực)
Trong một thể tích còn lại bao nhiêu điện tích? Trong lúc vectơ phân cực tăng từ không đến $\mathbf{P}$, điện tích liên kết $\mathbf{P}\cdot\mathrm{d}\mathbf{A}$ đi qua mỗi mảnh nhỏ $\mathrm{d}\mathbf{A}$ của một mặt, như trên mặt của tấm điện môi ở Chương 5. Vậy điện tích liên kết đi ra khỏi một mặt kín $S$ là $\oint_S \mathbf{P}\cdot\mathrm{d}\mathbf{A}$. Lúc đầu thể tích $V$ bên trong trung hòa, nên điện tích liên kết còn lại trong nó là
$$ Q_\mathrm{b} = -\oint_S \mathbf{P}\cdot\mathrm{d}\mathbf{A} = -\int_V \nabla\cdot\mathbf{P}\,\mathrm{d}V , $$
theo định lí divergence. Điều này đúng với mọi thể tích, nên mật độ điện tích liên kết là
$$ \rho_\mathrm{b} = -\nabla\cdot\mathbf{P} . $$ {#eq:mxw-bound-density}
Bây giờ cho $\mathbf{P}$ thay đổi theo thời gian. Mỗi giây có điện tích liên kết $(\partial\mathbf{P}/\partial t)\cdot\mathrm{d}\mathbf{A}$ đi qua $\mathrm{d}\mathbf{A}$, nên điện tích liên kết chuyển động là một dòng điện với mật độ
$$ \mathbf{J}_\mathrm{p} = \frac{\partial\mathbf{P}}{\partial t} . $$ {#eq:mxw-polarization-current}
Kiểm tra lại bằng @eq:mxw-continuity: $\partial\rho_\mathrm{b}/\partial t = -\nabla\cdot(\partial\mathbf{P}/\partial t) = -\nabla\cdot\mathbf{J}_\mathrm{p}$. Điện tích liên kết được bảo toàn.
:::

$\mathbf{J}_\mathrm{p}$ là **dòng điện phân cực**. Nó là một dòng điện tích thật: mỗi điện tích trong mỗi phân tử dời đi một đoạn ngắn, và nhiều phân tử cùng nhau mang một dòng điện, như @fig:mxw-polarization-current cho thấy. Nó không thể chạy lâu theo một chiều, vì các điện tích vẫn ở trong phân tử của chúng. Trong điện trường xoay chiều, nó chạy qua chạy lại, và trong điện môi của một tụ điện ở mạch xoay chiều lúc nào cũng có nó.

::: figure fig:mxw-polarization-current {fig=e1-12-pol-current width=1}
Một điện môi giữa hai bản của một tụ điện đang tích điện. (a) Các phân tử là các lưỡng cực, và mỗi phân tử giãn thêm một chút trong lúc điện trường tăng. (b) Điện tích liên kết trên các mặt của tấm điện môi tăng lên, và các điện tích chuyển động bên trong mang dòng điện phân cực $\partial\mathbf{P}/\partial t$ qua mọi mặt phẳng trong tấm.
:::

Trong vật liệu từ cũng có các [dòng điện liên kết]{.idx}. Chương 9 mô tả một chất bị từ hóa bằng vectơ từ hóa $\mathbf{M}$ của nó, tức mômen từ trên một đơn vị thể tích. Chương đó cũng chỉ ra rằng các vòng dòng điện nguyên tử của nó tác dụng lên từ trường như một dòng điện với mật độ $\nabla\times\mathbf{M}$. [Divergence của một rôta]{.idx key="divergence!của một rôta"} bằng không (@eq:mxw-div-curl), nên dòng điện này không đưa điện tích vào hay ra khỏi vùng nào. @fig:mxw-mag-current cho thấy dòng điện này chạy ở đâu trong một thanh bị từ hóa đều: các vòng nguyên tử triệt tiêu nhau ở bên trong, và một dòng điện còn lại trên bề mặt.

::: figure fig:mxw-mag-current {fig=e1-12-mag-current width=1}
Dòng điện liên kết của một thanh bị từ hóa. (a) Trong một mặt cắt ngang, với $\mathbf{M}$ hướng ra khỏi trang, các dòng điện nguyên tử của những ô cạnh nhau chạy ngược chiều nhau dọc theo mỗi cạnh bên trong và triệt tiêu nhau. Quanh mép thì không có gì triệt tiêu. (b) Thanh nhìn từ bên cạnh: dòng điện liên kết chạy quanh bề mặt của nó, như dòng điện của một ống dây. Bên trong một $\mathbf{M}$ đều, rôta bằng không.
:::

## Điện tích tự do và các trường D và H

Bây giờ ta có thể phân loại các điện tích. Tách mỗi mật độ thành một phần tự do và một phần liên kết:
$$ \rho = \rho_\mathrm{f} - \nabla\cdot\mathbf{P} , \qquad \mathbf{J} = \mathbf{J}_\mathrm{f} + \frac{\partial\mathbf{P}}{\partial t} + \nabla\times\mathbf{M} . $$
Ở đây $\rho_\mathrm{f}$ và $\mathbf{J}_\mathrm{f}$ là các điện tích và dòng điện mà ta đưa vào: điện tích trên các bản, dòng điện trong dây dẫn, các ion trôi trong nước muối.

::: derivation der:mxw-matter (Các phương trình Maxwell trong môi trường vật chất)
Thay $\rho$ vào định luật Gauss, @eq:mxw-diff-gauss, và nhân với $\varepsilon_0$:
$$ \nabla\cdot(\varepsilon_0\mathbf{E}) = \rho_\mathrm{f} - \nabla\cdot\mathbf{P} , \qquad \text{so} \qquad \nabla\cdot(\varepsilon_0\mathbf{E} + \mathbf{P}) = \rho_\mathrm{f} . $$
Trường trong ngoặc là [vectơ cảm ứng điện]{.idx} $\mathbf{D} = \varepsilon_0\mathbf{E} + \mathbf{P}$ của Chương 5 (@def:cap-displacement). Thay $\mathbf{J}$ vào định luật Ampère-Maxwell, @eq:mxw-diff-ampere, và chia cho $\mu_0$:
$$ \nabla\times\frac{\mathbf{B}}{\mu_0} = \mathbf{J}_\mathrm{f} + \frac{\partial\mathbf{P}}{\partial t} + \nabla\times\mathbf{M} + \varepsilon_0\frac{\partial\mathbf{E}}{\partial t} . $$
Chuyển $\nabla\times\mathbf{M}$ sang vế trái, và gộp hai đạo hàm theo thời gian thành $\partial\mathbf{D}/\partial t$:
$$ \nabla\times\left(\frac{\mathbf{B}}{\mu_0} - \mathbf{M}\right) = \mathbf{J}_\mathrm{f} + \frac{\partial\mathbf{D}}{\partial t} . $$
Trường trong ngoặc là $\mathbf{H} = \mathbf{B}/\mu_0 - \mathbf{M}$, mà Chương 9 đưa ra. Hai phương trình còn lại không chứa điện tích và dòng điện, nên chúng không đổi.
:::

::: lean der:mxw-matter
Lean kiểm tra phép suy ra này với $\varepsilon_0 \ne 0$ và $\mu_0 \ne 0$, với phép lấy divergence, phép lấy curl và đạo hàm theo thời gian là các ánh xạ tuyến tính bất kì. Nó lấy $\rho = \rho_\mathrm{f} - \nabla\cdot\mathbf{P}$ và $\mathbf{J} = \mathbf{J}_\mathrm{f} + \partial\mathbf{P}/\partial t + \nabla\times\mathbf{M}$. Nó chỉ ra rằng định luật Gauss đúng khi và chỉ khi $\nabla\cdot\mathbf{D} = \rho_\mathrm{f}$, và định luật Ampère-Maxwell đúng khi và chỉ khi $\nabla\times\mathbf{H} = \mathbf{J}_\mathrm{f} + \partial\mathbf{D}/\partial t$. Chứng minh chỉ dùng tính tuyến tính của ba phép toán.
:::

Trong môi trường vật chất, các phương trình Maxwell là
$$ \nabla\cdot\mathbf{D} = \rho_\mathrm{f} , $$ {#eq:mxw-matter-gauss}
$$ \nabla\times\mathbf{H} = \mathbf{J}_\mathrm{f} + \frac{\partial\mathbf{D}}{\partial t} , $$ {#eq:mxw-matter-ampere}
cùng với $\nabla\cdot\mathbf{B} = 0$ và $\nabla\times\mathbf{E} = -\partial\mathbf{B}/\partial t$ như trước. Phương trình thứ nhất là dạng vi phân của định luật Gauss cho $\mathbf{D}$ ở Chương 5, @eq:cap-gauss-d. Chúng không phải là các định luật mới. Chúng vẫn là bốn phương trình đó, với các điện tích và dòng điện liên kết được tính bên trong $\mathbf{D}$ và $\mathbf{H}$. Bảng dưới đây đặt hai bộ phương trình cạnh nhau.

| Định luật | Chân không, mọi điện tích | Môi trường vật chất, điện tích tự do |
| --- | --- | --- |
| Gauss | $\nabla\cdot\mathbf{E} = \rho/\varepsilon_0$ | $\nabla\cdot\mathbf{D} = \rho_\mathrm{f}$ |
| Không có từ tích | $\nabla\cdot\mathbf{B} = 0$ | $\nabla\cdot\mathbf{B} = 0$ |
| Faraday | $\nabla\times\mathbf{E} = -\partial\mathbf{B}/\partial t$ | $\nabla\times\mathbf{E} = -\partial\mathbf{B}/\partial t$ |
| Ampère-Maxwell | $\nabla\times\mathbf{B} = \mu_0\mathbf{J} + \mu_0\varepsilon_0\,\partial\mathbf{E}/\partial t$ | $\nabla\times\mathbf{H} = \mathbf{J}_\mathrm{f} + \partial\mathbf{D}/\partial t$ |
| Gauss, dạng tích phân | $\oint_S \mathbf{E}\cdot\mathrm{d}\mathbf{A} = Q_\text{enc}/\varepsilon_0$ | $\oint_S \mathbf{D}\cdot\mathrm{d}\mathbf{A} = Q_\text{f,enc}$ |
| Ampère-Maxwell, dạng tích phân | $\oint_C \mathbf{B}\cdot\mathrm{d}\boldsymbol{\ell} = \mu_0 I_\text{enc} + \mu_0\varepsilon_0\,\mathrm{d}\Phi_E/\mathrm{d}t$ | $\oint_C \mathbf{H}\cdot\mathrm{d}\boldsymbol{\ell} = I_\text{f,enc} + \mathrm{d}\Phi_D/\mathrm{d}t$ |

Ở đây $\Phi_D$ là thông lượng của $\mathbf{D}$ qua một mặt có bờ là $C$. Dạng này có cái giá của nó: giờ ta có bốn trường, mà chỉ hai trong số đó, $\mathbf{E}$ và $\mathbf{B}$, tác dụng lực lên điện tích. Muốn biết $\mathbf{D}$ liên hệ với $\mathbf{E}$ và $\mathbf{H}$ liên hệ với $\mathbf{B}$ ra sao, ta phải biết đó là chất gì. Với các chất đơn giản của tập này, các mối liên hệ đó là
$$ \mathbf{D} = \kappa\varepsilon_0\mathbf{E} , \qquad \mathbf{B} = \mu_\mathrm{r}\mu_0\mathbf{H} , \qquad \mathbf{J}_\mathrm{f} = \sigma\mathbf{E} , $$ {#eq:mxw-linear}
với hằng số điện môi $\kappa$ của Chương 5, độ từ thẩm tương đối $\mu_\mathrm{r}$ của Chương 9 và độ dẫn điện $\sigma$ của Chương 6. Chúng là các mô hình, không phải định luật: mỗi mối liên hệ chỉ đúng cho một chất, với các trường không quá mạnh, và trong một khoảng tần số.

::: example ex:mxw-dielectric-gap (Dòng điện dịch trong một điện môi)
Một tụ điện có hai bản tròn diện tích $A$ và một tấm giấy trong khe, với $\kappa = 2{,}69$ lấy từ bài thí nghiệm của Chương 5 (@lab:cap-epsilon0). Một dòng điện không đổi $I = \qty{1.0}{mA}$ tích điện cho nó. Bao nhiêu phần của dòng điện dịch trong giấy là dòng điện tích, và từ trường giữa hai bản bằng bao nhiêu?

*Điện tích tự do.* Hai bản mang $\pm Q$, và định luật Gauss cho $\mathbf{D}$ (@eq:cap-gauss-d) cho $D = Q/A$ trong khe. Vậy $\partial D/\partial t = I/A$, và thông lượng của $\partial\mathbf{D}/\partial t$ qua khe là $I$, dù có giấy hay không.

*Hai phần.* Với $D = \kappa\varepsilon_0 E$, phần chân không là $\varepsilon_0\,\partial E/\partial t = I/(\kappa A)$. Phần còn lại, $\partial P/\partial t = (1 - 1/\kappa)\,I/A$, là dòng điện phân cực. Vậy $1/\kappa$, tức 37 phần trăm, của dòng điện dịch là điện trường biến thiên, và 63 phần trăm là điện tích liên kết chuyển động trong giấy.

*Từ trường.* Giấy không có từ tính, nên $\mu_\mathrm{r} = 1$ và $\mathbf{B} = \mu_0\mathbf{H}$. Vế phải của @eq:mxw-matter-ampere có cùng thông lượng như khi không có giấy, nên từ trường giữa hai bản lại là @eq:mxw-b-inside: $B = \mu_0 I r/(2\pi R^2)$. Giấy làm thay đổi hiệu điện thế giữa hai bản ứng với một điện tích cho trước, nhưng không làm thay đổi từ trường ứng với một dòng điện cho trước.
:::

@fig:mxw-d-and-e cho thấy hai trường trong một khe mà tờ giấy chỉ lấp một phần. $\mathbf{D}$ có cùng độ lớn trong không khí và trong giấy, vì chỉ điện tích tự do trên các bản quyết định nó. $\mathbf{E}$ trong giấy nhỏ hơn $\kappa$ lần, vì điện trường của điện tích liên kết trên các mặt của tấm ngược chiều với điện trường của hai bản.

::: figure fig:mxw-d-and-e {fig=e1-12-d-and-e width=1}
Một tụ điện đã tích điện với một tấm giấy, $\kappa = 2{,}69$, ở giữa khe. (a) Các mũi tên của $\mathbf{D}$ dài như nhau trong không khí và trong giấy. (b) Các mũi tên của $\varepsilon_0\mathbf{E}$ bằng chúng trong không khí và chỉ dài bằng $1/\kappa$ trong giấy, nơi điện tích liên kết trên các mặt của tấm làm yếu trường.
:::

## Một tụ điện bị rò

Hãy tích điện cho một tụ điện, bỏ dây nối đi, rồi một lúc sau quay lại: một phần điện tích đã mất, vì không có chất cách điện nào hoàn hảo. Lấp khe của một tụ điện bằng một chất vừa có hằng số điện môi $\kappa$ vừa có độ dẫn điện nhỏ $\sigma$, tích điện cho hai bản đến $\pm Q_0$, rồi bỏ dây nối đi. [Điện tích rò]{.idx key="tụ điện!dòng điện rò của"} qua chất từ bản này sang bản kia, như trong @fig:mxw-leaky.

::: example ex:mxw-leaky (Tụ điện bị rò)
Hai bản có diện tích $A$ và khe $d$, và các mép ở rất xa. Điện tích rò nhanh đến mức nào, và sự rò tạo ra từ trường gì?

*Tốc độ.* Định luật Gauss cho $\mathbf{D}$ cho $D = Q/A$, nên $E = Q/(\kappa\varepsilon_0 A)$. Mật độ dòng điện tự do là $J_\mathrm{f} = \sigma E$, và nó mang dòng điện $J_\mathrm{f}A = \sigma Q/(\kappa\varepsilon_0)$ từ bản dương sang bản âm. Vậy
$$ \frac{\mathrm{d}Q}{\mathrm{d}t} = -\frac{\sigma}{\kappa\varepsilon_0}\,Q , \qquad Q = Q_0\,e^{-t/\tau} , \qquad \tau = \frac{\kappa\varepsilon_0}{\sigma} . $$ {#eq:mxw-relaxation}
Thời gian $\tau$ chỉ phụ thuộc vào chất. Diện tích và khe triệt tiêu nhau, vì điện trở $d/(\sigma A)$ nhân với điện dung $\kappa\varepsilon_0 A/d$ bằng $\kappa\varepsilon_0/\sigma$.

*Từ trường.* Tại mỗi điểm trong khe, $\partial D/\partial t = (\mathrm{d}Q/\mathrm{d}t)/A = -J_\mathrm{f}$. Dòng điện tự do chạy từ bản dương sang bản âm, và dòng điện dịch chạy ngược lại. Tổng của chúng bằng không, nên vế phải của @eq:mxw-matter-ampere bằng không và sự rò không tạo ra từ trường, như với quả cầu trong @ex:mxw-leaking-sphere.

*Số liệu.* Với thủy tinh cửa sổ, $\kappa = 7$ và $\sigma = \qty{1e-12}{S/m}$ như trong @fig:mxw-ratio, ta có $\tau = \qty{62}{s}$. Với nước biển, $\kappa = 80$ và $\sigma = \qty{5}{S/m}$, ta có $\tau = \qty{1.4e-10}{s}$. Một điện tích đặt vào nước biển lan ra bề mặt của nó trong một phần nhỏ của một nanô giây.
:::

::: figure fig:mxw-leaky {fig=e1-12-leaky width=0.8}
Một tụ điện đã tích điện có khe được lấp bằng một chất dẫn điện kém. Trong khe, mật độ dòng điện $\mathbf{J}_\mathrm{f}$ hướng từ bản dương sang bản âm, và $\partial\mathbf{D}/\partial t$ hướng ngược lại với cùng độ lớn. Đồ thị cho thấy điện tích $Q$ giảm với hằng số thời gian $\tau = \kappa\varepsilon_0/\sigma$.
:::

Thời gian $\tau$ chính là đại lượng mà @sec:mxw-displacement đã gặp dưới dạng một tần số. Dòng điện tích và dòng điện dịch trong một chất bằng nhau tại $\omega = \sigma/(\kappa\varepsilon_0) = 1/\tau$. Với một trường biến thiên chậm so với $\tau$, chất hoạt động như một vật dẫn; với một trường biến thiên nhanh, nó hoạt động như một chất cách điện.

Xét một chất đồng nhất không có điện tích tự do và dòng điện. Khi đó @eq:mxw-linear biến các phương trình trong môi trường vật chất thành các phương trình trong chân không @eq:mxw-vacuum, với $\varepsilon_0$ thay bằng $\kappa\varepsilon_0$ và $\mu_0$ thay bằng $\mu_\mathrm{r}\mu_0$. Khi đó dạng trường của @ex:mxw-check-field chuyển động với tốc độ $c/\sqrt{\kappa\mu_\mathrm{r}}$, chậm hơn trong chân không. Ở đây $\kappa$ là giá trị ở tần số của trường. Với nước ở tần số của ánh sáng, $\kappa$ vào khoảng $1{,}78$ chứ không phải 80, vì các phân tử nước không quay kịp nhanh như vậy. Căn bậc hai của nó, 1,33, là chiết suất của nước.

::: check chk:mxw-matter
1. Trong một điện môi, vectơ phân cực là $\mathbf{P} = (\qty{2.0e-6}{C/m^3})\,x\,\hat{\mathbf{x}}$. Mật độ điện tích liên kết là bao nhiêu?
2. Một tụ điện lấp đầy thủy tinh, $\kappa = 7$, được tích điện bởi một dòng điện $I$. Dòng điện phân cực chiếm bao nhiêu phần của dòng điện dịch trong thủy tinh?
3. Các phương trình trong môi trường vật chất chỉ dùng điện tích tự do. Vậy các điện tích liên kết có bị bỏ ra khỏi vật lí không?
:::
