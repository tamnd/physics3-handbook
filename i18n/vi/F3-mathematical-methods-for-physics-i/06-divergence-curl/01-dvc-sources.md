---
title: Nguồn và giếng
source: content/F3-mathematical-methods-for-physics-i/06-divergence-curl/01-dvc-sources.md
source_hash: "290efae2"
translator: agent
reviewed_by: ""
---

Hãy hình dung một hộp nhỏ, đứng yên trong không gian, nằm trong một dòng nước hay dòng không khí, như trong @fig:dvc-box. Chất lưu chảy vào hộp qua một số mặt và chảy ra qua các mặt khác. Nếu lượng chảy ra nhiều hơn lượng chảy vào, thì một thứ gì đó bên trong hộp phải tạo ra chất lưu, hoặc chất lưu bên trong phải nở ra. Nếu lượng chảy vào nhiều hơn lượng chảy ra, thì một thứ gì đó phải lấy chất lưu đi, hoặc chất lưu phải bị nén lại. Sự cân bằng của dòng chảy qua các mặt của một hộp nhỏ cho bạn biết điều gì xảy ra tại vị trí của hộp. Mục này biến sự cân bằng đó thành một đạo hàm.

## Lượng chảy ra khỏi một hộp nhỏ

::: figure fig:dvc-box {fig=f3-06-box width=1 interactive=small-box}
(a) Một hộp nhỏ có các cạnh dọc theo các trục, nằm trong một dòng chảy $\mathbf{v}$. Dòng chảy đi vào qua mặt tại $x$ và đi ra qua mặt tại $x + \Delta x$. (b) Cũng hộp đó nhìn dọc theo $z$: các mũi tên trên bốn mặt trong mặt phẳng, mỗi mũi tên dài bằng thành phần của $\mathbf{v}$ vuông góc với mặt của nó.
:::

Cho dòng chảy có vận tốc $\mathbf{v}(x, y, z)$, một trường vectơ như trong @eq:grd-vector-field, với ba thành phần. Lấy một hộp có một đỉnh tại $(x, y, z)$ và các cạnh $\Delta x$, $\Delta y$ và $\Delta z$ dọc theo các trục. Qua một mặt có diện tích $A$, chất lưu đi qua trong một giây lấp đầy một lớp mỏng có diện tích $A$ và bề dày bằng tốc độ vuông góc với mặt. Vậy thể tích đi qua mỗi giây bằng thành phần của $\mathbf{v}$ vuông góc với mặt nhân với $A$.

