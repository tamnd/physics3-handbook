---
title: Hai số không
source: content/F3-mathematical-methods-for-physics-i/06-divergence-curl/05-dvc-identities.md
source_hash: "78dfc258"
translator: agent
reviewed_by: ""
---

Gradient của Chương 5 biến một trường vô hướng thành một trường vectơ. Divergence biến một trường vectơ thành một trường vô hướng, và rôta biến một trường vectơ thành một trường vectơ khác. Hai trong các cách nối tiếp chúng luôn cho số không, dù trường là gì, và một cách thứ ba cho một đạo hàm mới, toán tử Laplace. Mỗi cách trong ba cách đều có một ứng dụng trong vật lí.

## Rôta của một gradient

Cho $f$ là một trường vô hướng có các đạo hàm riêng cấp hai liên tục. Thành phần $z$ của rôta của gradient của nó là, theo @eq:dvc-curl-z,
$$ (\nabla \times \nabla f)_z = \frac{\partial}{\partial x}\,\frac{\partial f}{\partial y} - \frac{\partial}{\partial y}\,\frac{\partial f}{\partial x} . $$
Hai đạo hàm hỗn hợp bằng nhau: với một trường như vậy, thứ tự bạn lấy hai đạo hàm riêng không quan trọng. Đây là định lí về tính đối xứng của các đạo hàm cấp hai, được chứng minh trong math3:N2, Chương 6; nó cần tính liên tục, và sai với một số trường không có tính chất đó. Vậy thành phần $z$ bằng không, và hai thành phần kia bằng không theo cùng cách:
$$ \nabla \times (\nabla f) = \mathbf{0} . $$ {#eq:dvc-curl-grad}
Một gradient không có rôta. Lưu số cho thấy vì sao. Quanh một vòng kín nhỏ, mỗi bước đóng góp $\nabla f \cdot \Delta\mathbf{l}$, theo @eq:grd-df là độ thay đổi của $f$ dọc theo bước. Quanh một vòng kín các độ thay đổi cộng lại bằng không, vì bạn trở về giá trị của $f$ nơi bạn bắt đầu. Một cuộc đi bộ quanh một ngọn đồi theo một đường khép kín leo lên đúng bằng lượng nó đi xuống.

## Một phép thử cho thế năng

Một lực đến từ một thế năng, $\mathbf{F} = -\nabla U$ như trong @eq:grd-force-potential, không có rôta, theo @eq:dvc-curl-grad. Vậy một lực có rôta tại một điểm nào đó không thể đến từ một thế năng, và công nó thực hiện quanh một vòng kín không nhất thiết bằng không. Đây là một phép thử mà bạn có thể làm trên các thành phần của một lực, không cần tìm $U$.

Chiều ngược lại đúng với một điều kiện. Nếu $\nabla \times \mathbf{F} = \mathbf{0}$ tại mọi điểm của một miền trong đó mọi vòng kín có thể co lại về một điểm mà không rời khỏi miền, thì $\mathbf{F} = -\nabla U$ với một $U$ nào đó trong miền đó. Chương 7 chỉ ra điều này bằng tích phân dọc theo đường đi. Điều kiện này quan trọng. Dòng xoáy của @eq:dvc-vortex không có rôta ở ngoài trục của nó, nhưng quanh mọi vòng kín bao quanh trục lưu số của nó là $\Gamma$, không phải không, nên nó không phải là một gradient trong bất kì miền nào đi vòng quanh trục. Miền gồm mọi điểm ngoài trục có một lỗ, là trục, và một vòng kín quanh nó không thể co lại về một điểm mà không cắt qua trục.

::: example ex:dvc-force-test (Hai lực, một phép thử)
Kiểm tra lực nào trong các lực sau có thể đến từ một thế năng, với $a$, $b$ và $k$ là các hằng số: $\mathbf{F} = (2axy + bz)\,\hat{\mathbf{x}} + ax^2\,\hat{\mathbf{y}} + bx\,\hat{\mathbf{z}}$, và $\mathbf{G} = k\,(-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}})$. Với lực có thể, tìm $U$. Với lực kia, tìm công nó thực hiện lên một vật được mang một lần ngược chiều kim đồng hồ quanh một đường tròn bán kính $R = \qty{0.50}{m}$ quanh gốc tọa độ trong mặt phẳng $xy$, với $k = \qty{3.0}{N/m}$.

