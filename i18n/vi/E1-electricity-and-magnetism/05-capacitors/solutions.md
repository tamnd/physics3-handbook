---
title: Lời giải
source: content/E1-electricity-and-magnetism/05-capacitors/solutions.md
source_hash: "6726a44d"
translator: agent:e1ch02
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cap-ready
1. $E = \sigma/\varepsilon_0 = \qty{2.0e-6}{C/m^2}/\const[3]{epsilon_0} = \qty{2.3e5}{V/m}$, hướng từ bản dương sang bản âm.
2. $\Delta V = Ed = \qty{5.0e3}{V/m} \times \qty{2.0e-3}{m} = \qty{10}{V}$.
3. $\int_0^Q (q/C)\,\mathrm{d}q = Q^2/(2C)$.
4. Mômen lực lớn nhất khi lưỡng cực vuông góc với điện trường: $\tau = pE = \qty{6.2e-30}{C m} \times \qty{2.0e5}{N/C} = \qty{1.2e-24}{N m}$.
:::

::: answer chk:cap-conductors
1. $\sigma = Q/(4\pi R^2) = \qty{10e-9}{C}/(4\pi \times \qty{0.050}{m}^2) = \qty{3.2e-7}{C/m^2}$, và $E = \sigma/\varepsilon_0 = \qty{3.6e4}{V/m}$, hướng ra khỏi bề mặt.
2. Một thành phần của điện trường dọc theo bề mặt sẽ đẩy các điện tích tự do dọc theo bề mặt. Ở trạng thái cân bằng chúng không chuyển động, nên thành phần đó bằng không.
3. $E_1/E_2 = R_2/R_1 = 3$. Điện trường ở quả cầu nhỏ lớn gấp ba lần.
4. Ở một đỉnh, nơi bề mặt nhọn nhất. Mật độ nhỏ nhất ở giữa một mặt.
:::

::: answer chk:cap-images
1. $F = kq^2/(2a)^2 = \qty{8.99e9}{N m^2/C^2} \times (\qty{5.0e-9}{C})^2/(\qty{0.040}{m})^2 = \qty{1.4e-4}{N}$, hướng về phía mặt phẳng.
2. $\sigma = -q/(2\pi a^2) = -\qty{5.0e-9}{C}/(2\pi \times (\qty{0.020}{m})^2) = \qty{-2.0e-6}{C/m^2}$.
3. Bên trong $r = a$, phần đó là $1 - 1/\sqrt2 = 0{,}29$, theo @eq:cap-induced.
4. $+q$.
:::

::: answer chk:cap-capacitance
1. $C = Q/V = \qty{6.0}{µC}/\qty{12}{V} = \qty{0.50}{µF}$.
2. $C = \varepsilon_0 A/d = \const[3]{epsilon_0} \times \qty{0.20}{m^2}/\qty{0.50e-3}{m} = \qty{3.5}{nF}$.
3. $C$ tăng lên 4 lần.
4. $R = kC = \qty{8.99e9}{N m^2/C^2} \times \qty{1.0e-12}{F} = \qty{9.0}{mm}$.
:::

::: answer chk:cap-combinations
1. Ghép song song \qty{9.0}{µF}; ghép nối tiếp $1/(1/3{,}0 + 1/6{,}0)\ \mu\mathrm{F} = \qty{2.0}{µF}$.
2. $C/3$.
3. $C_\text{eq} = \qty{0.67}{µF}$ và $Q = C_\text{eq}V = \qty{6.0}{µC}$. Tụ điện nhỏ hơn có hiệu điện thế lớn hơn: $V_1 = Q/C_1 = \qty{6.0}{V}$, và \qty{3.0}{V} trên tụ kia.
4. Bản của tụ này và bản của tụ kia được nối với nhau bằng dây dẫn giữa chúng tạo thành một vật dẫn cô lập. Lúc đầu nó không mang điện tích, và không có điện tích nào đến được nó. Vì vậy khi một bản của nó có $-Q$ thì bản kia có $+Q$.
:::

