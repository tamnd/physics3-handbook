---
title: Định lí Stokes
source: content/F3-mathematical-methods-for-physics-i/08-integral-theorems/04-ith-stokes-theorem.md
source_hash: "2d10dad5"
translator: agent
reviewed_by: ""
---

Định lí divergence đến từ các hộp nhỏ có các mặt chung triệt tiêu nhau. Định lí Stokes đến từ các vòng nhỏ có các cạnh chung triệt tiêu nhau. Chương 6 đã cho rôta của một trường qua lưu số quanh một vòng nhỏ, trên một đơn vị diện tích của vòng. Ở đây ta cộng nhiều vòng nhỏ trên một mặt, và tổng trở thành lưu số quanh biên của mặt.

## Lưu số quanh một vòng nhỏ

Lấy một trường $\mathbf{F}$ và một hình chữ nhật nhỏ trong mặt phẳng $xy$, có góc tại $(x, y)$ và các cạnh $\Delta x$ và $\Delta y$, đi ngược chiều kim đồng hồ khi nhìn từ phía $+z$. Cạnh dưới, đi theo $+x$, cho khoảng $F_x(x, y)\,\Delta x$, và cạnh trên, đi theo $-x$, cho khoảng $-F_x(x, y + \Delta y)\,\Delta x$. Cùng nhau chúng cho $-(\partial F_x/\partial y)\,\Delta x\,\Delta y$. Cạnh phải và cạnh trái cho $(\partial F_y/\partial x)\,\Delta x\,\Delta y$ theo cách tương tự. Vậy lưu số quanh vòng nhỏ là
$$ \oint_\text{loop} \mathbf{F}\cdot\mathrm{d}\mathbf{r} \approx \left( \frac{\partial F_y}{\partial x} - \frac{\partial F_x}{\partial y} \right) \Delta x\,\Delta y = (\nabla\times\mathbf{F})\cdot\hat{\mathbf{z}}\,\Delta A , $$ {#eq:ith-loop-circulation}
với $\Delta A = \Delta x\,\Delta y$. Với một vòng nhỏ nghiêng tùy ý, kết quả tương tự đúng khi thay $\hat{\mathbf{z}}$ bằng pháp tuyến đơn vị $\hat{\mathbf{n}}$ của vòng. Pháp tuyến được chọn theo quy tắc bàn tay phải: khum các ngón tay của bàn tay phải theo chiều đi quanh vòng, và ngón cái chỉ theo $\hat{\mathbf{n}}$. Đây là định nghĩa rôta của Chương 6, đọc theo chiều ngược lại. Thành phần của rôta theo một pháp tuyến là lưu số trên một đơn vị diện tích của một vòng nhỏ vuông góc với pháp tuyến đó.

## Hai vòng có chung một cạnh

Hãy đặt hai vòng nhỏ cạnh nhau, cả hai đều đi ngược chiều kim đồng hồ, sao cho chúng có chung một cạnh, như trong @fig:ith-two-loops. Vòng trái đi lên theo cạnh chung, và vòng phải đi xuống theo cạnh đó. Hai đóng góp của cạnh chung là cùng một tích phân với dấu ngược nhau, nên chúng triệt tiêu khi bạn cộng hai vòng. Phần còn lại là lưu số quanh biên ngoài của cặp vòng, tức là vòng quanh hình chữ nhật mà hai vòng ghép thành.

::: figure fig:ith-two-loops {fig=f3-08-two-loops width=0.8}
Hai vòng nhỏ có chung một cạnh, cả hai đều đi ngược chiều kim đồng hồ. Vòng trái đi lên theo cạnh chung và vòng phải đi xuống theo cạnh đó (màu nhấn), nên cạnh chung triệt tiêu trong tổng. Tổng của hai lưu số là lưu số quanh biên ngoài của cặp vòng.
:::

Hãy cắt một mặt thành một lưới các vòng nhỏ, tất cả đi theo cùng một chiều, như trong @fig:ith-loop-splitter. Mỗi cạnh bên trong thuộc về hai vòng và được đi qua một lần theo mỗi chiều, nên nó triệt tiêu. Mỗi cạnh trên biên ngoài chỉ thuộc về một vòng và được giữ lại. Tổng các lưu số của các vòng nhỏ là lưu số quanh biên. Theo @eq:ith-loop-circulation, mỗi vòng nhỏ cho $(\nabla\times\mathbf{F})\cdot\hat{\mathbf{n}}\,\Delta A$, và khi các vòng nhỏ dần, tổng trở thành thông lượng của rôta qua mặt.

::: figure fig:ith-loop-splitter {fig=f3-08-loop-splitter width=0.8 interactive=loop-splitter}
Một hình vuông trong trường phẳng $\mathbf{F} = (-y + 0{,}3x^2,\ x)$, được cắt thành $1$, $4$, $16$ và $64$ hình vuông nhỏ, mỗi hình vuông đi ngược chiều kim đồng hồ. Trong các khung hình có 1, 4 và 16 hình vuông, mỗi hình vuông nhỏ ghi lưu số của nó, và mỗi cạnh bên trong mang hai mũi tên chỉ ngược chiều nhau. Bản tương tác có một thanh trượt cho số lần cắt: tổng các lưu số nhỏ luôn bằng lưu số quanh biên ngoài (màu nhấn), bằng 2 lần diện tích của hình vuông.
:::

## Định lí Green trong mặt phẳng

Cho $D$ là một miền phẳng, bị chặn, trong mặt phẳng $xy$, có đường cong biên $C$ kín và trơn từng mảnh. Cho $C$ đi ngược chiều kim đồng hồ, sao cho $D$ ở bên trái bạn khi bạn đi dọc theo nó. Với một trường mà các thành phần có các đạo hàm riêng cấp một liên tục trên $D$ và trên $C$, tổng của các vòng nhỏ cho
$$ \oint_C \left( F_x\,\mathrm{d}x + F_y\,\mathrm{d}y \right) = \iint_D \left( \frac{\partial F_y}{\partial x} - \frac{\partial F_x}{\partial y} \right) \mathrm{d}x\,\mathrm{d}y . $$ {#eq:ith-green}
Đây là định lí Green trong mặt phẳng. Nó mang tên George Green, người có tiểu luận năm 1828 chứa các kết quả loại này trong không gian. Cauchy phát biểu dạng trong mặt phẳng vào năm 1846, và Riemann chứng minh nó vào năm 1851 [@katz1979]. Math 3.0 cho chứng minh (math3:N2, Chương 13). @fig:ith-green-region cho thấy miền và chiều của biên.

::: figure fig:ith-green-region {fig=f3-08-green-region width=0.8}
Một miền $D$ trong mặt phẳng với biên $C$ đi ngược chiều kim đồng hồ, sao cho $D$ ở bên trái các mũi tên. Một miền có lỗ thủng có biên thứ hai, là mép của lỗ, được đi theo chiều kim đồng hồ (màu nhấn), để miền vẫn ở bên trái.
:::

Với một hình chữ nhật, chứng minh chỉ cần vài dòng, và @fig:ith-green-rectangle cho thấy nó. Lấy hình chữ nhật $a \le x \le b$, $c \le y \le d$, và xét trước số hạng chứa $F_x$. Trên cạnh dưới, tại $y = c$, đường cong đi theo $+x$, và trên cạnh trên, tại $y = d$, nó đi theo $-x$. Trên hai cạnh bên, $x$ không thay đổi, và $\mathrm{d}x = 0$. Vậy vế trái cho
$$ \int_a^b F_x(x, c)\,\mathrm{d}x - \int_a^b F_x(x, d)\,\mathrm{d}x = -\int_a^b\!\int_c^d \frac{\partial F_x}{\partial y}\,\mathrm{d}y\,\mathrm{d}x , $$
theo định lí cơ bản của giải tích theo $y$. Đó là số hạng thứ hai ở vế phải của @eq:ith-green. Số hạng chứa $F_y$ cho số hạng thứ nhất theo cách tương tự, với vai trò của $x$ và $y$ đổi chỗ cho nhau. Một miền có hình dạng khác được cắt thành các hình chữ nhật, như trong @fig:ith-loop-splitter, hoặc thành các dải có cạnh trên và cạnh dưới là các đường cong.

::: figure fig:ith-green-rectangle {fig=f3-08-green-rectangle width=0.7}
Định lí Green trên một hình chữ nhật. Với số hạng chứa $F_x$, chỉ cạnh dưới (theo $+x$) và cạnh trên (theo $-x$, màu nhấn) được tính. Hiệu của $F_x$ giữa cạnh trên và cạnh dưới, tại mỗi $x$, là tích phân của $\partial F_x/\partial y$ dọc lên theo dải giữa chúng (tô xám).
:::

## Diện tích từ biên của nó

Hãy chọn một trường có rôta bằng 1 trong mặt phẳng, như $\mathbf{F} = \tfrac{1}{2}(-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}})$: khi đó $\partial F_y/\partial x - \partial F_x/\partial y = \tfrac{1}{2} + \tfrac{1}{2} = 1$. Định lí Green cho diện tích của $D$ dưới dạng một tích phân quanh biên của nó:
$$ A = \frac{1}{2} \oint_C \left( x\,\mathrm{d}y - y\,\mathrm{d}x \right) . $$ {#eq:ith-area}
Một diện tích kế (planimeter) là một dụng cụ thực hiện tích phân này bằng tay: bạn dùng đầu dò của nó vạch theo đường biên của một thửa ruộng trên một bản đồ, và một bánh xe cộng dồn tích phân và cho diện tích. Ứng dụng trên điện thoại cho diện tích của một thửa ruộng từ các điểm mà bạn đi bộ vòng quanh cũng làm phép cộng đó, trên các đoạn thẳng giữa các điểm.

::: example ex:ith-planimeter (Diện tích của một elip từ biên của nó)
Một elip có các bán trục $a = \qty{0.20}{m}$ và $b = \qty{0.10}{m}$. Tìm diện tích của nó từ @eq:ith-area.

*Ước lượng.* Elip nằm vừa trong một hình chữ nhật $\qty{0.40}{m} \times \qty{0.20}{m} = \qty{0.080}{m^2}$, và nó chiếm hơn ba phần tư hình chữ nhật một chút, nên diện tích gần \qty{0.06}{m^2}.

*Biên.* Đi theo biên với $x = a\cos\theta$, $y = b\sin\theta$, với $\theta$ từ 0 đến $2\pi$. Khi đó $\mathrm{d}x = -a\sin\theta\,\mathrm{d}\theta$ và $\mathrm{d}y = b\cos\theta\,\mathrm{d}\theta$, và
$$ x\,\mathrm{d}y - y\,\mathrm{d}x = ab\,(\cos^2\theta + \sin^2\theta)\,\mathrm{d}\theta = ab\,\mathrm{d}\theta . $$

*Diện tích.* Tích phân quanh biên bằng $2\pi ab$, nên
$$ A = \frac{1}{2} \times 2\pi ab = \pi a b = \qty{0.06283}{m^2} . $$

*Kiểm tra.* Với $a = b$, elip là một đường tròn và diện tích là $\pi a^2$. Elip chiếm $\pi/4 = 0{,}785$ hình chữ nhật của nó, như ước lượng đã đoán. Về đơn vị: $x\,\mathrm{d}y$ là một độ dài nhân một độ dài, tức là một diện tích.
:::

## Định lí

Một mặt trong không gian mà không phẳng cũng được cắt thành các vòng nhỏ theo cách đó, mỗi vòng có pháp tuyến riêng, và các cạnh bên trong triệt tiêu như trước. Kết quả là định lí mà Kelvin viết cho Stokes trong một lá thư năm 1850, và Stokes đã đặt nó thành một câu hỏi trong kì thi Giải thưởng Smith ở Cambridge năm 1854 [@katz1979].

::: theorem thm:ith-stokes (Định lí Stokes) {lean="none: the divergence and Stokes theorems on curved surfaces in R^3 are not in Mathlib at the pin"}
Cho $S$ là một mặt định hướng, trơn từng mảnh, với pháp tuyến đơn vị $\hat{\mathbf{n}}$, có biên là một đường cong kín $C$, trơn từng mảnh, đi theo chiều mà quy tắc bàn tay phải cho cùng với $\hat{\mathbf{n}}$. Cho $\mathbf{F}$ là một trường vectơ mà các thành phần có các đạo hàm riêng cấp một liên tục trên $S$ và trên $C$. Khi đó
$$ \oint_C \mathbf{F}\cdot\mathrm{d}\mathbf{r} = \int_S (\nabla\times\mathbf{F})\cdot\hat{\mathbf{n}}\,\mathrm{d}A . $$ {#eq:ith-stokes}
:::

Vế trái là lưu số của Chương 7 quanh biên. Vế phải là thông lượng của rôta qua mặt. "Định hướng" có nghĩa là mặt có hai phía và ta chọn một trong hai phía đó, với $\hat{\mathbf{n}}$ chỉ ra khỏi phía đó, một cách liên tục trên toàn bộ mặt. Chiều của $C$ đi cùng với lựa chọn này: đi dọc theo $C$ với người đứng thẳng, đầu hướng theo $\hat{\mathbf{n}}$, thì mặt ở bên trái bạn. Định lí Green là trường hợp của một mặt phẳng nằm trong mặt phẳng $xy$ với $\hat{\mathbf{n}} = \hat{\mathbf{z}}$. E1 dùng định lí này cho từ trường trong @eq:bsv-stokes. Math 3.0 cho chứng minh (math3:N2, Chương 15). [@schey2005, Chapter III] xây dựng định lí từ các vòng nhỏ như ta đã làm, và [@griffiths2017, Chapter 1], [@boas2006, Chapter 6] và [@riley2006, Chapter 11] cho thêm nhiều ví dụ có lời giải về cả hai định lí.

## Mọi mặt có cùng một biên

Định lí chứa một điều bất ngờ. Vế trái chỉ phụ thuộc vào đường cong $C$. Vậy vế phải phải như nhau với mọi mặt có biên $C$: một đĩa phẳng, một cái bát, hay một chiếc tất dài có miệng là $C$. @fig:ith-bowl-disc cho thấy một đĩa và một cái bát trên cùng một đường tròn.

::: figure fig:ith-bowl-disc {fig=f3-08-bowl-disc width=0.8 interactive=bowl-disc}
Một đường tròn $C$ bán kính $R$ trong mặt phẳng $z = 0$, với hai mặt có nó làm biên: đĩa phẳng và một cái bát (một nửa mặt cầu) bên dưới. Trường là rôta của dòng chảy trên một mâm quay, $2\omega\,\hat{\mathbf{z}}$, vẽ bằng các mũi tên. Thông lượng của nó qua đĩa và qua bát (màu nhấn) đều bằng $2\omega\pi R^2$. Bản tương tác cho bạn thay đổi độ sâu của bát, từ một đĩa phẳng đến một chiếc tất dài: thông lượng không đổi.
:::

Định lí divergence cho biết vì sao. Hãy lấy đĩa và bát cùng nhau. Chúng bao kín một miền, và trên mặt kín này pháp tuyến hướng ra ngoài là pháp tuyến của một mặt và là trừ pháp tuyến của mặt kia. Do đó thông lượng của $\nabla\times\mathbf{F}$ ra khỏi mặt kín là hiệu của hai thông lượng. Theo định lí divergence, nó là tích phân của $\nabla\cdot(\nabla\times\mathbf{F})$ trên miền, và Chương 6 đã tìm ra rằng divergence của một rôta bằng không với một trường có các đạo hàm cấp hai liên tục. Vậy hiệu bằng không, và hai định lí của chương này phù hợp với nhau.

Dòng chảy trên một mâm quay trong @fig:ith-circle-circulation là một trường mà bạn có thể nhìn thấy rôta của nó.

::: figure fig:ith-circle-circulation {fig=f3-08-circle-circulation width=0.8}
Dòng chảy trên một mâm quay bán kính \qty{0.15}{m} quay 33⅓ vòng mỗi phút, vẽ bằng các mũi tên của $\mathbf{v} = \omega(-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}})$. Tốc độ tăng tỉ lệ với khoảng cách tới tâm. Lưu số quanh vành (màu nhấn) bằng $2\pi\omega R^2$. Rôta bằng $2\omega$ tại mọi điểm, kể cả tại các điểm ở xa tâm, nơi một bánh xe cánh gạt nhỏ trên mặt mâm sẽ quay với tốc độ góc $\omega$.
:::

