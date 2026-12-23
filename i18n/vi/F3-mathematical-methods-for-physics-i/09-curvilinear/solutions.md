---
title: Lời giải
source: content/F3-mathematical-methods-for-physics-i/09-curvilinear/solutions.md
source_hash: "7bff5de4"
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
2. Không: $\nabla^2 s^2 = (1/s)\,\mathrm{d}(2s^2)/\mathrm{d}s = 4$. Hàm $\ln s$ điều hòa tại mọi điểm ngoài trục, nhưng không điều hòa trên trục, vì ở đó hàm không có giá trị.
3. $T = A + B\ln s$.
4. Toán tử Laplace bằng không tại mọi điểm trừ gốc. Nhưng gốc, nơi $1/r$ không có đạo hàm, nằm bên trong mọi mặt cầu này, và thông lượng đếm cả nguồn ở đó.
:::

::: answer chk:crv-earth-field
1. Trên xích đạo từ, $\lambda_\mathrm{m} = 0$, trường nằm ngang và chỉ về phía bắc. Nó thẳng đứng tại hai cực của lưỡng cực: hướng xuống tại $80{,}87^\circ$ B, $72{,}83^\circ$ T, và hướng lên tại điểm đối diện, $80{,}87^\circ$ N, $107{,}17^\circ$ Đ.
2. $\tan I = 2\tan 30^\circ = 1{,}1547$, nên $I = 49{,}11^\circ$.
3. $\tan I = 2\tan 1{,}65^\circ = 0{,}0576$, nên $I = 3{,}30^\circ$. Các số hạng bậc 2 đến 12 cộng thêm khoảng $6{,}6^\circ$: xích đạo từ khuynh chạy ở phía nam thành phố, và cách thành phố xa hơn so với xích đạo của lưỡng cực (@fig:crv-dip-map).
4. Số hạng bậc 4 giảm như $(a/r)^6$ và lưỡng cực như $(a/r)^3$, nên tỉ số của chúng giảm như $(a/r)^3$: 8 lần tại $r = 2a$.
:::

## Bài tập

::: answer exr:crv-predict-check
(a) \qty{1.771e-7}{C/m^3}. (b) và (c) \qty{1.113}{nC}.
:::

::: solution exr:crv-predict-check
(a) Theo @eq:crv-div-radial, $\nabla \cdot \mathbf{E} = 2E_0/r$, nên $\rho = 2\varepsilon_0E_0/r = 2(\const{epsilon_0})(\qty{1.0e3}{V/m})/(\qty{0.10}{m}) = \qty{1.771e-7}{C/m^3}$.

(b) $Q = \int_0^R (2\varepsilon_0E_0/r)\,4\pi r^2\,\mathrm{d}r = 4\pi\varepsilon_0E_0R^2 = \qty{1.113e-9}{C}$. Mật độ tăng không giới hạn ở tâm, nhưng các lớp vỏ ở đó nhỏ, và tích phân hữu hạn.

(c) Thông lượng ra khỏi quả cầu là $E_0 \times 4\pi R^2 = \qty{125.7}{V m}$, và $\varepsilon_0$ nhân với thông lượng này là \qty{1.113e-9}{C}, đúng bằng kết quả trên. Vậy trường có nguồn dù các mũi tên không dài ra, và càng gần tâm nguồn càng mạnh, như $1/r$.
:::

::: answer exr:crv-turntable-walk
(a) \qty{-2.0}{m/s^2} dọc theo vạch và \qty{2.4}{m/s^2} vuông góc với vạch. (b) \qty{120}{N} vào trong và \qty{144}{N} về phía trước. (c) \qty{187}{N}.
:::

::: solution exr:crv-turntable-walk
(a) Ở đây $\ddot r = 0$, $\dot\varphi = \omega$ và $\ddot\varphi = 0$, nên theo @eq:crv-polar-acceleration $a_r = -r\omega^2 = \qty{-2.0}{m/s^2}$ và $a_\varphi = 2\dot r\omega = \qty{2.4}{m/s^2}$.

(b) Sàn phải tác dụng lực $ma_r = \qty{-120}{N}$, tức \qty{120}{N} về phía tâm, và $ma_\varphi = \qty{144}{N}$ vuông góc với vạch, theo chiều quay.

(c) $m\sqrt{a_r^2 + a_\varphi^2} = (\qty{60}{kg})(\qty{3.124}{m/s^2}) = \qty{187}{N}$. Bạn học sinh cảm thấy bị đẩy ra ngoài và về phía sau, ngược chiều quay. Giày phải bám được vào sàn, nếu không thì sàn không thể tác dụng lực này.
:::

