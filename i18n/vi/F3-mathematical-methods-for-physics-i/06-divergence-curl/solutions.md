---
title: Lời giải
source: content/F3-mathematical-methods-for-physics-i/06-divergence-curl/solutions.md
source_hash: "78d7d21a"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dvc-ready
1. $\partial f/\partial x = 2xy$ và $\partial f/\partial y = x^2 + 3$.
2. Các mũi tên là $\hat{\mathbf{y}}$ tại $(1, 0)$, $-\hat{\mathbf{x}}$ tại $(0, 1)$, $-\hat{\mathbf{y}}$ tại $(-1, 0)$ và $\hat{\mathbf{x}}$ tại $(0, -1)$. Dòng chảy đi quanh gốc tọa độ ngược chiều kim đồng hồ.
3. $\hat{\mathbf{x}} \times \hat{\mathbf{y}} = \hat{\mathbf{z}}$ và $\hat{\mathbf{z}} \times \hat{\mathbf{x}} = \hat{\mathbf{y}}$.
4. $v = \omega r = (\qty{3.5}{rad/s})(\qty{0.10}{m}) = \qty{0.35}{m/s}$.
5. \qty{12}{L} trong một phút. Tốc độ trung bình là $(\qty{2.0e-4}{m^3/s})/(\qty{2.0e-4}{m^2}) = \qty{1.0}{m/s}$.
:::

::: answer chk:dvc-sources
1. $\nabla \cdot \mathbf{v} = 2 - 1 + 3 = 4$, theo đơn vị của $\mathbf{v}$ trên mét. Nó khác không, nên đó không phải là một dòng nước không có nguồn.
2. $\nabla \cdot \mathbf{v} = y + z + x = 6$ tại $(1, 2, 3)$.
3. $v = Q/(2\pi h r) = (\qty{1.0e-4}{m^3/s})/\bigl(2\pi(\qty{5.0e-3}{m})(\qty{0.20}{m})\bigr) = \qty{0.0159}{m/s}$. Toàn bộ $Q$, \qty{0.10}{L} mỗi giây, đi qua đường tròn.
4. $v_x = ky$ không thay đổi dọc theo $x$, và $v_y = v_z = 0$, nên mọi số hạng của @eq:dvc-div bằng không. Tốc độ thay đổi theo phương vuông góc với dòng chảy, không phải dọc theo dòng chảy.
:::

::: answer chk:dvc-turning
1. $(\nabla \times \mathbf{v})_z = 5 - 3 = 2$, theo đơn vị của $\mathbf{v}$ trên mét. Rôta hướng lên, nên bánh xe quay ngược chiều kim đồng hồ, nhìn từ trên xuống, với tốc độ góc bằng một nửa rôta, 1 radian trên một đơn vị thời gian.
2. $\nabla \times \mathbf{v} = (x - x)\,\hat{\mathbf{x}} + (y - y)\,\hat{\mathbf{y}} + (z - z)\,\hat{\mathbf{z}} = \mathbf{0}$.
3. Không. Bánh xe quay với tốc độ góc bằng một nửa thành phần của rôta dọc theo trục bánh xe, và thành phần dọc theo $\hat{\mathbf{x}}$ bằng không.
4. $(\qty{6.0e-5}{m^2/s})/(\qty{0.020}{m})^2 = \qty{0.15}{s^{-1}}$.
:::

::: answer chk:dvc-examples
1. $\nabla \cdot \mathbf{v} = 2c$ và $(\nabla \times \mathbf{v})_z = 2\Omega$. Các đường dòng là những đường xoắn ốc cuộn ra từ tâm, ngược chiều kim đồng hồ khi $\Omega > 0$ và $c > 0$.
2. $v = \Gamma/(2\pi r) = (\qty{0.0126}{m^2/s})/(2\pi \cdot \qty{0.060}{m}) = \qty{0.0334}{m/s}$. Hình vuông không bao quanh trục, và rôta bằng không trên toàn bộ nó, nên lưu số quanh nó bằng không.
3. Dòng xoáy có đường dòng cong và không có rôta. Dòng trượt có đường dòng thẳng và có rôta.
:::

::: answer chk:dvc-physics-fields
1. Với $G = \const{G}$, $\nabla \cdot \mathbf{g} = -4\pi G\rho = -4\pi G\,(\qty{3000}{kg/m^3}) = \qty{-2.516e-6}{s^{-2}}$.
2. $J = (\qty{2.0}{A})/\bigl(\pi(\qty{5.0e-4}{m})^2\bigr) = \qty{2.546e6}{A/m^2}$, và $\mu_0 J = \qty{3.20}{T/m}$, dọc theo dòng điện.
3. Không. Divergence có ba số hạng, và sự giảm của $B_z$ dọc theo trục là một trong số đó. Các đường sức tỏa ra hai bên, và hai số hạng theo phương ngang triệt tiêu nó: ở ngoài nam châm divergence bằng không.
:::

::: answer chk:dvc-identities
1. $(\nabla \times \mathbf{F})_x = \partial(x + y)/\partial y - \partial(x + z)/\partial z = 1 - 1 = 0$, và tương tự, hai thành phần kia bằng không. Một thế năng là $U = -(xy + yz + zx)$, cộng một hằng số bất kì.
2. $\nabla^2(x^2 - y^2) = 2 - 2 = 0$ và $\nabla^2(x^2 + y^2) = 4$. Chỉ $x^2 - y^2$ có thể là nhiệt độ của một tấm phẳng ở trạng thái dừng, khi không có nhiệt sinh ra bên trong.
3. Không. Divergence của một rôta bằng không ở mọi nơi, theo @eq:dvc-div-curl, còn $2x$ thì không.
:::

