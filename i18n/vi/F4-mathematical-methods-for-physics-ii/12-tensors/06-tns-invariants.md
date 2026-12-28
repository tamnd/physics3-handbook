---
title: Các bất biến
source: content/F4-mathematical-methods-for-physics-ii/12-tensors/06-tns-invariants.md
source_hash: "466db967"
translator: agent
reviewed_by: ""
---

Con bu lông của @ex:tns-bolt chịu \qty{400}{MPa} dọc theo trục và ứng suất tiếp \qty{150}{MPa}, và vòng tròn Mohr đã cho các ứng suất chính của nó, \qty{450}{MPa} và \qty{-50}{MPa}. Xoay hệ trục thì ba phần tử trong bảng của nó thay đổi. Thế nhưng các ứng suất chính thuộc về con bu lông chứ không thuộc về hệ trục, nên phải có những con số dựng từ bảng giữ nguyên giá trị trong mọi hệ trục. Hai trong số đó, tổng và tích của các ứng suất chính, cho ngay các ứng suất chính mà không cần tìm góc trước. Những số nào của một tenxơ như nhau trong mọi hệ trục, và những tenxơ nào như nhau trong mọi hệ trục trên toàn bộ bảng?

## Vết và định thức

Một trục chính của tenxơ là một phương $\hat{\mathbf{v}}$ sao cho $\mathsf{T}\hat{\mathbf{v}} = \lambda\hat{\mathbf{v}}$, và đó là một khẳng định về hai vectơ, hoặc đúng trong mọi hệ trục, hoặc không đúng trong hệ trục nào. Vậy các giá trị chính $\lambda$ như nhau trong mọi hệ trục. Chúng là nghiệm của $\det(\mathsf{T} - \lambda\,1) = 0$. Trong hệ trục đã xoay, theo @eq:tns-tensor-rule và @eq:tns-orthogonal,
$$ \det(\mathsf{R}\,\mathsf{T}\,\mathsf{R}^\mathsf{T} - \lambda\,1) = \det\bigl(\mathsf{R}\,(\mathsf{T} - \lambda\,1)\,\mathsf{R}^\mathsf{T}\bigr) = \det\mathsf{R}\,\det(\mathsf{T} - \lambda\,1)\,\det\mathsf{R}^\mathsf{T} = \det(\mathsf{T} - \lambda\,1) , $$
vì $\det\mathsf{R}\,\det\mathsf{R}^\mathsf{T} = \det(\mathsf{R}\mathsf{R}^\mathsf{T}) = 1$. Cả đa thức như nhau trong mọi hệ trục, nên từng hệ số của nó cũng vậy:
$$ \det(\mathsf{T} - \lambda\,1) = -\lambda^3 + J_1\lambda^2 - J_2\lambda + J_3 , \qquad J_1 = T_{ii} , \quad J_2 = \tfrac{1}{2}(T_{ii}T_{jj} - T_{ij}T_{ji}) , \quad J_3 = \det\mathsf{T} . $$ {#eq:tns-invariants}
Đó là ba bất biến của tenxơ. Trong các trục chính, chúng là $J_1 = \lambda_1 + \lambda_2 + \lambda_3$, $J_2 = \lambda_1\lambda_2 + \lambda_2\lambda_3 + \lambda_3\lambda_1$ và $J_3 = \lambda_1\lambda_2\lambda_3$. Bất biến thứ nhất chính là vết trong @eq:tns-trace.

Trong mặt phẳng, đa thức là $\lambda^2 - J_1\lambda + J_2$, với vết và định thức của bảng 2 nhân 2. Với con bu lông, $J_1 = 400 + 0 = \qty{400}{MPa}$ và $J_2 = 400\times 0 - 150^2 = \qty{-22500}{MPa^2}$. Do đó
$$ \lambda^2 - 400\lambda - 22\,500 = 0 , \qquad \lambda = 200 \pm \sqrt{200^2 + 22\,500} = 200 \pm 250 , $$
cho ngay \qty{450}{MPa} và \qty{-50}{MPa}. Tâm của vòng tròn Mohr là một nửa vết, còn bán kính của nó là $\sqrt{(J_1/2)^2 - J_2}$.

Trong mỗi tenxơ, vết có ý nghĩa riêng của nó. Một chất lưu đứng yên có $\sigma_{ij} = -p\,\delta_{ij}$, nên $J_1 = -3p$, và trong mọi vật chịu ứng suất, $-J_1/3$ là áp suất trung bình, phần ứng suất ép vật lại mà không làm nó đổi hình dạng. Với chiếc điện thoại, $J_1 = I_1 + I_2 + I_3 = \qty{7.69e-4}{kg m^2}$, gấp đôi $\sum m\,r^2$. Với độ dẫn nhiệt, trung bình của $k_{\hat{n}} = n_ik_{ij}n_j$ trên mọi hướng bằng $J_1/3$, vì trung bình của $n_in_j$ bằng $\delta_{ij}/3$. Với thạch anh, giá trị đó là $(10{,}4 + 2\times 6{,}21)/3 = \qty{7.61}{W/(m K)}$.

## Tenxơ đẳng hướng

Một tenxơ có cùng một bảng trong mọi hệ trục gọi là tenxơ đẳng hướng. Bảng $\delta_{ij}$ là một tenxơ như thế, vì $R_{ik}R_{jl}\delta_{kl} = R_{ik}R_{jk} = \delta_{ij}$. Mọi tenxơ đẳng hướng hạng 2 đều là một bội của nó. Thật vậy, trong các trục chính của chính nó, tenxơ có dạng chéo. Nếu bảng như nhau trong mọi hệ trục thì mọi phương đều là trục chính, và các giá trị chính đều bằng nhau. Áp suất của chất lưu, $-p\,\delta_{ij}$, là đẳng hướng, độ dẫn nhiệt của thủy tinh, $k\,\delta_{ij}$, cũng vậy, và nó cho định luật Fourier. Ở hạng 3, tenxơ đẳng hướng là $\varepsilon_{ijk}$: theo quy tắc của định thức, $R_{il}R_{jm}R_{kn}\varepsilon_{lmn} = \det\mathsf{R}\;\varepsilon_{ijk}$, và một phép quay có $\det\mathsf{R} = 1$.

Độ dẫn nhiệt của một tinh thể có thể đẳng hướng ngay cả khi bản thân tinh thể không giống nhau theo mọi hướng. Muối ăn, đồng và silic là những tinh thể lập phương: sự sắp xếp các nguyên tử của chúng trông vẫn như cũ sau một phần tư vòng quay quanh mỗi trục trong ba trục vuông góc với nhau. Một phần tư vòng quay quanh $x_3$ đưa $x_1$ thành $x_2$ và $x_2$ thành $-x_1$. Để bảng giữ nguyên, cần có $k_{11} = k_{22}$, $k_{12} = -k_{21}$ và $k_{13} = k_{23} = 0$ (@exr:tns-cubic), và vì $k_{12} = k_{21}$ nên phần tử ngoài đường chéo $k_{12}$ bằng không. Các phần tư vòng quay quanh $x_1$ thêm điều kiện $k_{22} = k_{33}$. Vậy $k_{ij} = k\,\delta_{ij}$. Một khối muối dẫn nhiệt như nhau theo mọi hướng, sáp của Sénarmont chảy thành hình tròn trên nó, và ánh sáng đi qua nó với một chiết suất duy nhất, không cho ảnh kép. Thạch anh trông vẫn như cũ sau một phần ba vòng quay quanh trục của nó, và chỉ riêng một phần ba vòng quay đã buộc mọi phương vuông góc với trục có cùng một giá trị, giá trị $k_\perp$ duy nhất của @sec:tns-media. Một tenxơ hạng 2 không phân biệt được một khối lập phương với một quả cầu. Một tenxơ hạng 4 thì phân biệt được: độ cứng của một đơn tinh thể đồng theo đường chéo khối lập phương lớn hơn theo một cạnh.

## Giả vectơ

Phép quay không phải là cách đổi hệ trục duy nhất. Một tấm gương vuông góc với $x_1$ đổi dấu $x_1$, với $\mathsf{R} = \mathrm{diag}(-1, 1, 1)$ và $\det\mathsf{R} = -1$. Nó biến một hệ trục thuận thành một hệ trục nghịch. Một mũi tên, chẳng hạn một vận tốc hay một lực, vẫn tuân theo $v'_i = R_{ij}v_j$ qua gương: chỉ thành phần thứ nhất của nó đổi dấu. Một tích có hướng thì không như vậy. Tấm gương đổi dấu $a_1$ và $b_1$. Vậy $(\mathbf{a}\times\mathbf{b})_1 = a_2b_3 - a_3b_2$ giữ nguyên dấu, còn $(\mathbf{a}\times\mathbf{b})_2 = a_3b_1 - a_1b_3$ và $(\mathbf{a}\times\mathbf{b})_3$ đổi dấu, ngược hẳn với một mũi tên:
$$ (\mathbf{a}\times\mathbf{b})'_i = \det\mathsf{R}\;R_{ij}\,(\mathbf{a}\times\mathbf{b})_j . $$ {#eq:tns-pseudo}
Một đại lượng có ba thành phần tuân theo quy tắc này là một *giả vectơ*. Vận tốc góc, mômen động lượng, mômen lực và từ trường là những giả vectơ, vì mỗi đại lượng ấy được dựng từ một tích có hướng hay một rôta.

Một bánh xe quay trước gương cho thấy điều đó (@fig:tns-mirror). Khi trục bánh xe vuông góc với gương, mỗi điểm trên vành chuyển động song song với gương, và ảnh của nó chuyển động theo cùng chiều. Vậy ảnh của bánh xe quay cùng chiều, và $\boldsymbol{\omega}$ của nó chĩa cùng hướng trong phòng. Còn ảnh của một mũi tên dọc theo trục thì chĩa theo hướng ngược lại. Khi trục bánh xe song song với gương, ảnh của một mũi tên dọc theo trục chĩa cùng hướng, nhưng ảnh của bánh xe lại quay theo chiều ngược lại. Trong cả hai trường hợp, $\boldsymbol{\omega}$ của ảnh bằng trừ ảnh của mũi tên, chính là thừa số $\det\mathsf{R} = -1$ trong @eq:tns-pseudo.

::: figure fig:tns-mirror {fig=f4-12-mirror width=1}
Một bánh xe đang quay và ảnh của nó trong gương, một tấm phẳng dựng đứng nhìn chếch. (a) Trục bánh xe vuông góc với gương: vành của ảnh chuyển động cùng chiều, và $\boldsymbol{\omega}$ của nó (màu nhấn) chĩa cùng hướng trong phòng, trong khi ảnh của một mũi tên dọc theo trục (nét đứt) chĩa theo hướng ngược lại. (b) Trục bánh xe song song với gương: ảnh của mũi tên chĩa cùng hướng, nhưng ảnh của bánh xe quay theo chiều ngược lại. Trong cả hai trường hợp, $\boldsymbol{\omega}$ của ảnh bằng trừ ảnh của mũi tên.
:::

Với các phép quay, $\det\mathsf{R} = 1$, và một giả vectơ biến đổi đúng như một vectơ. Vì thế $\boldsymbol{\omega}$ và $\mathbf{L}$ tuân theo @eq:tns-vector-rule trong @sec:tns-inertia. Chỉ có gương mới làm lộ ra sự khác biệt. Thực chất, $\mathbf{a}\times\mathbf{b}$ là bảng $A_{jk} = a_jb_k - a_kb_j$, một tenxơ hạng 2 với $A_{kj} = -A_{jk}$. Nó chỉ có ba phần tử độc lập, và $\tfrac{1}{2}\varepsilon_{ijk}A_{jk} = (\mathbf{a}\times\mathbf{b})_i$ liệt kê chúng thành một vectơ.

Một định luật vật lí đặt một vectơ bằng một vectơ, hay một giả vectơ bằng một giả vectơ, vẫn giữ nguyên dạng khi nhìn qua gương. Lực tác dụng lên một điện tích, $q\,\mathbf{v}\times\mathbf{B}$, là tích có hướng của một vectơ với một giả vectơ, nên nó là một vectơ, như $m\mathbf{a}$ mà nó bằng. Trong một thời gian dài, người ta cho rằng mọi định luật đều thuộc loại này. Năm 1956, Ngô Kiện Hùng (Chien-Shiung Wu) và các cộng sự cho spin của các hạt nhân coban-60, vốn là những giả vectơ, xếp thẳng hàng, và thấy rằng các electron sinh ra khi chúng phân rã bay ra chủ yếu theo hướng ngược với spin [@wu1957]. Trong gương, các spin sẽ quay ngược lại nhưng đường đi của các electron thì không, nên các electron sẽ bay ra chủ yếu theo hướng của spin. Thế giới trong gương không phải là thế giới của chúng ta: tương tác yếu phân biệt được trái với phải.

::: check chk:tns-invariants
1. Một trạng thái ứng suất phẳng có $\sigma_{11} = \qty{80}{MPa}$, $\sigma_{22} = \qty{20}{MPa}$ và $\sigma_{12} = \qty{40}{MPa}$. Hãy tìm các ứng suất chính từ vết và định thức, không cần tìm góc của các trục trước.
2. Bảng có $2$, $2$ và $3$ trên đường chéo và các số không ở ngoài đường chéo có đẳng hướng không? Nó có thể là độ dẫn nhiệt của một tinh thể lập phương không?
3. Mômen lực $\mathbf{r}\times\mathbf{F}$ là một vectơ hay một giả vectơ? Còn tích $\mathbf{L}\cdot\boldsymbol{\omega}$ thì sao?
:::