::: answer exr:crv-phi-hat
(a), (b) Xem lời giải. (c) Đầu mút của $\hat{\mathbf{r}}$ di chuyển trên một đường tròn nhỏ hơn.
:::

::: solution exr:crv-phi-hat
(a) $\hat{\boldsymbol{\varphi}} = (-\sin\varphi, \cos\varphi)$, nên $\mathrm{d}\hat{\boldsymbol{\varphi}}/\mathrm{d}t = (-\cos\varphi, -\sin\varphi)\,\dot\varphi = -\dot\varphi\,\hat{\mathbf{r}}$.

(b) Từ @eq:crv-spherical-unit, $\partial\hat{\mathbf{r}}/\partial\theta = (\cos\theta\cos\varphi, \cos\theta\sin\varphi, -\sin\theta) = \hat{\boldsymbol{\theta}}$ và $\partial\hat{\mathbf{r}}/\partial\varphi = (-\sin\theta\sin\varphi, \sin\theta\cos\varphi, 0) = \sin\theta\,\hat{\boldsymbol{\varphi}}$.

(c) Khi $\varphi$ thay đổi, đầu mút của $\hat{\mathbf{r}}$ di chuyển trên một đường tròn bán kính $\sin\theta$ quanh trục $z$. Gần một cực đường tròn đó nhỏ, nên khi $\varphi$ thay đổi, $\hat{\mathbf{r}}$ chỉ dịch đi một chút.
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

(c) Giữa $0^\circ$ và $1^\circ$ B cũng tích phân đó bằng $R^2\,\mathrm{d}\varphi\,\sin 1^\circ = \qty{12364}{km^2}$. Tỉ số là $6088/12364 = 0{,}492$, gần với $\cos 60{,}5^\circ$. Một ô ở $60^\circ$ B có diện tích bằng khoảng một nửa ô ở xích đạo, nên khi lấy trung bình trên cả địa cầu, bạn phải lấy trọng số của mỗi ô theo diện tích.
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

(b) Viết $C = \mu_0m/(4\pi)$, nên $B_r = 2C\cos\theta/r^3$ và $B_\theta = C\sin\theta/r^3$. Số hạng đầu của @eq:crv-div-sph là $(1/r^2)\,\partial(2C\cos\theta/r)/\partial r = -2C\cos\theta/r^4$, và số hạng thứ hai là $\bigl(1/(r\sin\theta)\bigr)\,\partial(C\sin^2\theta/r^3)/\partial\theta = 2C\cos\theta/r^4$. Tổng bằng không. Cách làm trong tọa độ Descartes ở @ex:dvc-dipole phải lấy đạo hàm ba phần có $r^5$ ở mẫu. Ở đây mỗi số hạng chỉ cần một dòng.
:::

::: answer exr:crv-drain
(a) Cả hai đều bằng không. (b) $2\pi kD$, hướng vào trong. (c) $\Gamma$. (d) Trên trục.
:::

::: solution exr:crv-drain
(a) Theo @eq:crv-div-cyl, $(1/s)\,\partial\bigl(s(-k/s)\bigr)/\partial s = (1/s)\,\partial(-k)/\partial s = 0$, và $v_\varphi$ không phụ thuộc vào $\varphi$, nên divergence bằng không. Theo @eq:crv-curl-cyl phần $z$ của rôta là $(1/s)\bigl(\partial(s\Gamma/(2\pi s))/\partial s - \partial v_s/\partial\varphi\bigr) = (1/s)(0 - 0) = 0$; không gì phụ thuộc vào $z$ và $v_z = 0$, nên hai phần kia bằng không.

(b) Nước đi qua mặt bên của một hình trụ bán kính $s$ và chiều cao $D$ vào trong với tốc độ $k/s$, nên thể tích nước chảy vào trong mỗi giây là $(k/s)(2\pi sD) = 2\pi kD$, như nhau với mọi $s$.

(c) Quanh đường tròn, $v_\varphi = \Gamma/(2\pi s)$ dọc theo một đường dài $2\pi s$, nên lưu số là $\Gamma$, như nhau với mọi $s$.

(d) Divergence và rôta bằng không tại mỗi điểm có $s > 0$, vậy mà mọi đường tròn quanh trục đều có cùng lưu lượng vào và cùng lưu số. Vậy giếng và nguồn của xoáy đều nằm trên trục, ở lỗ thoát.
:::