::: answer chk:dvc-grids
1. $(\qty{30}{\mu T} - \qty{26}{\mu T})/(\qty{0.040}{m}) + (\qty{14}{\mu T} - \qty{16}{\mu T})/(\qty{0.040}{m}) = \qty{100}{\mu T/m} - \qty{50}{\mu T/m} = \qty{50}{\mu T/m}$.
2. Sai số giảm theo bình phương của bước, nên khi bước nhỏ đi bốn lần, sai số nhỏ đi 16 lần.
3. Chuyển động quay theo chiều kim đồng hồ nhìn từ trên xuống là một độ xoáy tương đối âm. Ở Nam Bán Cầu $\sin\varphi < 0$, nên $f$ cũng âm: xoáy quay cùng chiều với Trái Đất bên dưới nó, và số Rossby của nó dương.
:::

## Bài tập

::: answer exr:dvc-predict-check
(a) \qty{1.2}{m/s}, \qty{0.318}{m/s}, \qty{0.50}{m/s}. (b) Divergence bằng không trong cả ba dòng. Rôta là \qty{0.20}{s^{-1}} trong dòng (a), bằng không trong dòng (b) và \qty{1.0}{s^{-1}} trong dòng (c). (c) Dòng (a): ngược chiều kim đồng hồ với \qty{0.10}{rad/s}; dòng (b): không quay; dòng (c): ngược chiều kim đồng hồ với \qty{0.50}{rad/s}.
:::

::: solution exr:dvc-predict-check
(a) Trong dòng (a), $v = u_0 + sx = \qty{1.0}{m/s} + (\qty{0.20}{s^{-1}})(\qty{1.0}{m}) = \qty{1.2}{m/s}$. Trong dòng (b), $v = \Gamma/(2\pi r) = (\qty{2.0}{m^2/s})/(2\pi \cdot \qty{1.0}{m}) = \qty{0.318}{m/s}$. Trong dòng (c), $v = \Omega r = \qty{0.50}{m/s}$.

(b) Trong dòng (a), $v_y$ chỉ phụ thuộc vào $x$, nên $\nabla \cdot \mathbf{v} = \partial v_y/\partial y = 0$ và $(\nabla \times \mathbf{v})_z = \partial v_y/\partial x = s = \qty{0.20}{s^{-1}}$. Trong dòng (b), cả hai bằng không ở ngoài trục, như @sec:dvc-examples chỉ ra. Trong dòng (c), theo @ex:dvc-rigid, divergence bằng không và rôta là $2\Omega = \qty{1.0}{s^{-1}}$.

(c) Theo @eq:dvc-paddle, bánh xe quay với tốc độ góc bằng một nửa rôta. Trong dòng (a), \qty{0.10}{rad/s} ngược chiều kim đồng hồ: nước ở bên phải bánh xe đi lên nhanh hơn ở bên trái. Trong dòng (b), bánh xe đi quanh tâm mà không quay. Trong dòng (c), nó quay ngược chiều kim đồng hồ với \qty{0.50}{rad/s}, một vòng sau mỗi lần đi quanh tâm. Vậy dòng chảy thẳng làm bánh xe quay, còn một trong hai dòng chảy cong thì không.
:::

::: answer exr:dvc-div-practice
(a) 12. (b) 0. (c) $2e^x\cos y$, bằng 2 tại gốc tọa độ. (d) $2/r$.
:::

::: solution exr:dvc-div-practice
(a) $\nabla \cdot \mathbf{v} = 2x + 2y + 2z = 2 + 4 + 6 = 12$ tại $(1, 2, 3)$.

(b) $\partial y/\partial x + \partial(-x)/\partial y = 0$. Đây là một chuyển động quay như vật rắn, theo chiều kim đồng hồ.

(c) $\partial(e^x\cos y)/\partial x = e^x\cos y$ và $\partial(e^x\sin y)/\partial y = e^x\cos y$, nên $\nabla \cdot \mathbf{v} = 2e^x\cos y$, và bằng 2 tại gốc tọa độ.

(d) $\partial(x/r)/\partial x = 1/r - x \cdot x/r^3$, theo quy tắc đạo hàm của thương với $\partial r/\partial x = x/r$. Ba số hạng cộng lại bằng $3/r - (x^2 + y^2 + z^2)/r^3 = 3/r - 1/r = 2/r$. Mọi mũi tên đều có độ dài 1, vậy mà trường vẫn có nguồn ở mọi nơi: thông lượng ra khỏi một mặt cầu bán kính $r$ là $4\pi r^2$, tăng theo $r$.
:::

::: answer exr:dvc-curl-practice
(a) $-(x^2 + y^2)\,\hat{\mathbf{z}}$, chỉ bằng không tại gốc tọa độ. (b) $\hat{\mathbf{x}} + \hat{\mathbf{y}} + \hat{\mathbf{z}}$. (c) $2y\,\hat{\mathbf{x}} - 2x\,\hat{\mathbf{y}}$, bằng $-2\,\hat{\mathbf{y}}$ tại $(1, 0, 0)$.
:::

::: solution exr:dvc-curl-practice
(a) $(\nabla \times \mathbf{v})_z = \partial(-xy^2)/\partial x - \partial(x^2 y)/\partial y = -y^2 - x^2$. Nó chỉ bằng không tại $x = y = 0$, và âm ở những nơi khác: dòng chảy quay theo chiều kim đồng hồ.

(b) Theo @eq:dvc-curl, thành phần $x$ là $\partial y/\partial y - \partial x/\partial z = 1$, thành phần $y$ là $\partial z/\partial z - \partial y/\partial x = 1$, và thành phần $z$ là $\partial x/\partial x - \partial z/\partial y = 1$.

