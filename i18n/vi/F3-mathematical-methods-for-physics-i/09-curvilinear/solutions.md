---
title: Lời giải
source: content/F3-mathematical-methods-for-physics-i/09-curvilinear/solutions.md
source_hash: "c0dc9bb7"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:crv-ready
1. $x = r\sin\theta\cos\varphi = 0$, $y = r\sin\theta\sin\varphi = \qty{1.732}{m}$ và $z = r\cos\theta = \qty{1.0}{m}$.
2. $\mathrm{d}V = r^2\sin\theta\,\mathrm{d}r\,\mathrm{d}\theta\,\mathrm{d}\varphi$. Lớp vỏ có thể tích $\tfrac43\pi\bigl((\qty{1.1}{m})^3 - (\qty{1.0}{m})^3\bigr) = \qty{1.386}{m^3}$.
3. $\nabla f = 2x\,\hat{\mathbf{x}} + 2y\,\hat{\mathbf{y}} + 2z\,\hat{\mathbf{z}} = 2\mathbf{r}$.
4. $\nabla \cdot \mathbf{v} = 1 + 1 = 2$.
5. $-\omega\sin(\omega t)$ và $\omega\cos(\omega t)$.
:::

::: answer chk:crv-local-vectors
1. $\hat{\mathbf{r}} = -\hat{\mathbf{x}}$ và $\hat{\boldsymbol{\varphi}} = -\hat{\mathbf{y}}$.
2. $F_r = \mathbf{F} \cdot \hat{\mathbf{r}} = 3\cos 30^\circ = 2{,}598$ và $F_\varphi = \mathbf{F} \cdot \hat{\boldsymbol{\varphi}} = -3\sin 30^\circ = -1{,}500$, nên $\mathbf{F} = 2{,}598\,\hat{\mathbf{r}} - 1{,}500\,\hat{\boldsymbol{\varphi}}$.
3. Không có số hạng nào. Với $\dot\varphi = 0$ và $\ddot r = 0$ mọi số hạng đều bằng không: vật chuyển động thẳng đều.
4. $\mathbf{a} = -r\dot\varphi^2\,\hat{\mathbf{r}} = -(\qty{0.30}{m})(\qty{2.0}{rad/s})^2\,\hat{\mathbf{r}}$, tức \qty{1.20}{m/s^2} về phía tâm.
:::

::: answer chk:crv-scale-factors
1. $\partial\mathbf{r}/\partial s = (\cos\varphi, \sin\varphi, 0)$, $\partial\mathbf{r}/\partial\varphi = (-s\sin\varphi, s\cos\varphi, 0)$ và $\partial\mathbf{r}/\partial z = (0, 0, 1)$, với các độ dài $h_s = 1$, $h_\varphi = s$ và $h_z = 1$.
2. $\hat{\boldsymbol{\theta}} \cdot \hat{\boldsymbol{\varphi}} = -\cos\theta\cos\varphi\sin\varphi + \cos\theta\sin\varphi\cos\varphi + 0 = 0$, và $|\hat{\boldsymbol{\theta}}|^2 = \cos^2\theta(\cos^2\varphi + \sin^2\varphi) + \sin^2\theta = 1$.
3. Với $\theta = 90^\circ$ và $\varphi = 0$: $\hat{\mathbf{r}} = \hat{\mathbf{x}}$ (lên trên), $\hat{\boldsymbol{\theta}} = -\hat{\mathbf{z}}$ (về phía nam) và $\hat{\boldsymbol{\varphi}} = \hat{\mathbf{y}}$ (về phía đông).
4. $r\sin\theta\,\mathrm{d}\varphi = (\qty{2.0}{m})(0{,}50)(\qty{0.010}{rad}) = \qty{0.010}{m}$.
:::

::: answer chk:crv-gradient
1. $\nabla s^2 = 2s\,\hat{\mathbf{s}} = 2s(\cos\varphi, \sin\varphi, 0) = (2x, 2y, 0)$, gradient của $x^2 + y^2$.
2. $\nabla\varphi = \hat{\boldsymbol{\varphi}}/s$, dài \qty{0.50}{m^{-1}} ở \qty{2.0}{m}.
3. $\mathrm{d}T/\mathrm{d}r = -A/r^2 < 0$, nên $\nabla T$ chỉ vào trong, về phía bộ sưởi. Nhiệt truyền theo $-\nabla T$, ra ngoài.
4. Trên xích đạo của mặt cầu, $\theta = 90^\circ$, nơi $\cos\theta = 0$. Trường ở đó là $B_\theta\hat{\boldsymbol{\theta}}$, dọc theo mặt cầu và theo $-\hat{\mathbf{z}}$, ngược với mômen.
:::