::: answer exr:crv-earth-rotation
(a) \qty{464.6}{m/s}. (b) $2\Omega\cos\theta\,\hat{\mathbf{r}} - 2\Omega\sin\theta\,\hat{\boldsymbol{\theta}}$. (c) $2\Omega\,\hat{\mathbf{z}}$, \qty{1.458e-4}{s^{-1}}. (d) Bằng không.
:::

::: solution exr:crv-earth-rotation
(a) $\Omega R = (\qty{7.292e-5}{rad/s})(\const{R_E_mean}) = \qty{464.6}{m/s}$.

(b) Chỉ $F_\varphi = \Omega r\sin\theta$ khác không. Theo @eq:crv-curl-sph phần $\hat{\mathbf{r}}$ là $\bigl(1/(r\sin\theta)\bigr)\,\partial(\Omega r\sin^2\theta)/\partial\theta = 2\Omega\cos\theta$, phần $\hat{\boldsymbol{\theta}}$ là $-(1/r)\,\partial(\Omega r^2\sin\theta)/\partial r = -2\Omega\sin\theta$, và phần $\hat{\boldsymbol{\varphi}}$ bằng không.

(c) Các phần $z$ của @eq:crv-spherical-unit cho $\hat{\mathbf{r}} \cdot \hat{\mathbf{z}} = \cos\theta$ và $\hat{\boldsymbol{\theta}} \cdot \hat{\mathbf{z}} = -\sin\theta$, nên $\hat{\mathbf{z}} = \cos\theta\,\hat{\mathbf{r}} - \sin\theta\,\hat{\boldsymbol{\theta}}$ và rôta là $2\Omega\,\hat{\mathbf{z}} = \qty{1.458e-4}{s^{-1}}$ dọc theo trục, như nhau tại mọi điểm. Một vật rắn quay có trường vận tốc với rôta bằng hai lần tốc độ quay, như trong @ex:dvc-rigid.

(d) Số hạng duy nhất của @eq:crv-div-sph là $\bigl(1/(r\sin\theta)\bigr)\,\partial F_\varphi/\partial\varphi = 0$.
:::

::: answer exr:crv-harmonic-check
(a), (b) Hai số hạng triệt tiêu nhau trong mỗi trường hợp. (c) $z$ và $x^2 - y^2$.
:::

::: solution exr:crv-harmonic-check
(a) Số hạng xuyên tâm là $(1/r^2)\,\partial(r^2\cos\theta)/\partial r = 2\cos\theta/r$, và số hạng $\theta$ là $\bigl(1/(r^2\sin\theta)\bigr)\,\partial(-r\sin^2\theta)/\partial\theta = -2\cos\theta/r$. Tổng bằng không.

(b) Số hạng $s$ là $(1/s)\,\partial(2s^2\cos 2\varphi)/\partial s = 4\cos 2\varphi$, và số hạng $\varphi$ là $(1/s^2)(-4s^2\cos 2\varphi) = -4\cos 2\varphi$. Tổng bằng không.

(c) $r\cos\theta = z$, và mọi đạo hàm cấp hai của $z$ đều bằng không. $s^2\cos 2\varphi = s^2(\cos^2\varphi - \sin^2\varphi) = x^2 - y^2$, với $\nabla^2 = 2 - 2 = 0$.
:::

::: answer exr:crv-coax-potential
(a) $V = (\qty{10}{V})\ln(b/s)/\ln(b/a)$. (b) \qty{14.4}{kV/m} và \qty{3.61}{kV/m}. (c) \qty{2.08}{V}. (d) Ở \qty{1.0}{mm}.
:::

::: solution exr:crv-coax-potential
(a) Giữa hai vật dẫn không có điện tích, nên $V$ điều hòa. Vì $V$ chỉ phụ thuộc vào $s$, ta có $V = A + B\ln s$. Từ các điều kiện $V(b) = 0$ và $V(a) = V_0 = \qty{10}{V}$, ta được $V = V_0\ln(b/s)/\ln(b/a)$, với $\ln(b/a) = \ln 4 = 1{,}386$.

(b) $E = -\mathrm{d}V/\mathrm{d}s = V_0/\bigl(s\ln(b/a)\bigr)$, hướng ra ngoài. Tại $s = a$ nó là $(\qty{10}{V})/\bigl((\qty{0.50e-3}{m})(1{,}386)\bigr) = \qty{14427}{V/m}$, và tại $s = b$ nó nhỏ hơn bốn lần, \qty{3607}{V/m}.

