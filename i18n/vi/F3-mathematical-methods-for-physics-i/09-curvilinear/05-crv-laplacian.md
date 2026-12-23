---
title: Toán tử Laplace
source: content/F3-mathematical-methods-for-physics-i/09-curvilinear/05-crv-laplacian.md
source_hash: "7ecb4c7d"
translator: agent
reviewed_by: ""
---

Một bình nước nóng hình cầu được bọc một lớp xốp để giữ nhiệt. Ở giữa lớp xốp nóng bao nhiêu, và bao nhiêu nhiệt lọt ra ngoài? Chương 6 đã cho ta điểm xuất phát: khi nhiệt truyền dừng và không có nguồn, toán tử Laplace của nhiệt độ bằng không. Với một quả cầu nước, ta cần viết toán tử này theo $r$ chứ không theo $x$, $y$ và $z$. Việc này khá nhanh, vì toán tử Laplace là divergence của gradient (@eq:dvc-laplacian). Đặt các phần của @eq:crv-gradient vào @eq:crv-div-general. Phần $F_1 = (1/h_1)\,\partial f/\partial u_1$ được nhân với $h_2h_3$, và hai phần kia cũng vậy:
$$ \nabla^2 f = \frac{1}{h_1h_2h_3}\left[\frac{\partial}{\partial u_1}\left(\frac{h_2h_3}{h_1}\frac{\partial f}{\partial u_1}\right) + \frac{\partial}{\partial u_2}\left(\frac{h_3h_1}{h_2}\frac{\partial f}{\partial u_2}\right) + \frac{\partial}{\partial u_3}\left(\frac{h_1h_2}{h_3}\frac{\partial f}{\partial u_3}\right)\right] . $$ {#eq:crv-laplacian-general}
Trong tọa độ cầu công thức này là
$$ \nabla^2 f = \frac{1}{r^2}\frac{\partial}{\partial r}\left(r^2\frac{\partial f}{\partial r}\right) + \frac{1}{r^2\sin\theta}\frac{\partial}{\partial\theta}\left(\sin\theta\,\frac{\partial f}{\partial\theta}\right) + \frac{1}{r^2\sin^2\theta}\frac{\partial^2 f}{\partial\varphi^2} , $$ {#eq:crv-laplacian-sph}
và trong tọa độ trụ
$$ \nabla^2 f = \frac{1}{s}\frac{\partial}{\partial s}\left(s\frac{\partial f}{\partial s}\right) + \frac{1}{s^2}\frac{\partial^2 f}{\partial\varphi^2} + \frac{\partial^2 f}{\partial z^2} . $$ {#eq:crv-laplacian-cyl}
Vậy trong các tọa độ tròn, toán tử Laplace không chỉ là tổng các đạo hàm cấp hai. Số hạng đầu có thừa số $r^2$ hay $s$ nằm bên trong đạo hàm, vì các mặt của hộp lớn dần khi đi ra xa.

## Những hàm có toán tử Laplace bằng không

Một trường có $\nabla^2 f = 0$ là trường *điều hòa*. Bạn gặp những trường như vậy ở mọi nơi không có nguồn: thế hấp dẫn trong khoảng không, điện thế ở chỗ không có điện tích (@eq:dvc-poisson), nhiệt độ dừng trong một vật không tự sinh nhiệt. Giả sử trường chỉ phụ thuộc vào $r$. Khi đó @eq:crv-laplacian-sph chỉ còn số hạng đầu, và $\nabla^2 f = 0$ nói rằng $r^2\,\mathrm{d}f/\mathrm{d}r$ là một hằng số, $-B$. Với một trường chỉ phụ thuộc vào $s$, @eq:crv-laplacian-cyl nói rằng $s\,\mathrm{d}f/\mathrm{d}s$ là một hằng số $B$. Lấy tích phân thêm một lần, ta được
$$ f(r) = A + \frac{B}{r} , \qquad f(s) = A + B\ln s , $$ {#eq:crv-radial-harmonic}
các trường điều hòa duy nhất của hai loại này (@fig:crv-harmonic). Trường thứ nhất là thế của một chất điểm hay một điện tích điểm. Trường thứ hai là thế của một dây thẳng dài tích điện. Điện trường tương ứng, $-\mathrm{d}f/\mathrm{d}s = -B/s$, giảm như $1/s$, đúng như trường của một dây tích điện.

::: figure fig:crv-harmonic {fig=f3-09-harmonic width=1}
(a) Các mũi tên của $\nabla(1/r)$ trên hai mặt cầu quanh tâm, trong một mặt phẳng qua tâm. Trên mặt cầu có bán kính gấp đôi, các mũi tên ngắn hơn bốn lần còn diện tích lớn hơn bốn lần. Vì thế thông lượng qua hai mặt cầu như nhau, $-4\pi$, và lớp vỏ giữa chúng không chứa nguồn. (b) Hai trường điều hòa xuyên tâm của @eq:crv-radial-harmonic có giá trị 0 tại khoảng cách 1, $1/r - 1$ và $-\ln s$, theo khoảng cách.
:::

::: example ex:crv-inverse-r (Toán tử Laplace của 1/r)
Chứng tỏ rằng $\nabla^2(1/r) = 0$ tại mọi điểm trừ gốc, trước hết bằng @eq:crv-laplacian-sph rồi bằng @eq:dvc-laplacian. Sau đó tìm thông lượng của $\nabla(1/r)$ ra khỏi một mặt cầu bán kính $R$ quanh gốc.

*Ước lượng.* Hàm $1/r$ có dạng $A + B/r$ của @eq:crv-radial-harmonic, nên câu trả lời với $r \ne 0$ phải bằng không.

*Tọa độ cầu.* $\mathrm{d}(1/r)/\mathrm{d}r = -1/r^2$, nên $r^2\,\mathrm{d}(1/r)/\mathrm{d}r = -1$, một hằng số, và đạo hàm của hằng số bằng không.

*Tọa độ Descartes.* Từ @eq:grd-gravity-force, $\partial(1/r)/\partial x = -x/r^3$. Lấy đạo hàm cấp hai bằng quy tắc tích, với $\partial r/\partial x = x/r$, ta được $\partial^2(1/r)/\partial x^2 = -1/r^3 + 3x^2/r^5 = (3x^2 - r^2)/r^5$. Các đạo hàm theo $y$ và $z$ có cùng dạng, và tổng là $(3x^2 + 3y^2 + 3z^2 - 3r^2)/r^5 = 0$.

*Thông lượng.* Trên mặt cầu, $\nabla(1/r) = -\hat{\mathbf{r}}/R^2$ theo @eq:crv-gradient-radial, và thông lượng đi ra của nó là $(-1/R^2)(4\pi R^2) = -4\pi$ theo @eq:lsi-sphere-area, như nhau với mọi $R$.

*Kiểm tra.* Thông lượng của một trường ra khỏi một hộp nhỏ bằng divergence của nó nhân với thể tích, và divergence của $\nabla(1/r)$ là $\nabla^2(1/r)$. Nếu divergence này bằng không ở mọi nơi thì theo định lí divergence của Chương 8, chẳng mặt cầu nào có thông lượng đi ra. Nhưng thông lượng lại là $-4\pi$, nên toàn bộ nguồn nằm ở gốc, nơi $1/r$ không có đạo hàm. Một nguồn thu lại trong một điểm được mô tả bằng hàm delta. Bạn sẽ gặp hàm này trong F4, Phương pháp toán cho vật lí II, cùng với các hàm Green.
:::

::: example ex:crv-shell-temperature (Một lớp vỏ cách nhiệt)
Một quả cầu nước nóng bán kính $a = \qty{10.0}{cm}$ nằm trong một lớp vỏ xốp dày tới $b = \qty{15.0}{cm}$, với hệ số dẫn nhiệt $\lambda = \qty{0.040}{W/(m K)}$. Mặt trong của lớp xốp ở \qty{90}{°C}, mặt ngoài ở \qty{20}{°C}, và nhiệt truyền dừng (@fig:crv-shell). Tìm nhiệt độ ở giữa lớp xốp, tại $r = \qty{12.5}{cm}$, và nhiệt lượng truyền ra ngoài trong mỗi giây.

*Ước lượng.* Ở giữa một bức tường phẳng cùng độ dày, nhiệt độ bằng trung bình của hai mặt, \qty{55}{°C}. Trong lớp vỏ, các lớp phía trong có diện tích nhỏ hơn, nên mỗi mét vuông ở đó phải cho nhiều nhiệt đi qua hơn, và nhiệt độ giảm nhanh hơn. Vì thế điểm giữa của lớp vỏ phải nguội hơn \qty{55}{°C}.

*Nhiệt độ.* Lớp xốp không có nguồn nhiệt, nên $T$ điều hòa, và $T = A + B/r$ theo @eq:crv-radial-harmonic. Áp dụng cho hai mặt, ta được $B(1/a - 1/b) = \qty{70}{K}$, nên $B = \qty{21.0}{K m}$ và $A = \qty{20}{°C} - B/b = \qty{-120}{°C}$. Ở giữa, $T = -120 + 21{,}0/0{,}125 = \qty{48.0}{°C}$.

*Nhiệt lượng.* Dòng nhiệt trên một đơn vị diện tích là $-\lambda\nabla T = (\lambda B/r^2)\,\hat{\mathbf{r}}$, theo @eq:crv-gradient-radial. Qua cả mặt cầu bán kính $r$, trong mỗi giây có $4\pi r^2 \times \lambda B/r^2 = 4\pi\lambda B = \qty{10.6}{W}$.

*Kiểm tra.* Nhiệt lượng truyền ra không phụ thuộc vào $r$. Bao nhiêu nhiệt đi vào một lớp xốp thì bấy nhiêu đi ra, đúng như phải có khi trong xốp không có nguồn. Hằng số $A$ không phải là nhiệt độ ở chỗ nào trong lớp xốp: chỉ $A + B/r$ với $r$ từ $a$ đến $b$ mới là nhiệt độ.
:::

::: figure fig:crv-shell {fig=f3-09-shell width=0.8}
Nhiệt độ trong lớp vỏ của @ex:crv-shell-temperature theo bán kính, từ \qty{90}{°C} ở $a$ tới \qty{20}{°C} ở $b$. Đường thẳng là nhiệt độ trong một bức tường phẳng cùng độ dày. Đường cong $A + B/r$ giảm nhanh hơn ở phía trong.
:::

Đến đây, các trường điều hòa của ta chỉ phụ thuộc vào một tọa độ. Thế của một nam châm, $\cos\theta/r^2$, còn phụ thuộc vào một góc, và nó cũng điều hòa (@exr:crv-dipole-harmonic). Phương pháp chung cho những trường như vậy là phép tách biến, với các hàm đặc biệt của góc. F4 sẽ trình bày phương pháp này.

::: check chk:crv-laplacian
1. Tìm $\nabla^2 r^2$ từ @eq:crv-laplacian-sph, và so nó với $\nabla^2(x^2 + y^2 + z^2)$.
2. $f = s^2$ có điều hòa không? $f = \ln s$ có điều hòa trên trục $z$ không?
3. Nhiệt độ giữa hai ống đồng trục dài là dừng. Nó có dạng nào của @eq:crv-radial-harmonic?
4. Toán tử Laplace của $1/r$ bằng không ở ngoài gốc. Vì sao vẫn có thông lượng $-4\pi$ ra khỏi mọi mặt cầu quanh gốc?
:::