*Ước lượng.* $\mathbf{G}$ là một chuyển động quay như vật rắn, nên nó có rôta $2k\,\hat{\mathbf{z}}$ và đẩy vật dọc theo đường tròn suốt cả vòng: nó không qua được phép thử. Dọc theo đường tròn nó có độ lớn $kR = \qty{1.5}{N}$ trên một độ dài khoảng \qty{3}{m}, nên công của nó vào cỡ \qty{5}{J}.

*Phép thử.* Theo @eq:dvc-curl, các thành phần của $\nabla \times \mathbf{F}$ là
$$ \frac{\partial (bx)}{\partial y} - \frac{\partial (ax^2)}{\partial z} = 0 , \qquad \frac{\partial (2axy + bz)}{\partial z} - \frac{\partial (bx)}{\partial x} = b - b = 0 , \qquad \frac{\partial (ax^2)}{\partial x} - \frac{\partial (2axy + bz)}{\partial y} = 2ax - 2ax = 0 . $$
Vậy $\nabla \times \mathbf{F} = \mathbf{0}$ ở mọi nơi, và toàn bộ không gian không có lỗ: $\mathbf{F}$ đến từ một thế năng. Với $\mathbf{G}$, $(\nabla \times \mathbf{G})_z = k - (-k) = 2k \ne 0$, và $\mathbf{G}$ thì không.

*Thế năng.* $-\partial U/\partial y = ax^2$ cho $U = -ax^2 y + h(x, z)$. Sau đó $-\partial U/\partial z = bx$ cho $h = -bxz + p(x)$, và $-\partial U/\partial x = 2axy + bz + p'(x)$ phải bằng $F_x$, nên $p$ là một hằng số:
$$ U = -ax^2 y - bxz + \text{const} . $$
*Công.* Trên đường tròn, $\mathbf{G}$ chỉ dọc theo đường đi ngược chiều kim đồng hồ với độ lớn $kR$, nên công là $kR \cdot 2\pi R = 2\pi k R^2 = \qty{4.712}{J}$.

*Kiểm tra.* Công của $\mathbf{G}$ là lưu số của @eq:dvc-circulation, và rôta $2k$ của nó nhân với diện tích $\pi R^2$ của đường tròn cũng là $2\pi kR^2$. Một lực đến từ một thế năng sẽ cho số không quanh mọi đường khép kín.
:::

## Divergence của một rôta