(c) $V = (\qty{10}{V})\ln(4/3)/\ln 4 = (\qty{10}{V})(0{,}2877)/(1{,}386) = \qty{2.08}{V}$. Đi được hai phần ba bề rộng khe, điện thế đã giảm bốn phần năm.

(d) Điện thế bằng \qty{5}{V} ở \qty{1.0}{mm}, trung bình nhân $\sqrt{ab}$, chứ không phải ở điểm giữa \qty{1.25}{mm}. Điện thế là hàm bậc nhất của $\ln s$, nên giá trị giữa của điện thế ứng với điểm giữa của $\ln s$. Trường mạnh nhất ở dây trong, và một nửa độ giảm điện thế nằm trong một phần ba khe ở phía trong.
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

::: answer exr:crv-dip-angles
(a) $26{,}57^\circ$. (b) $40{,}20^\circ$, với $I = 59{,}39^\circ$. (c) $60^\circ$, với $I = 73{,}90^\circ$.
:::

::: solution exr:crv-dip-angles
(a) $\tan\lambda_\mathrm{m} = \tan 45^\circ/2 = 0{,}5$, nên $\lambda_\mathrm{m} = 26{,}57^\circ$, còn xa mới tới nửa đường tới cực.

(b) $F/B_0 = \sqrt{1 + 3\sin^2\lambda_\mathrm{m}} = 1{,}5$ cho $\sin^2\lambda_\mathrm{m} = 1{,}25/3 = 0{,}41667$, nên $\sin\lambda_\mathrm{m} = 0{,}64550$ và $\lambda_\mathrm{m} = 40{,}20^\circ$. Ở đó $\tan I = 2\tan 40{,}20^\circ = 2 \times 0{,}84515 = 1{,}69031$, và $I = 59{,}39^\circ$.

(c) $H = B_0\cos\lambda_\mathrm{m} = B_0/2$ cho $\lambda_\mathrm{m} = 60^\circ$, và $\tan I = 2\tan 60^\circ = 2\sqrt3 = 3{,}4641$, nên $I = 73{,}90^\circ$. Trường ở đó là $B_0\sqrt{1 + 3 \times 0{,}75} = 1{,}803\,B_0$, gần như toàn bộ hướng xuống.
:::

::: answer exr:crv-orbit-field
(a) \qty{24.53}{\mu T}. (b) Thừa số 0,8257. (c) \qty{182.3}{\mu T}; thừa số 774,6.
:::

::: solution exr:crv-orbit-field
(a) Tại trạm $r = \qty{6791.2}{km}$, nên $a/r = 0{,}938155$ và $(a/r)^3 = 0{,}825704$. Trên xích đạo từ, trường của lưỡng cực nằm ngang và có độ lớn $B_0(a/r)^3 = \qty{29.704}{\mu T} \times 0{,}825704 = \qty{24.53}{\mu T}$.

(b) Số hạng bậc 4 giảm như $(a/r)^6 = 0{,}681786$ và lưỡng cực như $(a/r)^3 = 0{,}825704$, nên tỉ số của chúng giảm $(a/r)^3 = 0{,}8257$ lần: so với lưỡng cực, số hạng này nhỏ hơn 17 phần trăm so với tại mặt đất. Ở trạm, trường giống trường lưỡng cực hơn ở mặt đất.

(c) Ở mặt trên của lõi, $a/r = 1{,}830805$ và $(a/r)^3 = 6{,}13657$, nên trường của lưỡng cực trên xích đạo của nó là $\qty{29.704}{\mu T} \times 6{,}13657 = \qty{182.3}{\mu T}$. Số hạng bậc 12 giảm như $(a/r)^{14}$, nên so với lưỡng cực nó tăng $(a/r)^{11} = 774{,}6$ lần. Các số hạng bậc cao nhỏ ở mặt đất, nhưng càng xuống sâu chúng càng tăng nhanh so với lưỡng cực. Vì thế trường tại lõi loang lổ hơn nhiều so với ở mặt đất. Ở đây ta đã dùng cùng một thế cho đến tận lõi. Điều này đúng nếu lớp manti không có dòng điện và không có đá bị từ hóa, và với trường chính thì gần đúng như vậy.
:::

