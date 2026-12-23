---
title: Lời giải
source: content/F3-mathematical-methods-for-physics-i/08-integral-theorems/solutions.md
source_hash: "6d0c91b9"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ith-ready
1. $\nabla\cdot\mathbf{F} = 2x + x + 1 = 3x + 1$. Trong rôta, chỉ có $\partial F_y/\partial x = y$ khác không, nên $\nabla\times\mathbf{F} = y\,\hat{\mathbf{z}}$.
2. Trên hình vuông, $\mathbf{F}\cdot\hat{\mathbf{z}} = z = 2$ tại mọi điểm, và diện tích là 1, nên thông lượng là 2.
3. Với $x = 2\cos\varphi$ và $y = 2\sin\varphi$, $-y\,\mathrm{d}x + x\,\mathrm{d}y = 4\,\mathrm{d}\varphi$, và lưu số là $8\pi$.
4. $\int_0^{2\pi}\int_0^\pi\int_0^a r^2\sin\theta\,\mathrm{d}r\,\mathrm{d}\theta\,\mathrm{d}\varphi = 2\pi \times 2 \times a^3/3 = 4\pi a^3/3$.
5. $\hat{\mathbf{n}} = (x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}} + z\,\hat{\mathbf{z}})/a = \mathbf{r}/a$, hướng ra xa tâm.
:::

::: answer chk:ith-divergence
1. $\nabla\cdot\mathbf{F} = 3(x^2 + y^2 + z^2) = 3r^2$, nên thông lượng là $\int_0^a 3r^2 \cdot 4\pi r^2\,\mathrm{d}r = 12\pi a^5/5$.
2. $\nabla\cdot\mathbf{c} = 0$, nên thông lượng bằng không. Với một hộp có các mặt $A_i$ và các pháp tuyến $\hat{\mathbf{n}}_i$, thông lượng là $\mathbf{c}\cdot\sum_i A_i\hat{\mathbf{n}}_i = 0$ với mọi $\mathbf{c}$. Vậy $\sum_i A_i\hat{\mathbf{n}}_i = \mathbf{0}$: các mặt của một mặt kín, mỗi mặt nhân với pháp tuyến hướng ra ngoài của nó, cộng lại bằng không.
3. $\nabla\cdot\mathbf{F} = 0$, nên thông lượng bằng không. Không cần tích phân: trên các mặt $x = \pm 1$, thành phần pháp tuyến $F_x = y$ nhận các giá trị đối nhau tại $y$ và $-y$, nên mỗi mặt cho không. Các mặt khác cũng cho không theo cùng cách đó.
:::

::: answer chk:ith-gauss-law
1. Thông lượng ra khỏi hình lập phương là $q/\varepsilon_0$, và sáu mặt như nhau, nên mỗi mặt cho $q/(6\varepsilon_0)$. Với điện tích ở sát một góc bên trong hình lập phương, ba mặt gần nhất nhận phần lớn thông lượng, nhưng định luật Gauss chỉ đếm điện tích bên trong, nên tổng vẫn là $q/\varepsilon_0$.
2. $\rho_q = \varepsilon_0\,\partial E_x/\partial x = 2\varepsilon_0 E_0 x/a^2$. Tích phân của nó trên hình lập phương là $(2\varepsilon_0 E_0/a^2)(a^2/2)\,a^2 = \varepsilon_0 E_0 a^2$. Theo thông lượng: mặt $x = a$ cho $E_0 a^2$, mặt $x = 0$ cho 0, và các mặt khác song song với trường. Vậy $Q_\text{enc} = \varepsilon_0 E_0 a^2$ theo cả hai cách.
3. Trong Trái Đất thực, đường cong của @fig:ith-earth-gravity đi lên ngay dưới bề mặt: PREM cho \qty{9.829}{m/s^2} ở độ sâu \qty{3}{km}, so với \qty{9.822}{m/s^2} tại bề mặt. Lớp \qty{3}{km} trên cùng của mô hình này là đại dương, nhẹ hơn nhiều so với hai phần ba khối lượng riêng trung bình (@exr:ith-core-planet). Trong đá có khối lượng riêng \qty{2600}{kg/m^3}, $g$ tăng khoảng 0,03 phần trăm khi đi xuống \qty{3}{km}. Trong một Trái Đất đồng chất, $g \propto r$ giảm $3/6371$, tức 0,05 phần trăm.
:::

::: answer chk:ith-continuity
1. Nước là một chất lỏng ở cùng độ sâu, nên theo @eq:ith-pipe, bề rộng nhân với tốc độ không đổi: $v = 20 \times 1{,}5/50$ tính bằng mét trên giây, tức \qty{0.60}{m/s}.
2. $\nabla\cdot\mathbf{v} = k - k = 0$, đúng định luật cho một chất lỏng. Dòng chảy thứ hai có $\nabla\cdot\mathbf{v} = 2k$: chất lỏng sẽ phải được tạo ra tại mọi điểm, nên nó vi phạm định luật.
:::

