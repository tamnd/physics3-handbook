---
title: Lời giải
source: content/E4-electrodynamics/03-fields-in-matter/solutions.md
source_hash: "ab745b8e"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:fim-ready
1. Trường trong tấm là $\sigma/(4\varepsilon_0)$, vectơ phân cực là $\varepsilon_0(\kappa - 1)E = \tfrac34\sigma$, và điện tích liên kết là $\mp\tfrac34\sigma$, âm trên mặt kề bản dương.
2. $\oint\mathbf{F}\cdot\hat{\mathbf{n}}\,\mathrm{d}A = \int\nabla\cdot\mathbf{F}\,\mathrm{d}V$ với mọi mặt kín và thể tích bên trong nó. Khi đó định luật Gauss trở thành $\int(\varepsilon_0\nabla\cdot\mathbf{E} - \rho)\,\mathrm{d}V = 0$ với mọi thể tích, nên $\varepsilon_0\nabla\cdot\mathbf{E} = \rho$ tại mỗi điểm.
3. $V = \mathbf{p}\cdot\mathbf{r}/(4\pi\varepsilon_0r^3)$.
4. $\mathbf{p} = 4\pi\varepsilon_0a^3\mathbf{E}_0$, và trường tại cực là $3E_0$, theo pháp tuyến của mặt.
5. $p^2E/(3k_\mathrm{B}T)$, từ trung bình $\langle\cos\theta\rangle = pE/(3k_\mathrm{B}T)$.
:::

::: answer chk:fim-polarization
1. $\rho_\mathrm{b} = -\mathrm{d}P/\mathrm{d}x = -P_0/d$ trong toàn tấm. Trên mặt tại $x = d$, pháp tuyến là $+\hat{\mathbf{x}}$ và $\sigma_\mathrm{b} = P_0$; trên mặt tại $x = 0$, $\mathbf{P} = 0$ và $\sigma_\mathrm{b} = 0$. Tính trên một đơn vị diện tích của các mặt, tổng là $-(P_0/d)d + P_0 = 0$.
2. Tại xích đạo, điện tích mặt $P\cos\theta$ bằng không, nên thành phần pháp tuyến của trường không nhảy, còn thành phần dọc theo mặt thì không bao giờ nhảy. Tính trực tiếp, trường bên trong là $-\mathbf{P}/3\varepsilon_0$, và trường lưỡng cực ngay bên ngoài xích đạo là $-\mathbf{p}/(4\pi\varepsilon_0a^3) = -\mathbf{P}/3\varepsilon_0$, như nhau.
3. Toàn bộ nằm trên hai mặt đáy, $+P$ trên một mặt và $-P$ trên mặt kia, và không có trên mặt xung quanh. Gần chính giữa, hai đầu ở xa và tác dụng gần như hai điện tích điểm. Trường nhỏ, khoảng $(P/\varepsilon_0)(2R^2/L^2)$ với một hình trụ bán kính $R$ và chiều dài $L \gg R$, và $\mathbf{D}$ ở đó gần bằng $\mathbf{P}$.
:::

::: answer chk:fim-displacement
1. Trong thuỷ tinh, thành phần dọc theo mặt là \qty{500}{V/m} và thành phần pháp tuyến là \qty{866}{V/m}. Trong không khí, thành phần dọc theo mặt vẫn như vậy, còn thành phần pháp tuyến lớn gấp 6 lần, \qty{5196}{V/m}. Trường trong không khí là \qty{5220}{V/m}, hợp với pháp tuyến góc $5{,}50°$, như @eq:fim-refraction cho với $\tan\theta = \tan 30°/6$.
2. $D = \qty{2}{\micro C/m^2}$, bằng điện tích tự do trên một đơn vị diện tích. $E = D/(3\varepsilon_0) = \qty{7.53e4}{V/m}$, và $P = D - \varepsilon_0E = \tfrac23D = \qty{1.33}{\micro C/m^2}$.
3. Không. $\mathbf{D}$ không có divergence, nhưng có rôta ở mặt bên của thanh, nơi thành phần dọc theo mặt của $\mathbf{P}$ giảm về không. Các đường của $\mathbf{D}$ không có đầu mút: chúng chạy dọc theo thanh ở bên trong và khép kín vòng qua không khí ở bên ngoài, như các đường của $\mathbf{B}$ quanh một thanh nam châm. Các đường của $\mathbf{E}$ bắt đầu trên điện tích liên kết ở một đầu và kết thúc ở đầu kia.
:::

