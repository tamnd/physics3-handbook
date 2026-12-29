---
title: Lời giải
source: content/E4-electrodynamics/02-multipoles/solutions.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mpl-ready
1. $V = qd\cos\theta/(4\pi\varepsilon_0r^2)$, với mômen lưỡng cực $p = qd$ hướng từ $-q$ tới $q$. Thế giảm theo $1/r^2$, nhanh hơn thế của một điện tích một bậc.
2. Mômen lực là $\mathbf{p}\times\mathbf{E}$, có độ lớn $pE\sin\theta$, và năng lượng là $-pE\cos\theta$. Lưỡng cực đứng yên ở $\theta = 0$ và ở $\theta = 180°$, và chỉ $\theta = 0$, cùng chiều trường, là bền.
3. $P_0 = 1$, $P_1 = x$ và $P_2 = (3x^2 - 1)/2$. Hệ không có điện tích và không có mômen lưỡng cực, nên số hạng theo $1/r^3$ dẫn đầu: $V = 2qd^2P_2(\cos\theta)/(4\pi\varepsilon_0r^3)$.
4. Có $2\ell + 1 = 5$ hàm. Trên mặt cầu đơn vị, một hàm tỉ lệ với $3z^2 - 1$; một hàm khác tỉ lệ với $xy$.
5. Các trục chính là các hướng mà theo đó $I_{ij}$ tác dụng lên một vectơ như một con số, tức các vectơ riêng của nó. Một ma trận đối xứng thực có các trị riêng thực, và các vectơ riêng ứng với những trị riêng khác nhau thì vuông góc với nhau, nên luôn có ba trục vuông góc với nhau.
:::

::: answer chk:mpl-expansion
1. $\mathbf{p} = qa(1, -1, 0)$. Mỗi điện tích có một trong hai toạ độ $x$, $y$ bằng không, nên $Q_{xy} = 0$. Vì $\mathbf{p} \ne 0$, $Q_{xy}$ thay đổi theo gốc toạ độ: theo @eq:mpl-shift-q, phép dời $\mathbf{a}$ cho $Q'_{xy} = -3qa(a_y - a_x)$, chỉ bằng không khi $a_x = a_y$.
2. Cả hai đều bằng không. Phép quay quanh tâm giữ nguyên vỏ cầu, nên $\mathbf{p}$ phải bằng không và $Q_{ij}$ phải là một bội của $\delta_{ij}$, mà bội ấy chỉ không có vết khi nó bằng không. Điều này đúng ở mọi bậc, nên trường bên ngoài là trường của một điện tích điểm $Q$ đặt ở tâm, như định luật Gauss cho biết.
3. Phân tử nước trung hoà, nên theo @eq:mpl-shift-p mômen lưỡng cực của nó như nhau đối với mọi điểm. Ion $\mathrm{OH}^-$ có điện tích $-e$, nên mômen của nó thay đổi một lượng $e\mathbf{a}$ khi gốc toạ độ dời một đoạn $\mathbf{a}$. Mômen của một ion chỉ có nghĩa khi đi kèm với điểm mà nó được tính đối với, thường là khối tâm của ion.
:::

::: answer chk:mpl-dipole
1. $E_r = 2p\cos 45°/(4\pi\varepsilon_0r^3) = \qty{7.87e7}{V/m}$ và $E_\theta = \qty{3.93e7}{V/m}$. Trường hợp với $\hat{\mathbf{r}}$ góc $\arctan(\tfrac{1}{2}\tan\theta) = 26{,}6°$, lệch về phía $\theta$ lớn hơn.
2. Theo @eq:mpl-dipole-force, $\mathbf{F} = p\,\partial\mathbf{E}/\partial s = -p\lambda/(2\pi\varepsilon_0s^2)\,\hat{\mathbf{s}}$. Lưỡng cực bị kéo về phía dây, nơi trường mạnh hơn, và lực giảm theo $1/s^2$.
3. $\mathcal{D}/\varepsilon_0 = \qty{0.113}{V}$, thế bên trong cao hơn nếu tấm dương quay vào trong. Trường bên ngoài bằng không.
:::