::: answer chk:ith-stokes
1. Cạnh trên trục $x$ có $y = 0$ và $\mathrm{d}y = 0$, và cạnh trên trục $y$ có $x = 0$ và $\mathrm{d}x = 0$: cả hai cho không. Trên cạnh xiên, $x = a(1 - t)$ và $y = bt$ cho $x\,\mathrm{d}y - y\,\mathrm{d}x = ab\,\mathrm{d}t$. Vậy $A = \tfrac12 ab$.
2. Với $x = \cos\varphi$ và $y = \sin\varphi$, $y\,\mathrm{d}x = -\sin^2\varphi\,\mathrm{d}\varphi$, và lưu số là $-\pi$. Theo định lí Stokes, $\nabla\times\mathbf{F} = -\hat{\mathbf{z}}$, và thông lượng của nó qua đĩa đơn vị là $-\pi$.
3. Với một mặt kín $S$ bao quanh $V$, $\oint_S (\nabla\times\mathbf{F})\cdot\hat{\mathbf{n}}\,\mathrm{d}A = \int_V \nabla\cdot(\nabla\times\mathbf{F})\,\mathrm{d}V = 0$, vì divergence của một rôta bằng không. Theo ngôn ngữ của định lí Stokes, một mặt kín không có biên.
:::

::: answer chk:ith-faraday-ampere
1. $E = r\dot{B}/2$ với $r = \qty{0.020}{m}$ cho \qty{0.0050}{V/m}. Hình vuông có diện tích \qty{1.6e-3}{m^2} và nằm bên trong đường tròn của hình, nên suất điện động là $\qty{1.6e-3}{m^2} \times \qty{0.50}{T/s} = \qty{8.0e-4}{V}$. Trong một $\dot{B}$ đều, suất điện động phụ thuộc vào diện tích của vòng, không phụ thuộc vào hình dạng của nó.
2. $\nabla\times\mathbf{B} = k(1 + 1)\,\hat{\mathbf{z}} = 2k\,\hat{\mathbf{z}}$, nên $\mathbf{J} = (2k/\mu_0)\,\hat{\mathbf{z}}$: dọc theo $+z$ khi $k > 0$.
3. Trong tọa độ trụ, rôta của $F_\varphi\,\hat{\boldsymbol{\varphi}}$ có thành phần $z$ là $(1/s)\,\mathrm{d}(sF_\varphi)/\mathrm{d}s$, và $sF_\varphi = 1$ không đổi, nên rôta bằng không. Lưu số là $\int_0^{2\pi} (1/s)\,s\,\mathrm{d}\varphi = 2\pi$. Định lí Stokes không áp dụng được trên đĩa, vì trường không xác định trên trục.
:::

::: answer chk:ith-no-monopoles
1. Trường thứ nhất có divergence $B_0(1 + 1 - 2)/a = 0$ và có thể là một từ trường. Trường thứ hai có $3B_0/a$, và không phải là từ trường.
2. Thông lượng ra khỏi hộp kín bằng không, nên mặt đáy cho $0 - 1{,}2 + 0{,}3$ tính bằng micrôvêbe, \qty{-0.9}{\mu Wb}: đi vào hộp.
3. Từ kế có nhiễu và độ lệch, vị trí và góc đặt máy hơi sai, và chỉ vài số đọc phải đại diện cho cả một mặt, tức là sai số của một lưới thô. Hãy tìm độ bất định của mỗi mặt, cộng chúng theo căn bậc hai của tổng bình phương, và chấp nhận giá trị không nếu tổng nằm trong khoảng hai lần độ bất định đó.
:::

## Bài tập

::: answer exr:ith-box-sphere
(a) 6. (b) Divergence 3 tại tâm nhân với thể tích 2. (c) 0 và $4\pi$.
:::

::: solution exr:ith-box-sphere
(a) Thành phần pháp tuyến hướng ra ngoài là $2y$ trên $x = 2$, $-y$ trên $x = 1$, $2z$ trên $y = 2$ và $x$ trên $z = 1$, chúng cho 4, $-2$, 1 và 3. Các mặt $y = 0$ và $z = 0$ cho 0, nên thông lượng là 6. Divergence $x + y + z$ có tích phân bằng 2 nhân với giá trị trung bình $1{,}5 + 1 + 0{,}5$, lại bằng 6. (b) Tại tâm $(1{,}5;\ 1;\ 0{,}5)$, divergence là 3, và $3 \times 2 = 6$. Giá trị trung bình của một hàm tuyến tính trên một miền đối xứng qua tâm của nó là giá trị của hàm tại tâm. Một divergence như $3r^2$ của @chk:ith-divergence có giá trị trung bình lớn hơn. (c) Trên quả cầu có tâm tại gốc, $x + y + z$ âm và dương bù trừ nhau, nên thông lượng là 0. Với tâm tại $(1, 1, 1)$, thông lượng là $3 \times 4\pi/3 = 4\pi$.
:::

::: answer exr:ith-cone-volume
(a) $V = Ah/3$. (b) $\ell^3$. (c) Dời gốc tọa độ thì tích phân thay đổi thêm $\mathbf{c}\cdot\oint_S\hat{\mathbf{n}}\,\mathrm{d}A = 0$; quả cầu cho $4\pi a^3/3$ theo cả hai cách.
:::

