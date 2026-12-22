---
title: Lời giải
source: content/F3-mathematical-methods-for-physics-i/08-integral-theorems/solutions.md
source_hash: "3abe6aec"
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
3. $\nabla\cdot\mathbf{F} = 0 + 0 + 0 = 0$, nên thông lượng bằng không. Không cần tích phân: trên các mặt $x = \pm 1$, thành phần pháp tuyến là $F_x = y$, nó nhận các giá trị đối nhau tại $y$ và $-y$, nên mỗi mặt cho không. Các mặt $y = \pm 1$ và $z = \pm 1$ cũng cho không theo cùng cách đó.
:::

::: answer chk:ith-gauss-law
1. Thông lượng ra khỏi hình lập phương là $q/\varepsilon_0$, và sáu mặt như nhau, nên mỗi mặt cho $q/(6\varepsilon_0)$. Với điện tích ở một góc bên trong hình lập phương, các mặt chia thông lượng không đều, ba mặt gần góc nhận phần lớn, nhưng định luật Gauss chỉ đếm điện tích bên trong, nên tổng vẫn là $q/\varepsilon_0$.
2. $\rho_q = \varepsilon_0\,\partial E_x/\partial x = 2\varepsilon_0 E_0 x/a^2$. Tích phân của nó trên hình lập phương là $(2\varepsilon_0 E_0/a^2)(a^2/2)\,a^2 = \varepsilon_0 E_0 a^2$. Theo thông lượng: mặt $x = a$ cho $E_0 a^2$, mặt $x = 0$ cho 0, và các mặt khác song song với trường. Vậy $Q_\text{enc} = \varepsilon_0 E_0 a^2$ theo cả hai cách.
3. Trong Trái Đất thực, đường cong của @fig:ith-earth-gravity đi lên khi $r$ giảm xuống dưới bề mặt. PREM cho \qty{9.829}{m/s^2} ở độ sâu \qty{3}{km}, so với \qty{9.822}{m/s^2} tại bề mặt, nhưng \qty{3}{km} trên cùng là đại dương, nhẹ hơn nhiều so với hai phần ba khối lượng riêng trung bình (@exr:ith-core-planet). Trong đá có khối lượng riêng \qty{2600}{kg/m^3}, cũng nhỏ hơn hai phần ba khối lượng riêng trung bình, $g$ tăng khoảng 0,03 phần trăm khi đi xuống \qty{3}{km}. Trong một Trái Đất đồng chất, $g \propto r$, và $g$ giảm $3/6371$, tức 0,05 phần trăm.
:::

::: answer chk:ith-continuity
1. Nước là một chất lỏng ở cùng độ sâu, nên theo @eq:ith-pipe, bề rộng nhân với tốc độ không đổi: $v = 20 \times 1{,}5/50$ tính bằng mét trên giây, nên $v = \qty{0.60}{m/s}$.
2. $\nabla\cdot\mathbf{v} = k - k = 0$, nên dòng chảy tuân theo $\nabla\cdot\mathbf{v} = 0$, định luật cho một chất lỏng. Dòng chảy thứ hai có $\nabla\cdot\mathbf{v} = 2k$: chất lỏng sẽ phải được tạo ra tại mọi điểm, nên nó không tuân theo định luật.
:::

::: answer chk:ith-stokes
1. Cạnh trên trục $x$ có $y = 0$ và $\mathrm{d}y = 0$, và cạnh trên trục $y$ có $x = 0$ và $\mathrm{d}x = 0$: cả hai cho không. Trên cạnh xiên, $x = a(1 - t)$ và $y = bt$ cho $x\,\mathrm{d}y - y\,\mathrm{d}x = ab\,\mathrm{d}t$. Vậy $A = \tfrac12 ab$.
2. Với $x = \cos\varphi$ và $y = \sin\varphi$, $y\,\mathrm{d}x = -\sin^2\varphi\,\mathrm{d}\varphi$, và lưu số là $-\pi$. Theo định lí Stokes, $\nabla\times\mathbf{F} = -\hat{\mathbf{z}}$, và thông lượng của nó qua đĩa đơn vị là $-\pi$.
3. Với một mặt kín $S$ bao quanh $V$, $\oint_S (\nabla\times\mathbf{F})\cdot\hat{\mathbf{n}}\,\mathrm{d}A = \int_V \nabla\cdot(\nabla\times\mathbf{F})\,\mathrm{d}V = 0$, vì divergence của một rôta bằng không. Định lí Stokes cũng nói như vậy: một mặt kín không có biên, nên lưu số quanh biên của nó bằng không.
:::

::: answer chk:ith-faraday-ampere
1. $E = r\dot{B}/2$ với $r = \qty{0.020}{m}$ cho \qty{0.0050}{V/m}. Hình vuông có diện tích \qty{1.6e-3}{m^2} và nằm bên trong đường tròn của ví dụ, nên suất điện động là $\qty{1.6e-3}{m^2} \times \qty{0.50}{T/s} = \qty{8.0e-4}{V}$. Suất điện động của một vòng trong một $\dot{B}$ đều phụ thuộc vào diện tích của vòng, không phụ thuộc vào hình dạng của nó.
2. $\nabla\times\mathbf{B} = k(1 + 1)\,\hat{\mathbf{z}} = 2k\,\hat{\mathbf{z}}$, nên $\mathbf{J} = (2k/\mu_0)\,\hat{\mathbf{z}}$: dọc theo $+z$ khi $k > 0$.
3. Trong tọa độ trụ, rôta của $F_\varphi\,\hat{\boldsymbol{\varphi}}$ có thành phần $z$ là $(1/s)\,\mathrm{d}(sF_\varphi)/\mathrm{d}s$, và $sF_\varphi = 1$ không đổi, nên rôta bằng không. Lưu số là $\int_0^{2\pi} (1/s)\,s\,\mathrm{d}\varphi = 2\pi$. Định lí Stokes không áp dụng được trên đĩa, vì trường không xác định trên trục.
:::

::: answer chk:ith-no-monopoles
1. Trường thứ nhất có divergence $B_0(1 + 1 - 2)/a = 0$ và có thể là một từ trường. Trường thứ hai có $3B_0/a$, và không phải là từ trường.
2. Thông lượng ra khỏi hộp kín bằng không, nên mặt đáy cho $0 - 1{,}2 + 0{,}3$ tính bằng micrôvêbe, \qty{-0.9}{µWb}: đi vào hộp.
3. Từ kế có nhiễu và một độ lệch không, nó được giữ ở những vị trí và góc hơi sai, và một vài số đo đại diện cho cả một mặt, đó là sai số của một lưới thô. Hãy tìm độ bất định của mỗi mặt, cộng chúng theo căn bậc hai của tổng bình phương, và chấp nhận giá trị không nếu tổng nằm trong khoảng hai lần độ bất định đó.
:::

## Bài tập

::: answer exr:ith-box-sphere
(a) 6. (b) Divergence 3 tại tâm nhân với thể tích 2. (c) 0 và $4\pi$.
:::