::: answer chk:mpl-quadrupole
1. $Q_{xx} = Q_{yy} = 2qa^2$, $Q_{zz} = -4qa^2$, và các thành phần ngoài đường chéo bằng không. Điện tích ở gốc toạ độ không đóng góp gì. Tenxơ là tenxơ trục quanh $z$. Một vòng điện tích dương bao quanh một tâm âm là một phân bố điện tích bị ép dẹt, và $Q_{zz}$ âm, như với một vật dạng dẹt.
2. Nếu điện tích và mômen lưỡng cực bằng không thì không có cả hai. Năng lượng @eq:mpl-energy-series của một tứ cực chỉ chứa các đạo hàm của trường, mà trong điện trường đều chúng bằng không.
3. \qty{4.33}{\micro T}, so với \qty{4.48}{\micro T} từ tổng chính xác. Số hạng tiếp theo của cặp nam châm nhỏ hơn một thừa số $\tfrac{10}{3}(s/2r)^2$, bằng \qty{3}{\%} khi $s/r = 0{,}2$, nên công thức trường xa chỉ tốt khi khoảng cách giữa hai đĩa còn nhỏ so với khoảng cách đo.
:::

::: answer chk:mpl-spherical
1. $2\ell + 1 = 9$. Một tenxơ đối xứng hạng 4 trong ba chiều có 15 thành phần. Các vết của nó tạo thành một tenxơ đối xứng hạng 2, gồm sáu số, và $15 - 6 = 9$.
2. $Q_{xz}$ và $Q_{yz}$, một trong hai hoặc cả hai. Các thành phần trên đường chéo và $Q_{xy}$ bằng không.
3. Hình lập phương giữ nguyên qua phép nghịch đảo $\mathbf{r} \to -\mathbf{r}$, nên mọi $\ell$ lẻ đều mất. Số hạng $\ell = 2$ cũng mất, vì phép quay $90°$ quanh mỗi trục giữ nguyên hình lập phương, nên các đạo hàm bậc hai của $V$ đều bằng nhau, mà tổng của chúng bằng không. Số hạng đầu tiên sau hằng số là $\ell = 4$.
:::

## Khai triển theo 1/r

::: answer exr:mpl-cross
(a) $q = 0$, $\mathbf{p} = 0$, $Q_{xx} = -4qa^2$, $Q_{yy} = Q_{zz} = 2qa^2$, các thành phần còn lại bằng không: tenxơ trục quanh $x$. (b) \qty{14.40}{mV} so với \qty{14.29}{mV} trên trục $z$; \qty{-28.80}{mV} so với \qty{-29.09}{mV} trên trục $x$. (c) Không mômen nào.
:::

::: solution exr:mpl-cross
(a) Điện tích toàn phần là $2q - q - q = 0$, và hai điện tích $-q$ nằm ở hai điểm đối xứng gương, nên $\mathbf{p} = 0$. Mỗi điện tích ấy góp $-q(3a^2 - a^2) = -2qa^2$ vào $Q_{xx}$ và $-q(0 - a^2) = qa^2$ vào $Q_{yy}$ và vào $Q_{zz}$. Điện tích ở gốc toạ độ không góp gì. Vậy $Q_{xx} = -4qa^2$ và $Q_{yy} = Q_{zz} = 2qa^2$, không có vết và không có thành phần ngoài đường chéo. Tenxơ là tenxơ trục quanh $x$, đường thẳng chứa các điện tích.

(b) Trên trục $z$, @eq:mpl-expansion cho
$$ V = \frac{Q_{zz}}{4\pi\varepsilon_0\cdot 2r^3} = \frac{qa^2}{4\pi\varepsilon_0r^3} = \frac{\qty{8.988e9}{N.m^2/C^2} \times \qty{1.602e-19}{C} \times \qty{1e-20}{m^2}}{\qty{1e-27}{m^3}} = \qty{14.40}{mV} . $$
Tổng chính xác $2kq/r - 2kq/\sqrt{r^2 + a^2}$ bằng \qty{14.29}{mV}, nên số hạng tứ cực cao hơn \qty{0.75}{\%}. Trên trục $x$, $V = Q_{xx}/(8\pi\varepsilon_0r^3) = \qty{-28.80}{mV}$, so với giá trị chính xác $2kq/r - kq/(r - a) - kq/(r + a) = \qty{-29.09}{mV}$, thấp hơn \qty{1.0}{\%}. Cả hai sai số đều cỡ $(a/r)^2 = \qty{1}{\%}$, độ lớn của số hạng khác không tiếp theo, $\ell = 4$. Số hạng $\ell = 3$ bằng không vì hệ giữ nguyên qua phép nghịch đảo.

(c) Điện tích và mômen lưỡng cực bằng không, nên theo @eq:mpl-shift-q tứ cực cũng không đổi, và cả ba mômen giữ nguyên như cũ.
:::

