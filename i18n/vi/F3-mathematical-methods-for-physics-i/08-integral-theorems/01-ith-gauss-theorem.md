---
title: Định lí divergence
source: content/F3-mathematical-methods-for-physics-i/08-integral-theorems/01-ith-gauss-theorem.md
source_hash: "263b475d"
translator: agent
reviewed_by: ""
---

Chương 6 đã cho divergence của một trường là thông lượng ra khỏi một hộp nhỏ, trên một đơn vị thể tích. Ở đây ta đi theo chiều ngược lại: cắt một miền lớn thành các hộp nhỏ, và thông lượng của chúng cộng lại thành thông lượng ra khỏi toàn bộ mặt bao của miền. Đó là định lí divergence. Mục này làm cho ý tưởng đó chính xác và nói khi nào nó đúng.

## Thông lượng ra khỏi một hộp nhỏ

Lấy một trường $\mathbf{F}$ và một hộp nhỏ có các cạnh $\Delta x$, $\Delta y$ và $\Delta z$ tại điểm $(x, y, z)$. Thông lượng ra qua mặt tại $x + \Delta x$ vào khoảng $F_x(x + \Delta x, y, z)\,\Delta y\,\Delta z$, và thông lượng ra qua mặt tại $x$ vào khoảng $-F_x(x, y, z)\,\Delta y\,\Delta z$, vì ở đó pháp tuyến hướng ra ngoài chỉ theo $-\hat{\mathbf{x}}$. Hai mặt cùng nhau cho $(\partial F_x/\partial x)\,\Delta x\,\Delta y\,\Delta z$. Hai cặp mặt còn lại cho kết quả tương tự với $y$ và $z$, nên thông lượng ra khỏi hộp là
$$ \oint_\text{box} \mathbf{F}\cdot\hat{\mathbf{n}}\,\mathrm{d}A \approx \left( \frac{\partial F_x}{\partial x} + \frac{\partial F_y}{\partial y} + \frac{\partial F_z}{\partial z} \right) \Delta V = (\nabla\cdot\mathbf{F})\,\Delta V , $$ {#eq:ith-box-flux}
với $\Delta V = \Delta x\,\Delta y\,\Delta z$. Sai số giảm nhanh hơn thể tích khi bạn thu nhỏ hộp. Đây là định nghĩa của Chương 6 đọc theo chiều ngược lại: divergence là thông lượng trên một đơn vị thể tích.

## Hai hộp có chung một mặt

Hãy đặt hai hộp nhỏ cạnh nhau, sao cho chúng có chung một mặt, như trong @fig:ith-two-boxes. Pháp tuyến hướng ra ngoài của mặt chung chỉ theo $+\hat{\mathbf{x}}$ với hộp trái và theo $-\hat{\mathbf{x}}$ với hộp phải. Vậy hai thông lượng qua nó là cùng một con số với hai dấu ngược nhau. Trong tổng, mặt chung bị loại đi. Phần còn lại là thông lượng ra khỏi mười mặt ngoài, tức là các mặt của hộp lớn mà hai hộp ghép thành.

::: figure fig:ith-two-boxes {fig=f3-08-two-boxes width=0.8}
Hai hộp có chung một mặt (tô xám), trong một trường vẽ bằng các mũi tên. Pháp tuyến hướng ra ngoài của mặt chung chỉ theo $+\hat{\mathbf{x}}$ với hộp trái và theo $-\hat{\mathbf{x}}$ với hộp phải (màu nhấn). Thông lượng của nó được tính một lần với mỗi dấu, nên hai hộp cùng nhau cho thông lượng ra khỏi mười mặt ngoài.
:::

Điều đó cũng đúng với một miền được cắt thành một số hộp nhỏ bất kì. Mỗi mặt bên trong thuộc về hai hộp, với hai pháp tuyến ngược nhau, và thông lượng qua nó triệt tiêu. Mỗi mặt bên ngoài chỉ thuộc về một hộp, nên tổng các thông lượng ra khỏi mọi hộp là thông lượng ra khỏi mặt ngoài. Theo @eq:ith-box-flux, mỗi hộp cho $(\nabla\cdot\mathbf{F})\,\Delta V$, và tổng trên các hộp là một tổng Riemann, như trong Chương 4. Khi các hộp nhỏ dần, nó trở thành tích phân của divergence trên miền.

Một miền có mặt cong không khớp với các hộp: các hộp ở mép tạo thành một hình bậc thang, như trong @fig:ith-region-boxes. Khi các hộp nhỏ dần, thông lượng ra khỏi hình bậc thang tiến tới thông lượng ra khỏi mặt cầu, vì trường trơn và mỗi mặt của một bậc đều hướng theo một trục. Trên một mảnh nhỏ của mặt cầu, các mặt của các bậc hướng theo $x$ cộng lại thành diện tích của mảnh nhân với $n_x$, và điều tương tự đúng với $y$ và $z$. Diện tích của hình bậc thang không tiến tới diện tích của mặt cầu, nhưng ba tổng này thì có, và thông lượng chỉ cần chúng. Bước này là phần khó của chứng minh, và Math 3.0 cho chứng minh đó (math3:N2, Chương 15).

::: figure fig:ith-region-boxes {fig=f3-08-region-boxes width=1}
Một mặt cắt qua một quả cầu bán kính 1 trong trường $\mathbf{F} = (x + y^2,\ y,\ z)$, được lấp đầy bằng các hình lập phương có cạnh 1/2, 1/4 và 1/8. Các hình lập phương có tâm nằm trong quả cầu được tô xám, và đường màu nhấn là mặt ngoài của hình bậc thang. Bên dưới mỗi mặt cắt là tổng các thông lượng ra khỏi các hình lập phương, bằng 3 lần thể tích của hình bậc thang, và thông lượng ra khỏi mặt cầu, $4\pi = 12{,}57$. Ba tổng 12,00, 13,13 và 12,75 nằm ở hai phía của $4\pi$ và tiến dần tới nó khi các hình lập phương nhỏ dần.
:::

@fig:ith-box-splitter cho bạn tự chia một miền trong một mặt phẳng. Mỗi lần chia đôi cạnh cho số hình vuông gấp bốn (số hộp gấp tám trong không gian). Thông lượng qua mỗi cạnh bên trong triệt tiêu với cạnh sinh đôi của nó, và tổng không thay đổi.

::: figure fig:ith-box-splitter {fig=f3-08-box-splitter width=0.8 interactive=box-splitter}
Một miền hình vuông trong một trường phẳng, được cắt thành $1$, $4$, $16$ và $64$ hình vuông; bản tương tác có một thanh trượt cho số lần cắt. Trong các khung hình có 1, 4 và 16 hình vuông, mỗi hình vuông ghi thông lượng ra ngoài của nó. Mỗi cạnh bên trong mang hai mũi tên ngược chiều, mỗi mũi tên cho một hình vuông. Tổng các con số trong các hình vuông bằng thông lượng ra qua biên ngoài (màu nhấn), với mọi số lần cắt.
:::

## Định lí

::: theorem thm:ith-divergence (Định lí divergence) {lean="none: the divergence and Stokes theorems on curved surfaces in R^3 are not in Mathlib at the pin"}
Cho $V$ là một miền đóng và bị chặn của không gian, có biên $S$ gồm một hay nhiều mặt kín, trơn từng mảnh, với pháp tuyến đơn vị hướng ra ngoài $\hat{\mathbf{n}}$. Cho $\mathbf{F}$ là một trường vectơ mà các thành phần có các đạo hàm riêng cấp một liên tục trên $V$ và trên $S$. Khi đó
$$ \oint_S \mathbf{F}\cdot\hat{\mathbf{n}}\,\mathrm{d}A = \int_V \nabla\cdot\mathbf{F}\,\mathrm{d}V . $$ {#eq:ith-divergence}
:::

Vế trái là thông lượng ra khỏi mặt kín, như trong Chương 7; vòng tròn trên dấu tích phân cho biết mặt là mặt kín. Vế phải là một tích phân bội ba trên miền bên trong. Định lí còn được gọi là định lí Gauss, hay định lí Ostrogradsky, theo tên Mikhail Ostrogradsky, người đã chứng minh nó trong trường hợp tổng quát vào năm 1826. Gauss đã dùng các trường hợp riêng của nó vào năm 1813, và George Green dùng nó vào năm 1828 trong tiểu luận của ông về điện học [@katz1979; @green1828].

Mỗi điều kiện đều có vai trò. Miền bị chặn, để các tích phân hữu hạn. Mặt là mặt kín, để nó có một phía trong và một phía ngoài cho pháp tuyến hướng ra. "Trơn từng mảnh" cho phép một hình lập phương hay một cái lon, có các mặt gặp nhau ở các cạnh; khi đó tích phân trên mặt là tổng trên các mặt thành phần. Trường có các đạo hàm cấp một liên tục tại mỗi điểm của $V$, để divergence xác định và hữu hạn ở mọi nơi bên trong. Vật lí vi phạm điều kiện cuối này thường xuyên nhất, như phần cuối của mục này cho thấy. @sec:gau-divergence cho định lí này với điện trường, và [@purcell2013, Chapter 2] cũng vậy. Để có thêm hình vẽ, hãy đọc [@schey2005, Chapter II] hoặc [@feynman1964, Chapter 3].

## Kiểm tra định lí trên một hình lập phương

@fig:ith-cube-check và @ex:ith-cube kiểm tra định lí trên một hình lập phương.

::: figure fig:ith-cube-check {fig=f3-08-cube-check width=0.7}
Hình lập phương đơn vị $0 \le x, y, z \le 1$ trong trường $\mathbf{F} = x^2\,\hat{\mathbf{x}} + xy\,\hat{\mathbf{y}} + z\,\hat{\mathbf{z}}$. Mỗi mặt ghi thông lượng ra ngoài của nó: 1 ra khỏi mặt $x = 1$, 1/2 ra khỏi mặt $y = 1$ và 1 ra khỏi mặt $z = 1$. Thông lượng bằng 0 ra khỏi ba mặt đi qua gốc tọa độ (màu nhấn), nơi thành phần pháp tuyến của $\mathbf{F}$ bằng không.
:::

::: example ex:ith-cube (Thông lượng ra khỏi một hình lập phương)
Tìm thông lượng của trường $\mathbf{F} = x^2\,\hat{\mathbf{x}} + xy\,\hat{\mathbf{y}} + z\,\hat{\mathbf{z}}$ ra khỏi hình lập phương đơn vị $0 \le x, y, z \le 1$, theo từng mặt và bằng định lí divergence.

*Ước lượng.* Trên các mặt xa, mỗi thành phần của $\mathbf{F}$ nằm giữa 0 và 1 và mỗi mặt có diện tích 1, nên thông lượng ra ngoài là vài đơn vị.

*Theo từng mặt.* Trên mặt $x = 1$, $\mathbf{F}\cdot\hat{\mathbf{n}} = x^2 = 1$, nên thông lượng bằng 1. Trên mặt $y = 1$, $\mathbf{F}\cdot\hat{\mathbf{n}} = x$, nên thông lượng là $\int_0^1\!\int_0^1 x\,\mathrm{d}x\,\mathrm{d}z = 1/2$. Trên mặt $z = 1$, $\mathbf{F}\cdot\hat{\mathbf{n}} = z = 1$, nên thông lượng bằng 1. Trên ba mặt đi qua gốc tọa độ, $\mathbf{F}\cdot\hat{\mathbf{n}}$ là $-x^2$, $-xy$ hay $-z$, và bằng không ở đó. Tổng là $1 + 1/2 + 1 = 5/2$.

*Divergence.* $\nabla\cdot\mathbf{F} = 2x + x + 1 = 3x + 1$. Tích phân của nó trên hình lập phương là
$$ \int_0^1\!\int_0^1\!\int_0^1 (3x + 1)\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z = \frac{3}{2} + 1 = \frac{5}{2} . $$

*Kiểm tra.* Hai cách cho cùng kết quả, như @eq:ith-divergence nói.
:::

Phép tính theo từng mặt cần sáu tích phân, còn divergence chỉ cần một. Với một quả cầu, một cái lon hay một mặt khó mô tả, tích phân bội ba thường là vế dễ tính hơn nhiều.

## Thể tích từ mặt bao

Định lí cũng dùng được theo chiều ngược lại. Trường vị trí $\mathbf{r} = x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}} + z\,\hat{\mathbf{z}}$ có divergence bằng 3 tại mỗi điểm, nên với mọi mặt kín
$$ V = \frac{1}{3} \oint_S \mathbf{r}\cdot\hat{\mathbf{n}}\,\mathrm{d}A . $$ {#eq:ith-volume}
Một máy quét 3D cho một vật dưới dạng một lưới kín gồm các tam giác nhỏ. Một chương trình tìm thể tích của vật bằng cách cộng $\mathbf{r}\cdot\hat{\mathbf{n}}$ nhân với diện tích trên các tam giác rồi chia cho 3, không cần lưới điểm nào bên trong vật. Với một cái lon bán kính $a$ và chiều cao $h$, mặt bên cho $a \times 2\pi a h$, mặt trên cho $h \times \pi a^2$ và mặt đáy cho 0, nên $V = \pi a^2 h$, đúng như phải có.

## Khi nào định lí không áp dụng được

Định lí đòi hỏi một mặt là toàn bộ biên của miền, và một trường trơn tại mỗi điểm bên trong. Một bài toán thực có thể thiếu một trong hai; @fig:ith-theorem-limits cho thấy mỗi trường hợp một ví dụ.

Trường hợp thứ nhất là một miền có một lỗ rỗng, như một vỏ dày giữa hai mặt cầu hay một khối pho mát có một bọt khí. Biên của nó có hai phần, mặt ngoài và mặt của lỗ rỗng, nơi pháp tuyến hướng ra ngoài của miền chỉ về phía tâm lỗ rỗng. Bỏ sót mặt này thì định lí cho kết quả sai; tính cả nó thì định lí đúng. Với một trường có divergence bằng không trong vỏ, thông lượng ra khỏi mặt cầu ngoài bằng thông lượng đi vào miền qua mặt cầu trong.

::: figure fig:ith-theorem-limits {fig=f3-08-theorem-limits width=1}
Hai trường hợp ở giới hạn của định lí. (a) Một vỏ giữa hai mặt cầu. Biên của nó có hai phần, và trên mặt cầu trong, pháp tuyến hướng ra ngoài của miền (màu nhấn) chỉ về phía tâm. (b) Trường $\hat{\mathbf{r}}/r^2$ của một nguồn điểm ở gốc tọa độ. Divergence của nó bằng không ngoài gốc tọa độ, thế mà thông lượng của nó ra khỏi mỗi mặt cầu quanh gốc tọa độ bằng $4\pi$. Trường không xác định tại gốc tọa độ, nên định lí không áp dụng cho một miền chứa điểm đó.
:::

Trường hợp thứ hai là trường của một nguồn điểm,
$$ \mathbf{F} = \frac{\hat{\mathbf{r}}}{r^2} = \frac{\mathbf{r}}{r^3} . $$
Chương 6 đã tìm ra rằng divergence của nó bằng không tại mỗi điểm có $r \ne 0$. Trên mặt cầu bán kính $R$ quanh gốc tọa độ, $\mathbf{F}\cdot\hat{\mathbf{n}} = 1/R^2$ trên diện tích $4\pi R^2$, nên thông lượng ra ngoài bằng $4\pi$ với mọi $R$, chứ không phải tích phân của không. Định lí không đúng vì trường và các đạo hàm của nó không xác định tại gốc tọa độ: toàn bộ thông lượng đến từ một điểm.

Vật lí xử lí điểm này theo hai cách. @sec:gau-divergence coi một điện tích điểm là giới hạn của một quả cầu tích điện nhỏ, có trường trơn. Bên trong quả cầu, divergence lớn và dương, và tích phân của nó trên quả cầu bằng $4\pi$ với mọi kích thước. Cách thứ hai khoét điểm đó đi: lấy miền giữa một mặt cầu nhỏ quanh gốc tọa độ và mặt ngoài. Ở đó trường trơn và divergence bằng không, nên thông lượng ra khỏi mặt ngoài bằng thông lượng ra khỏi mặt cầu nhỏ, $4\pi$. @sec:ith-gauss-law dùng cách này.

Định lí chỉ cho thông lượng tổng: trong @ex:ith-cube nó cho $5/2$ nhưng không cho cách chia $1 + 1/2 + 1$. Để tìm thông lượng qua một mặt thành phần, hay qua một mặt hở, bạn cần tích phân của Chương 7.

::: check chk:ith-divergence
1. Tìm thông lượng của trường $\mathbf{F} = x^3\,\hat{\mathbf{x}} + y^3\,\hat{\mathbf{y}} + z^3\,\hat{\mathbf{z}}$ ra khỏi mặt cầu bán kính $a$ có tâm ở gốc tọa độ. Hãy dùng định lí divergence, với tích phân bội ba trong tọa độ cầu.
2. Một trường không đổi, $\mathbf{F} = \mathbf{c}$. Chứng tỏ rằng thông lượng của nó ra khỏi mọi mặt kín bằng không, và cho biết điều này có nghĩa gì với diện tích các mặt của một hộp kín khi mỗi diện tích được nhân với pháp tuyến của mặt đó.
3. Tìm thông lượng của $\mathbf{F} = y\,\hat{\mathbf{x}} + z\,\hat{\mathbf{y}} + x\,\hat{\mathbf{z}}$ ra khỏi hình lập phương $-1 \le x, y, z \le 1$, và giải thích kết quả mà không dùng tích phân.
:::