Bắt đầu với hai mặt vuông góc với trục $x$, mỗi mặt có diện tích $\Delta y\,\Delta z$. Qua mặt tại $x + \Delta x$ thể tích $v_x(x + \Delta x, y, z)\,\Delta y\,\Delta z$ đi ra mỗi giây, và qua mặt tại $x$ thể tích $v_x(x, y, z)\,\Delta y\,\Delta z$ đi vào. Hộp nhỏ, nên $v_x$ thay đổi ít trên một mặt, và giá trị của nó tại đỉnh của mặt đại diện cho cả mặt. Lượng chảy ra ròng qua cặp mặt này là
$$ \bigl[v_x(x + \Delta x, y, z) - v_x(x, y, z)\bigr]\,\Delta y\,\Delta z \approx \frac{\partial v_x}{\partial x}\,\Delta x\,\Delta y\,\Delta z , $$
theo định nghĩa của đạo hàm riêng, @eq:grd-partial. Các cặp mặt vuông góc với $y$ và với $z$ cho $(\partial v_y/\partial y)\,\Delta V$ và $(\partial v_z/\partial z)\,\Delta V$ theo cùng cách, với $\Delta V = \Delta x\,\Delta y\,\Delta z$ là thể tích của hộp. Cộng ba cặp lại, chia cho thể tích, và cho hộp co lại về điểm đó. Sai số của các phép xấp xỉ co lại nhanh hơn $\Delta V$, và giới hạn là divergence của $\mathbf{v}$:
$$ \nabla \cdot \mathbf{v} = \lim_{\Delta V \to 0} \frac{\text{net volume out per second}}{\Delta V} = \frac{\partial v_x}{\partial x} + \frac{\partial v_y}{\partial y} + \frac{\partial v_z}{\partial z} . $$ {#eq:dvc-div}
Kí hiệu này đọc $\nabla$ như vectơ các đạo hàm $\hat{\mathbf{x}}\,\partial/\partial x + \hat{\mathbf{y}}\,\partial/\partial y + \hat{\mathbf{z}}\,\partial/\partial z$, vectơ đã cho gradient trong @eq:grd-gradient. Tích vô hướng của nó với $\mathbf{v}$ ghép mỗi đạo hàm với thành phần của riêng nó rồi cộng lại, như tích vô hướng của @eq:vec-dot-components. Divergence của một trường vectơ là một trường vô hướng: một con số tại mỗi điểm. Một trường trong mặt phẳng có hai thành phần, và divergence của nó có hai số hạng.

Mỗi số hạng của @eq:dvc-div đặt một câu hỏi: thành phần dọc theo một trục có tăng dọc theo chính trục đó không? Nếu $v_x$ ở mặt bên phải lớn hơn ở mặt bên trái, thì lượng đi ra ở bên phải nhiều hơn lượng đi vào ở bên trái. Một thành phần thay đổi theo phương ngang với trục của nó, như $v_x$ tăng theo $y$, mang ra khỏi hộp đúng bằng lượng nó mang vào, và không đóng góp gì.

Trong nước, chất không nén được, thể tích trong một hộp giữ nguyên, nên một lượng chảy ra ròng khỏi một hộp cần một nguồn bên trong thêm nước vào, và một lượng chảy vào ròng cần một giếng lấy nước đi. Divergence của vận tốc của nước là **mật độ nguồn**: thể tích mà các nguồn thêm vào mỗi giây, trên một đơn vị thể tích. Ở nơi không có nguồn hay giếng, $\nabla \cdot \mathbf{v} = 0$. Divergence của vận tốc có đơn vị $\mathrm{m/s}$ trên mét, tức là $\mathrm{s^{-1}}$. Với mọi trường vectơ, divergence có đơn vị của trường trên mét.

@fig:dvc-source-sink cho thấy ba dòng chảy trong một mặt phẳng. Trong dòng chảy $\mathbf{v} = c\,(x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}})$, với $c > 0$, $\partial v_x/\partial x = c$ và $\partial v_y/\partial y = c$, nên $\nabla \cdot \mathbf{v} = 2c$ tại mọi điểm, không chỉ tại tâm. Mọi hộp, dù đặt ở đâu, đều mất nhiều hơn nhận. Dòng chảy với dấu ngược lại có divergence $-2c$ ở mọi nơi, và một dòng chảy đều có divergence bằng không. Các mũi tên của (a) chỉ ra xa tâm, nhưng đó không phải là điều tạo nên divergence: một hộp ở xa tâm có cùng divergence với một hộp ở tâm.

::: figure fig:dvc-source-sink {fig=f3-06-source-sink width=1}
Ba dòng chảy trong một mặt phẳng và một hộp vuông nhỏ trong mỗi dòng. (a) Nguồn $\mathbf{v} = c\,(x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}})$: lượng rời mỗi hộp nhiều hơn lượng đi vào. (b) Giếng $\mathbf{v} = -c\,(x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}})$. (c) Một dòng chảy đều: lượng đi vào mỗi hộp bằng lượng rời khỏi nó.
:::

## Một đám khí nở ra

::: example ex:dvc-cloud (Một đám khí nở ra)
Một luồng khí nở ra vào một buồng chân không. Tại một thời điểm, vận tốc của khí tại vị trí $\mathbf{r}$ tính từ tâm của luồng khí là $\mathbf{v} = c\,\mathbf{r}$, với $c = \qty{0.50}{s^{-1}}$. Tìm divergence của vận tốc, và tốc độ giảm của khối lượng riêng của khí, tính theo tỉ lệ với khối lượng riêng, tại thời điểm đó.

*Ước lượng.* Mỗi phần tử khí nhỏ bị kéo giãn đồng thời dọc theo cả ba trục. Dọc theo một trục, chiều dài của nó tăng $c$ lần chính nó mỗi giây, nên thể tích của nó sẽ tăng với tốc độ cỡ ba lần như vậy.

*Divergence.* Các thành phần là $v_x = cx$, $v_y = cy$ và $v_z = cz$. Theo @eq:dvc-div,
$$ \nabla \cdot \mathbf{v} = c + c + c = 3c = \qty{1.5}{s^{-1}} , $$
tại mọi điểm của luồng khí. Mỗi giây, mỗi hộp nhỏ mất một thể tích khí bằng 1,5 lần thể tích của chính nó.