::: answer exr:mpl-shift
(c) $a_z = Q_{zz}/(4p)$, $a_x = Q_{xz}/(3p)$, $a_y = Q_{yz}/(3p)$. (d) Phép dời có ba con số còn tứ cực có năm; hai tổ hợp $Q_{xx} - Q_{yy}$ và $Q_{xy}$ do chính vật quyết định.
:::

::: solution exr:mpl-shift
(a) Đối với gốc mới, điện tích $q_n$ nằm ở $\mathbf{x}_n - \mathbf{a}$. Khai triển từng số hạng của @eq:mpl-moments:
$$ 3(x_i - a_i)(x_j - a_j) - \lvert\mathbf{x} - \mathbf{a}\rvert^2\delta_{ij} = (3x_ix_j - r^2\delta_{ij}) - 3(x_ia_j + a_ix_j) + 2(\mathbf{x}\cdot\mathbf{a})\delta_{ij} + (3a_ia_j - a^2\delta_{ij}) . $$
Nhân với $q_n$ rồi cộng lại: ngoặc đầu cho $Q_{ij}$, hai số hạng tiếp theo cho $\mathbf{p}$, và ngoặc cuối cho $q$. Đó là @eq:mpl-shift-q.

(b) Với $q = 0$ và $p_i = p\,\delta_{iz}$, độ biến thiên là $\Delta Q_{ij} = -3p(\delta_{iz}a_j + a_i\delta_{jz}) + 2pa_z\delta_{ij}$. Vậy $\Delta Q_{zz} = -4pa_z$, $\Delta Q_{xz} = -3pa_x$ và $\Delta Q_{yz} = -3pa_y$. Mặt khác $\Delta Q_{xx} = \Delta Q_{yy} = 2pa_z$ và $\Delta Q_{xy} = 0$, nên $Q_{xx} - Q_{yy}$ và $Q_{xy}$ giữ nguyên.

(c) Đòi ba giá trị mới bằng không: $a_z = Q_{zz}/(4p)$, $a_x = Q_{xz}/(3p)$ và $a_y = Q_{yz}/(3p)$. Giá trị đầu là tâm lưỡng cực của @sec:mpl-expansion; hai giá trị kia dời nó theo phương vuông góc với trục.

(d) Tứ cực có năm con số tự do còn phép dời chỉ có ba, nên nói chung còn lại hai. Đó là $Q_{xx} - Q_{yy}$ và $Q_{xy}$, các mômen có $m = \pm 2$ đối với trục của lưỡng cực (@tbl:mpl-dictionary). Chúng không phụ thuộc vào gốc toạ độ, và cho biết điện tích phân bố quanh trục lưỡng cực như thế nào, điều thuộc về chính vật. Chỉ vật nào có điện tích phân bố quanh trục ấy như nhau theo mọi góc mới mất toàn bộ tứ cực tại tâm lưỡng cực.
:::

## Lưỡng cực điện

::: answer exr:mpl-dipole-lines
(c) $\theta = 54{,}7°$ và $125{,}3°$, nơi $3\cos^2\theta = 1$. (d) Nó tăng $8\sqrt{5/2} = 12{,}6$ lần.
:::

::: solution exr:mpl-dipole-lines
(a) Hàm $1/r$ thoả mãn phương trình Laplace ở ngoài gốc toạ độ, và mọi đạo hàm của nó cũng vậy, vì có thể lấy đạo hàm theo thứ tự nào cũng được. $V = -\mathbf{p}\cdot\nabla(1/r)$ là tổng của ba đạo hàm như thế. Tính trực tiếp, lấy $\mathbf{p}$ dọc theo $z$, khi đó $V \propto zr^{-3}$. Với $\nabla^2r^n = n(n + 1)r^{n-2}$,
$$ \nabla^2(zr^{-3}) = z\,\nabla^2r^{-3} + 2\,\partial_zr^{-3} = 6zr^{-5} - 6zr^{-5} = 0 . $$

(b) Dọc theo một đường sức, $\mathrm{d}r/E_r = r\,\mathrm{d}\theta/E_\theta$, nên $\mathrm{d}r/r = 2\cot\theta\,\mathrm{d}\theta$. Lấy tích phân được $\ln r = 2\ln\sin\theta + \text{hằng số}$, tức $r = C\sin^2\theta$.

