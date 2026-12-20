---
title: Lời giải
source: content/E1-electricity-and-magnetism/09-magnetism-in-matter/solutions.md
source_hash: "b1f90347"
translator: agent:e1ch03
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mmt-ready
1. $m = I\pi a^2 = \qty{3.77e-3}{A.m^2}$, vuông góc với mặt phẳng của vòng dây, theo hướng ngón cái của bàn tay phải khi các ngón tay đi theo dòng điện.
2. $B = \mu_0 n I$ với $n = 800/\qty{0.40}{m} = \qty{2000}{m^{-1}}$, nên $B = \qty{1.26e-3}{T}$.
3. $B = \mu_0 I a^2/\left(2(a^2 + z^2)^{3/2}\right)$, dọc theo trục.
4. $U = -\mathbf{m}\cdot\mathbf{B}$. Mômen quay để hướng theo $\mathbf{B}$, nơi năng lượng của nó thấp nhất.
5. Nó giảm theo $1/r^3$, nên nhỏ đi 8 lần.
:::

::: answer chk:mmt-atoms
1. Mômen động lượng hướng xuống. Electron mang điện tích âm, nên mômen của nó ngược hướng với mômen động lượng: hướng lên.
2. Hai electron của heli có spin ngược nhau và không có mômen động lượng quỹ đạo, nên các mômen của chúng triệt tiêu nhau. Natri có một electron ngoài cùng không ghép cặp, mà spin của nó cho natri một mômen cỡ một magneton Bohr.
3. Thành phần dọc theo từ trường của mômen của một nguyên tử bạc chỉ có hai giá trị, nên lực lên một nguyên tử chỉ có hai giá trị.
4. Trên trục, từ trường giảm theo $1/z^3$: $\qty{400}{\mu T}/8 = \qty{50}{\mu T}$. Trong mặt phẳng giữa, ở cùng khoảng cách, từ trường bằng một nửa từ trường trên trục: $\qty{25}{\mu T}$.
:::

::: answer chk:mmt-magnetization
1. $m = MV = \qty{1.0e6}{A/m} \times \qty{1.0e-6}{m^3} = \qty{1.0}{A.m^2}$. Một dòng điện $K_\mathrm{b} = M$ trên mỗi đơn vị chiều dài chạy quanh bốn mặt bên, tổng cộng $Ma = \qty{1.0e4}{A}$.
2. Bên trong, mỗi cạnh của một vòng nhỏ chung với một vòng bên cạnh có dòng điện chạy theo chiều ngược lại, nên hai dòng triệt tiêu nhau. Trên bề mặt thì không có vòng bên cạnh.
3. $B = \mu_0 M = \qty{0.63}{T}$, như bên trong một ống dây dài. Khi đó $H = B/\mu_0 - M = 0$, đúng như định luật Ampère cho $\mathbf{H}$ khi không có dòng điện tự do đòi hỏi đối với một thanh dài.
4. Ngược hướng, vì $\chi_m < 0$. $\mu_r = 1 + \chi_m = 0{,}99999$.
:::

::: answer chk:mmt-dia-para
1. Nhôm là chất thuận từ và bị kéo. Đồng là chất nghịch từ và bị đẩy.
2. Từ trường làm nhanh hơn các quỹ đạo có mômen ngược hướng với nó và làm chậm đi các quỹ đạo có mômen cùng hướng với nó, nên trong cả hai trường hợp, độ thay đổi của mômen đều ngược hướng với từ trường.
3. $\chi_m = 3{,}0 \times 10^{-4} \times 300/100 = 9{,}0 \times 10^{-4}$.
4. Không về cực nào cả. Lực phụ thuộc vào $B\,\mathrm{d}B/\mathrm{d}z$, đại lượng không phụ thuộc vào dấu của $\mathbf{B}$. Vật di chuyển ra khỏi vùng từ trường mạnh gần cực nào cũng vậy.
:::

## Bài tập

::: answer exr:mmt-coil-moment
$m = \qty{1.88e-2}{A.m^2}$; $B = \qty{0.47}{\mu T}$, cỡ một phần trăm từ trường của Trái Đất.
:::

::: solution exr:mmt-coil-moment
Mỗi vòng có mômen $I\pi a^2$, nên $m = NI\pi a^2 = 50 \times \qty{0.30}{A} \times \pi \times (\qty{0.020}{m})^2 = \qty{1.88e-2}{A.m^2}$. Ở $z = \qty{0.20}{m}$, gấp mười lần bán kính, @eq:mmt-dipole-axis đúng với sai số khoảng 2 %: $B = \mu_0 m/(2\pi z^3) = \qty{4.7e-7}{T} = \qty{0.47}{\mu T}$. Đó là khoảng 1 % từ trường của Trái Đất: một chiếc la bàn ở khoảng cách này hầu như không nhận thấy cuộn dây.
:::

