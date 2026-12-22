---
title: Định lí divergence
source: content/F3-mathematical-methods-for-physics-i/08-integral-theorems/01-ith-gauss-theorem.md
source_hash: "fffed367"
translator: agent
reviewed_by: ""
---

Chương 6 đã cho divergence của một trường là thông lượng ra khỏi một hộp nhỏ, trên một đơn vị thể tích của hộp. Ở đây ta đảo ngược phát biểu đó. Nếu mỗi hộp nhỏ cho bạn biết thông lượng của riêng nó, thì một miền lớn, được cắt thành các hộp nhỏ, cho bạn biết thông lượng ra khỏi toàn bộ mặt bao của nó. Cộng các hộp lại là toàn bộ ý tưởng của định lí divergence. Phần còn lại của mục này làm cho ý tưởng đó chính xác và nói khi nào nó đúng.

## Thông lượng ra khỏi một hộp nhỏ

Lấy một trường $\mathbf{F}(x, y, z)$ và một hộp nhỏ có các cạnh $\Delta x$, $\Delta y$ và $\Delta z$ tại điểm $(x, y, z)$. Thông lượng ra qua mặt tại $x + \Delta x$ vào khoảng $F_x(x + \Delta x, y, z)\,\Delta y\,\Delta z$, và thông lượng ra qua mặt tại $x$ vào khoảng $-F_x(x, y, z)\,\Delta y\,\Delta z$, vì ở đó pháp tuyến hướng ra ngoài chỉ theo $-\hat{\mathbf{x}}$. Hai mặt cùng nhau cho $(\partial F_x/\partial x)\,\Delta x\,\Delta y\,\Delta z$. Hai cặp mặt còn lại cho kết quả tương tự với $y$ và $z$, nên thông lượng ra khỏi hộp là
$$ \oint_\text{box} \mathbf{F}\cdot\hat{\mathbf{n}}\,\mathrm{d}A \approx \left( \frac{\partial F_x}{\partial x} + \frac{\partial F_y}{\partial y} + \frac{\partial F_z}{\partial z} \right) \Delta V = (\nabla\cdot\mathbf{F})\,\Delta V , $$ {#eq:ith-box-flux}
với $\Delta V = \Delta x\,\Delta y\,\Delta z$. Sai số có bậc cao hơn theo kích thước của hộp: nó giảm nhanh hơn thể tích khi bạn thu nhỏ hộp. Đây là định nghĩa divergence của Chương 6, đọc theo chiều ngược lại: divergence là một mật độ thông lượng, tức là thông lượng trên một đơn vị thể tích.

## Hai hộp có chung một mặt

Hãy đặt hai hộp nhỏ cạnh nhau, sao cho chúng có chung một mặt, như trong @fig:ith-two-boxes. Thông lượng ra khỏi hộp trái qua mặt chung là thông lượng của $\mathbf{F}$ theo $+\hat{\mathbf{x}}$. Với hộp phải, pháp tuyến hướng ra ngoài của cùng mặt đó chỉ theo $-\hat{\mathbf{x}}$, nên thông lượng ra khỏi hộp phải qua mặt đó là cùng con số với dấu ngược lại. Khi bạn cộng hai hộp, mặt chung bị loại đi. Phần còn lại là thông lượng ra qua mười mặt ngoài, tức là thông lượng ra khỏi hộp lớn mà hai hộp ghép thành.

::: figure fig:ith-two-boxes {fig=f3-08-two-boxes width=0.8}
Hai hộp có chung một mặt (tô xám), trong một trường vẽ bằng các mũi tên. Pháp tuyến hướng ra ngoài của mặt chung chỉ theo $+\hat{\mathbf{x}}$ với hộp trái và theo $-\hat{\mathbf{x}}$ với hộp phải (màu nhấn). Thông lượng qua mặt chung được tính một lần với mỗi dấu, nên tổng các thông lượng ra khỏi hai hộp là thông lượng ra khỏi mười mặt ngoài.
:::

Điều đó cũng đúng với một số hộp bất kì. Hãy cắt một miền thành một chồng các hộp nhỏ. Mỗi mặt bên trong thuộc về hai hộp, với hai pháp tuyến ngược nhau, và thông lượng qua nó triệt tiêu trong tổng. Mỗi mặt bên ngoài chỉ thuộc về một hộp, và thông lượng qua nó được giữ lại. Vậy tổng các thông lượng ra khỏi mọi hộp là thông lượng ra khỏi mặt ngoài. Theo @eq:ith-box-flux, mỗi hộp cho $(\nabla\cdot\mathbf{F})\,\Delta V$, và tổng của các số hạng này trên các hộp là một tổng Riemann của một tích phân bội ba, loại tổng mà Chương 4 đã biến thành một tích phân. Khi các hộp nhỏ dần, tổng trở thành tích phân của divergence trên miền.

Một miền có mặt cong không khớp đúng với các hộp. Các hộp ở mép nhô ra ngoài hoặc để lại các khe hở, như các bậc của một cầu thang dọc theo một sườn dốc. @fig:ith-region-boxes cho thấy một mặt cắt qua một quả cầu được lấp đầy bằng các hộp. Khi các hộp nhỏ dần, hình bậc thang ôm sát mặt cầu. Thông lượng ra khỏi hình bậc thang tiến tới thông lượng ra khỏi mặt cầu. Lí do là trường trơn và mỗi mặt của một bậc đều hướng theo một trục. Trên một mảnh nhỏ của mặt cầu, các mặt của các bậc hướng theo $x$ cộng lại thành diện tích của mảnh nhân với $n_x$, và điều tương tự đúng với $y$ và $z$. Diện tích của hình bậc thang không tiến tới diện tích của mặt cầu, nhưng ba tổng này thì có, và thông lượng chỉ cần chúng. Chứng minh bước này là phần khó của định lí, và Math 3.0 cho chứng minh đó (math3:N2, Chương 15).

::: figure fig:ith-region-boxes {fig=f3-08-region-boxes width=1}
Một mặt cắt qua một quả cầu bán kính 1 trong trường $\mathbf{F} = (x + y^2,\ y,\ z)$, được lấp đầy bằng các hình lập phương có cạnh 1/2, 1/4 và 1/8. Các hình lập phương có tâm nằm trong quả cầu được tô xám. Đường màu nhấn là mặt ngoài của hình bậc thang gồm các hình lập phương. Bên dưới mỗi mặt cắt là tổng các thông lượng ra khỏi các hình lập phương và thông lượng ra khỏi mặt cầu, $4\pi = 12{,}57$. Tổng của các hình lập phương bằng thể tích của hình bậc thang nhân 3. Ba tổng 12,00, 13,13 và 12,75 nằm ở hai phía của $4\pi$ và tiến dần tới nó khi các hình lập phương nhỏ dần.
:::

@fig:ith-box-splitter cho bạn tự chia một miền, trong một mặt phẳng, nơi các hộp là các hình vuông. Mỗi lần bạn chia đôi cạnh của các hình vuông, số hình vuông tăng gấp bốn, và thông lượng qua mỗi cạnh bên trong triệt tiêu với cạnh sinh đôi của nó. Tổng không thay đổi. Trong không gian, mỗi lần chia đôi cho số hộp gấp tám, và các mặt bên trong triệt tiêu theo cùng cách đó.

::: figure fig:ith-box-splitter {fig=f3-08-box-splitter width=0.8 interactive=box-splitter}
Một miền hình vuông trong một trường phẳng, được cắt thành $1$, $4$, $16$ và $64$ hình vuông; bản tương tác có một thanh trượt cho số lần cắt. Trong các khung hình có 1, 4 và 16 hình vuông, mỗi hình vuông ghi thông lượng ra ngoài của riêng nó bằng một con số, và mỗi cạnh bên trong mang hai mũi tên chỉ ngược chiều nhau, mỗi mũi tên cho một hình vuông. Tổng các con số trong các hình vuông luôn bằng thông lượng ra qua biên ngoài (màu nhấn), với mọi số lần cắt.
:::

## Định lí

::: theorem thm:ith-divergence (Định lí divergence) {lean="none: the divergence and Stokes theorems on curved surfaces in R^3 are not in Mathlib at the pin"}
Cho $V$ là một miền đóng và bị chặn của không gian, có biên $S$ gồm một hay nhiều mặt kín, trơn từng mảnh, với pháp tuyến đơn vị hướng ra ngoài $\hat{\mathbf{n}}$. Cho $\mathbf{F}$ là một trường vectơ mà các thành phần có các đạo hàm riêng cấp một liên tục trên $V$ và trên $S$. Khi đó
$$ \oint_S \mathbf{F}\cdot\hat{\mathbf{n}}\,\mathrm{d}A = \int_V \nabla\cdot\mathbf{F}\,\mathrm{d}V . $$ {#eq:ith-divergence}
:::

Vế trái là thông lượng ra khỏi mặt kín, một tích phân trên một mặt thuộc loại mà Chương 7 đã tính. Vòng tròn nhỏ trên dấu tích phân cho biết mặt là mặt kín. Vế phải là một tích phân bội ba trên miền bên trong, thuộc loại mà Chương 4 đã tính. Định lí nói rằng hai con số bằng nhau. Nó còn được gọi là định lí Gauss, hay định lí Ostrogradsky, theo tên Mikhail Ostrogradsky, người đã chứng minh nó trong trường hợp tổng quát vào năm 1826. Gauss đã dùng các trường hợp riêng của nó vào năm 1813, và George Green dùng nó vào năm 1828 trong tiểu luận của ông về điện học [@katz1979; @green1828].

Mỗi chữ của phát biểu đều có vai trò. Miền bị chặn, để các tích phân hữu hạn. Mặt là mặt kín, để nó có một phía trong và một phía ngoài, và pháp tuyến hướng ra ngoài. "Trơn từng mảnh" cho phép một hình lập phương hay một cái lon, có mặt bao gồm các mặt phẳng hay các mặt cong gặp nhau ở các cạnh. Tích phân trên mặt là tổng các tích phân trên các mặt thành phần. Và trường có các đạo hàm cấp một liên tục tại mỗi điểm của $V$, để divergence xác định và hữu hạn ở mọi nơi bên trong. Điều kiện cuối cùng là điều kiện mà vật lí vi phạm thường xuyên nhất, như phần cuối của mục này cho thấy. E1 cho cùng định lí này với điện trường, bằng lập luận hai hộp, trong @sec:gau-divergence. Để có một cách nhìn thứ hai, với nhiều hình vẽ hơn, hãy đọc [@schey2005, Chapter II] hoặc [@feynman1964, Chapter 3]; [@purcell2013, Chapter 2] trình bày định lí bằng ngôn ngữ của điện trường.

## Kiểm tra định lí trên một hình lập phương

Đây là định lí áp dụng cho một hình lập phương, với thông lượng được tính theo từng mặt trong @fig:ith-cube-check và sau đó bằng một tích phân thể tích.


::: figure fig:ith-cube-check {fig=f3-08-cube-check width=0.7}
Hình lập phương đơn vị $0 \le x, y, z \le 1$ trong trường $\mathbf{F} = x^2\,\hat{\mathbf{x}} + xy\,\hat{\mathbf{y}} + z\,\hat{\mathbf{z}}$. Mỗi mặt ghi thông lượng ra ngoài của nó: 1 ra khỏi mặt $x = 1$, 1/2 ra khỏi mặt $y = 1$ và 1 ra khỏi mặt $z = 1$. Thông lượng bằng 0 ra khỏi ba mặt đi qua gốc tọa độ (màu nhấn), nơi thành phần pháp tuyến của $\mathbf{F}$ bằng không.
:::

::: example ex:ith-cube (Thông lượng ra khỏi một hình lập phương)
Tìm thông lượng của trường $\mathbf{F} = x^2\,\hat{\mathbf{x}} + xy\,\hat{\mathbf{y}} + z\,\hat{\mathbf{z}}$ ra khỏi hình lập phương đơn vị $0 \le x, y, z \le 1$ theo hai cách: theo từng mặt, và bằng định lí divergence.

*Ước lượng.* Trên các mặt xa, mỗi thành phần của $\mathbf{F}$ nằm giữa 0 và 1, và mỗi mặt có diện tích 1, nên thông lượng ra ngoài là vài đơn vị. Trên ba mặt đi qua gốc tọa độ, trường nhỏ hoặc nằm dọc theo mặt.

*Theo từng mặt.* Trên mặt $x = 1$, pháp tuyến là $\hat{\mathbf{x}}$ và $\mathbf{F}\cdot\hat{\mathbf{n}} = x^2 = 1$, nên thông lượng bằng 1. Trên mặt $x = 0$, pháp tuyến là $-\hat{\mathbf{x}}$ và $\mathbf{F}\cdot\hat{\mathbf{n}} = -x^2 = 0$. Trên mặt $y = 1$, pháp tuyến là $\hat{\mathbf{y}}$ và $\mathbf{F}\cdot\hat{\mathbf{n}} = x$, nên thông lượng là $\int_0^1\!\int_0^1 x\,\mathrm{d}x\,\mathrm{d}z = 1/2$. Trên mặt $y = 0$, $F_y = x \cdot 0 = 0$. Trên mặt $z = 1$, $\mathbf{F}\cdot\hat{\mathbf{n}} = z = 1$, nên thông lượng bằng 1, và trên mặt $z = 0$ nó bằng 0. Tổng là $1 + 1/2 + 1 = 5/2$.

*Divergence.* $\nabla\cdot\mathbf{F} = 2x + x + 1 = 3x + 1$. Tích phân của nó trên hình lập phương là
$$ \int_0^1\!\int_0^1\!\int_0^1 (3x + 1)\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z = \frac{3}{2} + 1 = \frac{5}{2} . $$

*Kiểm tra.* Hai cách cho cùng kết quả, như @eq:ith-divergence nói. Divergence tăng theo $x$, nên phần lớn thông lượng đi ra qua các mặt xa, đúng như phép tính theo từng mặt cho thấy.
:::

Phép tính theo từng mặt cần sáu tích phân, còn divergence chỉ cần một. Với một hình lập phương, phần tiết kiệm nhỏ. Với một quả cầu, một cái lon hay một vật có mặt khó mô tả, tích phân bội ba thường là vế dễ tính hơn nhiều.

## Thể tích từ mặt bao

Định lí cũng dùng được theo chiều ngược lại. Trường vị trí $\mathbf{r} = x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}} + z\,\hat{\mathbf{z}}$ có divergence $1 + 1 + 1 = 3$ tại mỗi điểm. Vậy với mọi mặt kín,
$$ V = \frac{1}{3} \oint_S \mathbf{r}\cdot\hat{\mathbf{n}}\,\mathrm{d}A . $$ {#eq:ith-volume}
Thể tích của một miền là một tổng trên mặt bao của nó. Một máy quét 3D cho một vật dưới dạng một lưới kín gồm các tam giác nhỏ, và một chương trình tìm thể tích của vật theo cách này. Nó cộng $\mathbf{r}\cdot\hat{\mathbf{n}}$ nhân với diện tích trên các tam giác rồi chia cho 3, không cần lưới điểm nào bên trong vật. @fig:ith-can-flux cho thấy trường vị trí trên mặt của một cái lon.

::: figure fig:ith-can-flux {fig=f3-08-can-flux width=0.7}
Một hình trụ kín bán kính $a$ và chiều cao $h$, đứng trên mặt phẳng $z = 0$ với trục nằm trên trục $z$, và trường vị trí $\mathbf{r}$ vẽ tại các điểm trên mặt của nó. Trên mặt bên, $\mathbf{r}\cdot\hat{\mathbf{n}} = a$; trên mặt trên (màu nhấn), $\mathbf{r}\cdot\hat{\mathbf{n}} = h$; trên mặt đáy, $\mathbf{r}$ nằm trong mặt và $\mathbf{r}\cdot\hat{\mathbf{n}} = 0$.
:::

::: example ex:ith-can-volume (Thể tích của một cái lon từ mặt bao của nó)
Một hình trụ kín có bán kính $a = \qty{0.033}{m}$ và chiều cao $h = \qty{0.122}{m}$, kích thước bên ngoài của một lon nước giải khát. Tìm thể tích của nó từ @eq:ith-volume, và so sánh với $\pi a^2 h$.

*Ước lượng.* Cái lon rộng khoảng \qty{7}{cm} và cao \qty{12}{cm}, nên thể tích của nó gần $\qty{0.07}{m} \times \qty{0.07}{m} \times \qty{0.12}{m} \times 0{,}8 = \qty{4.7e-4}{m^3}$, khoảng nửa lít.

*Mặt bên.* Đặt gốc tọa độ ở tâm của mặt đáy, như trong @fig:ith-can-flux. Trên mặt bên, pháp tuyến hướng ra ngoài chỉ ra xa trục và $\mathbf{r}\cdot\hat{\mathbf{n}} = a$. Mặt bên có diện tích $2\pi a h$, nên thông lượng qua nó là
$$ a \times 2\pi a h = 2\pi a^2 h = \qty{8.348e-4}{m^3} . $$

*Mặt trên và mặt đáy.* Trên mặt trên, $\hat{\mathbf{n}} = \hat{\mathbf{z}}$ và $\mathbf{r}\cdot\hat{\mathbf{n}} = h$, nên thông lượng là $h \times \pi a^2 = \qty{4.174e-4}{m^3}$. Trên mặt đáy, $z = 0$ và $\mathbf{r}$ nằm trong mặt, nên thông lượng bằng 0.

*Thể tích.* Thông lượng tổng là $2\pi a^2 h + \pi a^2 h = 3\pi a^2 h = \qty{1.2522e-3}{m^3}$, và một phần ba của nó là \qty{4.174e-4}{m^3}, tức là \qty{417}{cm^3}.

*Kiểm tra.* $\pi a^2 h = \qty{4.174e-4}{m^3}$, cùng kết quả. Một cái lon thật chứa ít hơn, khoảng \qty{355}{cm^3}, vì nắp và đáy của nó lõm vào và thành lon có bề dày. Về đơn vị: $\mathbf{r}\cdot\hat{\mathbf{n}}$ là một độ dài và $\mathrm{d}A$ là một diện tích, nên thông lượng là một thể tích.
:::

## Khi nào định lí không áp dụng được

Định lí đòi hỏi hai điều mà một bài toán thực có thể thiếu: một mặt là toàn bộ biên của miền, và một trường trơn tại mỗi điểm bên trong. @fig:ith-theorem-limits cho thấy mỗi trường hợp một ví dụ.

Trường hợp thứ nhất là một miền có một lỗ rỗng bên trong, như một vỏ dày giữa hai mặt cầu, hay một khối pho mát có một bọt khí. Biên của nó có hai phần: mặt ngoài và mặt của lỗ rỗng. Trên mặt của lỗ rỗng, pháp tuyến hướng ra ngoài của miền chỉ vào lỗ rỗng, về phía tâm của nó. Nếu bạn bỏ sót mặt này, định lí cho một kết quả sai. Khi tính cả nó, định lí đúng như đã phát biểu. Với một trường có divergence bằng không trong vỏ, thông lượng ra khỏi mặt cầu ngoài bằng thông lượng đi vào miền qua mặt cầu trong.

::: figure fig:ith-theorem-limits {fig=f3-08-theorem-limits width=1}
Hai trường hợp ở giới hạn của định lí. (a) Một vỏ giữa hai mặt cầu. Biên của nó có hai phần, và trên mặt cầu trong, pháp tuyến hướng ra ngoài của miền (màu nhấn) chỉ về phía tâm. (b) Trường $\hat{\mathbf{r}}/r^2$ của một nguồn điểm ở gốc tọa độ. Divergence của nó bằng không tại mọi điểm khác gốc tọa độ, thế mà thông lượng của nó ra khỏi mỗi mặt cầu quanh gốc tọa độ bằng $4\pi$. Tại gốc tọa độ trường không xác định, nên định lí không áp dụng cho một miền chứa gốc tọa độ.
:::

Trường hợp thứ hai là trường của một nguồn điểm,
$$ \mathbf{F} = \frac{\hat{\mathbf{r}}}{r^2} = \frac{\mathbf{r}}{r^3} . $$
Chương 6 đã tìm ra rằng divergence của nó bằng không tại mỗi điểm có $r \ne 0$. Trên mặt cầu bán kính $R$ quanh gốc tọa độ, $\mathbf{F}\cdot\hat{\mathbf{n}} = 1/R^2$ và diện tích là $4\pi R^2$, nên thông lượng ra ngoài bằng $4\pi$ với mọi $R$. Nếu định lí đúng, thông lượng sẽ là tích phân của không, tức là bằng không. Định lí không đúng ở đây, vì trường không xác định tại gốc tọa độ và các đạo hàm của nó không liên tục ở đó. Toàn bộ thông lượng đến từ một điểm.

Vật lí xử lí điểm này theo một trong hai cách. Cách thứ nhất là coi một điện tích điểm là giới hạn của một quả cầu tích điện nhỏ, có trường trơn. Bên trong quả cầu, divergence lớn và dương, và tích phân của nó trên quả cầu bằng $4\pi$ với mọi kích thước của quả cầu. Đây là cách của E1, trong @sec:gau-divergence. Cách thứ hai là giữ điểm đó và khoét nó đi: lấy miền giữa một mặt cầu nhỏ quanh gốc tọa độ và mặt ngoài. Trong miền đó trường trơn, divergence bằng không, và định lí nói rằng thông lượng ra khỏi mặt ngoài bằng thông lượng ra khỏi mặt cầu nhỏ, $4\pi$. @sec:ith-gauss-law dùng cách thứ hai này để chứng tỏ rằng mọi mặt kín bao quanh một điện tích có cùng thông lượng.

Định lí còn che giấu một điều nữa. Nó cho thông lượng tổng, không cho thông lượng qua từng mặt. Trong @ex:ith-cube, nó cho $5/2$ nhưng không cho cách chia $1 + 1/2 + 1$. Để tìm thông lượng qua một mặt thành phần, hay qua một mặt hở, bạn cần tích phân của Chương 7.

::: check chk:ith-divergence
1. Tìm thông lượng của trường $\mathbf{F} = x^3\,\hat{\mathbf{x}} + y^3\,\hat{\mathbf{y}} + z^3\,\hat{\mathbf{z}}$ ra khỏi mặt cầu bán kính $a$ có tâm ở gốc tọa độ. Hãy dùng định lí divergence, với tích phân bội ba trong tọa độ cầu.
2. Một trường không đổi, $\mathbf{F} = \mathbf{c}$. Chứng tỏ rằng thông lượng của nó ra khỏi mọi mặt kín bằng không, và cho biết điều này có nghĩa gì với diện tích các mặt của một hộp kín khi mỗi diện tích được nhân với pháp tuyến của mặt đó.
3. Tìm thông lượng của $\mathbf{F} = y\,\hat{\mathbf{x}} + z\,\hat{\mathbf{y}} + x\,\hat{\mathbf{z}}$ ra khỏi hình lập phương $-1 \le x, y, z \le 1$, và giải thích kết quả mà không dùng tích phân.
:::