::: answer chk:cap-energy
1. $U = \tfrac12 CV^2 = \tfrac12 \times \qty{10e-6}{F} \times (\qty{12}{V})^2 = \qty{0.72}{mJ}$. Nguồn điện đã cung cấp $QV = \qty{1.44}{mJ}$, gấp đôi.
2. Gấp 4 lần.
3. $Q$ giữ nguyên, $C$ giảm một nửa, nên $V$ tăng gấp đôi. $E = Q/(\varepsilon_0 A)$ giữ nguyên. $U = Q^2/(2C)$ tăng gấp đôi.
4. $E = \qty{100}{V}/\qty{1.0e-3}{m} = \qty{100}{kV/m}$, nên $u_E = \tfrac12 \times \const[3]{epsilon_0} \times (\qty{100}{kV/m})^2 = \qty{0.044}{J/m^3}$.
:::

::: answer chk:cap-dielectrics
1. $C = \kappa C_0 = 20{,}7 \times \qty{100}{pF} = \qty{2.07}{nF}$.
2. $P = \varepsilon_0\chi_e E = \const[3]{epsilon_0} \times 4{,}0 \times \qty{2.0e4}{V/m} = \qty{7.1e-7}{C/m^2}$, và $D = \kappa\varepsilon_0 E = 5{,}0 \times \const[3]{epsilon_0} \times \qty{2.0e4}{V/m} = \qty{8.9e-7}{C/m^2}$.
3. Phân tử nước là phân tử phân cực. Điện trường làm chúng quay, ngược lại chuyển động nhiệt, mà chuyển động nhiệt mạnh lên khi nhiệt độ tăng, nên ít phân tử xếp hàng hơn. Phân tử benzen không phân cực: điện trường chỉ kéo giãn chúng, và độ giãn này không phụ thuộc nhiệt độ.
4. Theo @eq:cap-layers, $C = \varepsilon_0 A/(d/2 + d/8) = 1{,}6\,C_0$.
:::

::: answer chk:cap-epsilon0-lab
1. Đồng hồ, dây đo và các mép được ghép song song với hai bản, và điện dung của chúng hầu như không đổi theo khoảng cách. Vì vậy chúng cộng thêm cùng một lượng vào mỗi số đọc.
2. $d = \qty{2.5}{mm}$ và $A/d = \qty{16.0}{m}$, nên $C = \qty{8.88}{pF/m} \times \qty{16.0}{m} + \qty{20}{pF} = \qty{162}{pF}$.
3. Giá trị $t$ của bạn ấy nhỏ hơn 4 %, nên mỗi $A/d$ lớn hơn 4 % và hệ số góc nhỏ hơn 4 %: $\varepsilon_0 = \qty{8.52e-12}{F/m}$. Giá trị $\kappa$ của bạn ấy không đổi, vì $t$ bị triệt tiêu trong đó.
:::

## Bài tập

::: answer exr:cap-van-de-graaff
$V = \qty{4.5e5}{V}$ và $Q = \qty{7.5}{µC}$.
:::

::: solution exr:cap-van-de-graaff
Tại bề mặt của một quả cầu, $E = V/R$ (@eq:cap-two-spheres). Cho $E$ bằng điện trường đánh thủng: $V = ER = \qty{3.0e6}{V/m} \times \qty{0.15}{m} = \qty{4.5e5}{V}$. Khi đó $Q = RV/k = \qty{0.15}{m} \times \qty{4.5e5}{V}/\qty{8.99e9}{N m^2/C^2} = \qty{7.5e-6}{C}$. Điện tích lớn nhất trên mỗi mét vuông, $Q/(4\pi R^2) = \varepsilon_0 E$, không phụ thuộc vào $R$. Vì vậy điện thế lớn nhất tỉ lệ với $R$, và điện tích lớn nhất tỉ lệ với $R^2$.
:::

::: answer exr:cap-two-spheres
(a) $Q_1 = \qty{10}{nC}$, $Q_2 = \qty{40}{nC}$, $V = \qty{9.0}{kV}$. (b) $E_1 = \qty{9.0e5}{V/m}$, $E_2 = \qty{2.2e5}{V/m}$. Không điện trường nào vượt quá điện trường đánh thủng.
:::

::: solution exr:cap-two-spheres
(a) Dây dẫn làm cho các điện thế bằng nhau: $kQ_1/R_1 = kQ_2/R_2$, nên $Q_2/Q_1 = R_2/R_1 = 4$. Với $Q_1 + Q_2 = \qty{50}{nC}$, ta có $Q_1 = \qty{10}{nC}$ và $Q_2 = \qty{40}{nC}$. Khi đó $V = kQ_1/R_1 = \qty{8.99e9}{N m^2/C^2} \times \qty{10e-9}{C}/\qty{0.010}{m} = \qty{9.0e3}{V}$.