::: answer exr:mmt-nickel
$n = \qty{9.14e28}{m^{-3}}$, $m = \qty{5.31e-24}{A.m^2} = 0{,}57\,\mu_\mathrm{B}$, khoảng một phần tư giá trị $2{,}2\,\mu_\mathrm{B}$ của sắt.
:::

::: solution exr:mmt-nickel
Số nguyên tử trên một đơn vị thể tích là $n = \rho N_\mathrm{A}/M_\mathrm{mol} = \qty{8908}{kg/m^3} \times \qty{6.022e23}{mol^{-1}}/\qty{0.05869}{kg/mol} = \qty{9.14e28}{m^{-3}}$. Mômen của một nguyên tử là $m = M/n = \qty{4.85e5}{A/m}/\qty{9.14e28}{m^{-3}} = \qty{5.31e-24}{A.m^2}$, và $m/\mu_\mathrm{B} = 0{,}57$. Niken có nhiều electron $3d$ hơn sắt, nên ít electron trong số đó không ghép cặp hơn, và mômen trên mỗi nguyên tử của nó nhỏ hơn.
:::

::: answer exr:mmt-toroid
$H = \qty{191}{A/m}$, $B = \qty{0.36}{T}$, $M = \qty{2.86e5}{A/m}$; không có sắt thì $B = \qty{2.4e-4}{T}$.
:::

::: solution exr:mmt-toroid
Do đối xứng, $\mathbf{H}$ chạy vòng quanh vòng sắt với cùng một độ lớn trên đường tròn bán kính $r$. Định luật Ampère cho $\mathbf{H}$ quanh đường tròn này, @eq:mmt-ampere-h, cho $H \times 2\pi r = NI$, nên $H = 300 \times \qty{0.20}{A}/(2\pi \times \qty{0.050}{m}) = \qty{191}{A/m}$. Khi đó $B = \mu_0\mu_r H = \qty{0.36}{T}$ và $M = (\mu_r - 1)H = \qty{2.86e5}{A/m}$. Không có sắt, $B = \mu_0 H = \qty{2.4e-4}{T}$, nhỏ hơn 1500 lần. $H$ như nhau trong cả hai trường hợp, vì nó chỉ phụ thuộc vào dòng điện tự do.
:::

::: answer exr:mmt-salt-cold
$\chi_m = 1{,}2 \times 10^{-3}$ ở $\qty{77}{K}$. Ở $\qty{2}{K}$ và $\qty{5}{T}$ thì không: các mômen đã gần bão hoà.
:::

::: solution exr:mmt-salt-cold
Định luật Curie nói rằng $\chi_m T$ không đổi, nên $\chi_m = 3{,}0 \times 10^{-4} \times 300/77 = 1{,}2 \times 10^{-3}$. Định luật Curie chỉ đúng khi $mB \ll k_\mathrm{B}T$. Ở $\qty{2}{K}$ và $\qty{5}{T}$, một mômen bằng một magneton Bohr có $mB/(k_\mathrm{B}T) = 1{,}7$, không nhỏ. @exr:mmt-two-state cho thấy khi đó định luật cho độ từ hoá lớn gấp 1,8 lần giá trị thật.
:::

::: answer exr:mmt-which-pole
Không. Nó chuyển động theo cùng một hướng, ra khỏi vùng từ trường mạnh.
:::

::: solution exr:mmt-which-pole
Lực của @eq:mmt-force-linear phụ thuộc vào $B\,\mathrm{d}B/\mathrm{d}z$, bằng một nửa tốc độ biến thiên của $B^2$ theo $z$. Đảo chiều dòng điện làm đổi dấu của $\mathbf{B}$ ở mọi nơi nhưng không đổi $B^2$, nên lực không đổi. Bismut có $\chi_m < 0$ và chuyển động về phía từ trường yếu hơn, ra xa cực, dù đó là cực nào.
:::

::: answer exr:mmt-orientation
$\langle\cos^2\theta\rangle = 1/3$, và $\langle m_z\rangle = m^2 B/(3k_\mathrm{B}T)$.
:::

