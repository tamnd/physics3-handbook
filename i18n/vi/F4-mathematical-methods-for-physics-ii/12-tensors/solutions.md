---
title: Lời giải
source: content/F4-mathematical-methods-for-physics-ii/12-tensors/solutions.md
source_hash: "d3d6d0d2"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:tns-ready
1. $(2, 1, 0)\times(0, 1, 3) = (1\times 3 - 0\times 1,\ 0\times 0 - 2\times 3,\ 2\times 1 - 1\times 0) = (3, -6, 2)$. Tích vô hướng của nó với hai vectơ ban đầu là $6 - 6 + 0 = 0$ và $0 - 6 + 6 = 0$.
2. $(\cos 30^\circ, \sin 30^\circ) = (0{,}866; 0{,}500)$, và $0{,}866^2 + 0{,}500^2 = 1{,}000$.
3. Các giá trị riêng là $3$ và $1$, với các vectơ riêng $(1, 1)$ và $(1, -1)$. Tích vô hướng của hai vectơ riêng bằng không, nên chúng vuông góc với nhau, như với mọi ma trận đối xứng.
4. $\nabla\times\mathbf{v} = (0, 0, \omega + \omega) = (0, 0, 2\omega)$: gấp đôi vận tốc góc.
5. Thanh có $ma^2/12$. Tấm phẳng cũng vậy, $ma^2/12$: khối lượng của nó nằm ở cùng những khoảng cách tới đường thẳng ấy như khối lượng của thanh, chỉ trải rộng thêm theo $b$.
:::

::: answer chk:tns-index
1. $\delta_{ij}\delta_{ij} = \delta_{ii} = 3$, và $\delta_{ij}a_ib_j = a_ib_i = \mathbf{a}\cdot\mathbf{b}$.
2. $a_iT_{ij}$ và $T_{ij}b_j + c_i$ viết đúng. $a_ib_ic_i$ có một chỉ số lặp ba lần, còn trong $a_i + b_j$ hai số hạng có chỉ số tự do khác nhau.
3. Sáu thành phần bằng $\pm 1$ và các thành phần còn lại bằng không, nên tổng các bình phương là $6$.
:::

::: answer chk:tns-rotations
1. Tích của $\mathsf{R}$ và $\mathsf{R}^\mathsf{T}$ có $\cos^2\phi + \sin^2\phi = 1$ trên đường chéo và $\cos\phi\sin\phi - \sin\phi\cos\phi = 0$ ở ngoài đường chéo.
2. Bây giờ $\phi = 240^\circ$, và $v'_1 = \qty{8.66}{m/s}$, $v'_2 = \qty{5.00}{m/s}$. Gió thổi \qty{8.66}{m/s} theo hướng bay của máy bay, tức là gió xuôi, và \qty{5.00}{m/s} sang trái máy bay, nghĩa là thổi tới từ bên phải.
3. Vết không đổi, nên nó bằng $3 + 5 = 8$.
:::

::: answer chk:tns-inertia
1. $I_{ii} = \sum m\,(3r^2 - x_ix_i) = \sum m\,(3r^2 - r^2) = 2\sum m\,r^2$. Khoảng cách $r$ từ mỗi phần tử tới gốc tọa độ không phụ thuộc vào hệ trục.
2. $\mathbf{L} \propto (7{,}39\times 10^{-5}; 3{,}11\times 10^{-4})$, lệch $\arctan(3{,}11/0{,}739) = 76{,}6^\circ$ so với cạnh dài: gần cạnh ngắn hơn nhiều.
3. Mọi phần tử đều có $x_2 = x_3 = 0$. Do đó $I_{11} = 0$, mọi tích quán tính bằng không, và $I_{22} = I_{33} = ma^2/12$.
:::

::: answer chk:tns-stress
1. $\theta = 60^\circ$, nên $\sigma_\mathrm{n} = \qty{100}{MPa}\times\cos^2 60^\circ = \qty{25}{MPa}$ và $\tau = \qty{100}{MPa}\times\sin 60^\circ\cos 60^\circ = \qty{43.3}{MPa}$.
2. $\sigma_{ij} = -\qty{200}{kPa}\,\delta_{ij}$. Trên mọi mặt, nghiêng hay không, vectơ ứng suất là $-\qty{200}{kPa}\,\hat{\mathbf{n}}$: một lực ép \qty{200}{kPa} dọc theo pháp tuyến, không có ứng suất tiếp.
3. Mọi ứng suất đều tỉ lệ với $p$, nên mỗi thành phần giảm còn $0{,}6$ giá trị cũ: \qty{24.75}{MPa} dọc theo trục và \qty{49.5}{MPa} theo vòng quanh lon, và vẫn không có ứng suất tiếp.
:::

