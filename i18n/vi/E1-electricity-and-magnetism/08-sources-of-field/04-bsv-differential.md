---
title: Các dạng vi phân
source: content/E1-electricity-and-magnetism/08-sources-of-field/04-bsv-differential.md
source_hash: "99055ab9"
translator: agent:e1ch08
reviewed_by: ""
---

Một chiếc lá trôi gần bờ suối vừa trôi vừa xoay, vì nước ở một bên lá chảy nhanh hơn ở bên kia. Vậy dòng chảy có thể xoáy tại một điểm, ngay cả ở nơi con suối chảy thẳng. Trong mục này, bạn đo xem một trường xoáy mạnh đến đâu tại một điểm bằng rôta, tức là lưu số trên mỗi đơn vị diện tích. Định luật Ampère, @eq:bsv-ampere, nói về cả một đường cong và dòng điện đi qua nó. Chương 3 đã biến định luật Gauss về cả một mặt thành một phát biểu tại mỗi điểm, $\nabla\cdot\mathbf{E} = \rho/\varepsilon_0$, bằng divergence. Với rôta, bạn có thể làm như vậy cho định luật Ampère. Kết quả là hai phương trình tại mỗi điểm: một phương trình nói điều gì làm $\mathbf{B}$ xoáy, và phương trình kia nói rằng các đường sức của nó không có đầu mút.

## Rôta

Hãy lấy một vòng phẳng nhỏ quanh một điểm, có diện tích $A$ và pháp tuyến đơn vị $\hat{\mathbf{n}}$, pháp tuyến và chiều đi quanh vòng liên hệ với nhau theo quy tắc bàn tay phải. Hãy làm vòng nhỏ dần. Lưu số của nó tiến đến không, nhưng lưu số chia cho diện tích có một giới hạn.