::: solution exr:mmt-orientation
Phần các phương nằm trong dải là $\tfrac12\sin\theta\,\mathrm{d}\theta$; tổng các phần này là $\tfrac12\int_0^\pi \sin\theta\,\mathrm{d}\theta = 1$. Vậy
$$ \langle\cos^2\theta\rangle = \frac12\int_0^\pi \cos^2\theta\,\sin\theta\,\mathrm{d}\theta = \frac12\left[-\frac{\cos^3\theta}{3}\right]_0^\pi = \frac12 \times \frac23 = \frac13 . $$
Trong từ trường yếu, cơ hội của mỗi phương được nhân với $1 + mB\cos\theta/(k_\mathrm{B}T)$. Thành phần dọc theo từ trường là $m\cos\theta$, nên giá trị trung bình của nó là $\langle m\cos\theta\rangle + (m^2 B/(k_\mathrm{B}T))\langle\cos^2\theta\rangle$. Số hạng đầu bằng không, vì các phương có $\cos\theta > 0$ và $\cos\theta < 0$ triệt tiêu nhau. Vậy $\langle m_z\rangle = m^2 B/(3k_\mathrm{B}T)$, bằng một phần ba kết quả của mô hình hai trạng thái. Thừa số $1 + mB\cos\theta/(k_\mathrm{B}T)$ cũng làm thay đổi tổng các cơ hội, nhưng chỉ ở bậc hai theo $B$.
:::

::: answer exr:mmt-liquid-oxygen
$B\,|\mathrm{d}B/\mathrm{d}z| = \qty{3.6}{T^2/m}$, nhỏ hơn khoảng 380 lần so với nước.
:::

::: solution exr:mmt-liquid-oxygen
Như trong @ex:mmt-frog, thể tích triệt tiêu: $B\,|\mathrm{d}B/\mathrm{d}z| = \mu_0\rho g/\chi_m = \mu_0 \times \qty{1141}{kg/m^3} \times \qty{9.81}{m/s^2}/(3{,}9 \times 10^{-3}) = \qty{3.6}{T^2/m}$. Với nước, giá trị này là $\qty{1.37e3}{T^2/m}$, lớn hơn 380 lần, vì $|\chi_m|$ của nước nhỏ hơn 430 lần và khối lượng riêng của nó nhỏ hơn một chút. Một nam châm điện có $\qty{1}{T}$ giữa hai cực, giảm về không trong vài xentimét, cho vài chục $\mathrm{T^2/m}$: đủ cho ôxi lỏng, nhưng quá ít cho nước. Lực lên ôxi lỏng hướng vào vùng từ trường mạnh, nên dòng chất lỏng bị giữ lại giữa hai cực.
:::

::: answer exr:mmt-two-state
(a) Ở $\qty{300}{K}$, $x = 0{,}0112$ và $\tanh x = 0{,}0112$. Ở $\qty{2}{K}$, $x = 1{,}68$ và $\tanh x = 0{,}933$. (b) Lớn gấp 1,8 lần.
:::

::: hint exr:mmt-two-state
(a) Tìm $mB$ với $m = \mu_\mathrm{B}$ và so sánh nó với $k_\mathrm{B}T$. (b) Định luật Curie cho mômen trung bình $mx$, còn mô hình hai trạng thái cho $m\tanh x$. (c) Hãy xem $\tanh x$ thay đổi thế nào khi $x$ lớn.
:::

::: solution exr:mmt-two-state
(a) $\mu_\mathrm{B} \times \qty{5}{T} = \qty{4.64e-23}{J}$. Ở $\qty{300}{K}$, $k_\mathrm{B}T = \qty{4.14e-21}{J}$, nên $x = 0{,}0112$, và $\tanh x$ bằng $x$ đến bốn chữ số. Ở $\qty{2}{K}$, $k_\mathrm{B}T = \qty{2.76e-23}{J}$, nên $x = 1{,}68$ và $\tanh x = 0{,}933$: trung bình, 93 % các mômen hướng theo từ trường. (b) Định luật Curie cho $\langle m_z\rangle = mx$, ở đây bằng $1{,}68\,m$, lớn hơn cả mômen đầy đủ. Giá trị thật là $0{,}933\,m$, nên định luật cho giá trị lớn gấp $1{,}68/0{,}933 = 1{,}8$ lần. (c) Đường thẳng $x$ tăng không giới hạn; $\tanh x$ uốn cong và tiến tới 1, vì không mômen nào có thể hướng theo từ trường hơn mức hoàn toàn. Khi gần như mọi mômen đã thẳng hàng, một từ trường mạnh hơn hay một nhiệt độ thấp hơn hầu như không thêm được gì: độ từ hoá bão hoà ở $nm$.
:::
