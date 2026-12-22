---
title: Định lí Stokes
source: content/F3-mathematical-methods-for-physics-i/08-integral-theorems/04-ith-stokes-theorem.md
source_hash: "7705e337"
translator: agent
reviewed_by: ""
---

Một nông trại được chia thành nhiều thửa bằng các hàng rào cây. Hãy đi một vòng quanh từng thửa, lần nào cũng ngược chiều kim đồng hồ. Mỗi hàng rào giữa hai thửa được bạn đi qua hai lần, mỗi chiều một lần, còn hàng rào ngoài cùng quanh nông trại chỉ một lần.

Bây giờ hãy vừa đi vừa cộng dồn lưu số. Ở các hàng rào bên trong, hai lần đi triệt tiêu nhau, và lưu số của tất cả các thửa cộng lại thành lưu số quanh nông trại. Đó là ý tưởng của định lí Stokes. Ở định lí divergence, ta ghép các hộp nhỏ có mặt chung triệt tiêu nhau; ở định lí Stokes, ta ghép các vòng nhỏ có cạnh chung triệt tiêu nhau.

## Lưu số quanh một vòng nhỏ

Lấy một trường $\mathbf{F}$ và một hình chữ nhật nhỏ trong mặt phẳng $xy$, có một đỉnh tại $(x, y)$ và các cạnh $\Delta x$ và $\Delta y$, đi ngược chiều kim đồng hồ khi nhìn từ phía $+z$. Bạn đi cạnh dưới theo $+x$, và nó đóng góp khoảng $F_x(x, y)\,\Delta x$. Bạn đi cạnh trên theo $-x$, và nó đóng góp khoảng $-F_x(x, y + \Delta y)\,\Delta x$. Tổng của hai cạnh là $-(\partial F_x/\partial y)\,\Delta x\,\Delta y$. Tương tự, cạnh phải và cạnh trái đóng góp $(\partial F_y/\partial x)\,\Delta x\,\Delta y$. Vậy lưu số quanh vòng nhỏ là
$$ \oint_\text{vòng} \mathbf{F}\cdot\mathrm{d}\mathbf{r} \approx \left( \frac{\partial F_y}{\partial x} - \frac{\partial F_x}{\partial y} \right) \Delta x\,\Delta y = (\nabla\times\mathbf{F})\cdot\hat{\mathbf{z}}\,\Delta A , $$ {#eq:ith-loop-circulation}
với $\Delta A = \Delta x\,\Delta y$. Với một vòng nhỏ nghiêng tùy ý, ta thay $\hat{\mathbf{z}}$ bằng pháp tuyến đơn vị $\hat{\mathbf{n}}$ của vòng. Pháp tuyến này được chọn theo quy tắc bàn tay phải: khum các ngón tay của bàn tay phải theo chiều đi quanh vòng, và ngón cái chỉ theo $\hat{\mathbf{n}}$. Đây là định nghĩa rôta trong Chương 6, đọc theo chiều ngược lại.

## Hai vòng có chung một cạnh

Hai vòng nhỏ đặt cạnh nhau, cả hai đều đi ngược chiều kim đồng hồ, có chung một cạnh (@fig:ith-two-loops). Vòng trái đi lên theo cạnh này và vòng phải đi xuống, nên hai đóng góp triệt tiêu nhau. Phần còn lại là lưu số quanh biên ngoài của cặp vòng.

::: figure fig:ith-two-loops {fig=f3-08-two-loops width=0.8}
Hai vòng nhỏ có chung một cạnh, cả hai đều đi ngược chiều kim đồng hồ. Vòng trái đi lên theo cạnh chung và vòng phải đi xuống theo cạnh đó (màu nhấn), nên cạnh chung triệt tiêu trong tổng. Tổng của hai lưu số là lưu số quanh biên ngoài của cặp vòng.
:::

Hãy cắt một mặt thành một lưới các vòng nhỏ, tất cả đi theo cùng một chiều, như trong @fig:ith-loop-splitter. Mỗi cạnh bên trong được đi qua một lần theo mỗi chiều và triệt tiêu; mỗi cạnh trên biên chỉ thuộc về một vòng và được giữ lại. Vậy tổng các lưu số nhỏ là lưu số quanh biên. Theo @eq:ith-loop-circulation, mỗi vòng nhỏ cho $(\nabla\times\mathbf{F})\cdot\hat{\mathbf{n}}\,\Delta A$, và khi các vòng nhỏ dần, tổng trở thành thông lượng của rôta qua mặt.

::: figure fig:ith-loop-splitter {fig=f3-08-loop-splitter width=0.8 interactive=loop-splitter}
Một hình vuông trong trường phẳng $\mathbf{F} = (-y + 0{,}3x^2,\ x)$, được cắt thành $1$, $4$, $16$ và $64$ hình vuông nhỏ, mỗi hình vuông đi ngược chiều kim đồng hồ. Trong các khung hình có 1, 4 và 16 hình vuông, mỗi hình vuông nhỏ ghi lưu số của nó, và mỗi cạnh bên trong mang hai mũi tên chỉ ngược chiều nhau. Dù cắt thành bao nhiêu hình vuông, tổng các lưu số nhỏ vẫn bằng lưu số quanh biên ngoài (màu nhấn), tức là 2 lần diện tích của hình vuông.
:::

## Định lí Green trong mặt phẳng

Cho $D$ là một miền phẳng, bị chặn, trong mặt phẳng $xy$, có đường cong biên $C$ kín và trơn từng mảnh. Cho $C$ đi ngược chiều kim đồng hồ, sao cho $D$ ở bên trái khi bạn đi dọc theo $C$ (@fig:ith-green-region). Với một trường mà các thành phần có đạo hàm riêng cấp một liên tục trên $D$ và trên $C$, cộng các vòng nhỏ lại ta được
$$ \oint_C \left( F_x\,\mathrm{d}x + F_y\,\mathrm{d}y \right) = \iint_D \left( \frac{\partial F_y}{\partial x} - \frac{\partial F_x}{\partial y} \right) \mathrm{d}x\,\mathrm{d}y . $$ {#eq:ith-green}
Đây là định lí Green trong mặt phẳng. Tiểu luận năm 1828 của George Green có những kết quả thuộc loại này trong không gian. Cauchy phát biểu dạng trong mặt phẳng vào năm 1846, và Riemann chứng minh nó vào năm 1851 [@katz1979]. Bạn có thể đọc chứng minh trong Math 3.0 (math3:N2, Chương 13).

Với hình chữ nhật $a \le x \le b$, $c \le y \le d$, chứng minh rất ngắn (@fig:ith-green-rectangle). Trước hết hãy xét số hạng chứa $F_x$. Cạnh dưới $y = c$ đi theo $+x$, cạnh trên $y = d$ đi theo $-x$, còn trên các cạnh bên thì $\mathrm{d}x = 0$. Vậy số hạng này bằng
$$ \int_a^b F_x(x, c)\,\mathrm{d}x - \int_a^b F_x(x, d)\,\mathrm{d}x = -\int_a^b\!\int_c^d \frac{\partial F_x}{\partial y}\,\mathrm{d}y\,\mathrm{d}x , $$
theo định lí cơ bản của giải tích theo $y$. Đó là số hạng thứ hai ở vế phải của @eq:ith-green. Số hạng chứa $F_y$ cho số hạng thứ nhất theo cách tương tự, với $x$ và $y$ đổi chỗ cho nhau. Một miền có hình dạng khác được cắt thành các hình chữ nhật, như trong @fig:ith-loop-splitter, hoặc thành các dải có cạnh trên và cạnh dưới là các đường cong.

::: figure fig:ith-green-region {fig=f3-08-green-region width=0.8}
Một miền $D$ trong mặt phẳng với biên $C$ đi ngược chiều kim đồng hồ, sao cho $D$ ở bên trái các mũi tên. Một miền có lỗ thì có thêm biên thứ hai là mép của lỗ, đi theo chiều kim đồng hồ (màu nhấn), để miền vẫn ở bên trái.
:::

::: figure fig:ith-green-rectangle {fig=f3-08-green-rectangle width=0.7}
Định lí Green trên một hình chữ nhật. Với số hạng chứa $F_x$, chỉ cạnh dưới (theo $+x$) và cạnh trên (theo $-x$, màu nhấn) được tính. Hiệu của $F_x$ giữa cạnh trên và cạnh dưới, tại mỗi $x$, là tích phân của $\partial F_x/\partial y$ dọc lên theo dải giữa chúng (tô xám).
:::

## Tính diện tích từ đường biên

Trường $\mathbf{F} = \tfrac{1}{2}(-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}})$ có $\partial F_y/\partial x - \partial F_x/\partial y = \tfrac{1}{2} + \tfrac{1}{2} = 1$. Vậy theo định lí Green, diện tích của $D$ là một tích phân quanh đường biên:
$$ A = \frac{1}{2} \oint_C \left( x\,\mathrm{d}y - y\,\mathrm{d}x \right) . $$ {#eq:ith-area}
Vậy muốn biết diện tích của một thửa ruộng, bạn chỉ cần đi một vòng quanh nó. Một ứng dụng trên điện thoại làm đúng như thế: nó ghi lại các điểm trên đường bạn đi và cộng tích phân trên các đoạn thẳng nối chúng. Diện tích kế (planimeter) thì làm việc trên bản đồ: bạn vạch theo đường biên của thửa ruộng, và một bánh xe cộng dồn tích phân. Với một elip có các bán trục $a$ và $b$, đường biên $x = a\cos\theta$, $y = b\sin\theta$ cho $x\,\mathrm{d}y - y\,\mathrm{d}x = ab\,\mathrm{d}\theta$, nên $A = \pi a b$.

## Định lí

Ta cũng cắt một mặt cong thành các vòng nhỏ theo cách đó, mỗi vòng có pháp tuyến riêng, và được định lí dưới đây. Kelvin viết định lí này cho Stokes trong một lá thư năm 1850, và Stokes đưa nó thành một câu hỏi trong kì thi Giải thưởng Smith ở Cambridge năm 1854 [@katz1979].

::: theorem thm:ith-stokes (Định lí Stokes) {lean="none: the divergence and Stokes theorems on curved surfaces in R^3 are not in Mathlib at the pin"}
Cho $S$ là một mặt định hướng, trơn từng mảnh, với pháp tuyến đơn vị $\hat{\mathbf{n}}$, có biên là một đường cong kín $C$, trơn từng mảnh, có chiều đi ứng với $\hat{\mathbf{n}}$ theo quy tắc bàn tay phải. Cho $\mathbf{F}$ là một trường vectơ mà các thành phần có các đạo hàm riêng cấp một liên tục trên $S$ và trên $C$. Khi đó
$$ \oint_C \mathbf{F}\cdot\mathrm{d}\mathbf{r} = \int_S (\nabla\times\mathbf{F})\cdot\hat{\mathbf{n}}\,\mathrm{d}A . $$ {#eq:ith-stokes}
:::

Vế trái là lưu số của Chương 7; vế phải là thông lượng của rôta. "Định hướng" có nghĩa là mặt có hai phía và ta chọn một phía. Ở mọi nơi, pháp tuyến $\hat{\mathbf{n}}$ chỉ ra khỏi phía đó, không có chỗ nào nhảy đột ngột. Nếu bạn đi dọc theo $C$ với đầu hướng theo $\hat{\mathbf{n}}$ thì mặt ở bên trái bạn. Định lí Green là trường hợp mặt phẳng với $\hat{\mathbf{n}} = \hat{\mathbf{z}}$. @eq:bsv-stokes dùng định lí này cho từ trường. Chứng minh có trong Math 3.0 (math3:N2, Chương 15), và [@schey2005, Chapter III] cũng xây dựng định lí từ các vòng nhỏ. Bạn sẽ tìm thấy thêm nhiều ví dụ có lời giải trong [@griffiths2017, Chapter 1], [@boas2006, Chapter 6] và [@riley2006, Chapter 11].

## Mọi mặt có cùng một biên

Vế trái chỉ phụ thuộc vào đường cong $C$. Vì thế vế phải cũng phải như nhau với mọi mặt có biên $C$: một đĩa phẳng, một cái bát như trong @fig:ith-bowl-disc, hay một chiếc tất dài có miệng là $C$.

::: figure fig:ith-bowl-disc {fig=f3-08-bowl-disc width=0.8 interactive=bowl-disc}
Một đường tròn $C$ bán kính $R$ trong mặt phẳng $z = 0$, và hai mặt nhận nó làm biên: đĩa phẳng và một cái bát (nửa mặt cầu) bên dưới. Trường ở đây là rôta của chuyển động của một mâm quay, $2\omega\,\hat{\mathbf{z}}$, vẽ bằng các mũi tên. Thông lượng của trường này qua đĩa và qua bát (màu nhấn) đều bằng $2\omega\pi R^2$. Một cái bát sâu hơn, hay một chiếc tất dài, cũng có cùng thông lượng.
:::

Định lí divergence cho biết vì sao. Đĩa và bát cùng nhau bao kín một miền. Pháp tuyến hướng ra ngoài của mặt kín này trùng với pháp tuyến của một mặt và ngược với pháp tuyến của mặt kia. Vậy hiệu của hai thông lượng của $\nabla\times\mathbf{F}$ là tích phân của $\nabla\cdot(\nabla\times\mathbf{F})$ trên miền. Chương 6 đã tìm ra rằng divergence của một rôta bằng không, với một trường có các đạo hàm cấp hai liên tục. Vậy hiệu đó bằng không, và hai định lí của chương này phù hợp với nhau.

::: figure fig:ith-circle-circulation {fig=f3-08-circle-circulation width=0.8}
Vận tốc trên một mâm quay bán kính \qty{0.15}{m} quay 33⅓ vòng mỗi phút, vẽ bằng các mũi tên của $\mathbf{v} = \omega(-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}})$. Tốc độ tăng tỉ lệ với khoảng cách tới tâm. Lưu số quanh vành (màu nhấn) bằng $2\pi\omega R^2$. Rôta bằng $2\omega$ tại mọi điểm, kể cả ở xa tâm, nơi một bánh xe cánh gạt nhỏ trên mặt mâm sẽ quay với tốc độ góc $\omega$.
:::

