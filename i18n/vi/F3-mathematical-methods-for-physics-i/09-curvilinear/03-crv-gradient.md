---
title: Gradient
source: content/F3-mathematical-methods-for-physics-i/09-curvilinear/03-crv-gradient.md
source_hash: "47821945"
translator: agent
reviewed_by: ""
---

Đi một vòng tròn quanh đống lửa trại, mặt bạn lúc nào cũng ấm như nhau. Bước một bước về phía lửa, bạn thấy khác ngay. Độ ấm chỉ phụ thuộc vào khoảng cách tới đống lửa, nên gradient phải chỉ thẳng vào lửa. Nếu dùng $x$ và $y$, bạn phải lấy đạo hàm của một căn bậc hai tới hai lần mới thấy điều đó. Trong tọa độ cực, một đạo hàm là đủ. Ta đổi được tọa độ như vậy là vì định nghĩa gradient ở Chương 5 không hề nhắc tới $x$, $y$ và $z$. Gradient là vectơ mà khi nhân vô hướng với một bước nhỏ, ta được độ thay đổi của trường trên bước đó (@eq:grd-df). Bước thì ta đã biết từ @eq:crv-step, nên ta tìm được gradient trong mọi hệ.

## Gradient từ bước

Xét một trường vô hướng $f(u_1, u_2, u_3)$. Trên một bước nhỏ, mỗi tọa độ góp vào một phần thay đổi:
$$ \mathrm{d}f = \frac{\partial f}{\partial u_1}\,\mathrm{d}u_1 + \frac{\partial f}{\partial u_2}\,\mathrm{d}u_2 + \frac{\partial f}{\partial u_3}\,\mathrm{d}u_3 . $$
Viết gradient là $\nabla f = G_1\hat{\mathbf{e}}_1 + G_2\hat{\mathbf{e}}_2 + G_3\hat{\mathbf{e}}_3$ với ba phần còn phải tìm. Các vectơ đơn vị vuông góc với nhau, nên tích vô hướng với bước của @eq:crv-step là $G_1h_1\,\mathrm{d}u_1 + G_2h_2\,\mathrm{d}u_2 + G_3h_3\,\mathrm{d}u_3$. Tích này phải bằng $\mathrm{d}f$ với mọi bước, nên các số hạng bằng nhau từng cái một, và $G_i = (1/h_i)\,\partial f/\partial u_i$:
$$ \nabla f = \frac{1}{h_1}\frac{\partial f}{\partial u_1}\,\hat{\mathbf{e}}_1 + \frac{1}{h_2}\frac{\partial f}{\partial u_2}\,\hat{\mathbf{e}}_2 + \frac{1}{h_3}\frac{\partial f}{\partial u_3}\,\hat{\mathbf{e}}_3 . $$ {#eq:crv-gradient}
Hãy hiểu mỗi phần là độ thay đổi của $f$ trên một mét: độ thay đổi ứng với một đơn vị tọa độ, chia cho số mét ứng với đơn vị đó. Với các hệ số tỉ lệ trong bảng của @sec:crv-scale-factors,
$$ \nabla f = \frac{\partial f}{\partial s}\,\hat{\mathbf{s}} + \frac{1}{s}\frac{\partial f}{\partial\varphi}\,\hat{\boldsymbol{\varphi}} + \frac{\partial f}{\partial z}\,\hat{\mathbf{z}} $$ {#eq:crv-gradient-cyl}
trong tọa độ trụ, và
$$ \nabla f = \frac{\partial f}{\partial r}\,\hat{\mathbf{r}} + \frac{1}{r}\frac{\partial f}{\partial\theta}\,\hat{\boldsymbol{\theta}} + \frac{1}{r\sin\theta}\frac{\partial f}{\partial\varphi}\,\hat{\boldsymbol{\varphi}} $$ {#eq:crv-gradient-sph}
trong tọa độ cầu. Hãy để ý thừa số $1/s$. Ở xa trục, đi vòng một radian là cả một quãng đường dài, nên cùng một độ thay đổi trên một radian chỉ là một độ thay đổi nhỏ trên một mét.

## Một thế chỉ phụ thuộc vào khoảng cách

Khi $f$ chỉ phụ thuộc vào $r$, hai trong ba đạo hàm của @eq:crv-gradient-sph bằng không, và
$$ \nabla f(r) = \frac{\mathrm{d}f}{\mathrm{d}r}\,\hat{\mathbf{r}} . $$ {#eq:crv-gradient-radial}
Gradient chỉ thẳng ra ngoài ở nơi $f$ tăng theo $r$, và thẳng vào trong ở nơi $f$ giảm, như ở đống lửa trại. Độ dài của nó là $|\mathrm{d}f/\mathrm{d}r|$ (@fig:crv-radial-gradient). Với thế năng hấp dẫn, $U = -GMm/r$ của @eq:grd-gravity-potential, đạo hàm là $\mathrm{d}U/\mathrm{d}r = GMm/r^2$, và lực là
$$ \mathbf{F} = -\nabla U = -\frac{GMm}{r^2}\,\hat{\mathbf{r}} , $$
Đây là kết quả của @eq:grd-gravity-force. Ở đó bạn phải lấy đạo hàm của một căn bậc hai tới ba lần, còn ở đây chỉ mất một dòng. Cũng dòng ấy cho ta trường của một điện tích điểm từ điện thế $q/(4\pi\varepsilon_0 r)$.

::: figure fig:crv-radial-gradient {fig=f3-09-radial-gradient width=0.8}
Thế năng $U = -k/r$ trong một mặt phẳng qua tâm. Các đường tròn là những mức của $U$ có giá trị cách đều nhau, và càng gần tâm chúng càng sát nhau. Các mũi tên chỉ lực $-\nabla U$ tại các điểm trên một tia: chúng hướng về tâm, và độ dài giảm như $1/r^2$.
:::

## Trường của một nam châm nhỏ

Bây giờ đến trường đã làm kim từ khuynh nghiêng đi. Bên ngoài một nam châm nhỏ, nơi không có dòng điện, từ trường suy ra được từ một thế, $\mathbf{B} = -\mu_0\nabla\psi$. Với một nam châm có mômen $m$ dọc theo $z$ ở gốc, thế là
$$ \psi = \frac{m\cos\theta}{4\pi r^2} . $$ {#eq:crv-dipole-potential}
Trong tọa độ Descartes, thế này là $mz/(4\pi r^3)$, và từ ba đạo hàm riêng ta được công thức dài của @eq:dvc-dipole. Trong tọa độ cầu, hai đạo hàm ngắn là đủ.

::: example ex:crv-dipole (Trường của một nam châm nhỏ trong tọa độ cầu)
Một nam châm nhỏ có mômen $m = \qty{1.0}{A.m^2}$, cỡ mômen của một khối lập phương neodymi cạnh \qty{1}{cm}, hướng theo $+z$ (@fig:crv-dipole-parts). Tìm $B_r$, $B_\theta$ và độ lớn của trường tại $r = \qty{10}{cm}$ và $\theta = 60^\circ$, với $\mu_0 = \const{mu_0}$.

*Ước lượng.* Độ lớn tiêu biểu của trường là $\mu_0 m/(4\pi r^3) = (\qty{1e-7}{T m/A})(\qty{1}{A.m^2})/(\qty{1e-3}{m^3}) = \qty{1e-4}{T}$, nên mỗi phần cỡ \qty{100}{\mu T}, gấp đôi từ trường Trái Đất.

*Các đạo hàm.* Theo @eq:crv-gradient-sph, với $\psi$ của @eq:crv-dipole-potential,
$$ B_r = -\mu_0\frac{\partial\psi}{\partial r} = \frac{\mu_0 m}{4\pi}\,\frac{2\cos\theta}{r^3} , \qquad B_\theta = -\frac{\mu_0}{r}\frac{\partial\psi}{\partial\theta} = \frac{\mu_0 m}{4\pi}\,\frac{\sin\theta}{r^3} , \qquad B_\varphi = 0 . $$ {#eq:crv-dipole-field}
*Các con số.* Với $\mu_0 m/(4\pi r^3) = \qty{100.0}{\mu T}$, $B_r = 2\cos 60^\circ \times \qty{100.0}{\mu T} = \qty{100.0}{\mu T}$ và $B_\theta = \sin 60^\circ \times \qty{100.0}{\mu T} = \qty{86.6}{\mu T}$. Độ lớn là $\sqrt{100{,}0^2 + 86{,}6^2} = \qty{132.3}{\mu T}$, lệch $40{,}9^\circ$ từ $\hat{\mathbf{r}}$ về phía $\hat{\boldsymbol{\theta}}$.

*Kiểm tra.* Trên trục $z$, $\theta = 0$, trường là $B_r = 2\mu_0 m/(4\pi r^3)$ dọc theo $\hat{\mathbf{z}}$, và @eq:dvc-dipole với $x = y = 0$ cho $\mu_0 m(3z^2 - z^2)/(4\pi z^5)$, đúng như trên. Trong mặt phẳng $z = 0$ ta có $\theta = 90^\circ$ và $\hat{\boldsymbol{\theta}} = -\hat{\mathbf{z}}$. Trường ở đó là $\mu_0 m/(4\pi r^3)$ dọc theo $-\hat{\mathbf{z}}$, cũng là kết quả của @eq:dvc-dipole với $z = 0$.
:::

::: figure fig:crv-dipole-parts {fig=f3-09-dipole-parts width=0.8}
Các đường sức của một nam châm nhỏ ở gốc với mômen dọc theo $+z$. Tại điểm của @ex:crv-dipole, $r = \qty{10}{cm}$ và $\theta = 60^\circ$, trường $\mathbf{B}$ được tách thành các phần $B_r\,\hat{\mathbf{r}}$ và $B_\theta\,\hat{\boldsymbol{\theta}}$.
:::

Thay $m$ bằng mômen của Trái Đất, từ cùng các công thức này ta được từ trường Trái Đất ở mọi vĩ độ. @sec:crv-earth-field bắt đầu từ đó.

::: check chk:crv-gradient
1. Tìm $\nabla f$ với $f = s^2$ từ @eq:crv-gradient-cyl, và so nó với gradient của $x^2 + y^2$ từ @eq:grd-gradient.
2. Tìm gradient của $f = \varphi$ trong tọa độ trụ. Ở nơi cách trục \qty{2.0}{m}, độ dài của nó là bao nhiêu?
3. Nhiệt độ quanh một lò sưởi nhỏ là $T = T_0 + A/r$, với $A > 0$. $\nabla T$ chỉ theo hướng nào, và nhiệt truyền theo hướng nào?
4. Trên một mặt cầu quanh nam châm của @ex:crv-dipole, $B_r$ bằng không ở đâu, và trường ở đó chỉ theo hướng nào?
:::