::: answer chk:crv-divergence-curl
1. $(1/r^2)\,\mathrm{d}(r^3)/\mathrm{d}r = 3$, và $\nabla \cdot (x, y, z) = 1 + 1 + 1 = 3$.
2. $(1/s)\,\mathrm{d}(s \cdot 1/s)/\mathrm{d}s = 0$.
3. $(1/s)\,\mathrm{d}(\omega s^2)/\mathrm{d}s = 2\omega$ dọc theo $\hat{\mathbf{z}}$, gấp đôi tốc độ quay, như trong @ex:dvc-rigid.
4. Các mặt của hộp cong không cùng kích thước: mặt ngoài vuông góc với $r$ lớn hơn mặt trong, và các mặt vuông góc với $\theta$ thay đổi theo $\sin\theta$. Thông lượng là trường nhân với diện tích, nên divergence chứa độ thay đổi của tích, $r^2F_r$ và $\sin\theta\,F_\theta$.
:::

::: answer chk:crv-laplacian
1. $(1/r^2)\,\mathrm{d}(r^2 \cdot 2r)/\mathrm{d}r = 6$, và $\nabla^2(x^2 + y^2 + z^2) = 2 + 2 + 2 = 6$.
2. Không: $\nabla^2 s^2 = (1/s)\,\mathrm{d}(2s^2)/\mathrm{d}s = 4$. Hàm $\ln s$ điều hòa tại mọi điểm ngoài trục, nhưng không trên trục, nơi nó không có giá trị.
3. $T = A + B\ln s$.
4. Toán tử Laplace bằng không tại mỗi điểm trừ gốc, nhưng mỗi mặt cầu quanh gốc đều chứa gốc, nơi $1/r$ không có đạo hàm. Thông lượng đếm nguồn ở đó.
:::

## Bài tập

::: answer exr:crv-predict-check
(a) \qty{1.771e-7}{C/m^3}. (b) và (c) \qty{1.113}{nC}.
:::

::: solution exr:crv-predict-check
(a) Theo @eq:crv-div-radial, $\nabla \cdot \mathbf{E} = 2E_0/r$, nên $\rho = 2\varepsilon_0E_0/r = 2(\const{epsilon_0})(\qty{1.0e3}{V/m})/(\qty{0.10}{m}) = \qty{1.771e-7}{C/m^3}$.

(b) $Q = \int_0^R (2\varepsilon_0E_0/r)\,4\pi r^2\,\mathrm{d}r = 4\pi\varepsilon_0E_0R^2 = \qty{1.113e-9}{C}$. Mật độ tăng không giới hạn ở tâm, nhưng các lớp vỏ ở đó nhỏ, và tích phân hữu hạn.

(c) Thông lượng ra khỏi quả cầu là $E_0 \times 4\pi R^2 = \qty{125.7}{V m}$, và $\varepsilon_0$ nhân với nó là \qty{1.113e-9}{C}, như nhau. Trường có nguồn dù các mũi tên của nó không dài ra, và nguồn mạnh hơn ở gần tâm, như $1/r$.
:::

::: answer exr:crv-turntable-walk
(a) \qty{-2.0}{m/s^2} dọc theo vạch và \qty{2.4}{m/s^2} vuông góc với vạch. (b) \qty{120}{N} vào trong và \qty{144}{N} về phía trước. (c) \qty{187}{N}.
:::

::: solution exr:crv-turntable-walk
(a) Ở đây $\ddot r = 0$, $\dot\varphi = \omega$ và $\ddot\varphi = 0$, nên theo @eq:crv-polar-acceleration $a_r = -r\omega^2 = \qty{-2.0}{m/s^2}$ và $a_\varphi = 2\dot r\omega = \qty{2.4}{m/s^2}$.

(b) Sàn phải cho $ma_r = \qty{-120}{N}$, tức \qty{120}{N} về phía tâm, và $ma_\varphi = \qty{144}{N}$ vuông góc với vạch, theo chiều quay.

