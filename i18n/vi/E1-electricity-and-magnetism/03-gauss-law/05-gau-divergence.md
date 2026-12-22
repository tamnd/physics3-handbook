---
title: Dạng vi phân
source: content/E1-electricity-and-magnetism/03-gauss-law/05-gau-divergence.md
source_hash: "7c005a11"
translator: agent:e1ch03
reviewed_by: ""
---

Định luật Gauss ở dạng @eq:gau-law nói về cả một mặt. Nó cho thông lượng qua một mặt kín từ điện tích bên trong mặt, và nó không nói gì về điện trường tại một điểm. Trong mục này ta làm cho mặt nhỏ lại. Khi đó định luật trở thành một phát biểu về một điểm: cách điện trường thay đổi gần một điểm cho ta biết điện tích trên một đơn vị thể tích tại điểm đó. Dạng này của định luật là dạng mà các phương trình Maxwell dùng (Chương 12).

## Thông lượng trên một đơn vị thể tích

Lấy một điểm $P$ và một mặt kín nhỏ bao quanh nó, có thể tích $\Delta V$. Chia thông lượng ra khỏi mặt cho $\Delta V$, và cho mặt co lại về $P$.

::: definition def:gau-divergence (Divergence)
**Divergence** của một trường $\mathbf{E}$ tại một điểm $P$ là thông lượng ra khỏi một mặt kín nhỏ bao quanh $P$, trên một đơn vị thể tích:
$$ \nabla\cdot\mathbf{E} = \lim_{\Delta V \to 0} \frac{1}{\Delta V}\oint_S \mathbf{E}\cdot\hat{\mathbf{n}}\,\mathrm{d}A . $$ {#eq:gau-divergence}
Divergence là một đại lượng vô hướng. Đơn vị của nó là đơn vị của trường chia cho mét; với điện trường, nó là N/(C m).
:::

Divergence cho ta biết có nhiều trường đi ra khỏi một miền nhỏ hơn số đi vào hay không. @fig:gau-div-signs cho thấy ba trường trong một mặt phẳng, mỗi trường có một hộp nhỏ nét đứt. Ở (a), trường tỏa ra từ tâm, và thông lượng ra khỏi hộp dương. Ở (b), trường đi vào ở trên và dưới và đi ra ở hai bên, và hai thông lượng triệt tiêu nhau. Ở (c), mọi mũi tên hướng sang phải, nhưng trường ở phía phải của hộp yếu hơn ở phía trái. Thông lượng đi ra ít hơn thông lượng đi vào, nên divergence âm. Một trường có thể hướng theo một phương ở mọi nơi mà vẫn có divergence. Điều quan trọng là trường thay đổi thế nào từ một mặt sang mặt đối diện.

::: figure fig:gau-div-signs {fig=e1-03-div-signs width=1 interactive=div-drag}
Ba trường trong một mặt phẳng, với một hộp nhỏ nét đứt ở tâm. (a) $\mathbf{E} = (x, y)$ tỏa ra: divergence bằng $+2$. (b) $\mathbf{E} = (x, -y)$ đi vào ở trên và dưới và đi ra ở hai bên: divergence bằng $0$. (c) $\mathbf{E} = (1 - 0{,}4x, 0)$ hướng sang phải và yếu dần theo $x$: divergence bằng $-0{,}4$. Trên trang web, người đọc kéo hộp qua một trường, và hộp cho thấy thông lượng toàn phần đi ra.
:::

## Divergence trong tọa độ Descartes

Định nghĩa không phụ thuộc vào hình dạng của mặt nhỏ. Một hộp có các cạnh dọc theo các trục là hình dễ tính nhất.

::: derivation der:gau-div-cartesian (Divergence trong tọa độ Descartes)
Lấy một hộp nhỏ có một đỉnh tại $(x, y, z)$ và các cạnh $\mathrm{d}x$, $\mathrm{d}y$ và $\mathrm{d}z$, @fig:gau-div-box. Hai mặt vuông góc với trục $x$ có diện tích $\mathrm{d}y\,\mathrm{d}z$. Trên mặt tại $x + \mathrm{d}x$, pháp tuyến hướng ra là $+\hat{\mathbf{x}}$, và thông lượng là $+E_x(x + \mathrm{d}x)\,\mathrm{d}y\,\mathrm{d}z$. Trên mặt tại $x$, pháp tuyến hướng ra là $-\hat{\mathbf{x}}$, và thông lượng là $-E_x(x)\,\mathrm{d}y\,\mathrm{d}z$. Với $\mathrm{d}x$ nhỏ, tổng của hai thông lượng là
$$ \bigl(E_x(x + \mathrm{d}x) - E_x(x)\bigr)\,\mathrm{d}y\,\mathrm{d}z = \frac{\partial E_x}{\partial x}\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z . $$
Các mặt vuông góc với $y$ và với $z$ cho $(\partial E_y/\partial y)\,\mathrm{d}V$ và $(\partial E_z/\partial z)\,\mathrm{d}V$, với $\mathrm{d}V = \mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z$. Cộng ba cặp và chia cho $\mathrm{d}V$:
$$ \nabla\cdot\mathbf{E} = \frac{\partial E_x}{\partial x} + \frac{\partial E_y}{\partial y} + \frac{\partial E_z}{\partial z} . $$ {#eq:gau-div-cartesian}
Trường cũng thay đổi một chút trên mỗi mặt. Điều này thêm các số hạng cỡ $\mathrm{d}V$ nhân một độ dài nhỏ, và chúng tiến về không trong giới hạn.
:::

::: lean der:gau-div-cartesian
Lean kiểm tra phép suy ra này cho một hình lập phương cạnh $h$ có một đỉnh tại điểm đó, khi $E_x$, $E_y$ và $E_z$ có đạo hàm theo trục của chính chúng tại đó. Nó lấy thông lượng qua mỗi cặp mặt bằng độ biến thiên của thành phần đó nhân với diện tích $h^2$. Sau đó nó chỉ ra rằng tổng ba thông lượng chia cho $h^3$ tiến tới @eq:gau-div-cartesian khi $h$ tiến tới $0$. Sự biến thiên của điện trường trên mỗi mặt không có trong Lean. Lean cũng kiểm tra @der:gau-differential. Với một họ các mặt kín nhỏ, cho thông lượng và điện tích bên trong, chia cho thể tích, tiến tới $\nabla\cdot\mathbf{E}$ và $\rho$. Nếu định luật Gauss đúng với mỗi mặt, Lean chỉ ra @eq:gau-differential. Bước ngược lại bằng định lí divergence không có trong Lean. Nó kiểm tra @der:gau-div-spherical với $r \ne 0$ khi $r^2E_r$ có đạo hàm: thông lượng ra khỏi lớp vỏ chia cho $4\pi r^2\,\mathrm{d}r$ tiến tới @eq:gau-div-spherical. Với $E_r = c/r^2$, Lean chỉ ra rằng $r^2E_r$ có đạo hàm bằng $0$. Trong tọa độ Descartes, với $r = \sqrt{x^2 + y^2 + z^2} > 0$, nó chỉ ra rằng $x/r^3$, $y/r^3$ và $z/r^3$ có đạo hàm theo trục của chính chúng là $(r^2 - 3x^2)/r^5$, $(r^2 - 3y^2)/r^5$ và $(r^2 - 3z^2)/r^5$, và tổng của chúng bằng $0$.
:::

::: figure fig:gau-div-box {fig=e1-03-div-box width=0.85}
Một hộp nhỏ có các cạnh $\mathrm{d}x$, $\mathrm{d}y$ và $\mathrm{d}z$, trong một trường dọc theo $x$ tăng theo $x$. Trường đi vào qua mặt tại $x$ (xám) và đi ra qua mặt tại $x + \mathrm{d}x$ (màu). Lượng đi ra nhiều hơn lượng đi vào, nên thông lượng toàn phần đi ra dương.
:::

Kí hiệu $\nabla\cdot\mathbf{E}$ được đọc như tích vô hướng của vectơ các đạo hàm $\nabla = (\partial/\partial x, \partial/\partial y, \partial/\partial z)$ với $\mathbf{E}$. Math 3.0 trình bày divergence và các quy tắc của nó (math3:N2, Chương 15). Với các trường của @fig:gau-div-signs, @eq:gau-div-cartesian cho $1 + 1 = 2$, $1 - 1 = 0$ và $-0{,}4 + 0 = -0{,}4$, là các giá trị trong chú thích.

## Định lí divergence

Bây giờ lấy một miền lớn $V$ có mặt kín $S$, và cắt nó thành nhiều hộp nhỏ, @fig:gau-div-theorem. Hai hộp chạm nhau có chung một mặt. Thông lượng ra khỏi một hộp qua mặt đó đi vào hộp kia. Vậy khi ta cộng thông lượng của mọi hộp, thông lượng qua mọi mặt bên trong triệt tiêu, và chỉ còn lại các mặt ở bên ngoài. Tổng của chúng là thông lượng ra khỏi $S$. Thông lượng ra khỏi mỗi hộp nhỏ là divergence của nó nhân với thể tích của nó. Trong giới hạn các hộp nhỏ, tổng trở thành một tích phân:

::: theorem thm:gau-div-theorem (Định lí divergence) {lean="none: physics3-lean chưa phát biểu định lí divergence trên một hộp; định lí này đã được đề nghị"}
Với một miền $V$ có mặt kín $S$, và một trường $\mathbf{E}$ có các đạo hàm liên tục trong $V$,
$$ \oint_S \mathbf{E}\cdot\hat{\mathbf{n}}\,\mathrm{d}A = \int_V \nabla\cdot\mathbf{E}\,\mathrm{d}V . $$ {#eq:gau-div-theorem}
:::

Lập luận trên không phải là một chứng minh đầy đủ, vì một mặt cong không khớp đúng với các hộp. Math 3.0 cho chứng minh (math3:N2, Chương 15). Gauss dùng các trường hợp riêng của nó vào năm 1813, và Ostrogradsky chứng minh nó trong trường hợp tổng quát vào năm 1826, nên một số sách gọi nó là định lí Gauss và các sách khác gọi là định lí Ostrogradsky. Trong @fig:gau-div-theorem, chính miền là một hình bậc thang gồm 64 hình vuông. Chương trình cộng thông lượng ra khỏi mỗi hình vuông và được 4,00, bằng thông lượng ra khỏi biên bậc thang.

::: figure fig:gau-div-theorem {fig=e1-03-div-theorem width=1}
Định lí divergence như một tổng trên các hộp nhỏ, vẽ thành các hình vuông trong một mặt cắt. (a) Hai hộp có chung một mặt. Thông lượng ra khỏi hộp trái qua mặt chung là thông lượng vào hộp phải, nên nó triệt tiêu trong tổng. (b) Một miền gồm 64 hình vuông trong trường $\mathbf{E} = (0{,}5x + 0{,}3x^2, 0{,}5y)$. Tổng các thông lượng ra khỏi các hình vuông bằng thông lượng ra khỏi biên ngoài (màu), 4,00 theo đơn vị của hình vẽ.
:::

## Định luật Gauss tại một điểm

::: derivation der:gau-differential (Dạng vi phân của định luật Gauss)
Áp dụng định luật Gauss cho một mặt kín nhỏ bao quanh một điểm tại đó điện tích trên một đơn vị thể tích là $\rho$. Mặt bao điện tích $\rho\,\Delta V$, nên thông lượng của nó là $\rho\,\Delta V/\varepsilon_0$. Chia cho $\Delta V$ và cho mặt co lại. Theo định nghĩa @eq:gau-divergence,
$$ \nabla\cdot\mathbf{E} = \frac{\rho}{\varepsilon_0} . $$ {#eq:gau-differential}
Bước này cũng đi ngược lại được. Lấy tích phân @eq:gau-differential trên một miền $V$ và dùng định lí divergence: thông lượng ra khỏi $S$ là tích phân của $\rho/\varepsilon_0$ trên $V$, tức là $q_\text{enc}/\varepsilon_0$. Vậy hai dạng nói cùng một điều.
:::

@eq:gau-differential mang tính cục bộ. Trong đó chỉ có điện trường gần một điểm và điện tích tại điểm đó, không có gì khác. Ở nơi $\rho$ dương, các đường sức bắt đầu; ở nơi $\rho$ âm, chúng kết thúc. Trong không gian trống, divergence bằng không, và các đường sức không bắt đầu cũng không kết thúc. Điều này không có nghĩa là điện trường bằng không ở đó. Điện trường của một điện tích ở ngoài một miền có divergence bằng không tại mọi điểm của miền.

## Các trường xuyên tâm

Với một trường có đối xứng cầu, $\mathbf{E} = E_r(r)\,\hat{\mathbf{r}}$, hộp là một hình không phù hợp. Một vỏ cầu mỏng tốt hơn. @fig:gau-div-shell vẽ một vỏ như vậy bên trong và bên ngoài một quả cầu tích điện đều.

::: figure fig:gau-div-shell {fig=e1-03-div-shell width=1}
Vỏ mỏng giữa hai mặt cầu bán kính $r$ và $r + \mathrm{d}r$, trên một mặt cắt qua một quả cầu tích điện đều bán kính $R$. Các mũi tên chỉ $E_r$ trên hai mặt cầu. (a) Một vỏ bên trong quả cầu, $r = 0{,}5R$ và $r + \mathrm{d}r = 0{,}7R$: thông lượng ra bằng $(0{,}7/0{,}5)^3 = 2{,}74$ lần thông lượng vào, và divergence bằng $\rho/\varepsilon_0$. (b) Một vỏ bên ngoài quả cầu, $r = 1{,}25R$ và $r + \mathrm{d}r = 1{,}55R$: $r^2E_r$ như nhau trên hai mặt cầu, thông lượng ra bằng thông lượng vào, và divergence bằng không.
:::

::: derivation der:gau-div-spherical (Divergence của một trường xuyên tâm)
Lấy vỏ giữa hai mặt cầu bán kính $r$ và $r + \mathrm{d}r$. Thông lượng ra qua mặt cầu ngoài là $E_r(r + \mathrm{d}r)\,4\pi(r + \mathrm{d}r)^2$. Thông lượng ra qua mặt cầu trong là $-E_r(r)\,4\pi r^2$, vì ở đó pháp tuyến hướng ra của vỏ hướng về tâm. Tổng là độ thay đổi của $4\pi r^2 E_r$ trên $\mathrm{d}r$, tức là $4\pi\,\mathrm{d}(r^2 E_r)/\mathrm{d}r$ nhân $\mathrm{d}r$. Thể tích của vỏ là $4\pi r^2\,\mathrm{d}r$. Do tính đối xứng, divergence như nhau tại mọi điểm của vỏ, nên nó bằng thông lượng chia cho thể tích:
$$ \nabla\cdot\mathbf{E} = \frac{1}{r^2}\frac{\mathrm{d}}{\mathrm{d}r}\left(r^2 E_r\right) . $$ {#eq:gau-div-spherical}
:::

Dạng này chỉ đúng cho một trường hướng theo $\hat{\mathbf{r}}$ và chỉ phụ thuộc vào $r$. Dạng tổng quát trong tọa độ cầu có thêm các số hạng (math3:N2, Chương 15). Hai phép kiểm tra với các trường từ @sec:gau-symmetry:

- Bên trong một quả cầu đều, $E_r = \rho r/(3\varepsilon_0)$. Khi đó $r^2 E_r = \rho r^3/(3\varepsilon_0)$, đạo hàm của nó là $\rho r^2/\varepsilon_0$, và @eq:gau-div-spherical cho $\rho/\varepsilon_0$, đúng như phải thế.
- Bên ngoài một quả cầu bất kì có đối xứng cầu, $E_r = kQ/r^2$. Khi đó $r^2 E_r = kQ$ là một hằng số, và divergence bằng không. Ở đó không có điện tích.

::: example ex:gau-div-kr (Một trường tăng theo r)
Trong một miền, điện trường là $\mathbf{E} = \gamma\,r\,\hat{\mathbf{r}}$ với $\gamma = \qty{2.0e5}{N/(C m)}$: nó hướng ra xa gốc tọa độ và tăng tỉ lệ với khoảng cách. Tìm divergence của nó và điện tích trên một đơn vị thể tích tạo ra nó.

*Ước lượng.* Divergence bằng vài lần $\gamma$, nên $\rho$ vào khoảng $10^{-11} \times 6 \times 10^5 = 6 \times 10^{-6}$ tính bằng C/m³.

*Lời giải.* Với @eq:gau-div-spherical, $r^2 E_r = \gamma r^3$, đạo hàm của nó là $3\gamma r^2$, và divergence là $3\gamma$. Trong tọa độ Descartes, trường là $\gamma\,(x, y, z)$, và @eq:gau-div-cartesian lại cho $\gamma + \gamma + \gamma = 3\gamma$. Theo @eq:gau-differential,
$$ \rho = 3\varepsilon_0 \gamma = \qty{5.31e-6}{C/m^3} . $$

*Kiểm tra.* Điện tích trên một đơn vị thể tích như nhau tại mọi điểm. Đây là điện trường bên trong một quả cầu đều của @sec:gau-symmetry, có độ lớn $\rho r/(3\varepsilon_0)$, nên $\gamma$ bằng $\rho/(3\varepsilon_0)$.
:::

## Điện tích điểm như một giới hạn

Điện trường của một điện tích điểm, $\mathbf{E} = kq\,\hat{\mathbf{r}}/r^2$, có $r^2 E_r = kq$, nên divergence của nó bằng không tại mọi điểm trừ gốc tọa độ. @fig:gau-div-point (a) cho thấy điều này với một hộp nhỏ ở xa điện tích: các đường đi vào qua mặt gần đi ra qua mặt xa và các mặt bên, và thông lượng toàn phần bằng không. Nhưng một mặt cầu bao quanh điện tích có thông lượng $q/\varepsilon_0$, dù mặt cầu nhỏ đến đâu. Toàn bộ thông lượng đến từ một điểm.

::: figure fig:gau-div-point {fig=e1-03-div-point width=1}
(a) Một điện tích điểm $q$. Một hộp nhỏ ở xa điện tích có thông lượng toàn phần bằng không, nên divergence bằng không ở đó. Một mặt cầu nhỏ bao quanh điện tích (nét đứt) có thông lượng $q/\varepsilon_0$, dù nó nhỏ đến đâu. (b) Điện trường của một quả cầu đều có điện tích $q$ và bán kính $a$, theo $r$, với $a$ bằng 1, 0,7 và 0,5. Bên trong, điện trường tăng theo đường thẳng; bên ngoài, cả ba theo $kq/r^2$. Khi $a$ co lại, điện tích trên một đơn vị thể tích tăng, và điện trường bên ngoài không đổi.
:::

@fig:gau-div-point (b) cho thấy cách nghĩ về điều này. Trải điện tích $q$ đều trong một quả cầu nhỏ bán kính $a$. Điện tích trên một đơn vị thể tích là $3q/(4\pi a^3)$, và bên ngoài quả cầu, điện trường là điện trường của điện tích điểm. Khi $a$ co lại, điện trường bên ngoài giữ nguyên, và $\rho$ trở nên lớn hơn trong một quả cầu nhỏ hơn, còn tích phân của nó vẫn là $q$. Trong giới hạn, $\rho$ bằng không ở mọi nơi trừ gốc tọa độ, nơi nó không có giá trị hữu hạn. Các nhà vật lí viết một mật độ như thế bằng hàm delta Dirac, $\rho = q\,\delta^3(\mathbf{r})$, một giới hạn của các hàm mà tích phân trên mọi miền bao quanh gốc tọa độ bằng 1. Khi đó @eq:gau-differential cũng đúng cho các điện tích điểm. Chương 4 gặp lại cùng giới hạn này: năng lượng của một điện tích trên một mặt cầu tăng không giới hạn khi mặt cầu co lại (@est:pot-electron-radius).

::: check chk:gau-divergence
1. Một điện trường là $\mathbf{E} = \alpha x\,\hat{\mathbf{x}}$ với $\alpha = \qty{3.0}{N/(C m)}$. Tìm divergence của nó và điện tích trên một đơn vị thể tích.
2. Trong một miền, divergence của $\mathbf{E}$ bằng không. Điện trường có phải bằng không ở đó không? Cho một ví dụ.
3. Trong @fig:gau-div-signs (c), mọi mũi tên hướng sang phải. Vì sao divergence âm?
4. Một trường xuyên tâm là $E_r = b/r$, với $b$ là một hằng số. Tìm divergence của nó bằng @eq:gau-div-spherical.
:::
