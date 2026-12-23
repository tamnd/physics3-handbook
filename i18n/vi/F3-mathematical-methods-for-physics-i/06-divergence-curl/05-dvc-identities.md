---
title: Hai số không
source: content/F3-mathematical-methods-for-physics-i/06-divergence-curl/05-dvc-identities.md
source_hash: "829a0d59"
translator: agent
reviewed_by: ""
---

Bạn rời một căn lều trên đồi, đi bộ cả ngày, và chiều tối quay về lều. Dù đi theo đường nào, tổng độ cao bạn đã leo lên bằng tổng độ cao bạn đã đi xuống. Điều đơn giản này về độ cao chính là kết quả đầu tiên của mục này: gradient của một trường không bao giờ có rôta. Nhờ đó bạn có một phép thử nhanh xem một lực có thể có thế năng hay không.

Bạn đã biết ba đạo hàm. Gradient biến một trường vô hướng thành một trường vectơ, divergence biến một trường vectơ thành một trường vô hướng, và rôta biến một trường vectơ thành một trường vectơ khác. Vậy bạn có thể lấy lần lượt đạo hàm này rồi đến đạo hàm kia. Hai cách nối tiếp như vậy luôn cho kết quả bằng không, với mọi trường, và cách thứ ba cho một đạo hàm mới, toán tử Laplace.

## Rôta của một gradient

Cho $f$ là một trường vô hướng có các đạo hàm riêng cấp hai liên tục. Theo @eq:dvc-curl-z, thành phần $z$ của rôta của $\nabla f$ là
$$ (\nabla \times \nabla f)_z = \frac{\partial}{\partial x}\,\frac{\partial f}{\partial y} - \frac{\partial}{\partial y}\,\frac{\partial f}{\partial x} . $$
Hai đạo hàm hỗn hợp bằng nhau: với một trường như vậy, thứ tự bạn lấy hai đạo hàm riêng không quan trọng. Đây là định lí về tính đối xứng của các đạo hàm cấp hai, được chứng minh trong math3:N2, Chương 6. Định lí cần tính liên tục, và không đúng với một số trường thiếu tính chất đó. Vậy thành phần $z$ bằng không, và tương tự với hai thành phần kia:
$$ \nabla \times (\nabla f) = \mathbf{0} . $$ {#eq:dvc-curl-grad}
Một gradient không có rôta. Chuyến đi bộ từ lều rồi về lều cho thấy vì sao. Quanh một vòng kín nhỏ, mỗi bước đóng góp $\nabla f \cdot \Delta\mathbf{l}$ vào lưu số, và theo @eq:grd-df, đó là độ thay đổi của $f$ dọc theo bước. Khi bạn về lại điểm xuất phát, $f$ trở lại giá trị cũ, nên tổng các độ thay đổi bằng không.

## Một phép thử cho thế năng

Khi có thế năng, nhiều bài toán cơ học trở nên ngắn gọn, nên bạn muốn biết một lực cho trước có thế năng hay không. Theo @eq:dvc-curl-grad, một lực có thế năng, $\mathbf{F} = -\nabla U$ như trong @eq:grd-force-potential, thì không có rôta. Vậy một lực có rôta tại một điểm nào đó không thể có thế năng, và công của nó trên một vòng kín không nhất thiết bằng không. Bạn làm được phép thử này với các thành phần của lực mà không cần tìm $U$.

Chiều ngược lại đúng khi miền đang xét thỏa mãn một điều kiện: mọi vòng kín trong miền phải co lại được về một điểm mà không ra khỏi miền. Nếu vậy, và nếu $\nabla \times \mathbf{F} = \mathbf{0}$ tại mọi điểm, thì $\mathbf{F} = -\nabla U$ với một $U$ nào đó trong miền ấy. Chương 7 chỉ ra điều này bằng tích phân đường.

Dòng xoáy của @eq:dvc-vortex cho thấy điều kiện này là cần thiết. Ở ngoài trục, nó không có rôta. Nhưng lưu số của nó quanh mọi vòng kín bao quanh trục là $\Gamma$, khác không, nên nó không phải là một gradient trong bất kì miền nào bao quanh trục. Miền gồm mọi điểm ngoài trục có một lỗ, chính là trục, và một vòng kín quanh trục không thể co lại về một điểm mà không cắt qua trục.

::: example ex:dvc-force-test (Hai lực, một phép thử)
Cho hai lực $\mathbf{F} = (2axy + bz)\,\hat{\mathbf{x}} + ax^2\,\hat{\mathbf{y}} + bx\,\hat{\mathbf{z}}$ và $\mathbf{G} = k\,(-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}})$, với $a$, $b$ và $k$ là các hằng số. Kiểm tra xem lực nào có thể có thế năng. Với lực có thế năng, tìm $U$. Với lực kia, lấy $k = \qty{3.0}{N/m}$ và một đường tròn bán kính $R = \qty{0.50}{m}$ quanh gốc tọa độ trong mặt phẳng $xy$. Tìm công của lực khi vật đi một vòng quanh đường tròn đó, ngược chiều kim đồng hồ.