(c) $\mathbf{E}\cdot\mathbf{p}$ tỉ lệ với $3(\mathbf{p}\cdot\hat{\mathbf{r}})^2 - p^2 = p^2(3\cos^2\theta - 1)$. Nó bằng không tại $\cos\theta = \pm 1/\sqrt{3}$, tức ở $54{,}7°$ và $125{,}3°$. Trên hai mặt nón này, trường vuông góc với $\mathbf{p}$, và $E_z = 0$.

(d) Độ lớn của trường là $p\sqrt{1 + 3\cos^2\theta}/(4\pi\varepsilon_0r^3)$. Trên mặt phẳng xích đạo $r = C$ và độ lớn là $p/(4\pi\varepsilon_0C^3)$. Tại $r = C/2$, $\sin^2\theta = 1/2$, nên $\theta = 45°$ và độ lớn là $\sqrt{5/2}\times 8\,p/(4\pi\varepsilon_0C^3)$. Trường tăng 12,6 lần, chủ yếu vì đường sức đi lại gần hơn.
:::

::: answer exr:mpl-steam
(a) \qty{1.97e25}{m^{-3}}. (b) $\langle\cos\theta\rangle = 4{,}0 \times 10^{-4}$, nên \qty{2.5e-33}{C.m}. (c) $P = \qty{4.9e-8}{C/m^2}$ và $P/(\varepsilon_0E) = 5{,}5 \times 10^{-3}$. (d) Nó giữ nguyên; nó giảm còn $3{,}4 \times 10^{-3}$.
:::

::: solution exr:mpl-steam
(a) $n = P/(k_\mathrm{B}T) = \qty{101325}{Pa}/(\qty{1.381e-23}{J/K} \times \qty{373.15}{K}) = \qty{1.97e25}{m^{-3}}$.

(b) $pE = \qty{6.19e-24}{J}$ và $3k_\mathrm{B}T = \qty{1.55e-20}{J}$, nên $\langle\cos\theta\rangle = 4{,}0 \times 10^{-4}$. Trung bình mỗi phân tử góp $p\langle\cos\theta\rangle = \qty{2.5e-33}{C.m}$ dọc theo trường.

(c) $P = n\,p\langle\cos\theta\rangle = \qty{4.9e-8}{C/m^2}$. Với $\varepsilon_0E = \qty{8.85e-6}{C/m^2}$, tỉ số là
$$ \frac{P}{\varepsilon_0E} = \frac{np^2}{3\varepsilon_0k_\mathrm{B}T} = 5.5 \times 10^{-3} . $$
Các phân tử quay rất ít, nhưng chúng rất nhiều.

(d) Điện trường không có mặt trong tỉ số, nên tăng $E$ gấp đôi thì $P$ tăng gấp đôi và tỉ số giữ nguyên, chừng nào $pE$ vẫn nhỏ so với $k_\mathrm{B}T$. Ở áp suất không đổi, $n$ tỉ lệ với $1/T$, và độ quay trung bình cũng tỉ lệ với $1/T$, nên tỉ số tỉ lệ với $1/T^2$: nó được nhân với $(373/473)^2 = 0{,}62$, còn $3{,}4 \times 10^{-3}$. Giá trị đo được của hơi nước lớn hơn một chút, vì điện trường còn làm dịch các điện tích bên trong mỗi phân tử. Chương 3 gọi tỉ số này là độ cảm điện.
:::

::: hint exr:mpl-steam
Áp suất của chất khí là $nk_\mathrm{B}T$.
:::

::: answer exr:mpl-disc-layer
(a) $V = -(\mathcal{D}/2\varepsilon_0)(1 - \lvert z\rvert/\sqrt{z^2 + R^2})$ khi $z < 0$. (c) $p = \pi R^2\mathcal{D}$ theo chiều $+z$. (d) \qty{0.113}{V}; \qty{50.9}{mV}, \qty{16.5}{mV} và \qty{0.280}{mV}, so với \qty{0.282}{mV} của lưỡng cực; chính xác tới \qty{1}{\%} khi xa hơn khoảng \qty{8.6}{cm}.
:::

::: solution exr:mpl-disc-layer
(a) Từ một điểm trên trục ở độ cao $z > 0$, đĩa chiếm hình nón có nửa góc ở đỉnh $\alpha$, với $\cos\alpha = z/\sqrt{z^2 + R^2}$. Hình nón có nửa góc ở đỉnh $\alpha$ chứa góc khối $\Omega = 2\pi(1 - \cos\alpha)$, nên @eq:mpl-layer cho
$$ V = \frac{\mathcal{D}}{2\varepsilon_0}\left(1 - \frac{z}{\sqrt{z^2 + R^2}}\right) . $$
Bên dưới đĩa, điểm nhìn vào tấm âm, $\Omega$ đổi dấu, và $V = -(\mathcal{D}/2\varepsilon_0)(1 - \lvert z\rvert/\sqrt{z^2 + R^2})$.