::: answer chk:fim-linear
1. Theo @eq:fim-dielectric-sphere, $E = 3/(4{,}25) \times \qty{1000}{V/m} = \qty{706}{V/m}$, và $P = \varepsilon_0 \times 1{,}25 \times \qty{706}{V/m} = \qty{7.81e-9}{C/m^2}$.
2. Thành phần dọc theo mặt vẫn là $E_0/\sqrt2$, còn thành phần pháp tuyến giảm còn $E_0/(4\sqrt2)$. Trường bên trong là $0{,}729E_0$, hợp với pháp tuyến góc $\arctan 4 = 76{,}0°$.
3. Khi điện tích không đổi, $C$ tăng khi chất điện môi đi vào, nên $V = Q/C$ giảm. Công thực hiện lên chất điện môi lấy từ năng lượng dự trữ $Q^2/2C$, năng lượng này giảm đúng một lượng như vậy.
:::

::: answer chk:fim-microscopic
1. Với $n = \qty{2.503e25}{m^{-3}}$ như ở @ex:fim-noble, $\alpha/4\pi\varepsilon_0 = 3(\varepsilon_\mathrm{r} - 1)/[4\pi n(\varepsilon_\mathrm{r} + 2)] = \qty{1.742e-30}{m^3}$.
2. Với chất khí, $(\varepsilon_\mathrm{r} - 1)/(\varepsilon_\mathrm{r} + 2) = 1{,}724 \times 10^{-4}$. Với chất lỏng, giá trị này lớn gấp 840 lần, $x = 0{,}1448$, và $\varepsilon_\mathrm{r} = (1 + 2x)/(1 - x) = 1{,}508$. Quy tắc không có trường định xứ sẽ cho $1 + 3x = 1{,}434$.
3. Phần do quay $p^2/(3k_\mathrm{B}T)$ giảm khi chuyển động nhiệt tăng, còn phần do kéo giãn $\alpha$ của các electron thì không phụ thuộc vào nhiệt độ. Một chất khí gồm các phân tử không phân cực chỉ có phần thứ hai.
:::

::: answer chk:fim-magnetization
1. $\nabla\times(ks\,\hat{\boldsymbol{\phi}}) = (1/s)\,\mathrm{d}(s \cdot ks)/\mathrm{d}s\,\hat{\mathbf{z}} = 2k\,\hat{\mathbf{z}}$, nên $\mathbf{J}_\mathrm{b} = 2k\,\hat{\mathbf{z}}$. Trên mặt, $\mathbf{K}_\mathrm{b} = ka\,\hat{\boldsymbol{\phi}}\times\hat{\mathbf{s}} = -ka\,\hat{\mathbf{z}}$. Tổng dọc theo hình trụ là $2k\pi a^2 - ka \cdot 2\pi a = 0$.
2. $\tan\theta_\text{iron} = 2000\tan 30° = 1155$, nên từ trường trong sắt hợp với pháp tuyến góc $89{,}95°$, gần như nằm dọc theo mặt.
3. Trên hai mặt đáy, $+M$ trên mặt cực bắc và $-M$ trên mặt cực nam, không có trên mặt xung quanh. Tại tâm, $\mathbf{H}$ hướng từ mặt cực bắc về phía mặt cực nam, ngược chiều $\mathbf{M}$.
:::

::: answer chk:fim-demagnetization
1. Bên trong, $B = \tfrac23\mu_0M = \qty{0.80}{T}$ và $\mu_0H = -\tfrac13\mu_0M = \qty{-0.40}{T}$. Ngay bên ngoài cực, $B = \qty{0.80}{T}$, vì $B_\perp$ không nhảy.
2. $\tfrac13 + \tfrac13 + \tfrac13 = 1$. Một hình trụ dài có $N_\mathrm{d} = 0$ dọc theo trục, và hai trục vuông góc với nó như nhau, nên mỗi trục có $\tfrac12$.
3. Nam châm có $N_\mathrm{d} = 0{,}9$ có từ trường ngược $0{,}9M$ bên trong, gấp chín lần của nam châm kia, và nó làm việc gần chỗ gập của chu trình hơn, nên nó gần với việc mất độ từ hoá hơn.
:::

::: answer chk:fim-oil-lab
1. Các bản và khe quyết định $C_\mathrm{a}$, và cả độ dốc lẫn tung độ gốc của đường thẳng đều tỉ lệ với $C_\mathrm{a}$, nên nó bị triệt tiêu trong tỉ số của chúng. $C_\mathrm{L}$ cộng vào tung độ gốc nhưng không cộng vào độ dốc, nên phải trừ nó khỏi tung độ gốc.
2. Với $f = 0{,}600$, đường thẳng cho $\qty{220.5}{pF} + 0{,}600 \times \qty{405.9}{pF} = \qty{464}{pF}$.
3. Quá nhỏ: $1 + 405{,}9/220{,}5 = 2{,}84$, thấp hơn 0,13.
:::

## Bài tập

::: answer exr:fim-radial
(a) $\rho_\mathrm{b} = -3P_0/a$ và $\sigma_\mathrm{b} = P_0$. (b) $\mathbf{E} = -\mathbf{P}/\varepsilon_0$ bên trong và bằng không bên ngoài. (c) $\mathbf{P}$ không có rôta, và $\mathbf{D}$ cũng vậy.
:::