(c) Chỉ $v_z$ khác không, nên rôta là $(\partial v_z/\partial y)\,\hat{\mathbf{x}} - (\partial v_z/\partial x)\,\hat{\mathbf{y}} = 2y\,\hat{\mathbf{x}} - 2x\,\hat{\mathbf{y}}$. Tại $(1, 0, 0)$ nó là $-2\,\hat{\mathbf{y}}$. Đặt ở đó một bánh xe cánh gạt có trục dọc theo $y$. Dòng chảy nhanh hơn ở phía có $x$ lớn hơn, nên bánh xe quay theo chiều kim đồng hồ khi nhìn từ phía $y$ dương, đúng như dấu cho biết.
:::

::: answer exr:dvc-wall-flow
(a) Cả hai bằng không. (c) Bề rộng tăng mười lần trong \qty{4.61}{s}. (d) Không.
:::

::: solution exr:dvc-wall-flow
(a) $\nabla \cdot \mathbf{v} = a - a = 0$, và $(\nabla \times \mathbf{v})_z = \partial(-ay)/\partial x - \partial(ax)/\partial y = 0$.

(b) Một đường dòng có độ dốc $\mathrm{d}y/\mathrm{d}x = v_y/v_x = -y/x$. Các đường cong $xy = C$ có $x\,\mathrm{d}y + y\,\mathrm{d}x = 0$, cùng độ dốc đó. Chúng là các hyperbol. Hai trục là các đường dòng đi qua điểm tia nước rơi xuống.

(c) Hai cạnh tại $x$ và $x + \Delta x$ chuyển động với $ax$ và $a(x + \Delta x)$, nên bề rộng tăng với tốc độ $\mathrm{d}(\Delta x)/\mathrm{d}t = a\,\Delta x$, và $\Delta x = \Delta x_0 e^{at}$. Tương tự, $\Delta y = \Delta y_0 e^{-at}$, nên diện tích $\Delta x\,\Delta y$ không đổi, đúng như khi divergence bằng không. Bề rộng tăng mười lần khi $e^{at} = 10$, tại $t = \ln 10/a = \qty{4.61}{s}$.

(d) Không: rôta bằng không. Ô nước bị kéo giãn thành một hình chữ nhật dài và hẹp, nhưng các cạnh của nó vẫn dọc theo các trục.
:::

::: answer exr:dvc-loop-circulation
(a) $2a(x + y)\,\hat{\mathbf{z}}$. (b) $2aL^3 = \qty{0.050}{m^2/s}$. (c) Bằng nhau.
:::

::: solution exr:dvc-loop-circulation
(a) $(\nabla \times \mathbf{v})_z = \partial(ax^2)/\partial x - \partial(-ay^2)/\partial y = 2ax + 2ay$.

(b) Trên cạnh dưới, $y = 0$, $v_x = 0$, và cạnh này không đóng góp gì. Trên cạnh phải, $x = L$, $v_y = aL^2$ dọc theo cả cạnh, đóng góp $aL^2 \cdot L = aL^3$. Trên cạnh trên, $y = L$, bước dọc theo $-\hat{\mathbf{x}}$ và $v_x = -aL^2$, đóng góp $(-aL^2)(-L) = aL^3$. Trên cạnh trái, $x = 0$, $v_y = 0$. Lưu số là $2aL^3 = 2(\qty{0.20}{m^{-1} s^{-1}})(\qty{0.50}{m})^3 = \qty{0.050}{m^2/s}$.

(c) Tại tâm $(L/2, L/2)$ rôta là $2a(L/2 + L/2) = 2aL$. Nhân với diện tích $L^2$, ta được $2aL^3$, đúng bằng lưu số. Rôta tăng tỉ lệ với $x + y$, nên giá trị trung bình của nó trên hình vuông bằng giá trị tại tâm, với mọi kích thước của hình vuông. Với phần lớn các trường khác, hai giá trị chỉ trùng nhau trong giới hạn hình vuông nhỏ.
:::

::: answer exr:dvc-sector
(a) Bằng không. (b) $\Omega\,\Delta\theta\,(r_2^2 - r_1^2)$, bằng $2\Omega$ nhân với diện tích $\tfrac12\Delta\theta\,(r_2^2 - r_1^2)$. (c) Dòng xoáy không có rôta bên trong vòng kín; chuyển động quay như vật rắn có rôta $2\Omega$.
:::

::: solution exr:dvc-sector
(a) Trên hai đoạn bán kính, dòng chảy vuông góc với đường đi, và $\mathbf{v} \cdot \mathrm{d}\mathbf{l} = 0$. Trên cung ngoài, đi ngược chiều kim đồng hồ, tốc độ là $\Gamma/(2\pi r_2)$ dọc theo đường đi trên độ dài $r_2\,\Delta\theta$, đóng góp $\Gamma\,\Delta\theta/(2\pi)$. Trên cung trong, đi theo chiều kim đồng hồ, nó đóng góp $-\Gamma\,\Delta\theta/(2\pi)$. Lưu số bằng không, với mọi $r_1$, $r_2$ và $\Delta\theta$.

(b) Bây giờ các cung đóng góp $\Omega r_2 \cdot r_2\,\Delta\theta$ và $-\Omega r_1 \cdot r_1\,\Delta\theta$, nên lưu số là $\Omega\,\Delta\theta\,(r_2^2 - r_1^2)$. Diện tích giữa hai cung là $\tfrac12\Delta\theta\,(r_2^2 - r_1^2)$, và lưu số bằng $2\Omega$ nhân với nó.