## Phần mở đầu

::: answer exr:tns-predict-check
$m = \qty{0.085}{kg}$ và $I = \qty{3.54e-5}{kg m^2}$ đối với mọi đường thẳng qua tâm, nên chu kì bằng \qty{0.965}{s} quanh cả ba đường. Trong mọi hệ trục, bảng của khối là $(ma^2/6)\,\delta_{ij}$.
:::

::: solution exr:tns-predict-check
(a) $m = \qty{680}{kg/m^3}\times(\qty{0.050}{m})^3 = \qty{0.085}{kg}$. Theo @eq:tns-box, cả ba mômen quán tính chính đều bằng $ma^2/6 = 0{,}085\times 0{,}050^2/6 = \qty{3.54e-5}{kg m^2}$.

(b) Trong hệ trục chính $I_{ij} = I\,\delta_{ij}$, nên @eq:tns-moment-axis cho $I_{\hat{n}} = I\,n_in_i = I$ với mọi vectơ đơn vị $\hat{\mathbf{n}}$. Ba đường thẳng có cùng mômen quán tính, \qty{3.54e-5}{kg m^2}.

(c) Quanh mỗi đường, $T = (4\pi/0{,}060)\sqrt{3{,}54\times 10^{-5}\times 0{,}50/(0{,}085\times 9{,}81)} = \qty{0.965}{s}$.

(d) Nếu bạn đoán rằng quanh các đường chéo khối quay chậm hơn hay nhanh hơn, thì khối lập phương cho thấy điều ngược lại: dù buộc theo cách nào, nó cũng dao động với cùng một chu kì. Theo @eq:tns-tensor-rule, bảng $I\,\delta_{ij}$ biến thành $I\,R_{ik}R_{jk} = I\,\delta_{ij}$, nên nó như nhau trong mọi hệ trục đi qua tâm.
:::

## Kí hiệu chỉ số

::: answer exr:tns-symbols
(a) $0$, vì $\varepsilon_{ijj} = 0$. (b) $3\delta_{km} - \delta_{km} = 2\delta_{km}$. (c) $2\delta_{kk} = 6$. (d) Tổng bằng số đối của chính nó, nên bằng không.
:::

::: solution exr:tns-symbols
(a) $\varepsilon_{ijk}\delta_{jk} = \varepsilon_{ijj}$, và mọi $\varepsilon$ có hai chỉ số bằng nhau đều bằng không.

(b) Với $l = j$, @eq:tns-eps-delta trở thành $\varepsilon_{ijk}\varepsilon_{ijm} = \delta_{jj}\delta_{km} - \delta_{jm}\delta_{kj} = 3\delta_{km} - \delta_{km} = 2\delta_{km}$.

(c) Đặt $m = k$: $\varepsilon_{ijk}\varepsilon_{ijk} = 2\delta_{kk} = 6$, đúng như trong @chk:tns-index.

(d) $\mathbf{a}\cdot(\mathbf{a}\times\mathbf{b}) = \varepsilon_{ijk}a_ia_jb_k$. Đổi tên $i$ thành $j$ và $j$ thành $i$; tổng không đổi, và nó trở thành $\varepsilon_{jik}a_ja_ib_k = -\varepsilon_{ijk}a_ia_jb_k$. Một số bằng số đối của chính nó thì bằng không.
:::

::: answer exr:tns-lagrange
(b) $\mathbf{a}\times\mathbf{b} = (3, -6, 2)$, có bình phương độ dài là $49$, và $5\times 10 - 1^2 = 49$.
:::

::: solution exr:tns-lagrange
(a) $\lvert\mathbf{a}\times\mathbf{b}\rvert^2 = \varepsilon_{ijk}a_jb_k\,\varepsilon_{ilm}a_lb_m = (\delta_{jl}\delta_{km} - \delta_{jm}\delta_{kl})\,a_jb_ka_lb_m = a_ja_j\,b_kb_k - a_jb_j\,a_kb_k$, chính là $\lvert\mathbf{a}\rvert^2\lvert\mathbf{b}\rvert^2 - (\mathbf{a}\cdot\mathbf{b})^2$.

(b) $\mathbf{a}\times\mathbf{b} = (3, -6, 2)$ và $9 + 36 + 4 = 49$. Ở vế phải, $\lvert\mathbf{a}\rvert^2 = 5$, $\lvert\mathbf{b}\rvert^2 = 10$ và $\mathbf{a}\cdot\mathbf{b} = 1$, nên $50 - 1 = 49$.