(c) $m\sqrt{a_r^2 + a_\varphi^2} = (\qty{60}{kg})(\qty{3.124}{m/s^2}) = \qty{187}{N}$. Em cảm thấy bị đẩy ra ngoài và về phía sau, ngược chiều quay, và giày của em phải bám vào sàn để có lực đó.
:::

::: answer exr:crv-phi-hat
(a), (b) Xem lời giải. (c) Đầu mút của $\hat{\mathbf{r}}$ di chuyển trên một đường tròn nhỏ hơn.
:::

::: solution exr:crv-phi-hat
(a) $\hat{\boldsymbol{\varphi}} = (-\sin\varphi, \cos\varphi)$, nên $\mathrm{d}\hat{\boldsymbol{\varphi}}/\mathrm{d}t = (-\cos\varphi, -\sin\varphi)\,\dot\varphi = -\dot\varphi\,\hat{\mathbf{r}}$.

(b) Từ @eq:crv-spherical-unit, $\partial\hat{\mathbf{r}}/\partial\theta = (\cos\theta\cos\varphi, \cos\theta\sin\varphi, -\sin\theta) = \hat{\boldsymbol{\theta}}$ và $\partial\hat{\mathbf{r}}/\partial\varphi = (-\sin\theta\sin\varphi, \sin\theta\cos\varphi, 0) = \sin\theta\,\hat{\boldsymbol{\varphi}}$.

(c) Khi $\varphi$ thay đổi, đầu mút của $\hat{\mathbf{r}}$ di chuyển trên một đường tròn bán kính $\sin\theta$ quanh trục $z$. Gần một cực đường tròn đó nhỏ, nên một lần quay $\varphi$ chỉ làm $\hat{\mathbf{r}}$ dịch đi một chút.
:::

::: answer exr:crv-spiral
(a) \qty{0.628}{m}. (b) $v_r = \qty{0.025}{m/s}$, $v_\varphi = \qty{0.314}{m/s}$, \qty{0.315}{m/s}. (c) $a_r = \qty{-0.157}{m/s^2}$, $a_\varphi = \qty{0.025}{m/s^2}$. (d) $a_\varphi$.
:::

::: solution exr:crv-spiral
(a) $r = b\varphi = (\qty{0.050}{m})(4\pi) = \qty{0.628}{m}$.

(b) $\dot r = b\dot\varphi = \qty{0.025}{m/s}$ và $r\dot\varphi = \qty{0.314}{m/s}$, theo @eq:crv-polar-velocity. Tốc độ là $\sqrt{0{,}025^2 + 0{,}314^2} = \qty{0.315}{m/s}$.

(c) $\ddot r = b\ddot\varphi = 0$, nên $a_r = -r\dot\varphi^2 = \qty{-0.157}{m/s^2}$ và $a_\varphi = 2\dot r\dot\varphi = \qty{0.025}{m/s^2}$.

(d) Trên một đường tròn $\dot r = 0$, nên số hạng Coriolis $2\dot r\dot\varphi$, ở đây là toàn bộ $a_\varphi$, sẽ không có.
:::

::: answer exr:crv-earth-cell
(a) \qty{6088}{km^2}. (b) \qty{6088}{km^2}, như nhau tới 0,001 phần trăm. (c) \qty{12364}{km^2}; tỉ số là 0,492.
:::

::: solution exr:crv-earth-cell
(a) Tại tâm ô, $60{,}5^\circ$ B, $\theta = 29{,}5^\circ$ và $\sin\theta = 0{,}4924$. Với $\mathrm{d}\theta = \mathrm{d}\varphi = \qty{0.017453}{rad}$, diện tích là $R^2\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi = (\qty{4.0590e7}{km^2})(0{,}4924)(0{,}017453)^2 = \qty{6088.5}{km^2}$.

(b) $R^2\,\mathrm{d}\varphi\int_{29^\circ}^{30^\circ}\sin\theta\,\mathrm{d}\theta = R^2\,\mathrm{d}\varphi\,(\cos 29^\circ - \cos 30^\circ) = \qty{6088.4}{km^2}$. Phần tử tại tâm ô đúng tới 0,001 phần trăm, vì $\sin\theta$ gần với một đường thẳng trên một độ.