(c) Cho vòng kín co lại về một điểm. Lưu số trên một đơn vị diện tích bằng không với dòng xoáy và bằng $2\Omega$ với chuyển động quay như vật rắn, tại mọi điểm mà vòng kín có thể vây quanh mà không bao quanh trục. Đây chính là các rôta của @sec:dvc-examples, và bạn tìm được chúng mà không cần lấy đạo hàm.
:::

::: answer exr:dvc-tornado
(a) \qty{1.2}{rad/s}, \qty{2.4}{s^{-1}} và \qty{5.24}{s}. (b) \qty{1.885e4}{m^2/s}. (c) \qty{6.0}{m/s}, với rôta bằng không.
:::

::: solution exr:dvc-tornado
(a) Lõi quay như một vật rắn với $\Omega = v/a = (\qty{60}{m/s})/(\qty{50}{m}) = \qty{1.2}{rad/s}$. Rôta bên trong là $2\Omega = \qty{2.4}{s^{-1}}$, và mảnh vụn trong lõi đi một vòng trong $2\pi/\Omega = \qty{5.24}{s}$.

(b) Quanh mép lõi, $\Gamma = 2\pi a v = 2\pi(\qty{50}{m})(\qty{60}{m/s}) = \qty{1.885e4}{m^2/s}$, và cũng vậy quanh mọi đường tròn lớn hơn, vì bên ngoài lõi không có rôta.

(c) Bên ngoài lõi $v = \Gamma/(2\pi r)$, nên ở khoảng cách mười lần bán kính lõi gió yếu hơn mười lần, \qty{6.0}{m/s}, và rôta bằng không.
:::

::: answer exr:dvc-charged-ball
(a) \qty{1.910e-5}{C/m^3}. (b) $\rho/\varepsilon_0 = \qty{2.157e6}{V/m^2}$. (c) \qty{3.595e4}{V/m}, cả hai cách cho cùng kết quả.
:::

::: solution exr:dvc-charged-ball
(a) $\rho = Q/(\tfrac43\pi R^3) = (\qty{1.0e-8}{C})/(\qty{5.236e-4}{m^3}) = \qty{1.910e-5}{C/m^3}$.

(b) $\mathbf{E} = c\,\mathbf{r}$ với $c = \rho/(3\varepsilon_0)$, theo @ex:dvc-cloud có divergence $3c = \rho/\varepsilon_0 = \qty{2.157e6}{V/m^2}$. Điện tích là nguồn của trường, như khối lượng là giếng của trường hấp dẫn trong @eq:dvc-div-g.

(c) Tại $r = R$, $E = \rho R/(3\varepsilon_0) = (\qty{2.157e6}{V/m^2})(\qty{0.050}{m})/3 = \qty{3.595e4}{V/m}$. Trường của một điện tích điểm, $Q/(4\pi\varepsilon_0 R^2)$ với $Q = \qty{1.0e-8}{C}$ và $R = \qty{0.050}{m}$, cũng cho \qty{3.595e4}{V/m}: hai giá trị trùng nhau tại bề mặt.
:::

::: answer exr:dvc-coax
(a) Trong lõi dẫn: \qty{3.95}{T/m}, theo chiều dòng điện của lõi; giữa hai vật dẫn: bằng không; trong ống: \qty{0.808}{T/m}, ngược chiều dòng điện của lõi; bên ngoài: bằng không. (b) \qty{0.40}{mT}.
:::

::: solution exr:dvc-coax
(a) Trong lõi dẫn, $J = I/(\pi a^2)$ và $|\nabla \times \mathbf{B}| = \mu_0 I/(\pi a^2) = \qty{3.95}{T/m}$, hướng ra khỏi trang giấy. Giữa hai vật dẫn và bên ngoài cáp không có dòng điện, và rôta bằng không. Trong ống, $J = I/\bigl(\pi(c^2 - b^2)\bigr)$ hướng vào trang giấy, và rôta là $\mu_0 J = \qty{0.808}{T/m}$, hướng vào trang giấy.

(b) Ở \qty{1.0}{mm}, đường tròn bao quanh toàn bộ dòng điện của lõi dẫn, và $B = \mu_0 I/(2\pi r) = \qty{0.40}{mT}$, theo @eq:dvc-wire-outside.

(c) Một đường tròn vẽ quanh cả cáp bao quanh dòng điện $I$ đi ra và dòng điện $I$ đi vào, nên dòng điện tổng cộng bằng không. Trường bên ngoài đi quanh trục theo các đường tròn và có cùng độ lớn trên khắp một đường tròn, nên lưu số của nó là $2\pi r B$. Với trường của riêng mỗi vật dẫn, lưu số bằng $\mu_0$ nhân với dòng điện của nó, và tổng bằng không, nên $B = 0$. Một cáp đồng trục giữ trường của nó ở bên trong.
:::

::: answer exr:dvc-identities-check
(a) $\nabla f = 2xyz^3\,\hat{\mathbf{x}} + x^2 z^3\,\hat{\mathbf{y}} + 3x^2 y z^2\,\hat{\mathbf{z}}$, với rôta bằng không. (b) $\nabla \times \mathbf{A} = -y\,\hat{\mathbf{x}} - z\,\hat{\mathbf{y}} - x\,\hat{\mathbf{z}}$, với divergence bằng không. (c) $2yz^3 + 6x^2 yz$.
:::

::: solution exr:dvc-identities-check
(a) Các thành phần của rôta của $\nabla f$ là $\partial(3x^2yz^2)/\partial y - \partial(x^2z^3)/\partial z = 3x^2z^2 - 3x^2z^2 = 0$, rồi $\partial(2xyz^3)/\partial z - \partial(3x^2yz^2)/\partial x = 6xyz^2 - 6xyz^2 = 0$, và $\partial(x^2z^3)/\partial x - \partial(2xyz^3)/\partial y = 2xz^3 - 2xz^3 = 0$.