(c) Vế trái là $a^2b^2\sin^2\theta$ và vế phải là $a^2b^2 - a^2b^2\cos^2\theta$. Chia cả hai vế cho $a^2b^2$.
:::

::: answer exr:tns-div-cross
(b) và (c) đều cho $2\,\boldsymbol{\Omega}\cdot\mathbf{r}$.
:::

::: solution exr:tns-div-cross
(a) $\partial_i(\varepsilon_{ijk}a_jb_k) = \varepsilon_{ijk}(\partial_ia_j)\,b_k + \varepsilon_{ijk}a_j\,\partial_ib_k$. Trong số hạng thứ nhất, $\varepsilon_{kij}\partial_ia_j$ là $(\nabla\times\mathbf{a})_k$. Trong số hạng thứ hai, $\varepsilon_{ijk} = -\varepsilon_{jik}$, và $\varepsilon_{jik}\partial_ib_k$ là $(\nabla\times\mathbf{b})_j$. Vậy tổng bằng $\mathbf{b}\cdot(\nabla\times\mathbf{a}) - \mathbf{a}\cdot(\nabla\times\mathbf{b})$.

(b) Theo @eq:tns-curl-rigid, $\nabla\times(\boldsymbol{\Omega}\times\mathbf{r}) = 2\boldsymbol{\Omega}$, còn $\nabla\times\mathbf{r} = 0$ vì $\varepsilon_{ijk}\partial_jx_k = \varepsilon_{ijk}\delta_{jk} = 0$. Divergence bằng $2\,\boldsymbol{\Omega}\cdot\mathbf{r}$.

(c) Theo @eq:tns-bac-cab, $(\boldsymbol{\Omega}\times\mathbf{r})\times\mathbf{r} = -\mathbf{r}\times(\boldsymbol{\Omega}\times\mathbf{r}) = \mathbf{r}\,(\boldsymbol{\Omega}\cdot\mathbf{r}) - \boldsymbol{\Omega}\,r^2$. Divergence của nó là $\partial_i(x_i\,\Omega_jx_j - \Omega_i\,x_jx_j) = 3\,\boldsymbol{\Omega}\cdot\mathbf{r} + \boldsymbol{\Omega}\cdot\mathbf{r} - 2\,\boldsymbol{\Omega}\cdot\mathbf{r} = 2\,\boldsymbol{\Omega}\cdot\mathbf{r}$.
:::

::: answer exr:tns-storm-spin
(a) \qty{-8.13e-5}{1/s} ở Sydney và \qty{1.27e-5}{1/s} ở vĩ độ $5^\circ$ bắc. (b) Bão ở đó xoay theo chiều kim đồng hồ. (c) Một trăm lần.
:::

::: solution exr:tns-storm-spin
(a) Ở Sydney, $2\times\qty{7.292e-5}{rad/s}\times\sin(-33{,}9^\circ) = \qty{-8.13e-5}{1/s}$. Ở vĩ độ $5^\circ$ bắc, giá trị ấy là $2\times 7{,}292\times 10^{-5}\times\sin 5^\circ = \qty{1.27e-5}{1/s}$, bằng một phần tư giá trị ở Hà Nội.

(b) Dấu trừ có nghĩa là, nhìn từ trên xuống, mặt đất ở Sydney quay theo chiều kim đồng hồ. Không khí bị hút vào một vùng áp thấp giữ nguyên chiều quay ấy và quay nhanh dần, nên bão ở nửa phía nam của Trái Đất xoay theo chiều kim đồng hồ, ngược chiều với bão ở nửa phía bắc.

(c) Một vòng không khí giữ nguyên mômen động lượng thì $r^2\omega$ không đổi. Bán kính giảm mười lần, nên vận tốc góc, và cùng với nó là tốc độ xoay, tăng $10^2 = 100$ lần. Ở vĩ độ của Hà Nội, lúc đầu không khí có vận tốc góc quanh phương thẳng đứng là $\Omega\sin\lambda = \qty{2.62e-5}{rad/s}$, lúc cuối là \qty{2.62e-3}{rad/s}; ở cách tâm \qty{25}{km}, con số đó ứng với \qty{65}{m/s}, sức gió của một cơn bão mạnh. Ma sát với mặt đất giữ cho các cơn bão thật yếu hơn mức này.
:::

## Quay các trục