::: solution exr:fim-radial
(a) $\rho_\mathrm{b} = -\frac{1}{r^2}\frac{\mathrm{d}}{\mathrm{d}r}\bigl(r^2P_0r/a\bigr) = -3P_0/a$, đều. Trên mặt, $\sigma_\mathrm{b} = P_0$. Tổng là $-(3P_0/a)\tfrac43\pi a^3 + P_0 \cdot 4\pi a^2 = 0$.

(b) Bên trong, một mặt cầu bán kính $r$ bao quanh điện tích $-4\pi P_0r^3/a$, nên $\mathbf{E} = -P_0r/(\varepsilon_0a)\,\hat{\mathbf{r}} = -\mathbf{P}/\varepsilon_0$. Bên ngoài, điện tích được bao quanh bằng không và $\mathbf{E} = 0$.

(c) $\mathbf{D} = \varepsilon_0\mathbf{E} + \mathbf{P} = 0$ bên trong, và $\varepsilon_0\mathbf{E} = 0$ bên ngoài. Ở đây $\mathbf{P}$ hướng tâm, nên nó không có rôta, và thành phần dọc theo mặt của nó bằng không, nên ở mặt nó cũng không có rôta. Một trường không có divergence, không có rôta và triệt tiêu ở xa thì bằng không. Vectơ phân cực đều $\mathbf{P}$ của một quả cầu có thành phần dọc theo mặt giảm về không tại mặt, tức một rôta trải trên mặt, và $\mathbf{D}$ đi theo nó (@sec:fim-displacement).
:::

::: answer exr:fim-bar
(c) 0,950, 0,293 và 0,0194, so với $\tfrac13$ của quả cầu. (d) \qty{1.02e6}{V/m}, ngược chiều $\mathbf{P}$, và $D = \qty{9.95e-7}{C/m^2}$, cùng chiều $\mathbf{P}$.
:::

::: solution exr:fim-bar
(a) Chỉ trên hai mặt đáy, $+P$ trên mặt mà $\mathbf{P}$ hướng ra và $-P$ trên mặt kia.

(b) Một đĩa mang điện tích $\sigma$, bán kính $R$ tạo ra trên trục của nó, ở khoảng cách $z$, trường $(\sigma/2\varepsilon_0)(1 - z/\sqrt{z^2 + R^2})$ hướng ra xa đĩa. Tại tâm hình trụ, $z = L/2$ tính từ mỗi mặt. Mặt dương đẩy trường ra xa nó, ngược chiều $\mathbf{P}$, và mặt âm kéo trường về phía nó, cũng ngược chiều $\mathbf{P}$. Hai phần cộng lại thành $-(P/\varepsilon_0)\bigl(1 - L/\sqrt{L^2 + 4R^2}\bigr)$.

(c) 0,950 khi $L = R/10$, 0,293 khi $L = 2R$, và 0,0194 khi $L = 10R$. Một đĩa mỏng có trường gần bằng trường $P/\varepsilon_0$ của một tấm phẳng, còn một thanh dài gần như không có trường. Một hình trụ có chiều dài bằng đường kính, với 0,293, gần với giá trị $\tfrac13$ của quả cầu.

(d) Ở đây $L/2R = 0{,}1$, và thừa số là $1 - 1/\sqrt{101} = 0{,}900$. Trường tại tâm là $0{,}900 \times \qty{10e-6}{C/m^2}/\varepsilon_0 = \qty{1.02e6}{V/m}$, ngược chiều $\mathbf{P}$. $D = P - \varepsilon_0E = 0{,}0995P = \qty{9.95e-7}{C/m^2}$, cùng chiều $\mathbf{P}$. Ngay bên ngoài giữa mỗi mặt, trường nhỏ hơn nhiều, vì thành phần pháp tuyến của $\mathbf{D}$ liên tục: $E = D/\varepsilon_0 = \qty{1.1e5}{V/m}$. Trường chỉ lớn hơn ở gần vành. Điện tích liên kết trên hai mặt vẫn còn, và các ion trong không khí bị hút về các mặt mang điện và sớm phủ kín chúng.
:::

::: answer exr:fim-air-gap
(a) $D = \qty{2.41e-5}{C/m^2}$, \qty{0.455}{MV/m} trong thuỷ tinh và \qty{2.73}{MV/m} trong không khí. (b) \qty{2.41e-7}{C}, $\mp\qty{2.01e-5}{C/m^2}$ và \qty{241}{pF}. (c) \qty{531}{pF}; không khí gần bị đánh thủng.
:::

::: solution exr:fim-air-gap
(a) Không có điện tích tự do trong khe, nên $D$ như nhau trong thuỷ tinh và trong không khí. Hiệu điện thế là $D(\qty{0.20}{mm}/\varepsilon_0 + \qty{1.0}{mm}/6\varepsilon_0) = \qty{1000}{V}$, nên $D = \qty{2.41e-5}{C/m^2}$. Trường trong không khí là $D/\varepsilon_0 = \qty{2.73}{MV/m}$, và trong thuỷ tinh là \qty{0.455}{MV/m}.

