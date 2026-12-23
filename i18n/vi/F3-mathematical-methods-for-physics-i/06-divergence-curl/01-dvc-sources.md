---
title: Nguồn và giếng
source: content/F3-mathematical-methods-for-physics-i/06-divergence-curl/01-dvc-sources.md
source_hash: "ba0aced9"
translator: agent
reviewed_by: ""
---

Hãy cầm một quả bóng bay bị xì và đưa tay dò quanh nó. Không khí thổi ra xa quả bóng, và không có luồng nào thổi vào. Bạn biết không khí từ bên trong thoát ra, dù có thể không tìm thấy lỗ thủng: lượng chảy ra khỏi vùng quanh quả bóng nhiều hơn lượng chảy vào. Nhà vật lí dùng cùng phép thử đó cho mọi dòng chảy, với một hộp nhỏ thay cho quả bóng (@fig:dvc-box).

Hộp đứng yên trong không gian. Chất lưu chảy vào hộp qua một số mặt và chảy ra qua các mặt khác. Nếu lượng chảy ra nhiều hơn lượng chảy vào, thì trong hộp có cái gì đó thêm chất lưu vào, hoặc chất lưu bên trong nở ra. Nếu lượng chảy vào nhiều hơn, thì có cái gì đó lấy chất lưu đi, hoặc chất lưu bị nén lại. Vậy chỉ cần so lượng vào và lượng ra ở các mặt là bạn biết điều gì xảy ra bên trong. Mục này biến phép so sánh đó thành một đạo hàm.

## Lượng chảy ra khỏi một hộp nhỏ

::: figure fig:dvc-box {fig=f3-06-box width=1 interactive=small-box}
(a) Một hộp nhỏ có các cạnh dọc theo các trục, nằm trong một dòng chảy $\mathbf{v}$. Dòng chảy đi vào qua mặt tại $x$ và đi ra qua mặt tại $x + \Delta x$. (b) Cũng hộp đó nhìn dọc theo $z$: các mũi tên trên bốn mặt trong mặt phẳng, mỗi mũi tên dài bằng thành phần của $\mathbf{v}$ vuông góc với mặt của nó.
:::

Gọi vận tốc của dòng chảy là $\mathbf{v}(x, y, z)$, một trường vectơ có ba thành phần như trong @eq:grd-vector-field. Lấy một hộp có một đỉnh tại $(x, y, z)$ và các cạnh $\Delta x$, $\Delta y$ và $\Delta z$ dọc theo các trục. Có bao nhiêu chất lưu đi qua một mặt có diện tích $A$? Trong một giây, chất lưu đi được quãng đường bằng tốc độ của nó, và phần đã qua mặt lấp đầy một lớp có bề dày đó. Vậy thể tích đi qua mỗi giây bằng $A$ nhân với thành phần của $\mathbf{v}$ vuông góc với mặt.