::: example ex:ith-turntable (Lưu số của một mâm quay)
Một mâm quay bán kính $R = \qty{0.15}{m}$ quay với $\omega = \qty{3.4907}{rad/s}$, tức là 33⅓ vòng mỗi phút. Vận tốc của mặt mâm là $\mathbf{v} = \omega(-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}})$. Tìm lưu số của $\mathbf{v}$ quanh vành theo hai cách, và thông lượng của rôta qua một cái bát có vành làm biên.

*Ước lượng.* Vành chuyển động với tốc độ khoảng $\qty{3.5}{rad/s} \times \qty{0.15}{m} = \qty{0.5}{m/s}$, và vành dài khoảng \qty{1}{m}, nên lưu số gần \qty{0.5}{m^2/s}.

*Quanh vành.* Trên vành, $\mathbf{v}$ hướng dọc theo vành, với độ lớn $\omega R$, nên lưu số bằng tốc độ nhân với chiều dài của vành:
$$ \Gamma = \omega R \times 2\pi R = 2\pi\omega R^2 = \qty{0.4935}{m^2/s} . $$

*Rôta.* Rôta của $\mathbf{v}$ có thành phần $z$ là $\partial v_y/\partial x - \partial v_x/\partial y = \omega + \omega = 2\omega$, bằng \qty{6.981}{1/s} tại mọi điểm. Thông lượng của rôta qua đĩa là $2\omega \times \pi R^2 = \qty{0.4935}{m^2/s}$, như @eq:ith-stokes nói.