(b) $E_i = V/R_i$ (@eq:cap-two-spheres): $E_1 = \qty{9.0e3}{V}/\qty{0.010}{m} = \qty{9.0e5}{V/m}$ và $E_2 = \qty{2.2e5}{V/m}$. Quả cầu nhỏ có một phần tư điện tích nhưng có điện trường lớn gấp bốn lần. Cả hai điện trường đều nhỏ hơn \qty{3.0e6}{V/m}, nên không khí không bị đánh thủng.
:::

::: answer exr:cap-image-ball
(a) $a = \qty{1.4}{cm}$. (b) Không, cân bằng đó không bền.
:::

::: solution exr:cap-image-ball
(a) Tấm hút quả cầu giống như ảnh $-q$ ở khoảng cách $2a$ hút nó (@eq:cap-image-force): $kq^2/(4a^2) = mg$. Vậy
$$ a = q\sqrt{\frac{k}{4mg}} = \qty{20e-9}{C} \times \sqrt{\frac{\qty{8.99e9}{N m^2/C^2}}{4 \times \qty{5.0e-4}{kg} \times \const{g}}} = \qty{1.4e-2}{m} . $$
(b) Nếu quả cầu dịch lên một chút, $a$ nhỏ đi và lực hút trở nên lớn hơn trọng lượng, nên quả cầu tiếp tục đi lên. Nếu nó dịch xuống, trọng lượng lớn hơn lực hút, và quả cầu rơi xuống. Vậy cân bằng đó không bền.
:::

::: answer exr:cap-corner
(b) $F = (2\sqrt2 - 1)\,kq^2/(8a^2) = 0{,}23\,kq^2/a^2$, hướng về phía góc.
:::

::: hint exr:cap-corner
Đặt góc tại gốc tọa độ, với các tấm nằm trên phần dương của trục $x$ và trục $y$, và $q$ tại $(a, a)$. (a) Trên tấm $x = 0$, điểm $(0, y)$ cách $q$ tại $(a, a)$ một khoảng bằng khoảng cách tới $-q$ tại $(-a, a)$. Điểm đó cũng cách $-q$ tại $(a, -a)$ một khoảng bằng khoảng cách tới $+q$ tại $(-a, -a)$. Vì vậy bốn điện thế triệt tiêu nhau theo từng cặp. Làm tương tự với tấm $y = 0$. (b) Hai ảnh $-q$ ở khoảng cách $2a$. Mỗi ảnh hút với lực $kq^2/(4a^2)$, một theo hướng $-x$ và một theo hướng $-y$. Ảnh $+q$ ở khoảng cách $2\sqrt2\,a$. Nó đẩy với lực $kq^2/(8a^2)$ theo hướng $(1, 1)/\sqrt2$. Cộng các thành phần theo $x$; các thành phần theo $y$ cũng bằng như vậy.
:::

::: answer exr:cap-concentric
(a) $E = kQ/r^2$ giữa hai mặt cầu. (d) Chính xác là \qty{122}{pF}, theo câu (b) là \qty{111}{pF}, nhỏ hơn 9 %.
:::

::: solution exr:cap-concentric
(a) Một mặt cầu bán kính $r$ nằm giữa hai mặt cầu bao quanh điện tích $Q$, nên ở đó $E = kQ/r^2$. Hiệu điện thế là
$$ V = \int_a^b \frac{kQ}{r^2}\,\mathrm{d}r = kQ\left(\frac1a - \frac1b\right) = \frac{kQ\,(b - a)}{ab} , $$
nên $C = Q/V = ab/(k(b - a)) = 4\pi\varepsilon_0 ab/(b - a)$.

(b) Với $b = a + d$, $ab/(b - a) = a(a + d)/d$, biểu thức này tiến tới $a^2/d$ khi $d \ll a$. Khi đó $C \to 4\pi\varepsilon_0 a^2/d = \varepsilon_0 A/d$.

(c) $ab/(b - a) = a/(1 - a/b)$, biểu thức này tiến tới $a$ khi $b$ tiến tới vô cùng. Khi đó $C \to 4\pi\varepsilon_0 a$, @eq:cap-sphere.