(b) $(\nabla \times \mathbf{A})_x = \partial(zx)/\partial y - \partial(yz)/\partial z = -y$, $(\nabla \times \mathbf{A})_y = \partial(xy)/\partial z - \partial(zx)/\partial x = -z$, và $(\nabla \times \mathbf{A})_z = \partial(yz)/\partial x - \partial(xy)/\partial y = -x$. Mỗi thành phần không phụ thuộc vào tọa độ của chính nó, nên divergence là $0 + 0 + 0$.

(c) $\nabla^2 f = \partial^2 f/\partial x^2 + \partial^2 f/\partial y^2 + \partial^2 f/\partial z^2 = 2yz^3 + 0 + 6x^2yz$.
:::

::: answer exr:dvc-vortex-force
(b) $2\pi k = \qty{1.257}{J}$ với cả hai vòng dây. (d) $U = -k\arctan(y/x)$, cộng một hằng số.
:::

::: hint exr:dvc-vortex-force
Lực có dạng của dòng xoáy của @eq:dvc-vortex. Trên một đường tròn bán kính $r$ nó chỉ dọc theo đường tròn với độ lớn $k/r$. Với (d), góc cực $\theta$ có gradient $\hat{\boldsymbol{\theta}}/r$.
:::

::: solution exr:dvc-vortex-force
(a) $\mathbf{F}$ là dòng xoáy của @eq:dvc-vortex với $\Gamma/(2\pi)$ được thay bằng $k$. Rôta của nó là $k\bigl[(y^2 - x^2)/r^4 + (x^2 - y^2)/r^4\bigr] = 0$ với $r \ne 0$, như @sec:dvc-examples đã chỉ ra.

(b) Trên một vòng dây bán kính $r$, lực chỉ dọc theo vòng dây, ngược chiều kim đồng hồ, với độ lớn $k/r$, nên công trong một vòng là $(k/r)(2\pi r) = 2\pi k = \qty{1.257}{J}$, như nhau với cả hai vòng dây. Mỗi vòng, động năng của hạt cườm tăng thêm \qty{1.257}{J}.

(c) Phép thử của @sec:dvc-identities chỉ đúng theo một chiều: một lực có thế năng thì không có rôta. Chiều ngược lại cần một miền trong đó mọi vòng kín có thể co lại về một điểm. Lực không được xác định tại gốc tọa độ, và miền gồm mọi điểm khác có một lỗ ở đó: một vòng dây quanh gốc tọa độ không thể co lại về một điểm mà không cắt qua nó. Vậy rôta bằng không ở ngoài gốc tọa độ không làm $\mathbf{F}$ thành một gradient ở đó, và công trên vòng dây không nhất thiết bằng không. Công như nhau với hai vòng dây bất kì quanh gốc tọa độ, vì ở giữa hai vòng dây rôta bằng không.

(d) Trong nửa mặt phẳng $x > 0$ mọi vòng kín có thể co lại về một điểm, nên tồn tại một thế năng. Góc cực $\theta = \arctan(y/x)$ có $\nabla\theta = (-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}})/r^2$, nên $\mathbf{F} = k\,\nabla\theta$ và $U = -k\theta = -k\arctan(y/x)$, cộng một hằng số. Đi quanh cả gốc tọa độ, $\theta$ tăng $2\pi$ và không trở về giá trị ban đầu, nên ở đó $U$ không thể là một hàm đơn trị.
:::

::: answer exr:dvc-plate
(a) $\nabla^2 T = 0$; \qty{51.5}{°C}, và trung bình của các điểm lân cận bằng giá trị đó. (b) \qty{-2000}{K/m^2}; \qty{1.0e5}{W/m^3}, đó là công suất trên một đơn vị thể tích. (c) Tấm thứ hai.
:::

::: solution exr:dvc-plate
(a) $\nabla^2 T = 2a - 2a = 0$. Tại điểm đó, $T = \qty{50}{°C} + (\qty{200}{K/m^2})\bigl((\qty{0.10}{m})^2 - (\qty{0.05}{m})^2\bigr) = \qty{51.5}{°C}$. Các điểm lân cận tại $x \pm h$ thêm $2ah^2$ vào tổng của hai điểm, và các điểm lân cận tại $y \pm h$ thêm $-2ah^2$. Vậy trung bình của bốn điểm là \qty{51.5}{°C}, bằng giá trị tại điểm đó. Ở đây kết quả này đúng chính xác, vì nhiệt độ không có các số hạng bậc cao hơn.

(b) $\nabla^2 T = -2b - 2b = -4b = \qty{-2000}{K/m^2}$. Dòng nhiệt có $\nabla \cdot \mathbf{q} = -\lambda\nabla^2 T = (\qty{50}{W/(m K)})(\qty{2000}{K/m^2}) = \qty{1.0e5}{W/m^3}$. Ở trạng thái dừng, nhiệt ra khỏi mỗi hộp nhỏ trong mỗi giây phải được sinh ra bên trong hộp, nên dòng điện tạo ra \qty{1.0e5}{W/m^3}: divergence của $\mathbf{q}$ là mật độ nguồn nhiệt.

(c) Tấm thứ hai nóng nhất tại tâm, nơi nhiệt được sinh ra. Tấm thứ nhất có toán tử Laplace bằng không, nên mỗi giá trị là trung bình của các điểm lân cận, và điểm nóng nhất của nó nằm trên mép.
:::