*Bát.* Rôta là vectơ không đổi $2\omega\,\hat{\mathbf{z}}$. Thông lượng của nó qua một mặt bất kì có vành làm biên bằng $2\omega$ nhân với diện tích có dấu của hình chiếu của mặt lên mặt phẳng của vành. Một phần gập ngược lại được tính với dấu trừ. Với một cái bát, hình chiếu đó là cái đĩa. Vậy bát có cùng thông lượng, \qty{0.4935}{m^2/s}.

*Kiểm tra.* Rôta $2\omega$ bằng hai lần tốc độ quay, như Chương 6 đã tìm ra với một vật quay như một khối. Về đơn vị: $(\mathrm{1/s})\,\mathrm{m^2} = \mathrm{m^2/s}$, đơn vị của lưu số của một vận tốc.
:::

## Khi nào định lí không áp dụng được

Định lí Stokes cần một mặt có hai phía. Một dải Möbius, một dải băng có một nửa vòng xoắn, chỉ có một phía: một pháp tuyến được mang đi một vòng quanh dải sẽ quay về với hướng ngược lại. Không có cách chọn $\hat{\mathbf{n}}$ nào liên tục trên dải, và thông lượng qua nó không có nghĩa. Mỗi mặt có biên là một đường cong kín đều có thể thay bằng một mặt có hai phía, nên giới hạn này là về việc chọn mặt, không phải về đường cong.