::: solution exr:ith-cone-volume
(a) Mỗi điểm của mặt bên nằm trên một đường thẳng từ đỉnh, đường này nằm trọn trong mặt, nên tại đó $\mathbf{r}\cdot\hat{\mathbf{n}} = 0$. Trên đáy, $\mathbf{r}\cdot\hat{\mathbf{n}} = h$ tại mọi điểm. Vậy $V = \tfrac13 hA$, với mọi hình dạng của đáy. (b) Ba mặt đi qua góc cho không. Mỗi mặt trong ba mặt còn lại có $\mathbf{r}\cdot\hat{\mathbf{n}} = \ell$ và diện tích $\ell^2$, nên $V = \tfrac13 \times 3\ell^3 = \ell^3$. (c) Dời gốc tới $\mathbf{c}$ làm tích phân thay đổi một lượng $-\mathbf{c}\cdot\oint_S \hat{\mathbf{n}}\,\mathrm{d}A$, lượng này bằng không theo @chk:ith-divergence. Với một quả cầu có tâm tại gốc, $\mathbf{r}\cdot\hat{\mathbf{n}} = a$, và $V = \tfrac13 a \cdot 4\pi a^2 = 4\pi a^3/3$. Với gốc trên mặt cầu, $\mathbf{r} = \mathbf{c} + a\hat{\mathbf{n}}$ với $\lvert\mathbf{c}\rvert = a$. Phần $\mathbf{c}\cdot\hat{\mathbf{n}}$ có trung bình bằng không trên mặt cầu, và phần $a$ lại cho $4\pi a^3/3$.
:::

::: answer exr:ith-cloud-layer
(a) $E_z = \rho_q z/\varepsilon_0$ bên trong, $\pm\rho_q d/\varepsilon_0$ bên ngoài. (b) \qty{5.65e4}{V/m} và \qty{2.82e4}{V/m}. (c) $\mathrm{d}E_z/\mathrm{d}z = \rho_q/\varepsilon_0$. (d) Khoảng \qty{20}{C} và \qty{441}{V/m}.
:::

::: solution exr:ith-cloud-layer
(a) Theo tính đối xứng, trường thẳng đứng, hướng ra xa mặt phẳng giữa, và có cùng độ lớn tại $\pm z$. Một hộp có hai mặt nằm ngang diện tích $A$ tại $\pm z$ cho $2E A = Q_\text{enc}/\varepsilon_0$, với $Q_\text{enc} = \rho_q \cdot 2zA$ bên trong lớp:
$$ E_z = \frac{\rho_q z}{\varepsilon_0} \quad (\lvert z \rvert \le d) , \qquad \lvert E_z \rvert = \frac{\rho_q d}{\varepsilon_0} \quad (\lvert z \rvert \ge d) . $$
(b) Tại mép và xa hơn, trường là \qty{5.65e4}{V/m}. Tại $z = \qty{250}{m}$, nó bằng một nửa giá trị đó, \qty{2.82e4}{V/m}. (c) $\nabla\cdot\mathbf{E} = \mathrm{d}E_z/\mathrm{d}z = \rho_q/\varepsilon_0$ bên trong, và 0 bên ngoài, nơi không có điện tích. (d) Điện tích trên một đơn vị diện tích là $2\rho_q d = \qty{1.0e-6}{C/m^2}$, và một đĩa bán kính \qty{2.5}{km} chứa \qty{19.6}{C}. Tại \qty{20}{km}, nó cho $Q/(4\pi\varepsilon_0 r^2) = \qty{441}{V/m}$, yếu hơn trên một trăm lần. Mô hình tấm phẳng đúng ở gần lớp và xa các mép của nó, trong phạm vi nhỏ hơn nhiều so với \qty{2.5}{km}. Ở xa hơn, mặt đất, một vật dẫn, và điện tích âm ở thấp hơn trong đám mây làm thay đổi trường.
:::

::: hint exr:ith-shell-hole
Vỏ có lỗ là vỏ nguyên vẹn cộng với một đĩa nhỏ có điện tích $-\sigma\pi b^2$ tại chỗ của lỗ, với $\sigma = Q/(4\pi R^2)$. Một đĩa tích điện phẳng không có trường trong chính mặt phẳng của nó tại tâm của nó.
:::

::: answer exr:ith-shell-hole
(a) Tính đối xứng bị mất. (b) \qty{4.44}{V/m}, hướng về phía lỗ. (c) \qty{1997}{V/m}, hướng ra ngoài, bằng một nửa của \qty{3994}{V/m}.
:::

::: solution exr:ith-shell-hole
(a) Với vỏ nguyên vẹn, tính đối xứng làm trường hướng theo bán kính với một độ lớn duy nhất trên mỗi mặt cầu, nên thông lượng bằng không buộc trường bằng không. Khi có lỗ, tính đối xứng này không còn, và thông lượng bằng không chỉ cho biết thông lượng đi vào mặt cầu bằng thông lượng đi ra. (b) $\sigma = Q/(4\pi R^2) = \qty{3.537e-8}{C/m^2}$. Vỏ có lỗ là vỏ nguyên vẹn, không có trường bên trong, cộng với điện tích $-\sigma\pi b^2 = \qty{-1.111e-11}{C}$ tại lỗ. Tại tâm, điện tích này cho
$$ E = \frac{\sigma\pi b^2}{4\pi\varepsilon_0 R^2} = \frac{\sigma b^2}{4\varepsilon_0 R^2} = \qty{4.44}{V/m} , $$
hướng về phía lỗ, vì điện tích là âm. (c) Ngay bên ngoài vỏ nguyên vẹn, trường là $\sigma/\varepsilon_0 = \qty{3994}{V/m}$, và bên trong nó bằng không. Riêng đĩa nhỏ cho $\sigma/(2\varepsilon_0)$ hướng ra xa nó ở mỗi phía, theo định luật Gauss trên một hộp dẹt. Vậy phần còn lại của vỏ cho $\sigma/(2\varepsilon_0)$ hướng ra ngoài ở cả hai phía. Trong lỗ chỉ có phần còn lại tác dụng, vì đĩa không cho gì trong chính mặt phẳng của nó: \qty{1997}{V/m}, hướng ra ngoài.
:::