(b) Điện tích tự do là $DA = \qty{2.41e-7}{C}$. Thuỷ tinh có $P = D(1 - 1/6) = \qty{2.01e-5}{C/m^2}$, và hai mặt của nó mang $\mp\qty{2.01e-5}{C/m^2}$, âm trên mặt hướng về bản dương. Điện dung là \qty{241}{pF}.

(c) Khi lấp đầy bằng thuỷ tinh, tụ điện có \qty{531}{pF} và trường trong thuỷ tinh là \qty{1.0}{MV/m}. Lớp không khí mỏng chịu \qty{0.55}{kV} trong số \qty{1}{kV}, và trường trong nó gần ngưỡng đánh thủng của không khí, nên nó có thể phóng tia lửa điện trong khi thuỷ tinh còn xa giới hạn của mình. Một lớp mắc nối tiếp có độ điện thẩm nhỏ sẽ chịu phần lớn trường. Trong tụ điện dầu, các ống hút giữ khe, nhưng bất kì chỗ không khí nào còn sót giữa hai bản, một bọt khí hay một góc chưa được lấp đầy, đều làm giảm $C$ và chịu trường lớn nhất.
:::

::: answer exr:fim-cable
(b) $-\tfrac34\lambda/(2\pi a)$, $+\tfrac14\lambda/(2\pi c)$ và $+\tfrac12\lambda/(2\pi b)$. (c) \qty{3.96}{MV/m} trong cả hai lớp, so với \qty{6.21}{MV/m} với một lớp. (d) \qty{88.1}{pF/m}.
:::

::: solution exr:fim-cable
(a) Định luật Gauss cho $\mathbf{D}$ trên một mặt trụ bán kính $r$ cho $D = \lambda/(2\pi r)$ trong cả hai lớp, hướng theo bán kính. Khi đó $E = \lambda/(2\pi\varepsilon_0\cdot4r)$ trong lớp trong và $\lambda/(2\pi\varepsilon_0\cdot2r)$ trong lớp ngoài.

(b) Lớp trong có $P = \tfrac34D$ và lớp ngoài có $P = \tfrac12D$. Ở mặt sợi dây, $\sigma_\mathrm{b} = -\tfrac34\lambda/(2\pi a)$. Tại $r = c$, lớp trong cho $+\tfrac34D$ và lớp ngoài cho $-\tfrac12D$, nên $\sigma_\mathrm{b} = +\tfrac14\lambda/(2\pi c)$. Tại $r = b$, $\sigma_\mathrm{b} = +\tfrac12\lambda/(2\pi b)$. Tính trên một đơn vị chiều dài, ba phần cộng lại thành $(-\tfrac34 + \tfrac14 + \tfrac12)\lambda = 0$.

(c) Hiệu điện thế là $(\lambda/2\pi\varepsilon_0)[\ln(c/a)/4 + \ln(b/c)/2] = 0{,}6314\,\lambda/(2\pi\varepsilon_0)$. Trường đạt đỉnh tại $r = a$ trong lớp trong và tại $r = c$ trong lớp ngoài, và vì $4a = 2c$ nên hai đỉnh bằng nhau: \qty{3.96}{MV/m} ở \qty{10}{kV}. Một dây cáp một lớp, với bất kì độ điện thẩm nào, có $V/(a\ln(b/a)) = \qty{6.21}{MV/m}$ ở sợi dây.

(d) $C/\ell = 2\pi\varepsilon_0/0{,}6314 = \qty{88.1}{pF/m}$, nằm giữa \qty{69.1}{pF/m} của một lớp duy nhất với $\varepsilon_\mathrm{r} = 2$ và \qty{138}{pF/m} của một lớp với $\varepsilon_\mathrm{r} = 4$. Trường của một lớp duy nhất lớn nhất ở sợi dây, nơi lớp cách điện hỏng trước. Một độ điện thẩm lớn hơn ở gần sợi dây làm giảm trường ở nơi lẽ ra nó lớn nhất, và ở đây cho phép dây cáp chịu hiệu điện thế gấp 1,57 lần với cùng trường đỉnh.
:::

::: answer exr:fim-cavity
(b) $\sigma_\mathrm{b} = -3\varepsilon_0(\varepsilon_\mathrm{r} - 1)E_0\cos\theta/(2\varepsilon_\mathrm{r} + 1)$. (c) $\tfrac37E_0$ tại hai cực và $\tfrac97E_0$ trên xích đạo, lớn nhất.
:::

::: solution exr:fim-cavity
(a) Lấy $V_\text{in} = -Ar\cos\theta$ và $V_\text{out} = -E_0r\cos\theta + B\cos\theta/r^2$. Lúc này vật liệu ở bên ngoài, nên các điều kiện tại $r = a$ là $Aa = E_0a - B/a^2$ và $A = \varepsilon_\mathrm{r}(E_0 + 2B/a^3)$. Điều kiện thứ nhất cho $B/a^3 = E_0 - A$, và điều kiện thứ hai khi đó cho $A(2\varepsilon_\mathrm{r} + 1) = 3\varepsilon_\mathrm{r}E_0$, chính là @eq:fim-cavity.