(c) Giữa $0^\circ$ và $1^\circ$ B cũng tích phân đó cho $R^2\,\mathrm{d}\varphi\,\sin 1^\circ = \qty{12364}{km^2}$. Tỉ số là $6088/12364 = 0{,}492$, gần với $\cos 60{,}5^\circ$: một ô ở $60^\circ$ B có diện tích khoảng một nửa một ô ở xích đạo, nên một bản đồ ô phải lấy trọng số mỗi ô theo diện tích của nó.
:::

::: answer exr:crv-cyl-gradient
(a) $s^2\sin 2\varphi$. (b) $2s\sin 2\varphi\,\hat{\mathbf{s}} + 2s\cos 2\varphi\,\hat{\boldsymbol{\varphi}}$. (c) $(2y, 2x, 0)$.
:::

::: solution exr:crv-cyl-gradient
(a) $2xy = 2s^2\cos\varphi\sin\varphi = s^2\sin 2\varphi$.

(b) Theo @eq:crv-gradient-cyl, $\partial f/\partial s = 2s\sin 2\varphi$ và $(1/s)\,\partial f/\partial\varphi = (1/s)(2s^2\cos 2\varphi) = 2s\cos 2\varphi$.

(c) Phần $x$ là $2s\sin 2\varphi\cos\varphi - 2s\cos 2\varphi\sin\varphi = 2s\sin(2\varphi - \varphi) = 2y$, và phần $y$ là $2s\sin 2\varphi\sin\varphi + 2s\cos 2\varphi\cos\varphi = 2s\cos(2\varphi - \varphi) = 2x$. @eq:grd-gradient cho $\nabla(2xy) = (2y, 2x, 0)$, như nhau.
:::

::: answer exr:crv-dipole-harmonic
(a) Hai số hạng là $\pm 2m\cos\theta/(4\pi r^4)$ và triệt tiêu nhau. (b) Hai số hạng là $\mp 2C\cos\theta/r^4$ và triệt tiêu nhau.
:::

::: solution exr:crv-dipole-harmonic
(a) Viết $c = m/(4\pi)$. Số hạng xuyên tâm của @eq:crv-laplacian-sph là $(1/r^2)\,\partial\bigl(r^2 \cdot (-2c\cos\theta/r^3)\bigr)/\partial r = (1/r^2)\,\partial(-2c\cos\theta/r)/\partial r = 2c\cos\theta/r^4$. Số hạng $\theta$ là $\bigl(1/(r^2\sin\theta)\bigr)\,\partial\bigl(\sin\theta \cdot (-c\sin\theta/r^2)\bigr)/\partial\theta = -2c\sin\theta\cos\theta/(r^4\sin\theta) = -2c\cos\theta/r^4$. Không có số hạng $\varphi$, và tổng bằng không.

(b) Viết $C = \mu_0m/(4\pi)$, nên $B_r = 2C\cos\theta/r^3$ và $B_\theta = C\sin\theta/r^3$. Số hạng đầu của @eq:crv-div-sph là $(1/r^2)\,\partial(2C\cos\theta/r)/\partial r = -2C\cos\theta/r^4$, và số hạng thứ hai là $\bigl(1/(r\sin\theta)\bigr)\,\partial(C\sin^2\theta/r^3)/\partial\theta = 2C\cos\theta/r^4$. Tổng bằng không. Cách Descartes của @ex:dvc-dipole lấy đạo hàm ba phần có $r^5$ ở mẫu; ở đây mỗi số hạng chỉ cần một dòng.
:::

::: answer exr:crv-drain
(a) Cả hai đều bằng không. (b) $2\pi kD$, hướng vào trong. (c) $\Gamma$. (d) Trên trục.
:::

::: solution exr:crv-drain
(a) Theo @eq:crv-div-cyl, $(1/s)\,\partial\bigl(s(-k/s)\bigr)/\partial s = (1/s)\,\partial(-k)/\partial s = 0$, và $v_\varphi$ không phụ thuộc vào $\varphi$, nên divergence bằng không. Theo @eq:crv-curl-cyl phần $z$ của rôta là $(1/s)\bigl(\partial(s\Gamma/(2\pi s))/\partial s - \partial v_s/\partial\varphi\bigr) = (1/s)(0 - 0) = 0$; không gì phụ thuộc vào $z$ và $v_z = 0$, nên hai phần kia bằng không.