::: solution exr:ith-box-sphere
(a) Trên mặt $x = 2$, thành phần pháp tuyến là $F_x = 2y$, và tích phân của nó trên $0 \le y \le 2$, $0 \le z \le 1$ là 4. Trên $x = 1$, nó là $-y$, cho $-2$. Trên $y = 2$, $F_y = 2z$ cho 1, và trên $y = 0$, $F_y = 0$. Trên $z = 1$, $F_z = x$ cho $1{,}5 \times 2 = 3$, và trên $z = 0$, $F_z = 0$. Tổng là $2 + 1 + 3 = 6$. Divergence là $y + z + x$, và tích phân của nó trên hộp là thể tích 2 nhân với các giá trị trung bình $1{,}5 + 1 + 0{,}5$, lại bằng 6. (b) Tại tâm $(1{,}5;\ 1;\ 0{,}5)$, divergence là 3, và $3 \times 2 = 6$. Divergence là một hàm tuyến tính, và giá trị trung bình của một hàm tuyến tính trên một miền đối xứng qua tâm của nó là giá trị của hàm tại tâm. Một divergence như $3r^2$ của @chk:ith-divergence có giá trị trung bình lớn hơn giá trị của nó tại tâm. (c) Trên quả cầu có tâm tại gốc, $x + y + z$ âm cũng thường như dương, nên thông lượng là 0. Với tâm tại $(1, 1, 1)$, divergence tại tâm là 3, và thông lượng là $3 \times 4\pi/3 = 4\pi$.
:::

::: answer exr:ith-cone-volume
(a) $V = Ah/3$. (b) $\ell^3$. (c) Một phép dời gốc thêm vào $\mathbf{c}\cdot\oint_S\hat{\mathbf{n}}\,\mathrm{d}A = 0$; quả cầu cho $4\pi a^3/3$ theo cả hai cách.
:::

::: solution exr:ith-cone-volume
(a) Mỗi điểm trên mặt bên của một hình nón hay một hình chóp nằm trên một đường thẳng từ đỉnh, đường thẳng này nằm trọn trong mặt. Vậy $\mathbf{r}$ nằm trong mặt tại đó, và $\mathbf{r}\cdot\hat{\mathbf{n}} = 0$. Trên đáy, $\mathbf{r}\cdot\hat{\mathbf{n}}$ là khoảng cách từ gốc tới mặt phẳng, $h$, tại mọi điểm. Vậy $V = \tfrac13 hA$, với mọi hình dạng của đáy. (b) Ba mặt đi qua góc chứa gốc, và cho không. Mỗi mặt trong ba mặt còn lại có $\mathbf{r}\cdot\hat{\mathbf{n}} = \ell$ và diện tích $\ell^2$, nên $V = \tfrac13 \times 3\ell^3 = \ell^3$. (c) Dời gốc tới $\mathbf{c}$: $\mathbf{r}$ trở thành $\mathbf{r} - \mathbf{c}$, và tích phân thay đổi một lượng $-\mathbf{c}\cdot\oint_S \hat{\mathbf{n}}\,\mathrm{d}A$, lượng này bằng không theo @chk:ith-divergence. Với một quả cầu có tâm tại gốc, $\mathbf{r}\cdot\hat{\mathbf{n}} = a$, và $V = \tfrac13 a \cdot 4\pi a^2 = 4\pi a^3/3$. Với gốc trên mặt cầu, tâm nằm tại một điểm $\mathbf{c}$ nào đó với $\lvert\mathbf{c}\rvert = a$, và $\mathbf{r} = \mathbf{c} + a\hat{\mathbf{n}}$. Phần $\mathbf{c}\cdot\hat{\mathbf{n}}$ có trung bình bằng không trên mặt cầu, và phần $a$ lại cho $4\pi a^3/3$.
:::

::: answer exr:ith-cloud-layer
(a) $E_z = \rho_q z/\varepsilon_0$ bên trong, $\pm\rho_q d/\varepsilon_0$ bên ngoài. (b) \qty{5.65e4}{V/m} và \qty{2.82e4}{V/m}. (c) $\mathrm{d}E_z/\mathrm{d}z = \rho_q/\varepsilon_0$. (d) Khoảng \qty{20}{C} và \qty{441}{V/m}.
:::

::: solution exr:ith-cloud-layer
(a) Theo tính đối xứng, trường thẳng đứng, hướng ra xa mặt phẳng giữa, và có cùng độ lớn tại $z$ và $-z$. Lấy một hộp có hai mặt nằm ngang diện tích $A$ tại $z$ và $-z$. Các mặt bên không cho thông lượng, nên $2E A = Q_\text{enc}/\varepsilon_0$. Bên trong lớp, $Q_\text{enc} = \rho_q \cdot 2zA$, điều này cho
$$ E_z = \frac{\rho_q z}{\varepsilon_0} \quad (\lvert z \rvert \le d) , \qquad \lvert E_z \rvert = \frac{\rho_q d}{\varepsilon_0} \quad (\lvert z \rvert \ge d) . $$
(b) Với $\rho_q = \qty{1.0e-9}{C/m^3}$ và $d = \qty{500}{m}$, trường tại mép và xa hơn là \qty{5.65e4}{V/m}. Tại $z = \qty{250}{m}$, nó bằng một nửa giá trị đó, \qty{2.82e4}{V/m}. (c) $\nabla\cdot\mathbf{E} = \mathrm{d}E_z/\mathrm{d}z = \rho_q/\varepsilon_0$ bên trong, và 0 bên ngoài, nơi không có điện tích. (d) Điện tích trên một đơn vị diện tích là $2\rho_q d = \qty{1.0e-6}{C/m^2}$, và một đĩa bán kính \qty{2.5}{km} chứa \qty{19.6}{C}. Tại \qty{20}{km}, nó cho $Q/(4\pi\varepsilon_0 r^2) = \qty{441}{V/m}$, yếu hơn hơn một trăm lần so với gần lớp. Mô hình một tấm rộng đúng ở gần lớp và xa các mép của nó, ở những khoảng cách nhỏ hơn nhiều so với \qty{2.5}{km}. Mặt đất, một vật dẫn, và điện tích âm ở thấp hơn trong đám mây làm thay đổi trường ở xa hơn.
:::

::: answer exr:ith-geiger
(a) $E = \lambda/(2\pi\varepsilon_0 s)$. (b) $\lambda = \qty{4.64e-9}{C/m}$, \qty{3.34e6}{V/m} tại sợi dây và \qty{8.35e3}{V/m} tại ống. (c) Trong khoảng \qty{83}{µm} tính từ trục.
:::

::: solution exr:ith-geiger
(a) Ống dài, nên trường hướng ra xa trục và chỉ phụ thuộc vào $s$. Trên một hình trụ bán kính $s$ và chiều dài $\ell$, hai đáy không cho thông lượng, và mặt bên cho $2\pi s\ell E$. Hình trụ chứa điện tích $\lambda\ell$ của sợi dây, nên $2\pi s\ell E = \lambda\ell/\varepsilon_0$. Điện tích của ống nằm bên ngoài hình trụ bán kính $s < b$, nên nó không đóng góp gì vào thông lượng. (b) $V_0 = \int_a^b E\,\mathrm{d}s = \lambda\ln(b/a)/(2\pi\varepsilon_0)$. Với $\ln(b/a) = \ln 400 = 5{,}991$, $\lambda/(2\pi\varepsilon_0) = \qty{83.45}{V}$, nên $\lambda = \qty{4.64e-9}{C/m}$. Tại sợi dây, $E = \qty{83.45}{V}/a = \qty{3.34e6}{V/m}$, và tại ống, $\qty{83.45}{V}/b = \qty{8.35e3}{V/m}$. (c) $E > \qty{1.0e6}{V/m}$ khi $s < \qty{83.45}{V}/\qty{1.0e6}{V/m} = \qty{83}{µm}$. Định luật $1/s$ đặt một trường mạnh trong một lớp vỏ mỏng quanh một sợi dây mảnh, với một hiệu điện thế vừa phải: cùng \qty{500}{V} trên \qty{1}{cm} giữa hai bản phẳng chỉ cho \qty{5e4}{V/m}. Thác ion ở gần sợi dây, dù bức xạ tạo ra những ion đầu tiên ở đâu.
:::