(b) Khi $z \to 0$ từ phía trên, $V \to \mathcal{D}/2\varepsilon_0$, còn từ phía dưới $V \to -\mathcal{D}/2\varepsilon_0$. Bước nhảy là $\mathcal{D}/\varepsilon_0$, đúng như @eq:mpl-layer-jump nói cho mọi lớp.

(c) Khi $z \gg R$, $1 - z/\sqrt{z^2 + R^2} \approx R^2/2z^2$, nên $V \approx \mathcal{D}R^2/(4\varepsilon_0z^2)$. Đây là $p/(4\pi\varepsilon_0z^2)$, thế của một lưỡng cực trên trục của nó, với $p = \pi R^2\mathcal{D}$: mômen của từng mảnh, $\mathcal{D}\,\mathrm{d}A$, cộng lại trên cả đĩa.

(d) Bước nhảy là $\qty{1e-12}{C/m}/\qty{8.854e-12}{F/m} = \qty{0.113}{V}$, và $\mathcal{D}/2\varepsilon_0 = \qty{56.5}{mV}$. Ở \qty{1}{mm}, biểu thức trong ngoặc bằng $0{,}900$ và $V = \qty{50.9}{mV}$; ở \qty{1}{cm} nó bằng $0{,}293$ và $V = \qty{16.5}{mV}$; ở \qty{10}{cm}, $V = \qty{0.280}{mV}$, so với \qty{0.282}{mV} theo (c). Tỉ số giữa giá trị chính xác và giá trị trường xa bằng $1 - \tfrac{3}{4}R^2/z^2$ ở bậc nhất, nên sai số bằng \qty{1}{\%} tại $z = 8{,}6R$, khoảng \qty{8.6}{cm}.
:::

::: hint exr:mpl-disc-layer
Hình nón có nửa góc ở đỉnh $\alpha$ chứa góc khối $2\pi(1 - \cos\alpha)$.
:::

## Tứ cực

::: answer exr:mpl-ion-co2
(c) Đầu hướng vào \qty{-0.103}{eV}, cạnh hướng vào \qty{+0.051}{eV}; hiệu là \qty{0.154}{eV}, tức 6,0 $k_\mathrm{B}T$. Phân tử quay một đầu oxi về phía ion. (d) Các điện tích điểm cho \qty{-0.109}{eV} và \qty{+0.049}{eV}; phân tử nước cho \qty{-0.223}{eV}.
:::

::: solution exr:mpl-ion-co2
(a) Với điện tích $Q'$ ở $z = R$, thế gần gốc toạ độ là $V_\mathrm{e} = Q'/(4\pi\varepsilon_0\lvert\mathbf{r} - R\hat{\mathbf{z}}\rvert)$, và đạo hàm bậc hai của nó dọc theo trục là $V_{zz} = 2Q'/(4\pi\varepsilon_0R^3)$. Gradien có trục là $z$, nên @eq:mpl-quad-energy cho $U = Q_{zz}V_{zz}/4 = Q'\Theta/(4\pi\varepsilon_0R^3)$, với $Q_{zz} = 2\Theta$.

(b) Giờ điện tích nằm ở $x = R$. Gradien có trục là $x$: $V_{xx} = 2Q'/(4\pi\varepsilon_0R^3)$ và $V_{yy} = V_{zz} = -Q'/(4\pi\varepsilon_0R^3)$. Tứ cực có trục là $z$, với $Q_{xx} = Q_{yy} = -\Theta$ và $Q_{zz} = 2\Theta$. Khi đó
$$ Q_{ij}V_{ij} = \frac{Q'\Theta}{4\pi\varepsilon_0R^3}\,(-2 + 1 - 2) = -\frac{3Q'\Theta}{4\pi\varepsilon_0R^3} , $$
và với thừa số $1/6$ của @eq:mpl-energy-series, $U = -Q'\Theta/(8\pi\varepsilon_0R^3)$.