::: hint exr:ith-core-planet
Khối lượng bên trong $r$ có $\mathrm{d}M/\mathrm{d}r = 4\pi r^2\rho(r)$. Viết $g = GM(r)/r^2$, và lưu ý rằng $g/r = \tfrac43\pi G\bar\rho$.
:::

::: answer exr:ith-core-planet
(a) $\rho_c = \qty{10990}{kg/m^3}$, $\rho_m = \qty{4447}{kg/m^3}$. (c) Nó giảm, xuống \qty{9.30}{m/s^2} tại \qty{4987}{km}. (d) PREM giữ giữa \qty{9.94}{m/s^2} và \qty{10.02}{m/s^2} trong phần lớn lớp manti.
:::

::: solution exr:ith-core-planet
(a) $M = GM/G = \qty{5.972e24}{kg}$. Thể tích của nhân $\tfrac43\pi r_c^3 = \qty{1.765e20}{m^3}$ cho $\rho_c = \qty{10990}{kg/m^3}$. Lớp manti chứa $M - M_c = \qty{4.032e24}{kg}$ trong $\tfrac43\pi(R^3 - r_c^3) = \qty{9.07e20}{m^3}$, nên $\rho_m = \qty{4447}{kg/m^3}$. (b) Định luật Gauss trên một mặt cầu bán kính $r$ cho $g = GM(r)/r^2$. Khi đó
$$ \frac{\mathrm{d}g}{\mathrm{d}r} = \frac{G}{r^2}\frac{\mathrm{d}M}{\mathrm{d}r} - \frac{2GM}{r^3} = 4\pi G\rho - \frac{2g}{r} = 4\pi G\left(\rho - \tfrac23\bar\rho\right) , $$
vì $M = \tfrac43\pi r^3\bar\rho$. Vậy $g$ tăng theo hướng ra ngoài ở nơi khối lượng riêng tại chỗ lớn hơn hai phần ba khối lượng riêng trung bình bên trong. (c) Ngay phía trên nhân, $\bar\rho = \rho_c$, và $\rho_m/\rho_c = 0{,}40 < \tfrac23$, nên $g$ giảm theo hướng ra ngoài từ \qty{10.69}{m/s^2}. Trong lớp manti, $g = G(M_c - \tfrac43\pi\rho_m r_c^3)/r^2 + \tfrac43\pi G\rho_m r$. Nó nhỏ nhất tại nơi $r^3 = 2(M_c - \tfrac43\pi\rho_m r_c^3)/(\tfrac43\pi\rho_m)$, tại $r = \qty{4987}{km}$, nơi $\bar\rho = \tfrac32\rho_m = \qty{6671}{kg/m^3}$ và $g = \qty{9.30}{m/s^2}$. Rồi $g$ tăng lên \qty{9.820}{m/s^2} tại bề mặt. (d) Trong PREM, $g$ giảm từ \qty{10.69}{m/s^2} xuống \qty{9.94}{m/s^2} gần \qty{4880}{km}, tăng lên \qty{10.02}{m/s^2} tại đỉnh của manti dưới, và giảm xuống \qty{9.82}{m/s^2} tại bề mặt. Manti của PREM đặc hơn ở dưới sâu, từ \qty{5567}{kg/m^3} tại nhân đến khoảng \qty{3400}{kg/m^3} gần đỉnh, vì đá bị nén thay đổi cấu trúc tinh thể. Điều này giữ $g$ trong manti cao hơn so với mô hình chỉ có một khối lượng riêng.
:::

::: answer exr:ith-capacitor
(a) $Q = I_0\tau(1 - e^{-t/\tau})$: \qty{5.06e-10}{C} tại $t = \tau$, \qty{8.0e-10}{C} lúc cuối. (b) \qty{9.04e3}{V/m} và \qty{9.0}{V}. (c) \qty{9.04e4}{V/(m s)} tại $t = 0$.
:::

::: solution exr:ith-capacitor
(a) Không có dòng điện nào rời khỏi bản, nên $\mathrm{d}Q/\mathrm{d}t = I$, và $Q = I_0\tau(1 - e^{-t/\tau})$. Với $I_0\tau = \qty{8.0e-10}{C}$, $Q(\tau) = 0{,}632 \times \qty{8.0e-10}{C} = \qty{5.06e-10}{C}$, và cuối cùng $Q$ bằng \qty{8.0e-10}{C}. (b) Giả thiết rằng trường bằng không trong kim loại, điều này gần đúng khi điện tích tăng chậm như thế này. Cũng giả thiết rằng trường bằng không bên ngoài cặp bản và đều giữa chúng, điều này đúng ở xa các mép khi khe nhỏ hơn nhiều so với các bản. Khi đó một hộp có một mặt diện tích $A'$ trong khe có thông lượng $EA'$ và chứa $QA'/A$, nên $E = Q/(\varepsilon_0 A)$. Lúc cuối, $E = \qty{9.04e3}{V/m}$ và $Ed = \qty{9.0}{V}$. (c) $\varepsilon_0 A\,\partial E/\partial t = \mathrm{d}Q/\mathrm{d}t = I$. Tại $t = 0$, $\partial E/\partial t = I_0/(\varepsilon_0 A) = \qty{9.04e4}{V/(m s)}$. Số hạng Maxwell $\mu_0\varepsilon_0\,\partial\mathbf{E}/\partial t$ có thông lượng $\mu_0 I$ qua cái túi giữa hai bản, bằng $\mu_0 I$ qua đĩa phẳng mà dây dẫn cắt qua. Vậy hai mặt cho cùng một lưu số, như định lí Stokes đòi hỏi.
:::