(b) Pháp tuyến của vật liệu tại thành lỗ hướng vào trong lỗ, $-\hat{\mathbf{r}}$. Trường hướng tâm trong vật liệu tại $r = a$ là $A\cos\theta/\varepsilon_\mathrm{r} = 3E_0\cos\theta/(2\varepsilon_\mathrm{r} + 1)$, nên $\sigma_\mathrm{b} = -\varepsilon_0(\varepsilon_\mathrm{r} - 1)E_r = -3\varepsilon_0(\varepsilon_\mathrm{r} - 1)E_0\cos\theta/(2\varepsilon_\mathrm{r} + 1)$, âm ở thành trên.

(c) Với $\varepsilon_\mathrm{r} = 3$, trường trong lỗ là $\tfrac97E_0$. Tại hai cực, trường trong vật liệu vuông góc với thành lỗ, và $D_\perp$ liên tục, nên nó bằng $\tfrac97E_0/3 = \tfrac37E_0$. Trên xích đạo, trường nằm dọc theo thành lỗ, và $E_\parallel$ liên tục, nên nó bằng $\tfrac97E_0 = 1{,}29E_0$, trường lớn nhất trong vật liệu. Vì lí do này, một bọt khí trong dầu máy biến áp là một điểm yếu: trường trong bọt khí bị nâng lên, và không khí bị đánh thủng ở trường thấp hơn dầu.

(d) Chia điều kiện thứ hai cho $\varepsilon_\mathrm{r}$. Khi đó các điều kiện là các điều kiện của một quả cầu có độ điện thẩm tương đối $1/\varepsilon_\mathrm{r}$ trong chân không, vì chỉ tỉ số của hai độ điện thẩm có mặt. $3/(1/\varepsilon_\mathrm{r} + 2) = 3\varepsilon_\mathrm{r}/(2\varepsilon_\mathrm{r} + 1)$.
:::

::: answer exr:fim-half-filled
(b) $Q/(8\pi a^2)$ ở phía không khí và $3Q/(8\pi a^2)$ ở phía dầu. (c) \qty{4.45}{pF}, gấp đôi \qty{2.23}{pF} trong không khí. (d) Không.
:::

::: solution exr:fim-half-filled
(a) Cho $\mathbf{E} = (k/r^2)\hat{\mathbf{r}}$ ở cả hai nửa. Trường này không có divergence và không có rôta ở ngoài tâm, nên $V = k/r$ thoả mãn phương trình Laplace ở mỗi nửa. Mặt phẳng của dầu đi qua tâm, nên trường hướng tâm nằm dọc theo mặt ấy, như nhau ở hai phía, và thành phần pháp tuyến của $\mathbf{D}$ bằng không ở cả hai phía. Hai mặt cầu là các mặt có $V$ không đổi, như vật dẫn phải có. Mọi điều kiện đều thoả mãn, và theo định lí duy nhất (@sec:bnd-uniqueness) phỏng đoán chính là đáp số.

(b) $D = \varepsilon_0k/a^2$ tại quả cầu trong ở phía không khí và $3\varepsilon_0k/a^2$ ở phía dầu, và đây là các điện tích tự do trên một đơn vị diện tích. Tổng là $2\pi a^2(\varepsilon_0 + 3\varepsilon_0)k/a^2 = 8\pi\varepsilon_0k = Q$. Vậy $\sigma_\mathrm{f} = Q/(8\pi a^2)$ trên nửa trên và $3Q/(8\pi a^2)$ trên nửa dưới.

(c) $V = k(1/a - 1/b)$ cho $C = 8\pi\varepsilon_0/(1/a - 1/b) = \tfrac12(1 + \varepsilon_\mathrm{r})\,C_0$, với $C_0 = 4\pi\varepsilon_0ab/(b - a) = \qty{2.23}{pF}$ trong không khí. Với dầu, $C = \qty{4.45}{pF}$. Hai nửa là hai tụ điện mắc song song.

(d) Không. Chính điện tích tự do cũng không phân bố đều; mật độ của nó ở phía dầu lớn gấp ba. Ở đây $\mathbf{E}$ có đầy đủ tính đối xứng còn $\mathbf{D}$ thì không, và chỉ các điều kiện tại các mặt của dầu mới xác định cách $\mathbf{D}$ chia ra.
:::

::: answer exr:fim-cubic
(c) $1{,}49\,p/(4\pi\varepsilon_0a^3)$ do sáu lưỡng cực gần nhất, so với 4,65 của $P/3\varepsilon_0$. (d) Lớn hơn: tổng đầy đủ thêm một phần ba vào số hạng của Lorentz, $\mathbf{E}_\text{loc} = \mathbf{E} + 1{,}33\,\mathbf{P}/3\varepsilon_0$.
:::