(c) $e/(4\pi\varepsilon_0R^3) = \qty{1.15e19}{V/m^2}$ ở \qty{0.5}{nm}, nên khi đầu hướng vào $U = \qty{-1.65e-20}{J} = \qty{-0.103}{eV}$, còn khi cạnh hướng vào thì bằng một nửa với dấu ngược lại, \qty{+0.051}{eV}. Hiệu \qty{0.154}{eV} bằng 6,0 lần $k_\mathrm{B}T = \qty{0.0259}{eV}$. Trong trường hợp thứ nhất ion ở gần đầu oxi mang điện âm, trong trường hợp thứ hai ion ở gần nguyên tử cacbon mang điện dương. Vậy phân tử quay một đầu về phía ion dương, và ion giữ nó ở đó gần như mọi lúc.

(d) Với $\delta = 0{,}332\,e$ và $b = \qty{116.0}{pm}$, tổng chính xác của ba năng lượng Coulomb là \qty{-0.109}{eV} khi đầu hướng vào và \qty{+0.049}{eV} khi cạnh hướng vào, lệch \qty{6}{\%} và \qty{4}{\%} so với các số hạng tứ cực, vì $b/R = 0{,}23$ không nhỏ. Một phân tử nước hướng nguyên tử oxi vào ion có $U = -pe/(4\pi\varepsilon_0R^2) = \qty{-0.223}{eV}$, gấp đôi. Năng lượng của nó cũng giảm theo $1/R^2$, chứ không theo $1/R^3$.
:::

::: hint exr:mpl-ion-co2
Ở (b), gradien có trục là đường thẳng nối tới điện tích, còn tứ cực có trục là trục riêng của nó. Viết cả hai thành ma trận chéo rồi cộng các tích của các phần tử trên đường chéo.
:::

::: answer exr:mpl-spheroid
(c) $a = \qty{7.69}{fm}$, $b = \qty{5.73}{fm}$, $a/b = 1{,}34$.
:::

::: solution exr:mpl-spheroid
(a) Phép biến đổi $x = x''$, $y = y''$, $z = (a/b)z''$ đưa quả cầu bán kính $b$ thành elipxôit và nhân mọi thể tích với $a/b$, nên các giá trị trung bình trên thể tích được chuyển sang nguyên vẹn. Trên quả cầu bán kính $b$, $\langle x''^2\rangle = \tfrac{1}{3}\langle r''^2\rangle = \tfrac{1}{3}\cdot\tfrac{3}{5}b^2 = b^2/5$, và tương tự với $y''$ và $z''$. Vậy $\langle x^2\rangle = \langle y^2\rangle = b^2/5$ và $\langle z^2\rangle = (a/b)^2\,b^2/5 = a^2/5$.

(b) $3z^2 - r^2 = 2z^2 - x^2 - y^2$, nên
$$ Q_0 = \frac{1}{e}\int\rho\,(3z^2 - r^2)\,\mathrm{d}V = Z\left(\frac{2a^2}{5} - \frac{2b^2}{5}\right) = \frac{2}{5}Z\,(a^2 - b^2) . $$

(c) $a^2 - b^2 = 5Q_0/(2Z) = 5 \times \qty{748}{fm^2}/142 = \qty{26.3}{fm^2}$. Chia cho $a + b = \qty{13.42}{fm}$ được $a - b = \qty{1.96}{fm}$. Vậy $a = \qty{7.69}{fm}$, $b = \qty{5.73}{fm}$ và $a/b = 1{,}34$, một quả bóng bầu dục dài hơn bề ngang của nó một phần ba.

(d) Đơtêron gồm một proton và một nơtron liên kết lỏng lẻo, phần lớn thời gian ở xa nhau. Điện tích của nó là điện tích của một proton bị chuyển động của cặp hạt làm nhoè ra, chứ không phải một mật độ đều có mép sắc. Tứ cực nhỏ của nó đến từ một phần nhỏ trong trạng thái của nó, trong đó hai nuclôn quay quanh nhau, và phần ấy không có hình ảnh nào giống một elipxôit đặc.
:::

::: answer exr:mpl-gradient-turn
(b) $\tau = \tfrac{3}{8}Q_{zz}V_{zz}\sin 2\beta$; bằng không tại $\beta = 0$, $90°$ và $180°$, và chỉ $90°$ là bền. (c) \qty{-24.9}{kHz} ở $90°$, thấp hơn \qty{74.7}{kHz} so với giá trị ở $\beta = 0$ là \qty{49.8}{kHz}.
:::

