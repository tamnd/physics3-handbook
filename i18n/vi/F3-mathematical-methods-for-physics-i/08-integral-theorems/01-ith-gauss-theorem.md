---
title: Định lí divergence
source: content/F3-mathematical-methods-for-physics-i/08-integral-theorems/01-ith-gauss-theorem.md
source_hash: "90f5931e"
translator: agent
reviewed_by: ""
---

Hãy hình dung một ngôi nhà đông người. Với mỗi phòng, bạn đếm số người đi ra rồi trừ đi số người đi vào, sau đó cộng tất cả các phòng lại. Một người bước từ phòng này sang phòng bên được tính một lần ra và một lần vào, nên các cửa bên trong không còn mặt trong tổng. Chỉ còn lại số đếm ở cửa chính.

Thông lượng của một trường cũng như vậy. Chương 6 đã định nghĩa divergence là thông lượng ra khỏi một hộp nhỏ, tính trên một đơn vị thể tích. Hãy cắt một miền lớn thành các hộp nhỏ như thế: thông lượng của chúng cộng lại thành thông lượng ra khỏi toàn bộ mặt bao của miền. Đó là định lí divergence. Mục này phát biểu định lí một cách chính xác và cho biết khi nào nó đúng.

## Thông lượng ra khỏi một hộp nhỏ