::: hint exr:fim-cubic
Một lưỡng cực $p\hat{\mathbf{z}}$ tại $\mathbf{r}$ tạo ra tại gốc toạ độ thành phần $p(3z^2 - r^2)/(4\pi\varepsilon_0r^5)$ theo $z$, và dấu của $\mathbf{r}$ không làm nó thay đổi. Trong một mạng lập phương, các tổng của $x^2/r^5$, $y^2/r^5$ và $z^2/r^5$ bằng nhau, vì ba trục có thể đổi chỗ cho nhau.
:::

::: answer exr:fim-optical
(a) \qty{26.44}{cm^3/mol}. (b) Nhỏ hơn giá trị tĩnh \qty{1.70}{cm^3/mol}; $n^2 = 2{,}132$ so với 2,238. (c) Chuyển động của các nguyên tử.
:::

::: solution exr:fim-optical
(a) $n^2 = 2{,}132$, và $(n^2 - 1)/(n^2 + 2) \times \qty{96.50}{cm^3/mol} = \qty{26.44}{cm^3/mol}$.

(b) Giá trị tĩnh lớn hơn \qty{1.70}{cm^3/mol}, tức 6 %, và $\varepsilon_\mathrm{r}$ tĩnh, 2,238, lớn hơn $n^2 = 2{,}132$.

(c) Các electron đi theo được một trường ở \qty{5e14}{Hz}, nhưng các nguyên tử thì không. Các liên kết giữa cacbon và clo mang một ít điện tích, và một trường tĩnh kéo giãn và bẻ cong chúng. Các nguyên tử nặng, và dao động riêng của chúng ở gần \qty{1e13}{Hz}, nên ở tần số của ánh sáng chúng không đi theo được, và phần này của sự phân cực bị mất. Ở đây nó là 6 %, và 94 % sự phân cực tĩnh là do các electron.
:::

::: answer exr:fim-water-fit
(a) $a = -31{,}6$, $b = \qty{32700}{K}$, độ lệch tới 0,47. (b) $b = \qty{22100}{K}$, độ lệch tới 5,3. (c) Giảm 14,1 %; $g$ giảm khoảng một phần mười.
:::

::: solution exr:fim-water-fit
(a) $a = -31{,}6$, $b = \qty{32700}{K}$, và độ lệch lớn nhất là 0,47, như ở @fig:fim-water.

(b) Với $a = 1{,}78$, $b = \qty{22100}{K}$, và độ lệch lớn nhất là 5,3. Dữ liệu nằm trên đường cong 4,9 ở \qty{0.1}{°C} và dưới đường cong 5,3 ở \qty{99}{°C}: độ điện thẩm giảm nhanh hơn $1/T$.

(c) $(\varepsilon_\mathrm{r} - 1{,}78)T$ giảm từ \qty{23480}{K} xuống \qty{20170}{K}, tức 14,1 %. Với khối lượng riêng giảm còn 0,959 giá trị ban đầu, $g$ giảm còn $0{,}859/0{,}959 = 0{,}896$ giá trị của nó ở điểm đông đặc, tức khoảng một phần mười.

(d) Giữa \qty{0}{°C} và \qty{100}{°C}, $1/T$ chỉ thay đổi 1,37 lần, và trên một khoảng ngắn như vậy gần như mọi đường cong trơn đều gần với một đường thẳng theo $1/T$. Phép khớp ở (a) tốt là vì $a$ được để tự do nhận một giá trị không có ý nghĩa. Một phép khớp tốt chỉ là bằng chứng cho một mô hình khi các hằng số của nó có ý nghĩa, ở đây là một phần không quay vào khoảng 1,8.
:::

::: answer exr:fim-copper-wire
(a) Bên trong, $H = Is/2\pi a^2$ và $B = \mu_0\mu_rH$; ở mặt dây $B = \qty{2.00}{mT}$. (b) $\chi_mI = \qty{-9.7e-5}{A}$ trong khối, ngược chiều dòng điện, và $\qty{+9.7e-5}{A}$ trên mặt. (c) Nhỏ hơn \qty{19}{nT} ngay bên trong mặt dây, không thay đổi ở bên ngoài.
:::

::: solution exr:fim-copper-wire
(a) Theo tính đối xứng, $\mathbf{H}$ chạy vòng quanh trục, và @eq:mmt-ampere-h trên một đường tròn bán kính $s$ bên trong sợi dây cho $H = Is/2\pi a^2$. Khi đó $B = \mu_0(1 + \chi_m)Is/2\pi a^2$, và ở mặt dây $B = \mu_0I/2\pi a = \qty{2.00}{mT}$. Thừa số $1 + \chi_m$ chỉ làm nó thay đổi ở chữ số thứ sáu.