::: answer exr:ith-field-area
(b) \qty{4350}{m^2}. (c) \qty{-4350}{m^2}. (d) \qty{105}{m^2}, 2,4 phần trăm.
:::

::: solution exr:ith-field-area
(a) Trên cạnh, đặt $x = x_1 + t(x_2 - x_1)$ và $y = y_1 + t(y_2 - y_1)$ với $0 \le t \le 1$. Khi đó $x\,\mathrm{d}y - y\,\mathrm{d}x = (x_1 y_2 - x_2 y_1)\,\mathrm{d}t$ tại mỗi $t$. Một nửa của nó, cộng trên các cạnh, là @eq:ith-area cho đa giác. (b) Năm cạnh cho 0, 2400, 4400, 1900 và 0, tính bằng mét vuông. Một nửa của tổng là \qty{4350}{m^2}. (c) Mỗi số hạng đổi dấu, và tổng cho \qty{-4350}{m^2}: dấu cho biết chiều đi. (d) Một thay đổi $\delta x$ của đỉnh $i$ làm $A$ thay đổi $\tfrac12\,\delta x\,(y_{i+1} - y_{i-1})$. Ở đây đó là $\tfrac12 \times \qty{3}{m} \times \qty{70}{m} = \qty{105}{m^2}$, 2,4 phần trăm. Một sai số dọc theo đường thẳng nối hai đỉnh kề của một đỉnh không làm thay đổi gì. Một sai số vuông góc với đường thẳng đó làm thay đổi nhiều nhất, và càng nhiều hơn khi hai đỉnh kề cách xa nhau.
:::

::: answer exr:ith-vortex
(b) $2\pi$. (c) 0. (d) Định lí Green cho không với miền có lỗ, nên hình vuông và đường tròn có cùng lưu số.
:::

::: solution exr:ith-vortex
(a) $\partial F_y/\partial x$ và $\partial F_x/\partial y$ đều bằng $(y^2 - x^2)/(x^2 + y^2)^2$, nên rôta bằng không ở mọi nơi ngoài gốc. (b) Trên cạnh phải, $F_y = 1/(1 + y^2)$, điều này cho $\int_{-1}^1 \mathrm{d}y/(1 + y^2) = \pi/2$. Bốn cạnh như nhau, và tổng là $2\pi$. (c) Cạnh dưới cho 0, cạnh phải cho $\int_0^1 3\,\mathrm{d}y/(9 + y^2) = \arctan\tfrac13$, cạnh trên cho $\arctan 3 - \arctan 2$, và cạnh trái cho $-\arctan\tfrac12$. Tổng bằng không, vì $\arctan\tfrac13 = \pi/2 - \arctan 3$ và $\arctan\tfrac12 = \pi/2 - \arctan 2$, đúng như định lí Green nói cho một hình vuông không chứa gốc. (d) Biên của miền giữa hai vòng là hình vuông theo chiều ngược chiều kim đồng hồ và đường tròn theo chiều kim đồng hồ. Rôta bằng không trong miền, nên định lí Green cho $\Gamma_\text{vuông} - \Gamma_\text{tròn} = 0$. Trên đường tròn bán kính $s$, trường có độ lớn $1/s$ dọc theo đường tròn, nên $\Gamma_\text{tròn} = 2\pi$. Mọi vòng đi một lần quanh gốc đều so sánh được với một đường tròn nhỏ theo cùng cách đó. Đây là trường bên ngoài một dây dẫn thẳng, @ex:ith-wire.
:::

::: answer exr:ith-bowl
(a), (b) và (c) $3\pi/2$. (d) Rôta thêm vào $(-x, 0, z)$ có thông lượng $\tfrac{2\pi}{3} - \tfrac{2\pi}{3} = 0$ qua cái bát.
:::

::: solution exr:ith-bowl
(a) Với $x = \cos\varphi$ và $y = \sin\varphi$, $\mathbf{F}\cdot\mathrm{d}\mathbf{r} = (\sin^4\varphi + \cos^4\varphi)\,\mathrm{d}\varphi$. Giá trị trung bình của $\sin^4\varphi + \cos^4\varphi = 1 - 2\sin^2\varphi\cos^2\varphi$ là $\tfrac34$, nên lưu số là $3\pi/2$. (b) $\nabla\times\mathbf{F} = 3(x^2 + y^2)\,\hat{\mathbf{z}} = 3s^2\,\hat{\mathbf{z}}$, và thông lượng của nó qua đĩa là $\int_0^1 3s^2 \cdot 2\pi s\,\mathrm{d}s = 3\pi/2$. (c) Trên cái bát, $\hat{\mathbf{z}}\cdot\hat{\mathbf{n}} = \cos\theta$, $s = \sin\theta$ và $\mathrm{d}A = \sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi$. Thông lượng là $2\pi\int_0^{\pi/2} 3\sin^3\theta\cos\theta\,\mathrm{d}\theta = 2\pi \times \tfrac34 = 3\pi/2$. (d) Số hạng mới bằng không trên mặt phẳng $z = 0$, nên lưu số không thay đổi. Rôta của nó $(-x, 0, z)$ không có thành phần $z$ trên đĩa. Trên cái bát, thông lượng của nó là $\int (z^2 - x^2)\,\mathrm{d}A$. Trên toàn mặt cầu, $x^2$ và $z^2$ mỗi hàm có tích phân $4\pi/3$, và cái bát có một nửa của mỗi tích phân. Vậy thay đổi là $2\pi/3 - 2\pi/3 = 0$.
:::