Định lí cũng cần một trường trơn trên toàn bộ mặt. Từ trường của một dây dẫn thẳng dài có rôta bằng không tại mọi điểm ở ngoài dây, thế mà lưu số của nó quanh dây không bằng không. Một mặt có biên là một vòng quanh dây phải cắt qua dây, nơi trường không trơn, hoặc nơi rôta khác không nếu dây có bề dày. @sec:ith-faraday-ampere tính kĩ điều này, và @fig:ith-wire-hole cho thấy nó.

Cùng điểm đó quyết định khi nào một trường có thế. Nếu $\nabla\times\mathbf{F} = \mathbf{0}$ trong một miền, và mỗi vòng kín trong miền là biên của một mặt nằm trong miền, thì lưu số quanh mỗi vòng bằng không theo định lí Stokes. Một miền loại này là miền đơn liên: một quả cầu, một hộp, hay toàn bộ không gian. Trong một miền như vậy, công của $\mathbf{F}$ từ một điểm tới một điểm khác không phụ thuộc vào đường đi, và $\mathbf{F} = -\nabla U$ với một thế $U$, như Chương 7 đã xây dựng. Hãy lấy một miền có một lỗ xuyên qua, như không gian quanh một dây dẫn. Một vòng quanh lỗ không là biên của mặt nào trong miền, và một trường có rôta bằng không vẫn có thể có lưu số.

::: check chk:ith-stokes
1. Dùng @eq:ith-area để tìm diện tích của tam giác có các đỉnh $(0, 0)$, $(a, 0)$ và $(0, b)$.
2. Tìm lưu số của $\mathbf{F} = y\,\hat{\mathbf{x}}$ quanh đường tròn đơn vị trong mặt phẳng $xy$, đi ngược chiều kim đồng hồ, theo hai cách: bằng tích phân quanh đường tròn và bằng định lí Stokes.
3. Chứng tỏ, bằng định lí divergence, rằng thông lượng của một rôta $\nabla\times\mathbf{F}$ ra khỏi mọi mặt kín bằng không, và cho biết điều này có nghĩa gì với biên của một mặt kín.
:::