::: example ex:ith-turntable (Lưu số của một mâm quay)
Một mâm quay bán kính $R = \qty{0.15}{m}$ quay với $\omega = \qty{3.4907}{rad/s}$, tức là 33⅓ vòng mỗi phút (@fig:ith-circle-circulation). Vận tốc của mặt mâm là $\mathbf{v} = \omega(-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}})$. Tìm lưu số của $\mathbf{v}$ quanh vành theo hai cách, và thông lượng của rôta qua một cái bát có vành làm biên.

*Ước lượng.* Vành, dài khoảng \qty{1}{m}, chuyển động với tốc độ khoảng $\qty{3.5}{rad/s} \times \qty{0.15}{m} = \qty{0.5}{m/s}$, nên lưu số gần \qty{0.5}{m^2/s}.

*Quanh vành.* Trên vành, $\mathbf{v}$ hướng dọc theo vành, với độ lớn $\omega R$, nên
$$ \Gamma = \omega R \times 2\pi R = 2\pi\omega R^2 = \qty{0.4935}{m^2/s} . $$

*Rôta.* Rôta của $\mathbf{v}$ có thành phần $z$ là $\partial v_y/\partial x - \partial v_x/\partial y = \omega + \omega = 2\omega$, bằng \qty{6.981}{1/s} tại mọi điểm. Thông lượng của rôta qua đĩa là $2\omega \times \pi R^2 = \qty{0.4935}{m^2/s}$, như @eq:ith-stokes nói.