::: hint exr:ith-shell-hole
Vỏ có lỗ là vỏ nguyên vẹn cộng với một đĩa nhỏ có điện tích $-\sigma\pi b^2$ tại chỗ của lỗ, với $\sigma = Q/(4\pi R^2)$. Một đĩa tích điện phẳng không có trường trong chính mặt phẳng của nó tại tâm của nó.
:::

::: answer exr:ith-shell-hole
(a) Tính đối xứng bị mất. (b) \qty{4.44}{V/m}, hướng về phía lỗ. (c) \qty{1997}{V/m}, hướng ra ngoài, bằng một nửa của \qty{3994}{V/m}.
:::

::: solution exr:ith-shell-hole
(a) Với vỏ nguyên vẹn, tính đối xứng nói rằng trường bên trong hướng dọc theo $\hat{\mathbf{r}}$ với một độ lớn duy nhất trên mỗi mặt cầu, và khi đó thông lượng bằng không buộc độ lớn đó bằng không. Với lỗ, không còn tính đối xứng, và thông lượng bằng không chỉ nói rằng trường rời mặt cầu ở một phía nhiều bằng nó đi vào ở phía kia. (b) $\sigma = Q/(4\pi R^2) = \qty{3.537e-8}{C/m^2}$. Vỏ có lỗ là vỏ nguyên vẹn, không có trường bên trong, cộng với điện tích $-\sigma\pi b^2 = \qty{-1.111e-11}{C}$ tại lỗ. Tại tâm, điện tích nhỏ này cho
$$ E = \frac{\sigma\pi b^2}{4\pi\varepsilon_0 R^2} = \frac{\sigma b^2}{4\varepsilon_0 R^2} = \qty{4.44}{V/m} , $$
hướng về phía lỗ, vì điện tích là âm. Điện tích ở phía xa không còn được cân bằng, và nó đẩy về phía lỗ. (c) Ngay bên ngoài vỏ nguyên vẹn, trường là $\sigma/\varepsilon_0 = \qty{3994}{V/m}$, và ngay bên trong nó bằng không. Riêng đĩa nhỏ cho $\sigma/(2\varepsilon_0)$ ở mỗi phía, hướng ra xa nó, theo định luật Gauss trên một hộp dẹt. Phần còn lại của vỏ phải cho nửa kia, $\sigma/(2\varepsilon_0)$ hướng ra ngoài, ở cả hai phía, sao cho các tổng là $\sigma/\varepsilon_0$ và 0. Trong lỗ chỉ có phần còn lại của vỏ tác dụng, và đĩa không cho gì trong chính mặt phẳng của nó, nên trường là $\sigma/(2\varepsilon_0) = \qty{1997}{V/m}$, hướng ra ngoài.
:::

::: hint exr:ith-core-planet
Khối lượng bên trong $r$ có $\mathrm{d}M/\mathrm{d}r = 4\pi r^2\rho(r)$. Viết $g = GM(r)/r^2$, và lưu ý rằng $g/r = \tfrac43\pi G\bar\rho$.
:::

::: answer exr:ith-core-planet
(a) $\rho_c = \qty{10990}{kg/m^3}$, $\rho_m = \qty{4447}{kg/m^3}$. (c) Nó giảm, xuống \qty{9.30}{m/s^2} tại \qty{4987}{km}. (d) PREM giữ giữa \qty{9.94}{m/s^2} và \qty{10.02}{m/s^2} trong phần lớn lớp manti.
:::

::: solution exr:ith-core-planet
(a) $M = GM/G = \qty{5.972e24}{kg}$. Nhân có thể tích $\tfrac43\pi r_c^3 = \qty{1.765e20}{m^3}$, nên $\rho_c = \qty{10990}{kg/m^3}$. Lớp manti có khối lượng $M - M_c = \qty{4.032e24}{kg}$ trong thể tích $\tfrac43\pi(R^3 - r_c^3) = \qty{9.07e20}{m^3}$, nên $\rho_m = \qty{4447}{kg/m^3}$. (b) Định luật Gauss trên một mặt cầu bán kính $r$ cho $g = GM(r)/r^2$. Khi đó
$$ \frac{\mathrm{d}g}{\mathrm{d}r} = \frac{G}{r^2}\frac{\mathrm{d}M}{\mathrm{d}r} - \frac{2GM}{r^3} = 4\pi G\rho - \frac{2g}{r} = 4\pi G\left(\rho - \tfrac23\bar\rho\right) , $$
vì $M = \tfrac43\pi r^3\bar\rho$. Vậy $g$ tăng theo hướng ra ngoài ở nơi khối lượng riêng tại chỗ lớn hơn hai phần ba khối lượng riêng trung bình bên trong. (c) Ngay phía trên nhân, $\bar\rho = \rho_c$, và $\rho_m/\rho_c = 0{,}40 < \tfrac23$, nên $g$ giảm theo hướng ra ngoài từ \qty{10.69}{m/s^2}. Trong lớp manti, $GM(r) = G(M_c - \tfrac43\pi\rho_m r_c^3) + \tfrac43\pi G\rho_m r^3$, nên $g = G(M_c - \tfrac43\pi\rho_m r_c^3)/r^2 + \tfrac43\pi G\rho_m r$. Nó nhỏ nhất tại nơi $r^3 = 2(M_c - \tfrac43\pi\rho_m r_c^3)/(\tfrac43\pi\rho_m)$, tại $r = \qty{4987}{km}$, nơi $\bar\rho = \tfrac32\rho_m = \qty{6671}{kg/m^3}$ và $g = \qty{9.30}{m/s^2}$. Rồi $g$ tăng lên \qty{9.820}{m/s^2} tại bề mặt. (d) Trong PREM, $g$ giảm từ \qty{10.69}{m/s^2} xuống \qty{9.94}{m/s^2} gần \qty{4880}{km}, tăng lên \qty{10.02}{m/s^2} tại đỉnh của manti dưới, và giảm xuống \qty{9.82}{m/s^2} tại bề mặt. Lớp manti của PREM đặc hơn ở dưới sâu, từ \qty{5567}{kg/m^3} tại nhân đến khoảng \qty{3400}{kg/m^3} gần đỉnh, vì đá bị nén và thay đổi cấu trúc tinh thể. Điều đó đặt nhiều khối lượng hơn ở phần thấp của manti và giữ $g$ trong manti cao hơn so với mô hình chỉ có một khối lượng riêng.
:::