(d) $C = 0{,}100 \times 0{,}110/(\qty{8.99e9}{N m^2/C^2} \times 0{,}010)\ \mathrm{F} = \qty{122}{pF}$, và câu (b) cho $0{,}100^2/(8{,}99 \times 10^9 \times 0{,}010)\ \mathrm{F} = \qty{111}{pF}$. Khe hở bằng một phần mười bán kính, nên công thức tụ phẳng cho giá trị thấp hơn 9 %. Nếu dùng diện tích $4\pi ab$ thay cho $4\pi a^2$ thì công thức cho kết quả chính xác.
:::

::: answer exr:cap-cable-length
\qty{1.9}{m}.
:::

::: solution exr:cap-cable-length
Quả cầu có $C = R/k = \qty{0.80}{m}/\qty{8.99e9}{N m^2/C^2} = \qty{89}{pF}$. Cáp có \qty{47}{pF/m}, nên chiều dài là $89/47\ \mathrm{m} = \qty{1.9}{m}$. Hai vật dẫn đặt gần nhau giữ được nhiều điện tích trên mỗi vôn hơn nhiều so với một vật dẫn đứng riêng có cùng kích thước.
:::

::: answer exr:cap-body
$C \approx \qty{28}{pF}$ và $Q \approx \qty{0.14}{µC}$.
:::

::: solution exr:cap-body
Nước có khối lượng riêng \qty{1000}{kg/m^3}, nên thể tích là \qty{0.070}{m^3} và $R = (3 \times \qty{0.070}{m^3}/(4\pi))^{1/3} = \qty{0.256}{m}$. Khi đó $C = R/k = \qty{2.8e-11}{F} = \qty{28}{pF}$, và ở \qty{5}{kV}, $Q = CV = \qty{1.4e-7}{C}$. Một cơ thể đứng trên sàn có điện dung lớn hơn, vì sàn ở gần bàn chân: các phép thử linh kiện điện tử dùng một mô hình cơ thể \qty{100}{pF}.
:::

::: answer exr:cap-network2
(a) $C_\text{eq} = \qty{1.6}{µF}$. (b) $Q_4 = \qty{16}{µC}$, $V_4 = \qty{4.1}{V}$; $Q_3 = \qty{12}{µC}$, $V_3 = \qty{5.9}{V}$; $Q_1 = Q_2 = \qty{4.4}{µC}$, $V_1 = \qty{4.4}{V}$, $V_2 = \qty{1.5}{V}$.
:::

::: solution exr:cap-network2
(a) $C_1$ và $C_2$ ghép nối tiếp cho $1/(1/1{,}0 + 1/3{,}0)\ \mu\mathrm{F} = \qty{0.75}{µF}$. Ghép thêm $C_3$ song song, nhóm có \qty{2.75}{µF}. Ghép nối tiếp với $C_4$: $C_\text{eq} = 1/(1/2{,}75 + 1/4{,}0)\ \mu\mathrm{F} = \qty{1.63}{µF}$.

(b) Nguồn chuyển đi $Q = C_\text{eq}V = \qty{16.3}{µC}$. Điện tích này có trên $C_4$ và trên nhóm, nên nhóm có $V_3 = Q/\qty{2.75}{µF} = \qty{5.93}{V}$ và $V_4 = \qty{10}{V} - \qty{5.93}{V} = \qty{4.07}{V}$. Khi đó $Q_3 = C_3V_3 = \qty{11.9}{µC}$, và nhánh gồm $C_1$ và $C_2$ mang phần còn lại, $Q_1 = Q_2 = \qty{16.3}{µC} - \qty{11.9}{µC} = \qty{4.4}{µC}$. Vậy $V_1 = Q_1/C_1 = \qty{4.4}{V}$ và $V_2 = Q_2/C_2 = \qty{1.5}{V}$. Kiểm tra: $C_4V_4 = \qty{16.3}{µC} = Q$, và $V_1 + V_2 = \qty{5.9}{V} = V_3$.
:::

::: answer exr:cap-series-rating
\qty{62.5}{V}.
:::