::: answer exr:crv-dip-go
(a) $B_0 = \qty{29704.0}{nT}$ và cực tại $80{,}87^\circ$ B, $72{,}83^\circ$ T; xích đạo của lưỡng cực đạt tới $9{,}13^\circ$ B tại $107{,}17^\circ$ Đ. (b) Tại $2{,}5^\circ$ N, $17{,}5^\circ$ T: $-34{,}00^\circ$ theo mô hình so với $5{,}39^\circ$ theo quy tắc, cách nhau $39{,}39^\circ$. (c) Sai dấu trên 3,9 phần trăm của địa cầu (65 ô), và lệch hơn $10^\circ$ trên 21,5 phần trăm.
:::

::: hint exr:crv-dip-go
Ba số hạng bậc 1 là $(a^3/r^2)\,\mathbf{g}\cdot\hat{\mathbf{r}}$ với $\mathbf{g} = (g_1^1, h_1^1, g_1^0)$, và vectơ đơn vị hướng tới đầu bắc của trục là $-\mathbf{g}/B_0$, có phần $z$ bằng $\sin\lambda_\mathrm{p}$. Một điểm trên xích đạo của lưỡng cực có $\sin\lambda_\mathrm{m} = 0$ trong @eq:crv-magnetic-latitude. Hãy giải ra $\tan\lambda$, rồi xem $\cos(\varphi - \varphi_\mathrm{p})$ bằng bao nhiêu thì $\tan\lambda$ lớn nhất.
:::

::: solution exr:crv-dip-go
(a) Vào đầu năm 2027, $g_1^0 = -29351{,}8 + 2 \times 12{,}0 = \qty{-29327.8}{nT}$, $g_1^1 = -1410{,}8 + 2 \times 9{,}7 = \qty{-1391.4}{nT}$ và $h_1^1 = 4545{,}4 - 2 \times 21{,}5 = \qty{4502.4}{nT}$. Khi đó $B_0 = |\mathbf{g}| = \qty{29704.0}{nT}$, và $-\mathbf{g}/B_0 = (0{,}04684; -0{,}15158; 0{,}98734)$ cho $\lambda_\mathrm{p} = 80{,}87^\circ$ và $\varphi_\mathrm{p} = -72{,}83^\circ$. Với $\sin\lambda_\mathrm{m} = 0$, từ @eq:crv-magnetic-latitude ta được $\tan\lambda = -\cos(\varphi - \varphi_\mathrm{p})\cot\lambda_\mathrm{p}$. Giá trị này lớn nhất khi $\cos(\varphi - \varphi_\mathrm{p}) = -1$, tại $\varphi = \varphi_\mathrm{p} + 180^\circ = 107{,}17^\circ$ Đ, với $\tan\lambda = \cot\lambda_\mathrm{p}$, nên $\lambda = 90^\circ - \lambda_\mathrm{p} = 9{,}13^\circ$ B. Chương trình chạy qua 36 vĩ độ từ $-87{,}5^\circ$ đến $87{,}5^\circ$ và 72 kinh độ từ $-177{,}5^\circ$ đến $177{,}5^\circ$, và tính $\lambda_\mathrm{m}$ rồi $I$ tại mỗi điểm.

(b) Hai giá trị khác nhau nhiều nhất tại $2{,}5^\circ$ N, $17{,}5^\circ$ T, trên Đại Tây Dương phía tây châu Phi, nơi mô hình cho $-34{,}00^\circ$ và quy tắc cho $5{,}39^\circ$. Ở đó xích đạo từ khuynh uốn về phía bắc tới khoảng $12^\circ$ B, trong khi xích đạo của lưỡng cực nằm gần $5^\circ$ N, nên điểm nằm giữa hai đường. Mô hình dùng elipxoit còn quy tắc dùng mặt cầu. Vì thế mỗi hiệu có thể lệch thêm tới khoảng $0{,}4^\circ$, như tại Hà Nội trong @ex:crv-field-hanoi, nhưng ô tìm được vẫn không đổi.

(c) Quy tắc cho sai dấu ở 65 trong 2592 ô, 3,9 phần trăm diện tích địa cầu, tất cả đều nằm giữa hai đường của @fig:crv-dip-map. Nó lệch hơn $10^\circ$ trên 21,5 phần trăm. (d) Đường $I = 0$ của quy tắc là đường lượn sóng đều, vẽ nét đứt trên bản đồ. Đường của mô hình uốn lượn quanh đường đó, và ở Tây Phi lệch tới khoảng $17^\circ$.
:::