::: answer exr:tns-crosswind
(a) $(10{,}39; -6{,}00)$, tính bằng mét trên giây. (b) Gió ngược \qty{10.4}{m/s} và gió ngang \qty{6.0}{m/s} thổi từ bên phải, tức là từ phía bắc. (c) Được. (d) Theo hướng $300^\circ$ hoặc $120^\circ$.
:::

::: solution exr:tns-crosswind
(a) Gió thổi từ hướng $300^\circ$, tức là thổi về hướng $120^\circ$, và $\mathbf{v} = 12{,}0\,(\sin 120^\circ, \cos 120^\circ) = (10{,}39; -6{,}00)$, tính bằng mét trên giây, theo hướng đông và hướng bắc.

(b) Đường băng hướng thẳng về phía tây, $\phi = 180^\circ$ tính từ hướng đông, nên $\hat{\mathbf{e}}'_1 = (-1, 0)$ dọc theo đường băng và $\hat{\mathbf{e}}'_2 = (0, -1)$ chỉ sang trái của nó. Khi đó $v'_1 = \qty{-10.39}{m/s}$ và $v'_2 = \qty{6.00}{m/s}$. Máy bay gặp gió ngược \qty{10.4}{m/s}, và gió đẩy nó sang trái với \qty{6.0}{m/s}, nên gió ngang thổi tới từ bên phải máy bay, tức là từ phía bắc.

(c) \qty{6.0}{m/s} nằm trong giới hạn \qty{7}{m/s}, nhưng không còn cách xa bao nhiêu.

(d) Một đường băng nằm dọc theo phương của gió thì không có gió ngang: hướng về $300^\circ$, ngược chiều gió, hoặc về $120^\circ$, gió thổi từ phía sau. Phi công hạ cánh ngược chiều gió, nên chọn $300^\circ$.
:::

::: answer exr:tns-flux-trace
(a) $\Pi'_{11} = 120\sin^2\phi$, $\Pi'_{22} = 120\cos^2\phi$, $\Pi'_{12} = 120\sin\phi\cos\phi$, tính bằng pascal. (c) \qty{60}{Pa} tại $\phi = 45^\circ$.
:::

::: solution exr:tns-flux-trace
(a) Chỉ có $\Pi_{22}$ khác không, nên @eq:tns-tensor-rule cho $\Pi'_{ij} = R_{i2}R_{j2}\Pi_{22}$. Từ @eq:tns-turn-plane, $R_{12} = \sin\phi$ và $R_{22} = \cos\phi$, nên $\Pi'_{11} = 120\sin^2\phi$, $\Pi'_{22} = 120\cos^2\phi$ và $\Pi'_{12} = \Pi'_{21} = 120\sin\phi\cos\phi$, tính bằng pascal.

(b) $\Pi'_{11} + \Pi'_{22} = 120\,(\sin^2\phi + \cos^2\phi) = \qty{120}{Pa}$.

(c) $\Pi'_{12} = 60\sin 2\phi$ lớn nhất tại $\phi = 45^\circ$, bằng \qty{60}{Pa}. Tại $\phi = 60^\circ$ nó bằng $52{,}0$, đúng giá trị trong @sec:tns-rotations.
:::

::: answer exr:tns-not-tensor
(a) $\begin{pmatrix} 2 & 1 \\ 1 & 0 \end{pmatrix}$. (b) $\mathbf{v}' = (0, -1)$ và $\begin{pmatrix} 0 & -1 \\ -1 & -2 \end{pmatrix}$. (c) $\begin{pmatrix} 0 & -1 \\ -1 & 2 \end{pmatrix}$. Hai bảng khác nhau ở thành phần cuối.
:::

::: solution exr:tns-not-tensor
(a) $A_{11} = 2v_1 = 2$, $A_{12} = A_{21} = v_1 + v_2 = 1$ và $A_{22} = 2v_2 = 0$.

(b) Với $\phi = 90^\circ$, $\mathsf{R} = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$ và $\mathbf{v}' = \mathsf{R}\mathbf{v} = (0, -1)$. Công thức cho $A'_{11} = 0$, $A'_{12} = -1$ và $A'_{22} = -2$.

(c) $\mathsf{R}\mathsf{A} = \begin{pmatrix} 1 & 0 \\ -2 & -1 \end{pmatrix}$ và $\mathsf{R}\mathsf{A}\mathsf{R}^\mathsf{T} = \begin{pmatrix} 0 & -1 \\ -1 & 2 \end{pmatrix}$. Công thức cho $-2$ ở chỗ quy tắc biến đổi cho $2$, nên nó không tạo ra một tenxơ.