*Khối lượng riêng.* Không có khí nào được tạo ra bên trong luồng khí, nên khối lượng trong một phần tử khí giữ nguyên trong khi thể tích $V$ của nó tăng với tốc độ $(\nabla \cdot \mathbf{v})\,V$. Khi đó khối lượng riêng $\rho = m/V$ giảm với tốc độ
$$ \frac{\mathrm{d}\rho}{\mathrm{d}t} = -\frac{m}{V^2}\,\frac{\mathrm{d}V}{\mathrm{d}t} = -\rho\,(\nabla \cdot \mathbf{v}) , $$ {#eq:dvc-density-rate}
nên tại thời điểm này khối lượng riêng giảm 1,5 lần chính nó mỗi giây, hay 15 phần trăm của nó trong \qty{0.10}{s} đầu tiên, nếu tốc độ giữ nguyên lâu như vậy.

*Kiểm tra.* Mặt của một quả cầu khí bán kính $R$ quanh tâm đi ra với $\dot R = cR$, và thể tích $V = \tfrac43\pi R^3$ của nó tăng với tốc độ $4\pi R^2 \dot R = 3c\,V$: cùng tốc độ, tính từ cả quả cầu.
:::

Dấu của divergence là dấu của một sự thay đổi thể tích. Trong một chất khí nở ra nó dương, và trong một chất khí bị nén nó âm, mà trong cả hai trường hợp đều không có nguồn hay giếng khí. Trong nước, chất không thay đổi thể tích, chỉ một nguồn hay một giếng mới làm nó khác không. @eq:dvc-density-rate đúng khi khối lượng riêng như nhau trong toàn bộ chất khí; Chương 8 đưa ra định luật tổng quát của sự bảo toàn khối lượng, phương trình liên tục, và rút ra nó từ định lí divergence.

## Một vòi nước và một lỗ thoát

Hãy trở lại bồn rửa của @fig:dvc-opening. Coi nước như một lớp mỏng có độ sâu $h$, để dòng chảy nằm trong mặt phẳng của mặt nước và như nhau ở mọi độ sâu. Tia nước thêm thể tích $Q$ mỗi giây tại một điểm, và nước loang ra từ đó đều theo mọi hướng. Qua một đường tròn bán kính $r$ quanh tia nước, toàn bộ $Q$ phải đi qua mỗi giây, qua mặt bên của một hình trụ có diện tích $2\pi r h$. Vậy tốc độ của nước là
$$ v = \frac{Q}{2\pi h r} , $$ {#eq:dvc-sheet-source}
hướng ra xa tia nước. Tốc độ giảm theo $1/r$: cũng lượng nước đó trải ra trên những đường tròn ngày càng dài. Với $Q = \qty{0.10}{L/s}$, tức là \qty{1.0e-4}{m^3/s}, và $h = \qty{5.0}{mm}$, nước chuyển động với \qty{0.064}{m/s} ở cách tia nước \qty{5.0}{cm}, và với \qty{0.032}{m/s} ở cách \qty{10}{cm}.

Divergence của dòng chảy này là bao nhiêu? Theo các thành phần, với tia nước ở gốc tọa độ, $\mathbf{v} = (Q/2\pi h)\,(x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}})/r^2$, và $r^2 = x^2 + y^2$. Quy tắc đạo hàm của thương cho
$$ \frac{\partial}{\partial x}\,\frac{x}{x^2 + y^2} = \frac{(x^2 + y^2) - x \cdot 2x}{(x^2 + y^2)^2} = \frac{y^2 - x^2}{r^4} , \qquad \frac{\partial}{\partial y}\,\frac{y}{x^2 + y^2} = \frac{x^2 - y^2}{r^4} . $$
Hai số hạng triệt tiêu nhau, và $\nabla \cdot \mathbf{v} = 0$ tại mọi điểm trừ chính tia nước, nơi công thức không có giá trị. Các mũi tên tỏa ra và ngắn dần, nhưng không có nước nào được tạo ra ở xa tia nước, như @fig:dvc-point-source b cho thấy với một hộp nhỏ giữa hai đường tròn: lượng đi vào qua cạnh trong của nó đi ra qua cạnh ngoài. Toàn bộ nguồn của dòng chảy này nằm tại một điểm. Trong một bồn rửa thật nó nằm trong một vùng nhỏ nơi tia nước rơi xuống, và divergence ở đó lớn.

::: figure fig:dvc-point-source {fig=f3-06-point-source width=1}
(a) Dòng chảy của một lớp nước mỏng ra xa một tia nước, với tốc độ của @eq:dvc-sheet-source, và hai đường tròn quanh tia nước: cùng một thể tích đi qua mỗi đường tròn mỗi giây. (b) Một hộp nhỏ giữa hai đường tròn, ở xa tia nước. Dòng chảy vào qua cạnh trong nhanh hơn, nhưng cạnh ngoài dài hơn, và hai dòng chảy bằng nhau.
:::