Bắt đầu với hai mặt vuông góc với trục $x$, mỗi mặt có diện tích $\Delta y\,\Delta z$. Qua mặt tại $x + \Delta x$ thể tích $v_x(x + \Delta x, y, z)\,\Delta y\,\Delta z$ đi ra mỗi giây, và qua mặt tại $x$ thể tích $v_x(x, y, z)\,\Delta y\,\Delta z$ đi vào. Hộp nhỏ nên $v_x$ thay đổi ít trên một mặt, và ta dùng giá trị tại đỉnh cho cả mặt. Lượng chảy ra ròng qua cặp mặt này là
$$ \bigl[v_x(x + \Delta x, y, z) - v_x(x, y, z)\bigr]\,\Delta y\,\Delta z \approx \frac{\partial v_x}{\partial x}\,\Delta x\,\Delta y\,\Delta z , $$
theo định nghĩa của đạo hàm riêng, @eq:grd-partial. Gọi $\Delta V = \Delta x\,\Delta y\,\Delta z$ là thể tích của hộp. Tương tự, các cặp mặt vuông góc với $y$ và với $z$ đóng góp $(\partial v_y/\partial y)\,\Delta V$ và $(\partial v_z/\partial z)\,\Delta V$. Cộng ba cặp lại, chia cho thể tích, rồi cho hộp co lại về điểm đó. Sai số của các phép gần đúng giảm nhanh hơn $\Delta V$, và giới hạn là divergence của $\mathbf{v}$:
$$ \nabla \cdot \mathbf{v} = \lim_{\Delta V \to 0} \frac{\text{thể tích ra ròng mỗi giây}}{\Delta V} = \frac{\partial v_x}{\partial x} + \frac{\partial v_y}{\partial y} + \frac{\partial v_z}{\partial z} . $$ {#eq:dvc-div}
Trong kí hiệu này, $\nabla$ là vectơ các đạo hàm $\hat{\mathbf{x}}\,\partial/\partial x + \hat{\mathbf{y}}\,\partial/\partial y + \hat{\mathbf{z}}\,\partial/\partial z$, vectơ ta đã dùng để viết gradient trong @eq:grd-gradient. Tích vô hướng với $\mathbf{v}$ được tính như trong @eq:vec-dot-components: mỗi đạo hàm tác dụng lên thành phần ứng với nó, rồi cộng các kết quả. Divergence của một trường vectơ là một trường vô hướng, một con số tại mỗi điểm. Một trường trong mặt phẳng có hai thành phần, nên divergence có hai số hạng.

Mỗi số hạng của @eq:dvc-div cho biết một thành phần có tăng dọc theo chính trục của nó hay không. Nếu $v_x$ ở mặt bên phải lớn hơn ở mặt bên trái, thì lượng đi ra ở bên phải nhiều hơn lượng đi vào ở bên trái. Còn nếu $v_x$ tăng theo $y$, thì lượng ra khỏi hộp đúng bằng lượng đi vào, và không có đóng góp nào.

Nước gần như không nén được, và ta coi thể tích của nước là không đổi. Khi đó, muốn có một lượng nước chảy ra ròng khỏi hộp thì bên trong phải có một nguồn thêm nước vào, còn muốn có một lượng chảy vào ròng thì phải có một giếng lấy nước đi. Divergence của vận tốc của nước là **mật độ nguồn**: thể tích mà các nguồn thêm vào mỗi giây, tính trên một đơn vị thể tích. Ở nơi không có nguồn hay giếng, $\nabla \cdot \mathbf{v} = 0$. Divergence của vận tốc có đơn vị $\mathrm{m/s}$ trên mét, tức là $\mathrm{s^{-1}}$. Với mọi trường vectơ, đơn vị của divergence là đơn vị của trường chia cho mét.

@fig:dvc-source-sink vẽ ba dòng chảy trong một mặt phẳng. Dòng thứ nhất là $\mathbf{v} = c\,(x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}})$, với $c > 0$. Ở đây $\partial v_x/\partial x = c$ và $\partial v_y/\partial y = c$, nên $\nabla \cdot \mathbf{v} = 2c$. Điều này đúng tại mọi điểm, không chỉ tại tâm: mọi hộp, dù đặt ở đâu, đều mất nhiều hơn nhận. Các mũi tên của (a) chỉ ra xa tâm, nhưng đó không phải là nguyên nhân làm divergence khác không. Nguyên nhân là các mũi tên dài ra khi đi từ mặt này sang mặt kia của hộp. Dòng chảy với dấu ngược lại có divergence $-2c$ ở mọi nơi, còn dòng chảy đều có divergence bằng không.

::: figure fig:dvc-source-sink {fig=f3-06-source-sink width=1}
Ba dòng chảy trong một mặt phẳng và một hộp vuông nhỏ trong mỗi dòng. (a) Nguồn $\mathbf{v} = c\,(x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}})$: lượng rời mỗi hộp nhiều hơn lượng đi vào. (b) Giếng $\mathbf{v} = -c\,(x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}})$. (c) Một dòng chảy đều: lượng đi vào mỗi hộp bằng lượng đi ra.
:::