(d) Vết của một tenxơ như nhau trong mọi hệ trục (@eq:tns-trace). Ở đây vết bằng $2(v_1 + v_2)$, bằng $2$ trong hệ trục cũ và $-2$ trong hệ trục mới. Chỉ cần một hệ trục cho vết khác là đủ.
:::

## Tenxơ quán tính

::: answer exr:tns-book
(a) $I_1 = \qty{1.99e-3}{kg m^2}$, $I_2 = \qty{3.90e-3}{kg m^2}$, $I_3 = \qty{5.77e-3}{kg m^2}$. (b) \qty{2.63e-3}{kg m^2}. (c) Cả hai vết đều bằng \qty{1.165e-2}{kg m^2}. (d) Quanh trục giữa, song song với cạnh 24 cm.
:::

::: solution exr:tns-book
(a) Với $a = \qty{24}{cm}$ theo $x_1$, $b = \qty{17}{cm}$ theo $x_2$ và $c = \qty{3.0}{cm}$ theo $x_3$, @eq:tns-box cho $I_1 = 0{,}80\times(0{,}17^2 + 0{,}030^2)/12 = \qty{1.99e-3}{kg m^2}$, $I_2 = 0{,}80\times(0{,}24^2 + 0{,}030^2)/12 = \qty{3.90e-3}{kg m^2}$ và $I_3 = 0{,}80\times(0{,}24^2 + 0{,}17^2)/12 = \qty{5.77e-3}{kg m^2}$.

(b) Đường chéo lệch $\arctan(17/24) = 35{,}3^\circ$ so với cạnh dài, với $n_1^2 = 0{,}666$ và $n_2^2 = 0{,}334$. Theo @eq:tns-moment-axis, $I_{\hat{n}} = 0{,}666\times 1{,}99\times 10^{-3} + 0{,}334\times 3{,}90\times 10^{-3} = \qty{2.63e-3}{kg m^2}$.

(c) Trong hệ trục gồm đường chéo, đường vuông góc với nó trong mặt sách, và đường vuông góc với mặt sách, $I'_{11} = \qty{2.63e-3}{kg m^2}$, $I'_{22} = 0{,}334\times 1{,}99\times 10^{-3} + 0{,}666\times 3{,}90\times 10^{-3} = \qty{3.26e-3}{kg m^2}$ và $I'_{33} = \qty{5.77e-3}{kg m^2}$. Tổng là \qty{1.165e-2}{kg m^2}, bằng $I_1 + I_2 + I_3$.

(d) Khi được tung cho quay quanh trục có mômen quán tính lớn nhất hoặc nhỏ nhất, cuốn sách quay đều. Khi quay quanh trục có mômen quán tính ở giữa, $I_2$, song song với cạnh dài, nó cứ quay được nửa vòng lại lật ngược, dù tung cẩn thận đến đâu. Định lí vợt tennis nói rằng chuyển động quay quanh trục chính có mômen quán tính ở giữa là không bền.
:::

::: answer exr:tns-dumbbell-axes
(b) $\mathsf{I}' = \mathrm{diag}(0{,}0400; 0{,}0400; 0)$, tính bằng \unit{kg m^2}. (c) Mômen quán tính đối với thanh. (d) $\mathbf{L}' = (-0{,}200; 0; 0)$, tính bằng \unit{kg m^2/s}.
:::

::: solution exr:tns-dumbbell-axes
(a) Thanh hướng theo $(\sin 30^\circ, 0, \cos 30^\circ)$, và đó phải là $\hat{\mathbf{e}}'_3$. Lấy $\hat{\mathbf{e}}'_1 = (\cos 30^\circ, 0, -\sin 30^\circ)$ và $\hat{\mathbf{e}}'_2 = (0, 1, 0)$, các hàng của $\mathsf{R}$ là ba vectơ này:
$$ \mathsf{R} = \begin{pmatrix} 0.866 & 0 & -0.500 \\ 0 & 1 & 0 \\ 0.500 & 0 & 0.866 \end{pmatrix} . $$

(b) Nhân ra, ta được $\mathsf{I}' = \mathsf{R}\,\mathsf{I}\,\mathsf{R}^\mathsf{T} = \mathrm{diag}(0{,}0400; 0{,}0400; 0)$, tính bằng \unit{kg m^2}. Chẳng hạn, $I'_{11} = 0{,}750\times 0{,}0300 + 2\times 0{,}433\times 0{,}0173 + 0{,}250\times 0{,}0100 = 0{,}0400$, và $I'_{13} = 0{,}433\times(0{,}0300 - 0{,}0100) - 0{,}500\times 0{,}0173 = 0$.