::: answer exr:ith-coax
(a) $\mu_0 Is/(2\pi a^2)$, $\mu_0 I/(2\pi s)$ và 0. (b) \qty{4.0e-4}{T}, \qty{8.0e-4}{T} và \qty{1.74e-4}{T}. (c) \qty{6.10e-7}{Wb/m}.
:::

::: solution exr:ith-coax
(a) Theo tính đối xứng, $B$ chạy vòng quanh trục và chỉ phụ thuộc vào $s$, nên một đường tròn bán kính $s$ có lưu số $2\pi sB$. Nó bao quanh dòng điện $I s^2/a^2$ bên trong dây, $I$ trong khe và $I - I = 0$ bên ngoài:
$$ B = \frac{\mu_0 I s}{2\pi a^2} \quad (s < a) , \qquad B = \frac{\mu_0 I}{2\pi s} \quad (a < s < b) , \qquad B = 0 \quad (s > b) . $$
(b) $\mu_0 I/(2\pi) = \qty{4.0e-7}{T m}$, nên $B(a/2) = \qty{4.0e-4}{T}$, $B(a) = \qty{8.0e-4}{T}$ và $B(b) = \qty{1.74e-4}{T}$. Các giá trị này gấp 8, 16 và 3,5 lần từ trường của Trái Đất. (c) Trường cắt dải vuông góc, nên từ thông trên một mét là $\int_a^b \mu_0 I/(2\pi s)\,\mathrm{d}s = (\mu_0 I/2\pi)\ln(b/a)$. Với $\ln 4{,}6 = 1{,}526$, giá trị này là \qty{6.10e-7}{Wb/m}. Chia cho dòng điện, nó cho phần độ tự cảm do khe, khoảng \qty{0.3}{\mu H} trên một mét. (d) Một đường tròn bao quanh toàn bộ cáp không bao quanh dòng điện tổng nào, nên trường bên ngoài bằng không. Một dây dẫn đơn cho \qty{8e-6}{T} tại \qty{5}{cm}, bằng một phần sáu từ trường của Trái Đất.
:::

::: answer exr:ith-magnet-end
(a) \qty{3.14e-5}{Wb} đi ra; nó đi vào trở lại qua mặt cắt. (b) Lớn hơn $+$\qty{3.14e-5}{Wb} một chút. (c) Không.
:::

::: solution exr:ith-magnet-end
(a) Mặt cắt là một đĩa có diện tích $\pi a^2 = \qty{7.85e-5}{m^2}$, được trường đi qua theo hướng về đầu bắc, tức là đi vào mặt cầu. Thông lượng đi vào qua nó là $B\pi a^2 = \qty{3.14e-5}{Wb}$. Thông lượng ra khỏi toàn bộ mặt cầu bằng không theo @eq:ith-no-monopoles-integral, nên phần bên ngoài nam châm mang \qty{3.14e-5}{Wb} đi ra. Các đường sức đi vào trở lại qua mặt cắt, bên trong nam châm, và không đường nào kết thúc. (b) Với một trường hướng từ bắc sang nam ở bên trong, thông lượng qua mặt cắt cũng sẽ hướng ra khỏi mặt cầu. Mặt cầu sẽ cho $+$\qty{3.14e-5}{Wb} cộng với một thông lượng nhỏ đi ra qua mặt cắt: từ tích của đầu bắc. Hai mô hình khác nhau ở bên trong nam châm. Một đầu dò trong một lỗ mảnh dọc theo trục, hay các hạt tích điện nhanh đi qua sắt bị từ hóa, cho thấy trường ở đó hướng từ nam sang bắc, như trong một vòng dòng điện. (c) Không. Phần mặt cầu bên ngoài nam châm không phải là một mặt kín, và mặt cắt còn thiếu mang cùng thông lượng đó đi vào.
:::

::: answer exr:ith-wmm-hemisphere
(a) Bắc \qty{-7.696e9}{Wb}, nam \qty{7.696e9}{Wb}. (b) Khoảng \qty{7.69e9}{Wb} đi xuống qua đĩa. (c) \qty{-7.486e9}{Wb} và \qty{-1.74e8}{Wb}, cộng lại \qty{-7.660e9}{Wb}. (d) Đường $B_r = 0$ không phải là đường xích đạo.
:::

