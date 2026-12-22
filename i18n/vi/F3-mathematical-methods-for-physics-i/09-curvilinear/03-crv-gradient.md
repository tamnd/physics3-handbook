---
title: Gradient
source: content/F3-mathematical-methods-for-physics-i/09-curvilinear/03-crv-gradient.md
source_hash: "95ba1eaa"
translator: agent
reviewed_by: ""
---

Gradient của Chương 5 là vectơ mà tích vô hướng của nó với một bước nhỏ cho độ thay đổi của một trường trên bước đó (@eq:grd-df). Định nghĩa đó không nhắc tới $x$, $y$ và $z$, nên nó cho gradient trong mọi hệ một khi đã biết bước, và @eq:crv-step cho bước.

## Gradient từ bước

Cho $f(u_1, u_2, u_3)$ là một trường vô hướng. Trên một bước nhỏ, độ thay đổi của $f$ là tổng các độ thay đổi theo từng tọa độ,
$$ \mathrm{d}f = \frac{\partial f}{\partial u_1}\,\mathrm{d}u_1 + \frac{\partial f}{\partial u_2}\,\mathrm{d}u_2 + \frac{\partial f}{\partial u_3}\,\mathrm{d}u_3 . $$
Viết gradient là $\nabla f = G_1\hat{\mathbf{e}}_1 + G_2\hat{\mathbf{e}}_2 + G_3\hat{\mathbf{e}}_3$ với ba phần còn phải tìm. Các vectơ đơn vị vuông góc với nhau, nên tích vô hướng của nó với bước của @eq:crv-step là $G_1h_1\,\mathrm{d}u_1 + G_2h_2\,\mathrm{d}u_2 + G_3h_3\,\mathrm{d}u_3$. Để tích này bằng $\mathrm{d}f$ với mọi bước, các số hạng phải khớp từng cái một, và $G_i = (1/h_i)\,\partial f/\partial u_i$:
$$ \nabla f = \frac{1}{h_1}\frac{\partial f}{\partial u_1}\,\hat{\mathbf{e}}_1 + \frac{1}{h_2}\frac{\partial f}{\partial u_2}\,\hat{\mathbf{e}}_2 + \frac{1}{h_3}\frac{\partial f}{\partial u_3}\,\hat{\mathbf{e}}_3 . $$ {#eq:crv-gradient}
Mỗi phần là độ thay đổi của $f$ trên một mét theo hướng riêng của nó: đạo hàm trên một đơn vị của tọa độ, chia cho số mét trên một đơn vị. Với các hệ số tỉ lệ trong bảng của @sec:crv-scale-factors,
$$ \nabla f = \frac{\partial f}{\partial s}\,\hat{\mathbf{s}} + \frac{1}{s}\frac{\partial f}{\partial\varphi}\,\hat{\boldsymbol{\varphi}} + \frac{\partial f}{\partial z}\,\hat{\mathbf{z}} $$ {#eq:crv-gradient-cyl}
trong tọa độ trụ, và
$$ \nabla f = \frac{\partial f}{\partial r}\,\hat{\mathbf{r}} + \frac{1}{r}\frac{\partial f}{\partial\theta}\,\hat{\boldsymbol{\theta}} + \frac{1}{r\sin\theta}\frac{\partial f}{\partial\varphi}\,\hat{\boldsymbol{\varphi}} $$ {#eq:crv-gradient-sph}
trong tọa độ cầu. Phần $\varphi$ của một trường tăng một đơn vị trên một radian là $1/s$ trên một mét: một radian quay là một quãng đi dài khi ở xa trục và ngắn khi ở gần trục.

## Một thế chỉ phụ thuộc vào khoảng cách

Khi $f$ chỉ phụ thuộc vào $r$, hai trong ba đạo hàm của @eq:crv-gradient-sph bằng không, và
$$ \nabla f(r) = \frac{\mathrm{d}f}{\mathrm{d}r}\,\hat{\mathbf{r}} . $$ {#eq:crv-gradient-radial}
Gradient chỉ thẳng ra ngoài ở nơi $f$ tăng theo $r$, và thẳng vào trong ở nơi nó giảm, với độ dài $|\mathrm{d}f/\mathrm{d}r|$ (@fig:crv-radial-gradient). Với thế năng hấp dẫn, $U = -GMm/r$ của @eq:grd-gravity-potential, đạo hàm là $\mathrm{d}U/\mathrm{d}r = GMm/r^2$, và lực là
$$ \mathbf{F} = -\nabla U = -\frac{GMm}{r^2}\,\hat{\mathbf{r}} , $$
kết quả của @eq:grd-gravity-force trong một dòng, không phải lấy đạo hàm một căn bậc hai ba lần. Cũng dòng đó cho trường của một điện tích điểm từ thế $q/(4\pi\varepsilon_0 r)$ của nó.

::: figure fig:crv-radial-gradient {fig=f3-09-radial-gradient width=0.8}
Thế năng $U = -k/r$ trong một mặt phẳng qua tâm. Các đường tròn là các mức của $U$ cách đều nhau, gần nhau hơn ở gần tâm. Các mũi tên chỉ lực $-\nabla U$ tại các điểm trên một tia: chúng hướng về tâm, và độ dài của chúng giảm như $1/r^2$.
:::

## Trường của một nam châm nhỏ

Bên ngoài một nam châm nhỏ, nơi không có dòng điện, từ trường là gradient của một thế, $\mathbf{B} = -\mu_0\nabla\psi$. Với một nam châm có mômen $m$ dọc theo $z$ ở gốc, thế là
$$ \psi = \frac{m\cos\theta}{4\pi r^2} . $$ {#eq:crv-dipole-potential}
Ở dạng Descartes thế này là $mz/(4\pi r^3)$, và ba đạo hàm riêng của nó cho trường dài dòng của @eq:dvc-dipole. Ở dạng cầu nó chỉ cần hai dòng.

::: example ex:crv-dipole (Trường của một nam châm nhỏ theo các phần cầu)
Một nam châm nhỏ có mômen $m = \qty{1.0}{A.m^2}$, cỡ mômen của một khối lập phương neodymi cạnh \qty{1}{cm}, hướng theo $+z$. Tìm $B_r$, $B_\theta$ và độ lớn của trường tại $r = \qty{10}{cm}$ và $\theta = 60^\circ$, với $\mu_0 = \const{mu_0}$ (@fig:crv-dipole-parts).

*Ước lượng.* Thang của trường là $\mu_0 m/(4\pi r^3) = (\qty{1e-7}{T m/A})(\qty{1}{A.m^2})/(\qty{1e-3}{m^3}) = \qty{1e-4}{T}$, nên mỗi phần cỡ \qty{100}{\mu T}, gấp đôi trường của Trái Đất.

*Các đạo hàm.* Theo @eq:crv-gradient-sph, với $\psi$ của @eq:crv-dipole-potential,
$$ B_r = -\mu_0\frac{\partial\psi}{\partial r} = \frac{\mu_0 m}{4\pi}\,\frac{2\cos\theta}{r^3} , \qquad B_\theta = -\frac{\mu_0}{r}\frac{\partial\psi}{\partial\theta} = \frac{\mu_0 m}{4\pi}\,\frac{\sin\theta}{r^3} , \qquad B_\varphi = 0 . $$ {#eq:crv-dipole-field}
*Các con số.* Với $\mu_0 m/(4\pi r^3) = \qty{100.0}{\mu T}$, $B_r = 2\cos 60^\circ \times \qty{100.0}{\mu T} = \qty{100.0}{\mu T}$ và $B_\theta = \sin 60^\circ \times \qty{100.0}{\mu T} = \qty{86.6}{\mu T}$. Độ lớn là $\sqrt{100{,}0^2 + 86{,}6^2} = \qty{132.3}{\mu T}$, lệch $40{,}9^\circ$ từ $\hat{\mathbf{r}}$ về phía $\hat{\boldsymbol{\theta}}$.

*Kiểm tra.* Trên trục $z$, $\theta = 0$, trường là $B_r = 2\mu_0 m/(4\pi r^3)$ dọc theo $\hat{\mathbf{z}}$, và @eq:dvc-dipole với $x = y = 0$ cho $\mu_0 m(3z^2 - z^2)/(4\pi z^5)$, như nhau. Trong mặt phẳng $z = 0$, $\theta = 90^\circ$ và $\hat{\boldsymbol{\theta}} = -\hat{\mathbf{z}}$, nên trường là $\mu_0 m/(4\pi r^3)$ dọc theo $-\hat{\mathbf{z}}$, như @eq:dvc-dipole cho với $z = 0$.
:::

::: figure fig:crv-dipole-parts {fig=f3-09-dipole-parts width=0.8}
Các đường sức của một nam châm nhỏ ở gốc với mômen dọc theo $+z$. Tại điểm của @ex:crv-dipole, $r = \qty{10}{cm}$ và $\theta = 60^\circ$, trường $\mathbf{B}$ được tách thành các phần $B_r\,\hat{\mathbf{r}}$ và $B_\theta\,\hat{\boldsymbol{\theta}}$.
:::

Cũng hai dòng đó, với mômen của Trái Đất thay cho $m$, cho trường của Trái Đất ở mọi vĩ độ; phần về trường của Trái Đất ở cuối chương này bắt đầu từ chúng.

::: check chk:crv-gradient
1. Tìm $\nabla f$ với $f = s^2$ từ @eq:crv-gradient-cyl, và so nó với gradient của $x^2 + y^2$ từ @eq:grd-gradient.
2. Tìm gradient của $f = \varphi$ trong tọa độ trụ. Nó dài bao nhiêu ở \qty{2.0}{m} cách trục?
3. Nhiệt độ quanh một bộ sưởi nhỏ là $T = T_0 + A/r$, với $A > 0$. $\nabla T$ chỉ theo hướng nào, và nhiệt truyền theo hướng nào?
4. Trên một mặt cầu quanh nam châm của @ex:crv-dipole, $B_r$ bằng không ở đâu, và trường ở đó chỉ theo hướng nào?
:::