Lỗ thoát là cũng dòng chảy đó theo chiều ngược lại. Nước chạy về phía lỗ với tốc độ $Q/(2\pi h r)$, trong đó $Q$ bây giờ là thể tích rời đi mỗi giây, và divergence bằng không ở mọi nơi trừ tại lỗ. Chuyển động xoáy quanh lỗ thoát không thay đổi điều này, vì một dòng chảy quanh một đường tròn mang vào mỗi hộp đúng bằng lượng nó mang ra. @sec:dvc-turning đo chuyển động xoáy đó.

## Một chất khí bị nén

::: example ex:dvc-pump (Khí trong một cái bơm bị bịt kín)
Một cái bơm xe đạp bị bịt đầu ra (@fig:dvc-pump). Cột không khí trong nó dài $L = \qty{0.30}{m}$, và pít-tông đi vào với $u = \qty{0.40}{m/s}$. Không khí có khối lượng riêng $\rho = \qty{1.20}{kg/m^3}$ tại thời điểm này. Lấy $x$ dọc theo bơm tính từ đầu bịt kín, và giả sử không khí vẫn đều khi bị nén, để vận tốc của nó tăng tỉ lệ với $x$, từ không tại đầu bịt kín đến $-u$ tại pít-tông. Tìm divergence của vận tốc của không khí, và tốc độ tăng của khối lượng riêng của nó.

*Ước lượng.* Cột khí ngắn đi $u$ mỗi giây trên $L$, một tỉ lệ $u/L$ cỡ 1,3 mỗi giây, nên khối lượng riêng sẽ tăng cỡ 1,3 lần chính nó mỗi giây.

*Divergence.* Vận tốc là $v_x = -ux/L$, với $v_y = v_z = 0$. Theo @eq:dvc-div,
$$ \nabla \cdot \mathbf{v} = \frac{\partial v_x}{\partial x} = -\frac{u}{L} = -\frac{\qty{0.40}{m/s}}{\qty{0.30}{m}} = \qty{-1.333}{s^{-1}} . $$
Nó âm và như nhau tại mọi điểm: mỗi hộp không khí nhỏ co lại.

*Khối lượng riêng.* Theo @eq:dvc-density-rate,
$$ \frac{\mathrm{d}\rho}{\mathrm{d}t} = -\rho\,(\nabla \cdot \mathbf{v}) = (\qty{1.20}{kg/m^3})(\qty{1.333}{s^{-1}}) = \qty{1.60}{kg/(m^3 s)} . $$
*Kiểm tra.* Khối lượng của không khí là $\rho A L$, với $A$ là tiết diện của bơm, và nó giữ nguyên. Vậy $\rho L$ không đổi, và $\mathrm{d}\rho/\mathrm{d}t = -(\rho/L)\,\mathrm{d}L/\mathrm{d}t = \rho u/L$, cùng kết quả cho cả cột khí.
:::

::: figure fig:dvc-pump {fig=f3-06-pump width=1}
Một cái bơm xe đạp bị bịt đầu ra. Pít-tông đi vào với tốc độ $u$, và khí chuyển động với tốc độ tăng từ không tại đầu bịt kín đến $u$ tại pít-tông, tỉ lệ với khoảng cách tới đầu bịt kín.
:::

Giả thiết không khí đều cần pít-tông chuyển động chậm hơn nhiều so với âm thanh, vốn đi hết chiều dài bơm trong khoảng một phần nghìn giây. Một cú đẩy nhanh, như một nhát búa vào pít-tông, tạo ra một sóng không khí bị nén chạy dọc theo bơm, và khi đó divergence lớn gần mặt đầu sóng và bằng không ở phía trước nó.

::: check chk:dvc-sources
1. Tìm divergence của $\mathbf{v} = 2x\,\hat{\mathbf{x}} - y\,\hat{\mathbf{y}} + 3z\,\hat{\mathbf{z}}$. Đó có phải là một dòng nước không có nguồn không?
2. Tìm divergence của $\mathbf{v} = xy\,\hat{\mathbf{x}} + yz\,\hat{\mathbf{y}} + zx\,\hat{\mathbf{z}}$ tại điểm $(1, 2, 3)$.
3. Với tia nước của bồn rửa trong bài, tìm tốc độ của nước ở cách tia nước \qty{20}{cm}, và thể tích đi qua một đường tròn bán kính đó mỗi giây.
4. Chứng tỏ rằng dòng chảy $\mathbf{v} = ky\,\hat{\mathbf{x}}$, với $k$ là một hằng số, không có divergence, dù tốc độ của nó thay đổi từ chỗ này sang chỗ khác.
:::