::: solution exr:ith-wmm-hemisphere
(a) 1296 ô phía bắc cho \qty{-7.696e9}{Wb} và 1296 ô phía nam cho \qty{7.696e9}{Wb}. Tổng của chúng, \qty{-4.1e5}{Wb}, là thông lượng tổng của @ex:ith-earth-flux. (b) Nửa bắc và đĩa xích đạo tạo thành một mặt kín. Giả thiết $\nabla\cdot\mathbf{B} = 0$ ở mọi nơi, cả trong đá và trong sắt của nhân, nơi không ai đo được. Khi đó mặt này có thông lượng bằng không, và thông lượng đi xuống qua đĩa là \qty{7.696e9}{Wb} trên lưới này, khoảng \qty{7.69e9}{Wb} khi hội tụ (phần (c)). Các đường sức cắt mặt phẳng xích đạo từ bắc sang nam ở bên trong Trái Đất. (c) Một số hạng cấp $m \ne 0$ biến thiên như $\cos m\varphi$ hay $\sin m\varphi$, mà tích phân của chúng trên một vòng trọn vẹn bằng không. Với $m = 0$, với $\mu = \cos\theta$ và $\mathrm{d}A = a^2\,\mathrm{d}\mu\,\mathrm{d}\varphi$, thông lượng qua nửa bắc là $2\pi a^2(n + 1)g_n^0\int_0^1 P_n(\mu)\,\mathrm{d}\mu$. Với $n$ chẵn, $P_n$ là hàm chẵn, và $\int_{-1}^1 P_n\,\mathrm{d}\mu = 0$ cho $\int_0^1 P_n\,\mathrm{d}\mu = 0$. Với $n = 1$, tích phân là $\tfrac12$, và thông lượng là $2\pi a^2 g_1^0 = \qty{-7.486e9}{Wb}$. Với $n = 3$, nó là $-\tfrac18$, và thông lượng là $-\pi a^2 g_3^0 = \qty{-1.74e8}{Wb}$. Cộng lại, chúng cho \qty{-7.660e9}{Wb}, nhỏ hơn độ lớn của tổng trên các ô 0,5 phần trăm. Các số hạng lẻ đến $n = 11$ cho \qty{-7.688e9}{Wb}, và các ô, lấy $B_r$ tại tâm của chúng, thêm phần cuối \qty{-0.008e9}{Wb}. (d) Các ô có $B_r > 0$ không phải là nửa nam: một số nằm ở phía bắc, và một số ô phía nam có $B_r < 0$. Nửa nam đếm cả hai dấu, còn các ô dương chỉ đếm một dấu, nên thông lượng của chúng lớn hơn \qty{1.6e8}{Wb}.
:::

::: answer exr:ith-lab-earth
(a) Các mặt đối diện nhận các từ thông ngược dấu, nên tổng bằng không. (b) \qty{-0.433}{\mu Wb} trên mỗi mặt và \qty{-2.60}{\mu Wb} tất cả, hơn 40 lần độ bất định. (c) \qty{0.30}{\mu Wb} theo cả hai cách; nền của bước 3 loại bỏ nó.
:::

::: solution exr:ith-lab-earth
(a) Từ trường của Trái Đất như nhau tại mọi điểm của hộp. Mặt $+x$ nhận $B_x A$, và mặt $-x$, có pháp tuyến $-\hat{\mathbf{x}}$, nhận $-B_x A$; điều tương tự đúng với $y$ và $z$. Sáu số hạng triệt tiêu nhau từng cặp, vì một trường đều có divergence bằng không. Một mặt riêng lẻ có thể nhận tới $\qty{50}{\mu T} \times \qty{0.01}{m^2} = \qty{0.50}{\mu Wb}$, bằng cỡ từ thông của nam châm. (b) Điện thoại nằm phẳng đọc thành phần thẳng đứng của trường, $-\qty{50}{\mu T} \times \sin 60° = \qty{-43.3}{\mu T}$, trên mọi mặt. Mỗi mặt nhận \qty{-0.433}{\mu Wb}, và sáu mặt cho \qty{-2.60}{\mu Wb}, gấp 43 lần độ bất định của bài thực hành. Các số đọc mô phỏng cho \qty{-2.61}{\mu Wb}, tức giá trị đó cộng với từ thông tổng của nam châm. Chúng không triệt tiêu nhau, vì hộp xoay còn trường thì không: mỗi pháp tuyến lần lượt hướng lên. (c) Theo cả hai cách, trục $z$ của điện thoại hướng dọc theo pháp tuyến hướng ra ngoài của mặt mà điện thoại nằm trên. Vậy mỗi mặt nhận $\qty{5}{\mu T} \times \qty{0.01}{m^2} = \qty{0.050}{\mu Wb}$, và từ thông tổng là \qty{0.30}{\mu Wb}, gấp năm lần độ bất định. Một sai số xoay theo pháp tuyến thì không triệt tiêu. Các số đọc khi nam châm ở xa, trong bước 3, chứa cả độ lệch lẫn từ trường của Trái Đất, và trừ chúng đi sẽ loại bỏ cả hai.
:::

::: answer exr:ith-lab-touch
(a) Lấy tích phân của $B_z\,2\pi s\,\mathrm{d}s$. (b) Tại $s = \sqrt{2}\,d = \qty{8.5}{mm}$, $\Phi = \mu_0 m/(3\sqrt{3}\,d) = \qty{10.1}{\mu Wb}$; trường tại tâm là \qty{0.23}{T}, gấp 50 đến 100 lần thang đo. (c) $\Phi(s)$ giảm tới không; hộp chứa toàn bộ nam châm. (d) \qty{93}{\mu Wb}, gấp mười lần giá trị đúng.
:::