## Một đám khí nở ra

::: example ex:dvc-cloud (Một đám khí nở ra)
Một đám khí nở ra trong một buồng chân không. Tại một thời điểm, vận tốc của khí tại vị trí $\mathbf{r}$ tính từ tâm đám khí là $\mathbf{v} = c\,\mathbf{r}$, với $c = \qty{0.50}{s^{-1}}$. Tìm divergence của vận tốc tại thời điểm đó. Tìm cả tốc độ giảm của khối lượng riêng, so với chính khối lượng riêng.

*Ước lượng.* Mỗi phần tử khí nhỏ bị kéo giãn đồng thời dọc theo cả ba trục. Dọc theo một trục, chiều dài của nó tăng mỗi giây một lượng bằng $c$ lần chính nó. Vậy thể tích phải tăng nhanh gấp khoảng ba lần như thế.

*Divergence.* Các thành phần là $v_x = cx$, $v_y = cy$ và $v_z = cz$. Theo @eq:dvc-div,
$$ \nabla \cdot \mathbf{v} = c + c + c = 3c = \qty{1.5}{s^{-1}} , $$
tại mọi điểm của đám khí. Với tốc độ này, mỗi giây một hộp nhỏ mất đi một lượng khí bằng 1,5 lần thể tích của hộp.

*Khối lượng riêng.* Không có khí nào được tạo ra bên trong đám khí, nên khối lượng của một phần tử khí giữ nguyên trong khi thể tích $V$ tăng với tốc độ $(\nabla \cdot \mathbf{v})\,V$. Khi đó khối lượng riêng $\rho = m/V$ giảm với tốc độ
$$ \frac{\mathrm{d}\rho}{\mathrm{d}t} = -\frac{m}{V^2}\,\frac{\mathrm{d}V}{\mathrm{d}t} = -\rho\,(\nabla \cdot \mathbf{v}) , $$ {#eq:dvc-density-rate}
nên tại thời điểm này khối lượng riêng giảm với tốc độ bằng 1,5 lần chính nó mỗi giây, hay 15 phần trăm trong \qty{0.10}{s} đầu tiên, nếu tốc độ đó giữ nguyên trong suốt thời gian ấy.

*Kiểm tra.* Xét một quả cầu khí bán kính $R$ quanh tâm. Mặt của nó đi ra với tốc độ $\dot R = cR$, và thể tích $V = \tfrac43\pi R^3$ tăng với tốc độ $4\pi R^2 \dot R = 3c\,V$: cùng kết quả, lần này tính cho cả quả cầu.
:::

Vậy có divergence chưa hẳn là có nguồn. Chất khí đang nở có divergence dương, chất khí đang bị nén có divergence âm, dù không có khí nào được thêm vào hay lấy đi. Với nước, thể tích không thay đổi, nên chỉ một nguồn hay một giếng mới làm divergence khác không. @eq:dvc-density-rate đúng khi khối lượng riêng như nhau trong toàn bộ chất khí. Chương 8 đưa ra dạng tổng quát của định luật bảo toàn khối lượng, phương trình liên tục, và rút ra nó từ định lí divergence.

## Một vòi nước và một lỗ thoát

Hãy trở lại bồn rửa của @fig:dvc-opening. Coi nước là một lớp mỏng có độ sâu $h$, chảy dọc theo mặt nước với tốc độ như nhau ở mọi độ sâu. Tia nước thêm thể tích $Q$ mỗi giây tại một điểm, và từ đó nước loang đều ra mọi hướng. Bây giờ vẽ một đường tròn bán kính $r$ quanh tia nước. Mỗi giây, toàn bộ $Q$ phải đi qua đường tròn này, tức là qua mặt bên của một hình trụ có diện tích $2\pi r h$. Vậy tốc độ của nước là
$$ v = \frac{Q}{2\pi h r} , $$ {#eq:dvc-sheet-source}
hướng ra xa tia nước. Tốc độ giảm theo $1/r$, vì cũng lượng nước đó phải trải ra trên những đường tròn ngày càng dài. Lấy $Q = \qty{0.10}{L/s}$, tức là \qty{1.0e-4}{m^3/s}, và $h = \qty{5.0}{mm}$. Khi đó nước chảy với tốc độ \qty{0.064}{m/s} ở cách tia nước \qty{5.0}{cm}, và \qty{0.032}{m/s} ở cách \qty{10}{cm}.

Divergence của dòng chảy này là bao nhiêu? Các mũi tên tỏa ra, nên thoạt nhìn ta đoán là nó dương. Hãy tính thử. Với tia nước ở gốc tọa độ, $\mathbf{v} = (Q/2\pi h)\,(x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}})/r^2$, và $r^2 = x^2 + y^2$. Theo quy tắc đạo hàm của thương, ta được
$$ \frac{\partial}{\partial x}\,\frac{x}{x^2 + y^2} = \frac{(x^2 + y^2) - x \cdot 2x}{(x^2 + y^2)^2} = \frac{y^2 - x^2}{r^4} , \qquad \frac{\partial}{\partial y}\,\frac{y}{x^2 + y^2} = \frac{x^2 - y^2}{r^4} . $$
Hai số hạng triệt tiêu nhau, và $\nabla \cdot \mathbf{v} = 0$ tại mọi điểm trừ chính tia nước, nơi công thức không có giá trị. Ta đã đoán sai: các mũi tên tỏa ra, nhưng chúng cũng ngắn dần. @fig:dvc-point-source b cho thấy lượng vào và lượng ra của một hộp nhỏ nằm giữa hai đường tròn. Bao nhiêu nước vào qua cạnh trong thì bấy nhiêu nước ra qua cạnh ngoài, dọc đường không có nước nào thêm vào. Toàn bộ nguồn của dòng chảy này nằm tại một điểm. Trong một bồn rửa thật, nguồn nằm trong vùng nhỏ nơi tia nước rơi xuống, và divergence ở đó lớn.