::: solution exr:cap-series-rating
Khi ghép nối tiếp, hai tụ điện mang cùng điện tích nếu lúc đầu chúng không mang điện. Vì vậy các hiệu điện thế tỉ lệ với $1/C$: tụ \qty{1.0}{µF} chịu hiệu điện thế lớn gấp bốn lần tụ \qty{4.0}{µF}, tức là $4/5$ hiệu điện thế tổng. Nó đạt tới hiệu điện thế định mức trước, khi hiệu điện thế tổng là $\qty{50}{V} \times 5/4 = \qty{62.5}{V}$, lúc đó tụ kia chỉ có \qty{12.5}{V}. Tổng các hiệu điện thế định mức, \qty{100}{V}, chỉ an toàn với hai tụ điện bằng nhau. Các nhà sản xuất bộ tụ cao áp mắc một điện trở lớn song song với mỗi tụ điện để chia đều hiệu điện thế.
:::

::: answer exr:cap-supercap
(a) $Q = \qty{27}{C}$, $U = \qty{36}{J}$. (b) \qty{3.7}{m}. (c) Khoảng 5,6.
:::

::: solution exr:cap-supercap
(a) $Q = CV = \qty{10}{F} \times \qty{2.7}{V} = \qty{27}{C}$, và $U = \tfrac12 CV^2 = \tfrac12 \times \qty{10}{F} \times (\qty{2.7}{V})^2 = \qty{36.5}{J}$.

(b) $h = U/(mg) = \qty{36.5}{J}/(\qty{1.0}{kg} \times \const{g}) = \qty{3.7}{m}$.

(c) $\qty{36.5}{J}/\qty{6.5}{J} = 5{,}6$. Siêu tụ điện chứa điện tích gấp 680 lần tụ điện của đèn flash, nhưng ở hiệu điện thế nhỏ hơn 120 lần. Năng lượng tỉ lệ với $QV$, nên nó chỉ chứa nhiều hơn vài lần.
:::

::: answer exr:cap-constant-v
(a) $-\tfrac14 C_0V^2$. (b) Điện tích $\tfrac12 C_0V$ chạy ngược về, và nguồn nhận lại $\tfrac12 C_0V^2$. (c) $+\tfrac14 C_0V^2$.
:::

::: solution exr:cap-constant-v
(a) Ở khoảng cách $2d$ điện dung là $C_0/2$. Năng lượng giảm từ $\tfrac12 C_0V^2$ xuống $\tfrac14 C_0V^2$, tức biến thiên $-\tfrac14 C_0V^2$.

(b) Điện tích giảm từ $C_0V$ xuống $\tfrac12 C_0V$. Điện tích $\tfrac12 C_0V$ chạy ngược vào nguồn, ngược chiều hiệu điện thế $V$ của nó, và nạp cho nguồn năng lượng $\tfrac12 C_0V^2$.

(c) Năng lượng được bảo toàn: công của bạn bằng độ biến thiên năng lượng của tụ điện cộng với năng lượng mà nguồn nhận, $-\tfrac14 C_0V^2 + \tfrac12 C_0V^2 = \tfrac14 C_0V^2$. Tính từ lực,
$$ W = \int_d^{2d} \frac{\varepsilon_0 A V^2}{2x^2}\,\mathrm{d}x = \frac{\varepsilon_0 A V^2}{2}\left(\frac1d - \frac1{2d}\right) = \frac{\varepsilon_0 A V^2}{4d} = \frac14 C_0V^2 . $$

(d) Hai bản hút nhau, nên bạn kéo ngược chiều lực và thực hiện công dương. Công của bạn và năng lượng mà tụ điện mất đi đều đi vào nguồn.
:::

::: answer exr:cap-cable-plastic
\qty{108}{pF/m}.
:::

::: solution exr:cap-cable-plastic
Chất nhựa lấp đầy khoảng giữa hai vật dẫn, nên $C = \kappa C_0$: $2{,}3 \times 2\pi \times \const[3]{epsilon_0}/1{,}18 = \qty{108}{pF/m}$. Các cáp mảnh thật có điện dung gần \qty{100}{pF/m}, khoảng gấp đôi giá trị khi có không khí, như @ex:cap-coax đã nói.
:::

::: answer exr:cap-side-slab
(a) $C = 2{,}0\,C_0$. (b) Điện trường như nhau; điện tích tự do trên mỗi đơn vị diện tích ở phía có tấm lớn gấp ba. (c) Tấm đó cho $1{,}5\,C_0$.
:::