*Bát.* Thông lượng của vectơ không đổi $2\omega\,\hat{\mathbf{z}}$ qua một mặt có vành làm biên bằng $2\omega$ nhân với diện tích có dấu của hình chiếu của mặt lên mặt phẳng của vành. Hình chiếu của một cái bát là cái đĩa, nên bát có cùng thông lượng, \qty{0.4935}{m^2/s}.

*Kiểm tra.* Rôta $2\omega$ bằng hai lần tốc độ quay, như Chương 6 đã tìm ra với một vật quay như một khối cứng. Về đơn vị: $(\mathrm{1/s})\,\mathrm{m^2} = \mathrm{m^2/s}$.
:::

## Khi nào định lí không áp dụng được

Định lí Stokes cần một mặt có hai phía. Hãy xoắn một dải giấy nửa vòng rồi dán hai đầu lại: dải Möbius này chỉ có một phía. Mang một pháp tuyến đi hết một vòng quanh dải, bạn thấy nó quay về với hướng ngược lại, nên thông lượng qua dải không có nghĩa. Nhưng mỗi đường cong kín cũng là biên của một mặt có hai phía. Vậy giới hạn này nằm ở mặt mà bạn chọn, không nằm ở đường cong.

Định lí cũng cần một trường trơn trên toàn bộ mặt. Một mặt có biên là một vòng quanh dây dẫn phải cắt qua dây, nơi rôta của từ trường của dây khác không (@sec:ith-faraday-ampere).