Cho $\mathbf{A}$ là một trường vectơ có các đạo hàm riêng cấp hai liên tục. Divergence của rôta của nó là, theo @eq:dvc-div và @eq:dvc-curl,
$$ \frac{\partial}{\partial x}\left(\frac{\partial A_z}{\partial y} - \frac{\partial A_y}{\partial z}\right) + \frac{\partial}{\partial y}\left(\frac{\partial A_x}{\partial z} - \frac{\partial A_z}{\partial x}\right) + \frac{\partial}{\partial z}\left(\frac{\partial A_y}{\partial x} - \frac{\partial A_x}{\partial y}\right) . $$
Mỗi số hạng trong sáu số hạng có một số hạng đối với cùng hai đạo hàm theo thứ tự ngược lại và dấu ngược lại, và theo tính đối xứng của các đạo hàm cấp hai các cặp triệt tiêu nhau:
$$ \nabla \cdot (\nabla \times \mathbf{A}) = 0 . $$ {#eq:dvc-div-curl}
Một rôta không có nguồn. Đây là số không thứ hai. Trong từ học, trường $\mathbf{B}$ có thể viết thành rôta của một thế vectơ $\mathbf{A}$, điều mà E1 sử dụng, và khi đó @eq:dvc-div-curl cho ngay @eq:dvc-div-b. Nó cũng cho bạn biết một điều về dòng điện. Nếu @eq:dvc-curl-b đúng, thì $\mu_0\,\nabla \cdot \mathbf{J} = \nabla \cdot (\nabla \times \mathbf{B}) = 0$: một dòng điện không đổi không có nguồn, và lượng điện tích chảy ra khỏi mỗi hộp nhỏ bằng lượng chảy vào. Ở nơi điện tích dồn lại, như trên các bản của một tụ điện đang tích điện, dòng điện không phải không đổi, và @eq:dvc-curl-b không đúng như đã viết.

## Toán tử Laplace

Cách nối tiếp thứ ba là divergence của một gradient. Với một trường vô hướng $f$,
$$ \nabla \cdot \nabla f = \nabla^2 f = \frac{\partial^2 f}{\partial x^2} + \frac{\partial^2 f}{\partial y^2} + \frac{\partial^2 f}{\partial z^2} . $$ {#eq:dvc-laplacian}
Đây là toán tử Laplace của $f$, một trường vô hướng. Nói chung nó không bằng không: nó đo mức các mũi tên gradient dồn vào một điểm hay tỏa ra từ điểm đó, như @fig:dvc-hill cho thấy với độ cao của một ngọn đồi. Gần đỉnh, các mũi tên của gradient chỉ vào trong, về phía đỉnh, nên divergence của chúng âm; gần chân đồi, nơi mặt đất cong lên, nó dương.

::: figure fig:dvc-hill {fig=f3-06-hill width=1}
Ngọn đồi tròn của Chương 5. (a) Các đường đồng mức của nó và các mũi tên gradient, chỉ lên dốc. Gần đỉnh các mũi tên dồn vào đỉnh, và gần chân đồi chúng tỏa ra. (b) Toán tử Laplace của độ cao dọc theo một đường đi qua đỉnh: âm bên trong đường tròn $r = w$ và dương bên ngoài.
:::

Toán tử Laplace có một cách đọc thứ hai, mà @fig:dvc-laplacian vẽ ra. Lấy bốn điểm lân cận của một điểm ở khoảng cách $h$ dọc theo $\pm x$ và $\pm y$ trong mặt phẳng. Theo chuỗi của Chương 2, $f(x + h, y) + f(x - h, y) = 2f + h^2\,\partial^2 f/\partial x^2$ sai khác các số hạng bậc $h^4$, và tương tự với $y$. Vậy trung bình của bốn điểm lân cận vượt giá trị tại điểm đó một lượng
$$ \bar f_\text{neighbours} - f \approx \frac{h^2}{4}\,\nabla^2 f . $$ {#eq:dvc-laplacian-mean}
Một toán tử Laplace âm có nghĩa là điểm đó cao hơn trung bình của các điểm lân cận, như một đỉnh đồi; một giá trị dương có nghĩa là nó thấp hơn chúng, như đáy một thung lũng. Một trường có toán tử Laplace bằng không ở mọi nơi trong một miền có mỗi giá trị bằng trung bình của các điểm lân cận, nên nó không thể có cực đại hay cực tiểu bên trong miền.

::: figure fig:dvc-laplacian {fig=f3-06-laplacian width=0.8}
Toán tử Laplace so sánh một giá trị với các điểm lân cận. (a) Một điểm ở đỉnh một ngọn đồi và bốn điểm lân cận ở khoảng cách $h$: các điểm lân cận thấp hơn, và toán tử Laplace âm. (b) Một điểm trên một điểm yên ngựa: hai điểm lân cận cao hơn và hai thấp hơn, và trung bình của chúng bằng giá trị tại điểm đó.
:::

::: example ex:dvc-hill (Toán tử Laplace của một ngọn đồi tròn)
Ngọn đồi tròn của @ex:grd-hill-slopes có độ cao $h = h_0 e^{-r^2/w^2}$, với $h_0 = \qty{120}{m}$, $w = \qty{400}{m}$ và $r^2 = x^2 + y^2$. Tìm toán tử Laplace của nó tại đỉnh và tại điểm P với $x = \qty{200}{m}$ và $y = \qty{300}{m}$, và kiểm tra giá trị tại đỉnh bằng bốn điểm lân cận ở cách \qty{10}{m}.

*Ước lượng.* Gần đỉnh độ cao giảm khoảng $h_0$ trên một khoảng cách cỡ $w$, nên mỗi đạo hàm cấp hai vào cỡ $-2h_0/w^2$, và hai đạo hàm cộng lại được vài phần nghìn trên mét. P nằm bên trong đường tròn $r = w$, nên toán tử Laplace của nó cũng âm, nhưng nhỏ hơn.

*Toán tử Laplace.* Từ Chương 5, $\partial h/\partial x = -(2x/w^2)\,h$. Đạo hàm của nó dọc theo $x$, theo quy tắc đạo hàm của tích, là
$$ \frac{\partial^2 h}{\partial x^2} = -\frac{2}{w^2}\,h + \frac{4x^2}{w^4}\,h , $$
và số hạng theo $y$ giống vậy với $y$ thay cho $x$. Vậy
$$ \nabla^2 h = \frac{4h}{w^2}\left(\frac{r^2}{w^2} - 1\right) . $$
Tại đỉnh, $r = 0$ và $h = h_0$: $\nabla^2 h = -4h_0/w^2 = \qty{-3.000e-3}{m^{-1}}$. Tại P, $r^2/w^2 = 0{,}8125$ và $h = h_0 e^{-0{,}8125} = \qty{53.25}{m}$, nên $\nabla^2 h = \qty{-2.496e-4}{m^{-1}}$.

*Các điểm lân cận.* Ở cách đỉnh \qty{10}{m}, mỗi điểm lân cận có độ cao $h_0 e^{-100/160000} = \qty{119.92502}{m}$. Trung bình thấp hơn đỉnh \qty{0.07498}{m}, và theo @eq:dvc-laplacian-mean giá trị ước lượng là $4(\qty{-0.07498}{m})/(\qty{10}{m})^2 = \qty{-2.999e-3}{m^{-1}}$.

*Kiểm tra.* Toán tử Laplace đổi dấu tại $r = w$, nơi sườn dốc nhất: bên trong, ngọn đồi phồng lên, và bên ngoài, ở chân đồi, mặt đất cong lên để gặp đồng bằng. Đơn vị của một độ cao được lấy đạo hàm hai lần theo một độ dài là $\mathrm{m/m^2} = \mathrm{m^{-1}}$.
:::

Với hấp dẫn, $\mathbf{g} = -\nabla\phi$, trong đó $\phi = U/m$ là thế năng trên một đơn vị khối lượng. Với @eq:dvc-div-g,
$$ \nabla^2 \phi = 4\pi G\rho , $$ {#eq:dvc-poisson}
và trong không gian trống $\nabla^2\phi = 0$, đó là phương trình Laplace. Thế hấp dẫn trong không gian trống không có cực đại và không có cực tiểu, và vì vậy một vật không thể nằm cân bằng bền dưới tác dụng của hấp dẫn khi không có lực nào khác, tại một điểm ở xa mọi khối lượng. Điều tương tự đúng với nhiệt độ của một vật ở trạng thái dừng không có nhiệt sinh ra bên trong: dòng nhiệt $-\lambda\nabla T$ của @eq:grd-fourier không có divergence, nên $\nabla^2 T = 0$, và điểm nóng nhất nằm trên bề mặt. Chương 9 tìm các trường có toán tử Laplace bằng không chỉ phụ thuộc vào khoảng cách tới một điểm hay tới một đường thẳng.

::: check chk:dvc-identities
1. Chứng tỏ rằng lực $\mathbf{F} = (y + z)\,\hat{\mathbf{x}} + (x + z)\,\hat{\mathbf{y}} + (x + y)\,\hat{\mathbf{z}}$ không có rôta, và tìm một thế năng cho nó.
2. Tìm toán tử Laplace của $f = x^2 - y^2$ và của $f = x^2 + y^2$. Hàm nào có thể là nhiệt độ của một tấm phẳng ở trạng thái dừng không có nhiệt sinh ra bên trong?
3. Một trường vectơ có divergence $2x$ ở mọi nơi. Nó có thể là rôta của một trường khác không?
:::