(b) Nước đi qua mặt bên của một hình trụ bán kính $s$ và chiều cao $D$ vào trong với tốc độ $k/s$, nên thể tích trong mỗi giây là $(k/s)(2\pi sD) = 2\pi kD$, như nhau với mọi $s$.

(c) Quanh đường tròn, $v_\varphi = \Gamma/(2\pi s)$ dọc theo một đường dài $2\pi s$, nên lưu số là $\Gamma$, như nhau với mọi $s$.

(d) Divergence và rôta bằng không tại mỗi điểm có $s > 0$, vậy mà mỗi đường tròn quanh trục có cùng lưu lượng vào và cùng lưu số. Giếng và sự quay đều nằm trên trục, ở lỗ thoát.
:::

::: answer exr:crv-earth-rotation
(a) \qty{464.6}{m/s}. (b) $2\Omega\cos\theta\,\hat{\mathbf{r}} - 2\Omega\sin\theta\,\hat{\boldsymbol{\theta}}$. (c) $2\Omega\,\hat{\mathbf{z}}$, \qty{1.458e-4}{s^{-1}}. (d) Bằng không.
:::

::: solution exr:crv-earth-rotation
(a) $\Omega R = (\qty{7.292e-5}{rad/s})(\qty{6.3710e6}{m}) = \qty{464.6}{m/s}$.

(b) Chỉ $F_\varphi = \Omega r\sin\theta$ khác không. Theo @eq:crv-curl-sph phần $\hat{\mathbf{r}}$ là $\bigl(1/(r\sin\theta)\bigr)\,\partial(\Omega r\sin^2\theta)/\partial\theta = 2\Omega\cos\theta$, phần $\hat{\boldsymbol{\theta}}$ là $-(1/r)\,\partial(\Omega r^2\sin\theta)/\partial r = -2\Omega\sin\theta$, và phần $\hat{\boldsymbol{\varphi}}$ bằng không.

(c) Các phần $z$ của @eq:crv-spherical-unit cho $\hat{\mathbf{r}} \cdot \hat{\mathbf{z}} = \cos\theta$ và $\hat{\boldsymbol{\theta}} \cdot \hat{\mathbf{z}} = -\sin\theta$, nên $\hat{\mathbf{z}} = \cos\theta\,\hat{\mathbf{r}} - \sin\theta\,\hat{\boldsymbol{\theta}}$ và rôta là $2\Omega\,\hat{\mathbf{z}} = \qty{1.458e-4}{s^{-1}}$ dọc theo trục, như nhau tại mọi điểm. Một vật quay có rôta bằng hai lần tốc độ quay của nó, như trong @ex:dvc-rigid.

(d) Số hạng duy nhất của @eq:crv-div-sph là $\bigl(1/(r\sin\theta)\bigr)\,\partial F_\varphi/\partial\varphi = 0$.
:::

::: answer exr:crv-harmonic-check
(a), (b) Hai số hạng triệt tiêu nhau trong mỗi trường hợp. (c) $z$ và $x^2 - y^2$.
:::

::: solution exr:crv-harmonic-check
(a) Số hạng xuyên tâm là $(1/r^2)\,\partial(r^2\cos\theta)/\partial r = 2\cos\theta/r$, và số hạng $\theta$ là $\bigl(1/(r^2\sin\theta)\bigr)\,\partial(-r\sin^2\theta)/\partial\theta = -2\cos\theta/r$. Tổng bằng không.

(b) Số hạng $s$ là $(1/s)\,\partial(2s^2\cos 2\varphi)/\partial s = 4\cos 2\varphi$, và số hạng $\varphi$ là $(1/s^2)(-4s^2\cos 2\varphi) = -4\cos 2\varphi$. Tổng bằng không.

(c) $r\cos\theta = z$, mọi đạo hàm cấp hai của nó đều bằng không. $s^2\cos 2\varphi = s^2(\cos^2\varphi - \sin^2\varphi) = x^2 - y^2$, với $\nabla^2 = 2 - 2 = 0$.
:::

::: answer exr:crv-coax-potential
(a) $V = (\qty{10}{V})\ln(b/s)/\ln(b/a)$. (b) \qty{14.4}{kV/m} và \qty{3.61}{kV/m}. (c) \qty{2.08}{V}. (d) Ở \qty{1.0}{mm}.
:::