::: solution exr:ith-lab-touch
(a) Vành khăn giữa $s$ và $s + \mathrm{d}s$ có diện tích $2\pi s\,\mathrm{d}s$, nên $\Phi(s) = \int_0^s B_z\,2\pi s'\,\mathrm{d}s'$. Đạo hàm của $s^2/(s^2 + d^2)^{3/2}$ là
$$ \frac{2s}{(s^2 + d^2)^{3/2}} - \frac{3s^3}{(s^2 + d^2)^{5/2}} = \frac{s\,(2d^2 - s^2)}{(s^2 + d^2)^{5/2}} , $$
và $\mu_0 m/2$ nhân với nó bằng $2\pi s\,B_z$. Tại $s = 0$ cả hai vế bằng không, nên $\Phi(s) = \mu_0 m s^2/\bigl(2(s^2 + d^2)^{3/2}\bigr)$. (b) $\Phi$ tăng khi $B_z > 0$, cho đến $s = \sqrt{2}\,d = \qty{8.5}{mm}$, tại đó $\Phi = \mu_0 m/(3\sqrt{3}\,d) = \qty{10.1}{\mu Wb}$. Giá trị này gấp tám lần từ thông lớn nhất qua một mặt trong bài thực hành. Trường tại tâm là $B_z = \mu_0 m/(2\pi d^3) = \qty{0.23}{T}$, gấp 50 đến 100 lần thang đo, nên điện thoại bị bão hòa ở đó. (c) Khi $s \gg d$, $\Phi \approx \mu_0 m/(2s)$, giảm tới không: từ thông rời khỏi vùng bán kính \qty{8.5}{mm} quay vào trở lại qua phần còn lại của mặt phẳng, nơi $B_z < 0$. Hộp không cắt qua nam châm, nên mỗi đường sức rời khỏi hộp đều quay vào trở lại qua phần còn lại của mặt hoặc qua các mặt khác, dù nam châm ở gần đến đâu. (d) Quy tắc điểm giữa lấy trường tại tâm cho cả ô: $\qty{0.23}{T} \times \qty{4e-4}{m^2} = \qty{93}{\mu Wb}$, gấp mười lần giá trị đúng \qty{9.57}{\mu Wb}. Trường đã thay đổi nhiều trong khoảng \qty{8.5}{mm}, nhỏ hơn một ô, và cảm biến cũng bị bão hòa. Đặt nam châm sát một mặt làm hỏng phép đo chứ không làm hỏng định luật. Vì vậy bài thực hành giữ nam châm cách mỗi mặt hơn \qty{3}{cm}.
:::

::: hint exr:ith-lab-grid
Viết trường của lưỡng cực như một hàm của một điểm, và cộng $B_z$ nhân với $(L/n)^2$ trên các tâm của các ô, với $L = \qty{0.10}{m}$. Với (b), sai số của $n^2$ điểm là độc lập, và mỗi sai số được nhân với một diện tích $(L/n)^2$.
:::

::: answer exr:ith-lab-grid
(a) Các sai số là \qty{-0.0130}{\mu Wb}, \qty{-0.0034}{\mu Wb} và \qty{-0.0008}{\mu Wb}; chúng giảm theo thừa số khoảng 4. (b) \qty{0.019}{\mu Wb} và \qty{0.0095}{\mu Wb}. (c) Lưới mịn hơn cho khoảng \qty{0.029}{\mu Wb}, một nửa; bốn số đọc ở mỗi điểm cho \qty{0.036}{\mu Wb}, vì phần lưới giữ nguyên.
:::

::: solution exr:ith-lab-grid
(a) Các tổng là \qty{-1.27570}{\mu Wb}, \qty{-1.26611}{\mu Wb} và \qty{-1.26359}{\mu Wb} với $n = 5$, 10 và 20, nên các sai số là \qty{-0.01295}{\mu Wb}, \qty{-0.00337}{\mu Wb} và \qty{-0.00085}{\mu Wb}. Sai số giảm 3,8 lần rồi 4,0 lần, như với quy tắc điểm giữa, có sai số tỉ lệ với bình phương của bước. Tại $n = 5$ nó khoảng một phần ba phần vị trí, \qty{0.038}{\mu Wb}, nên lưới của bài thực hành đủ mịn trên mặt này. (b) Một độ dịch chuyển $\delta = \qty{2}{mm}$ làm số đọc của một điểm thay đổi khoảng $g\,\delta$, với $g$ là gradient, và làm từ thông thay đổi $g\,\delta\,(L/n)^2$. Các sai số của $n^2$ điểm là độc lập, nên chúng cộng theo căn bậc hai của tổng bình phương thành $\sqrt{n^2}\,\bar{g}\,\delta\,(L/n)^2 = \bar{g}\,\delta L^2/n$, với $\bar{g}$ là căn bậc hai của trung bình bình phương của gradient trên mặt. Vậy phần vị trí giảm theo $1/n$: \qty{0.019}{\mu Wb} tại $n = 10$ và \qty{0.0095}{\mu Wb} tại $n = 20$. (c) Với từ thông tổng, bài thực hành có nhiễu \qty{0.004}{\mu Wb}, vị trí \qty{0.056}{\mu Wb} và lưới \qty{0.023}{\mu Wb}, tất cả là \qty{0.061}{\mu Wb}. Lưới 10 nhân 10 làm phần vị trí giảm một nửa, còn \qty{0.028}{\mu Wb}, và làm phần lưới giảm bốn lần, còn khoảng \qty{0.006}{\mu Wb}. Khi đó tổng khoảng \qty{0.029}{\mu Wb}, một nửa. Bốn số đọc ở mỗi điểm tại những vị trí mới cũng làm phần vị trí giảm một nửa, nhưng phần lưới vẫn là \qty{0.023}{\mu Wb}, và tổng khoảng \qty{0.036}{\mu Wb}. Lưới mịn hơn giảm cả hai phần lớn.
:::