::: solution exr:mpl-gradient-turn
(a) Gradien là $V_{ij} = V_{zz}\,\mathrm{diag}(-\tfrac{1}{2}, -\tfrac{1}{2}, 1)$, không có vết. Khi đó
$$ Q_{ij}V_{ij} = \frac{Q_{zz}}{2}\left(3n_iV_{ij}n_j - V_{ii}\right) = \frac{3Q_{zz}V_{zz}}{2}\left(n_z^2 - \frac{n_x^2 + n_y^2}{2}\right) = \frac{3Q_{zz}V_{zz}}{2}\,P_2(\cos\beta) , $$
vì $n_z = \cos\beta$ và $n_x^2 + n_y^2 = \sin^2\beta$. Số hạng trong @eq:mpl-energy-series là $Q_{ij}V_{ij}/6$, từ đó $U = \tfrac{1}{4}Q_{zz}V_{zz}P_2(\cos\beta)$. Tại $\beta = 0$ đó chính là @eq:mpl-quad-energy.

(b) Với $\mathrm{d}P_2/\mathrm{d}\beta = -3\cos\beta\sin\beta$, mômen lực làm $\beta$ tăng là
$$ \tau = -\frac{\mathrm{d}U}{\mathrm{d}\beta} = \frac{3}{8}\,Q_{zz}V_{zz}\sin 2\beta . $$
Nó bằng không tại $\beta = 0$, $90°$ và $180°$. Khi $Q_{zz}V_{zz} > 0$, mômen lực làm $\beta$ tăng trong khoảng từ $0$ tới $90°$ và làm $\beta$ giảm trong khoảng từ $90°$ tới $180°$, nên $90°$ là bền và trục nằm vuông góc với gradien. Đó là chỗ $P_2$, và do đó $U$, nhỏ nhất. Khi $Q_{zz}V_{zz} < 0$, hai đầu trục mới là các vị trí bền.

(c) Tại $\beta = 0$, $U/h = \qty{49.8}{kHz}$, lấy từ @ex:mpl-gradient mà không làm tròn. Ở $90°$, $P_2 = -\tfrac{1}{2}$, nên $U/h = \qty{-24.9}{kHz}$, và hiệu là $\tfrac{3}{2} \times \qty{49.8}{kHz} = \qty{74.7}{kHz}$. Một đơtêron tự do không nằm yên ở $90°$: spin của nó bị lượng tử hoá, và gradien làm dịch các mức spin, đó chính là khoảng tách được đo bằng sóng vô tuyến.
:::

## Mômen cầu

::: answer exr:mpl-inner-square
(a) $V \approx (4q/4\pi\varepsilon_0a)(1 - z^2/2a^2)$ dọc theo $z$ và $(4q/4\pi\varepsilon_0a)(1 + x^2/4a^2)$ dọc theo $x$. (c) Bị giữ trong mặt phẳng, bị đẩy ra dọc theo $z$. (d) $\ell = 4$, với $m = \pm 4$.
:::

::: solution exr:mpl-inner-square
(a) Viết chuỗi trong thành tổng các đa thức Legendre, $V = \sum_n q_n\sum_\ell r^\ell P_\ell(\cos\gamma_n)/(4\pi\varepsilon_0a^{\ell + 1})$, tức là @eq:mpl-inside trước khi dùng định lí cộng. Số hạng $\ell = 0$ là $4q/(4\pi\varepsilon_0a)$. Số hạng $\ell = 1$ bằng không, vì các điện tích đi thành từng cặp đối diện. Dọc theo $z$ mọi $\cos\gamma_n$ đều bằng không, nên bốn giá trị của $P_2$ đều là $-\tfrac{1}{2}$, và số hạng $\ell = 2$ là $-2qz^2/(4\pi\varepsilon_0a^3)$. Dọc theo $x$ các giá trị của $\cos\gamma_n$ là $1$, $-1$, $0$ và $0$, các giá trị của $P_2$ cộng lại được $1 + 1 - \tfrac{1}{2} - \tfrac{1}{2} = 1$, và số hạng là $+qx^2/(4\pi\varepsilon_0a^3)$.

(b) Từ (a), $V_{zz} = -4q/(4\pi\varepsilon_0a^3)$ và $V_{xx} = +2q/(4\pi\varepsilon_0a^3)$. Phép quay $90°$ quanh $z$ cho $V_{yy} = V_{xx}$. Ba đạo hàm cộng lại bằng không.

(c) Năng lượng của một điện tích thử dương là $q_0V$. Nó tăng theo mọi hướng trong mặt phẳng, nên điện tích bị giữ ở đó, và nó giảm dọc theo $z$, nên điện tích bị đẩy ra dọc theo trục. Tâm là một điểm yên ngựa, đúng như định lí Earnshaw đòi hỏi.