::: solution exr:cap-side-slab
(a) Mỗi bản là một vật dẫn, nên hai nửa có cùng hiệu điện thế $V$: chúng ghép song song. Mỗi nửa có một nửa diện tích, nên $C = \kappa C_0/2 + C_0/2 = (\kappa + 1)C_0/2 = 2{,}0\,C_0$.

(b) Ở cả hai nửa $E = V/d$. Phía có tấm, điện tích tự do trên mỗi đơn vị diện tích là $D = \kappa\varepsilon_0 E$, gấp ba lần $\varepsilon_0 E$ ở phía không khí. Điện tích tự do tập trung ở chỗ có tấm, vì điện tích liên kết của tấm khử một phần điện trường của nó.

(c) Một tấm có $\kappa = 3{,}0$ lấp nửa khe cho, theo @eq:cap-layers, $C = \varepsilon_0 A/(d/2 + d/6) = 1{,}5\,C_0$. Cùng một lượng vật liệu cho điện dung lớn hơn khi đặt cạnh nhau so với khi xếp thành lớp.
:::

::: answer exr:cap-slab-pull
(b) $F = \tfrac12 V^2 (\kappa - 1)\varepsilon_0 w/d$, kéo tấm vào trong. (c) \qty{8.9e-4}{N}.
:::

::: hint exr:cap-slab-pull
(a) Phần có tấm và phần có không khí ghép song song: $C = \kappa\varepsilon_0 wx/d + \varepsilon_0 w(L - x)/d = \varepsilon_0 w\,(L + (\kappa - 1)x)/d$.

(b) Với $Q$ không đổi, $U = Q^2/(2C)$. Lực dọc theo $x$ là
$$ F = -\frac{\mathrm{d}U}{\mathrm{d}x} = \frac{Q^2}{2C^2}\,\frac{\mathrm{d}C}{\mathrm{d}x} = \frac12 V^2\,\frac{(\kappa - 1)\varepsilon_0 w}{d} . $$
Lực này dương, nên nó kéo tấm vào trong, với mọi $\kappa > 1$. Lực sinh ra từ điện trường ở mép các bản, phần mà @eq:cap-plates bỏ qua; cách tính bằng năng lượng tìm ra lực mà không cần mô hình của điện trường đó.

(c) $F = \tfrac12 \times (\qty{1.0e3}{V})^2 \times 2{,}0 \times \const[3]{epsilon_0} \times \qty{0.10}{m}/\qty{1.0e-3}{m} = \qty{8.9e-4}{N}$, bằng trọng lượng của khoảng \qty{0.09}{g}.
:::

::: answer exr:cap-lab-unweighted
(a) Hệ số góc $\qty{8.66(13)}{pF/m}$, tung độ gốc $\qty{23(3)}{pF}$.
:::

::: solution exr:cap-lab-unweighted
(a) Đường bình phương tối thiểu không trọng số có hệ số góc \qty{8.66}{pF/m} và tung độ gốc \qty{23.5}{pF}. Độ phân tán của các điểm quanh đường này cho các sai số \qty{0.13}{pF/m} và \qty{3.1}{pF}.

(b) Khi không có trọng số, số đọc ở khoảng cách \qty{1.0}{mm} được tính ngang với các số đọc khác, dù sai số \qty{17.6}{pF} của nó gấp mười hai lần sai số ở \qty{4.0}{mm}. Sai số suy từ độ phân tán chỉ cho biết năm điểm này tình cờ nằm cách đường thẳng của chúng bao xa. Ở đây năm điểm tình cờ nằm trong khoảng \qty{3.4}{pF} quanh đường thẳng. Khoảng đó nhỏ hơn nhiều so với sai số \qty{17.6}{pF} của điểm ở \qty{1.0}{mm}, nên sai số suy từ độ phân tán quá nhỏ. Phép khớp có trọng số dùng các sai số mà ta biết từ các khoảng cách, và $\chi^2$ bằng 3,3 với 3 bậc tự do của nó cho thấy các sai số đó gần đúng. Hãy tin phép khớp có trọng số: hệ số góc \qty{8.88(30)}{pF/m} của nó phù hợp với giá trị CODATA, còn hệ số góc không trọng số lệch 1,5 lần sai số của chính nó.
:::