::: answer exr:dvc-grid-step
(a) $kh = 0{,}0775$. (b) \qty{1.23}{km}. (c) Lưới OSCAR có các bước khoảng \qty{30}{km}, lớn hơn 24 lần.
:::

::: solution exr:dvc-grid-step
(a) Sai số là $(kh)^2/6 = 0{,}001$, nên $kh = \sqrt{0{,}006} = 0{,}0775$.

(b) $k = 2\pi/(\qty{100}{km})$, nên $h = 0{,}0775/k = 0{,}0775 \times (\qty{100}{km})/(2\pi) = \qty{1.23}{km}$.

(c) Tại xoáy, các bước OSCAR là \qty{29.9}{km} và \qty{37.1}{km}, lớn hơn khoảng 24 và 30 lần. Với $kh = 1{,}88$ cho bước \qty{29.9}{km}, rôta tính được của trường thử sẽ thấp hơn quá một nửa: một lưới có bước đó không phân giải được các xoáy rộng \qty{100}{km}, chỉ phân giải được các xoáy lớn hơn.
:::

::: answer exr:dvc-grid-wind
(a) $\nabla \cdot \mathbf{v} = \qty{-9.0e-5}{s^{-1}}$ và $(\nabla \times \mathbf{v})_z = \qty{2.2e-4}{s^{-1}}$. (b) Ngược chiều kim đồng hồ, một vùng áp thấp. (c) \qty{0.090}{m/s}.
:::

::: solution exr:dvc-grid-wind
(a) Với $2\Delta x = 2\Delta y = \qty{100}{km}$, theo @eq:dvc-central,
$$ \nabla \cdot \mathbf{v} \approx \frac{(-2.0 - 3.0) + (-1.5 - 2.5)}{\qty{1.0e5}{m}}\ \mathrm{m/s} = \qty{-9.0e-5}{s^{-1}} , \qquad (\nabla \times \mathbf{v})_z \approx \frac{(6.0 + 5.0) - (-6.0 - 5.0)}{\qty{1.0e5}{m}}\ \mathrm{m/s} = \qty{2.2e-4}{s^{-1}} . $$
(b) Rôta dương, nên không khí quay ngược chiều kim đồng hồ, nhìn từ trên xuống. Ở Bắc Bán Cầu, không khí quay theo chiều đó quanh một vùng áp thấp, và không khí chảy vào vùng đó, đúng như divergence âm cho biết.

(c) Với divergence đầy đủ bằng không, $\partial w/\partial z = -\nabla \cdot \mathbf{v} = \qty{9.0e-5}{s^{-1}}$, nên ở \qty{1.0}{km} không khí đi lên với $(\qty{9.0e-5}{s^{-1}})(\qty{1000}{m}) = \qty{0.090}{m/s}$. Không khí đi lên thì lạnh đi, và hơi nước trong đó tạo thành mây: vùng áp thấp thường có mây và mưa.
:::

::: answer exr:dvc-ocean-ring
(a) $v_\mathrm{E} = \qty{-0.4989}{m/s}$, $v_\mathrm{W} = \qty{0.6455}{m/s}$, $u_\mathrm{N} = \qty{0.5942}{m/s}$ và $u_\mathrm{S} = \qty{-0.0931}{m/s}$; $\zeta = \qty{-2.952e-5}{s^{-1}}$. (b) Theo chiều kim đồng hồ. (c) $-0{,}313$, và 4,93 ngày.
:::

::: hint exr:dvc-ocean-ring
Các hàng của tệp cách nhau một phần ba độ. Tại vĩ độ $\varphi$, $\Delta x = R\cos\varphi \cdot (\pi/540)$ và $\Delta y = R \cdot (\pi/540)$, với $R = \const{R_E_mean}$.
:::

::: solution exr:dvc-ocean-ring
(a) Các hàng tại $40{,}6667^\circ$ và $40{,}0000^\circ$ vĩ bắc cho $u_\mathrm{N}$ và $u_\mathrm{S}$, và các cột tại $61{,}6667^\circ$ và $62{,}3333^\circ$ kinh tây cho $v_\mathrm{E}$ và $v_\mathrm{W}$, với các giá trị ở trên. Tại $\varphi = 40{,}3333^\circ$, $\Delta x = \qty{28.254}{km}$ và $\Delta y = \qty{37.065}{km}$. Khi đó
$$ \frac{\partial v}{\partial x} \approx \frac{-0.4989 - 0.6455}{\qty{56509}{m}}\ \mathrm{m/s} = \qty{-2.0252e-5}{s^{-1}} , \qquad \frac{\partial u}{\partial y} \approx \frac{0.5942 + 0.0931}{\qty{74130}{m}}\ \mathrm{m/s} = \qty{9.272e-6}{s^{-1}} , $$
và $\zeta = \qty{-2.0252e-5}{s^{-1}} - \qty{9.272e-6}{s^{-1}} = \qty{-2.952e-5}{s^{-1}}$.

(b) Nước chảy về phía nam ở phía đông, về phía bắc ở phía tây, về phía đông ở phía bắc và về phía tây ở phía nam: theo chiều kim đồng hồ, như dấu âm cho biết.

(c) $f = 2\Omega\sin\varphi = 2(\qty{7.2921e-5}{rad/s})(0{,}6472) = \qty{9.439e-5}{s^{-1}}$, nên $\zeta/f = -0{,}313$. Nước quay với $|\zeta|/2 = \qty{1.476e-5}{rad/s}$, mỗi vòng mất \qty{4.26e5}{s}, hay 4,93 ngày.