(d) Dọc theo đường chéo, mỗi $\cos\gamma_n$ bằng $\pm 1/\sqrt{2}$, nên mỗi $P_2$ bằng $\tfrac{1}{4}$, và tổng của chúng lại bằng $1$. Các số hạng $\ell = 3$ bằng không, vì hệ giữ nguyên qua phép nghịch đảo. Với $\ell = 4$, tổng của các $P_4(\cos\gamma_n)$ bằng $1 + 1 + \tfrac{3}{8} + \tfrac{3}{8} = 2{,}75$ dọc theo $x$ và $4P_4(1/\sqrt{2}) = -1{,}625$ dọc theo đường chéo. Phép quay $90°$ quanh $z$ giữ nguyên hình vuông, nên trong mặt phẳng chỉ có thể có $m = 0$ và $m = \pm 4$. Phần $m = 0$ như nhau ở mọi $\varphi$, nên sự khác nhau đến từ $m = \pm 4$, hình mẫu $\cos 4\varphi$.
:::

::: hint exr:mpl-inner-square
$P_4(x) = (35x^4 - 30x^2 + 3)/8$.
:::

::: answer exr:mpl-magnet-pair
(b) Trên trục $x$, $B_z = -3\mu_0ms/(4\pi x^4)$ khi $x > 0$; trên trục $z$, $B_x = -3\mu_0ms/(4\pi z^4)$, nằm ngang, hướng từ đĩa có cực bắc hướng lên sang đĩa có cực nam hướng lên. (c) Chỉ $\ell = 2$, $m = \pm 1$. (d) \qty{7.3}{\micro T}, so với \qty{48.8}{\micro T} phía trên một đĩa.
:::

::: solution exr:mpl-magnet-pair
(a) Hai thế chỉ khác nhau ở vị trí của lưỡng cực. Khi $r \gg s$,
$$ \Phi = \frac{m}{4\pi}\left(\frac{z}{\lvert\mathbf{r} - \tfrac{s}{2}\hat{\mathbf{x}}\rvert^3} - \frac{z}{\lvert\mathbf{r} + \tfrac{s}{2}\hat{\mathbf{x}}\rvert^3}\right) \approx -\frac{ms}{4\pi}\,\frac{\partial}{\partial x}\,\frac{z}{r^3} = \frac{3ms\,xz}{4\pi r^5} . $$

(b) $\partial\Phi/\partial x = (3ms/4\pi)(z/r^5 - 5x^2z/r^7)$ và $\partial\Phi/\partial z = (3ms/4\pi)(x/r^5 - 5xz^2/r^7)$. Trên trục $x$, $z = 0$, chỉ còn đạo hàm thứ hai, nên $B_z = -3\mu_0ms/(4\pi x^4)$ khi $x > 0$: thẳng đứng, đúng thành phần mà điện thoại ở phần mở đầu đo. Trên trục $z$, $x = 0$, chỉ còn đạo hàm thứ nhất, nên $B_x = -3\mu_0ms/(4\pi z^4)$ khi $z > 0$. Ngay phía trên cặp nam châm, trường nằm ngang và hướng theo $-x$. Các đường sức rời mặt trên của đĩa có cực bắc hướng lên, ở $x = s/2$, rồi uốn vòng sang đi vào mặt trên của đĩa kia.

(c) $xz/r^2 = \sin\theta\cos\theta\cos\varphi$ là một tổ hợp của $Y_2^1$ và $Y_2^{-1}$, không có gì khác, nên các mômen duy nhất là $q_{2,\pm 1}$. Ở dạng Descartes, thành phần duy nhất khác không của tenxơ là $Q_{xz}$, đúng như @tbl:mpl-dictionary ghép cặp.

(d) $3\mu_0ms/(4\pi z^4) = 3 \times 10^{-7} \times 0{,}244 \times 0{,}01/10^{-4}\ \unit{T} = \qty{7.3}{\micro T}$ ở \qty{10}{cm} phía trên. Một đĩa trên trục của nó cho $2\mu_0m/(4\pi z^3) = \qty{48.8}{\micro T}$, gấp $2r/3s = 6{,}7$ lần. Trên trục $x$ ở \qty{10}{cm}, (b) cho cùng giá trị \qty{7.3}{\micro T}, còn tổng chính xác của hai trường lưỡng cực cho \qty{7.4}{\micro T} như ở phần mở đầu.
:::