::: answer exr:crv-lab-offset
(a) $H = \qty{19.50}{\mu T}$, $Z = \qty{45.10}{\mu T}$ và $I = 66{,}62^\circ$. (b) $o_y = \qty{3.60}{\mu T}$ và $o_z = \qty{2.80}{\mu T}$. (c) Có, trong phạm vi một nửa sai số. (d) $61{,}36^\circ$, vì các độ lệch không triệt tiêu.
:::

::: solution exr:crv-lab-offset
(a) $H = (23{,}1 + 15{,}9)/2 = \qty{19.50}{\mu T}$ và $Z = (47{,}9 + 42{,}3)/2 = \qty{45.10}{\mu T}$, nên $I = \arctan(45{,}10/19{,}50) = 66{,}62^\circ$.

(b) $o_y = (23{,}1 - 15{,}9)/2 = \qty{3.60}{\mu T}$ và $o_z = (-42{,}3 + 47{,}9)/2 = \qty{2.80}{\mu T}$.

(c) Mỗi phần bằng một nửa hiệu của hai giá trị trung bình, nên $\sigma_H = \sigma_Z = \sqrt{0{,}2^2 + 0{,}2^2}/2 = \qty{0.14}{\mu T}$, và với $F = \qty{49.14}{\mu T}$ công thức của bài thực hành cho $\sigma_I = \sigma_H/F = 0{,}0029$, tức là $0{,}165^\circ$. Các hiệu so với mô hình là \qty{-0.05}{\mu T} ở $H$, \qty{0.02}{\mu T} ở $Z$ và $0{,}07^\circ$ ở $I$, tất cả đều nhỏ hơn một nửa sai số. Chỗ đo khớp với mô hình.

(d) Nếu chỉ dùng vị trí A, điện thoại đọc $H + o_y = \qty{23.1}{\mu T}$ dọc theo $y$ và $-Z + o_z = \qty{-42.3}{\mu T}$ dọc theo $z$. Nếu coi hai số này là $H$ và $Z$, ta được $\arctan(42{,}3/23{,}1) = 61{,}36^\circ$, thấp hơn $5{,}3^\circ$: độ lệch cộng thêm \qty{3.6}{\mu T} vào $H$ và bớt \qty{2.8}{\mu T} khỏi $Z$. Ứng dụng dựa vào phép hiệu chỉnh của điện thoại để khử độ lệch. Xoay điện thoại thì khử được cả phần mà phép hiệu chỉnh còn để sót.
:::

::: answer exr:crv-lab-iron
(a) \qty{1.18}{\mu T}, hướng về phía bắc và lên trên, $55{,}0^\circ$ trên phương ngang. (b) \qty{1.19}{m}; \qty{0.032}{\mu T}. (c) Khoảng \qty{0.75}{m}. (d) Không.
:::

::: solution exr:crv-lab-iron
(a) Trường phụ thêm có \qty{0.68}{\mu T} về phía bắc và, vì $Z$ tính theo chiều hướng xuống, \qty{0.97}{\mu T} hướng lên. Độ lớn của nó là $\sqrt{0{,}68^2 + 0{,}97^2} = \qty{1.18}{\mu T}$, ở góc $\arctan(0{,}97/0{,}68) = 55{,}0^\circ$ trên phương ngang về phía bắc. Bài thực hành không đo phần hướng về phía đông.

(b) $B = \qty{4.0}{\mu T}\,(0{,}50\ \mathrm{m}/r)^3$ bằng \qty{0.3}{\mu T} tại $r = \qty{0.50}{m} \times (4{,}0/0{,}3)^{1/3} = \qty{0.50}{m} \times 2{,}371 = \qty{1.19}{m}$. Tại \qty{2.5}{m} nó bằng $\qty{4.0}{\mu T} \times 0{,}2^3 = \qty{0.032}{\mu T}$, nhỏ hơn mười lần so với các sai số. Đây là lí do của quy tắc \qty{1}{m} ở bước 3 của bài thực hành, và của chỗ thứ hai.

(c) $r = \qty{0.50}{m} \times (4{,}0/1{,}18)^{1/3} = \qty{0.50}{m} \times 1{,}500 = \qty{0.75}{m}$.

(d) Không. Trường của vỏ Trái Đất nhiều nhất là vài trăm nanôtesla, nhỏ hơn \qty{1.18}{\mu T}, và nó thay đổi trên những khoảng cách cỡ kilômét, nên ở hai chỗ cách nhau \qty{2}{m}, trường của vỏ là như nhau. Nếu hai chỗ cho kết quả khác nhau, nguyên nhân phải là một vật ở gần một trong hai chỗ.
:::