*Ước lượng.* $\mathbf{G}$ có dạng của một chuyển động quay như vật rắn. Nó có rôta $2k\,\hat{\mathbf{z}}$ và đẩy vật dọc theo đường tròn suốt cả vòng, nên nó không qua được phép thử. Trên đường tròn, nó có độ lớn $kR = \qty{1.5}{N}$, trên quãng đường khoảng \qty{3}{m}, nên công vào cỡ \qty{5}{J}.

*Phép thử.* Theo @eq:dvc-curl, các thành phần của $\nabla \times \mathbf{F}$ là
$$ \frac{\partial (bx)}{\partial y} - \frac{\partial (ax^2)}{\partial z} = 0 , \qquad \frac{\partial (2axy + bz)}{\partial z} - \frac{\partial (bx)}{\partial x} = b - b = 0 , \qquad \frac{\partial (ax^2)}{\partial x} - \frac{\partial (2axy + bz)}{\partial y} = 2ax - 2ax = 0 . $$
Vậy $\nabla \times \mathbf{F} = \mathbf{0}$ ở mọi nơi, và toàn bộ không gian không có lỗ: $\mathbf{F}$ có thế năng. Với $\mathbf{G}$, $(\nabla \times \mathbf{G})_z = k - (-k) = 2k \ne 0$, nên $\mathbf{G}$ không có thế năng.

*Thế năng.* Từ $-\partial U/\partial y = ax^2$ ta được $U = -ax^2 y + h(x, z)$. Sau đó, từ $-\partial U/\partial z = bx$ ta được $h = -bxz + p(x)$, và $-\partial U/\partial x = 2axy + bz + p'(x)$ phải bằng $F_x$, nên $p$ là một hằng số:
$$ U = -ax^2 y - bxz + \text{hằng số} . $$
*Công.* Trên đường tròn, $\mathbf{G}$ luôn hướng dọc theo đường đi, với độ lớn $kR$, nên công là $kR \cdot 2\pi R = 2\pi k R^2 = \qty{4.712}{J}$.

*Kiểm tra.* Công của $\mathbf{G}$ là lưu số của @eq:dvc-circulation, và rôta $2k$ của nó nhân với diện tích $\pi R^2$ của đường tròn cũng là $2\pi kR^2$. Nếu một lực có thế năng, công của nó trên mọi đường khép kín bằng không.
:::

## Divergence của một rôta