::: solution exr:crv-coax-potential
(a) Không có điện tích giữa hai vật dẫn, nên $V$ điều hòa, và nó chỉ phụ thuộc vào $s$, nên $V = A + B\ln s$. Các điều kiện $V(b) = 0$ và $V(a) = V_0 = \qty{10}{V}$ cho $V = V_0\ln(b/s)/\ln(b/a)$, với $\ln(b/a) = \ln 4 = 1{,}386$.

(b) $E = -\mathrm{d}V/\mathrm{d}s = V_0/\bigl(s\ln(b/a)\bigr)$, hướng ra ngoài. Tại $s = a$ nó là $(\qty{10}{V})/\bigl((\qty{0.50e-3}{m})(1{,}386)\bigr) = \qty{14427}{V/m}$, và tại $s = b$ nó nhỏ hơn bốn lần, \qty{3607}{V/m}.

(c) $V = (\qty{10}{V})\ln(4/3)/\ln 4 = (\qty{10}{V})(0{,}2877)/(1{,}386) = \qty{2.08}{V}$. Ở hai phần ba quãng qua khe, điện thế đã giảm bốn phần năm.

(d) \qty{5}{V} đạt được ở \qty{1.0}{mm}, trung bình nhân $\sqrt{ab}$, không phải ở điểm giữa \qty{1.25}{mm}. Điện thế tuyến tính theo $\ln s$, nên điểm giữa của nó là điểm giữa của $\ln s$. Trường mạnh nhất ở dây trong, và một nửa độ giảm điện thế xảy ra trong một phần ba phía trong của khe.
:::

::: answer exr:crv-polar-laplacian
$\nabla^2 f = \partial^2 f/\partial r^2 + (1/r)\,\partial f/\partial r + (1/r^2)\,\partial^2 f/\partial\varphi^2$.
:::

::: hint exr:crv-polar-laplacian
Từ $r = \sqrt{x^2 + y^2}$ và $\tan\varphi = y/x$, tìm $\partial r/\partial x = \cos\varphi$ và $\partial\varphi/\partial x = -\sin\varphi/r$, để $\partial/\partial x = \cos\varphi\,\partial/\partial r - (\sin\varphi/r)\,\partial/\partial\varphi$. Tìm $\partial/\partial y$ theo cùng cách, và áp dụng mỗi toán tử hai lần.
:::

::: solution exr:crv-polar-laplacian
Viết $f_r$ thay cho $\partial f/\partial r$, và tương tự. Theo quy tắc dây chuyền, $\partial/\partial x = \cos\varphi\,\partial_r - (\sin\varphi/r)\,\partial_\varphi$ và $\partial/\partial y = \sin\varphi\,\partial_r + (\cos\varphi/r)\,\partial_\varphi$. Áp dụng toán tử thứ nhất hai lần,
$$ \frac{\partial^2 f}{\partial x^2} = \cos^2\varphi\,f_{rr} + \frac{\sin^2\varphi}{r}\,f_r + \frac{2\sin\varphi\cos\varphi}{r^2}\,f_\varphi - \frac{2\sin\varphi\cos\varphi}{r}\,f_{r\varphi} + \frac{\sin^2\varphi}{r^2}\,f_{\varphi\varphi} . $$
Toán tử thứ hai cho cùng kết quả với $\cos\varphi$ thay cho $\sin\varphi$ và $-\sin\varphi$ thay cho $\cos\varphi$, nên ba số hạng chứa $\sin\varphi\cos\varphi$ đổi dấu:
$$ \frac{\partial^2 f}{\partial y^2} = \sin^2\varphi\,f_{rr} + \frac{\cos^2\varphi}{r}\,f_r - \frac{2\sin\varphi\cos\varphi}{r^2}\,f_\varphi + \frac{2\sin\varphi\cos\varphi}{r}\,f_{r\varphi} + \frac{\cos^2\varphi}{r^2}\,f_{\varphi\varphi} . $$
Trong tổng các số hạng hỗn hợp triệt tiêu và $\sin^2\varphi + \cos^2\varphi = 1$, nên $\nabla^2 f = f_{rr} + f_r/r + f_{\varphi\varphi}/r^2$. Vì $(1/r)\,\partial(rf_r)/\partial r = f_{rr} + f_r/r$, đây là @eq:crv-laplacian-cyl với $s = r$ và không có số hạng $z$.
:::
