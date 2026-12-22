---
title: Điện thế của điện tích phân bố liên tục
source: content/E1-electricity-and-magnetism/04-potential/04-pot-continuous.md
source_hash: "9ddb4c76"
translator: agent
reviewed_by: ""
---

Hãy nhớ lại vòng tích điện của Chương 2. Mỗi phần nhỏ của vòng cho một mũi tên điện trường, và phần lớn công việc là tìm những thành phần triệt tiêu nhau. Điện thế của một phần nhỏ thì là một con số, không phải một mũi tên. Vì vậy các tổng cho thanh, vòng và đĩa ngắn hơn: không có gì triệt tiêu theo hướng, và cuối cùng điện trường suy ra từ hệ số góc của $V$.

## Tích phân

Chia vật thành các phần nhỏ $\mathrm{d}q$, như trong @def:efl-charge-density. Mỗi phần tác dụng như một điện tích điểm, với điện thế $k\,\mathrm{d}q/r$ ở khoảng cách $r$. Theo @eq:pot-superposition các con số này cộng lại, và tổng trên các phần trở thành một tích phân:
$$ V = k\int \frac{\mathrm{d}q}{r} . $$ {#eq:pot-continuous}
Ở đây $r$ là khoảng cách từ phần đó tới điểm P, và $V = 0$ ở rất xa. Hãy so sánh với @eq:efl-continuous: ở đó biểu thức dưới dấu tích phân là một vectơ đổi hướng từ phần này sang phần khác. Ở đây nó là một con số có dấu.

## Một vòng

::: derivation der:pot-ring (Điện thế trên trục của một vòng)
Một [vòng]{.idx key="điện thế!của một vòng"} mảnh bán kính $R$ mang điện tích $Q$. Lấy điểm P trên trục của vòng, cách tâm một khoảng $z$, như trên @fig:efl-ring-axis. Mọi phần $\mathrm{d}q$ của vòng cách P cùng một khoảng $r = \sqrt{z^2 + R^2}$, nên $r$ được đưa ra ngoài tích phân:
$$ V = \frac{k}{\sqrt{z^2 + R^2}}\int \mathrm{d}q = \frac{kQ}{\sqrt{z^2 + R^2}} . $$ {#eq:pot-ring}
:::

::: lean der:pot-ring
Lean kiểm tra phép suy ra này với $R \ne 0$, với điện tích $Q/(2\pi)$ trên một đơn vị góc. Với tích phân của Mathlib trên vòng, nó chỉ ra @eq:pot-ring. Lean cũng kiểm tra @der:pot-disc với $z > 0$: tích phân của $2\pi k\sigma s/\sqrt{z^2 + s^2}$ từ $0$ tới $R$ bằng $2\pi k\sigma(\sqrt{z^2 + R^2} - z)$. Với $2\pi k = 1/(2\varepsilon_0)$, mà Lean kiểm tra trong @der:efl-disc, đây là @eq:pot-disc.
:::

Tại tâm $V = kQ/R$, và ở xa $V \approx kQ/z$, điện thế của một điện tích điểm. Độ dốc cho điện trường dọc theo trục:
$$ E_z = -\frac{\mathrm{d}V}{\mathrm{d}z} = \frac{kQz}{(z^2 + R^2)^{3/2}} , $$
đó là @eq:efl-ring, ở đây tìm được chỉ trong một dòng. Đạo hàm dọc theo trục chỉ cho $E_z$. Trên trục, các thành phần khác của điện trường bằng không do đối xứng. Nhưng để tìm chúng ở ngoài trục, ta cần biết cả $V$ ở ngoài trục.

::: example ex:pot-ring (Điện thế của một vòng)
Lấy vòng của @ex:efl-ring: $R = \qty{5.0}{cm}$ và $Q = \qty{10}{nC}$. Tìm điện thế tại tâm của vòng và trên trục của nó, cách tâm $\qty{10}{cm}$. Một proton nằm yên tại tâm. Một cú đẩy nhỏ dọc theo trục đẩy nó đi xa. Khi ở xa vòng, nó chuyển động nhanh đến mức nào?

Tại tâm, theo @eq:pot-ring với $z = 0$,
$$ V = \frac{kQ}{R} = \frac{\qty{8.99e9}{N m^2/C^2} \times \qty{1.0e-8}{C}}{\qty{0.050}{m}} = \qty{1.80e3}{V} . $$
Tại $z = \qty{0.10}{m}$, khoảng cách tới mỗi phần là $\sqrt{0{,}10^2 + 0{,}050^2}\ \mathrm{m} = \qty{0.112}{m}$, và điện thế trên trục là $V_z = \qty{804}{V}$. Một điện tích điểm $\qty{10}{nC}$ sẽ cho $\qty{899}{V}$ ở đó. Độ dốc của $V$ tại điểm này cho $E_z = \qty{6.4e3}{V/m}$, như trong @ex:efl-ring.

Proton đi từ $\qty{1.80}{kV}$ xuống $V = 0$. Theo @eq:pot-energy-conservation nó nhận được $\qty{1.80}{keV}$, tức $\qty{2.88e-16}{J}$, nên
$$ v = \sqrt{\frac{2K}{m_\mathrm{p}}} = \sqrt{\frac{2 \times \qty{2.88e-16}{J}}{\const[4]{m_p}}} = \qty{5.9e5}{m/s} . $$
Tại tâm điện trường bằng không, và proton nằm yên ở đó. Nhưng dọc theo trục, tâm là đỉnh của một ngọn đồi của $V$, nên trạng thái nằm yên đó không bền.
:::

@fig:pot-ring-disc (a) vẽ $V$ dọc theo trục, và (b) vẽ điện trường suy ra từ hệ số góc của nó. @fig:pot-ring-map vẽ các đường đẳng thế của vòng trong một mặt phẳng chứa trục. Tâm là một điểm yên ngựa, như trong @ex:pot-saddle: dọc theo trục, $V$ có giá trị lớn nhất tại đó, còn trong mặt phẳng của vòng thì có giá trị nhỏ nhất. Vì thế đường đẳng thế đi qua tâm tự cắt chính nó.

::: figure fig:pot-ring-disc {fig=e1-04-ring-disc width=1 interactive=ring-disc-potential}
(a) Điện thế trên trục của vòng trong @ex:pot-ring ($R = \qty{5.0}{cm}$) và của đĩa trong @ex:pot-disc ($R = \qty{10}{cm}$), cả hai với $Q = \qty{10}{nC}$. Cả hai bắt đầu từ $\qty{1.80}{kV}$ tại tâm và tiến tới $kQ/z$ (nét đứt) ở xa. Các chấm đánh dấu $z = \qty{10}{cm}$. (b) Điện trường $E_z = -\mathrm{d}V/\mathrm{d}z$, tính từ hệ số góc của các đường cong trong (a). Nó khớp với @eq:efl-ring và @eq:efl-disc.
:::

::: figure fig:pot-ring-map {fig=e1-04-ring-map width=1}
Các đường đẳng thế (nét đứt) và các đường sức (nét liền) trong một mặt phẳng chứa trục, tính từ @eq:pot-continuous. (a) Một vòng, cắt mặt phẳng tại hai điểm. Đường đẳng thế đậm hơn, $V = kQ/R$, đi qua tâm và tự cắt chính nó tại đó. (b) Một đĩa tích điện đều. Các đường đẳng thế cắt qua đĩa: đĩa không phải là một mặt đẳng thế, với $V = \sigma R/2\varepsilon_0$ tại tâm và bằng $2/\pi$ giá trị này tại mép.
:::

## Một đĩa

::: derivation der:pot-disc (Điện thế trên trục của một đĩa)
Một [đĩa]{.idx key="điện thế!của một đĩa"} mỏng bán kính $R$ mang điện tích $\sigma$ trên một đơn vị diện tích. Chia đĩa thành các vòng, như trên @fig:efl-disc-rings. Vòng bán kính $s$ và bề rộng $\mathrm{d}s$ mang $\mathrm{d}q = 2\pi\sigma s\,\mathrm{d}s$, và theo @eq:pot-ring nó cho $\mathrm{d}V = k\,\mathrm{d}q/\sqrt{z^2 + s^2}$ tại P. Khi đó
$$ V = \int_0^R \frac{2\pi k\sigma s\,\mathrm{d}s}{\sqrt{z^2 + s^2}} = 2\pi k\sigma\left[\sqrt{z^2 + s^2}\right]_0^R . $$
Với $2\pi k = 1/(2\varepsilon_0)$ và $z \ge 0$,
$$ V = \frac{\sigma}{2\varepsilon_0}\left(\sqrt{z^2 + R^2} - z\right) . $$ {#eq:pot-disc}
:::

Kiểm tra các giới hạn. Ở xa, $\sqrt{z^2 + R^2} \approx z + R^2/(2z)$, nên $V \approx \sigma R^2/(4\varepsilon_0 z) = kQ/z$ với $Q = \sigma\pi R^2$. Tại tâm $V = \sigma R/(2\varepsilon_0)$, và ở gần tâm $V \approx \sigma R/(2\varepsilon_0) - \sigma z/(2\varepsilon_0)$. Điện thế giảm theo một đường thẳng, nên điện trường ở đó là điện trường đều $\sigma/2\varepsilon_0$ của một mặt phẳng, @eq:efl-plane. Độ dốc tại mọi $z$ cho @eq:efl-disc (@exr:pot-disc-limits).

::: example ex:pot-disc (Điện thế của một đĩa)
Lấy đĩa của @ex:efl-disc: $R = \qty{10}{cm}$ và $Q = \qty{10}{nC}$, nên $\sigma = \qty{3.183e-7}{C/m^2}$ và $\sigma/2\varepsilon_0 = 2\pi k\sigma = 2kQ/R^2 = \qty{1.798e4}{V/m}$. Tìm điện thế tại tâm của đĩa, tại $z = \qty{10}{cm}$ và tại $z = \qty{1.0}{m}$ trên trục của nó.

Theo @eq:pot-disc, tại tâm
$$ V = \frac{\sigma R}{2\varepsilon_0} = \qty{1.798e4}{V/m} \times \qty{0.10}{m} = \qty{1.80e3}{V} . $$
Tại $z = \qty{0.10}{m}$, biểu thức trong ngoặc bằng $(\sqrt{0{,}020} - 0{,}10)\ \mathrm{m} = \qty{0.04142}{m}$, và $V_z = \qty{745}{V}$. Một điện tích điểm sẽ cho $\qty{899}{V}$. Tại $z = \qty{1.0}{m}$, biểu thức trong ngoặc bằng $\qty{0.004988}{m}$, và $V_z = \qty{89.7}{V}$, chênh không quá 0,3 % so với điện tích điểm, $\qty{89.9}{V}$.

Đĩa có bán kính gấp đôi vòng của @ex:pot-ring và cùng điện tích, vậy mà tâm của chúng có cùng điện thế, $\qty{1.80}{kV}$. Trên đĩa, giá trị trung bình của $1/s$ theo điện tích là $2/R$, nên tâm của đĩa có $V = 2kQ/R$.
:::

## Quả cầu

Với một quả cầu, ta đã biết điện trường từ Chương 3, nên ta lấy tích phân của điện trường thay vì của điện tích, theo @eq:pot-difference và với $V = 0$ ở rất xa. Một [vỏ cầu mỏng]{.idx key="điện thế!của một vỏ cầu"} bán kính $R$ mang điện tích $Q$ có điện trường $kQ/r^2$ bên ngoài và không có điện trường bên trong (@der:gau-shell). Bên ngoài, tích phân từ rất xa giống như của một điện tích điểm, $V = kQ/r$. Bên trong $\mathbf{E} = \mathbf{0}$, nên $V$ giữ nguyên giá trị của nó tại mặt vỏ:
$$ V = \frac{kQ}{R} \quad (r \le R) , \qquad V = \frac{kQ}{r} \quad (r \ge R) . $$ {#eq:pot-shell}
Bên trong vỏ điện trường bằng không, nhưng điện thế thì không. Một điện tích ở bên trong không chịu lực nào, nhưng phải tốn công mới đưa được nó vào. Toàn bộ công đó đã được thực hiện trên đường tới mặt vỏ.

Một [quả cầu]{.idx key="điện thế!của một quả cầu tích điện"} bán kính $R$ mang điện tích $Q$ phân bố đều trong thể tích có điện trường $E = kQr/R^3$ bên trong, @eq:gau-ball-inside. Bắt đầu từ mặt quả cầu, nơi $V = kQ/R$, rồi đi vào trong:
$$ V(r) = \frac{kQ}{R} - \int_R^r \frac{kQr'}{R^3}\,\mathrm{d}r' = \frac{kQ}{R} + \frac{kQ(R^2 - r^2)}{2R^3} = \frac{kQ\,(3R^2 - r^2)}{2R^3} \quad (r \le R) . $$ {#eq:pot-ball}
Điện thế lớn nhất tại tâm, $3kQ/(2R)$, gấp rưỡi giá trị của nó tại mặt quả cầu.

::: example ex:pot-ball (Điện thế của một quả cầu tích điện)
Lấy quả cầu nhựa của @ex:gau-ball: $R = \qty{0.050}{m}$, với $Q = \qty{20}{nC}$ phân bố trong thể tích. Tìm điện thế tại mặt quả cầu, tại tâm, và cách tâm $\qty{0.10}{m}$.

Tại mặt quả cầu,
$$ V = \frac{kQ}{R} = \frac{\qty{8.99e9}{N m^2/C^2} \times \qty{2.0e-8}{C}}{\qty{0.050}{m}} = \qty{3.60e3}{V} . $$
Theo @eq:pot-ball, tâm có điện thế $3kQ/(2R) = \qty{5.39e3}{V}$, gấp $1{,}5$ lần giá trị này. Tại $\qty{0.10}{m}$, gấp đôi bán kính, $V = kQ/r = \qty{1.80e3}{V}$. Nếu cùng điện tích đó nằm trên một vỏ cầu mỏng cùng bán kính, điện thế bên trong sẽ bằng $\qty{3.60e3}{V}$ ở mọi chỗ, @fig:pot-sphere-potential.
:::

::: figure fig:pot-sphere-potential {fig=e1-04-sphere-potential width=1 interactive=charged-sphere}
Một vỏ cầu (nét đứt) và một quả cầu đặc (nét liền) bán kính $R = \qty{5.0}{cm}$, mỗi vật mang $\qty{20}{nC}$, như trong @ex:pot-ball. (a) Điện thế bằng phẳng bên trong vỏ và có dạng vòm bên trong quả cầu, $\qty{5.39}{kV}$ tại tâm. Bên ngoài, cả hai đều bằng $kQ/r$. (b) Điện trường. Nó nhảy bậc tại mặt vỏ, nơi có điện tích. Trong quả cầu, nó tăng theo một đường thẳng tới $\qty{71.9}{kV/m}$ tại mặt. Trong cả hai trường hợp, $E$ bằng trừ độ dốc của $V$.
:::

## Một đường thẳng và một thanh

Một [đường thẳng dài]{.idx key="điện thế!của một đường thẳng tích điện"} mang điện tích $\lambda$ trên một đơn vị chiều dài có điện trường $E = 2k\lambda/r$, @eq:gau-line. Giữa hai khoảng cách $a$ và $b$ tính từ đường thẳng, @eq:pot-difference cho
$$ V_a - V_b = \int_a^b \frac{2k\lambda}{r}\,\mathrm{d}r = 2k\lambda\ln\frac{b}{a} = \frac{\lambda}{2\pi\varepsilon_0}\ln\frac{b}{a} . $$ {#eq:pot-line}
Ở đây ta không thể chọn $V = 0$ ở rất xa. Khi $b$ tăng, $\ln b$ tăng không giới hạn, vì một đường thẳng dài vô hạn mang điện tích không giới hạn. Vì vậy với một đường thẳng, ta chọn gốc ở một khoảng cách nào đó, chẳng hạn tại ống ngoài của một sợi cáp.

::: example ex:pot-coax (Điện áp của một cáp đồng trục)
Lấy cáp đồng trục của @ex:gau-coax: một lõi dây bán kính $a = \qty{1.0}{mm}$ bên trong một ống bán kính $b = \qty{3.5}{mm}$, với $\lambda = \qty{5.0}{nC/m}$ trên lõi dây và $-\lambda$ trên ống. Tìm hiệu điện thế giữa lõi dây và ống.

Giữa chúng là điện trường của lõi dây, nên theo @eq:pot-line
$$ V_a - V_b = 2 \times \qty{8.99e9}{N m^2/C^2} \times \qty{5.0e-9}{C/m} \times \ln 3.5 = \qty{113}{V} . $$
Lõi dây cao hơn ống $\qty{113}{V}$. Điện tích trên một đơn vị chiều dài tăng tỉ lệ với điện áp, một hệ thức mà Chương 5 gọi là điện dung của sợi cáp. @fig:pot-coax cho thấy các mặt đẳng thế và điện thế.
:::

::: figure fig:pot-coax {fig=e1-04-coax width=1}
Cáp đồng trục của @ex:pot-coax, với $a = \qty{1.0}{mm}$, $b = \qty{3.5}{mm}$ và ống ở $V = 0$. (a) Nhìn từ đầu cáp. Các mặt đẳng thế (nét đứt) cách nhau \qty{20}{V} và nằm sít nhau hơn ở gần lõi dây, nơi điện trường mạnh nhất. (b) Điện thế bằng \qty{113}{V} trong lõi dây, giảm theo $\ln(b/r)$ giữa lõi dây và ống, và bằng không bên ngoài ống. Một lõi dây không có ống (nét đứt) có cùng đường cong tới $r = b$, nhưng điện thế của nó tiếp tục giảm không giới hạn.
:::

Một [thanh]{.idx key="điện thế!của một thanh"} có chiều dài hữu hạn $L$, mang điện tích $\lambda$ trên một đơn vị chiều dài, có điện thế cho bởi một công thức đóng (@exr:pot-rod-ellipse). Tại một điểm cách hai đầu thanh các khoảng $r_1$ và $r_2$,
$$ V = k\lambda\ln\frac{r_1 + r_2 + L}{r_1 + r_2 - L} . $$ {#eq:pot-rod}
Điện thế chỉ phụ thuộc vào tổng $r_1 + r_2$. Các điểm có cùng một giá trị của $r_1 + r_2$ tạo thành một elip có hai tiêu điểm ở hai đầu thanh. Vì vậy, trong một mặt phẳng chứa thanh, các đường đẳng thế của thanh là các elip, @fig:pot-rod-map, còn các đường sức là các hypebol có cùng tiêu điểm. Gần thanh, các elip dài và hẹp, giống các hình trụ quanh một đường thẳng. Ở xa, chúng trở thành các đường tròn, như quanh một điện tích điểm.

::: figure fig:pot-rod-map {fig=e1-04-rod-map width=1}
Thanh của @ex:efl-rod, dài $\qty{20}{cm}$ và mang $\qty{10}{nC}$. Các đường đẳng thế (nét đứt) theo @eq:pot-rod là các elip có tiêu điểm ở hai đầu thanh, ở đây từ 0,4 tới 2,5 kV. Các đường sức (nét liền) là các hypebol có cùng tiêu điểm. Tại điểm P, cách trung điểm của thanh $\qty{5.0}{cm}$, $V = \qty{1.30}{kV}$, và độ dốc của $V$ tại đó cho điện trường $\qty{1.6e4}{V/m}$ của @ex:efl-rod.
:::

::: check chk:pot-continuous
1. Một thanh mảnh uốn thành nửa đường tròn bán kính $R$ mang điện tích $Q$. Tìm điện thế tại tâm của đường tròn. Vì sao việc này dễ hơn việc tìm điện trường tại đó?
2. Điện trường tại tâm của một vòng tích điện bằng không. Điện thế ở đó có bằng không không?
3. Một dây dài mang $\lambda = \qty{2.0}{nC/m}$. Tìm hiệu điện thế giữa hai điểm cách dây $\qty{1.0}{cm}$ và $\qty{4.0}{cm}$.
:::
