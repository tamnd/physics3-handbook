---
title: Trường ở mép và trong khe
source: content/F4-mathematical-methods-for-physics-ii/01-analytic/06-anf-edges.md
source_hash: "634989fb"
translator: agent
reviewed_by: ""
---

Mặt ngoài của một vật dẫn trong tĩnh điện là một mặt đẳng thế, như thành của một dòng chảy là một đường dòng. Vậy các ánh xạ của @sec:anf-conformal cũng giải được các trường gần vật dẫn. Mục này tìm xem trường tăng thế nào gần một mép, trường của một dải tích điện, và điện dung của một cáp đồng trục.

## Góc và mép

Cho một vật dẫn ở thế $0$ lấp đầy mặt phẳng bên ngoài một góc có số đo $\alpha$, sao cho trường nằm trong miền $0 < \theta < \alpha$ và hai thành là $\theta = 0$ và $\theta = \alpha$. Với $n = \pi/\alpha$, ánh xạ $z^n$ mở miền đó thành một nửa mặt phẳng, và như trong @eq:anf-corner, thế phức gần góc là
$$ \Phi(z) = -iCz^{n} , \qquad \phi = C s^{n}\sin n\theta , \qquad |\mathbf{E}| = nC s^{n - 1} , $$ {#eq:anf-wedge}
với một hằng số thực $C$ do các điện tích ở xa xác định. Thế bằng không trên cả hai thành, đúng như phải thế, và độ lớn của trường suy ra từ @eq:anf-field. Trong một góc trong, $\alpha = 90^\circ$ và $n = 2$, trường giảm về không như $s$. Trên một mặt phẳng, $n = 1$, nó đều. Tại góc ngoài của một cái hộp, $\alpha = 270^\circ$ và $n = \tfrac{2}{3}$, nó tăng như $s^{-1/3}$. Tại mép của một tấm mỏng, trường đi vòng trọn quanh mép, $\alpha = 360^\circ$ và $n = \tfrac{1}{2}$, và trường tăng như $s^{-1/2}$, trường ở mép của @sec:anf-maps. Điện tích mặt là $\sigma = \varepsilon_0 |\mathbf{E}|$, nên điện tích cũng dồn về mép như $s^{-1/2}$. Mép càng sắc, trường càng lớn, và đó là lí do một mép sắc hay một mũi nhọn là nơi tia lửa điện bắt đầu.

## Một dải tích điện

Một dải kim loại dài, mỏng, rộng $2c$ mang điện tích $\lambda$ trên một đơn vị chiều dài. Tiết diện của nó là đoạn $[-c, c]$, ảnh của đường tròn $|z| = a$ qua @eq:anf-joukowski với $c = 2a$. Trường bên ngoài một hình trụ tích điện bán kính $a$ là trường của một điện tích dây, $-(\lambda/2\pi\varepsilon_0)\ln(z/a)$, và hình trụ là một mặt đẳng thế. Chuyển nó sang dải bằng ánh xạ ngược của ánh xạ Joukowski, $(z + \sqrt{z^2 - c^2})/2$, trong đó căn là nhánh gần với $z$ ở xa, với lát cắt nằm trên dải. Khi đó
$$ \Phi(z) = -\frac{\lambda}{2\pi\varepsilon_0}\ln\frac{z + \sqrt{z^2 - c^2}}{c} , \qquad |\mathbf{E}| = |\Phi'(z)| = \frac{\lambda}{2\pi\varepsilon_0\,|\sqrt{z^2 - c^2}|} . $$ {#eq:anf-strip}
Ở xa, $\sqrt{z^2 - c^2} \approx z$, và trường là trường của một điện tích dây. Gần mép, tại $z = c + d$ với $d$ nhỏ, $|z^2 - c^2| \approx 2cd$ và trường tăng như $d^{-1/2}$, như @eq:anf-wedge nói cho một mép. Các mặt đẳng thế là ảnh của các đường tròn quanh hình trụ, các elip có tiêu điểm tại các mép $\pm c$, và các đường sức là các hypebol có cùng các tiêu điểm (@fig:anf-strip).

::: figure fig:anf-strip {fig=f4-01-strip width=1}
Một dải tích điện rộng $2c$, @eq:anf-strip. (a) Các mặt đẳng thế (nét đứt) là các elip có tiêu điểm tại các mép, và các đường sức (mũi tên) là các hypebol có cùng tiêu điểm; chúng dồn lại ở các mép. (b) Độ lớn của trường bên ngoài mép, ở khoảng cách $d$ dọc theo đường thẳng của dải, theo $d$ trên các trục lôgarit, với $c = \qty{1.0}{cm}$ và $\lambda = \qty{1.0}{nC/m}$: trường chính xác (màu nhấn), định luật mép $\lambda/(2\pi\varepsilon_0\sqrt{2cd})$ (nét đứt), một đường thẳng có độ dốc $-\tfrac{1}{2}$, và trường $\lambda/(2\pi\varepsilon_0 (c + d))$ của một điện tích dây ở tâm (chấm chấm). Trường chính xác theo định luật mép khi $d \ll c$ và theo điện tích dây khi $d \gg c$.
:::

::: example ex:anf-strip-edge (Trường gần mép của một dải)
Một dải rộng \qty{2.0}{cm} mang $\lambda = \qty{1.0}{nC/m}$. Tìm trường ở \qty{1.0}{mm} bên ngoài mép, dọc theo đường thẳng của dải, và ở \qty{1.0}{mm} phía trên giữa dải, và so sánh chúng với định luật mép và với một điện tích dây.

*Ước lượng.* Một điện tích dây cho $\lambda/(2\pi\varepsilon_0 s) = \qty{17.98}{V}/s$, khoảng \qty{1800}{V/m} ở \qty{1}{cm}. Phía trên giữa dải, dải gần giống một điện tích dây nhìn từ \qty{1}{cm}, còn ở mép điện tích dồn lại, nên trường ở đó phải lớn hơn.

*Lời giải.* Gọi $K = \lambda/(2\pi\varepsilon_0) = \qty{17.975104}{V}$ và $c = \qty{0.010}{m}$. Bên ngoài mép, $z = c + d$ với $d = \qty{0.0010}{m}$, $z^2 - c^2 = 2cd + d^2 = \qty{2.1e-5}{m^2}$, và @eq:anf-strip cho $E = K/\sqrt{2{,}1 \times 10^{-5}}\,\unit{m^{-1}} = \qty{3922.49}{V/m}$. Phía trên giữa dải, $z = id$, $z^2 - c^2 = -(c^2 + d^2)$, và $E = K/\sqrt{c^2 + d^2} = K/\qty{0.0100499}{m} = \qty{1788.59}{V/m}$. Định luật mép cho $K/\sqrt{2cd} = \qty{4019.36}{V/m}$, cao hơn trường chính xác \qty{2.5}{\%}, và một điện tích dây ở tâm cho $K/(c + d) = \qty{1634.10}{V/m}$ tại điểm thứ nhất.

*Kiểm tra.* Ở cùng khoảng cách \qty{1.0}{mm} tới kim loại, trường bên ngoài mép gấp 2,193 lần trường phía trên giữa dải, và gấp 2,400 lần trường mà một điện tích dây cho ở đó. Tại $d = \qty{0.10}{mm}$, trường chính xác là \qty{12678.7}{V/m} và định luật mép cho \qty{12710.3}{V/m}, chỉ chênh nhau \qty{0.25}{\%}: định luật mép càng đúng khi ta càng tới gần.
:::

## Cáp đồng trục

Một cáp đồng trục có một lõi dẫn bán kính $a$ và một vỏ dẫn có bán kính trong $b$, với một chất cách điện có hằng số điện môi tỉ đối $\varepsilon_\mathrm{r}$ ở giữa. Với điện tích $\lambda$ trên một đơn vị chiều dài trên lõi, trường giữa chúng là trường của một điện tích dây trong chất cách điện, $\Phi = -(\lambda/2\pi\varepsilon_0\varepsilon_\mathrm{r})\ln z$. Hiệu điện thế là $V = (\lambda/2\pi\varepsilon_0\varepsilon_\mathrm{r})\ln(b/a)$, nên điện dung trên một đơn vị chiều dài là
$$ C' = \frac{\lambda}{V} = \frac{2\pi\varepsilon_0\varepsilon_\mathrm{r}}{\ln(b/a)} . $$ {#eq:anf-coax}
Ánh xạ $w = \ln z$ cho thấy cùng kết quả theo một cách khác (@fig:anf-coax). Nó đưa vành $a < |z| < b$ lên hình chữ nhật $\ln a < u < \ln b$, $-\pi < v \le \pi$, và hai vật dẫn lên hai cạnh dài của nó: một tụ phẳng với khe $\ln(b/a)$ và bề rộng $2\pi$, có điện dung $\varepsilon_0\varepsilon_\mathrm{r} \times 2\pi/\ln(b/a)$ trên một đơn vị chiều dài. Một ánh xạ bảo giác $g$ giữ nguyên điện dung. Thế của các vật dẫn không đổi, ánh xạ chia trường cho hệ số giãn $|g'|$, và nó nhân mỗi diện tích nhỏ với $|g'|^2$, nên năng lượng $\tfrac{1}{2}\varepsilon_0\varepsilon_\mathrm{r}|\mathbf{E}|^2$ nhân với diện tích của mỗi mảnh nhỏ không đổi.

Với một cáp mảnh có $a = \qty{0.45}{mm}$, $b = \qty{1.47}{mm}$ và $\varepsilon_\mathrm{r} = 2{,}25$, $\ln(b/a) = 1{,}18377$ và @eq:anf-coax cho $C' = \qty{105.741}{pF/m}$. Ở $V = \qty{100}{V}$, mỗi mét mang \qty{10.5741}{nC}. Trường $\lambda/(2\pi\varepsilon_0\varepsilon_\mathrm{r}s) = V/(s\ln(b/a))$ lớn nhất ở lõi, \qty{187.724}{kV/m}, và nhỏ nhất ở vỏ, \qty{57.4666}{kV/m}.

::: figure fig:anf-coax {fig=f4-01-coax width=0.8}
Cáp đồng trục và ảnh của nó qua $w = \ln z$, với $b = 3{,}27a$. (a) Tiết diện: lõi bán kính $a$ và vỏ bán kính $b$ (tô bóng), với các mặt đẳng thế (đường tròn nét đứt) và các đường sức (các tia) giữa chúng. (b) Ảnh: hình chữ nhật từ $\ln a$ tới $\ln b$ theo $u$ và từ $-\pi$ tới $\pi$ theo $v$, với các vật dẫn là hai cạnh dài của nó, các mặt đẳng thế là các đường thẳng giữa chúng và các đường sức đi ngang qua.
:::

::: check chk:anf-edges
1. Một vật dẫn lấp đầy miền bên ngoài một góc $180^\circ$. Trường phụ thuộc vào $s$ thế nào gần góc?
2. Theo định luật mép, trường ở \qty{0.1}{mm} tới mép của một tấm mỏng lớn hơn trường ở \qty{1}{mm} bao nhiêu lần?
3. Tìm điện dung trên một mét của một cáp đồng trục có $b/a = e$ và không khí giữa hai vật dẫn.
:::