::: figure fig:dvc-point-source {fig=f3-06-point-source width=1}
(a) Dòng chảy của một lớp nước mỏng ra xa một tia nước, với tốc độ của @eq:dvc-sheet-source, và hai đường tròn quanh tia nước: cùng một thể tích đi qua mỗi đường tròn mỗi giây. (b) Một hộp nhỏ giữa hai đường tròn, ở xa tia nước. Nước vào qua cạnh trong nhanh hơn, nhưng cạnh ngoài dài hơn, nên lượng vào và lượng ra bằng nhau.
:::

Dòng chảy ở lỗ thoát cũng giống như vậy, nhưng theo chiều ngược lại. Nước chảy về phía lỗ với tốc độ $Q/(2\pi h r)$, trong đó $Q$ bây giờ là thể tích thoát đi mỗi giây. Divergence vẫn bằng không ở mọi nơi trừ tại lỗ. Chuyển động xoáy quanh lỗ thoát không làm thay đổi điều này, vì khi nước chảy theo một đường tròn, lượng vào mỗi hộp bằng lượng ra. Divergence hoàn toàn không cho thấy chuyển động xoáy, và @sec:dvc-turning tìm đạo hàm làm được việc đó.

## Một chất khí bị nén

::: example ex:dvc-pump (Khí trong một cái bơm bị bịt kín)
Một cái bơm xe đạp bị bịt đầu ra (@fig:dvc-pump). Cột không khí trong nó dài $L = \qty{0.30}{m}$, và pít-tông đi vào với tốc độ $u = \qty{0.40}{m/s}$. Lúc này không khí có khối lượng riêng $\rho = \qty{1.20}{kg/m^3}$. Lấy $x$ dọc theo bơm tính từ đầu bịt kín, và giả sử khối lượng riêng luôn như nhau ở mọi chỗ trong bơm khi không khí bị nén. Khi đó vận tốc của không khí tỉ lệ với $x$, từ không tại đầu bịt kín đến $-u$ tại pít-tông. Tìm divergence của vận tốc của không khí, và tốc độ tăng của khối lượng riêng.