::: answer exr:ith-earth-charge
(a) \qty{-4.5e5}{C}. (b) Khoảng \qty{4.3e5}{C}, \qty{8.4e-14}{C/m^3}. (c) Khoảng \qty{1000}{A} và 7 phút.
:::

::: solution exr:ith-earth-charge
(a) Trên một mặt cầu ngay phía trên mặt đất, trường hướng ra ngoài là $E_r = \qty{-100}{V/m}$, nên $Q = 4\pi R^2\varepsilon_0 E_r$. Với $4\pi R^2 = \qty{5.10e14}{m^2}$, $Q = \qty{-4.5e5}{C}$. (b) Trên mặt cầu ở độ cao \qty{10}{km}, $E_r = \qty{-5}{V/m}$ cho $Q_\text{enc} = \qty{-2.3e4}{C}$. Không khí giữa hai mặt cầu chứa phần chênh lệch, khoảng \qty{4.3e5}{C}, trong thể tích $4\pi R^2 \times \qty{10}{km} = \qty{5.1e18}{m^3}$. Đó là \qty{8.4e-14}{C/m^3}, tức khoảng $5 \times 10^5$ lần \const{e} trong mỗi mét khối. (c) Dòng điện là $\qty{2e-12}{A/m^2} \times \qty{5.10e14}{m^2} = \qty{1.0e3}{A}$. Theo phương trình liên tục, nó sẽ đưa điện tích của Trái Đất về không trong $\qty{4.5e5}{C}/\qty{1.0e3}{A} = \qty{450}{s}$, khoảng 7 phút. Trường không biến mất khi trời đẹp, nên có một thứ gì đó luôn nạp điện cho Trái Đất. Các cơn dông trên toàn Trái Đất làm việc đó, như Feynman, Leighton và Sands giải thích [@feynman1964, Chapter 9].
:::

::: answer exr:ith-blood
(a) \qty{9.0e-5}{m^3/s}, khoảng \qty{5.4}{L} mỗi phút. (b) \qty{0.18}{m^2}, khoảng $3{,}6 \times 10^9$ mao mạch. (c) Khoảng \qty{0.2}{L}.
:::

::: solution exr:ith-blood
(a) Động mạch chủ có diện tích $\pi \times (\qty{0.012}{m})^2 = \qty{4.5e-4}{m^2}$, và máu mang tới $\qty{4.5e-4}{m^2} \times \qty{0.20}{m/s} = \qty{9.0e-5}{m^3/s}$, tức \qty{5.4}{L} mỗi phút. (b) Máu là một chất lỏng, nên $v_1A_1 = v_2A_2$, và các mao mạch có diện tích $\qty{9.0e-5}{m^3/s}/\qty{5e-4}{m/s} = \qty{0.18}{m^2}$, gấp 400 lần diện tích của động mạch chủ. Một mao mạch có $\pi \times (\qty{4e-6}{m})^2 = \qty{5.0e-11}{m^2}$, nên có khoảng $3{,}6 \times 10^9$ mao mạch. (c) $\qty{0.18}{m^2} \times \qty{1e-3}{m} = \qty{1.8e-4}{m^3}$, khoảng \qty{0.2}{L}, vài phần trăm lượng máu của một người trưởng thành. Các giả thiết: dòng chảy ổn định khi lấy trung bình trên một nhịp tim, máu không thay đổi thể tích, và không có máu rò ra ngoài. Ngoài ra, toàn bộ máu đi qua một lớp mao mạch trong mỗi vòng tuần hoàn.
:::

::: answer exr:ith-traffic
(b) 60 xe, 140 xe trên một kilômét. (c) Khoảng \qty{8.6}{km/h}. (d) Một số hạng cho các xe rời đi.
:::

::: solution exr:ith-traffic
(a) Đoạn đường chứa $\int_x^{x + \Delta x} n\,\mathrm{d}x$ xe. Xe đi vào tại $x$ với tốc độ $j(x)$ và rời đi tại $x + \Delta x$ với tốc độ $j(x + \Delta x)$, nên số xe thay đổi với tốc độ $j(x) - j(x + \Delta x)$. Chia cho $\Delta x$ và cho nó tiến về không: $\partial n/\partial t = -\partial j/\partial x$. Đây là @eq:ith-continuity trên một đường thẳng, với xe thay cho khối lượng. (b) Lúc đầu $j = 20 \times 90 = 1800$ xe mỗi giờ. Trong \qty{0.10}{h}, đoạn đường có thêm $(1800 - 1200) \times 0{,}10 = 60$ xe, tức thêm 120 xe trên một kilômét trên \qty{0.50}{km}, và giá trị trung bình là 140 xe trên một kilômét. (c) $v = j/n = 1200/140$ tính bằng kilômét trên giờ, khoảng \qty{8.6}{km/h}. Các xe không phân bố đều: một hàng xe kéo dài dần về phía sau từ chỗ tai nạn, với dòng xe chạy tự do ở phía sau nó. (d) Một lối ra lấy bớt xe bên trong miền, nên $\partial n/\partial t + \partial j/\partial x = -e$, với $e$ là số xe trên một kilômét trong một giờ rời khỏi đường ở đó.
:::

::: answer exr:ith-capacitor
(a) $Q = I_0\tau(1 - e^{-t/\tau})$: \qty{5.06e-10}{C} tại $t = \tau$, \qty{8.0e-10}{C} lúc cuối. (b) \qty{9.04e3}{V/m} và \qty{9.0}{V}. (c) \qty{9.04e4}{V/(m s)} tại $t = 0$.
:::