Điều này quyết định khi nào một trường có thế. Một miền gọi là đơn liên nếu mỗi vòng kín trong miền là biên của một mặt cũng nằm trong miền, như một quả cầu, một cái hộp, hay toàn bộ không gian. Nếu $\nabla\times\mathbf{F} = \mathbf{0}$ trong một miền như vậy, thì theo định lí Stokes, lưu số quanh mỗi vòng bằng không. Trong miền đó, công của $\mathbf{F}$ không phụ thuộc vào đường đi, và $\mathbf{F} = -\nabla U$ với một thế $U$, như trong Chương 7. Trong một miền có lỗ xuyên qua, như không gian quanh một dây dẫn, một vòng quanh lỗ không là biên của mặt nào nằm trong miền. Ở đó, một trường có rôta bằng không vẫn có thể có lưu số khác không, như từ trường của dây dẫn (@fig:ith-wire-hole).

::: check chk:ith-stokes
1. Dùng @eq:ith-area để tìm diện tích của tam giác có các đỉnh $(0, 0)$, $(a, 0)$ và $(0, b)$.
2. Tìm lưu số của $\mathbf{F} = y\,\hat{\mathbf{x}}$ quanh đường tròn đơn vị trong mặt phẳng $xy$, đi ngược chiều kim đồng hồ, theo hai cách: bằng tích phân quanh đường tròn và bằng định lí Stokes.
3. Chứng tỏ, bằng định lí divergence, rằng thông lượng của một rôta $\nabla\times\mathbf{F}$ ra khỏi mọi mặt kín bằng không, và cho biết điều này có nghĩa gì với biên của một mặt kín.
:::