*Ước lượng.* Cột khí dài $L$ ngắn đi với tốc độ $u$, tức là một tỉ lệ $u/L$ cỡ 1,3 mỗi giây. Khối lượng riêng phải tăng mỗi giây một lượng cỡ 1,3 lần chính nó.

*Divergence.* Vận tốc là $v_x = -ux/L$, với $v_y = v_z = 0$. Theo @eq:dvc-div,
$$ \nabla \cdot \mathbf{v} = \frac{\partial v_x}{\partial x} = -\frac{u}{L} = -\frac{\qty{0.40}{m/s}}{\qty{0.30}{m}} = \qty{-1.333}{s^{-1}} . $$
Nó âm và như nhau tại mọi điểm: mỗi hộp không khí nhỏ co lại.

*Khối lượng riêng.* Theo @eq:dvc-density-rate,
$$ \frac{\mathrm{d}\rho}{\mathrm{d}t} = -\rho\,(\nabla \cdot \mathbf{v}) = (\qty{1.20}{kg/m^3})(\qty{1.333}{s^{-1}}) = \qty{1.60}{kg/(m^3 s)} . $$
*Kiểm tra.* Khối lượng của không khí là $\rho A L$, với $A$ là tiết diện của bơm, và nó giữ nguyên. Vậy $\rho L$ không đổi, và $\mathrm{d}\rho/\mathrm{d}t = -(\rho/L)\,\mathrm{d}L/\mathrm{d}t = \rho u/L$. Tính cho cả cột khí, ta được cùng kết quả.
:::

::: figure fig:dvc-pump {fig=f3-06-pump width=1}
Một cái bơm xe đạp bị bịt đầu ra. Pít-tông đi vào với tốc độ $u$, và khí chuyển động với tốc độ tăng từ không tại đầu bịt kín đến $u$ tại pít-tông, tỉ lệ với khoảng cách tới đầu bịt kín.
:::

Khối lượng riêng chỉ như nhau ở mọi chỗ khi pít-tông đi chậm hơn âm thanh nhiều; âm thanh đi hết chiều dài bơm trong khoảng một phần nghìn giây. Nếu bạn lấy búa đập vào pít-tông, một sóng không khí bị nén sẽ chạy dọc theo bơm. Khi đó divergence có độ lớn đáng kể gần mặt đầu sóng và bằng không ở phía trước mặt đó.

::: check chk:dvc-sources
1. Tìm divergence của $\mathbf{v} = 2x\,\hat{\mathbf{x}} - y\,\hat{\mathbf{y}} + 3z\,\hat{\mathbf{z}}$. Đó có phải là một dòng nước không có nguồn không?
2. Tìm divergence của $\mathbf{v} = xy\,\hat{\mathbf{x}} + yz\,\hat{\mathbf{y}} + zx\,\hat{\mathbf{z}}$ tại điểm $(1, 2, 3)$.
3. Với tia nước của bồn rửa trong bài, tìm tốc độ của nước ở cách tia nước \qty{20}{cm}, và thể tích đi qua một đường tròn bán kính đó mỗi giây.
4. Chứng tỏ rằng dòng chảy $\mathbf{v} = ky\,\hat{\mathbf{x}}$, với $k$ là một hằng số, không có divergence, dù tốc độ của nó thay đổi từ chỗ này sang chỗ khác.
:::