(c) $I'_{33} = 0$: hai quả cầu là hai điểm nằm trên đường thẳng của thanh, cách nó một khoảng bằng không. Hai mômen quán tính còn lại bằng $2\times 0{,}50\times 0{,}20^2 = \qty{0.0400}{kg m^2}$.

(d) $\boldsymbol{\omega}' = \mathsf{R}\,(0, 0, 10) = (-5{,}00; 0; 8{,}66)$, tính bằng radian trên giây. Khi đó $\mathbf{L}' = (0{,}0400\times(-5{,}00), 0, 0) = (-0{,}200; 0; 0)$, có độ lớn \qty{0.200}{kg m^2/s} và vuông góc với thanh, như trong @sec:tns-inertia.
:::

::: answer exr:tns-coin
(a) \qty{2.84}{mm} theo cạnh dài và \qty{1.42}{mm} theo cạnh ngắn. (b) $I_{xx} = \qty{8.12e-5}{kg m^2}$, $I_{yy} = \qty{3.405e-4}{kg m^2}$, $I_{xy} = \qty{-1.46e-5}{kg m^2}$. (c) \qty{8.04e-5}{kg m^2}, lệch $3{,}2^\circ$ so với cạnh dài, về phía đồng xu. (d) \qty{1.00}{s}.
:::

::: hint exr:tns-coin
Đặt trục $x$ dọc theo cạnh dài và trục $y$ dọc theo cạnh ngắn, gốc tọa độ ở tâm điện thoại. Chuyển các mômen quán tính của điện thoại về khối tâm mới bằng định lí trục song song, rồi cộng thêm đồng xu như một chất điểm. Nhớ dấu trừ trong $I_{xy} = -\sum m\,xy$. Sau đó dùng @eq:tns-principal-stress, công thức này dùng được cho mọi bảng đối xứng hai nhân hai.
:::

::: solution exr:tns-coin
(a) Tổng khối lượng là \qty{179.5}{g}. Khối tâm dịch đi $8{,}5\times 60/179{,}5 = \qty{2.84}{mm}$ theo cạnh dài và $8{,}5\times 30/179{,}5 = \qty{1.42}{mm}$ theo cạnh ngắn.

(b) Tính từ khối tâm mới, tâm điện thoại ở $(-2{,}84; -1{,}42)$ mm và đồng xu ở $(57{,}16; 28{,}58)$ mm. Đối với trục dọc cạnh dài,
$$ I_{xx} = 7.39\times 10^{-5} + 0.171\times 0.00142^2 + 0.0085\times 0.02858^2 = \qty{8.12e-5}{kg m^2} , $$
đối với trục dọc cạnh ngắn $I_{yy} = 3{,}11\times 10^{-4} + 0{,}171\times 0{,}00284^2 + 0{,}0085\times 0{,}05716^2 = \qty{3.405e-4}{kg m^2}$, và
$$ I_{xy} = -(0.171\times 0.00284\times 0.00142 + 0.0085\times 0.05716\times 0.02858) = \qty{-1.46e-5}{kg m^2} . $$
Gần như toàn bộ tích quán tính là do đồng xu.

(c) Tâm của vòng tròn là $(I_{xx} + I_{yy})/2 = \qty{2.108e-4}{kg m^2}$, và bán kính của nó là $\sqrt{(1{,}296\times 10^{-4})^2 + (1{,}46\times 10^{-5})^2} = \qty{1.304e-4}{kg m^2}$. Các mômen quán tính chính là \qty{8.04e-5}{kg m^2} và \qty{3.41e-4}{kg m^2}. Vectơ riêng ứng với giá trị nhỏ hơn hướng theo $(I_{yy} - 8{,}04\times 10^{-5}; -I_{xy}) = (2{,}60\times 10^{-4}; 1{,}46\times 10^{-5})$, lệch $3{,}2^\circ$ so với cạnh dài, nghiêng về phía đồng xu.

(d) $T = (4\pi/0{,}060)\sqrt{8{,}04\times 10^{-5}\times 0{,}50/(0{,}1795\times 9{,}81)} = \qty{1.00}{s}$, so với \qty{0.98}{s} khi điện thoại không có đồng xu. Đồng xu chỉ làm khối lượng tăng \qty{5}{\%} nhưng làm mômen quán tính tăng \qty{9}{\%}, vì nó nằm xa tâm.
:::

::: answer exr:tns-ellipsoid
(b) Các bán trục là $1/\sqrt{I_1}$, $1/\sqrt{I_2}$ và $1/\sqrt{I_3}$. (c) Một mặt cầu.
:::