(d) Xoáy này quay ngược chiều với xoáy ở phía nam dòng chảy, với tốc độ góc gần như nhau: $|\zeta|$ là \qty{2.95e-5}{s^{-1}} ở đây và \qty{3.31e-5}{s^{-1}} ở đó, và cả hai số Rossby đều gần một phần ba. Trên lưới này mỗi xoáy chỉ rộng vài ô, nên cả hai lõi có lẽ quay nhanh hơn các giá trị này.
:::

::: answer exr:dvc-lab-layer
(a) \qty{-9.8}{\mu T/cm} ở lớp mặt bàn và \qty{-8.0}{\mu T/cm} ở lớp khối kê. (b) Nó bỏ sót $\partial B_z/\partial z = \qty{6.90}{\mu T/cm}$.
:::

::: solution exr:dvc-lab-layer
(a) Ở lớp mặt bàn, $\partial B_x/\partial x \approx (36{,}7 - 105{,}7)/(\qty{4.0}{cm}) = \qty{-17.25}{\mu T/cm}$ và $\partial B_y/\partial y \approx (15{,}8 + 14{,}1)/(\qty{4.0}{cm}) = \qty{7.475}{\mu T/cm}$, với tổng \qty{-9.775}{\mu T/cm}. Ở lớp khối kê, $(33{,}5 - 89{,}3)/4{,}0 = -13{,}95$ và $(11{,}8 + 11{,}9)/4{,}0 = 5{,}925$, với tổng \qty{-8.025}{\mu T/cm}. (b) Trường của nam châm không phải là một trường trong mặt phẳng: khi trường yếu dần dọc theo $x$, các đường sức cũng tỏa ra dọc theo $z$, phía trên và phía dưới mặt phẳng của nam châm. Tổng trong mặt phẳng bỏ sót $\partial B_z/\partial z$, mà hai lớp cho là \qty{6.90}{\mu T/cm}. Khi thêm số hạng này, divergence là $(-9{,}775 - 8{,}025)/2 + 6{,}90 = \qty{-2.00}{\mu T/cm}$, phù hợp với giá trị không và với sai số của lưới, trong phạm vi độ bất định. Một bản đồ trong một lớp không thể kiểm tra $\nabla \cdot \mathbf{B} = 0$; nó cần một lớp thứ hai.
:::

::: answer exr:dvc-lab-earth
(a) Chỉ có các mũi tên thay đổi. (b) $\Delta B_x = \qty{-0.19}{\mu T}$ và $\Delta B_y = \qty{-1.92}{\mu T}$; rôta thay đổi \qty{-0.24}{\mu T/cm}, nhỏ hơn độ bất định \qty{0.61}{\mu T/cm} của nó, và divergence thay đổi \qty{-0.02}{\mu T/cm}.
:::

::: solution exr:dvc-lab-earth
(a) Trường của Trái Đất như nhau tại mọi điểm của lưới, nên nó cộng cùng một lượng vào mỗi số đọc và biến mất trong mọi hiệu của @eq:dvc-central. Divergence và rôta không thay đổi. Các mũi tên thì thay đổi, vì khi đó mỗi mũi tên là tổng của trường nam châm và trường Trái Đất, \qty{19.4}{\mu T} trong mặt phẳng. (b) Theo các trục xoay ngược chiều kim đồng hồ một góc $\alpha$, các thành phần là $B_x' = B_x\cos\alpha + B_y\sin\alpha$ và $B_y' = -B_x\sin\alpha + B_y\cos\alpha$. Với $\cos 2{,}0^\circ = 0{,}99939$ và $\sin 2{,}0^\circ = 0{,}034899$, $B_x' = 55{,}066 - 0{,}161 = \qty{54.906}{\mu T}$ và $B_y' = -1{,}923 - 4{,}597 = \qty{-6.520}{\mu T}$: các thay đổi là \qty{-0.19}{\mu T} và \qty{-1.92}{\mu T}. Trường Trái Đất được trừ đi đã đo khi điện thoại nằm thẳng, nên các thay đổi này còn lại trong số đọc. Số đọc tại $(14, 0)$ là điểm lân cận E của $(12, 0)$. Trong rôta của lớp mặt bàn có số hạng $B_{y,\mathrm{E}}/(\qty{4.0}{cm})$, nên rôta của lớp này thay đổi \qty{-0.480}{\mu T/cm}. Rôta của bài thực hành là trung bình của hai lớp, nên chỉ thay đổi \qty{-0.240}{\mu T/cm}, từ 0,76 xuống \qty{0.52}{\mu T/cm}. Giá trị này nhỏ hơn $\sigma_\mathrm{curl} = \qty{0.61}{\mu T/cm}$: nhìn vào kết quả, bạn sẽ không nhận ra một số đọc bị xoay. Trong divergence, phần do $B_x$ thay đổi là $-0{,}194/4{,}0/2 = \qty{-0.024}{\mu T/cm}$. Khi điện thoại bị xoay, thành phần vuông góc với trường thay đổi nhiều nhất, nên rôta bị ảnh hưởng nhiều hơn divergence.
:::

::: answer exr:dvc-lab-step
(a) Tại \qty{1.0}{cm}: 0,37; 2,73; \qty{2.75}{\mu T/cm}; tại \qty{2.0}{cm}: 1,47; 1,36; \qty{2.01}{\mu T/cm}; tại \qty{3.0}{cm}: 3,31; 0,91; \qty{3.43}{\mu T/cm}. (b) $h = \qty{1.74}{cm}$, $E = \qty{1.92}{\mu T/cm}$. (c) $h = \qty{1.38}{cm}$, $E = \qty{1.21}{\mu T/cm}$.
:::

::: hint exr:dvc-lab-step
Cho đạo hàm của $E^2 = a^2h^4 + b^2/h^2$ theo $h$ bằng không. Tại bước tốt nhất, số hạng thứ nhất bằng một nửa số hạng thứ hai.
:::