(b) Trong khối, $\mathbf{J}_\mathrm{b} = \chi_m\mathbf{J}_\mathrm{f}$, tổng cộng $\chi_mI = \qty{-9.7e-5}{A}$, chạy ngược chiều dòng điện vì $\chi_m < 0$. Trên mặt, $\mathbf{M} = \chi_mH(a)\,\hat{\boldsymbol{\phi}}$ và $\hat{\mathbf{n}} = \hat{\mathbf{s}}$, nên $\mathbf{K}_\mathrm{b} = -\chi_mH(a)\,\hat{\mathbf{z}}$. Trên cả chu vi $2\pi a$, dòng này bằng $-\chi_mI = \qty{+9.7e-5}{A}$, cùng chiều dòng điện. Hai dòng cộng lại bằng không.

(c) Bên ngoài sợi dây, dòng điện được bao quanh là $I$, gồm cả dòng tự do lẫn dòng liên kết, nên $B$ không đổi. Ngay bên trong mặt dây, dòng điện liên kết trong khối được bao quanh nhưng dòng trên mặt thì không, và $B$ nhỏ hơn một lượng $|\chi_m| \times \qty{2.00}{mT} = \qty{19}{nT}$. Lượng này nhỏ hơn một phần nghìn từ trường của Trái Đất, và không máy đo nào đặt cạnh một sợi dây có thể tách được nó ra.
:::

::: answer exr:fim-iron-ball
(a) $M = \qty{2380}{A/m}$, $B = \qty{2.99}{mT}$. (b) \qty{2.99}{mT} ở hai cực, \qty{3.0}{\micro T} ở xích đạo. (c) $M = \qty{3.74e4}{A/m}$, $B = \qty{47.0}{mT}$. (d) Với một vật dài có $N_\mathrm{d}\chi_m \ll 1$, hoặc một vòng kín.
:::

::: solution exr:fim-iron-ball
(a) Từ trường ở xa là $H_0 = B_0/\mu_0 = \qty{796}{A/m}$. Bên trong, $\mathbf{H} = \mathbf{H}_0 - \mathbf{M}/3$ và $\mathbf{M} = \chi_m\mathbf{H}$, nên $M = \chi_mH_0/(1 + \chi_m/3) = 2{,}991H_0 = \qty{2380}{A/m}$. Khi đó $B = \mu_0(H + M) = \mu_0(H_0 + \tfrac23M) = \qty{2.99}{mT}$.

(b) Ở hai cực, $B_\perp$ không nhảy, nên từ trường ngay bên ngoài là \qty{2.99}{mT}. Ở xích đạo, thành phần dọc theo mặt là $H_\parallel$, thành phần này không nhảy. Bên trong, $H = H_0 - M/3 = 0{,}0030H_0$, nên bên ngoài $B = \mu_0H = \qty{3.0}{\micro T}$. Quả cầu hút các đường sức vào trong nó qua hai cực, và gần như không còn đường nào đi qua bên cạnh xích đạo của nó.

(c) Với $N_\mathrm{d} = 0{,}0203$ từ @eq:fim-prolate, $M = \chi_mH_0/(1 + N_\mathrm{d}\chi_m) = 47{,}0H_0 = \qty{3.74e4}{A/m}$. Bên trong, $B = \mu_0(H_0 - N_\mathrm{d}M + M) = 47{,}0B_0 = \qty{47.0}{mT}$.

(d) Thừa số $\mu_r$ đúng khi $N_\mathrm{d}\chi_m \ll 1$, ở đây là khi $N_\mathrm{d}$ nhỏ hơn hẳn $10^{-3}$. Điều đó đòi hỏi một vật dài gấp hàng trăm lần bề rộng, hoặc một vòng sắt kín hoàn toàn không có đầu, như lõi của máy biến áp.
:::

::: answer exr:fim-earth
(a) $M = \qty{71.0}{A/m}$. (b) \qty{59.5}{\micro T}. (c) Không.
:::

::: solution exr:fim-earth
(a) Trên xích đạo của một quả cầu được từ hoá đều, từ trường bên ngoài là $\tfrac13\mu_0M$, nên $M = 3B_0/\mu_0 = 3 \times \qty{29733e-9}{T}/\mu_0 = \qty{71.0}{A/m}$.

(b) Ở hai cực, từ trường lưỡng cực lớn gấp đôi từ trường trên xích đạo, \qty{59.5}{\micro T}, bằng $\tfrac23\mu_0M$.

(c) Giá trị của $M$ nhỏ, khoảng $4 \times 10^{-5}$ độ từ hoá bão hoà của sắt. Nhưng lõi Trái Đất nóng hơn nhiều so với nhiệt độ Curie của sắt, nên sắt trong lõi hoàn toàn không giữ được một độ từ hoá lâu dài nào. Từ trường phải đến từ các dòng điện chạy trong lõi ngoài lỏng, được duy trì nhờ chuyển động của lõi ấy.
:::