::: definition def:bsv-curl (Rôta)
**Rôta** của một trường vectơ $\mathbf{F}$ tại một điểm là vectơ $\nabla\times\mathbf{F}$ mà thành phần của nó theo một vectơ đơn vị $\hat{\mathbf{n}}$ bất kì là lưu số trên mỗi đơn vị diện tích quanh một vòng nhỏ vuông góc với $\hat{\mathbf{n}}$:
$$ (\nabla\times\mathbf{F})\cdot\hat{\mathbf{n}} = \lim_{A\to 0}\frac{1}{A}\oint \mathbf{F}\cdot\mathrm{d}\boldsymbol{\ell} . $$ {#eq:bsv-curl-def}
:::

::: derivation der:bsv-curl-square (Rôta trong tọa độ Descartes)
Hãy lấy một hình vuông nhỏ có các cạnh $\mathrm{d}x$ và $\mathrm{d}y$ và góc dưới bên trái tại $(x, y)$, trong mặt phẳng $xy$, đi ngược chiều kim đồng hồ, để $\hat{\mathbf{n}} = \hat{\mathbf{z}}$, như trong @fig:bsv-curl-square. Cạnh dưới đi theo $+x$ và cho $F_x(x, y)\,\mathrm{d}x$. Cạnh trên đi theo $-x$ và cho $-F_x(x, y + \mathrm{d}y)\,\mathrm{d}x$. Tổng của hai cạnh là
$$ -\left[F_x(x, y + \mathrm{d}y) - F_x(x, y)\right]\mathrm{d}x = -\frac{\partial F_x}{\partial y}\,\mathrm{d}x\,\mathrm{d}y . $$
Tương tự, cạnh phải và cạnh trái cho $+(\partial F_y/\partial x)\,\mathrm{d}x\,\mathrm{d}y$. Chia cho diện tích $\mathrm{d}x\,\mathrm{d}y$:
$$ (\nabla\times\mathbf{F})_z = \frac{\partial F_y}{\partial x} - \frac{\partial F_x}{\partial y} . $$
Các hình vuông trong các mặt phẳng $yz$ và $zx$ cho hai thành phần còn lại, bằng phép hoán vị vòng $x \to y \to z \to x$. Gộp lại,
$$ \nabla\times\mathbf{F} = \left(\frac{\partial F_z}{\partial y} - \frac{\partial F_y}{\partial z},\ \frac{\partial F_x}{\partial z} - \frac{\partial F_z}{\partial x},\ \frac{\partial F_y}{\partial x} - \frac{\partial F_x}{\partial y}\right) , $$ {#eq:bsv-curl}
đây là tích có hướng của toán tử $\nabla = (\partial_x, \partial_y, \partial_z)$ với $\mathbf{F}$.
:::

::: figure fig:bsv-curl-square {fig=e1-08-curl-square width=0.9}
Một hình vuông nhỏ trong mặt phẳng $xy$, đi ngược chiều kim đồng hồ, trong một trường $\mathbf{F}$ có thành phần $x$ tăng theo $y$. Cạnh trên, đi theo $-x$, cho nhiều hơn cạnh dưới, đi theo $+x$, nên tổng của chúng là $-(\partial F_x/\partial y)\,\mathrm{d}x\,\mathrm{d}y$. Một bánh xe cánh gạt nhỏ đặt tại hình vuông sẽ quay theo chiều kim đồng hồ.
:::

Hãy nhớ lại chiếc lá, hoặc tốt hơn, đặt một [bánh xe cánh gạt]{.idx} nhỏ vào trường, với trục của nó theo $\hat{\mathbf{n}}$, và coi $\mathbf{F}$ là vận tốc của một chất lưu. Bánh xe quay khi chất lưu đẩy một bên của nó mạnh hơn bên kia, và tốc độ quay của nó tỉ lệ với $(\nabla\times\mathbf{F})\cdot\hat{\mathbf{n}}$. @fig:bsv-curl-fields cho thấy hai trường đều đi vòng theo những đường tròn. Trường thứ nhất, $\mathbf{F} = (-y, x)$, quay như một bánh xe cứng, và rôta của nó bằng $(0, 0, 2)$ ở mọi nơi. Trường thứ hai, $\mathbf{F} = (-y, x)/(x^2 + y^2)$, đi vòng với tốc độ giảm theo $1/r$. Một bánh xe cánh gạt ở xa tâm không quay, vì dòng chảy nhanh hơn ở phía trong làm nó quay theo một chiều, còn quãng đường dài hơn ở phía ngoài làm nó quay theo chiều kia một lượng bằng như vậy. Rôta của nó bằng không ở mọi nơi trừ gốc tọa độ. Vậy các đường sức đi vòng theo đường tròn chưa đủ để nói rằng rôta khác không.

::: figure fig:bsv-curl-fields {fig=e1-08-curl-fields width=1}
(a) Trường $(-y, x)$, một chuyển động quay cứng, có rôta $2\hat{\mathbf{z}}$ tại mọi điểm. Một bánh xe cánh gạt ở bất kì đâu cũng quay ngược chiều kim đồng hồ. (b) Trường $(-y, x)/(x^2 + y^2)$, có dạng từ trường của một dây dài, với rôta bằng không ở ngoài gốc tọa độ. Một bánh xe cánh gạt tại một điểm ở xa tâm đi vòng quanh tâm nhưng không quay quanh trục của chính nó.
:::

## Định lí Stokes

Lưu số quanh một vòng lớn bằng tổng các lưu số quanh những vòng nhỏ lát kín một mặt bên trong nó, @fig:bsv-stokes-tiles. Mỗi cạnh bên trong thuộc về hai ô và được đi qua một lần theo mỗi chiều, nên hai phần của nó triệt tiêu nhau. Chỉ còn lại biên ngoài. Mỗi ô nhỏ cho $(\nabla\times\mathbf{F})\cdot\hat{\mathbf{n}}\,\mathrm{d}A$, theo @eq:bsv-curl-def. Điều này cho [định lí Stokes]{.idx} (math3:N2, Chương 15):
$$ \oint_C \mathbf{F}\cdot\mathrm{d}\boldsymbol{\ell} = \int_S (\nabla\times\mathbf{F})\cdot\hat{\mathbf{n}}\,\mathrm{d}A , $$ {#eq:bsv-stokes}
với một mặt $S$ bất kì có biên là $C$, với $\hat{\mathbf{n}}$ và chiều đi quanh $C$ liên hệ theo quy tắc bàn tay phải. Trong mặt phẳng, đó là [định lí Green]{.idx} (math3:N2, Chương 13). Với rôta, nó đóng vai trò như định lí divergence đối với divergence trong Chương 3.

::: figure fig:bsv-stokes-tiles {fig=e1-08-stokes-tiles width=1}
(a) Một mặt có biên $C$, được cắt thành những ô nhỏ, mỗi ô đi theo cùng một chiều. Trên mỗi cạnh bên trong, hai ô kề nhau đi theo hai chiều ngược nhau, và phần đóng góp của chúng triệt tiêu nhau. (b) Một trường với một phép kiểm tra bằng số: lưu số quanh $C$ và tổng của rôta trên các ô khớp nhau trong phạm vi độ chính xác của phép cộng.
:::

## Định luật Ampère tại một điểm

::: derivation der:bsv-curl-b (Rôta của từ trường)
Giả sử dòng điện phân bố trong không gian với mật độ dòng điện $\mathbf{J}$, là dòng điện đi qua mỗi đơn vị diện tích vuông góc với dòng chảy. Dòng điện đi qua một mặt $S$ là $\int_S \mathbf{J}\cdot\hat{\mathbf{n}}\,\mathrm{d}A$. Định luật Ampère, @eq:bsv-ampere, và định lí Stokes, @eq:bsv-stokes, cho với mọi mặt $S$ có biên $C$
$$ \int_S (\nabla\times\mathbf{B})\cdot\hat{\mathbf{n}}\,\mathrm{d}A = \oint_C \mathbf{B}\cdot\mathrm{d}\boldsymbol{\ell} = \mu_0\int_S \mathbf{J}\cdot\hat{\mathbf{n}}\,\mathrm{d}A . $$
Điều này đúng với mọi mặt, kể cả một mặt nhỏ quanh một điểm bất kì với một pháp tuyến bất kì. Vậy các biểu thức dưới dấu tích phân bằng nhau tại mọi điểm:
$$ \nabla\times\mathbf{B} = \mu_0\mathbf{J} . $$ {#eq:bsv-curl-b}
:::

Từ trường chỉ xoáy ở nơi có dòng điện chạy qua, và dòng điện là trục của xoáy đó. Bên ngoài các dòng điện, $\nabla\times\mathbf{B} = 0$, ngay cả ở nơi các đường sức là những đường tròn. Từ trường của một dây dài là trường thứ hai của @fig:bsv-curl-fields, nhân với $\mu_0 I/(2\pi)$. Rôta của nó bằng không ở mọi nơi bên ngoài dây, và toàn bộ lưu số của nó là do phần bên trong dây.

::: example ex:bsv-curl-thick-wire (Rôta bên trong và bên ngoài một dây dày)
Hãy kiểm tra @eq:bsv-curl-b cho dây dày của @der:bsv-thick-wire, với dòng điện theo $+z$.

*Lời giải.* Bên trong, $B = \mu_0 I r/(2\pi a^2)$ theo $\hat{\boldsymbol{\phi}} = (-y, x)/r$, nên
$$ \mathbf{B} = \frac{\mu_0 I}{2\pi a^2}\,(-y, x, 0), \qquad (\nabla\times\mathbf{B})_z = \frac{\mu_0 I}{2\pi a^2}\,(1 + 1) = \frac{\mu_0 I}{\pi a^2} = \mu_0 J . $$
Các thành phần khác bằng không, vì $\mathbf{B}$ không phụ thuộc vào $z$ và không có thành phần $z$. Bên ngoài, $\mathbf{B} = \mu_0 I\,(-y, x, 0)/(2\pi(x^2 + y^2))$. Với $r^2 = x^2 + y^2$,
$$ \frac{\partial}{\partial x}\frac{x}{r^2} = \frac{r^2 - 2x^2}{r^4}, \qquad \frac{\partial}{\partial y}\frac{-y}{r^2} = -\frac{r^2 - 2y^2}{r^4} , $$
và rôta bằng $(\mu_0 I/2\pi)\,(r^2 - 2x^2 + r^2 - 2y^2)/r^4 = 0$, ở nơi $J = 0$.

*Kiểm tra.* Lưu số quanh một đường tròn bán kính $r$ ở bên ngoài bằng $\mu_0 I$ với mọi $r$. Giữa hai đường tròn như vậy không có dòng điện, nên không có rôta, như đã tìm thấy.
:::

## B không có nguồn

Từ trường của một phần tử dòng điện, @eq:bsv-element, đi vòng quanh đường thẳng chứa phần tử theo những đường tròn. Nó không có thành phần hướng về phía phần tử hay ra xa phần tử. Vì vậy các đường sức của nó không bắt đầu hay kết thúc ở đâu cả, và điều đó cũng đúng với tổng trên một mạch điện. Theo ngôn ngữ của Chương 3, $\mathbf{B}$ không có nguồn.

::: derivation der:bsv-div-b (Divergence của từ trường)
Với một phần tử $I\,\mathrm{d}\boldsymbol{\ell}$ tại gốc tọa độ, $\mathrm{d}\mathbf{B} = (\mu_0 I/4\pi)\,\mathrm{d}\boldsymbol{\ell}\times\mathbf{G}$, với $\mathbf{G} = \hat{\mathbf{r}}/r^2$, là điện trường của một điện tích điểm sai khác một hằng số. Với một vectơ không đổi $\mathbf{a}$, quy tắc tính divergence của một tích có hướng cho $\nabla\cdot(\mathbf{a}\times\mathbf{G}) = \mathbf{G}\cdot(\nabla\times\mathbf{a}) - \mathbf{a}\cdot(\nabla\times\mathbf{G})$. Số hạng thứ nhất bằng không vì $\mathbf{a}$ không đổi. Số hạng thứ hai bằng không vì $\mathbf{G}$ là điện trường của một điện tích điểm, không có rôta: lưu số của nó quanh mọi đường cong kín bằng không (Chương 4). Vậy $\nabla\cdot\mathrm{d}\mathbf{B} = 0$ ở ngoài phần tử, và tổng trên một mạch điện cho
$$ \nabla\cdot\mathbf{B} = 0 . $$ {#eq:bsv-div-b}
Với định lí divergence (Chương 3), thông lượng của $\mathbf{B}$ qua mọi mặt kín $S$ bằng không:
$$ \oint_S \mathbf{B}\cdot\hat{\mathbf{n}}\,\mathrm{d}A = 0 . $$ {#eq:bsv-gauss-b}
:::

Hãy so sánh với định luật Gauss. Thông lượng của $\mathbf{E}$ qua một mặt kín đếm điện tích bên trong. Thông lượng của $\mathbf{B}$ luôn bằng không, nên không có từ tích nào để đếm: không có **đơn cực từ**, một cực bắc hay một cực nam đứng riêng một mình. Mỗi đường sức của $\mathbf{B}$ đi vào một mặt kín đều đi ra khỏi nó. Các đường sức khép kín, như các đường sức của vòng dây trong @fig:bsv-loop-dipole, hoặc chúng kéo dài mãi mà không có điểm cuối.

@fig:bsv-magnet-cut cho thấy điều này có nghĩa gì đối với một [thanh nam châm]{.idx sub="cắt làm hai"}. Hãy cắt nó làm hai, và mỗi nửa là một nam châm hoàn chỉnh có một đầu bắc và một đầu nam. Cắt tiếp, và điều đó lặp lại, cho đến tận các nguyên tử. Bên trong nam châm, các đường sức chạy từ đầu nam đến đầu bắc và nối kín với các đường sức bên ngoài. Chương 9 cho thấy từ trường của một nam châm do những vòng dòng điện nhỏ trong các nguyên tử của nó sinh ra, và từ trường của một vòng dây không có đầu mút.

::: figure fig:bsv-magnet-cut {fig=e1-08-magnet-cut width=1}
(a) Một thanh nam châm, được mô hình hóa như một ống dây ngắn, với các đường sức từ được tính từ định luật Biot-Savart: các đường sức rời đầu bắc, đi vòng bên ngoài, đi vào đầu nam và khép kín bên trong. (b) Nam châm bị cắt làm hai: mỗi nửa có đầu bắc và đầu nam riêng, và các đường sức khép kín riêng. Một mặt kín bao quanh một đầu có số đường sức đi vào bằng số đường sức đi ra.
:::

Các nhà vật lí đã tìm kiếm [đơn cực từ]{.idx key="đơn cực từ!tìm kiếm"} trong một thế kỉ, vì một số lí thuyết về lực giữa các hạt dự đoán chúng tồn tại. Các cuộc tìm kiếm trong tia vũ trụ, trong đá cổ và trong các va chạm ở máy gia tốc đều không tìm thấy đơn cực nào. Nếu tìm thấy một đơn cực, @eq:bsv-div-b sẽ có một số hạng nguồn, như định luật Gauss có. Cho đến lúc đó, $\nabla\cdot\mathbf{B} = 0$ là một định luật, được kiểm tra bằng mọi từ trường từng được đo.

Còn một phép kiểm tra nữa cho hai phương trình này. Divergence của một rôta luôn bằng không, $\nabla\cdot(\nabla\times\mathbf{F}) = 0$, như bạn có thể kiểm tra từ @eq:bsv-curl: các đạo hàm bậc hai hỗn hợp triệt tiêu nhau từng cặp. Vậy @eq:bsv-curl-b cho $\nabla\cdot\mathbf{J} = 0$: điện tích không dồn lại tại điểm nào. Đây chính là điều kiện "không đổi" của định luật Ampère. Khi điện tích dồn lại, như trên các bản của một tụ điện, @eq:bsv-curl-b không thể đầy đủ. Chương 12 tìm ra số hạng còn thiếu.

::: check chk:bsv-differential
1. Tìm rôta của $\mathbf{F} = (y, 0, 0)$. Một bánh xe cánh gạt tại gốc tọa độ quay theo chiều nào?
2. Một trường là $\mathbf{B} = (B_0 x/L, B_0 y/L, 0)$. Nó có thể là một từ trường không? Vì sao?
3. Các đường sức của một trường đi theo những đường tròn quanh trục $z$. Rôta của nó có nhất thiết phải khác không ở đâu đó không?
4. Vì sao $\nabla\cdot\mathbf{B} = 0$ có nghĩa là các đường sức của một ống dây khép kín ở bên ngoài nó?
:::
