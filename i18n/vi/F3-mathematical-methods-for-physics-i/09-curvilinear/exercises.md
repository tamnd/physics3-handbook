---
title: Bài tập
source: content/F3-mathematical-methods-for-physics-i/09-curvilinear/exercises.md
source_hash: "8c03523d"
translator: agent
reviewed_by: ""
---

## Vectơ đơn vị và các bước

::: exercise exr:crv-predict-check {level=1 kind=computation}
Trường của @fig:crv-predict là $\mathbf{E} = E_0\hat{\mathbf{r}}$ trong không gian, với $E_0 = \qty{1.0}{kV/m}$, và $\varepsilon_0 = \const{epsilon_0}$. (a) Tìm mật độ điện tích $\rho = \varepsilon_0\nabla\cdot\mathbf{E}$ tại $r = \qty{0.10}{m}$. (b) Lấy tích phân $\rho$ trên một quả cầu bán kính $R = \qty{0.10}{m}$, theo các lớp vỏ có diện tích $4\pi r^2$, để tìm điện tích bên trong. (c) Kiểm tra (b) bằng $\varepsilon_0$ nhân với thông lượng của $\mathbf{E}$ ra khỏi quả cầu. So sánh với dự đoán của bạn.
:::

::: exercise exr:crv-turntable-walk {level=1 kind=computation}
Một em bé khối lượng $m = \qty{60}{kg}$ đi thẳng ra từ tâm dọc theo một vạch sơn trên một bệ quay đang quay đều với $\omega = \qty{1.0}{rad/s}$ (@fig:crv-exr-turntable). Em đi với $\dot r = \qty{1.2}{m/s}$ dọc theo vạch. Tại $r = \qty{2.0}{m}$, tìm (a) phần xuyên tâm và phần ngang của gia tốc của em từ @eq:crv-polar-acceleration, (b) lực mà sàn phải tác dụng lên em dọc theo vạch và vuông góc với vạch, và (c) độ lớn của lực toàn phần. Em cảm thấy bị đẩy theo hướng nào?
:::

::: figure fig:crv-exr-turntable {fig=f3-09-exr-turntable width=0.5}
Bệ quay của @exr:crv-turntable-walk nhìn từ trên xuống, quay ngược chiều kim đồng hồ, với vạch sơn và em bé trên vạch ở khoảng cách $r$ tới tâm.
:::

::: exercise exr:crv-phi-hat {level=1 kind=derivation}
(a) Từ @eq:crv-polar-unit, chứng tỏ rằng $\mathrm{d}\hat{\boldsymbol{\varphi}}/\mathrm{d}t = -\dot\varphi\,\hat{\mathbf{r}}$. (b) Từ @eq:crv-spherical-unit, chứng tỏ rằng $\partial\hat{\mathbf{r}}/\partial\theta = \hat{\boldsymbol{\theta}}$ và $\partial\hat{\mathbf{r}}/\partial\varphi = \sin\theta\,\hat{\boldsymbol{\varphi}}$. (c) Vì sao đạo hàm thứ hai của (b) nhỏ hơn ở gần các cực?
:::

::: exercise exr:crv-spiral {level=2 kind=computation}
Một rô bốt hút bụi ở chế độ xoắn ốc đi theo đường $r = b\varphi$ với $b = \qty{0.050}{m}$ trên một radian, và quay đều với $\dot\varphi = \qty{0.50}{rad/s}$ (@fig:crv-exr-spiral). Sau hai vòng, tại $\varphi = 4\pi$, tìm (a) khoảng cách của nó tới điểm xuất phát, (b) hai phần của vận tốc và tốc độ của nó, và (c) hai phần của gia tốc của nó. (d) Phần nào của gia tốc sẽ không có nếu rô bốt chuyển động trên một đường tròn cùng bán kính với cùng tốc độ quay?
:::

::: figure fig:crv-exr-spiral {fig=f3-09-exr-spiral width=0.5}
Đường xoắn ốc $r = b\varphi$ của @exr:crv-spiral trong hai vòng, với rô bốt tại $\varphi = 4\pi$ và các vectơ đơn vị $\hat{\mathbf{r}}$ và $\hat{\boldsymbol{\varphi}}$ ở đó.
:::

::: exercise exr:crv-earth-cell {level=1 kind=computation}
Một bản đồ dữ liệu trên Trái Đất dùng các ô một độ vĩ nhân một độ kinh (@fig:crv-exr-earth-cell). Coi Trái Đất là một quả cầu bán kính $R = \const{R_E_mean}$. (a) Tìm diện tích của ô giữa $60^\circ$ B và $61^\circ$ B từ phần tử $R^2\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi$ tại tâm ô. (b) Tìm nó một cách chính xác bằng cách lấy tích phân $\sin\theta$ theo $\theta$. (c) Tìm diện tích của một ô ở xích đạo, và tỉ số của hai ô.
:::

::: figure fig:crv-exr-earth-cell {fig=f3-09-exr-earth-cell width=0.5}
Hai ô giống các ô của @exr:crv-earth-cell, vẽ mỗi cạnh mười độ để nhìn thấy được: một ô từ $60^\circ$ B và một ô từ xích đạo, giữa cùng hai kinh tuyến. Các cạnh của ô phía bắc là $R\,\mathrm{d}\theta$ và $R\sin\theta\,\mathrm{d}\varphi$.
:::