::: answer exr:fim-magnet-gap
(a) $B_\mathrm{m} = -\mu_0(L_\mathrm{m}/g)H_\mathrm{m}$. (b) \qty{0.915}{T} và \qty{0.634}{T}. (c) \qty{0.707}{T} trong nam châm và \qty{1.41}{T} trong khe.
:::

::: solution exr:fim-magnet-gap
(a) Với $\mathbf{H} = 0$ trong sắt và không có dòng điện tự do, vòng kín cho $H_\mathrm{m}L_\mathrm{m} + H_\mathrm{g}g = 0$. Cùng một từ thông đi qua nam châm và khe, nên khi diện tích bằng nhau thì $B_\mathrm{g} = B_\mathrm{m}$, và trong khe $H_\mathrm{g} = B_\mathrm{m}/\mu_0$. Khi đó $B_\mathrm{m} = -\mu_0(L_\mathrm{m}/g)H_\mathrm{m}$, một đường tải có độ dốc $-\mu_0L_\mathrm{m}/g$.

(b) Với @eq:fim-recoil, giao điểm nằm ở $B = B_\mathrm{r}/(1 + \mu_\text{rec}g/L_\mathrm{m})$. Khi $g = \qty{2.0}{mm}$, giá trị này là \qty{0.915}{T}, và khi $g = \qty{5.0}{mm}$ là \qty{0.634}{T}. Một khe rộng hơn kéo nam châm đi xuống dọc theo đường của nó.

(c) Từ thông cho $B_\mathrm{g} = 2B_\mathrm{m}$, và vòng kín cho $H_\mathrm{m} = -2B_\mathrm{m}g/\mu_0L_\mathrm{m}$. Với @eq:fim-recoil, $B_\mathrm{m} = B_\mathrm{r}/(1 + 2\mu_\text{rec}g/L_\mathrm{m}) = \qty{0.707}{T}$, và $B_\mathrm{g} = \qty{1.41}{T}$. Từ trường trong khe lớn hơn cảm ứng từ dư của nam châm, với cái giá là một khe nhỏ hơn.
:::

::: answer exr:fim-shield-pipe
(a) $S = 10{,}7$, so với 11,0 theo dạng thành mỏng. (b) Quả cầu có $S = 13{,}8$; thành của nó chỉ phải mang một nửa từ thông trên một đơn vị diện tích. (c) $B_0$, không che chắn.
:::

::: solution exr:fim-shield-pipe
(a) Với $a/b = 50/51$, $S = [1001^2 - 0{,}9612 \times 999^2]/4000 = 10{,}7$. Dạng thành mỏng cho $1 + 1000 \times 1/(2 \times 50) = 11{,}0$, gần bằng.

(b) Quả cầu cho 13,8, lớn hơn gần đúng theo tỉ số của các dạng thành mỏng, $\tfrac23/\tfrac12 = \tfrac43$. Một ống thu từ thông $2aB_0$ trên một đơn vị chiều dài và dẫn nó vòng qua hai thành dày $t$. Một quả cầu thu $\pi a^2B_0$ và dẫn nó qua một vành thành có diện tích $2\pi at$, tức một nửa từ thông trên một đơn vị diện tích thành. Thành phải mang càng ít thì $H$ trong nó càng nhỏ, và phần từ trường lọt tới khoảng rỗng càng ít.

(c) Dọc theo trục, các thành song song với từ trường, và $H_\parallel$ liên tục qua cả hai thành. Vậy $H$ trong khoảng rỗng là $H_0$ và $B = B_0$: ở xa hai đầu, ống hoàn toàn không che chắn từ trường dọc theo trục của nó. Một màn chắn từ phải khép kín quanh không gian mà nó bảo vệ, hoặc phải dài và có nắp đậy.
:::

::: answer exr:fim-spinning
(a) $\mathbf{K} = (Q\omega/4\pi R)\sin\theta\,\hat{\boldsymbol{\phi}}$. (b) $M = Q\omega/4\pi R$. (c) $\mathbf{B} = \mu_0Q\boldsymbol{\omega}/6\pi R$, $\mathbf{m} = QR^2\boldsymbol{\omega}/3$. (d) \qty{8.4e-10}{T}, khoảng 1/60 000 từ trường của Trái Đất, \qty{50}{\micro T}.
:::

::: hint exr:fim-spinning
Điện tích trên một đơn vị diện tích là $\sigma = Q/4\pi R^2$, và một điểm ở góc cực $\theta$ chuyển động với tốc độ $\omega R\sin\theta$, nên $K = \sigma\omega R\sin\theta$. Dòng điện liên kết của một quả cầu được từ hoá đều là $M\sin\theta$ theo cùng chiều, nên hai dòng điện là một khi $M = \sigma\omega R$. Khi đó từ trường bên trong là $\tfrac23\mu_0M$ và mômen là $\tfrac43\pi R^3M$, như với quả cầu. Ở (d), $\omega = 2\pi \times \qty{100}{s^{-1}}$.
:::