::: solution exr:dvc-lab-step
(a) Với $b = \sqrt{2{,}5}\times\qty{1.73}{\mu T} = \qty{2.73}{\mu T}$: tại $h = \qty{1.0}{cm}$, $ah^2 = 0{,}37$ và $b/h = 2{,}73$, nên $E = \qty{2.75}{\mu T/cm}$; tại \qty{2.0}{cm}, $1{,}47$ và $1{,}36$, nên $E = \qty{2.01}{\mu T/cm}$; tại \qty{3.0}{cm}, $3{,}31$ và $0{,}91$, nên $E = \qty{3.43}{\mu T/cm}$. (b) $\mathrm{d}E^2/\mathrm{d}h = 4a^2h^3 - 2b^2/h^3 = 0$ cho $h^6 = b^2/(2a^2) = 7{,}45/0{,}271 = 27{,}5$ tính bằng $\unit{cm^6}$, nên $h = \qty{1.74}{cm}$. Tại đó $ah^2 = 1{,}11$ và $b/h = 1{,}57$, và $E = \qty{1.92}{\mu T/cm}$. Bước của bài thực hành, \qty{2.0}{cm}, gần với bước tốt nhất, và sai số tổng chỉ lớn hơn 4 phần trăm; bước \qty{1.0}{cm} sẽ kém hơn, vì nhiễu của các số đọc tăng nhiều hơn phần sai số của lưới giảm đi. (c) Khi $\sigma$ giảm một nửa, $b$ giảm một nửa và $h^6$ giảm bốn lần, nên $h = \qty{1.74}{cm}/4^{1/6} = \qty{1.38}{cm}$. Tại bước tốt nhất $a^2h^4 = b^2/(2h^2)$, nên $E = \sqrt{3/2}\,b/h$, và $E$ được nhân với $0{,}5 \times 4^{1/6} = 0{,}630$, còn \qty{1.21}{\mu T/cm}. Một giá giữ điện thoại, hay trung bình của nhiều lần đặt, có tác dụng hơn mọi cách chọn bước.
:::

::: answer exr:dvc-misc-zero
(a) Divergence \qty{0.40}{s^{-1}}, rôta bằng không. (b) Divergence bằng không, rôta \qty{0.40}{s^{-1}} dọc theo $z$. (c) Cả hai bằng không.
:::

::: solution exr:dvc-misc-zero
(a) $\nabla \cdot \mathbf{v} = \partial(bx)/\partial x = b = \qty{0.40}{s^{-1}}$ tại mọi điểm, kể cả mặt phẳng $x = 0$, nơi dòng chảy bằng không; rôta bằng không, vì $v_x$ chỉ phụ thuộc vào $x$. Trường hợp này bác bỏ quan niệm "ở nơi trường bằng không thì divergence bằng không": dòng chảy tỏa ra từ mặt phẳng về cả hai phía. (b) Divergence là $0 + 0 = 0$, và theo @eq:dvc-curl-z rôta là $\Omega + \Omega = 2\Omega = \qty{0.40}{s^{-1}}$ dọc theo $z$, kể cả trên trục, nơi dòng chảy bằng không. Trường hợp này bác bỏ cùng quan niệm sai đó, đối với rôta. (c) $\nabla \cdot \mathbf{v} = a + a - 2a = 0$, và mỗi thành phần chỉ phụ thuộc vào tọa độ của chính nó, nên rôta bằng không. Dòng chảy đi vào dọc theo $z$ và đi ra dọc theo $x$ và $y$; dọc theo trục $z$ nó yếu dần về phía gốc tọa độ mà vẫn không có divergence, và điều này bác bỏ quan niệm "trường yếu dần thì divergence âm".
:::

::: answer exr:dvc-two-parts
(a) $(1 + p)\,c\,r^{p - 1}$ dọc theo $z$. (b) $p = -1$, dòng xoáy. (c) $2c$, chuyển động quay như vật rắn với $\Omega = c$. (d) $v/R = c\,r$ và $-\partial v/\partial n = 2c\,r$: phần do tốc độ thay đổi lớn gấp đôi phần do độ cong.
:::

::: solution exr:dvc-two-parts
(a) Các đường là những đường tròn cong về bên trái với $R = r$, nên $v/R = c\,r^{p - 1}$. Khoảng cách $n$ về bên trái hướng về phía trục, nên $\partial v/\partial n = -\mathrm{d}v/\mathrm{d}r = -p\,c\,r^{p - 1}$. Theo @eq:dvc-two-parts, rôta là $c\,r^{p - 1} + p\,c\,r^{p - 1} = (1 + p)\,c\,r^{p - 1}$. (b) Nó bằng không với $p = -1$, tốc độ $c/r$ của dòng xoáy @eq:dvc-vortex với $\Gamma = 2\pi c$: hai phần triệt tiêu nhau. (c) Với $p = 1$, tốc độ là $c\,r$, một chuyển động quay như vật rắn với $\Omega = c$, và rôta là $2c$, như @ex:dvc-rigid đã tìm từ các thành phần: hai phần bằng nhau. (d) Với $p = 2$, $v/R = c\,r$ và $-\partial v/\partial n = 2c\,r$, và rôta là $3c\,r$. Kiểm tra bằng @eq:dvc-curl-z: $v_x = -c\,r\,y$ và $v_y = c\,r\,x$ với $r = \sqrt{x^2 + y^2}$, nên $\partial v_y/\partial x = c\,(r + x^2/r)$ và $\partial v_x/\partial y = -c\,(r + y^2/r)$, và rôta là $c\,(2r + r) = 3c\,r$.
:::