## Các toán tử

::: exercise exr:crv-cyl-gradient {level=1 kind=computation}
(a) Viết $f = 2xy$ trong tọa độ trụ. (b) Tìm $\nabla f$ bằng @eq:crv-gradient-cyl. (c) Chuyển câu trả lời thành các phần $x$ và $y$ với $\hat{\mathbf{s}} = (\cos\varphi, \sin\varphi, 0)$ và $\hat{\boldsymbol{\varphi}} = (-\sin\varphi, \cos\varphi, 0)$, và so nó với @eq:grd-gradient.
:::

::: exercise exr:crv-dipole-harmonic {level=2 kind=derivation}
(a) Chứng tỏ bằng @eq:crv-laplacian-sph rằng thế $\psi = m\cos\theta/(4\pi r^2)$ của @eq:crv-dipole-potential là điều hòa với $r \ne 0$. (b) Chứng tỏ bằng @eq:crv-div-sph rằng trường của @eq:crv-dipole-field không có divergence, và so sánh khối lượng công việc với divergence Descartes của @ex:dvc-dipole.
:::

::: exercise exr:crv-drain {level=2 kind=derivation}
Nước chảy ra khỏi một bồn tắm qua một lỗ thoát trên trục, và quay khi chảy. Ở xa lỗ thoát vận tốc của nó là $\mathbf{v} = -(k/s)\,\hat{\mathbf{s}} + (\Gamma/(2\pi s))\,\hat{\boldsymbol{\varphi}}$, với các hằng số $k$ và $\Gamma$. (a) Chứng tỏ rằng $\nabla \cdot \mathbf{v} = 0$ và $\nabla \times \mathbf{v} = \mathbf{0}$ với $s > 0$. (b) Tìm thể tích nước đi qua một đường tròn bán kính $s$ trong mỗi giây, với độ sâu $D$. (c) Tìm lưu số quanh đường tròn. (d) (a), (b) và (c) nói gì về chỗ của các nguồn của dòng chảy?
:::

::: exercise exr:crv-earth-rotation {level=2 kind=computation}
Trái Đất quay với $\Omega = \qty{7.292e-5}{rad/s}$ quanh trục $z$. Một điểm đứng yên trên mặt đất chuyển động với $\mathbf{v} = \Omega r\sin\theta\,\hat{\boldsymbol{\varphi}}$. (a) Tìm tốc độ của một điểm trên xích đạo, với $R = \const{R_E_mean}$. (b) Tìm $\nabla \times \mathbf{v}$ bằng @eq:crv-curl-sph. (c) Viết câu trả lời theo $\hat{\mathbf{z}}$ bằng @eq:crv-spherical-unit, và so sánh với @ex:dvc-rigid. (d) Tìm $\nabla \cdot \mathbf{v}$.
:::

::: exercise exr:crv-harmonic-check {level=1 kind=computation}
Chứng tỏ rằng mỗi trường là điều hòa, bằng toán tử Laplace của hệ riêng của nó: (a) $f = r\cos\theta$, bằng @eq:crv-laplacian-sph; (b) $f = s^2\cos 2\varphi$, bằng @eq:crv-laplacian-cyl. (c) Viết mỗi trường theo $x$, $y$ và $z$, và kiểm tra bằng @eq:dvc-laplacian.
:::

::: exercise exr:crv-coax-potential {level=2 kind=computation}
Một cáp đồng trục có dây trong bán kính $a = \qty{0.50}{mm}$ ở \qty{10}{V} và vật dẫn ngoài bán kính $b = \qty{2.0}{mm}$ ở \qty{0}{V}, không có điện tích giữa chúng (@fig:crv-exr-coax). (a) Tìm điện thế $V(s)$ giữa chúng bằng @eq:crv-radial-harmonic. (b) Tìm điện trường tại $s = a$ và $s = b$. (c) Tìm điện thế tại $s = \qty{1.5}{mm}$. (d) Ở bán kính nào điện thế bằng \qty{5}{V}, và vì sao nó không nằm ở giữa $a$ và $b$?
:::

::: figure fig:crv-exr-coax {fig=f3-09-exr-coax width=0.5}
Mặt cắt của sợi cáp trong @exr:crv-coax-potential: dây trong bán kính $a$ ở \qty{10}{V}, vật dẫn ngoài ở bán kính $b$ ở \qty{0}{V}, và các đường sức giữa chúng.
:::

::: exercise exr:crv-polar-laplacian {level=3 kind=derivation}
Rút ra toán tử Laplace trong mặt phẳng ở tọa độ cực, $\nabla^2 f = (1/r)\,\partial(r\,\partial f/\partial r)/\partial r + (1/r^2)\,\partial^2 f/\partial\varphi^2$, từ $\partial^2 f/\partial x^2 + \partial^2 f/\partial y^2$ bằng quy tắc dây chuyền, và kiểm tra rằng nó là @eq:crv-laplacian-cyl không có số hạng $z$.
:::
