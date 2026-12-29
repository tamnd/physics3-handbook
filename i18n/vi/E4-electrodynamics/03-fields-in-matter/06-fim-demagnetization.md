---
title: Vật bị từ hoá
source: content/E4-electrodynamics/03-fields-in-matter/06-fim-demagnetization.md
source_hash: "0de80cd5"
translator: agent
reviewed_by: ""
---

Bên trong một nam châm không có dòng điện nào quanh nó, $\mathbf{H}$ ngược chiều $\mathbf{M}$, và hình dạng của nam châm quyết định nó mạnh đến đâu. Mục này tìm từ trường của một quả cầu bị từ hoá đều, rồi của một elipxoit có tỉ lệ bất kì, khi đó một con số chứa toàn bộ ảnh hưởng của hình dạng. Với con số ấy, mục này tìm điểm làm việc của một nam châm trên chu trình của nó, và giải thích vì sao một vỏ sắt ngăn được từ trường đi vào.

## Quả cầu bị từ hoá

Một quả cầu bán kính $a$ có $\mathbf{M}$ đều dọc theo $z$ thì không có điện tích từ trong khối, và có $\sigma_\mathrm{m} = M\cos\theta$ trên mặt. Đó là điện tích liên kết của quả cầu bị phân cực ở @der:fim-polarized-sphere khi thay $P$ bằng $M$, nên $\mathbf{H}$ của nó là $\varepsilon_0\mathbf{E}$ của quả cầu ấy:
$$ \mathbf{H}_\text{in} = -\frac{\mathbf{M}}{3} , \qquad \mathbf{B}_\text{in} = \mu_0(\mathbf{H}_\text{in} + \mathbf{M}) = \frac23\,\mu_0\mathbf{M} . $$ {#eq:fim-magnetized-sphere}
Bên ngoài, $\mathbf{B} = \mu_0\mathbf{H}$ là từ trường của một lưỡng cực có mômen $\mathbf{m} = \tfrac43\pi a^3\mathbf{M}$ (@eq:mpl-magnetic-field), cho tới tận mặt cầu.

Dòng điện liên kết cho cùng kết quả theo một con đường khác. Trên mặt cầu, $\mathbf{K}_\mathrm{b} = \mathbf{M}\times\hat{\mathbf{n}} = M\sin\theta\,\hat{\boldsymbol{\phi}}$, đó là dòng điện của một vỏ cầu tích điện quay quanh $z$. Từ trường của nó đều ở bên trong và là trường lưỡng cực ở bên ngoài, và Chương 4 tìm nó từ thế vectơ. Bên trong quả cầu, $\mathbf{B}$ hướng dọc theo $\mathbf{M}$ còn $\mathbf{H}$ ngược chiều với nó (@fig:fim-magnetized-sphere). Ở hai cực, $B_\perp$ liên tục: ngay bên ngoài cực bắc, trường lưỡng cực bằng $2\mu_0m/4\pi a^3 = \tfrac23\mu_0M$, đúng bằng từ trường bên trong. Ở xích đạo, từ trường bên ngoài bằng $-\tfrac13\mu_0M$, lớn bằng một nửa và hướng xuống.

::: figure fig:fim-magnetized-sphere {fig=e4-03-magnetized-sphere width=1}
Một quả cầu có độ từ hoá đều $\mathbf{M}$ hướng lên. (a) Các đường sức của $\mathbf{B}$: trường lưỡng cực ở bên ngoài, và từ trường đều $\tfrac23\mu_0\mathbf{M}$ ở bên trong, hướng lên, nên mỗi đường tự khép kín. Dòng điện liên kết $M\sin\theta$ chạy vòng quanh quả cầu. (b) Các đường của $\mathbf{H}$: cũng là các đường ấy ở bên ngoài, và một trường đều $-\mathbf{M}/3$ ở bên trong, hướng xuống, từ điện tích từ $+M\cos\theta$ trên nửa trên tới điện tích $-M\cos\theta$ trên nửa dưới.
:::

::: example ex:fim-ndfeb-sphere (Quả cầu NdFeB có $B_\mathrm{r} = 1{,}3$ T)
Một quả cầu neodymi, sắt và bo đường kính \qty{10}{mm} bị từ hoá dọc theo $z$, với $B_\mathrm{r} = \qty{1.3}{T}$ và $\mu_\text{rec} = 1{,}05$ (@eq:fim-recoil). Tìm $H$, $B$ và $\mu_0M$ bên trong, từ trường ngay bên ngoài cực và xích đạo, và mômen.

*Ước lượng.* Nếu vật liệu giữ $\mu_0M = B_\mathrm{r}$, @eq:fim-magnetized-sphere sẽ cho $B = \tfrac23 \times \qty{1.3}{T} = \qty{0.87}{T}$ và $H = -B_\mathrm{r}/3\mu_0 = \qty{-3.4e5}{A/m}$. Từ trường ngược làm các mômen quay đi một chút, nên $B$ phải nhỏ hơn một chút.

*Lời giải.* Trong quả cầu, $\mathbf{H} = -\mathbf{M}/3$, nên $\mathbf{M} = -3\mathbf{H}$ và $B = \mu_0(H + M) = -2\mu_0H$. Vật liệu đặt ra $B = B_\mathrm{r} + \mu_0\mu_\text{rec}H$. Kết hợp hai điều này ta được
$$ H = -\frac{B_\mathrm{r}}{\mu_0(2 + \mu_\text{rec})} = \qty{-3.39e5}{A/m} , \qquad B = \qty{0.852}{T} , \qquad \mu_0M = \qty{1.28}{T} . $$
Ngay bên ngoài cực bắc, từ trường bằng \qty{0.852}{T}, hướng lên. Ngay bên ngoài xích đạo, nó bằng $-\tfrac13\mu_0M = \qty{-0.426}{T}$. Mômen bằng $\tfrac43\pi a^3M = \qty{0.533}{A.m^2}$ với $a = \qty{5}{mm}$.

*Kiểm tra.* Từ trường ngược $\qty{3.39e5}{A/m}$ bằng khoảng một phần ba $H_\mathrm{cJ}$, nên quả cầu giữ được độ từ hoá. Mômen gấp đôi mômen của nam châm đĩa \qty{10}{mm} nhân \qty{3}{mm} ở Chương 2, \qty{0.244}{A.m^2} (@ex:mpl-disc-moment), với thể tích gấp 2,2 lần.
:::

## Elipxoit và hệ số của nó

Một elipxoit bị từ hoá đều có $\mathbf{H}$ đều bên trong, như quả cầu. Dọc theo mỗi trục của nó, từ trường bên trong tỉ lệ với $\mathbf{M}$.

::: definition def:fim-demagnetizing-factor (Hệ số khử từ)
Với một elipxoit bị từ hoá đều dọc theo một trong các trục của nó, trường bên trong là
$$ \mathbf{H}_\text{in} = -N_\mathrm{d}\,\mathbf{M} , $$ {#eq:fim-demagnetizing}
và số $N_\mathrm{d}$ là **hệ số khử từ** của trục đó. Nó chỉ phụ thuộc vào tỉ lệ của elipxoit, và các hệ số của ba trục cộng lại bằng 1.
:::

Một quả cầu có $N_\mathrm{d} = \tfrac13$ dọc theo mỗi trục. Một cây kim dài bị từ hoá dọc theo chiều dài có $N_\mathrm{d} \to 0$: các điện tích từ của nó nằm trên hai đầu nhỏ cách xa nhau, và chúng hầu như không tạo ra từ trường ở giữa kim. Một đĩa phẳng mỏng bị từ hoá vuông góc với hai mặt có $N_\mathrm{d} \to 1$, giống tấm bị phân cực của @sec:fim-polarization với $H = -M$ bên trong. Với một phỏng cầu có trục đối xứng $c$ và hai trục còn lại $a$, hệ số dọc theo $c$ có dạng tường minh [@osborn1945]. Với một phỏng cầu thuôn có $r = c/a > 1$,
$$ N_\mathrm{d} = \frac{1}{r^2 - 1}\left[\frac{r}{\sqrt{r^2 - 1}}\,\ln\!\left(r + \sqrt{r^2 - 1}\right) - 1\right] , $$ {#eq:fim-prolate}
và với một phỏng cầu dẹt có $r < 1$,
$$ N_\mathrm{d} = \frac{1}{1 - r^2}\left[1 - \frac{r}{\sqrt{1 - r^2}}\,\arccos r\right] . $$ {#eq:fim-oblate}
Một phỏng cầu dài gấp đôi bề rộng có $N_\mathrm{d} = 0{,}174$, một phỏng cầu dài gấp mười lần có $0{,}0203$, và một phỏng cầu dẹt có $c/a = 0{,}3$ có $0{,}661$ (@fig:fim-demag-factor).

::: figure fig:fim-demag-factor {fig=e4-03-demag-factor width=1}
Hệ số khử từ $N_\mathrm{d}$ của một phỏng cầu dọc theo trục đối xứng của nó, theo tỉ lệ $c/a$ trên thang logarit từ 0,01 đến 100, tính từ @eq:fim-prolate và @eq:fim-oblate. Một đĩa phẳng ($c/a \to 0$) có $N_\mathrm{d} \to 1$, quả cầu có $\tfrac13$, và một cây kim ($c/a \to \infty$) có $N_\mathrm{d} \to 0$. Các đường viền nhỏ của các hình được vẽ phía trên đường cong tại $c/a = 0{,}1$, 1 và 10.
:::

Cùng hệ số ấy cũng đúng với một elipxoit bị phân cực, với $\varepsilon_0\mathbf{E}_\text{in} = -N_\mathrm{d}\mathbf{P}$. Khi đó, trong một điện trường đều $\mathbf{E}_0$, một elipxoit điện môi tuyến tính có
$$ \mathbf{E}_\text{in} = \frac{\mathbf{E}_0}{1 + N_\mathrm{d}(\varepsilon_\mathrm{r} - 1)} . $$ {#eq:fim-ellipsoid-field}
Với $N_\mathrm{d} = \tfrac13$, đây là $3E_0/(\varepsilon_\mathrm{r} + 2)$ của quả cầu (@eq:fim-dielectric-sphere). Với $N_\mathrm{d} = 1$, đây là tấm vuông góc với điện trường, $E_0/\varepsilon_\mathrm{r}$, và với $N_\mathrm{d} = 0$, đây là tấm dọc theo điện trường, $E_0$. Các vật của @sec:fim-linear đều nằm trên cùng một đường cong này.

Với sắt non trong một từ trường đều $\mathbf{H}_0$, cũng các bước ấy cho $\mathbf{M} = \chi_m\mathbf{H}_0/(1 + N_\mathrm{d}\chi_m)$. Một quả cầu sắt có $\chi_m = 1000$ nhận $M = 2{,}99H_0$, và với $\chi_m$ lớn đến đâu nó cũng không thể nhận nhiều hơn $3H_0$. Từ trường bên trong nó nhiều nhất là $3B_0$. Một phỏng cầu bằng cùng loại sắt, dài gấp mười lần bề rộng, nhận $M = 47{,}0H_0$ dọc theo chiều dài. Với một vật bằng sắt, chính hình dạng, chứ không phải vật liệu, quyết định nó bị từ hoá mạnh đến đâu. Đó là lí do một lõi cần mang từ thông lớn phải dài hoặc khép kín thành vòng, và vì sao kim la bàn là một cây kim.

## Một thanh và một đĩa

Hình trụ không phải là elipxoit, và $\mathbf{H}$ của nó không đều. Trên trục, ở tâm, các điện tích từ $\pm M$ trên hai mặt đáy tạo ra trường của hai đĩa tích điện. Với một hình trụ bán kính $a$ và chiều dài $h$ bị từ hoá dọc theo trục, trường đó là
$$ H_\text{c} = -N_\mathrm{c}M , \qquad N_\mathrm{c} = 1 - \frac{h/2}{\sqrt{(h/2)^2 + a^2}} . $$ {#eq:fim-cylinder-centre}
$N_\mathrm{c}$ này chỉ là hệ số ở tâm. Về phía hai mặt đáy, từ trường ngược tăng lên. Nam châm đĩa đường kính \qty{10}{mm}, dày \qty{3}{mm} có $N_\mathrm{c} = 0{,}713$, gần với giá trị $0{,}661$ của một phỏng cầu dẹt có cùng tỉ lệ. Một thanh đường kính \qty{3}{mm}, dài \qty{30}{mm} có $N_\mathrm{c} = 0{,}0050$.

## Điểm làm việc của một nam châm

Trong một nam châm không có dòng điện nào quanh nó, @eq:fim-demagnetizing cho $\mathbf{M} = -\mathbf{H}/N_\mathrm{d}$, và khi đó $B = \mu_0(H + M)$ bằng
$$ B = -\mu_0\,\frac{1 - N_\mathrm{d}}{N_\mathrm{d}}\,H . $$ {#eq:fim-load-line}
Đây là một đường thẳng qua gốc toạ độ trong góc phần tư thứ hai, gọi là đường tải của nam châm. Độ dốc của nó do hình dạng quyết định. Nam châm làm việc ở giao điểm của đường tải với đường của vật liệu, @eq:fim-recoil (@fig:fim-working-point). Một thanh dài có đường tải dốc và làm việc gần $B_\mathrm{r}$. Một đĩa mỏng có đường tải thoải và làm việc ở rất thấp, với từ trường ngược lớn.

::: figure fig:fim-working-point {fig=e4-03-working-point width=1}
Ba nam châm làm từ cùng một vật liệu, với $B_\mathrm{r} = \qty{1.3}{T}$ và $\mu_\text{rec} = 1{,}05$, và các điểm làm việc của chúng trên đường $B$ trong góc phần tư thứ hai. Các đường tải của @eq:fim-load-line đi qua gốc toạ độ. Với thanh và đĩa, chúng dùng $N_\mathrm{c}$, hệ số tại tâm theo @eq:fim-cylinder-centre. Chúng ứng với một thanh đường kính \qty{3}{mm}, dài \qty{30}{mm} ($N_\mathrm{c} = 0{,}0050$, $B = \qty{1.29}{T}$), một quả cầu ($N_\mathrm{d} = \tfrac13$, $B = \qty{0.852}{T}$) và một đĩa đường kính \qty{10}{mm}, dày \qty{3}{mm} ($N_\mathrm{c} = 0{,}713$, $B = \qty{0.361}{T}$). Chu trình $\mu_0M$ và chỗ gập của nó gần $H_\mathrm{cJ}$ được vẽ mờ để so sánh.
:::

::: example ex:fim-disc-working-point (Điểm làm việc của một nam châm đĩa \qty{10}{mm} nhân \qty{3}{mm})
Một đĩa neodymi, sắt và bo đường kính \qty{10}{mm}, dày \qty{3}{mm} bị từ hoá vuông góc với hai mặt, với $B_\mathrm{r} = \qty{1.3}{T}$ và $\mu_\text{rec} = 1{,}05$. Tìm $H$, $B$ và $\mu_0M$ ở tâm đĩa, và từ trường ngay bên ngoài tâm một mặt.

*Ước lượng.* Đĩa mỏng hơn bề rộng của nó, nên $N_\mathrm{c}$ gần $\tfrac23$. Khi đó từ trường ngược bằng khoảng $\tfrac23$ của $M$, cỡ \qty{7e5}{A/m}, và $B$ bằng khoảng một phần ba $B_\mathrm{r}$.

*Lời giải.* Với $h/2 = \qty{1.5}{mm}$ và $a = \qty{5}{mm}$, @eq:fim-cylinder-centre cho $N_\mathrm{c} = 1 - 1{,}5/5{,}220 = 0{,}713$. Độ dốc của đường tải là $-\mu_0(1 - N_\mathrm{c})/N_\mathrm{c} = -0{,}403\,\mu_0$. Với @eq:fim-recoil,
$$ H = -\frac{B_\mathrm{r}}{\mu_0(0.403 + \mu_\text{rec})} = \qty{-7.12e5}{A/m} , \qquad B = \qty{0.361}{T} , \qquad \mu_0M = \qty{1.26}{T} . $$
Trên trục, tại một mặt, các điện tích của mặt gần cho $\tfrac12M$, và các điện tích của mặt xa, ở khoảng cách $h$, lấy đi một phần của giá trị đó. Từ trường ngay bên ngoài là
$$ B_\text{face} = \frac{\mu_0M}{2}\,\frac{h}{\sqrt{h^2 + a^2}} = \qty{0.323}{T} . $$

*Kiểm tra.* $B_\perp$ liên tục tại mặt, nên \qty{0.323}{T} cũng là từ trường ngay bên trong mặt, nhỏ hơn \qty{0.361}{T} ở tâm. Từ trường ngược tăng dần về phía hai mặt, đúng như phải thế. Từ trường ngược $\qty{7.1e5}{A/m}$ còn nằm trong giới hạn $H_\mathrm{cJ}$ của vật liệu, nhưng không cách xa bao nhiêu. Hơ nóng đĩa trong nước sôi thì $H_\mathrm{cJ}$ giảm xuống gần giá trị đó, và một nam châm mỏng thuộc loại kém sẽ mất một phần độ từ hoá.
:::

Nam châm không làm việc ở cảm ứng từ dư của nó, trừ khi đường tải của nó thẳng đứng, tức là trừ khi $N_\mathrm{d}$ của nó bằng không. Một nam châm nằm trong một vòng khép kín bằng sắt non gần đạt được điều đó. Cắt một khe trên vòng, và khe tác dụng như một nam châm ngắn hơn, với đường tải do chiều dài của nam châm và của khe quyết định (@exr:fim-magnet-gap).

## Màn chắn bằng sắt

Một vỏ kín bằng sắt non đặt trong một từ trường đều ngăn phần lớn từ trường đi vào khoảng không gian bên trong nó. Các đường sức của $\mathbf{B}$ gặp vỏ thì gãy vào trong sắt, theo @eq:fim-magnetic-refraction, và chạy vòng bên trong thành vỏ tới phía bên kia, nơi chúng đi ra (@fig:fim-shield). Với một vỏ cầu bán kính trong $a$, bán kính ngoài $b$ và độ từ thẩm $\mu_r$, bài toán thế với ba miền cho từ trường bên trong là một từ trường đều $B_0/S$, với
$$ \frac{1}{S} = \frac{9\mu_r}{(2\mu_r + 1)(\mu_r + 2) - 2(a/b)^3(\mu_r - 1)^2} \approx \frac{1}{1 + 2\mu_rt/3a} , $$ {#eq:fim-shield}
trong đó dạng thứ hai đúng với thành mỏng $t = b - a$ và $\mu_r$ lớn. Hệ số chắn tăng theo $\mu_r t/a$. Sắt phải vừa dày vừa có độ từ thẩm lớn, và màn chắn phải nhỏ.

Một vỏ cầu sắt có $\mu_r = 1000$, đường kính trong \qty{10}{cm}, thành dày \qty{1}{mm}, có $S = 13{,}8$ theo dạng chính xác. Thành dày \qty{2}{mm} cho $S = 25{,}6$, và bên trong vỏ ấy từ trường của Trái Đất giảm từ khoảng \qty{50}{\micro T} xuống khoảng \qty{2}{\micro T}. Các phòng thí nghiệm cần từ trường dưới một nanôtesla dùng nhiều vỏ lồng vào nhau, làm bằng hợp kim niken và sắt có $\mu_r$ lớn hơn nhiều so với sắt.

::: figure fig:fim-shield {fig=e4-03-shield width=1}
Một vỏ cầu bằng sắt non trong từ trường đều $B_0$ hướng lên. (a) Các đường sức của $\mathbf{B}$ với $\mu_r = 50$ và $a/b = 0{,}8$, để thấy được hiệu ứng: các đường sức dồn vào thành vỏ và chạy vòng theo nó, và chỉ một vài đường đi qua khoảng không gian bên trong. (b) Hệ số chắn $S$ theo bề dày của thành, cho một vỏ có bán kính trong \qty{5}{cm} và $\mu_r = 1000$, tính từ @eq:fim-shield, cùng với đường thành mỏng $1 + 2\mu_rt/3a$.
:::

::: check chk:fim-demagnetization
1. Một quả cầu bị từ hoá đều với $\mu_0M = \qty{1.2}{T}$. Tìm $B$ và $\mu_0H$ bên trong, và $B$ ngay bên ngoài cực.
2. Chứng minh rằng các hệ số của quả cầu, $\tfrac13$ dọc theo mỗi trục, cộng lại bằng 1, và dùng tổng này để tìm hệ số của một hình trụ dài bị từ hoá vuông góc với trục của nó.
3. Hai nam châm làm từ cùng một vật liệu có $N_\mathrm{d} = 0{,}1$ và $N_\mathrm{d} = 0{,}9$. Nam châm nào có từ trường ngược bên trong lớn hơn? Nam châm nào gần bị mất độ từ hoá hơn?
:::