::: solution exr:tns-ellipsoid
(a) Theo @eq:tns-moment-axis, $x_iI_{ij}x_j = n_iI_{ij}n_j/I_{\hat{n}} = I_{\hat{n}}/I_{\hat{n}} = 1$.

(b) Trong hệ trục chính, bảng là ma trận chéo và $x_iI_{ij}x_j = I_1x_1^2 + I_2x_2^2 + I_3x_3^2$. Trên trục $x_1$, mặt này cắt trục tại $x_1 = 1/\sqrt{I_1}$, và tương tự với hai trục kia: các bán trục là $1/\sqrt{I_1}$, $1/\sqrt{I_2}$ và $1/\sqrt{I_3}$. Bán trục dài nhất nằm dọc theo trục có mômen quán tính nhỏ nhất.

(c) Với khối lập phương, cả ba mômen quán tính đều bằng \qty{3.54e-5}{kg m^2}, nên mặt này là một mặt cầu bán kính $1/\sqrt{3{,}54\times 10^{-5}} = 168$, tính theo đơn vị \unit{kg^{-1/2} m^{-1}}. Mặt cầu nhìn từ hướng nào cũng như nhau, và đó là lí do khối lập phương có cùng một chu kì quanh mọi đường thẳng.
:::

## Ứng suất

::: answer exr:tns-scarf
(a) \qty{6.0}{MPa}. (b) $82{,}9^\circ$. (c) $\sigma_\mathrm{n} = \qty{0.092}{MPa}$, $\tau = \qty{0.74}{MPa}$. (d) Với mối dán vuông góc, lớp keo chịu một lực kéo \qty{6.0}{MPa}.
:::

::: solution exr:tns-scarf
(a) $\sigma_0 = \qty{12}{kN}/(\qty{20}{mm}\times\qty{100}{mm}) = \qty{6.0}{MPa}$.

(b) Đường keo nghiêng $\arctan(1/8) = 7{,}1^\circ$ so với trục tấm ván, nên pháp tuyến của nó hợp với trục góc $\theta = 90^\circ - 7{,}1^\circ = 82{,}9^\circ$.

(c) Theo @eq:tns-slant, $\sigma_\mathrm{n} = \qty{6.0}{MPa}\times\cos^2 82{,}9^\circ = \qty{0.092}{MPa}$ và $\tau = \qty{6.0}{MPa}\times\sin 82{,}9^\circ\cos 82{,}9^\circ = \qty{0.74}{MPa}$.

(d) Một mối nối dán vuông góc với tấm ván có $\theta = 0$: lớp keo chịu toàn bộ \qty{6.0}{MPa} dưới dạng lực kéo và không có ứng suất tiếp, lại nằm trên đầu thớ gỗ, chỗ keo bám rất kém. Mối nối vát trải tải trọng lên một diện tích lớn gấp $1/\sin 7{,}1^\circ = 8{,}1$ lần và biến gần như toàn bộ tải trọng thành ứng suất tiếp, loại ứng suất mà keo chịu tốt. Lực kéo có xu hướng làm hở mối nối nhỏ đi $65$ lần.
:::

::: answer exr:tns-chalk
(a) Khi uốn: $\sigma_{11}$ dọc theo viên phấn và $0$ theo phương ngang. Khi vặn xoắn: $\pm\tau_0$ theo các phương nghiêng $45^\circ$ so với viên phấn. (b) Gãy thẳng ngang, và gãy theo một đường xoắn ốc nghiêng $45^\circ$.
:::

::: solution exr:tns-chalk
(a) Khi uốn, bảng đã là ma trận chéo: các ứng suất chính là $\sigma_{11}$, dọc theo viên phấn, và $0$, theo vòng quanh nó. Khi vặn xoắn, $\sigma_{11} = \sigma_{22} = 0$ và $\sigma_{12} = \tau_0$, nên @eq:tns-principal-stress cho $\sigma_\pm = \pm\tau_0$, với $\tan 2\theta_\mathrm{p}$ vô cùng, tức là $\theta_\mathrm{p} = 45^\circ$. Lực kéo $+\tau_0$ nghiêng $45^\circ$ so với viên phấn, còn lực nén $-\tau_0$ vuông góc với phương ấy.

(b) Vết gãy vuông góc với lực kéo lớn nhất. Khi uốn, lực kéo dọc theo viên phấn, nên vết gãy chạy thẳng ngang. Khi vặn xoắn, lực kéo nghiêng $45^\circ$, nên vết gãy chạy vòng quanh viên phấn theo góc $45^\circ$, thành một đường xoắn ốc.