Cho $\mathbf{A}$ là một trường vectơ có các đạo hàm riêng cấp hai liên tục. Theo @eq:dvc-div và @eq:dvc-curl, divergence của $\nabla \times \mathbf{A}$ là
$$ \frac{\partial}{\partial x}\left(\frac{\partial A_z}{\partial y} - \frac{\partial A_y}{\partial z}\right) + \frac{\partial}{\partial y}\left(\frac{\partial A_x}{\partial z} - \frac{\partial A_z}{\partial x}\right) + \frac{\partial}{\partial z}\left(\frac{\partial A_y}{\partial x} - \frac{\partial A_x}{\partial y}\right) . $$
Sáu số hạng này chia thành ba cặp. Hai số hạng của mỗi cặp có cùng hai đạo hàm nhưng lấy theo thứ tự ngược nhau, và mang dấu ngược nhau. Theo tính đối xứng của các đạo hàm cấp hai, chúng triệt tiêu nhau:
$$ \nabla \cdot (\nabla \times \mathbf{A}) = 0 . $$ {#eq:dvc-div-curl}
Rôta của một trường không có nguồn. Đây là kết quả bằng không thứ hai, và nó có ích trong từ học. Từ trường $\mathbf{B}$ có thể viết thành rôta của một thế vectơ $\mathbf{A}$, như tập E1 sẽ dùng, và khi đó @eq:dvc-div-b suy ra ngay từ @eq:dvc-div-curl.

Cũng kết quả đó cho bạn biết một điều về dòng điện. Nếu @eq:dvc-curl-b đúng, thì $\mu_0\,\nabla \cdot \mathbf{J} = \nabla \cdot (\nabla \times \mathbf{B}) = 0$. Vậy một dòng điện không đổi không có nguồn, và lượng điện tích chảy ra khỏi mỗi hộp nhỏ bằng lượng chảy vào. Trên các bản của một tụ điện đang được nạp, điện tích dồn lại. Khi đó dòng điện thay đổi theo thời gian, và @eq:dvc-curl-b không còn đúng ở dạng đã viết.

## Toán tử Laplace

Cách nối tiếp thứ ba là divergence của một gradient. Với một trường vô hướng $f$,
$$ \nabla \cdot \nabla f = \nabla^2 f = \frac{\partial^2 f}{\partial x^2} + \frac{\partial^2 f}{\partial y^2} + \frac{\partial^2 f}{\partial z^2} . $$ {#eq:dvc-laplacian}
Đây là toán tử Laplace của $f$, một trường vô hướng. Nói chung nó khác không. Nó cho biết các mũi tên gradient dồn vào một điểm hay tỏa ra từ điểm đó. Trên ngọn đồi của @fig:dvc-hill, các mũi tên ở gần đỉnh đều chỉ vào trong, về phía đỉnh, nên ở đó toán tử Laplace của độ cao âm. Gần chân đồi, nơi mặt đất cong lên, nó dương.

::: figure fig:dvc-hill {fig=f3-06-hill width=1}
Ngọn đồi tròn của Chương 5. (a) Các đường đồng mức và các mũi tên gradient, chỉ lên dốc. Gần đỉnh các mũi tên dồn vào đỉnh, và gần chân đồi chúng tỏa ra. (b) Toán tử Laplace của độ cao dọc theo một đường đi qua đỉnh: âm bên trong đường tròn $r = w$ và dương bên ngoài.
:::

Có một cách thứ hai để hiểu toán tử Laplace: nó so sánh một giá trị với các giá trị xung quanh (@fig:dvc-laplacian). Trong mặt phẳng, lấy bốn điểm lân cận của một điểm, ở khoảng cách $h$ dọc theo $\pm x$ và $\pm y$. Theo chuỗi của Chương 2, $f(x + h, y) + f(x - h, y) = 2f + h^2\,\partial^2 f/\partial x^2$ nếu bỏ qua các số hạng bậc $h^4$, và tương tự với $y$. Vậy trung bình của bốn điểm lân cận lớn hơn giá trị tại điểm đó một lượng
$$ \bar f_\text{lân cận} - f \approx \frac{h^2}{4}\,\nabla^2 f . $$ {#eq:dvc-laplacian-mean}
Nếu toán tử Laplace âm, điểm đó cao hơn trung bình của các điểm lân cận, như ở một đỉnh đồi. Nếu dương, điểm đó thấp hơn trung bình ấy, như ở đáy một thung lũng. Nếu toán tử Laplace bằng không ở mọi nơi trong một miền, mỗi giá trị bằng trung bình của các điểm lân cận. Một trường như vậy không thể có cực đại hay cực tiểu bên trong miền.

::: figure fig:dvc-laplacian {fig=f3-06-laplacian width=0.8}
Toán tử Laplace so sánh một giá trị với các điểm lân cận. (a) Một điểm ở đỉnh một ngọn đồi và bốn điểm lân cận ở khoảng cách $h$: các điểm lân cận thấp hơn, và toán tử Laplace âm. (b) Một điểm yên ngựa: hai điểm lân cận cao hơn và hai điểm thấp hơn, và trung bình của chúng bằng giá trị tại điểm đó.
:::

::: example ex:dvc-hill (Toán tử Laplace của một ngọn đồi tròn)
Ngọn đồi tròn của @ex:grd-hill-slopes có độ cao $h = h_0 e^{-r^2/w^2}$, với $h_0 = \qty{120}{m}$, $w = \qty{400}{m}$ và $r^2 = x^2 + y^2$. Tìm toán tử Laplace của nó tại đỉnh và tại điểm P với $x = \qty{200}{m}$ và $y = \qty{300}{m}$, và kiểm tra giá trị tại đỉnh bằng bốn điểm lân cận ở cách \qty{10}{m}.

*Ước lượng.* Từ đỉnh ra, độ cao giảm khoảng $h_0$ trên một khoảng cách cỡ $w$, nên mỗi đạo hàm cấp hai vào cỡ $-2h_0/w^2$, và tổng của hai đạo hàm là vài phần nghìn trên mét. P nằm bên trong đường tròn $r = w$, nên toán tử Laplace ở đó cũng âm, nhưng có độ lớn nhỏ hơn.

*Toán tử Laplace.* Từ Chương 5, $\partial h/\partial x = -(2x/w^2)\,h$. Đạo hàm của nó dọc theo $x$, theo quy tắc đạo hàm của tích, là
$$ \frac{\partial^2 h}{\partial x^2} = -\frac{2}{w^2}\,h + \frac{4x^2}{w^4}\,h , $$
và số hạng theo $y$ giống vậy với $y$ thay cho $x$. Vậy
$$ \nabla^2 h = \frac{4h}{w^2}\left(\frac{r^2}{w^2} - 1\right) . $$
Tại đỉnh, $r = 0$ và $h = h_0$: $\nabla^2 h = -4h_0/w^2 = \qty{-3.000e-3}{m^{-1}}$. Tại P, $r^2/w^2 = 0{,}8125$ và $h = h_0 e^{-0{,}8125} = \qty{53.25}{m}$, nên $\nabla^2 h = \qty{-2.496e-4}{m^{-1}}$.

*Các điểm lân cận.* Ở cách đỉnh \qty{10}{m}, mỗi điểm lân cận có độ cao $h_0 e^{-100/160000} = \qty{119.92502}{m}$. Trung bình thấp hơn đỉnh \qty{0.07498}{m}, và theo @eq:dvc-laplacian-mean giá trị ước lượng là $4(\qty{-0.07498}{m})/(\qty{10}{m})^2 = \qty{-2.999e-3}{m^{-1}}$.

*Kiểm tra.* Toán tử Laplace âm ở gần đỉnh, nơi ngọn đồi phồng lên. Nó đổi dấu tại $r = w$ và dương ở chân đồi, nơi mặt đất cong lên để nối vào đồng bằng. Đơn vị của một độ cao được lấy đạo hàm hai lần theo một độ dài là $\mathrm{m/m^2} = \mathrm{m^{-1}}$.
:::

Toán tử Laplace nối một thế với các nguồn của nó. Với trường hấp dẫn, $\mathbf{g} = -\nabla\phi$, trong đó $\phi = U/m$ là thế năng trên một đơn vị khối lượng. Kết hợp với @eq:dvc-div-g, ta được
$$ \nabla^2 \phi = 4\pi G\rho , $$ {#eq:dvc-poisson}
và trong không gian trống $\nabla^2\phi = 0$, đó là phương trình Laplace. Vậy trong không gian trống, thế hấp dẫn không có cực đại cũng không có cực tiểu. Do đó một vật chỉ chịu lực hấp dẫn không bao giờ cân bằng bền được tại một điểm không có khối lượng.

Nhiệt độ của một vật là ví dụ thứ hai. Ở trạng thái dừng, khi không có nhiệt sinh ra bên trong vật, dòng nhiệt $-\lambda\nabla T$ của @eq:grd-fourier không có divergence. Vậy $\nabla^2 T = 0$, và điểm nóng nhất nằm trên bề mặt. Chương 9 tìm các trường có toán tử Laplace bằng không và chỉ phụ thuộc vào khoảng cách tới một điểm hay tới một đường thẳng.

::: check chk:dvc-identities
1. Chứng tỏ rằng lực $\mathbf{F} = (y + z)\,\hat{\mathbf{x}} + (x + z)\,\hat{\mathbf{y}} + (x + y)\,\hat{\mathbf{z}}$ không có rôta, và tìm một thế năng cho nó.
2. Tìm toán tử Laplace của $f = x^2 - y^2$ và của $f = x^2 + y^2$. Hàm nào có thể là nhiệt độ của một tấm phẳng ở trạng thái dừng không có nhiệt sinh ra bên trong?
3. Một trường vectơ có divergence $2x$ ở mọi nơi. Nó có thể là rôta của một trường khác không?
:::