Lấy một trường $\mathbf{F}$ và một hộp nhỏ có các cạnh $\Delta x$, $\Delta y$ và $\Delta z$ tại điểm $(x, y, z)$. Thông lượng ra qua mặt tại $x + \Delta x$ vào khoảng $F_x(x + \Delta x, y, z)\,\Delta y\,\Delta z$. Ở mặt tại $x$, pháp tuyến hướng ra ngoài chỉ theo $-\hat{\mathbf{x}}$, nên thông lượng ra ở đó vào khoảng $-F_x(x, y, z)\,\Delta y\,\Delta z$. Cộng hai mặt lại, ta được $(\partial F_x/\partial x)\,\Delta x\,\Delta y\,\Delta z$. Hai cặp mặt còn lại cho kết quả tương tự với $y$ và $z$, nên thông lượng ra khỏi hộp là
$$ \oint_\text{hộp} \mathbf{F}\cdot\hat{\mathbf{n}}\,\mathrm{d}A \approx \left( \frac{\partial F_x}{\partial x} + \frac{\partial F_y}{\partial y} + \frac{\partial F_z}{\partial z} \right) \Delta V = (\nabla\cdot\mathbf{F})\,\Delta V , $$ {#eq:ith-box-flux}
với $\Delta V = \Delta x\,\Delta y\,\Delta z$. Sai số giảm nhanh hơn thể tích khi bạn thu nhỏ hộp. Đây chính là định nghĩa của Chương 6 đọc theo chiều ngược lại: divergence là thông lượng trên một đơn vị thể tích.

## Hai hộp có chung một mặt

Hãy đặt hai hộp nhỏ cạnh nhau, sao cho chúng có chung một mặt, như trong @fig:ith-two-boxes. Pháp tuyến hướng ra ngoài của mặt chung chỉ theo $+\hat{\mathbf{x}}$ với hộp trái và theo $-\hat{\mathbf{x}}$ với hộp phải. Vậy hai thông lượng qua mặt này là cùng một con số với hai dấu ngược nhau, và khi cộng lại, mặt chung không còn đóng góp gì. Phần còn lại là thông lượng ra khỏi mười mặt ngoài, tức là các mặt của hộp lớn mà hai hộp ghép thành.

::: figure fig:ith-two-boxes {fig=f3-08-two-boxes width=0.8}
Hai hộp có chung một mặt (tô xám), trong một trường vẽ bằng các mũi tên. Pháp tuyến hướng ra ngoài của mặt chung chỉ theo $+\hat{\mathbf{x}}$ với hộp trái và theo $-\hat{\mathbf{x}}$ với hộp phải (màu nhấn). Thông lượng qua mặt này được tính một lần với mỗi dấu, nên tổng của hai hộp là thông lượng ra khỏi mười mặt ngoài.
:::

Điều đó cũng đúng với một miền được cắt thành bao nhiêu hộp nhỏ tùy ý. Mỗi mặt bên trong thuộc về hai hộp, với hai pháp tuyến ngược nhau, và thông lượng qua mặt đó triệt tiêu. Mỗi mặt bên ngoài chỉ thuộc về một hộp, nên tổng các thông lượng ra khỏi mọi hộp là thông lượng ra khỏi mặt ngoài. Theo @eq:ith-box-flux, mỗi hộp đóng góp $(\nabla\cdot\mathbf{F})\,\Delta V$, và tổng trên các hộp là một tổng Riemann, như trong Chương 4. Khi các hộp nhỏ dần, tổng này trở thành tích phân của divergence trên miền.

Một miền có mặt cong không khớp với các hộp: các hộp ở mép tạo thành một hình bậc thang, như trong @fig:ith-region-boxes. Dù vậy, khi các hộp nhỏ dần, thông lượng ra khỏi hình bậc thang vẫn tiến tới thông lượng ra khỏi mặt cầu. Để hiểu vì sao, hãy nhìn một mảnh nhỏ của mặt cầu. Các mặt bậc hướng theo $x$ có tổng diện tích bằng diện tích của mảnh nhân với $n_x$, và điều tương tự đúng với $y$ và $z$. Thông lượng của một trường trơn chỉ cần ba tổng này. Nó không cần diện tích của cả hình bậc thang, vốn không tiến tới diện tích của mặt cầu. Bước này là phần khó của chứng minh, và bạn có thể đọc nó trong Math 3.0 (math3:N2, Chương 15).

::: figure fig:ith-region-boxes {fig=f3-08-region-boxes width=1}
Một mặt cắt qua một quả cầu bán kính 1 trong trường $\mathbf{F} = (x + y^2,\ y,\ z)$, được lấp đầy bằng các hình lập phương có cạnh 1/2, 1/4 và 1/8. Các hình lập phương có tâm nằm trong quả cầu được tô xám, và đường màu nhấn là mặt ngoài của hình bậc thang. Bên dưới mỗi mặt cắt là tổng các thông lượng ra khỏi các hình lập phương, bằng 3 lần thể tích của hình bậc thang, và thông lượng ra khỏi mặt cầu, $4\pi = 12{,}57$. Ba tổng 12,00, 13,13 và 12,75 nằm ở hai phía của $4\pi$ và tiến dần tới nó khi các hình lập phương nhỏ dần.
:::

@fig:ith-box-splitter cho thấy điều tương tự với một hình vuông trong mặt phẳng. Mỗi lần chia đôi cạnh, bạn được số hình vuông gấp bốn (trong không gian, số hộp gấp tám). Hai thông lượng qua cùng một cạnh bên trong triệt tiêu nhau, và tổng không thay đổi.

::: figure fig:ith-box-splitter {fig=f3-08-box-splitter width=0.8 interactive=box-splitter}
Một miền hình vuông trong một trường phẳng, được cắt thành $1$, $4$, $16$ và $64$ hình vuông. Trong các khung hình có 1, 4 và 16 hình vuông, mỗi hình vuông ghi thông lượng ra ngoài của nó. Mỗi cạnh bên trong mang hai mũi tên ngược chiều, mỗi mũi tên cho một hình vuông. Tổng các con số trong các hình vuông bằng thông lượng ra qua biên ngoài (màu nhấn), với mọi số lần cắt.
:::

## Định lí

::: theorem thm:ith-divergence (Định lí divergence) {lean="none: the divergence and Stokes theorems on curved surfaces in R^3 are not in Mathlib at the pin"}
Cho $V$ là một miền đóng và bị chặn của không gian, có biên $S$ gồm một hay nhiều mặt kín, trơn từng mảnh, với pháp tuyến đơn vị hướng ra ngoài $\hat{\mathbf{n}}$. Cho $\mathbf{F}$ là một trường vectơ mà các thành phần có các đạo hàm riêng cấp một liên tục trên $V$ và trên $S$. Khi đó
$$ \oint_S \mathbf{F}\cdot\hat{\mathbf{n}}\,\mathrm{d}A = \int_V \nabla\cdot\mathbf{F}\,\mathrm{d}V . $$ {#eq:ith-divergence}
:::

Vế trái là thông lượng ra khỏi mặt kín, như trong Chương 7; vòng tròn trên dấu tích phân cho biết đó là một mặt kín. Vế phải là một tích phân bội ba trên miền bên trong. Định lí còn được gọi là định lí Gauss, hay định lí Ostrogradsky, theo tên Mikhail Ostrogradsky, người đã chứng minh nó trong trường hợp tổng quát vào năm 1826. Gauss đã dùng các trường hợp riêng của nó vào năm 1813, và George Green dùng nó vào năm 1828 trong tiểu luận của ông về điện học [@katz1979; @green1828].

Mỗi điều kiện đều có vai trò. Miền phải bị chặn để các tích phân hữu hạn. Mặt phải kín để có phía trong và phía ngoài, và pháp tuyến hướng ra phía ngoài. "Trơn từng mảnh" cho phép dùng cả hình lập phương hay cái lon, có các mặt gặp nhau ở các cạnh; khi đó bạn cộng các tích phân trên từng mặt. Trường có các đạo hàm cấp một liên tục tại mỗi điểm của $V$, để divergence xác định và hữu hạn ở mọi nơi bên trong. Trong vật lí, điều kiện cuối này hay bị vi phạm nhất, như bạn sẽ thấy ở cuối mục. @sec:gau-divergence và [@purcell2013, Chapter 2] trình bày định lí cho điện trường, còn [@schey2005, Chapter II] và [@feynman1964, Chapter 3] có thêm nhiều hình vẽ.

## Kiểm tra định lí trên một hình lập phương

Bạn sẽ tin một định lí hơn khi đã thấy hai vế cho cùng một số. @fig:ith-cube-check và @ex:ith-cube làm điều đó với một hình lập phương.

::: figure fig:ith-cube-check {fig=f3-08-cube-check width=0.7}
Hình lập phương đơn vị $0 \le x, y, z \le 1$ trong trường $\mathbf{F} = x^2\,\hat{\mathbf{x}} + xy\,\hat{\mathbf{y}} + z\,\hat{\mathbf{z}}$. Mỗi mặt ghi thông lượng ra ngoài của nó: 1 ra khỏi mặt $x = 1$, 1/2 ra khỏi mặt $y = 1$ và 1 ra khỏi mặt $z = 1$. Thông lượng bằng 0 ra khỏi ba mặt đi qua gốc tọa độ (màu nhấn), nơi thành phần pháp tuyến của $\mathbf{F}$ bằng không.
:::

::: example ex:ith-cube (Thông lượng ra khỏi một hình lập phương)
Tìm thông lượng của trường $\mathbf{F} = x^2\,\hat{\mathbf{x}} + xy\,\hat{\mathbf{y}} + z\,\hat{\mathbf{z}}$ ra khỏi hình lập phương đơn vị $0 \le x, y, z \le 1$, theo từng mặt và bằng định lí divergence.

*Ước lượng.* Trên các mặt xa gốc tọa độ, mỗi thành phần của $\mathbf{F}$ nằm giữa 0 và 1 và mỗi mặt có diện tích 1, nên thông lượng ra ngoài là vài đơn vị.

*Theo từng mặt.* Trên mặt $x = 1$, $\mathbf{F}\cdot\hat{\mathbf{n}} = x^2 = 1$, nên thông lượng bằng 1. Trên mặt $y = 1$, $\mathbf{F}\cdot\hat{\mathbf{n}} = x$, nên thông lượng là $\int_0^1\!\int_0^1 x\,\mathrm{d}x\,\mathrm{d}z = 1/2$. Trên mặt $z = 1$, $\mathbf{F}\cdot\hat{\mathbf{n}} = z = 1$, nên thông lượng bằng 1. Trên ba mặt đi qua gốc tọa độ, $\mathbf{F}\cdot\hat{\mathbf{n}}$ là $-x^2$, $-xy$ hay $-z$, và bằng không ở đó. Tổng là $1 + 1/2 + 1 = 5/2$.

*Divergence.* $\nabla\cdot\mathbf{F} = 2x + x + 1 = 3x + 1$. Tích phân của nó trên hình lập phương là
$$ \int_0^1\!\int_0^1\!\int_0^1 (3x + 1)\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z = \frac{3}{2} + 1 = \frac{5}{2} . $$

*Kiểm tra.* Hai cách cho cùng kết quả, như @eq:ith-divergence nói.
:::

Tính theo từng mặt, bạn cần sáu tích phân, còn với divergence chỉ cần một. Với một quả cầu, một cái lon hay một mặt khó mô tả, tích phân bội ba thường là vế dễ tính hơn nhiều.

## Thể tích từ mặt bao

Định lí cũng dùng được theo chiều ngược lại. Trường vị trí $\mathbf{r} = x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}} + z\,\hat{\mathbf{z}}$ có divergence bằng 3 tại mỗi điểm, nên với mọi mặt kín
$$ V = \frac{1}{3} \oint_S \mathbf{r}\cdot\hat{\mathbf{n}}\,\mathrm{d}A . $$ {#eq:ith-volume}
Công thức này có ích khi bạn chỉ biết lớp vỏ của một vật. Chẳng hạn, một máy quét 3D cho ta một lưới kín gồm các tam giác nhỏ. Với mỗi tam giác, chương trình nhân $\mathbf{r}\cdot\hat{\mathbf{n}}$ với diện tích. Cộng các kết quả lại rồi chia cho 3 là được thể tích, không cần lưới điểm nào bên trong vật. Với một cái lon bán kính $a$ và chiều cao $h$, mặt bên đóng góp $a \times 2\pi a h$, mặt trên $h \times \pi a^2$ và mặt đáy 0, nên $V = \pi a^2 h$, đúng như ta chờ đợi.

## Khi nào định lí không áp dụng được

Định lí đòi hỏi mặt phải là toàn bộ biên của miền, và trường phải trơn tại mỗi điểm bên trong. Một bài toán thực có thể không thỏa mãn một trong hai điều này, và @fig:ith-theorem-limits cho mỗi trường hợp một ví dụ.

Trường hợp thứ nhất là một miền có một lỗ rỗng, chẳng hạn một vỏ dày giữa hai mặt cầu hay một miếng pho mát có bọt khí. Biên của miền gồm hai phần, mặt ngoài và mặt của lỗ rỗng. Ở lỗ rỗng, pháp tuyến hướng ra ngoài của miền chỉ vào trong lỗ, tức là rời khỏi phần pho mát. Bỏ sót mặt này thì bạn được kết quả sai; tính cả nó thì định lí đúng. Với một trường có divergence bằng không trong vỏ, thông lượng ra khỏi mặt cầu ngoài bằng thông lượng đi vào miền qua mặt cầu trong.

::: figure fig:ith-theorem-limits {fig=f3-08-theorem-limits width=1}
Hai trường hợp ở giới hạn của định lí. (a) Một vỏ giữa hai mặt cầu. Biên của nó có hai phần, và trên mặt cầu trong, pháp tuyến hướng ra ngoài của miền (màu nhấn) chỉ về phía tâm. (b) Trường $\hat{\mathbf{r}}/r^2$ của một nguồn điểm ở gốc tọa độ. Ở ngoài gốc tọa độ, divergence của trường bằng không, thế mà thông lượng ra khỏi mỗi mặt cầu quanh gốc tọa độ lại bằng $4\pi$. Trường không xác định tại gốc tọa độ, nên định lí không áp dụng cho một miền chứa điểm đó.
:::

Trường hợp thứ hai là trường của một nguồn điểm,
$$ \mathbf{F} = \frac{\hat{\mathbf{r}}}{r^2} = \frac{\mathbf{r}}{r^3} . $$
Chương 6 đã tìm ra rằng divergence của nó bằng không tại mỗi điểm có $r \ne 0$. Trên mặt cầu bán kính $R$ quanh gốc tọa độ, $\mathbf{F}\cdot\hat{\mathbf{n}} = 1/R^2$ trên diện tích $4\pi R^2$, nên thông lượng ra ngoài bằng $4\pi$ với mọi $R$. Tích phân của số không thì phải bằng không. Định lí không áp dụng được, vì trường và các đạo hàm không xác định tại gốc tọa độ, và toàn bộ thông lượng xuất phát từ chính điểm đó.

Vật lí xử lí điểm này theo hai cách. @sec:gau-divergence coi một điện tích điểm là giới hạn của một quả cầu tích điện nhỏ, có trường trơn. Bên trong quả cầu, divergence lớn và dương, và tích phân trên quả cầu bằng $4\pi$ với mọi kích thước. Cách thứ hai là khoét điểm đó đi: lấy miền giữa một mặt cầu nhỏ quanh gốc tọa độ và mặt ngoài. Ở đó trường trơn và divergence bằng không, nên thông lượng ra khỏi mặt ngoài bằng thông lượng ra khỏi mặt cầu nhỏ, $4\pi$. @sec:ith-gauss-law dùng cách này.

Định lí chỉ cho thông lượng tổng: trong @ex:ith-cube ta được $5/2$ nhưng không biết cách chia $1 + 1/2 + 1$. Để tìm thông lượng qua một mặt thành phần, hay qua một mặt hở, bạn cần tích phân của Chương 7.

::: check chk:ith-divergence
1. Tìm thông lượng của trường $\mathbf{F} = x^3\,\hat{\mathbf{x}} + y^3\,\hat{\mathbf{y}} + z^3\,\hat{\mathbf{z}}$ ra khỏi mặt cầu bán kính $a$ có tâm ở gốc tọa độ. Hãy dùng định lí divergence, với tích phân bội ba trong tọa độ cầu.
2. Một trường không đổi, $\mathbf{F} = \mathbf{c}$. Chứng tỏ rằng thông lượng của nó ra khỏi mọi mặt kín bằng không, và cho biết điều này có nghĩa gì với diện tích các mặt của một hộp kín khi mỗi diện tích được nhân với pháp tuyến của mặt đó.
3. Tìm thông lượng của $\mathbf{F} = y\,\hat{\mathbf{x}} + z\,\hat{\mathbf{y}} + x\,\hat{\mathbf{z}}$ ra khỏi hình lập phương $-1 \le x, y, z \le 1$, và giải thích kết quả mà không dùng tích phân.
:::