::: solution exr:ith-capacitor
(a) Không có dòng điện nào rời khỏi bản, nên theo dạng tích phân của phương trình liên tục, $\mathrm{d}Q/\mathrm{d}t = I$, và $Q = \int_0^t I_0 e^{-t'/\tau}\,\mathrm{d}t' = I_0\tau(1 - e^{-t/\tau})$. Với $I_0\tau = \qty{8.0e-10}{C}$, $Q(\tau) = \qty{8.0e-10}{C} \times 0{,}632 = \qty{5.06e-10}{C}$, và cuối cùng $Q$ bằng \qty{8.0e-10}{C}. (b) Giả thiết rằng trường bằng không trong kim loại, điều này đúng ở trạng thái cân bằng, và gần đúng khi điện tích tăng chậm như thế này. Cũng giả thiết rằng trường bằng không bên ngoài cặp bản và đều giữa chúng, điều này đúng ở xa các mép khi khe nhỏ hơn nhiều so với các bản. Khi đó một hộp có một mặt diện tích $A'$ trong kim loại và một mặt trong khe có thông lượng $EA'$ và chứa điện tích $QA'/A$, nên $E = Q/(\varepsilon_0 A)$. Lúc cuối, $E = \qty{9.04e3}{V/m}$, và $Ed = \qty{9.0}{V}$, hiệu điện thế của một cục pin nhỏ. (c) $\varepsilon_0 A\,\partial E/\partial t = \mathrm{d}Q/\mathrm{d}t = I$. Tại $t = 0$, $\partial E/\partial t = I_0/(\varepsilon_0 A) = \qty{9.04e4}{V/(m s)}$. Số hạng Maxwell $\mu_0\varepsilon_0\,\partial\mathbf{E}/\partial t$ có thông lượng $\mu_0\varepsilon_0 A\,\partial E/\partial t = \mu_0 I$ qua cái túi giữa hai bản, bằng $\mu_0 I$ qua đĩa phẳng mà dây dẫn cắt qua. Với số hạng đó, hai mặt cho cùng một lưu số, như định lí Stokes đòi hỏi.
:::

::: answer exr:ith-square-circulation
(a) $\tfrac12$. (b) $x_0\ell^2$. (c) Trường mạnh hơn ở phía bên phải của bánh xe: ngược chiều kim đồng hồ khi $x > 0$.
:::

::: solution exr:ith-square-circulation
(a) Cạnh dưới có $y = 0$, nên $F_x = 0$. Cạnh phải, $x = 1$, có $F_y = 1$ và cho 1. Cạnh trên, đi từ $x = 1$ đến $x = 0$ tại $y = 1$, cho $\int_1^0 x\,\mathrm{d}x = -\tfrac12$. Cạnh trái có $F_y = 0$. Tổng là $\tfrac12$. Theo định lí Green, $\partial F_y/\partial x - \partial F_x/\partial y = 2x - x = x$, và tích phân của nó trên hình vuông là $\tfrac12$. (b) Tích phân của $x$ trên hình vuông là diện tích $\ell^2$ nhân với giá trị trung bình của nó, tức giá trị tại tâm, $x_0$. Vậy lưu số trên một đơn vị diện tích là $x_0$ với mọi kích thước, đó là rôta tại tâm. (c) Trên trục $x$, trường hướng theo $+y$, và mạnh hơn khi $x$ lớn hơn. Một bánh xe tại $x > 0$ bị đẩy mạnh hơn ở phía bên phải so với phía bên trái, nên nó quay ngược chiều kim đồng hồ, với tốc độ do rôta $x$ quyết định. Các đường thẳng với cường độ khác nhau có rôta, giống như dòng chảy trượt của một con sông gần bờ.
:::

::: answer exr:ith-field-area
(b) \qty{4350}{m^2}. (c) \qty{-4350}{m^2}. (d) \qty{105}{m^2}, 2,4 phần trăm.
:::

::: solution exr:ith-field-area
(a) Trên cạnh, đặt $x = x_1 + t(x_2 - x_1)$ và $y = y_1 + t(y_2 - y_1)$ với $0 \le t \le 1$. Khi đó $x\,\mathrm{d}y - y\,\mathrm{d}x = [x_1(y_2 - y_1) - y_1(x_2 - x_1)]\,\mathrm{d}t = (x_1 y_2 - x_2 y_1)\,\mathrm{d}t$, như nhau tại mọi $t$. Một nửa của nó, cộng trên các cạnh, là @eq:ith-area cho đa giác. (b) Năm cạnh cho 0, 2400, 4400, 1900 và 0, tính bằng mét vuông. Một nửa của tổng là \qty{4350}{m^2}. (c) Mỗi số hạng đổi dấu, và tổng cho \qty{-4350}{m^2}: dấu cho biết chiều đi. (d) Một thay đổi $\delta x$ của đỉnh $i$ làm hai số hạng chứa $x_i$ thay đổi một lượng $\tfrac12\,\delta x\,(y_{i+1} - y_{i-1})$. Ở đây $y_{i+1} - y_{i-1} = 70 - 0$ tính bằng mét, nên $A$ tăng thêm $\tfrac12 \times \qty{3}{m} \times \qty{70}{m} = \qty{105}{m^2}$, 2,4 phần trăm. Một sai số dọc theo đường thẳng nối hai đỉnh kề của một đỉnh không làm thay đổi gì. Một sai số vuông góc với đường thẳng đó làm thay đổi nhiều nhất, và càng nhiều hơn khi hai đỉnh kề cách xa nhau.
:::

::: answer exr:ith-vortex
(b) $2\pi$. (c) 0. (d) Định lí Green cho không với miền có lỗ, nên hình vuông và đường tròn có cùng lưu số.
:::

::: solution exr:ith-vortex
(a) $\partial F_y/\partial x = \partial_x [x/(x^2 + y^2)] = (y^2 - x^2)/(x^2 + y^2)^2$, và $\partial F_x/\partial y = \partial_y [-y/(x^2 + y^2)] = (y^2 - x^2)/(x^2 + y^2)^2$. Chúng bằng nhau, nên rôta bằng không ở xa gốc. (b) Trên cạnh phải, $x = 1$ và $F_y = 1/(1 + y^2)$, điều này cho $\int_{-1}^1 \mathrm{d}y/(1 + y^2) = 2\arctan 1 = \pi/2$. Bốn cạnh như nhau theo tính đối xứng, và tổng là $2\pi$. (c) Cạnh dưới có $F_x = 0$. Cạnh phải cho $\int_0^1 3\,\mathrm{d}y/(9 + y^2) = \arctan\tfrac13 = 0{,}32175$. Cạnh trên, đi từ $x = 3$ đến 2, cho $\int_2^3 \mathrm{d}x/(1 + x^2) = \arctan 3 - \arctan 2 = 0{,}14190$. Cạnh trái, đi xuống, cho $-\arctan\tfrac12 = -0{,}46365$. Tổng bằng không, vì $\arctan\tfrac13 = \pi/2 - \arctan 3$ và $\arctan\tfrac12 = \pi/2 - \arctan 2$. Định lí Green áp dụng được, vì hình vuông không chứa gốc, và nó cho không. (d) Biên của miền giữa hai vòng là hình vuông theo chiều ngược chiều kim đồng hồ và đường tròn theo chiều kim đồng hồ. Rôta bằng không trong miền, nên định lí Green cho $\Gamma_\text{square} - \Gamma_\text{circle} = 0$. Trên đường tròn bán kính $s$, trường có độ lớn $1/s$ dọc theo đường tròn, nên $\Gamma_\text{circle} = 2\pi$. Mọi vòng đi một lần quanh gốc đều có thể được so sánh với một đường tròn nhỏ theo cùng cách đó. Trường này là trường của một dây dẫn thẳng, @ex:ith-wire, ở bên ngoài dây.
:::

::: answer exr:ith-bowl
(a), (b) và (c) $3\pi/2$. (d) Rôta thêm vào $(-x, 0, z)$ có thông lượng $\tfrac{2\pi}{3} - \tfrac{2\pi}{3} = 0$ qua cái bát.
:::

::: solution exr:ith-bowl
(a) Với $x = \cos\varphi$ và $y = \sin\varphi$, $\mathbf{F}\cdot\mathrm{d}\mathbf{r} = (\sin^4\varphi + \cos^4\varphi)\,\mathrm{d}\varphi$. Giá trị trung bình của $\sin^4\varphi + \cos^4\varphi = 1 - 2\sin^2\varphi\cos^2\varphi$ là $1 - \tfrac14 = \tfrac34$, nên lưu số là $3\pi/2$. (b) $\nabla\times\mathbf{F} = 3(x^2 + y^2)\,\hat{\mathbf{z}} = 3s^2\,\hat{\mathbf{z}}$, và thông lượng của nó qua đĩa là $\int_0^1 3s^2 \cdot 2\pi s\,\mathrm{d}s = 3\pi/2$. (c) Trên cái bát, $\hat{\mathbf{n}} = \mathbf{r}$, $\hat{\mathbf{z}}\cdot\hat{\mathbf{n}} = \cos\theta$, $s = \sin\theta$ và $\mathrm{d}A = \sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi$. Thông lượng là $2\pi\int_0^{\pi/2} 3\sin^3\theta\cos\theta\,\mathrm{d}\theta = 2\pi \times \tfrac34 = 3\pi/2$. (d) Số hạng mới bằng không trên mặt phẳng $z = 0$, nên lưu số không thay đổi. Rôta của nó là $(-x, 0, z)$, thành phần $z$ của nó bằng không trên đĩa. Trên cái bát, thông lượng của nó là $\int (z^2 - x^2)\,\mathrm{d}A$. Trên toàn mặt cầu, mỗi hàm $x^2$, $y^2$ và $z^2$ có tích phân $4\pi/3$, một phần ba của $\int r^2\,\mathrm{d}A = 4\pi$, và cái bát có một nửa của mỗi tích phân. Vậy thay đổi là $2\pi/3 - 2\pi/3 = 0$.
:::

::: answer exr:ith-coax
(a) $\mu_0 Is/(2\pi a^2)$, $\mu_0 I/(2\pi s)$ và 0. (b) \qty{4.0e-4}{T}, \qty{8.0e-4}{T} và \qty{1.74e-4}{T}. (c) \qty{6.10e-7}{Wb/m}.
:::

::: solution exr:ith-coax
(a) Theo tính đối xứng, trường chạy vòng quanh trục với một độ lớn chỉ phụ thuộc vào $s$, nên một đường tròn bán kính $s$ có lưu số $2\pi sB$. Bên trong dây, đường tròn bao quanh dòng điện $I s^2/a^2$, giữa dây và ống nó bao quanh $I$, và bên ngoài nó bao quanh $I - I = 0$:
$$ B = \frac{\mu_0 I s}{2\pi a^2} \quad (s < a) , \qquad B = \frac{\mu_0 I}{2\pi s} \quad (a < s < b) , \qquad B = 0 \quad (s > b) . $$
(b) $\mu_0 I/(2\pi) = \qty{4.0e-7}{T m}$, nên $B(a) = \qty{8.0e-4}{T}$ và $B(a/2) = \qty{4.0e-4}{T}$, và $B(b) = \qty{1.74e-4}{T}$. Các giá trị này gấp 16, 8 và 3,5 lần từ trường của Trái Đất. (c) Dải có chiều dài \qty{1}{m} dọc theo trục, và trường cắt nó vuông góc. Vậy từ thông trên một mét là $\int_a^b \mu_0 I/(2\pi s)\,\mathrm{d}s = (\mu_0 I/2\pi)\ln(b/a)$. Với $\ln 4{,}6 = 1{,}526$, giá trị này là \qty{6.10e-7}{Wb/m}. Chia cho dòng điện, nó cho phần độ tự cảm của cáp do khe giữa dây và ống, khoảng \qty{0.3}{µH} trên một mét. Nếu dòng điện phân bố đều trong dây bên trong, trường bên trong dây thêm vào $\mu_0/8\pi = \qty{0.05}{µH}$ trên một mét. (d) Một đường tròn bao quanh toàn bộ cáp không bao quanh dòng điện tổng nào, nên trường bên ngoài bằng không, và la bàn chỉ cảm nhận từ trường của Trái Đất. Một dây dẫn đơn cho \qty{8e-6}{T} tại \qty{5}{cm}, bằng một phần sáu từ trường của Trái Đất.
:::

::: answer exr:ith-magnet-end
(a) \qty{3.14e-5}{Wb} đi ra; nó đi vào trở lại qua mặt cắt. (b) Lớn hơn $+$\qty{3.14e-5}{Wb} một chút. (c) Không.
:::

::: solution exr:ith-magnet-end
(a) Mặt cắt là một đĩa có diện tích $\pi a^2 = \qty{7.85e-5}{m^2}$, được trường đi qua theo hướng về đầu bắc, tức là đi vào mặt cầu. Thông lượng đi vào qua nó là $B\pi a^2 = \qty{3.14e-5}{Wb}$. Thông lượng ra khỏi toàn bộ mặt cầu bằng không theo @eq:ith-no-monopoles-integral, nên phần bên ngoài nam châm mang \qty{3.14e-5}{Wb} đi ra. Các đường sức rời đầu bắc đi vào trở lại qua mặt cắt, bên trong nam châm, và không đường nào kết thúc. (b) Với một trường hướng từ bắc sang nam ở bên trong, thông lượng qua mặt cắt cũng sẽ hướng ra khỏi mặt cầu. Toàn bộ mặt cầu sẽ cho phần bên ngoài, $+$\qty{3.14e-5}{Wb}, cộng với thông lượng đi ra qua mặt cắt, lượng này nhỏ với một nam châm dài: đó là từ tích của đầu bắc. Hai mô hình khác nhau ở bên trong nam châm. Một đầu dò trong một lỗ mảnh dọc theo trục có thể đo trường ở đó, và các hạt tích điện nhanh đi qua sắt bị từ hóa cũng vậy. Cả hai đều cho thấy trường hướng từ nam sang bắc, như trong một vòng dòng điện. (c) Không. Phần mặt cầu bên ngoài nam châm không phải là một mặt kín. Phần còn thiếu, mặt cắt, mang cùng thông lượng đó đi vào.
:::

::: answer exr:ith-wmm-hemisphere
(a) Bắc \qty{-7.696e9}{Wb}, nam \qty{7.696e9}{Wb}. (b) Khoảng \qty{7.69e9}{Wb} đi xuống qua đĩa. (c) \qty{-7.486e9}{Wb} và \qty{-1.74e8}{Wb}, cộng lại \qty{-7.660e9}{Wb}. (d) Đường $B_r = 0$ không phải là đường xích đạo.
:::

::: solution exr:ith-wmm-hemisphere
(a) 1296 ô phía bắc cho \qty{-7.696e9}{Wb} và 1296 ô phía nam cho \qty{7.696e9}{Wb}. Tổng của chúng, \qty{-4.1e5}{Wb}, là thông lượng tổng của @ex:ith-earth-flux. Trường đi vào ở phía bắc và đi ra ở phía nam. (b) Nửa bắc và đĩa xích đạo tạo thành một mặt kín. Từ trường có divergence bằng không ở mọi nơi, cả trong đá và trong sắt của nhân, nên thông lượng ra khỏi mặt này bằng không. Thông lượng ra khỏi nửa mặt cầu là \qty{-7.696e9}{Wb}, nên thông lượng đi xuống qua đĩa là \qty{7.696e9}{Wb} trên lưới này; phần (c) cho giá trị hội tụ, khoảng \qty{7.69e9}{Wb}. Các đường sức cắt mặt phẳng xích đạo từ bắc sang nam ở bên trong Trái Đất. Giả thiết là định luật $\nabla\cdot\mathbf{B} = 0$ bên trong Trái Đất, nơi không ai đo được. (c) Một số hạng cấp $m$ biến thiên như $\cos m\varphi$ hay $\sin m\varphi$, mà tích phân của chúng trên một vòng trọn vẹn bằng không. Với $m = 0$, với $\mu = \cos\theta$ và $\mathrm{d}A = a^2\,\mathrm{d}\mu\,\mathrm{d}\varphi$, thông lượng qua nửa bắc là $2\pi a^2(n + 1)g_n^0\int_0^1 P_n(\mu)\,\mathrm{d}\mu$. Với $n$ chẵn, $P_n$ là hàm chẵn, và $\int_{-1}^1 P_n\,\mathrm{d}\mu = 0$ cho $\int_0^1 P_n\,\mathrm{d}\mu = 0$. Với $n = 1$, tích phân là $\tfrac12$, và thông lượng là $2\pi a^2 g_1^0 = \qty{-7.486e9}{Wb}$. Với $n = 3$, nó là $\tfrac54 - \tfrac32$ chia cho 2, tức $-\tfrac18$, và thông lượng là $-\pi a^2 g_3^0 = \qty{-1.74e8}{Wb}$. Cộng lại, \qty{-7.660e9}{Wb}, thấp hơn độ lớn của tổng trên các ô 0,5 phần trăm. Các số hạng lẻ đến $n = 11$ cho \qty{-7.688e9}{Wb}, và các ô 5 độ, lấy $B_r$ tại tâm của chúng, thêm phần cuối \qty{-0.008e9}{Wb}. (d) Các ô có $B_r > 0$ không tạo thành nửa nam. Một số ô nằm ở phía bắc, và một số ô phía nam có $B_r < 0$. Nửa nam đếm cả hai dấu, còn các ô dương chỉ đếm một dấu, nên thông lượng của chúng lớn hơn \qty{1.6e8}{Wb}.
:::

::: answer exr:ith-go-cube
(a) (i) và (ii) cho 24 với mọi $n$; (iii) cho 18, 23,625 và 23,977. (b) Theo $24/n^2$. (c) 12,7645, 12,5785 và 12,5671, so với $4\pi = 12{,}5664$; (iii) cho 0.
:::

::: solution exr:ith-go-cube
Gói `cubeflux` chứa ba tổng. Tổng (ii) cộng các thông lượng của các hình lập phương nhỏ:

```go file=examples/F3/cubeflux/cubeflux.go region=cells
h := 2 / float64(n)
var sum float64
for i := 0; i < n; i++ {
    x := -1 + (float64(i)+0.5)*h
    for j := 0; j < n; j++ {
        y := -1 + (float64(j)+0.5)*h
        for k := 0; k < n; k++ {
            z := -1 + (float64(k)+0.5)*h
            sum += CellFlux(f, x, y, z, h)
        }
    }
}
return sum
```

(a) Trên các mặt $x = \pm 1$, thành phần pháp tuyến của $(x^3, y^3, z^3)$ bằng 1 tại mọi điểm, nên (i) cho $6 \times 4 = 24$ với mọi $n$. Tổng (ii) cho cùng kết quả đến sai số làm tròn, với trường này và với mọi trường khác, ở mọi $n$. Mỗi mặt bên trong của lưới thuộc về hai hình lập phương nhỏ, với các pháp tuyến ngược nhau và cùng một giá trị tại tâm của nó. Vậy thông lượng của nó triệt tiêu, và cái còn lại là các mặt ngoài, được lấy như trong (i). Đây là lập luận của @sec:ith-gauss-theorem, được làm chính xác cho các tổng. Divergence $3(x^2 + y^2 + z^2)$ tại các tâm cho 18, 23,625 và 23,977 với $n = 2$, 8 và 32. (b) Quy tắc điểm giữa hụt so với $\int_{-1}^1 x^2\,\mathrm{d}x = \tfrac23$ một lượng $h^2/6$ với $h = 2/n$, và tổng (iii) hụt so với 24 đúng một lượng $24/n^2$. Thông lượng của một hình lập phương nhỏ, chia cho thể tích của nó, khác divergence tại tâm của nó một số hạng bậc $h^2$, và các số hạng này không triệt tiêu nhau. (c) Các mặt cho 12,7645 với $n = 4$, 12,5785 với $n = 16$ và 12,5671 với $n = 64$, với các sai số 0,198, 0,0121 và $7{,}6 \times 10^{-4}$, giảm theo $1/n^2$. Tổng (iii) cho 0 với mọi $n$, vì divergence bằng không tại mỗi tâm. Định lí đòi hỏi một trường có các đạo hàm liên tục trong toàn miền, còn trường này vô hạn tại $\mathbf{p}$. Tổng (ii) vẫn bằng (i). Các hình lập phương nhỏ gần $\mathbf{p}$ cho những giá trị lớn mang cả hai dấu, và chúng mang phần $4\pi$. Với $n = 8$, hình lập phương chứa điện tích cho 47,75 và hình lập phương kề nó cho $-33{,}04$.
:::

::: answer exr:ith-lab-earth
(a) Các mặt đối diện nhận các từ thông ngược dấu, nên tổng bằng không. (b) \qty{-0.433}{\mu Wb} trên mỗi mặt và \qty{-2.60}{\mu Wb} tất cả, hơn 40 lần độ bất định. (c) \qty{0.30}{\mu Wb} theo cả hai cách; nền của bước 3 loại bỏ nó.
:::

::: solution exr:ith-lab-earth
(a) Từ trường của Trái Đất như nhau tại mọi điểm của hộp. Trên mặt $+x$ nó cộng thêm $B_x A$, và trên mặt $-x$, có pháp tuyến $-\hat{\mathbf{x}}$, nó cộng thêm $-B_x A$; điều tương tự đúng với $y$ và $z$. Sáu số hạng triệt tiêu nhau từng cặp. Đây là định lí divergence cho một trường đều, có divergence bằng không. Một mặt riêng lẻ có thể nhận tới $\qty{50}{\mu T} \times \qty{0.01}{m^2} = \qty{0.50}{\mu Wb}$, bằng cỡ từ thông của nam châm qua các mặt. (b) Điện thoại nằm phẳng, nên nó đọc thành phần thẳng đứng của trường, $-\qty{50}{\mu T} \times \sin 60° = \qty{-43.3}{\mu T}$, trên mọi mặt. Mỗi mặt nhận $\qty{-43.3}{\mu T} \times \qty{0.01}{m^2} = \qty{-0.433}{\mu Wb}$, và sáu mặt cho \qty{-2.60}{\mu Wb}, gấp 43 lần độ bất định của bài thực hành. Các số đọc mô phỏng cho \qty{-2.61}{\mu Wb}, tức cùng giá trị đó cộng với từ thông tổng của nam châm. Các từ thông không còn triệt tiêu nhau vì hộp xoay còn trường thì không: pháp tuyến của mỗi mặt lần lượt hướng lên. (c) Độ lệch nằm dọc theo trục $z$ của điện thoại, và theo cả hai cách, trục đó hướng dọc theo pháp tuyến hướng ra ngoài của mặt mà điện thoại nằm trên. Vậy mỗi mặt nhận $\qty{5}{\mu T} \times \qty{0.01}{m^2} = \qty{0.050}{\mu Wb}$ và từ thông tổng là \qty{0.30}{\mu Wb}, gấp năm lần độ bất định. Một sai số xoay theo pháp tuyến thì không triệt tiêu. Các số đọc khi nam châm ở xa, trong bước 3, chứa độ lệch cũng như từ trường của Trái Đất, và trừ chúng đi sẽ loại bỏ cả hai.
:::

::: answer exr:ith-lab-touch
(a) Lấy tích phân của $B_z\,2\pi s\,\mathrm{d}s$. (b) Tại $s = \sqrt{2}\,d = \qty{8.5}{mm}$, $\Phi = \mu_0 m/(3\sqrt{3}\,d) = \qty{10.1}{\mu Wb}$; trường tại tâm là \qty{0.23}{T}, gấp 50 đến 100 lần thang đo. (c) $\Phi(s)$ giảm tới không; hộp chứa toàn bộ nam châm. (d) \qty{93}{\mu Wb}, lớn gấp mười lần.
:::

::: solution exr:ith-lab-touch
(a) Vành khăn giữa $s$ và $s + \mathrm{d}s$ có diện tích $2\pi s\,\mathrm{d}s$, nên $\Phi(s) = \int_0^s B_z\,2\pi s'\,\mathrm{d}s'$. Đạo hàm của $s^2/(s^2 + d^2)^{3/2}$ là
$$ \frac{2s}{(s^2 + d^2)^{3/2}} - \frac{3s^3}{(s^2 + d^2)^{5/2}} = \frac{s\,(2d^2 - s^2)}{(s^2 + d^2)^{5/2}} , $$
và $\mu_0 m/2$ nhân với nó bằng $2\pi s\,B_z$. Tại $s = 0$ cả hai vế bằng không, nên $\Phi(s) = \mu_0 m s^2/\bigl(2(s^2 + d^2)^{3/2}\bigr)$. (b) $\Phi$ tăng khi $B_z > 0$, cho đến $s = \sqrt{2}\,d = \qty{8.5}{mm}$, tại đó $\Phi = \mu_0 m \cdot 2d^2/\bigl(2(3d^2)^{3/2}\bigr) = \mu_0 m/(3\sqrt{3}\,d)$. Với $m = \qty{0.25}{A.m^2}$ và $d = \qty{0.006}{m}$, $\Phi = \qty{1.01e-5}{Wb}$, khoảng \qty{10.1}{\mu Wb}, gấp tám lần từ thông lớn nhất qua một mặt trong bài thực hành. Trường tại tâm là $B_z = \mu_0 m/(2\pi d^3) = \qty{0.23}{T}$, gấp 50 đến 100 lần một thang đo vài nghìn micrôtesla, nên điện thoại bị bão hòa ở đó. (c) Khi $s \gg d$, $\Phi \approx \mu_0 m/(2s)$, giảm tới không: từ thông rời khỏi vùng bán kính \qty{8.5}{mm} quay vào trở lại qua phần còn lại của mặt phẳng, nơi $B_z < 0$. Trên hộp, nó quay vào trở lại qua phần còn lại của mặt đáy và qua các mặt khác. Mặt của hộp không cắt qua nam châm, nên nó chứa toàn bộ nam châm, và mỗi đường sức rời khỏi hộp đều quay vào trở lại hộp. Định luật không quan tâm nam châm ở gần đến đâu. (d) Quy tắc điểm giữa lấy trường tại tâm cho cả ô: $\qty{0.23}{T} \times \qty{4e-4}{m^2} = \qty{93}{\mu Wb}$, gấp mười lần giá trị đúng \qty{9.57}{\mu Wb}. Trường thay đổi trên \qty{8.5}{mm}, ít hơn một ô, nên lưới không theo kịp nó, và cảm biến cũng bị bão hòa. Một nam châm sát một mặt làm hỏng phép đo, không làm hỏng định luật. Đó là lí do bài thực hành giữ nó cách mỗi mặt hơn \qty{3}{cm}.
:::

::: hint exr:ith-lab-grid
Viết trường của lưỡng cực như một hàm của một điểm, và cộng $B_z$ nhân với $(L/n)^2$ trên các tâm của các ô, với $L = \qty{0.10}{m}$. Với (b), sai số của $n^2$ điểm là độc lập, và mỗi sai số được nhân với một diện tích $(L/n)^2$.
:::

::: answer exr:ith-lab-grid
(a) Các sai số là \qty{-0.0130}{\mu Wb}, \qty{-0.0034}{\mu Wb} và \qty{-0.0008}{\mu Wb}; chúng giảm theo thừa số khoảng 4. (b) \qty{0.019}{\mu Wb} và \qty{0.0095}{\mu Wb}. (c) Lưới mịn hơn cho khoảng \qty{0.029}{\mu Wb}, một nửa; bốn số đọc ở mỗi điểm cho \qty{0.036}{\mu Wb}, vì phần lưới giữ nguyên.
:::

::: solution exr:ith-lab-grid
(a) Các tổng là \qty{-1.27570}{\mu Wb}, \qty{-1.26611}{\mu Wb} và \qty{-1.26359}{\mu Wb} với $n = 5$, 10 và 20, nên các sai số là \qty{-0.01295}{\mu Wb}, \qty{-0.00337}{\mu Wb} và \qty{-0.00085}{\mu Wb}. Mỗi khi $n$ tăng gấp đôi, sai số giảm 3,8 lần rồi 4,0 lần, như với quy tắc điểm giữa, có sai số tỉ lệ với bình phương của bước. Tại $n = 5$ nó khoảng một phần ba phần vị trí, \qty{0.038}{\mu Wb}, nên lưới của bài thực hành đủ mịn trên mặt này. (b) Một độ dời làm số đọc của một điểm thay đổi khoảng $g\,\delta$, với $g$ là gradient và $\delta = \qty{2}{mm}$, và làm từ thông thay đổi $g\,\delta\,(L/n)^2$. Các sai số của $n^2$ điểm là độc lập, nên chúng cộng theo căn bậc hai của tổng bình phương thành $\sqrt{n^2}\,\bar{g}\,\delta\,(L/n)^2 = \bar{g}\,\delta L^2/n$, với $\bar{g}$ là căn bậc hai của trung bình bình phương của gradient trên mặt. Vậy phần vị trí giảm theo $1/n$: \qty{0.019}{\mu Wb} tại $n = 10$ và \qty{0.0095}{\mu Wb} tại $n = 20$. Mô hình, với gradient chính xác, cho 0,0187 và \qty{0.0093}{\mu Wb}. (c) Với từ thông tổng, bài thực hành có nhiễu \qty{0.004}{\mu Wb}, vị trí \qty{0.056}{\mu Wb} và lưới \qty{0.023}{\mu Wb}, tất cả là \qty{0.061}{\mu Wb}. Lưới 10 nhân 10 làm phần vị trí giảm một nửa, còn \qty{0.028}{\mu Wb}, và làm phần lưới giảm bốn lần, còn khoảng \qty{0.006}{\mu Wb}. Nhiễu vẫn nhỏ, nên tổng khoảng \qty{0.029}{\mu Wb}, một nửa. Bốn số đọc ở mỗi điểm, mỗi lần ở một vị trí mới, cũng làm phần vị trí giảm một nửa, vì trung bình của bốn sai số độc lập có sai số bằng một nửa. Nhưng phần lưới vẫn là \qty{0.023}{\mu Wb}, và tổng khoảng \qty{0.036}{\mu Wb}. Lưới mịn hơn tốt hơn, vì nó giảm cả hai phần lớn.
:::
