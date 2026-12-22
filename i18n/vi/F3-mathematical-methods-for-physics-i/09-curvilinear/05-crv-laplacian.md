---
title: Toán tử Laplace
source: content/F3-mathematical-methods-for-physics-i/09-curvilinear/05-crv-laplacian.md
source_hash: "f3e9f7ea"
translator: agent
reviewed_by: ""
---

Toán tử Laplace là divergence của gradient (@eq:dvc-laplacian). Đặt các phần của @eq:crv-gradient vào @eq:crv-div-general: phần $F_1 = (1/h_1)\,\partial f/\partial u_1$ được nhân với $h_2h_3$, và cứ thế vòng qua ba tọa độ:
$$ \nabla^2 f = \frac{1}{h_1h_2h_3}\left[\frac{\partial}{\partial u_1}\left(\frac{h_2h_3}{h_1}\frac{\partial f}{\partial u_1}\right) + \frac{\partial}{\partial u_2}\left(\frac{h_3h_1}{h_2}\frac{\partial f}{\partial u_2}\right) + \frac{\partial}{\partial u_3}\left(\frac{h_1h_2}{h_3}\frac{\partial f}{\partial u_3}\right)\right] . $$ {#eq:crv-laplacian-general}
Trong tọa độ cầu công thức này là
$$ \nabla^2 f = \frac{1}{r^2}\frac{\partial}{\partial r}\left(r^2\frac{\partial f}{\partial r}\right) + \frac{1}{r^2\sin\theta}\frac{\partial}{\partial\theta}\left(\sin\theta\,\frac{\partial f}{\partial\theta}\right) + \frac{1}{r^2\sin^2\theta}\frac{\partial^2 f}{\partial\varphi^2} , $$ {#eq:crv-laplacian-sph}
và trong tọa độ trụ
$$ \nabla^2 f = \frac{1}{s}\frac{\partial}{\partial s}\left(s\frac{\partial f}{\partial s}\right) + \frac{1}{s^2}\frac{\partial^2 f}{\partial\varphi^2} + \frac{\partial^2 f}{\partial z^2} . $$ {#eq:crv-laplacian-cyl}
Toán tử Laplace trong các tọa độ tròn không phải là tổng các đạo hàm cấp hai: số hạng đầu của mỗi công thức giữ thừa số $r^2$ hay $s$ bên trong đạo hàm, đến từ các mặt của hộp lớn dần.

## Những hàm có toán tử Laplace bằng không

Một trường có $\nabla^2 f = 0$ là trường *điều hòa*. Thế hấp dẫn trong không gian trống và điện thế ở nơi không có điện tích là điều hòa, theo @eq:dvc-poisson, và một nhiệt độ dừng trong một vật không có nguồn nhiệt cũng vậy. Với một trường chỉ phụ thuộc vào $r$, @eq:crv-laplacian-sph giữ số hạng đầu, và $\nabla^2 f = 0$ nói rằng $r^2\,\mathrm{d}f/\mathrm{d}r$ là một hằng số, $-B$. Trong tọa độ trụ, với một trường chỉ phụ thuộc vào $s$, nó nói rằng $s\,\mathrm{d}f/\mathrm{d}s$ là một hằng số $B$. Lấy tích phân thêm một lần cho
$$ f(r) = A + \frac{B}{r} , \qquad f(s) = A + B\ln s , $$ {#eq:crv-radial-harmonic}
các trường điều hòa duy nhất của hai loại này (@fig:crv-harmonic). Trường thứ nhất là thế của một chất điểm hay một điện tích điểm. Trường thứ hai là thế của một dây thẳng dài mang điện tích: trường của nó, $-\mathrm{d}f/\mathrm{d}s = -B/s$, giảm như $1/s$, đúng như trường của một đường điện tích phải thế.

::: figure fig:crv-harmonic {fig=f3-09-harmonic width=1}
(a) Các mũi tên của $\nabla(1/r)$ trên hai mặt cầu quanh tâm, trong một mặt phẳng qua tâm. Trên mặt cầu có bán kính gấp đôi, các mũi tên ngắn hơn bốn lần và diện tích lớn hơn bốn lần, nên thông lượng qua hai mặt cầu như nhau, $-4\pi$, và lớp vỏ giữa chúng không chứa nguồn. (b) Hai trường điều hòa xuyên tâm của @eq:crv-radial-harmonic có giá trị 0 tại khoảng cách 1, $1/r - 1$ và $-\ln s$, theo khoảng cách.
:::

::: example ex:crv-inverse-r (Toán tử Laplace của 1/r)
Chứng tỏ rằng $\nabla^2(1/r) = 0$ tại mọi điểm trừ gốc, trước hết bằng @eq:crv-laplacian-sph rồi bằng @eq:dvc-laplacian. Sau đó tìm thông lượng của $\nabla(1/r)$ ra khỏi một mặt cầu bán kính $R$ quanh gốc.

*Ước lượng.* Hàm $1/r$ có dạng $A + B/r$ của @eq:crv-radial-harmonic, nên câu trả lời với $r \ne 0$ phải bằng không.

*Tọa độ cầu.* $\mathrm{d}(1/r)/\mathrm{d}r = -1/r^2$, nên $r^2\,\mathrm{d}(1/r)/\mathrm{d}r = -1$, có đạo hàm bằng không.

*Tọa độ Descartes.* Từ @eq:grd-gravity-force, $\partial(1/r)/\partial x = -x/r^3$. Lấy đạo hàm cấp hai bằng quy tắc tích, với $\partial r/\partial x = x/r$, cho $\partial^2(1/r)/\partial x^2 = -1/r^3 + 3x^2/r^5 = (3x^2 - r^2)/r^5$. Điều tương tự đúng với $y$ và $z$, và tổng là $(3x^2 + 3y^2 + 3z^2 - 3r^2)/r^5 = 0$.

*Thông lượng.* Trên mặt cầu, $\nabla(1/r) = -\hat{\mathbf{r}}/R^2$ theo @eq:crv-gradient-radial, và thông lượng đi ra của nó là $(-1/R^2)(4\pi R^2) = -4\pi$ theo @eq:lsi-sphere-area, như nhau với mọi $R$.

*Kiểm tra.* Thông lượng của một trường ra khỏi một hộp nhỏ bằng divergence của nó nhân với thể tích, và divergence của $\nabla(1/r)$ là $\nabla^2(1/r)$. Nếu nó bằng không ở mọi nơi, thông lượng ra khỏi mỗi mặt cầu sẽ bằng không. Nó bằng $-4\pi$, nên toàn bộ nguồn nằm ở gốc, nơi $1/r$ không có đạo hàm. Chương 8 biến cách đếm các hộp này thành định lí divergence. Một nguồn có kích thước bằng không tại một điểm là hàm delta, mà F4, Phương pháp toán cho vật lí II, phát triển cùng các hàm Green của nó.
:::

::: example ex:crv-shell-temperature (Một lớp vỏ cách nhiệt)
Một quả cầu nước nóng bán kính $a = \qty{10.0}{cm}$ nằm trong một lớp vỏ xốp dày tới $b = \qty{15.0}{cm}$, với hệ số dẫn nhiệt $\lambda = \qty{0.040}{W/(m K)}$. Mặt trong của lớp xốp ở \qty{90}{°C} và mặt ngoài ở \qty{20}{°C}, và nhiệt truyền dừng. Tìm nhiệt độ ở giữa lớp xốp, tại $r = \qty{12.5}{cm}$, và nhiệt lượng truyền ra (@fig:crv-shell).

*Ước lượng.* Một bức tường cùng độ dày sẽ có nhiệt độ ở giữa bằng trung bình của hai nhiệt độ, \qty{55}{°C}. Trong lớp vỏ các lớp trong có diện tích nhỏ hơn, nên dòng nhiệt trên một mét vuông lớn hơn ở đó và nhiệt độ giảm nhanh hơn: điểm giữa lạnh hơn \qty{55}{°C}.

*Nhiệt độ.* Lớp xốp không có nguồn nhiệt, nên $T$ điều hòa, và $T = A + B/r$ theo @eq:crv-radial-harmonic. Hai mặt cho $B(1/a - 1/b) = \qty{70}{K}$, nên $B = \qty{21.0}{K m}$ và $A = \qty{20}{°C} - B/b = \qty{-120}{°C}$. Ở giữa, $T = -120 + 21{,}0/0{,}125 = \qty{48.0}{°C}$.

*Nhiệt lượng.* Dòng nhiệt trên một đơn vị diện tích là $-\lambda\nabla T = (\lambda B/r^2)\,\hat{\mathbf{r}}$, theo @eq:crv-gradient-radial. Qua một mặt cầu bán kính $r$ nó cho $4\pi r^2 \times \lambda B/r^2 = 4\pi\lambda B = \qty{10.6}{W}$.

*Kiểm tra.* Nhiệt lượng truyền ra không phụ thuộc vào $r$: cái gì đi vào mỗi lớp xốp thì đi ra khỏi nó, như phải thế khi lớp xốp không có nguồn. Hằng số $A$ thấp hơn nhiệt độ ngoài, và nó không phải là nhiệt độ ở bất kì đâu trong lớp xốp; chỉ $A + B/r$ giữa $a$ và $b$ mới là nhiệt độ.
:::

::: figure fig:crv-shell {fig=f3-09-shell width=0.8}
Nhiệt độ trong lớp vỏ của @ex:crv-shell-temperature theo bán kính, từ \qty{90}{°C} ở $a$ tới \qty{20}{°C} ở $b$. Đường thẳng là phân bố của một bức tường phẳng cùng độ dày; đường cong $A + B/r$ giảm nhanh hơn ở phía trong.
:::

Các trường của mục này phụ thuộc vào một tọa độ. Những trường còn phụ thuộc vào các góc, như thế của một nam châm, $\cos\theta/r^2$, cũng điều hòa (@exr:crv-dipole-harmonic). Phương pháp chung cho các trường như vậy, phép tách biến với các hàm đặc biệt của các góc, thuộc về F4.

::: check chk:crv-laplacian
1. Tìm $\nabla^2 r^2$ từ @eq:crv-laplacian-sph, và so nó với $\nabla^2(x^2 + y^2 + z^2)$.
2. $f = s^2$ có điều hòa không? $f = \ln s$ có điều hòa trên trục $z$ không?
3. Nhiệt độ giữa hai ống đồng trục dài là dừng. Nó có dạng nào của @eq:crv-radial-harmonic?
4. Vì sao $1/r$ có thể có toán tử Laplace bằng không ở ngoài gốc mà vẫn có thông lượng $-4\pi$ ra khỏi mọi mặt cầu quanh gốc?
:::