(c) Viên phấn bị vặn xoắn gãy thành một đầu vát nhọn, khác với đầu phẳng của viên phấn bị uốn gãy.
:::

::: answer exr:tns-pipe
(a) \qty{21.5}{MPa}. (b) \qty{110}{MPa}. (c) Dọc theo chiều dài ống.
:::

::: solution exr:tns-pipe
(a) Bán kính trung bình là $7{,}5 - 0{,}35 = \qty{7.15}{mm}$. Cũng như với cái lon, $\sigma_\mathrm{h} = pr/t$, nên $p = \qty{220}{MPa}\times\qty{0.7}{mm}/\qty{7.15}{mm} = \qty{21.5}{MPa}$, khoảng $210$ lần áp suất khí quyển.

(b) Nếu băng cũng đẩy lên hai đầu ống, ứng suất dọc ống là $pr/(2t)$, bằng một nửa, tức \qty{110}{MPa}.

(c) Ứng suất lớn nhất kéo theo vòng quanh ống, nên vết nứt mở ra vuông góc với phương ấy, tức là dọc theo chiều dài ống. Ống bị đóng băng nứt dọc, giống như lon và xúc xích.
:::

::: answer exr:tns-mohr-circle
(b) Nó bằng $\sigma_\mathrm{d}^2 + \sigma_{12}^2$. (c) Tâm ở \qty{61.9}{MPa} và bán kính là \qty{20.6}{MPa}. Vết xước nghiêng $30^\circ$ là điểm $(72{,}2; -17{,}9)$, và vết xước dọc theo trục là điểm $(82{,}5; 0)$.
:::

::: solution exr:tns-mohr-circle
(a) Với $\hat{\mathbf{n}} = (\cos\theta, \sin\theta)$, @eq:tns-cauchy cho $\mathbf{t} = (\sigma_{11}\cos\theta + \sigma_{12}\sin\theta,\ \sigma_{12}\cos\theta + \sigma_{22}\sin\theta)$. Khi đó
$$ \sigma_\mathrm{n} = \hat{\mathbf{n}}\cdot\mathbf{t} = \sigma_{11}\cos^2\theta + 2\sigma_{12}\sin\theta\cos\theta + \sigma_{22}\sin^2\theta , $$
và với $\cos^2\theta = (1 + \cos 2\theta)/2$, $\sin^2\theta = (1 - \cos 2\theta)/2$ và $2\sin\theta\cos\theta = \sin 2\theta$, đây chính là phương trình thứ nhất của @eq:tns-mohr. Phương quay $90^\circ$ về phía trước so với pháp tuyến là $(-\sin\theta, \cos\theta)$, và
$$ \tau = -(\sigma_{11} - \sigma_{22})\sin\theta\cos\theta + \sigma_{12}(\cos^2\theta - \sin^2\theta) = -\sigma_\mathrm{d}\sin 2\theta + \sigma_{12}\cos 2\theta . $$

(b) $(\sigma_\mathrm{n} - \sigma_\mathrm{c})^2 + \tau^2 = (\sigma_\mathrm{d}\cos 2\theta + \sigma_{12}\sin 2\theta)^2 + (-\sigma_\mathrm{d}\sin 2\theta + \sigma_{12}\cos 2\theta)^2 = \sigma_\mathrm{d}^2 + \sigma_{12}^2$, vì các số hạng chéo triệt tiêu nhau.

(c) $\sigma_\mathrm{c} = \qty{61.875}{MPa}$, $\sigma_\mathrm{d} = \qty{-20.625}{MPa}$ và $\sigma_{12} = 0$, nên vòng tròn cắt trục hoành từ \qty{41.25}{MPa} đến \qty{82.5}{MPa}. Pháp tuyến của vết xước nghiêng $30^\circ$ ứng với $\theta = 120^\circ$, và @eq:tns-mohr cho $\sigma_\mathrm{n} = 61{,}875 + 20{,}625\times 0{,}5 = \qty{72.2}{MPa}$ và $\tau = 20{,}625\times\sin 240^\circ = \qty{-17.9}{MPa}$; dấu trừ chỉ cho biết ứng suất tiếp hướng ngược với phương quay $90^\circ$ về phía trước so với pháp tuyến. Vết xước dọc theo trục có $\theta = 90^\circ$, là đầu bên phải của vòng tròn, điểm $(82{,}5; 0)$. Hai điểm cách nhau $60^\circ$ trên vòng tròn, gấp đôi góc $30^\circ$ giữa hai vết xước.
:::
